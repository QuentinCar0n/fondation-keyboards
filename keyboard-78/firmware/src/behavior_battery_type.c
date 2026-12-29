/*
 * Types the battery level in percent with keypad digits, which do not depend on
 * the keyboard language of the host.
 *
 * SPDX-License-Identifier: MIT
 */

#define DT_DRV_COMPAT fondation_behavior_battery_type

#include <zephyr/device.h>
#include <drivers/behavior.h>
#include <zephyr/logging/log.h>

#include <dt-bindings/zmk/keys.h>
#include <zmk/battery.h>
#include <zmk/behavior.h>
#include <zmk/behavior_queue.h>

LOG_MODULE_DECLARE(zmk, CONFIG_ZMK_LOG_LEVEL);

#define TAP_MS 15

static void type_digit(const struct zmk_behavior_binding_event *event, uint8_t digit) {
    static const uint32_t keys[] = {KP_N0, KP_N1, KP_N2, KP_N3, KP_N4,
                                    KP_N5, KP_N6, KP_N7, KP_N8, KP_N9};
    struct zmk_behavior_binding key = {
        .behavior_dev = DEVICE_DT_NAME(DT_NODELABEL(kp)),
        .param1 = keys[digit],
    };

    zmk_behavior_queue_add(event, key, true, TAP_MS);
    zmk_behavior_queue_add(event, key, false, TAP_MS);
}

static int pressed(struct zmk_behavior_binding *binding, struct zmk_behavior_binding_event event) {
    uint8_t level = zmk_battery_state_of_charge();

    if (level >= 100) {
        type_digit(&event, 1);
    }
    if (level >= 10) {
        type_digit(&event, level / 10 % 10);
    }
    type_digit(&event, level % 10);
    return ZMK_BEHAVIOR_OPAQUE;
}

static int released(struct zmk_behavior_binding *binding, struct zmk_behavior_binding_event event) {
    return ZMK_BEHAVIOR_OPAQUE;
}

static const struct behavior_driver_api api = {
    .binding_pressed = pressed,
    .binding_released = released,
#if IS_ENABLED(CONFIG_ZMK_BEHAVIOR_METADATA)
    .get_parameter_metadata = zmk_behavior_get_empty_param_metadata,
#endif
};

BEHAVIOR_DT_INST_DEFINE(0, NULL, NULL, NULL, NULL, POST_KERNEL, CONFIG_KERNEL_INIT_PRIORITY_DEFAULT,
                        &api);
