# Assembly guide, 78-key keyboard

> **Status: not tested.** Nobody has followed this guide, because no unit was ever built. Stop when something does not agree with the text, and open an [issue](https://github.com/QuentinCar0n/fondation-keyboards/issues).

[Overview](../README.md) · [Parts list](parts-list.md) · [Board](board.md) · [Printing](printing.md) · [Firmware](firmware.md) · [Test plan](test-plan.md) · [Troubleshooting](troubleshooting.md)

The pictures are computer renders. The order is: check the board, power it from a limited supply, load the firmware, test the keys, and only then fit wires, caps, battery and case.

## Battery safety

Read this before you open the battery bag. A damaged or wrongly connected LiPo cell can burn.

- **Use only a cell with its own protection circuit.** The board has no temperature input and no protection against a reversed cell.
- **Check the polarity with a meter before the first connection.** Makers do not agree on the wire order, and red is not always where the board wants plus. On J2, pad 1 is plus and pad 2 is minus. A reversed cell can destroy the charger and the module.
- **Keep the power switch OFF** during all assembly work.
- Never let the two bare wires touch. If you change the plug, cut and insulate **one wire at a time**.
- Do not press, bend, pierce or glue the cell hard. Nothing sharp may touch it: no screw tip, wire end or solder point. The cover must close without pressure on it.
- Do not solder on the cell itself. Unplug the cell before you solder on the board.
- The charge current is 100 mA. Use a cell that allows it.
- Charge with the power switch OFF, on a hard surface that does not burn, away from paper and cloth. Stay in the room. Stop if the cell gets warm.
- **Swollen, dented, hot, or smells sweet: stop using it.** Unplug USB, set the switch to OFF. Do not press or pierce it. Unplug it only if you can do so without force. Put it outside or in a metal box with sand, away from things that burn. Take it to a battery collection point. Do not put it in household waste.

## Tools

See [tools](parts-list.md#tools). Wear eye protection when you cut spring steel wire: the ends fly off. Work on a clean surface that does not conduct, and touch a grounded metal part before you touch the board.

## 1. Make the wires and staples

**Wires.** Each is a flat U from 0.81 mm spring steel wire: one straight bar and two arms, bent 90 degrees to the same side. There is no third bend. In the keyboard, the U leans down by about 24 degrees, because the bar sits in the cap and the tips sit under the staples.

![Left, a wide cap with its wire above two staples. Right, both space bar wires hooked under the staples, with the cap above](images/assembly-2-wires.webp)

| Key | Wires | Bar, centre to centre | Bar, outside | Arm, from bar centre to tip | Start with | Largest inside radius |
|---|---|---|---|---|---|---|
| Esc, Tab, Delete (1.5u) | 3 | 20.4 mm | 21.2 mm | 7.4 mm | 40 mm | 0.6 mm |
| Caps Lock, Return (1.75u) | 2 | 24.8 mm | 25.6 mm | 7.4 mm | 45 mm | 2.6 mm |
| Left Shift (2.25u) | 1 | 34.0 mm | 34.8 mm | 7.4 mm | 54 mm | 1.3 mm |
| Space (6u) | 2 | 106.4 mm | 107.2 mm | 7.4 mm | 126 mm | 2.0 mm |

The drawn length without bend allowance is 35.1, 39.5, 48.7 and 121.1 mm. The start length is about 5 mm longer. Bend first, then cut the arms to 7.4 mm and round the tips with a file. The bend must end before the wire enters the clip: that gives the largest radius. All values are calculated from the model.

Lay each U on a flat plate. Both arms must touch it. All eight wires need about 0.5 m.

**Staples.** Make 16 from tinned copper wire of 0.51 mm. The board has 14 places: ST1 to ST12 take one staple each, ST13 and ST14 under the space bar take two each.

| Size | Value |
|---|---|
| Legs, centre to centre | 3.0 mm |
| Free height under the bar, above the board | 0.95 mm |
| Top of the staple above the board | 1.45 mm |
| Leg below the board | 0.6 mm at most |
| Wire for one staple | about 9 mm, cut after soldering |

A 3 mm flat pin helps to bend them. A 0.95 mm spacer on the board sets the height when you solder.

## 2. Look at the board

![Bare board with the 78 switches fitted](images/assembly-1-switches.webp)

1. Keep USB, battery and probe disconnected. Set SW1 to OFF: lever to the rear.
2. Look at every switch. It must sit flat, with the moving wings to the left and right.
3. Look for solder bridges at U1, J1, U2 and U4.
4. Compare the direction of U1 to U4, Q1 and D79 with the [placement list](board.md#4-look-at-the-placement-preview).
5. SK79 and SK80, next to the space switch, must be empty.
6. Check that the board is flat.

## 3. Check for shorts

Use the resistance range of the meter. Black lead on TP5 (GND). See the [test point drawing](board.md#test-points).

| Check | Red lead on | Pass |
|---|---|---|
| USB supply | F1 pad 1, then F1 pad 2 | not a short |
| Battery side | TP6 | not a short |
| Module input | SW1 pad 1 | not a short, with SW1 OFF and ON |
| Logic supply | TP4 | not a short |
| Dial supply | C8, front end | not a short |
| Fuse | from F1 pad 1 to F1 pad 2 | below about 1 ohm |
| Switch OFF | from TP6 to SW1 pad 1 | open, or a high value |
| Switch ON, lever towards the user | from TP6 to SW1 pad 1 | close to 0 ohm |

Also check that none of these are joined: F1 pad 2 with TP6, TP6 with TP4, F1 pad 2 with TP4.

"Not a short" means that the value climbs while the capacitors charge and does not stay near 0. The exact values are not known, because no board exists. Write yours down. If a value stays under 100 ohm, find the reason before you go on. That limit is a choice, not a measurement.

If the power switch works the other way, mark it. Tell us in an issue.

## 4. First power, from a limited supply

USB alone does not start the module. Use a bench supply first, not the battery.

1. Leave USB and the battery disconnected. SW1 OFF.
2. Set the supply to 3.7 V and its current limit to 100 mA. Turn its output off.
3. Connect plus to TP6 and minus to TP7. Check it again with the meter.
4. Turn the output on. The current must be close to 0. If the supply limits, turn it off and go back to step 3 of this page.
5. Set SW1 to ON. Again, the current must stay far below the limit.
6. Measure TP4 against TP5. **A new, blank module gives about 1.8 V.** That is normal. 0 V or the full 3.7 V is a fault: stop.
7. Touch U1, U3 and Q1. None may get warm.

**Never connect USB while the bench supply is on TP6.** The charger would push current into it. Never feed 3.3 V into TP4.

## 5. Load the firmware

Follow [first load in the firmware guide](firmware.md). Points for this board:

- Use a probe that follows the target voltage down to 1.8 V. TP4 is only the reference. The probe must not supply power to it.
- Copying the UF2 file needs USB, and USB must not be used with the bench supply. Load everything through the probe, or replace the supply by the checked battery for the USB step. In that case do [the polarity check](#8-fit-the-battery) now and keep the cell flat beside the board.
- After the first start of the keyboard firmware, TP4 must read about 3.3 V. **Do not test keys or fit the dial before that.**

## 6. Test every key

Do this before staples and caps. A bad switch is easier to change now, but it still needs hot air.

1. Power the board from the bench supply on TP6 and TP7 (3.7 V, 100 mA limit), SW1 ON. **Leave USB unplugged** and connect over Bluetooth. See [pairing](user-manual.md#connect).
2. Open a key tester on the computer. Press each switch in the centre with a flat plastic tool.
3. Do the [electrical tests](test-plan.md) 9, 13 and 14. Tests 10 to 12 need the battery: do them after step 8, before you close the case.
4. Disconnect everything. SW1 OFF.

## 7. Staples, wires and caps

1. Put each staple in from the key side. Solder it from below. Cut the legs to **less than 0.6 mm** below the board: the tray has 0.8 mm of room.
2. Let it cool. Check again that nothing is shorted: repeat [step 3](#3-check-for-shorts). The staples are connected to GND.
3. Snap each wire into the clips of its cap. The arms point to the middle of the cap. The bar must turn freely.
4. For the 1.5u, 1.75u and 2.25u caps: the bar is on the user side. Hold the cap a little towards the user and slide both tips under the staples. Move it back over the switch and press straight down until it clicks.
5. For the space bar, the two wires point at each other. Hook both wires under the staples first. Hold the bars up at the height of the clips, about 3 mm above the board. Press the cap down so that the clips snap on the bars and the switch clicks in. This is the least certain step: try it on the [sample](printing.md#space-bar-sample) first.
6. Press on the other caps. The caps with a bar go on F and J.
7. Press each cap on its corners. It must come back up without sticking.

## 8. Fit the battery

![Board with all caps above the tray](images/assembly-3-tray-board.webp)

1. SW1 OFF, USB disconnected.
2. Look at the tray. No loose wire, solder ball or print dust may stay inside. Lower the board in without force. The USB tab goes to the rear.
3. Set the meter to DC volts. Red lead on the wire that will go to **J2 pad 1**, black lead on the other. J2 pad 1 is the one on the left when you look into the mouth of the socket, with the parts side of the board up. **J2 has no mark on the board: the printed `+` belongs to TP6.** With the battery unplugged, check that J2 pad 1 beeps to TP6 and J2 pad 2 beeps to TP7. The meter must show a **positive** value between 3.0 and 4.2 V.
4. A minus sign means reversed wires. Do not plug it in. Change the contacts in the plug, one at a time, and measure again.
5. Lay the cell in its well, label up, wires towards J2. It must drop in without force and stay below the cover.
6. Plug it in. Keep SW1 OFF. Nothing may get warm in the first minutes.

![The battery in its well at the right edge](images/assembly-4-battery.webp)

**Never solder the wires of a cell to TP6 and TP7:** the cell would be live while you solder. If the plug does not fit, solder an empty 02SUR lead or another two-pole connector to TP6 (plus) and TP7 (minus) with no cell present. Check for shorts, then plug the cell in.

## 9. Close the case

![Frame and strip cover above the tray](images/assembly-5-frame.webp)

1. Lower the frame over the caps. No cap may touch it. Run a finger over all keys.
2. Check that no battery wire lies on the cell, over the board edge or under a screw.
3. Lower the strip cover. It must lie flat **without pressure on the cell**.
4. Hold the case together and turn it over on a soft cloth.
5. Put in the 18 screws, M2 x 5: 14 into the frame, 4 into the strip cover. Turn them by hand until the head is flush, then stop. They cut their thread in plastic and strip it easily. The torque is not known.

Heat-set inserts do not fit this case. See the note in the [parts list](parts-list.md#case-caps-and-hardware).

![Underside with 18 screws in orange and nine feet in blue](images/assembly-7-feet-screws.webp)

6. Clean the nine recesses. Press on the nine feet, also the three in the middle: they stop the case from bending.

## 10. Knob

![Closed keyboard with the magnet and knob above the dial position](images/assembly-6-caps-knob.webp)

1. Put the magnet in the knob without glue. Turn on the keyboard and snap the knob on. Turn it: the volume must change.
2. If nothing happens, check that the magnet is diametric: poles on opposite sides of the round edge.
3. Glue it with a very small drop. No glue may stay below the knob. The magnet must not stand out.
4. Keep the knob away from bank cards and medical implants.

Now do the rest of the [test plan](test-plan.md) and read the [user manual](user-manual.md).
