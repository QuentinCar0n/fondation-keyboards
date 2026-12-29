# 78-key keyboard

![78-key keyboard from above](images/top.webp)

A thin wireless keyboard: 75% Mac layout, soldered low-profile switches, a removable magnetic dial and a command layer for AI agents.

> **Status: work in progress, never built.** Board routing is not finished: 46 open links and 1 short circuit remain. Do not order this board. There are no Gerbers for this reason.

| | |
|---|---|
| Case | 306 x 125 mm, about 15 mm high with feet and dial |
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

| Parts side, unfinished | Back, unfinished |
|---|---|
| ![Board, parts side](images/pcb-parts-side.webp) | ![Board, back](images/pcb-back.webp) |

## Files

| Folder | Content |
|---|---|
| `pcb` | KiCad 10 project, **unfinished**, and [schematic PDF](pcb/schematic.pdf) |
| `print/case` | Tray, frame, strip cover and knob in STEP and STL. `split` files fit smaller printers |
| `print/keycaps` | One file per size, with [quantities](print/keycaps/quantities.json) |
| `firmware` | ZMK board, keymap, dial driver and tests |
| `model` | Complete keyboard in STL and GLB |
| `source` | Python scripts (CadQuery) for the layout, case, keycaps and model |
| [`bom.csv`](bom.csv) | Parts with prices and sources, without freight, duty or tax |

In `bom.csv`, `seen` means read on the shop page. `search extract` means shown by a search engine only. `estimated` means calculated.

## Checks

| Check | Result |
|---|---|
| Electrical rules | 0 errors |
| Schematic against board | Same parts and nets |
| Board rules | **Failed:** 46 open links, 1 short circuit, 182 thermal relief errors |
| Case, board, switches and caps against each other | 62 of 62 geometry checks passed |
| Firmware | Compiles. 16 dial logic tests passed on a computer |

Not tested: key feel, wide keys, Bluetooth, dial, charging, battery life, print fit.

Main risks:

- **Space bar and wide keys:** no stabiliser is sold for this switch. The design uses bent steel wire held by small staples. Build a test sample first.
- **Dial:** its sensor uses most of the battery. The estimate is 49 days in normal use, against 197 days without it.
- **Antenna:** an aluminium case needs a plastic window.

## Build guide

This is the planned order. It cannot be followed to the end until the board is routed.

1. Make the space bar sample: one space bar, its wires, staples and switches on a small test board.
2. Finish the routing, run the KiCad checks and review the board. Only then export factory files.
3. Print the tray, frame, strip cover and knob in MJF nylon or resin.
4. Print the 78 keycaps. Legends are not part of the print files.
5. Have the board assembled by reflow. The switches are surface-mount parts.
6. Fit the wire staples and the anti-tilt wires.
7. Load a bootloader through the test pads, as described below. Then test every key, USB and the dial.
8. Connect a protected LiPo cell. Check its polarity first. A 4 mm cell leaves room for swelling in the 5 mm pocket.
9. Place the board in the tray, then add the frame and the strip cover. Fix them from below with M2 x 4 screws.
10. Press on the keycaps. Glue the 6 x 2.5 mm diametric magnet into the knob, then fit the knob and feet.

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

The command layer uses the same shortcuts as the [command keyboard](../command-keyboard/README.md#firmware).
