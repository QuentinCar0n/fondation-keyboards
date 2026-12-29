# Troubleshooting and repair

[Command keyboard](../README.md) · See also: [Test points](board.md#test-points), [Recovery](firmware.md#recovery)

> Never built. These causes come from the design, not from experience. If you find another one, please [open an issue](https://github.com/QuentinCar0n/fondation-keyboards/issues/new/choose).

**Unplug USB first** for each check that is not a voltage. If something smells, smokes or gets hot, unplug it and do not connect it again before you found the cause.

## Electrical

| Symptom | Likely cause | Check | Fix |
|---|---|---|---|
| Short between 5V and GND | Solder bridge, or U2 turned | Magnifier on J1, U2, U3, U4, D1 to D4 | Remove the bridge. Turn or replace the part |
| Short between 3V2 and GND | Bridge at U1 or U3, bad capacitor | Magnifier. Lift C2, C3 or C9 one after the other | Repair the joint, replace the part |
| Supply stays at its limit | Short, or start current too high for 100 mA | Repeat the short test. Then 500 mA | Never raise the limit with a short present |
| 5V is there, 3V2 is 0 V | U3 not soldered or turned | Pads of U3, its centre pad too | Reflow or replace U3 |
| 3V2 out of 3.07 to 3.27 V | Wrong R23 or R24 | R23 is 39k, R24 is 8.2k. Measure with power off | Turn the supply off at once. Replace the resistor |
| Computer reports over-current | Start current. See [known issue 2](../README.md#known-issues) | Try a powered hub or a charger | Only a new board revision solves it |
| Regulator very hot | Lights not limited, or a load on 3V2 | Is this the original firmware? | Load it again. Find the load |

## Starting and loading

| Symptom | Likely cause | Check | Fix |
|---|---|---|---|
| Nothing on USB | Charge-only cable | Try the cable with another data device | Use a data cable |
| No light, no Bluetooth, but a serial port | Agent 4 was held, so it is in update mode | | Unplug, connect again, touch no key |
| Always in update mode | Agent 4 switch or socket stuck to GND | TP4 to TP1 must not beep | Pull the switch. Look for a bridge at JA4 |
| Load fails | Wrong port, or program busy | List the ports again | Do the [recovery](firmware.md#recovery) |
| Compile error in the Bluetooth part | Other version of the ESP32 core | `arduino-cli core list` | Install 3.3.11 |
| No text in the serial port | "USB CDC On Boot" was off | Build settings | Compile with the settings in [Build](firmware.md#build) |

## Bluetooth

| Symptom | Likely cause | Check | Fix |
|---|---|---|---|
| Not in the list of the computer | It already knows a computer | Do the lights pulse white? | Hold Accept and Refuse for 5 seconds |
| Pairs, then drops at once | An old pairing on one side | | Delete it on the computer. Do the pairing gesture. Pair again |
| Connected, but nothing happens | No app listens to the shortcuts | Set one in an app and press the key | See [the manual](user-manual.md#teach-an-app-the-shortcuts) |
| Commands get lost | Range, or metal near the rear right corner | Try at 1 m | Move the keyboard. Check that the steel bar is in its place |
| Battery shows 100% | Fixed value in the firmware | | Ignore it |

## Keys, dial and lights

Start with the [factory test](firmware.md#factory-test). It shows if the fault is in the hardware or on the computer side.

| Symptom | Likely cause | Check | Fix |
|---|---|---|---|
| One key does nothing | Bent switch pin, loose socket | Pull the switch, look at its pins | Straighten the pin. Solder the socket again |
| Same key, still nothing | Broken path | Socket pad to the 1k resistor, then to U1. See the [pin map](board.md#pin-map) | Repair the joint |
| One press gives two commands | Worn or noisy switch | Another switch in the same socket | Replace the switch |
| Wrong command | Changed code, or other keyboard layout | [Key map](firmware.md#key-map) | Correct `CODES`, or the setting in the app |
| Two steps for one click of the dial, or one for two | The encoder gives another number of changes | Turn 20 steps in the factory test | Change `PAR_CRAN` in `noyau.h` |
| Dial scrolls the wrong way | Direction not confirmed on hardware, or a scroll setting of the computer | Factory test | Swap the numbers of `ROT_A` and `ROT_B` in the sketch. The pin check then reports two differences: this is expected |
| Lights stay off | No program sends states | Factory test must show colours | See [lights from the computer](firmware.md#lights-from-the-computer) |
| All lights off in the test | U4, R25 or D4 | Signal on TP5 | D4 is first in the chain. Repair it first |
| Lights work up to one agent, then stop | The chain runs 4, 3, 2, 1 | First dark light, and the one before it | Solder or replace that light |
| Lights go off after 10 seconds | The computer stopped sending | | Send a report every few seconds |

## Case

| Symptom | Likely cause | Fix |
|---|---|---|
| Board does not drop in | Rest of a panel tab, or antenna not under the lip | File the tab. Tilt more, start at the rear |
| Something rattles | Steel bar loose | Fix it again with adhesive |
| Keyboard slides | Dusty or missing foot | Clean the desk, replace the foot |
| Keyboard rocks | Base bent during printing, or feet of different height | Check on a flat surface. Print again |
| A screw turns without end | Insert pulled out | Fit a new insert straight, or print the base again |

## Repair

Unplug USB before each repair.

**Open the keyboard.** Pull the knob straight up. The caps and switches can stay. Remove six screws with the hex key. Lift the front edge, then pull the board forward from under the rear lip.

**Switch.** Pull the cap, then the switch, with pullers. Press a new one in, straight, with its pins aligned. No soldering.

**Cap or knob.** Print one again. Single caps are in `print/`.

**Socket, encoder or connector.** Open the keyboard first. Remove the solder with braid. Do not pull a part that still holds: the pads come off. Order the same part from the [parts list](parts-list.md), then repeat the [checks without power](assembly.md#1-check-the-bare-electronics-without-power).

**Agent light.** It is a reverse mount part, seated in a hole of the board. Note its direction before you remove it. Use hot air within the limits of its [datasheet](board.md#checked-against-the-datasheets).

**Regulator or radio module.** Both have a pad underneath and need hot air. If you do not have this experience, use a repair shop or replace the board.

**After each electrical repair:** short test, limited supply, 3V2 reading, factory test. In that order.

**End of life.** Separate the board, the steel and the plastic. The board goes to electronic waste. There is no battery to remove.
