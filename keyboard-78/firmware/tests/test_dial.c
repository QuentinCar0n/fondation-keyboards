/* Native test of the dial logic. Run with tests/run.sh */
#include <stdio.h>
#include <stdlib.h>
#include "../drivers/dial/dial_logic.h"

static int failed, total;
#define CHECK(name, cond) do { total++; int pass_ = !!(cond); failed += !pass_; \
    printf("%s %s\n", pass_ ? "PASS" : "FAIL", name); } while (0)

static const struct dial_cfg CFG = {.steps_per_turn = 24, .max_jump = 1024, .settle_samples = 3};
static struct dial_state s;

static void place(const struct dial_cfg *c, int a) {
    dial_reset(&s);
    for (int i = 0; i < c->settle_samples; i++) dial_update(c, &s, true, a & 4095);
}
/* Turn from a by `move` counts, `inc` counts per sample. */
static int turn(const struct dial_cfg *c, int a, int move, int inc) {
    int sum = 0, dir = move < 0 ? -1 : 1;
    for (int p = inc; p < abs(move) + inc; p += inc) {
        int q = p > abs(move) ? abs(move) : p;
        sum += dial_update(c, &s, true, (a + dir * q) & 4095);
    }
    return sum;
}

int main(void) {
    CHECK("delta across zero, up", dial_delta(4090, 5) == 11);
    CHECK("delta across zero, down", dial_delta(5, 4090) == -11);
    CHECK("delta zero", dial_delta(77, 77) == 0);

    int sum = 0;
    dial_reset(&s);
    for (int i = 0; i < 100; i++) sum += abs(dial_update(&CFG, &s, true, 3000));
    CHECK("start at any angle sends nothing", sum == 0);

    int ok = 1;
    for (int start = 0; start < 4096; start += 37)
        for (int inc = 1; inc <= 1000; inc = inc * 3 + 1) {
            place(&CFG, start); ok &= turn(&CFG, start, 4096, inc) == 24;
            place(&CFG, start); ok &= turn(&CFG, start, -4096, inc) == -24;
        }
    CHECK("one turn = 24 steps, both ways, every start and speed", ok);

    place(&CFG, 100);
    CHECK("ten turns do not drift", turn(&CFG, 100, 40960, 13) == 240);
    CHECK("back to the start gives the same count", turn(&CFG, 100, -40960, 13) == -240);

    struct dial_cfg inv = CFG; inv.invert = true;
    place(&inv, 0);
    CHECK("inverted direction", turn(&inv, 0, 4096, 20) == -24);

    /* Noise of +-20 counts (AS5600 rms noise is under 1 count) at every rest angle. */
    srand(1); ok = 1;
    for (int a = 0; a < 4096; a++) {
        place(&CFG, a);
        for (int i = 0; i < 60; i++) ok &= dial_update(&CFG, &s, true, (a + rand() % 41 - 20) & 4095) == 0;
    }
    CHECK("noise at rest sends nothing", ok);

    /* Noise exactly on a step edge: at most the one step that was reached. */
    place(&CFG, 0); sum = turn(&CFG, 0, 171, 9); int changes = 0;
    for (int i = 0; i < 1000; i++) changes += abs(dial_update(&CFG, &s, true, 171 + rand() % 41 - 20));
    CHECK("no chatter on a step edge", sum == 1 && changes == 0);

    /* Slow turn with noise keeps the direction. */
    place(&CFG, 0); sum = 0; int neg = 0;
    for (int p = 0; p <= 4096 + 40; p++) {
        int r = dial_update(&CFG, &s, true, (p + rand() % 21 - 10) & 4095);
        sum += r; neg += r < 0;
    }
    CHECK("slow noisy turn: 24 steps, none backwards", sum == 24 && neg == 0);

    /* Knob removed, then put back at another angle. */
    place(&CFG, 500); sum = 0;
    for (int i = 0; i < 50; i++) sum += abs(dial_update(&CFG, &s, false, rand() & 4095));
    for (int i = 0; i < 50; i++) sum += abs(dial_update(&CFG, &s, true, 2900));
    CHECK("knob off, random angles, knob back: nothing sent", sum == 0);
    CHECK("dial works again after the knob is back", turn(&CFG, 2900, 1024, 15) == 6);

    /* Bad sample in the middle: no burst. */
    place(&CFG, 0);
    sum = abs(dial_update(&CFG, &s, true, 2000)) + abs(dial_update(&CFG, &s, true, 2001));
    CHECK("impossible jump is ignored", sum == 0);

    place(&CFG, 0);
    CHECK("one fast sample of 1000 counts gives 5 steps", dial_update(&CFG, &s, true, 1000) == 5);

    ok = 1;
    for (int n = 1; n <= 128; n++) {
        struct dial_cfg c = CFG; c.steps_per_turn = n;
        place(&c, 9); ok &= turn(&c, 9, 4096, 31) == n;
    }
    CHECK("any step count from 1 to 128", ok);

    printf("%d checks, %d failed\n", total, failed);
    return failed != 0;
}
