# 78-key keyboard

![78-key keyboard from above](images/top.webp)

A thin wireless keyboard: 75% Mac layout, soldered low-profile switches, a removable magnetic dial and a command layer for AI agents.

> **Status: never built.** The board is routed and the files pass the checks listed below. Nothing has been measured on hardware. The factory files are drafts: read the [main risks](#main-risks) before you order anything.

| | |
|---|---|
| Case | 306 x 125 mm, 8.6 mm thick at the keys, about 15 mm high with feet and dial |
| Board | 296 x 115 mm, 2 layers, 1.0 mm |
| Controller | Raytac MDBT50Q-1MV2 (nRF52840) |
| Switches | Kailh PG1316S, soldered |
| Dial | AS5600 magnetic sensor under a removable knob |
| Connection | Bluetooth and USB-C |
| Battery | LiPo, 17 x 40 x 5 mm pocket |

| Dial and strip | Exploded view |
|---|---|
| ![Strip with the dial](images/strip.webp) | ![Exploded view](images/exploded.webp) |
| **Without keycaps** | **Dark version** |
| ![Switches and board](images/inside.webp) | ![Dark version](images/dark.webp) |

![Side view](images/profile.webp)

| Parts side | Back |
|---|---|
| ![Board, parts side](images/pcb-parts-side.webp) | ![Board, back](images/pcb-back.webp) |

## Files

| Folder | Content |
|---|---|
| `pcb` | KiCad 10 project and [schematic PDF](pcb/schematic.pdf) |
| `factory` | **Draft** Gerbers, drill files, positions and assembly parts list |
| `print/case` | Tray, frame, strip cover and knob in STEP and STL. `split` files fit smaller printers |
| `print/keycaps` | One file per size, with [quantities](print/keycaps/quantities.json) |
| `firmware` | ZMK board, keymap, dial driver and tests |
| `model` | Complete keyboard in STL and GLB |
| `source` | Python scripts (CadQuery) for the layout, case, keycaps and model. `source/model/board_real.step` is the routed board exported from KiCad, without the switch models |
| [`bom.csv`](bom.csv) | Parts with prices and sources, without freight, duty or tax |

In `bom.csv`, `seen` means read on the shop page. `search extract` means shown by a search engine only. `estimated` means calculated.

## Checks

| Check | Result |
|---|---|
| Electrical rules | 0 errors |
| Schematic against board | Same parts and nets |
| Board rules | 0 errors, 0 warnings, 0 open links. Three minor notices are turned off: footprint filters, track not centred on via, tuning profiles |
| Separate board script | 28 of 28 checks passed. It traces all 78 keys from the radio module through switch and diode |
| Case, board, switches and caps against each other | 62 of 62 geometry checks passed |
| Routed board against the case | No collision. The battery connector has no 3D model, so it is not covered |
| Firmware | Compiles. 16 dial logic tests passed on a computer |

The board has 183 fitted parts, 1068 tracks and 413 vias.

Not tested: key feel, wide keys, Bluetooth, dial, charging, battery life, print fit, part rotations at the factory.

### Main risks

- **Switch footprint:** the Kailh drawing puts one contact at +2.5 mm. The marbastlib footprint used here puts it at +1.8 mm. Measure one real switch before you order boards.
- **Space bar and wide keys:** no stabiliser is sold for this switch. The design uses bent steel wire held by small staples. Build a test sample first.
- **Pinouts to confirm:** the AS5600, PCM12, AO3401A and JST SUR datasheets were not checked. The AS5600 pinout was written from memory.
- **Parts list:** part numbers, stock and rotations in `factory/bom-assembly.csv` were not checked with a shop.
- **Reflow:** 78 switches on a 296 mm board, 1.0 mm thick, can warp. Try one or two switches first.
- **Battery:** makers do not agree on wire polarity. The board has no temperature input, so the cell needs its own protection circuit.
- **Power switch:** the ON direction is assumed from the pad order.
- **Radio:** range is not tested. An aluminium case blocks the antenna and needs a plastic window.
- **Dial:** its sensor uses most of the battery. The estimate is 40 to 49 days in normal use.

## Build guide

This is the planned order. Nobody has followed it yet.

1. Close the open points above: measure one switch, read the four datasheets, check every part number.
2. Build the space bar sample: one space bar, its wires, staples and one switch on a small test board.
3. Run the KiCad checks, review the board, then export your own factory files.
4. Print the tray, frame, strip cover and knob in MJF nylon or resin, and the 78 keycaps. Legends are not part of the print files.
5. Have the board assembled by reflow. The switches are surface-mount parts and cannot be soldered with an iron.
6. Test every key before anything else goes on. A bad switch needs hot air.
7. Solder the wire staples from below. The wire must stay under 0.6 mm below the board.
8. Load a bootloader through the test pads, as described below, then the firmware over USB.
9. Clip the 0.8 mm steel wires into the caps of 1.5u and more. Put each tip under its staple, then press the cap on. Press on the other caps.
10. Place the board in the tray, then the protected LiPo cell in its well. Check polarity with a meter before the first connection.
11. Glue the magnet into the knob: 6 x 2.5 mm, magnetised across its diameter.
12. Close the frame, then the strip cover, with M2 x 4 screws from below. Fit the knob.
13. Stick on nine feet: six near the edges and three on the centre line. The centre ones stop the case from bending.

## Firmware

The firmware uses ZMK v0.3.0. `firmware/build.sh` builds it in a prepared ZMK workspace:

```sh
ZK=/path/to/workspace firmware/build.sh
```

The workspace needs `venv` (Python with west), `zephyr-sdk-0.16.9` and `ws/zmk`.

The radio module is sold blank, so the first load needs an SWD probe:

1. Connect TP1 (SWDIO), TP2 (SWDCLK), TP3 (reset), TP4 (supply) and TP5 (ground).
2. Set the probe to the board voltage. A blank module gives 1.8 V, not 3.3 V.
3. Write an Adafruit nRF52 bootloader built with SoftDevice S140 version 6. The closest target is `raytac_mdbt50q_rx`. This step is not tested.
4. Press reset twice, then copy the UF2 file to the USB drive that appears.
5. Measure 3.3 V on TP4 before you continue.

Layers:

- **Mac:** normal keys, media keys on the top row, volume on the dial.
- **Fn, held:** F1 to F12, Bluetooth profiles on 1 to 5, brightness on the dial.
- **Fondation, held (top right key):** Enter accepts, Delete refuses, Space continues, Tab opens the next chat, Esc stops, D dictates, 1 to 4 select an agent, and the dial scrolls.

The command layer uses the same shortcuts as the [command keyboard](../command-keyboard/README.md#firmware). The Fondation app does not respond to these shortcuts yet.
