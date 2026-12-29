# Command keyboard

![Command keyboard from above](images/top.webp)

A small Bluetooth keyboard for steering AI agents: six command keys, four agent keys lit with a state colour, and a dial. USB-C supplies power. There is no battery.

> **Status: never built.** The files pass the checks listed below. Nothing has been measured on hardware.

| | |
|---|---|
| Base | 153 x 90 x 43 mm, sloped at 25 degrees |
| Board | 146 x 64 mm, 2 layers, 1.6 mm |
| Controller | ESP32-S3-WROOM-1-N8R2 |
| Switches | 10 MX, hot-swap sockets |
| Dial | EC11E encoder with push |
| Lights | 4 SK6812MINI-E |

| Keys | Exploded view | Side |
|---|---|---|
| ![Keycaps close up](images/keys.webp) | ![Exploded view](images/exploded.webp) | ![Side view](images/side.webp) |

| Parts side | Visible side |
|---|---|
| ![Board, parts side](images/pcb-parts-side.webp) | ![Board, visible side](images/pcb-visible-side.webp) |

The renders show a night blue board. KiCad shows its default green here.

## Files

| Folder | Content |
|---|---|
| `pcb` | KiCad 10 project and [schematic PDF](pcb/schematic.pdf). `clavier` is French for keyboard |
| `factory` | **Draft** panel: Gerbers, drill, assembly parts list, positions, electrical test netlist |
| `print` | Base, knob and keycaps in STEP, STL and 3MF |
| `firmware` | ESP32 program and its logic tests |
| `model` | Complete keyboard in STL and GLB |
| `source` | Python scripts (build123d) that generate the base, knob and keycaps |
| [`bom.csv`](bom.csv) | Every part, with its source |

## Checks

| Check | Result |
|---|---|
| Electrical rules | 0 errors, 6 library warnings |
| Board rules | 0 errors, 0 open links, 36 silkscreen warnings |
| Schematic against board | Identical |
| Firmware logic | 22 tests passed on a computer |
| Keycap against switch housing | No contact over 4 mm of travel, calculated |
| Tilting | Needs about 3.3 N sideways at the top of the dial, calculated |

Not tested: Bluetooth range, current, static discharge, part rotations at the factory, knob and keycap fit, heat and wear.

Known limits:

- The encoder sits on the opposite side from the other parts, so assembly is not single-sided.
- The dial body is 14.5 mm from the antenna. The recommended distance is 15 mm.
- The USB supply has no fuse.
- The radio module extends 6 mm past the board edge. The factory must confirm the panel.

## Build guide

Tools: soldering iron with an insert tip, 2 mm hex key.

1. Print one corner of the base first. Check the insert fit and the 21 mm bridge over the antenna. Then print the base upright without supports.
2. Print the knob with its head down. Print the keycaps in resin: white for commands, translucent for agents.
3. Order the board only after you have reviewed the files in `factory`. Confirm the part rotations, the reverse-mount LEDs and the overhanging module with the factory.
4. Measure the bare board. There must be no short circuit between 5V, 3V2 and GND.
5. Power the assembled board from a supply limited to 100 mA, then 500 mA. The 3V2 point must read 3.07 to 3.27 V.
6. Load the firmware over USB, as described below.
7. Melt six M3 inserts into the base, in line with the holes.
8. Glue the steel bar into its cradle. Cover its top with insulating tape. Add four feet.
9. Tilt the board by about 7 degrees, slide the antenna under the rear lip, and lower the board.
10. Tighten six M3 x 6 screws by hand, in a cross pattern. A longer screw can touch the bottom.
11. Press in ten switches, ten keycaps and the knob.

## Firmware

It was compiled with the Arduino core for ESP32, version 3.3.11.

The Fondation app does not respond to the command shortcuts yet.

1. Open `firmware/clavier_v2/clavier_v2.ino` in the Arduino IDE.
2. Select an ESP32-S3 board with 8 MB of flash.
3. Hold agent key 4 while you connect USB. This starts the update mode.
4. Upload, then reconnect USB.

Run the logic tests without hardware:

```sh
c++ -std=c++17 firmware/tests/essais.cpp -o essais && ./essais
```

| Control | Sends |
|---|---|
| Accept, Continue, Dictate, Next chat, Stop, Refuse | Ctrl + Option + Shift with F13, F16, F17, F18, F19, F20 |
| Agents 1 to 4 | Ctrl + Option + Shift with 1 to 4 |
| Dial | Mouse wheel. Push: Ctrl + Option + Shift + End |

- **Pairing:** a new keyboard is open to pairing. To pair again, hold Accept and Refuse together for 5 seconds.
- **Lights:** the computer sends four bytes in HID output report 3, one per agent. 0 is off, 1 working (blue), 2 waiting (amber), 3 finished (green), 4 stopped (red). The lights go off 10 seconds after the last report.
- **Computer side:** no program in this repository sends the light states yet.
- **Before any sale:** replace the USB identity in the Bluetooth device information with your own.

The printed labels and code comments are in French.
