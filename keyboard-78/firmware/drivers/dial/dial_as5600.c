/*
 * AS5600 magnet dial for ZMK. Reports SENSOR_CHAN_ROTATION in degrees, like an encoder.
 * The sensor draws several mA, so it is sampled in short bursts unless the dial turns.
 *
 * SPDX-License-Identifier: MIT
 */

#define DT_DRV_COMPAT fondation_dial_as5600

#include <stdlib.h>
#include <zephyr/device.h>
#include <zephyr/drivers/gpio.h>
#include <zephyr/drivers/i2c.h>
#include <zephyr/drivers/sensor.h>
#include <zephyr/kernel.h>
#include <zephyr/logging/log.h>
#include <zephyr/pm/device.h>


#include <zmk/activity.h>

#include "dial_logic.h"

LOG_MODULE_REGISTER(dial_as5600, CONFIG_SENSOR_LOG_LEVEL);

#define REG_CONF_L 0x08
#define CONF_NOM 0x00
#define CONF_LPM3 0x03
#define REG_STATUS 0x0B /* followed by RAW ANGLE at 0x0C and 0x0D */
#define STATUS_MD BIT(5)

#define MOVED_COUNTS 12 /* about 1 degree: the dial is being turned */
#define RETRY_MS 5000

struct dial_config {
    struct i2c_dt_spec bus;
    struct gpio_dt_spec power;
    struct dial_cfg logic;
    uint16_t power_up_ms, active_ms, watch_ms, rest_ms, hold_ms;
};

struct dial_data {
    const struct device *dev;
    struct k_work_delayable work;
    struct dial_state logic;
    sensor_trigger_handler_t handler;
    const struct sensor_trigger *trigger;
    int64_t last_move;
    uint16_t still; /* angle when the dial was last seen still */
    int pending;    /* steps not read yet */
    bool powered, fast, failing, suspended;
};

static bool gated(const struct dial_config *cfg) { return cfg->power.port != NULL; }

static void bus_pm(const struct dial_config *cfg, enum pm_device_action action) {
#ifdef CONFIG_PM_DEVICE
    int err = pm_device_action_run(cfg->bus.bus, action);

    if (err && err != -EALREADY) {
        LOG_WRN("I2C power change failed (%d)", err);
    }
#endif
}

/*
 * The bus pull-ups sit on the switched rail, so SDA and SCL are released before power off:
 * suspending the bus applies its "sleep" pins. The dial is the only device on this bus.
 */
static int power(const struct device *dev, bool on) {
    const struct dial_config *cfg = dev->config;
    struct dial_data *data = dev->data;
    int err = 0;

    if (gated(cfg)) {
        if (!on) {
            bus_pm(cfg, PM_DEVICE_ACTION_SUSPEND);
        }
        err = gpio_pin_set_dt(&cfg->power, on);
        if (on && !err) {
            bus_pm(cfg, PM_DEVICE_ACTION_RESUME);
        }
    }
    if (!err) {
        data->powered = on;
    }
    return err;
}

static int read_sample(const struct device *dev, bool *magnet, uint16_t *angle) {
    const struct dial_config *cfg = dev->config;
    uint8_t buf[3];
    int err = i2c_burst_read_dt(&cfg->bus, REG_STATUS, buf, sizeof(buf));

    if (!err) {
        *magnet = buf[0] & STATUS_MD;
        *angle = ((buf[1] << 8) | buf[2]) & (DIAL_COUNTS - 1);
    }
    return err;
}

static void set_fast(const struct device *dev, bool fast) {
    const struct dial_config *cfg = dev->config;
    struct dial_data *data = dev->data;

    if (data->fast == fast) {
        return;
    }
    if (!gated(cfg) && i2c_reg_write_byte_dt(&cfg->bus, REG_CONF_L, fast ? CONF_NOM : CONF_LPM3)) {
        return; /* tried again at the next sample */
    }
    data->fast = fast;
}

static void report(struct dial_data *data, int steps) {
    data->pending += steps;
    if (data->handler) {
        data->handler(data->dev, data->trigger);
    }
}

static void dial_work(struct k_work *work) {
    struct dial_data *data =
        CONTAINER_OF(k_work_delayable_from_work(work), struct dial_data, work);
    const struct device *dev = data->dev;
    const struct dial_config *cfg = dev->config;
    bool magnet = false;
    uint16_t angle = 0;

    if (data->suspended) {
        return;
    }
    if (!data->powered) {
        if (power(dev, true)) {
            k_work_schedule(&data->work, K_MSEC(RETRY_MS));
        } else {
            k_work_schedule(&data->work, K_MSEC(cfg->power_up_ms));
        }
        return;
    }

    int err = read_sample(dev, &magnet, &angle);
    if (err) {
        if (!data->failing) {
            LOG_WRN("AS5600 does not answer (%d), next try in %d ms", err, RETRY_MS);
        }
        data->failing = true;
        data->fast = false;
        dial_reset(&data->logic);
        if (gated(cfg)) {
            power(dev, false);
        }
        k_work_schedule(&data->work, K_MSEC(RETRY_MS));
        return;
    }
    data->failing = false;

    int64_t now = k_uptime_get();
    bool was_ready = data->logic.ready;
    int steps = dial_update(&cfg->logic, &data->logic, magnet, angle);

    if (!was_ready) {
        data->still = angle;
    } else if (magnet && abs(dial_delta(data->still, angle)) >= MOVED_COUNTS) {
        data->still = angle;
        data->last_move = now;
    }
    if (steps) {
        report(data, steps);
    }

    bool settling = magnet && !data->logic.ready;
    bool fast = settling || (magnet && now - data->last_move < cfg->hold_ms);
    set_fast(dev, fast);

    uint32_t wait = fast ? cfg->active_ms
                    : zmk_activity_get_state() == ZMK_ACTIVITY_ACTIVE ? cfg->watch_ms
                                                                     : cfg->rest_ms;
    if (!fast && gated(cfg)) {
        power(dev, false);
    }
    k_work_schedule(&data->work, K_MSEC(wait));
}

