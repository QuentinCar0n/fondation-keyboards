# Specifications

[Command keyboard](../README.md) · Next: [Parts list](parts-list.md)

> Never built. No value here was measured on a real unit. The last column says where each value comes from.

## Size and mass

| | Value | From |
|---|---|---|
| Base | 152.6 x 89.8 x 42.5 mm (width, depth, height) | Print file |
| Total height, on its feet, to the top of the knob | 61.9 mm | 3D model |
| Slope | 25 degrees | Script |
| Board | 146 x 64 x 1.6 mm, corners of 5 mm | Board file |
| Factory panel | 146.1 x 87.1 mm | Gerber job file |
| Radio module past the rear board edge | 6.1 mm | Script |
| Distance between keys, side to side | 23 mm | Board file |
| Distance between the two rows | 27 mm | Board file |
| Keycap | 18 x 18 x 8.05 mm | Print file |
| Top of a keycap above the board | 18.15 mm | Calculated |
| Knob | 21 mm diameter, 19 mm high | Print file |
| Steel bar | 16 x 16 x 130 mm, 261 g | Calculated |
| Complete keyboard | About 503 g | Estimated |

## Controls

| Control | Detail |
|---|---|
| Command keys | 6: Accept, Continue, Dictate, Next chat, Stop, Refuse |
| Agent keys | 4, each with one RGB light under it |
| Dial | 30 steps for each turn, 15 pulses, with push. Endless |
| Switches | MX format, 3 or 5 pins, in hot-swap sockets, no plate |
| Socket life | 5,000 changes, from the seller page of the socket. Not tested |

The labels on the board are in French. The [user manual](user-manual.md) translates them.

## Power

| | Value | From |
|---|---|---|
| Input | USB-C, 5 V. No battery | Schematic |
| Internal supply | 3.17 V nominal (3.166 V), accepted from 3.07 to 3.27 V | Calculated |
| Regulator limit | 1 A | Datasheet |
| Lights at full power, without the firmware limit | 174 mA | Calculated |
| Lights with the firmware limit | 40 mA in total | Calculated, and tested in software on 625 light mixes |
| Peak without the light limit, radio on | About 530 mA, more than the 500 mA of a USB 2.0 port | Estimated |
| Normal current | Not known, to measure | |
| Fuse | None. See [known issue 1](../README.md#known-issues) | Schematic |

The keyboard draws 5 V through two 5.1k resistors on the USB-C connector. It asks for no other voltage.

## Connection

| | Value |
|---|---|
| Commands | Bluetooth Low Energy, as a keyboard and a mouse wheel |
| Bluetooth name | `Clavier Fondation` |
| Paired computers | One at a time |
| Pairing | Encrypted, no code to type |
| USB | Power, firmware and a serial test port. **USB sends no keys** |
| Wi-Fi | The module has it. The firmware does not use it |
| Range and delay | Not known. Targets are in the [test plan](test-plan.md) |

## Stability

All values are calculated.

| | Value |
|---|---|
| Sideways push at the top of the dial that tips it | 3.28 N |
| Same push at the top of a rear key | 3.85 N |
| Push that makes it slide, if friction is 0.5 | About 2.5 N |
| Board bending, 10 N on the worst key | 0.07 mm |
| Board bending while a switch goes in, 30 N | 0.21 mm |

## Limits of use

- For a desk, indoors. No protection against water or dust.
- No certification of any kind: no CE, no FCC, no radio test of the complete object.
- Not for safety functions. A key press can be lost or imitated by another paired keyboard.
- Working temperature: not known.
