#!/usr/bin/env python3
"""Battery life ESTIMATE. Published currents only, nothing was measured on this keyboard.
Usage: python3 battery.py [cell in mAh]"""
import sys

CELL_MAH = 300      # pcb/pinmap.json: about 300 mAh. The cell in the parts list is 240 mAh
USABLE = 0.80       # ZMK power profiler uses 0.85 +-0.05
# microamps. LDO supply, so battery current = load current.
LINK = 23           # ZMK docs/src/data/power.js: idle host connection, measured on nRF52840
KEY_DOWN = 315      # same file: extra while a key is held
BOARD = 15          # assumed: REG0, RC clock calibration, charger leakage
SLEEP = 5           # assumed: nRF52840 System OFF is about 0.4, plus leakage
SENSOR = 6500       # AS5600 datasheet, normal mode, maximum
ON_MS = 13          # 12 ms power up + read
SELF = 0.05 / 30    # of the cell each day: 5 % a month as in the ZMK profiler


def days(active_h, idle_h, key_down, dial_h, sensor=SENSOR, cell=CELL_MAH, watch_ms=150, rest_ms=500):
    watch = sensor * ON_MS / (ON_MS + watch_ms)
    rest = sensor * ON_MS / (ON_MS + rest_ms)
    mah = (active_h * (LINK + BOARD + KEY_DOWN * key_down + watch)
           + idle_h * (LINK + BOARD + rest)
           + dial_h * sensor
           + (24 - active_h - idle_h) * SLEEP) / 1000 + SELF * cell
    return mah, cell * USABLE / mah


CASES = {
    "light: 3 h active, 2 h idle, dial 2 min": (3, 2, 0.10, 2 / 60),
    "normal: 5 h active, 3.5 h idle, dial 5 min": (5, 3.5, 0.20, 5 / 60),
    "heavy: 10 h active, 3 h idle, dial 15 min": (10, 3, 0.30, 15 / 60),
}

if __name__ == "__main__":
    cell = float(sys.argv[1]) if len(sys.argv) > 1 else CELL_MAH
    print(f"Cell {cell:g} mAh, {USABLE:.0%} used")
    for name, c in CASES.items():
        print("{:45} {:5.2f} mAh a day, about {:3.0f} days".format(name, *days(*c, cell=cell)))
    print("{:45} {:5.2f} mAh a day, about {:3.0f} days".format(
        "normal, dial sensor removed", *days(5, 3.5, 0.20, 0, sensor=0, cell=cell)))
