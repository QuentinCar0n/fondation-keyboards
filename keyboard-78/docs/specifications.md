# Specifications, 78-key keyboard

> **Status: never built.** Every value here is drawn, calculated or read in a datasheet. Nothing was measured on a real unit.

[Overview](../README.md) · [Parts list](parts-list.md) · [Board](board.md) · [Printing](printing.md) · [Assembly](assembly.md) · [Firmware](firmware.md) · [User manual](user-manual.md) · [Test plan](test-plan.md) · [Troubleshooting](troubleshooting.md)

## Size

| Item | Value | Source |
|---|---|---|
| Case, width x depth | 306.3 x 125.3 mm | print files |
| Height at the keys, without feet | 7.3 mm | model |
| Height at the keys, with feet | 8.6 mm in the model, about 9.0 mm with the listed feet | see below |
| Height at the strip, with feet | 8.9 mm in the model | model |
| Height at the dial, with feet | 14.7 mm in the model | model |
| Board | 296.3 x 115.3 mm. 119.4 mm deep with the USB tab. 1.0 mm thick | board outline |
| Key pitch | 19.05 mm | `source/layout.json` |
| Gap between caps | 1.55 mm | `source/layout.json` |
| Weight | not known | to measure |

The model draws feet that stand out by 1.3 mm. The listed 3M SJ5302 foot is 2.2 mm high and sits in a 0.5 mm recess, so it stands out by 1.7 mm. The real keyboard would be about 0.4 mm higher than the model (calculated).

## Controls

| Item | Value |
|---|---|
| Keys | 78, on a 75% Mac layout |
| Matrix | 6 rows x 14 columns, one diode per key |
| Switch | Kailh CPG1316S01D02 (PG1316S), soldered, 1.8 mm travel. Kailh gives 60 gf tactile and 32 gf operating force, both +/- 10 |
| Switch life | 20 million presses, claimed by Kailh |
| Dial | removable magnetic knob, AS5600 sensor, 24 steps a turn, no click and no press |
| Layers | Mac, Fn, Fondation. See the [user manual](user-manual.md) |
| Power switch | slide switch in the right edge. ON is towards the user (read from the datasheet drawing, not tested) |
| Reset button | on the board, under the strip cover. The cover has no hole for it |
| Lights | one amber charge LED on the board. The strip cover has no window, so it is not visible when closed |

## Electrical

| Item | Value |
|---|---|
| Controller | Raytac MDBT50Q-1MV2 module, Nordic nRF52840 |
| Connection | Bluetooth Low Energy with 5 profiles, and USB-C 2.0 |
| USB input | 5 V through a 0.5 A resettable fuse |
| Battery | one LiPo cell, 3.7 V, with its own protection circuit. Design value 240 mAh |
| Battery pocket | 17 x 40 x 5 mm. The cell must be smaller. See [battery choice](parts-list.md#battery-choice) |
| Charger | MCP73831, 4.20 V, 100 mA. That is 0.42 C for 240 mAh |
| Charge time | about 3 hours for an empty cell (estimated: 2.4 hours at 100 mA, plus the slow end) |
| Logic supply | 3.3 V made inside the module. A blank module gives 1.8 V |
| Dial supply | switched by a transistor. The sensor uses up to 6.5 mA when on |

The value `LiPo 1S 300 mAh` printed on J2 in the schematic is an old target. The cells found for this pocket hold 240 to 250 mAh.

## Battery life

These are estimates from published currents, with 80% of the cell used. Repeat them with `python3 firmware/battery.py 240` or `300`, from the `keyboard-78` folder.

| Use | 240 mAh | 300 mAh |
|---|---|---|
| Light: 3 h active, 2 h idle a day | 67 days | 81 days |
| Normal: 5 h active, 3.5 h idle a day | 40 days | 49 days |
| Heavy: 10 h active, 3 h idle a day | 21 days | 26 days |

The dial sensor takes about three quarters of the energy in normal use. The keyboard sleeps after 30 minutes without a key or dial move, but not while USB is connected.

## Limits you must know

- **Reversed battery: no protection.** A cell with plus and minus swapped can destroy the charger and the module.
- **No battery temperature input.** The charger cannot stop when the cell is hot. Charge between 0 and 45 C, or the narrower range of your cell, and stay in the room.
- **Charge with the power switch OFF.** The charger ends when the current falls to about 7.5 mA. A running keyboard can use more than that, so the charge may never end. There is no timer.
- **USB alone does not run the keyboard.** The module takes its power from the battery side, through the power switch. USB data needs the switch ON.
- **The dial may fail on a low battery.** The sensor needs 3.0 V. Below about 3.3 V on the cell its supply is too low (calculated). Keys and radio should go on.
- **Radio power:** do not raise it above +4 dBm in the firmware. Above that the module may supply only 5 mA to other parts, and the dial needs up to 6.5 mA.
- **Metal case:** aluminium blocks the antenna at the right edge. It needs a plastic window. No file with a window exists.
- **No certificate.** The module may have its own radio approvals. The finished keyboard has none, and no electrical, battery or radio test was done.

## Bending of the case, calculated

Load of 5 N, a very firm press, with typical low material values. No creep and no heat are included. Run `source/model/stiffness.py` to repeat it.

| Place | Nylon | Resin |
|---|---|---|
| Between feet, along the length | 0.26 mm | 0.19 mm |
| Between feet, front to back | 0.15 mm | 0.14 mm |
| Same, without the three middle feet | 1.18 mm | 1.11 mm |
| Board between two tray ribs | 0.006 mm | 0.006 mm |

## Not measured

Key feel, space bar and wide keys, radio range, dial accuracy, charge current and heat, battery life, print fit, warping, height and weight. The [test plan](test-plan.md) covers them.
