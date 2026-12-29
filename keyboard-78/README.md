# 78-key keyboard

![78-key keyboard from above](images/top.webp)

A thin wireless keyboard: 75% Mac layout, soldered low-profile switches, a removable magnetic dial and a command layer for AI agents.

> **Status: never built.** The board is routed and the files pass the checks below. Nothing was measured on hardware. The factory files are unbuilt drafts. Read the [known issues](#known-issues) before you order anything.

| | |
|---|---|
| Keys | 78, Kailh PG1316S, soldered by reflow |
| Case | 306 x 125 mm, about 9 mm thick at the keys and 15 mm at the dial, with feet |
| Board | 296.3 x 119.4 mm with the USB tab, 2 layers, 1.0 mm |
| Controller | Raytac MDBT50Q-1MV2 (nRF52840), ZMK firmware |
| Dial | AS5600 magnetic sensor under a removable knob |
| Connection | Bluetooth, 5 devices, and USB-C |
| Battery | protected LiPo cell, about 240 mAh. About 40 days in normal use (estimated) |
| Cost of one | about 775 USD with a nylon case (estimated on 2026-12-28), plus a programming probe |

## Guides

| You want to | Read |
|---|---|
| Know the sizes, limits and power | [Specifications](docs/specifications.md) |
| Buy the parts, see the cost | [Parts list](docs/parts-list.md) and [`bom.csv`](bom.csv) |
| Understand, check and order the board | [Board](docs/board.md) |
| Print the case and caps | [Case and keycaps](docs/printing.md) |
| Build it | [Assembly guide](docs/assembly.md) |
| Compile, load and change the firmware | [Firmware](docs/firmware.md) |
| Use it | [User manual](docs/user-manual.md) |
| Test the first one | [Test plan](docs/test-plan.md) |
| Repair it | [Troubleshooting and repair](docs/troubleshooting.md) |

## Pictures

All pictures are computer renders. The legends on the caps are not in the print files.

| Dial and strip | Exploded view |
|---|---|
| ![Strip with the dial](images/strip.webp) | ![Exploded view](images/exploded.webp) |
| **Without keycaps** | **Dark version** |
| ![Switches and board without keycaps](images/inside.webp) | ![Dark version](images/dark.webp) |

![Side view](images/profile.webp)

## Known issues

Read all of these before you order. Close points 1 to 3 before you order even one board, and point 4 before you order the case.

1. **Measure one real switch.** Kailh's own drawing does not agree with itself by 0.7 mm on one contact. The position used here agrees with its bottom view. A real switch must confirm it, and also the room for the diode under it. See [before you order](docs/board.md#before-you-order).
2. **Space bar and wide keys.** No stabiliser is sold for this switch. The design uses bent steel wires under small staples. How to fit the space bar with its two wires is not proven. Build the [sample](docs/printing.md#space-bar-sample) first. The fallback with two switches has no cap file yet.
3. **Factory acceptance.** The board is long and thin, has no edge rails, and carries 78 switches. The factory must confirm in writing that it can hold and solder it. See the [ordering guide](docs/board.md#2-assembly).
4. **Print tolerance.** A 306 mm part can vary by more than the 0.3 mm gap around the board. See [case and keycaps](docs/printing.md#material).
5. **No suitable battery is sourced yet.** The listed cell is 5.0 mm thick in a 5 mm pocket, so it has no room to swell. Use a protected cell of 4 to 4.5 mm. See [battery choice](docs/parts-list.md#battery-choice).
6. **Reversed battery: no protection.** Check the polarity with a meter. There is no temperature input either. See [battery safety](docs/assembly.md#battery-safety).
7. **Charge with the switch OFF.** With the keyboard ON, the charge may never end.
8. **USB alone does not run the keyboard.** The first load needs a limited 3.7 V supply or the checked battery, and a probe that works at 1.8 V.
9. **Screws:** the case needs 18 screws, M2 x 5. Heat-set inserts do not fit.
10. **Closed cover:** the charge LED has no window and the reset button has no hole.
11. **Dial:** its sensor uses about three quarters of the battery, and may fail on a low battery.
12. **Radio:** range is not tested. A metal case blocks the antenna.
13. **Part rotations** were not checked with a factory library.

Patents and design rights were not cleared. See [inspiration](../README.md#inspiration).

## Checks

These checks ran on files, on 2026-12-28 and 2026-12-29. They do not show that the keyboard works.

| Check | Result |
|---|---|
| Electrical rules, KiCad 10.0.8 | 0 violations |
| Board rules, with comparison to the schematic | 0 violations, 0 open links, 0 differences. Three minor notices are turned off, see [board](docs/board.md#open-and-check-the-kicad-project) |
| Separate board script | 28 of 28 checks passed. It traces all 78 keys from module to switch and diode. The script is not in this repository |
| Pins of eight parts against datasheets | agree |
| Factory files against the board | Gerbers and drill files the same except dates. 183 parts agree in all lists |
| Case, board, switches and caps in the model | 62 of 62 geometry checks passed |
| Routed board against the case | no collision. The battery socket has no 3D model, so it is not covered |
| Print files | 16 of 16 STL files are closed solids |
| Firmware | compiles, and 16 dial logic tests passed on a computer |

Not tested: key feel, wide keys, Bluetooth, dial, charging, battery life, print fit, part rotations.

## Folders

| Folder | Content |
|---|---|
| [`docs`](docs) | the guides above |
| [`pcb`](pcb) | KiCad 10 project and [schematic PDF](pcb/schematic.pdf) |
| [`factory`](factory) | **draft** Gerbers, drill files, positions and assembly parts list |
| [`print`](print) | case and caps in STEP and STL, with [cap quantities](print/keycaps/quantities.json) |
| [`firmware`](firmware) | ZMK board, key map, dial driver and tests |
| [`model`](model) | complete keyboard in [STL](model/keyboard78.stl) and GLB |
| [`source`](source) | Python scripts for the layout, case, caps and model. `source/model/board_real.step` is the routed board without switch models |

Licences: see [LICENSING.md](../LICENSING.md).
