# Troubleshooting and repair, 78-key keyboard

> **Status: never built.** This list comes from the design, not from experience. Tell us what you find in an [issue](https://github.com/QuentinCar0n/fondation-keyboards/issues).

[Overview](../README.md) · [Board](board.md) · [Assembly](assembly.md) · [Firmware](firmware.md) · [User manual](user-manual.md)

**Hot, swollen or smelling battery: stop.** Disconnect USB, set the switch to OFF and follow [battery safety](assembly.md#battery-safety).

## Power and first load

| Symptom | Likely cause | Check | Fix |
|---|---|---|---|
| Supply limits at once | short, or plus and minus swapped | turn off, [check for shorts](assembly.md#3-check-for-shorts) | remove the solder bridge, change the damaged part |
| TP4 reads 0 V | switch OFF, no power on TP6, bad joint at U1 | 3.7 V on TP6? On SW1 pad 1? | set ON (towards you), repair the joint |
| TP4 reads 1.8 V | blank module, or only the bootloader has run | normal before the keyboard firmware starts | load the firmware and let it start once |
| TP4 stays at 1.8 V with firmware | the 3.3 V setting was not written | read the chip with the probe | load again. See [firmware](firmware.md) |
| Probe does not find the chip | no power, wrong probe, wires swapped | TP4 has 1.8 V? Probe accepts 1.8 V? D and C correct? | power by TP6 and TP7, use the listed probe, use SWD and not the reset pin |
| USB drive does not appear | switch OFF, no bootloader, cable for charge only | other cable, switch ON | load the bootloader by the probe |
| Reset button does nothing | blank chip: the reset pin is set by software | bootloader loaded? | load it by the probe |
| Nothing on USB, but it charges | power switch OFF | | set it ON |

## Battery

| Symptom | Likely cause | Check | Fix |
|---|---|---|---|
| Does not charge | reversed or empty cell, fuse open, bad plug | 5 V on F1 pad 2? 4.2 V or cell voltage on TP6? | check polarity first, then the lead, then U3 |
| Charge never ends | keyboard ON while it charges | switch position | switch OFF to charge. Do not leave it alone |
| Very empty cell does not recover | below about 2.8 V the charger gives only 10 mA | cell voltage | charge with the switch OFF. If the voltage does not rise, replace the cell |
| Lasts only a few days | dial sensor stays on, or never sleeps | magnet missing or wrong? USB always in? | see the dial table, measure the current |
| Amber light not visible | the cover has no window | open the cover | normal for this version |

## Keys

| Symptom | Likely cause | Check | Fix |
|---|---|---|---|
| One key dead | bad switch joint or diode | meter from the column pin to the diode while you press | solder again, or replace |
| A full row or column dead | open track or bad joint at U1 | [pin map](board.md#pin-map) | repair the joint |
| All keys dead at 1.8 V | too little voltage for the matrix | TP4 | get 3.3 V first |
| Double letters | contact bounce | same key every time? | longer debounce time in the [firmware](firmware.md), or replace the switch |
| Wide key sticks or tilts | wire bent or out of its staple | take the cap off, wire flat on a plate | bend it again, check the 0.95 mm staple height |
| Rattle | wire loose in its clip | which cap? | new cap or a very small amount of plastic-safe grease. Not tested |
| Cap falls off | clip broken | look inside | print a new cap |
| Fn or Fondation layer does nothing | wrong key held | only front left and rear right change layers | hold only one of them |

## Dial

| Symptom | Likely cause | Check | Fix |
|---|---|---|---|
| No reaction | no magnet, axial magnet, or low battery | magnet type, cell above 3.4 V? | diametric magnet, charge |
| Turns the wrong way | direction assumed in the design | | change the direction in the [firmware](firmware.md) |
| Jumps or gives extra steps | magnet off centre or too far | knob seated? The gap should be about 2.25 mm | glue the magnet again, flat and centred |
| First step late | the sensor rests to save power | | normal, up to half a second |

## Bluetooth

| Symptom | Likely cause | Check | Fix |
|---|---|---|---|
| Not in the list | profile already paired | other number with Fn + 1 to 5 | forget it: hold Fn and 0 for 1.5 s, and remove it on the computer |
| Paired but no text | output set to USB | Fn + I | |
| Short range or lost letters | metal near the right edge, hand or USB cable over it | move the metal away | keep the right edge free |
| Does not wake with the dial | only keys wake it | | press a key |

## Repair

Always: switch OFF, USB out, and unplug the battery **before** soldering.

### Open the case

1. Turn it over. Remove the four strip cover screws. In [this list](printing.md#hardware-positions) they are the group "Strip cover". The strip cover and knob come off. Now you can reach the battery plug, reset button, test points and charge LED.
2. For the rest, remove the 14 frame screws and lift the frame.

The feet do not cover the screws, so they can stay on.

### Replace the battery

1. Unplug it by the plug, not by the wires. Lift it out without a sharp tool. Do not bend it.
2. Choose a new cell with the [battery list](parts-list.md#battery-choice).
3. [Check the polarity](assembly.md#8-fit-the-battery) again, even with the same model.

### Replace a cap or wire

1. Lift the cap with a flat plastic tool at the front and rear edges, not at the sides where the wings are.
2. Wide caps: slide the wire tips out from under the staples. Do not pull upwards while they are hooked.
3. Print or bend a new part. Sizes: [wire table](assembly.md#1-make-the-wires-and-staples).

### Replace a switch

The contacts are under the switch, so a soldering iron does not reach them. This needs hot air and practice. **Not tested.**

1. Take the board out of the case. Remove the battery and the caps around the switch.
2. Protect the neighbours with heat-proof tape. Heat the switch until the solder melts and lift it with tweezers.
3. Clean the pads. Check the diode in the middle: it may move.
4. Put on a little solder paste, place the new switch with the wings left and right, and heat it. Kailh tested the terminals at 260 C for 5 seconds. Do not go above that.
5. Check for a short between both contacts, then test the key.

### Broken firmware

Follow the recovery steps in the [firmware guide](firmware.md). If the loader is lost, use TP1 to TP5 with the probe as on the first day. For that, the cover must come off.

### Spare board

The smallest assembly order gives two boards. Keep the second one as a spare. Parts for repair are in the [parts list](parts-list.md).
