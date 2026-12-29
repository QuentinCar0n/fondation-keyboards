/* SPDX-License-Identifier: MIT */
#include "dial_logic.h"

void dial_reset(struct dial_state *s) { *s = (struct dial_state){0}; }

int dial_delta(uint16_t a, uint16_t b) {
    int d = (int)((b - a) & (DIAL_COUNTS - 1));
    return d >= DIAL_COUNTS / 2 ? d - DIAL_COUNTS : d;
}

int dial_update(const struct dial_cfg *cfg, struct dial_state *s, bool magnet, uint16_t raw) {
    if (!magnet) {
        dial_reset(s);
        return 0;
    }
    raw &= DIAL_COUNTS - 1;

    if (!s->ready) {
        /* Knob just placed: wait until the angle settles, then use it as the reference. */
        s->good++;
        s->last = raw;
        s->ready = s->good >= cfg->settle_samples;
        return 0;
    }

    int d = dial_delta(s->last, raw);
    s->last = raw;

    if (d > cfg->max_jump || d < -cfg->max_jump) {
        s->acc = 0;
        return 0;
    }

    /*
     * A step is sent only after one full step of travel since the last one, in either
     * direction. Noise around a step edge therefore cannot send +1, -1, +1.
     */
    s->acc += d * cfg->steps_per_turn;
    int steps = s->acc / DIAL_COUNTS;
    s->acc -= steps * DIAL_COUNTS;
    return cfg->invert ? -steps : steps;
}
