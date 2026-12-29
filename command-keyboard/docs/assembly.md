# Assembly

[Command keyboard](../README.md) · Before: [Board](board.md) · Next: [Firmware](firmware.md)

> Never built. This is the planned order. **No step has been tested.** The pictures are computer renders. Estimated time: 12 to 15 minutes after the checks.

## Safety

- There is **no battery** in this keyboard. Nothing in it stores dangerous energy. Do not add a battery: the board has no charger and no protection for one.
- The board has **no fuse**. Do the checks below before the first power-up.
- Never connect USB while a bench supply is connected.
- The soldering iron and a fresh insert burn. Let them cool. Work with fresh air.
- A cut steel bar has sharp edges. File them.
- Wear a wrist strap, or touch grounded metal, before you touch the board.
- Wash, cure and handle resin parts with gloves, as the maker says.
- Unplug USB before you open the keyboard or change a part.

## You need

All parts and tools are in the [parts list](parts-list.md). Make sure that the [first test prints](printing.md#first-test-prints) passed.

## 1. Check the bare electronics, without power

Lay the assembled board with the parts side up. Take a multimeter. The points are shown in [test points](board.md#test-points).

1. Look at every part with a magnifier. Look for solder bridges at U1, J1 and U3.
2. Compare the direction of U1 to U4 and D1 to D4 with the pictures and the position file.
3. Test continuity between these pairs. There must be **no beep**:

   | Between | Result |
   |---|---|
   | TP6 (5V) and TP1 (GND) | No short |
   | TP7 (3V2) and TP1 (GND) | No short |
   | TP6 (5V) and TP7 (3V2) | No short |

   A short beep that stops at once can be a capacitor that charges. Wait and measure again.
4. Check that each screw ring beeps to TP1. The rings are ground.

**Stop here if there is a short.** Do not plug USB in to "see what happens". Go to [troubleshooting](troubleshooting.md#electrical).

## 2. First power-up, with a current limit

USB stays unplugged.

1. Set the supply to 5.0 V and 100 mA. Turn its output off.
2. Connect plus to TP6 and minus to TP1. Check the direction twice: there is no protection against reversed wires.
3. Turn the output on. Watch the current and touch nothing metal.
4. If the supply stays at its limit, turn it off and look for a hot part. If there is no short and no hot part, the module may only need more current to start: try again with 500 mA.
5. Measure TP7 to TP1. It must read **3.07 to 3.27 V**.
6. Turn the supply off. Remove both wires.

## 3. First USB connection

1. Connect the board to a computer with a USB data cable.
2. Load the firmware as in [Firmware](firmware.md#load).
3. Run the [factory test](firmware.md#factory-test) before the board goes into the base. Close each socket for a moment with metal tweezers, or press in a switch while you support the board from below.
4. Unplug USB.

## 4. Inserts

![Base with six brass inserts in the leaning screw posts](images/assembly-1-inserts.webp)

1. Set the iron about 10 C above the print temperature of your filament. This is the advice of the shops for these inserts.
2. Put an insert on a hole. Push slowly, **in line with the hole**, which leans 25 degrees.
3. Stop when the insert is flush with the post. Hold it straight until it is firm.
4. Repeat for all six. Let the base cool.

## 5. Steel bar and feet

![Left, steel bar with tape on top going into its cradle. Right, four feet going into the recesses underneath](images/assembly-2-ballast.webp)

1. Clean the bar. Put adhesive on its lower face.
2. Push it into the cradle on the floor. The thin ribs are made to crush a little.
3. Cover the whole top of the bar with insulating tape. The bar must not touch the solder joints.
4. Shake the base. The bar must not move.
5. Stick four feet into the round recesses underneath.

## 6. Board

![Left, board tilted above the base. Right, cut view with the radio module going under the rear lip](images/assembly-3-board.webp)

1. Turn the board so that the labels face you and the radio module points to the rear.
2. Tilt it by about 7 degrees. Slide the antenna under the rear lip.
3. Lower the front edge. The board must drop into its pocket without force.

If it stops, take it out. Check the tabs left by the panel, and the direction. In the simulation it fits in one direction only.

![Board flat in the base, with its six screws](images/assembly-4-screws.webp)

4. Start all six M3 x 6 screws by hand. Then turn them in a cross pattern until they just hold. The torque is not known: use two fingers on the key, no more.
5. **Do not use longer screws.** They can touch the bottom of the hole and lift the insert.

## 7. Switches

![Ten switches in their sockets](images/assembly-5-switches.webp)

1. Check that both metal pins of the switch are straight.
2. Line them up with the two holes. Push straight down until the switch lies on the board.
3. Push slowly. Lift out a switch that resists, and straighten its pins.

## 8. Caps and knob

![Ten caps above the switches and the knob above its shaft](images/assembly-6-caps-knob.webp)

1. Put the six white caps on the front row: Accept, Continue, Dictate, Next chat, Stop, Refuse, from left to right.
2. Put the four frosted caps on the rear row: 1, 2, 3, 4.
3. Turn the flat side of the hole in the knob to the flat side of the shaft. Push the knob on. It must turn and click without touching the board.

## 9. Finish

1. Run the [factory test](firmware.md#factory-test) again.
2. Pair the keyboard, as in the [user manual](user-manual.md).
3. For a first prototype, do the complete [test plan](test-plan.md). Keep the keyboard under watch while it has power, until test 15 is done.
