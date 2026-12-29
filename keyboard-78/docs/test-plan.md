# First prototype test plan, 78-key keyboard

> **Status: no test on this page was ever done.** Limits come from datasheets, the model or a choice. The last column says which. Fill in the empty column and share it in a [build report](https://github.com/QuentinCar0n/fondation-keyboards/issues/new/choose).

[Overview](../README.md) · [Board](board.md) · [Assembly](assembly.md) · [Troubleshooting](troubleshooting.md)

Note the board number, date, room temperature and firmware version. Stop at the first failure in tests 1 to 14. Do tests 10 to 12 when the battery is fitted (assembly step 8).

## Before the board order

| No. | Test | Pass limit | Result | Source |
|---|---|---|---|---|
| 1 | Lay a real PG1316S on a 100% print of the land pattern | each contact on its own pad, no contact near the other pad | | choice |
| 2 | Press the switch over a 1N4148WT-7 | full travel of 1.6 mm or more, no hard touch | | Kailh: 1.8 +/- 0.2 mm |
| 3 | Print one 1u cap and press it on the switch | clicks, stays when turned over, comes off by hand | | choice |
| 4 | Space bar sample, 100 presses at left, centre and right | works each time, comes back up, no wire falls out | | choice |

## Board alone

| No. | Test | Pass limit | Result | Source |
|---|---|---|---|---|
| 5 | Size and flatness on a flat plate | 296.3 x 119.4 mm, 1.0 mm. Gap below 1 mm | | files, gap is a choice |
| 6 | Resistance checks of [assembly step 3](assembly.md#3-check-for-shorts) | no short | | choice |
| 7 | 3.7 V, 100 mA limit on TP6 and TP7, switch OFF, no USB | current below 1 mA | | choice |
| 8 | Same, switch ON, blank module | TP4 about 1.8 V, no part warm | | nRF52840 data |
| 9 | After the first start of the keyboard firmware | TP4 3.0 to 3.5 V, with TP6 at 3.7 V or more | | nRF52840: 3.3 V, -10 to +5% |
| 10 | Battery polarity at the plug, before connection | positive on J2 pad 1, 3.0 to 4.2 V | | board |
| 11 | Charge with the switch OFF, current in the battery wire | 85 to 115 mA with a cell between 3.0 and 4.0 V | | charger set to 100 mA. Range is a choice |
| 12 | Full charge with the switch OFF, never alone | ends by itself, 4.15 to 4.25 V. Cell and U3 stay below 45 C | | charger: 4.17 to 4.23 V |
| 13 | All 78 switches, 10 presses each | one letter for each press, none doubled or missing | | choice |
| 14 | Hold 3 keys of different rows, 10 combinations | all three seen, no extra key | | one diode for each key |

## Dial, layers and connection

| No. | Test | Pass limit | Result | Source |
|---|---|---|---|---|
| 15 | Turn the knob one turn clockwise, then back | 24 steps up, 24 steps down, +/- 1 | | firmware |
| 16 | Leave the knob still for 10 minutes | no step | | choice |
| 17 | Lift and replace the knob 10 times | no step, or note how many | | firmware |
| 18 | Dial with the cell at 3.4 V, 3.3 V and 3.2 V | note the voltage at which it fails | | sensor needs 3.0 V |
| 19 | Every key of the Fn and Fondation layers | as in the [user manual](user-manual.md#key-map) | | firmware |
| 20 | Fn + 0 and Fn + `` ` ``, short press and 1.5 s | only the long press acts | | firmware |
| 21 | Pair five devices, change between them | each connects again by itself | | firmware |
| 22 | Bluetooth at 1, 3, 5 and 10 m, 500 characters each | none lost or repeated up to 5 m | | choice |
| 23 | Same at 1 m with the hand over the right edge | none lost | | choice |
| 24 | USB in, switch ON, then change USB and Bluetooth | keys arrive only where chosen | | firmware |
| 25 | 3.3 V rail on an oscilloscope while the dial starts | note the dip. Calculated: 0.6 V | | calculation |

## Power

| No. | Test | Pass limit | Result | Source |
|---|---|---|---|---|
| 26 | Average current while typing, idle and in sleep | note it. Estimate: 4.8 mAh a day in normal use | | `firmware/battery.py` |
| 27 | Leave it 31 minutes, then press a key | it sleeps, then wakes and connects | | firmware |
| 28 | Charge with the switch ON, never alone, 4 hours at most | note whether the charge ends | | known issue |

## Case

| No. | Test | Pass limit | Result | Source |
|---|---|---|---|---|
| 29 | Gap at each corner on a flat table | below 0.5 mm | | choice |
| 30 | Press with 5 N at the middle of the space bar and of the H key | underside does not touch the table | | calculated bend 0.26 mm |
| 31 | Cap to cap and cap to frame | nothing rubs over the whole travel | | model |
| 32 | Wide caps: press left, centre and right end | key works at each place, no sticking | | choice |
| 33 | Cover over the battery | closes without force, with free room above the cell | | model: 0.2 mm |
| 34 | 18 screws in and out 3 times | none strips | | choice |
| 35 | Height with feet, and weight | note them. Calculated height at the keys: 9.0 mm | | calculation |
| 36 | 1000 presses on Space, Return and left Shift | still works, wire still in place | | choice |

## Decision

- **Go on** only if tests 1 to 14 pass.
- **Change the board** if test 1, 2, 9, 11 or 12 fails.
- **Change the caps or wires** if test 4, 32 or 36 fails.
- Passing all tests on one unit does not make it a certified product.
