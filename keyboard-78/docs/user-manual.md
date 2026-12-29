# User manual, 78-key keyboard

> **Status: never built.** This manual describes what the firmware is written to do. No key was ever pressed on a real unit.

[Overview](../README.md) · [Specifications](specifications.md) · [Firmware](firmware.md) · [Troubleshooting](troubleshooting.md)

## Parts you use

![The strip at the right: USB-C at the rear, dial at the front](../images/strip.webp)

- **USB-C:** rear edge, right.
- **Power switch:** right edge, next to the dial. The lever sits about 5 mm deep in the case. Use a thin tool that is not sharp. **ON is towards you.**
- **Dial:** front of the strip. It turns without clicks and has no press. It lifts off.
- **Fn key:** front left.
- **Fondation key:** rear right, last key of the top row.

There is no light for power, layer, Caps Lock or charge. The charge LED is inside the closed case.

## Charge

1. Set the power switch to **OFF**.
2. Connect USB-C to a 5 V charger or a computer.
3. Leave it about 3 hours for an empty battery (estimated). Stay in the room and disconnect it afterwards.

Do not leave it charging while the keyboard is ON: the charge may never end. If the case gets warm, swells or smells, disconnect USB and read [battery safety](assembly.md#battery-safety).

## Connect

**Bluetooth**

1. Set the power switch to ON.
2. Hold Fn and press 1 to 5. Each number is one device.
3. Open the Bluetooth settings of the computer and choose **Fondation 78**.
4. For another device, choose another number and pair again.

**USB**

1. Set the power switch to ON. The keyboard does not run from USB with the switch OFF.
2. Connect the cable.
3. Hold Fn and press U to send keys over USB, or I for Bluetooth. O changes between the two.

**Forget a device**

1. Hold Fn and press the number of the device.
2. Keep Fn down and hold 0 for 1.5 seconds. A short press does nothing.
3. Also remove the keyboard in the Bluetooth settings of the computer.

## Key map

![Key map of the three layers](images/key-map.svg)

### Mac layer, always on

Letters, numbers and modifier keys are those of a US Mac keyboard. The top row controls the Mac:

| Key | Action |
|---|---|
| F1, F2 | screen brightness down, up |
| F3 | Mission Control |
| F4 | search |
| F5 | dictation |
| F6 | lock the Mac (Control + Command + Q) |
| F7, F8, F9 | previous, play or pause, next |
| F10, F11, F12 | mute, volume down, volume up |
| Dial | volume |

F3, F4 and F5 depend on macOS. They are not tested.

### Fn layer, hold the front left key

| Key | Action |
|---|---|
| F1 to F12 | plain F1 to F12 |
| 1 to 5 | Bluetooth device 1 to 5 |
| 0, held 1.5 s | forget the present Bluetooth device |
| U, I, O | send by USB, by Bluetooth, or change between them |
| B | type the battery level, in percent |
| Delete | delete forward |
| Left, Right | Home, End |
| Up, Down | Page Up, Page Down |
| Space | Globe key |
| Esc | unlock ZMK Studio |
| R | restart the keyboard |
| `` ` ``, held 1.5 s | start the loader for a firmware update |
| Dial | screen brightness |

Tab, Caps Lock, Return, Shift, Control, Option and Command keep their normal function. The other keys send nothing.

### Fondation layer, hold the rear right key

| Key | Action | Shortcut sent, with Control + Option + Shift |
|---|---|---|
| Return | Accept | F13 |
| Delete | Refuse | F20 |
| Space | Continue | F16 |
| Tab | Next chat | F18 |
| Esc | Stop | F19 |
| D | Dictate | F17 |
| 1, 2, 3, 4 | Agent 1 to 4 | 1, 2, 3, 4 |
| Dial | scroll by page: Page Down, Page Up | none, sent alone |

All other keys send nothing. The layer ends when you release the key. It does not open while Fn is held.

**The Fondation app does not react to these shortcuts yet.** You can give them a function in a shortcut tool on your computer.

## Battery level

Put the cursor in a text field. Hold Fn and press B. The keyboard types a number from 0 to 100. The value comes from the battery voltage, so it is only a guide.

## Dial

- The dial works by a magnet. Lift the knob off when you travel. Nothing is sent while it is away.
- The first step can come up to half a second late, because the sensor rests to save the battery.
- The dial cannot wake the keyboard. Press a key.
- On an almost empty battery the dial may fail before the keys do.

## Sleep

- After 30 seconds without a key or dial move the keyboard goes idle.
- After **30 minutes** it sleeps. Press a key to wake it. That first press may be lost.
- It does not sleep while USB is connected.
- Set the switch to OFF for transport and for long storage.

## Change keys

You can change keys in ZMK Studio without a new firmware. Connect the keyboard, then hold Fn and press Esc to unlock it. The [firmware guide](firmware.md) has the steps.

## Clean and store

- Set the switch to OFF and disconnect USB. Wipe with a cloth that is only a little damp.
- No liquid may enter: the case is not sealed.
- Do not pull caps off without need. The wide caps have a steel wire that can bend.
- Keep it dry and away from heat, for example not in a car in summer.
- Do not put weight on the strip. The battery is under it.
- For long storage, charge it to about half and set it to OFF. Check it every few months.
- At the end of its life, take out the battery and bring both to a collection point.
