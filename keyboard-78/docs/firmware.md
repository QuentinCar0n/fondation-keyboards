# Firmware, 78-key keyboard

> **Status: never run on a keyboard.** The firmware compiles and its dial logic passes 16 tests on a computer. No board exists, so keys, Bluetooth, USB, dial, sleep and flashing are **not tested**.

[Overview](../README.md) · [Specifications](specifications.md) · [Parts list](parts-list.md) · [Board](board.md) · [Assembly](assembly.md) · [User manual](user-manual.md) · [Test plan](test-plan.md) · [Troubleshooting](troubleshooting.md)

The firmware is a [ZMK](https://zmk.dev) v0.3.0 board with our own dial driver. The source is in [`firmware`](../firmware). There is no ready-made file to download: you build it.

- [Build it](#build-it)
- [First load, by SWD](#first-load-by-swd)
- [Update over USB](#update-over-usb)
- [Recovery](#recovery)
- [Key map](#key-map)
- [Change the keys](#change-the-keys)
- [Bluetooth](#bluetooth)
- [Battery estimate](#battery-estimate)
- [If you share a compiled file](#if-you-share-a-compiled-file)
- [Known limits](#known-limits)

## Build it

You need:

- macOS or Linux. Only macOS on Apple silicon was tested. For Linux and Intel Macs the script has pinned downloads, but it was not run there. Windows: use WSL, not tested
- `git`, `curl`, `tar` with `xz`, and [uv](https://docs.astral.sh/uv/getting-started/installation/)
- a C compiler, for the tests only
- 2 GB of free space

From the root of the repository:

```sh
export ZK="$HOME/zk-fondation78"
keyboard-78/firmware/setup.sh
keyboard-78/firmware/build.sh
```

`setup.sh` makes the workspace once. It fetches the Python tools, the Zephyr SDK 0.16.9 with the Arm compiler (checked by SHA-256), and ZMK at the commit in [`config/west.yml`](../firmware/config/west.yml) with the six modules this board needs. `build.sh` compiles and writes to `keyboard-78/firmware/out`:

| File | Use |
|---|---|
| `DRAFT-fondation78.uf2` | update over USB |
| `DRAFT-fondation78.hex` | load by SWD |
| `DRAFT-build.config`, `DRAFT-zephyr.dts` | all options and the final device tree, to look at |

Delete the `$ZK` folder when you no longer build. Nothing is installed elsewhere, except the Python and package cache of uv.

Two messages are normal: `Could NOT find Dtc` (an optional checker) and one warning about `NRF_STORE_REBOOT_TYPE_GPREGRET`, which comes from ZMK.

You can run `setup.sh` again: it keeps what is already there.

Measured on 2026-12-29 from an empty folder, on an Apple silicon Mac: 1.5 to 2.5 minutes for the setup, about 1 minute for the build. The setup time depends on your connection.

| | Used | Available | |
|---|---|---|---|
| Flash | 217,292 bytes | 792 KB | 26.8% |
| RAM | 64,894 bytes | 256 KB | 24.8% |

An unchanged source gave the same UF2 file in every build on that Mac, from several folders. You can compare yours, SHA-256:

```text
0fea6fcf19ce3ecb788173426f4ea0fb07726f45f1bbb47b87caaed3e848925d
```

A different value is not an error by itself. ZMK takes Zephyr from a branch, `v3.5.0+zmk-fixes`, and that branch can move. These builds used Zephyr commit `dacab4875df72109b96cc8977547a0dc04875bcd`.

### Tests and generated files

```sh
keyboard-78/firmware/tests/run.sh
python3 keyboard-78/firmware/gen.py
python3 keyboard-78/firmware/battery.py 240
```

- `tests/run.sh` checks the dial logic on your computer: 16 checks.
- `gen.py` writes the pins and the key positions from [`pcb/pinmap.json`](../pcb/pinmap.json) and [`source/layout.json`](../source/layout.json). Run it after you change one of them. Do not edit `fondation78-pins.dtsi` or `fondation78-layout.dtsi` by hand.
- `battery.py` prints the [battery estimate](#battery-estimate).

### Build on GitHub instead

ZMK has a [workflow](https://zmk.dev/docs/user-setup) that builds on GitHub. It expects the ZMK files at the root of a repository, so it cannot build this one. Copy the content of `keyboard-78/firmware` to the root of a new repository of your own, and add ZMK's `build-user-config.yml` workflow for v0.3.0. The same steps, repeated on a Mac, gave the same UF2 file. The run on GitHub itself is not tested.

## First load, by SWD

**Not tested. No part of this section has been done on a real board.** The addresses, the voltage rules and the command names were checked in source files and datasheets.

A new radio module is empty. It needs a bootloader first, through the test pads. After that, updates go over USB.

### Read this first

- **A blank module makes 1.8 V, not 3.3 V.** The limit on its pins is the supply plus 0.3 V, so 2.1 V. Use a probe that follows the target voltage. **Do not use a probe with fixed 3.3 V signals, such as the Raspberry Pi Debug Probe.** Do not feed 3.3 V into TP4.
- **USB alone does not power the module.** Its supply comes from the battery side, through the power switch.
- **Never connect USB while a bench supply is on TP6 and TP7.** The charger would push current into the supply.
- **TP4 stays at 1.8 V until our firmware has started once.** The bootloader does not change it. The firmware writes the 3.3 V setting, then restarts.
- **The reset pin does nothing on a blank chip.** Neither does the reset button. The bootloader turns them on.
- Do not test keys before TP4 reads 3.3 V. At 1.8 V the key matrix has almost no margin.

### What you need

- A probe that works at 1.8 V. The [parts list](parts-list.md) has the Black Magic Probe V2.3. The [SEGGER J-Link](https://www.segger.com/products/debug-probes/j-link/models/model-overview/) BASE and PLUS models accept 1.2 V to 5 V targets. Check your exact model: small and older models can be 3.3 V only.
- A bench supply set to 3.7 V with a 100 mA limit. The checked battery is the other choice.
- A multimeter.
- The bootloader: [`raytac_mdbt50q_rx_bootloader-0.11.0_s140_6.1.1.hex`](https://github.com/adafruit/Adafruit_nRF52_Bootloader/releases/download/0.11.0/raytac_mdbt50q_rx_bootloader-0.11.0_s140_6.1.1.hex) from the [Adafruit nRF52 Bootloader 0.11.0](https://github.com/adafruit/Adafruit_nRF52_Bootloader/releases/tag/0.11.0) release. Its SHA-256 is `a1411a3a504844c621354c70654366790e167055fac92400efd886898cd516e0`.

Take the `.hex` file. The `update-...nosd.uf2` file only updates a bootloader that is already there. Do not take a build with SoftDevice S140 version 7: it starts the keyboard firmware at 0x27000, and ours starts at 0x26000.

### Connect

Do this after the [electrical checks](assembly.md), before the case is closed. The pads are on the [test point drawing](board.md#test-points).

1. Unplug USB. Unplug the battery. Set the power switch to OFF.
2. Connect the probe:

   | Board | Signal | Probe |
   |---|---|---|
   | TP5 | ground | GND, connect this one first |
   | TP4 | module supply | VTref (target voltage input). The probe must only read it. Keep its target power OFF |
   | TP1 | SWDIO | SWDIO |
   | TP2 | SWDCLK | SWCLK |

3. Connect the bench supply: plus to TP6, minus to TP7. Turn it on.
4. Set the power switch to ON.
5. Measure TP4 against TP5. Expect about 1.8 V on a blank module. Stop if you see 0 V, or if the supply reaches its limit.

### Load with a Black Magic Probe

This uses the debugger that `setup.sh` installed. Put the bootloader file at the root of the repository and start from there. The port is `/dev/cu.usbmodem...1` on macOS, and usually `/dev/ttyACM0` on Linux: there are two ports, take the GDB one.

```sh
"$ZK/zephyr-sdk-0.16.9/arm-zephyr-eabi/bin/arm-zephyr-eabi-gdb"
```

Type these lines at the `(gdb)` prompt:

```text
target extended-remote /dev/ttyACM0
monitor swd_scan
attach 1
monitor erase_mass
load raytac_mdbt50q_rx_bootloader-0.11.0_s140_6.1.1.hex
load keyboard-78/firmware/out/DRAFT-fondation78.hex
kill
quit
```

`swd_scan` is the name in probe firmware 2.0. Older firmware uses `swdp_scan`. The scan prints the target voltage: it must be close to your TP4 reading. If the chip shows as protected, `erase_mass` unlocks it: scan and attach again after it. `erase_mass` deletes everything in the chip.

### Load with a J-Link and OpenOCD

You need [OpenOCD](https://openocd.org) 0.12 or newer.

```sh
openocd -f interface/jlink.cfg -c "transport select swd" -f target/nrf52.cfg \
  -c "init" -c "nrf52_recover" -c "halt" \
  -c "flash write_image raytac_mdbt50q_rx_bootloader-0.11.0_s140_6.1.1.hex" \
  -c "verify_image raytac_mdbt50q_rx_bootloader-0.11.0_s140_6.1.1.hex" \
  -c "flash write_image keyboard-78/firmware/out/DRAFT-fondation78.hex" \
  -c "verify_image keyboard-78/firmware/out/DRAFT-fondation78.hex" \
  -c "shutdown"
```

`nrf52_recover` deletes everything in the chip and unlocks it. An ST-Link cannot do that step.

**Option: set 3.3 V from the probe.** This gives 3.3 V before any of our code runs. Not tested. The setting is the register `REGOUT0` at 0x10001304, and the value for 3.3 V is 5. Add these lines before `shutdown`, only after `nrf52_recover` in the same command:

```text
  -c "mww 0x4001E504 1" -c "mww 0x10001304 0xFFFFFFFD" -c "sleep 10" -c "mww 0x4001E504 0" \
```

Then set the power switch to OFF and to ON again. Measure TP4: expect 3.3 V.

### Start

1. Set the power switch to OFF. Disconnect the probe. Set the switch to ON.
2. The bootloader starts, finds the firmware and starts it. The firmware sets 3.3 V and restarts by itself.
3. Measure TP4: expect 3.3 V. Do not go on with 1.8 V.
4. Set the switch to OFF, turn the bench supply off and remove it. Only then connect USB or the battery.

### What was checked in files

| Check | Result |
|---|---|
| SoftDevice in the bootloader file | S140 6.1.1, ends before 0x26000 |
| Bootloader place | 0xF4000 to 0xFE000 |
| Our firmware | 0x26000 to 0x5B100. It fits before the bootloader |
| Our settings (pairings, Studio changes) | 0xEC000 to 0xF4000, inside the zone that the bootloader does not write during an update |
| UF2 family | 0xADA52840 in our file, the same in the bootloader source |
| 3.3 V setting | not in the bootloader file, and not in the source of this target |
| Firmware loaded by SWD without USB | bootloader 0.11.0 accepts it when its settings page is blank (read in source) |
| Bootloader LED pin P1.13 | not connected on our board |
| Bootloader button pin P0.15 | is key row 2 here. By reading the circuit, no key can press it. Not tested |

The `raytac_mdbt50q_rx` build is made for a USB stick from Raytac, not for this keyboard. A bootloader made for this board, with 3.3 V set and no button, would be better. It does not exist yet.

## Update over USB

**Not tested.** The bootloader must be in the chip, the battery connected and the power switch ON.

1. Connect USB to the computer first. The bootloader started by the keyboard goes back to the firmware after 3 seconds without USB.
2. Hold Fn, then hold `` ` `` for 1.5 seconds.
3. A USB drive named `MDBT50QBOOT` appears.
4. Copy `DRAFT-fondation78.uf2` to it. The keyboard restarts by itself. A message that the drive was removed too early is normal.

An update keeps the Bluetooth pairings and the changes made in ZMK Studio.

## Recovery

**Not tested.** Try these in order.

1. **Fn + R** restarts the keyboard.
2. **Fn + `` ` ``, held 1.5 s,** opens the USB drive. Copy a good UF2 file.
3. **Double reset.** If the keys do not answer: connect USB, open the strip cover, and press the reset button SW2 twice within half a second. The USB drive appears and stays until you copy a file. The strip cover has no hole for this button.
4. **Clear the settings.** For broken pairings, or a key map you locked yourself out of. Build a special firmware, copy it, then copy the normal one:

   ```sh
   keyboard-78/firmware/build.sh -DSHIELD=settings_reset
   cp keyboard-78/firmware/out/DRAFT-fondation78.uf2 settings-reset.uf2
   keyboard-78/firmware/build.sh
   ```

   Copy `settings-reset.uf2` to the drive. This firmware has no working keys, so use the double reset to open the drive again. Then copy the normal `DRAFT-fondation78.uf2`. Remove the keyboard from the Bluetooth list of each computer. Both builds were tested, not the clearing.
5. **SWD.** If the double reset does nothing, load everything again as in [First load](#first-load-by-swd). A full erase also removes the 3.3 V setting: the chip goes back to 1.8 V, so the same probe rules apply.

Newer nRF52840 chips lock SWD after a restart unless a setting says otherwise. A locked chip is not broken. The erase step unlocks it and deletes its content.

## Key map

![Key map of the three layers](images/key-map.svg)

The source is [`fondation78.keymap`](../firmware/boards/arm/fondation78/fondation78.keymap). The keyboard sends key positions of a US layout. The computer decides the letters.

### Mac layer, always on

| Keys | Send |
|---|---|
| Letters, digits, signs, Tab, Caps, Enter, Shift, Ctrl, Option, Command, Space, arrows | the normal key |
| Delete | delete to the left (Backspace) |
| Esc | Escape |
| F1, F2 | screen brightness down, up |
| F3 | show all windows (Mission Control) |
| F4 | search (Spotlight) |
| F5 | dictation |
| F6 | Ctrl + Command + Q: locks the screen of a Mac |
| F7, F8, F9 | previous track, play or pause, next track |
| F10, F11, F12 | mute, volume down, volume up |
| Fn, bottom left | hold for the Fn layer |
| Fondation, top right | hold for the Fondation layer |
| Dial, clockwise / anticlockwise | volume up / down |

F3, F4 and F5 depend on the computer. They are not tested on macOS.

### Fn layer, while Fn is held

| Key | Does |
|---|---|
| F1 to F12 | F1 to F12 |
| 1 to 5 | choose Bluetooth profile 1 to 5 |
| 0, held 1.5 s | forget the pairing of the chosen profile |
| U | send keys over USB |
| I | send keys over Bluetooth |
| O | switch between USB and Bluetooth |
| B | types the battery level, for example `87` |
| R | restart the keyboard |
| `` ` ``, held 1.5 s | open the bootloader |
| Esc | unlock ZMK Studio |
| Delete | delete to the right |
| Space | globe key |
| Left, Right | Home, End |
| Up, Down | Page Up, Page Down |
| Tab, Caps, Enter, both Shift, Ctrl, Option, Command | same as in the Mac layer |
| Dial, clockwise / anticlockwise | screen brightness up / down |
| All others | nothing |

### Fondation layer, while the Fondation key is held

Each key sends Ctrl + Option + Shift plus the key in the last column. The Fondation app does not listen to these shortcuts yet. You can use them in any tool that accepts custom shortcuts.

| Key | Command | Ctrl + Option + Shift + |
|---|---|---|
| Enter | Accept | F13 |
| Delete | Refuse | F20 |
| Space | Continue | F16 |
| Tab | Next chat | F18 |
| Esc | Stop | F19 |
| D | Dictate | F17 |
| 1, 2, 3, 4 | Agent 1, 2, 3, 4 | 1, 2, 3, 4 |
| Dial, clockwise / anticlockwise | scroll | Page Down / Page Up, without the three modifiers |
| All others | nothing | |

## Change the keys

### In ZMK Studio, without a build

Not tested on hardware. The firmware is compiled with Studio support.

1. Connect USB, and press Fn + U so that the output is USB.
2. Open [zmk.studio](https://zmk.studio) in Chrome or Edge, or use the [desktop app](https://zmk.studio/download). Only the desktop app, and the web page on Linux, can also use Bluetooth.
3. Press Fn + Esc to unlock the keyboard. It locks again after 10 minutes without use, or when you disconnect.
4. Change the keys and save. Two empty spare layers are ready for you.

Studio cannot change what the dial does. Keep one key for `Studio Unlock` and one for `Hold for Bootloader`.

### In the keymap file

1. Edit [`fondation78.keymap`](../firmware/boards/arm/fondation78/fondation78.keymap). Each layer has 78 entries, from left to right and from top to bottom. The Fondation key is the last entry of the top row. The dial is the `sensor-bindings` line: first clockwise, then anticlockwise.
2. Take the names from ZMK's lists of [key codes](https://zmk.dev/docs/keymaps/list-of-keycodes) and [behaviors](https://zmk.dev/docs/keymaps/behaviors). For example, `&kp A` sends A.
3. Run `build.sh` again, then [update over USB](#update-over-usb).

If you saved a key map in Studio before, it stays in front of the file. Use "Restore Stock Settings" in Studio to see your file again.

If the dial turns the wrong way, add `invert;` after the `steps-per-turn` line in `gen.py`, run `gen.py`, and build again.

## Bluetooth

**Not tested.** The keyboard has five profiles, one computer each. Bluetooth 4.2 or newer is required.

Pair:

1. Hold Fn and press 1 to 5 to choose a free profile.
2. Press Fn + I to send keys over Bluetooth.
3. On the computer, open the Bluetooth settings and connect to `Fondation 78`.

Change computer: Fn + the number of its profile. If USB is also connected, Fn + O switches between USB and Bluetooth.

Remove a pairing. Do both sides, or the next pairing can fail:

1. Choose the profile with Fn + its number.
2. Hold Fn, then hold 0 for 1.5 seconds.
3. On the computer, forget `Fondation 78`.

## Battery estimate

**Calculated, not measured.** The inputs are published currents and assumed hours. 80% of the cell is used. The [parts list](parts-list.md) has a 240 mAh cell.

| Use in a day | 240 mAh: `battery.py 240` | 300 mAh: `battery.py` |
|---|---|---|
| Light: 3 h active, 2 h idle, dial 2 min | 67 days | 81 days |
| Normal: 5 h active, 3.5 h idle, dial 5 min | 40 days | 49 days |
| Heavy: 10 h active, 3 h idle, dial 15 min | 21 days | 26 days |
| Normal, without the dial sensor | 172 days | 197 days |

The dial sensor uses about three quarters of the energy in the normal case. The board draw of 15 µA and the sleep draw of 5 µA are assumptions.

The keyboard sleeps after 30 minutes without a key or dial move. A key wakes it, the dial does not. It does not sleep while USB is connected.

## If you share a compiled file

This repository contains source code only. A compiled file contains the work of others, and must travel with their licence texts. After a build, the texts are in the `$ZK` folder:

| Part | Licence | Text |
|---|---|---|
| This firmware | MIT | [`LICENSES/MIT.txt`](../../LICENSES/MIT.txt) |
| ZMK | MIT | `ws/zmk/LICENSE` |
| ZMK Studio messages | MIT | `ws/zmk/modules/msgs/zmk-studio-messages/LICENSE` |
| Zephyr | Apache-2.0 | `ws/zmk/zephyr/LICENSE` |
| Arm CMSIS | Apache-2.0 | `ws/zmk/modules/hal/cmsis/LICENSE.txt` |
| Nordic nrfx | BSD-3-Clause | head of the files in `ws/zmk/modules/hal/nordic/nrfx` |
| TinyCrypt | BSD-3-Clause | head of the files in `ws/zmk/modules/crypto/tinycrypt/lib` |
| nanopb | zlib | `ws/zmk/modules/lib/nanopb/LICENSE.txt` |
| picolibc, the C library | mostly BSD | `zephyr-sdk-0.16.9/arm-zephyr-eabi/share/licenses/picolibc` |

This list is our reading of the build, not legal advice. The bootloader file is separate: it contains Adafruit's bootloader (MIT) and Nordic's SoftDevice, which has [its own licence](https://github.com/adafruit/Adafruit_nRF52_Bootloader/blob/0.11.0/lib/softdevice/s140_nrf52_6.1.1/s140_nrf52_6.1.1_license-agreement.txt). Link to Adafruit's release instead of copying it.

The USB numbers are the ZMK defaults, 1D50:615E. Get your own numbers before you sell a keyboard.

## Known limits

- Nothing was tested on hardware.
- **Dial delay:** the sensor is off most of the time. The first movement can answer about 160 ms late in use, or 510 ms after 30 seconds of rest (calculated).
- **Dial on a low battery:** the sensor needs 3.0 V. When the cell falls near 3.3 V, the dial can fail before the keys do. The firmware does not check this.
- **Dial supply dip:** each sensor start loads the 3.3 V supply for a short time. The [board page](board.md) owns this point.
- **Dial direction** is assumed.
- **Radio power:** the build uses 0 dBm. Never set `CONFIG_BT_CTLR_TX_PWR` above +4 dBm: the module could then supply only 5 mA to other parts, and the dial needs up to 6.5 mA.
- **Clock:** there is no 32 kHz crystal. The internal clock is less exact and costs some battery life. The cost is a guess.
- **Battery level** comes from the supply voltage inside the module. While USB charges the cell, the level reads too high.
- **Lights:** the firmware controls none. There is no light for pairing, Caps Lock or low battery.
- **Fondation app:** it does not listen to the ten shortcuts yet.
