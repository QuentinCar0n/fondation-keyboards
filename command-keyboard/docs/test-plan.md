# Test plan for the first prototype

[Command keyboard](../README.md) · Before: [Assembly](assembly.md)

> No test here has been done. The limits are design targets. Share your results, good or bad, in a [build report](https://github.com/QuentinCar0n/fondation-keyboards/issues/new/choose).

Rules:

- Do the tests in order. Stop at a failure in tests 1 to 8, repair, and start that test again.
- Write the value, not only "pass". Add the date and a photo.
- After a repair, repeat each test that the change can touch.
- For a reliable answer, test two complete keyboards.

## Before power

| N | Test | Pass | Result |
|---|---|---|---|
| 1 | Print the [first test prints](printing.md#first-test-prints) | Insert straight. Bridge sags less than 0.3 mm. Knob holds and comes off by hand | |
| 2 | Measure the board pocket of the base | 146.6 x 64.6 mm, within 0.2 mm. Bottom flat within 0.3 mm | |
| 3 | Look at all solder joints and part directions | No bridge, no turned part | |
| 4 | Continuity: 5V to GND, 3V2 to GND, 5V to 3V2 | No short | |

## Electronics

| N | Test | Pass | Result |
|---|---|---|---|
| 5 | Limited supply on TP6, 100 mA, then 500 mA | TP7 reads 3.07 to 3.27 V. No hot part | |
| 6 | Load the firmware over USB | The load ends without an error. Lights pulse white | |
| 7 | [Factory test](firmware.md#factory-test): all keys, dial, lights | `TOUCHE 1` to `TOUCHE 11`. Four lights show red, green and blue | |
| 8 | Turn the dial 20 steps in each direction, slowly | 20 steps counted, one sign for each direction. Turning right scrolls the way you expect | |
| 9 | Current with radio and lights on, highest peak | Below 450 mA | |
| 10 | First plug into three different computers | No over-current message | |
| 11 | Stop an update in the middle, then do the [recovery](firmware.md#recovery) | Recovered without opening the keyboard | |

## Bluetooth

| N | Test | Pass | Result |
|---|---|---|---|
| 12 | Pair, unplug, connect again, 10 times | It connects again alone, 10 of 10 | |
| 13 | Try to pair a second computer without the gesture | Refused. The first one still works | |
| 14 | Distance of 1, 5 and 10 m, with a hand on the keyboard | No lost command at 5 m. Middle delay below 30 ms | |
| 15 | Leave it on for 24 hours, with the lights on | Below 45 C where you touch it. Measure U3 too, and write the value | |
| 16 | Send the four light states, then stop sending | Right colour on each agent. Off after 10 seconds | |

## Mechanics and use

| N | Test | Pass | Result |
|---|---|---|---|
| 17 | Push a switch in with a force gauge. 20 changes | Below 30 N. No socket comes loose | |
| 18 | 3-pin switch without a plate, 100 presses | Upright within 1 degree | |
| 19 | Cap on a switch, 10 times | Holds, comes off by hand, no crack | |
| 20 | Press each key 1,000 times | 1,000 commands, none double | |
| 21 | Turn the dial 100 steps in each direction, slow and fast | 100 counted, no step back | |
| 22 | Press each key with 10 N | No sliding. Board bends less than 0.2 mm | |
| 23 | Push sideways on a rear key, then on the dial | Does not tip below 3 N | |
| 24 | A person who has never seen it builds it with the guide | Below 15 minutes. No part the wrong way | |
| 25 | Read the four states from 50 cm in daylight. Repeat with a colour-blind person | 20 right answers of 20 | |
| 26 | Drop from 50 cm on wood, on three sides | Bar still in place. Everything works | |

## In a laboratory

| N | Test | Pass | Result |
|---|---|---|---|
| 27 | Static discharge, 4 kV contact and 8 kV air, with proper equipment | No permanent fault | |

Do not try test 27 at home.

A keyboard that passes all of this is a good prototype. It is not a certified product.