static int dial_trigger_set(const struct device *dev, const struct sensor_trigger *trig,
                            sensor_trigger_handler_t handler) {
    struct dial_data *data = dev->data;

    data->trigger = trig;
    data->handler = handler;
    return 0;
}

static int dial_sample_fetch(const struct device *dev, enum sensor_channel chan) { return 0; }

static int dial_channel_get(const struct device *dev, enum sensor_channel chan,
                            struct sensor_value *val) {
    const struct dial_config *cfg = dev->config;
    struct dial_data *data = dev->data;

    if (chan != SENSOR_CHAN_ROTATION) {
        return -ENOTSUP;
    }
    val->val1 = data->pending * (360 / cfg->logic.steps_per_turn);
    val->val2 = 0;
    data->pending = 0;
    return 0;
}

static const struct sensor_driver_api dial_api = {
    .trigger_set = dial_trigger_set,
    .sample_fetch = dial_sample_fetch,
    .channel_get = dial_channel_get,
};

static int dial_init(const struct device *dev) {
    const struct dial_config *cfg = dev->config;
    struct dial_data *data = dev->data;

    data->dev = dev;
    data->last_move = -(int64_t)cfg->hold_ms;
    k_work_init_delayable(&data->work, dial_work);

    if (!device_is_ready(cfg->bus.bus)) {
        LOG_ERR("I2C bus not ready");
        return -ENODEV;
    }
    if (gated(cfg)) {
        if (!gpio_is_ready_dt(&cfg->power)) {
            return -ENODEV;
        }
        int err = gpio_pin_configure_dt(&cfg->power, GPIO_OUTPUT_INACTIVE);
        if (err) {
            return err;
        }
        bus_pm(cfg, PM_DEVICE_ACTION_SUSPEND);
    } else {
        data->powered = true;
    }
    /* A missing sensor must never stop the keyboard: the first read happens later. */
    k_work_schedule(&data->work, K_MSEC(500));
    return 0;
}

#ifdef CONFIG_PM_DEVICE
static int dial_pm(const struct device *dev, enum pm_device_action action) {
    const struct dial_config *cfg = dev->config;
    struct dial_data *data = dev->data;

    switch (action) {
    case PM_DEVICE_ACTION_SUSPEND:
        data->suspended = true;
        k_work_cancel_delayable(&data->work);
        set_fast(dev, false);
        return power(dev, !gated(cfg));
    case PM_DEVICE_ACTION_RESUME:
        data->suspended = false;
        dial_reset(&data->logic);
        k_work_schedule(&data->work, K_MSEC(cfg->watch_ms));
        return 0;
    default:
        return -ENOTSUP;
    }
}
#endif

#define DIAL(n)                                                                                    \
    BUILD_ASSERT(360 % DT_INST_PROP(n, steps_per_turn) == 0, "steps-per-turn must divide 360");    \
    BUILD_ASSERT(DT_INST_PROP(n, steps_per_turn) <= 120, "steps-per-turn is too high");            \
    static struct dial_data data_##n;                                                              \
    static const struct dial_config config_##n = {                                                 \
        .bus = I2C_DT_SPEC_INST_GET(n),                                                            \
        .power = GPIO_DT_SPEC_INST_GET_OR(n, power_gpios, {0}),                                    \
        .logic = {.steps_per_turn = DT_INST_PROP(n, steps_per_turn),                               \
                  .invert = DT_INST_PROP(n, invert),                                               \
                  .max_jump = DIAL_COUNTS / 4,                                                     \
                  .settle_samples = 5},                                                            \
        .power_up_ms = DT_INST_PROP(n, power_up_ms),                                               \
        .active_ms = DT_INST_PROP(n, active_poll_ms),                                              \
        .watch_ms = DT_INST_PROP(n, watch_poll_ms),                                                \
        .rest_ms = DT_INST_PROP(n, rest_poll_ms),                                                  \
        .hold_ms = DT_INST_PROP(n, hold_active_ms),                                                \
    };                                                                                             \
    PM_DEVICE_DT_INST_DEFINE(n, dial_pm);                                                          \
    DEVICE_DT_INST_DEFINE(n, dial_init, PM_DEVICE_DT_INST_GET(n), &data_##n, &config_##n,          \
                          POST_KERNEL, CONFIG_SENSOR_INIT_PRIORITY, &dial_api);

DT_INST_FOREACH_STATUS_OKAY(DIAL)
