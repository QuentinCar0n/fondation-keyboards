#!/usr/bin/env python3
"""Compare the pins in clavier_v2.ino with the nets of the ESP32-S3 module on the KiCad board.

    python3 command-keyboard/firmware/tests/check_pins.py

Python 3 standard library only. Reads two files, writes nothing. Exit code 1 if a pin differs.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BOARD = ROOT / "pcb" / "clavier.kicad_pcb"
SKETCH = ROOT / "firmware" / "clavier_v2" / "clavier_v2.ino"

# ESP32-S3-WROOM-1 module: pad number -> GPIO number (Espressif datasheet, pin definitions)
GPIO = {4: 4, 5: 5, 6: 6, 7: 7, 8: 15, 9: 16, 10: 17, 11: 18, 12: 8, 13: 19, 14: 20, 15: 3, 16: 46,
        17: 9, 18: 10, 19: 11, 20: 12, 21: 13, 22: 14, 23: 21, 24: 47, 25: 48, 26: 45, 27: 0, 28: 35,
        29: 36, 30: 37, 31: 38, 32: 39, 33: 40, 34: 41, 35: 42, 36: 44, 37: 43, 38: 2, 39: 1}
# Order of the BROCHE table in the sketch, as net names on the board
KEYS = ["MCU_K1", "MCU_K2", "MCU_K3", "MCU_K4", "MCU_K5", "MCU_K6",
        "MCU_A1", "MCU_A2", "MCU_A3", "MCU_A4", "MCU_ROT_SW"]


def board_pins():
    blocks = re.split(r"(?=\n\t\(footprint )", BOARD.read_text("utf-8"))
    module = next(b for b in blocks if '"Reference" "U1"' in b)
    pads = re.findall(r'\(pad "(\d+)".*?\(net (?:\d+ )?"([^"]+)"\)', module, re.S)
    return {net.strip("/"): GPIO[int(pad)] for pad, net in pads if int(pad) in GPIO}


def sketch_pins():
    text = SKETCH.read_text("utf-8")
    table = re.search(r"BROCHE\[NB_TOUCHES\] = \{([^}]+)\}", text)[1]
    pins = dict(zip(KEYS, (int(x) for x in table.split(","))))
    for net, name in (("MCU_ROT_A", "ROT_A"), ("MCU_ROT_B", "ROT_B"), ("LED_3V", "LED")):
        pins[net] = int(re.search(rf"\b{name} = (\d+)", text)[1])
    return pins


def main():
    board, sketch = board_pins(), sketch_pins()
    if len(sketch) != 14:
        print(f"ERROR expected 14 pins in the sketch, found {len(sketch)}")
        return 1
    wrong = 0
    for net, pin in sketch.items():
        ok = board.get(net) == pin
        wrong += not ok
        print(f"{'ok   ' if ok else 'WRONG'} {net:<11} sketch GPIO{pin}, board GPIO{board.get(net)}")
    print(f"{len(sketch)} pins compared, {wrong} different")
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main())
