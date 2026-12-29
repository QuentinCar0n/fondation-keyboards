# Command keyboard

![Command keyboard from above, with six white command keys, four lit agent keys and a dial](images/top.webp)

A small Bluetooth keyboard for steering AI agents: six command keys, four agent keys lit with a state colour, and a dial. USB-C supplies the power. There is no battery.

> **Status: never built.** These are design files. The checks below ran on files, not on hardware. The factory files are unbuilt drafts. Read the [known issues](#known-issues) before you order anything.

| | |
|---|---|
| Base | 152.6 x 89.8 x 42.5 mm, sloped at 25 degrees |
| Board | 146 x 64 mm, 2 layers, 1.6 mm, night blue |
| Controller | ESP32-S3-WROOM-1-N8R2 |
| Keys | 10 MX switches in hot-swap sockets |
| Dial | EC11E encoder with push |
| Lights | 4 SK6812MINI-E under the agent keys |
| Known cost | About 36 USD each for ten, without the bare board, shipping and tax. See the [cost summary](docs/parts-list.md#cost-summary) |

All values are in the [specifications](docs/specifications.md). All pictures are computer renders.

| Keys | Exploded view | Side |
|---|---|---|
| ![Keycaps close up, with frosted agent keys lit in four colours](images/keys.webp) | ![Exploded view: caps, switches, board, steel bar, base and feet](images/exploded.webp) | ![Side view showing the 25 degree slope](images/side.webp) |

## Guides

Read them in this order for a first build.

| Guide | What it gives you |
|---|---|
| [Specifications](docs/specifications.md) | Sizes, power, controls, limits, and what is only calculated |
| [Parts list](docs/parts-list.md) | Part numbers, shops, prices, alternatives, tools |
| [Printing](docs/printing.md) | Base, knob and caps. **Do this first** |
| [Board](docs/board.md) | Schematic, pin map, test points, how to order |
| [Assembly](docs/assembly.md) | Electrical checks, then the build in pictures |
| [Firmware](docs/firmware.md) | Build, load, recover, change the keys |
| [User manual](docs/user-manual.md) | Pair and use the keyboard |
| [Test plan](docs/test-plan.md) | Numbered tests for the first prototype |
| [Troubleshooting](docs/troubleshooting.md) | Symptoms, checks and repair |

## Folders

| Folder | Content |
|---|---|
| `pcb` | KiCad 10 project and [schematic PDF](pcb/schematic.pdf). `clavier` is French for keyboard |
| `factory` | **Draft** panel: Gerbers, drill, assembly parts list, positions, electrical test netlist |
| `print` | Base, knob and keycaps in STEP, STL and 3MF |
| `firmware` | ESP32 program and its tests |
| `model` | Complete keyboard in [STL](model/command-keyboard.stl) and GLB, to look at |
| `source` | Python scripts that generate the base, knob and keycaps |
| [`bom.csv`](bom.csv) | Every part, for a machine to read |

## Checks

Run on 2026-12-29 on a clean copy.

| Check | Result |
|---|---|
| Electrical rules, KiCad 10.0.8 | 0 errors. 6 warnings remain: a symbol differs from its library copy |
| Board rules, same tool | 0 errors, 0 open links. 36 silkscreen warnings remain, and [14 checks are off in the project](docs/board.md#what-the-rule-check-does-not-look-at) |
| Schematic against board | 0 differences |
| Parts list against assembly list, positions, board and panel | 60 parts, 0 differences |
| Gerbers and drill files against a new export of the panel | Identical, except the date |
| Firmware | Compiles. 22 logic tests pass, and 14 pins equal the board |
| Print files | All closed solids. The published scripts give the same sizes and volumes |
| Keycap against a simplified switch housing | No contact over 4 mm of travel, calculated |

"0 errors" means that the tool found no broken rule. It does not mean that the board works.

Not tested: everything that needs a real unit. That includes Bluetooth range, current, static discharge, part rotations at the factory, the fit of the knob and caps, heat and wear.

## Known issues

No wiring or footprint fault that blocks the board was found on paper.

| N | Issue | Level | Fix |
|---|---|---|---|
| 1 | **No fuse on 5 V.** USB power goes straight to the regulator, the light driver and the lights. A short relies on the limit of the computer or charger | Risk | This revision: measure 5V to GND before you plug in, and use a limited supply for the first power-up. Next revision: a resettable fuse of 0.75 A or more after U2, for example 0805L075 |
| 2 | **Inrush.** The 5 V side holds 6.2 uF, below the USB limit of 10 uF. The regulator then charges 30 uF more. Not measured | Small risk | If a computer reports over-current: next revision with a slower regulator start or less capacitance |
| 3 | Agent 4 uses GPIO0, the boot pin. Held while you connect USB, it starts the update mode, not the keyboard | By design | Do not hold Agent 4 while plugging in. This is also the [recovery](docs/firmware.md#recovery) method |
| 4 | 32 silkscreen lines are 0.10 or 0.14 mm from a pad, and the factory lists 0.15 mm. 4 cross the board edge | Cosmetic | None needed. The factory clips the ink |
| 5 | The project file turns 14 board checks off, so "0 errors" does not cover them | Note | [The list and a run with them on](docs/board.md#what-the-rule-check-does-not-look-at) |
| 6 | **Regulator heat.** At 0.5 A it loses 0.92 W, about 73 C of rise, calculated. Bluetooth at 9 dBm gives about 0.37 W | Note | Keep the light limit in the firmware. Do not turn Wi-Fi on without a new heat check |
| 7 | The encoder sits on the opposite side from all other parts | Note | Order Standard assembly, or solder the encoder by hand |
| 8 | The radio module passes the board edge by 6.1 mm, in a cut-out of the panel rail with about 2.5 mm of air | Not confirmed | Ask the factory in writing before you pay |
| 9 | **The pairing gesture also sends commands.** Holding Accept and Refuse sends both shortcuts at once, before the 5 seconds are over | Firmware fault | Until it is fixed: close any app that listens to these shortcuts before you pair |
| 10 | Pairing has no code and no time limit. While the keys pulse white, any nearby computer can pair first | Risk | Pair at once after the first power-up, and check that your computer is the one connected |
| 11 | The computer may show a battery at 100%. There is no battery | Firmware fault | Ignore it |
| 12 | The dial body is 14.5 mm from the antenna. 15 mm is recommended | Risk | Measure the range in the [test plan](docs/test-plan.md) |
| 13 | The board surface is open. Static discharge is not tested | Risk | Touch grounded metal before you work inside |
| 14 | The Bluetooth identity uses the vendor number of Espressif, 0x303A | Note | Use your own before any sale |
| 15 | The script that made the panel is not published. After a board change, the panel must be made again by hand | Gap | [How to change the board](docs/board.md#change-the-board) |
| 16 | The listed steel bar is 5/8 inch (15.875 mm). The base was drawn for 16 mm | Small risk | Calculated: the ribs still touch it. Hold the bar with adhesive too |
| 17 | The board labels use the font Avenir Next, which comes with macOS. On Linux or Windows KiCad draws another font, and one label can break the line width rule | Note | The published Gerbers are right. On another system, choose the KiCad font for the labels before you export |

## Open choices

This repository documents the recommended version. Three choices are not final:

1. **Version.** Recommended: six command keys, four lit agent keys and a dial. The other way is a simple version with six keys only. It is not published.
2. **Keycaps.** Recommended: our own "Galet" caps printed in resin. The other way is DSA caps from a shop.
3. **Order of work.** The advice is to print the base and the knob first, before any board is ordered.

Fixed: the night blue board, USB-C power with Bluetooth commands, and switches that change by hand.
