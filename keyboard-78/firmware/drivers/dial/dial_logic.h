/*
 * Dial angle to step logic. Plain C, no Zephyr: tested natively in tests/.
 * SPDX-License-Identifier: MIT
 */
#pragma once

#include <stdbool.h>
#include <stdint.h>

#define DIAL_COUNTS 4096 /* AS5600: 12 bit angle, one turn */

struct dial_cfg {
    uint8_t steps_per_turn; /* 1..128 */
    bool invert;
    uint16_t max_jump;      /* a larger move between two samples is not a hand: start again */
    uint8_t settle_samples; /* good samples needed after the knob comes back */
};

struct dial_state {
    bool ready;    /* a reference angle exists */
    uint8_t good;  /* good samples since the knob came back */
    uint16_t last; /* previous angle */
    int32_t acc;   /* angle since the last step, in counts * steps_per_turn */
};

void dial_reset(struct dial_state *s);

/* One sample. Returns steps: positive when the angle grows, unless inverted. */
int dial_update(const struct dial_cfg *cfg, struct dial_state *s, bool magnet, uint16_t raw);

/* Shortest signed move from a to b, across zero if needed: -2048..2047. */
int dial_delta(uint16_t a, uint16_t b);
