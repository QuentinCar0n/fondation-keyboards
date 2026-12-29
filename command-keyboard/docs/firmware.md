# Firmware

[Command keyboard](../README.md) · Before: [Assembly](assembly.md) · Next: [User manual](user-manual.md)

> Never run on a real board. The program compiles, and its logic passes 22 tests on a computer. Every step that needs a keyboard is marked "Not tested".

The program is an Arduino sketch in two files:

- [`clavier_v2.ino`](../firmware/clavier_v2/clavier_v2.ino): pins, Bluetooth, lights, main loop.
- [`noyau.h`](../firmware/clavier_v2/noyau.h): key codes, debouncing, dial, light patterns, pairing gesture. It needs no hardware, so a computer can test it.

The comments are in French.

## Build

You need [arduino-cli](https://arduino.github.io/arduino-cli/latest/installation/) (used here: 1.5.1) and the ESP32 core by Espressif, version **3.3.11**. Run the commands from the root of the repository.

1. Install the core once. Not tested on a computer without it:

   ```sh
   arduino-cli core update-index --additional-urls https://espressif.github.io/arduino-esp32/package_esp32_index.json
   arduino-cli core install esp32:esp32@3.3.11 --additional-urls https://espressif.github.io/arduino-esp32/package_esp32_index.json
   ```

2. Compile:

   ```sh
   arduino-cli compile --fqbn esp32:esp32:esp32s3:USBMode=hwcdc,CDCOnBoot=cdc,FlashSize=8M,PartitionScheme=default_8MB,PSRAM=disabled --output-dir firmware-build command-keyboard/firmware/clavier_v2
   ```

   Expected: 594,229 bytes, 17% of the program space, and 28,880 bytes, 8% of the memory.

The same settings in the Arduino IDE:

| Menu | Choose |
|---|---|
| Board | ESP32S3 Dev Module |
| USB Mode | Hardware CDC and JTAG |
| USB CDC On Boot | Enabled |
| Flash Size | 8MB (64Mb) |
| Partition Scheme | 8M with spiffs (3MB APP/1.5MB SPIFFS) |
| PSRAM | Disabled |

**Why PSRAM is disabled.** The end of the module name, N8R2, means 8 MB of flash and 2 MB of extra memory (PSRAM). The program uses only 8% of the normal memory, so the extra memory stays off. If you need it one day, choose "QSPI PSRAM". Never choose "OPI PSRAM": that is for the R8 modules.

## Load

Not tested. Use a USB cable that carries data.

1. Connect the board. List the ports: `arduino-cli board list`.
2. Load the program, with your port in place of `PORT`:

   ```sh
   arduino-cli upload -p PORT --fqbn esp32:esp32:esp32s3:USBMode=hwcdc,CDCOnBoot=cdc,FlashSize=8M,PartitionScheme=default_8MB,PSRAM=disabled --input-dir firmware-build
   ```

3. Unplug USB and connect it again.
4. The four agent lights must pulse white slowly. The keyboard waits for pairing.

If the port does not appear, or the load fails, use the recovery below.

## Recovery

A bad program cannot lock the module: the update mode is in its fixed memory. Not tested.

1. Unplug USB.
2. Hold **Agent 4**. Connect USB. Release the key after one second.
3. The lights stay off, and a serial port appears.
4. Load the program again.
5. Unplug USB and connect it again without holding a key. The keyboard does not leave the update mode alone.

Without a working key: connect TP4 (BOOT) to TP1 (GND) while you plug USB in.

If USB itself does not work: use a serial adapter with **3.3 V signals**. Connect GND to TP1, its RX to TP2, its TX to TP3. Leave its supply wire open. Hold TP4 to GND, touch TP8 (EN) to GND for a moment, then upload through the adapter. Power still comes from USB-C or from a limited 5 V supply on TP6, never from both.

**Erase everything.** The build also gives `clavier_v2.ino.merged.bin`, one file for the complete 8 MB. It deletes the pairing too. With [esptool](https://docs.espressif.com/projects/esptool/en/latest/esp32s3/) 5:

```sh
esptool --chip esp32s3 --port PORT write-flash 0x0 firmware-build/clavier_v2.ino.merged.bin
```

After that, delete "Clavier Fondation" from the Bluetooth list of your computer and pair again.

## Key map

![Key map: six command keys in front, four agent keys and the dial behind](images/key-map.svg)

Each control sends Ctrl + Shift + Option (Alt on Windows and Linux) with one more key.

| Control | Key | Name in `CODES` | Code |
|---|---|---|---|
| Accept | F13 | K1 | 0x68 |
| Continue | F16 | K2 | 0x6B |
| Dictate | F17 | K3 | 0x6C |
| Next chat | F18 | K4 | 0x6D |
| Stop | F19 | K5 | 0x6E |
| Refuse | F20 | K6 | 0x6F |
| Agent 1 to 4 | 1 to 4 | AG1 to AG4 | 0x1E to 0x21 |
| Dial push | End | CLIC | 0x4D |
| Dial turn | Mouse wheel, no modifiers | | |

F14 and F15 are left out because macOS can use them for the screen brightness.

How a key behaves:

- One press sends one command: press and release at once. Holding a key does not repeat it.
- A press must be stable for 15 ms. Shorter noise is ignored.
- Without a Bluetooth connection, a press is lost. It is not sent later.
- The dial counts two electrical changes for one step. This must be confirmed on a real encoder, and so must the direction.

## Change the keys

1. Open `noyau.h` and find `CODES`. The order is: Accept, Continue, Dictate, Next chat, Stop, Refuse, Agent 1 to 4, dial push.
2. Replace a code. The numbers are "Keyboard/Keypad" usage codes from the [HID Usage Tables](https://usb.org/document-library/hid-usage-tables-17) of the USB organisation. Examples: A is 0x04, Enter is 0x28, Escape is 0x29, F13 is 0x68.
3. `MODIFS` sets the modifiers of **all** keys: 0x01 is left Ctrl, 0x02 left Shift, 0x04 left Option or Alt, 0x08 left Command or Windows. Add the numbers together. For no modifier, write 0.
4. Run the tests below. They refuse two equal codes, and F14 or F15.
5. Compile and load.

The codes are places on a keyboard, not letters. On a computer with another layout, such as French, the same code can give another character.

### Change the labels

| Label | Where |
|---|---|
| Icons on our caps | Table `D` in `source/modele/galets.py`. See [printing](printing.md#change-the-shape) |
| Text on the board | Silkscreen in KiCad, before you order. See [change the board](board.md#change-the-board) |
| Text on a finished board | A thin printed label over the French word. No template is given |

## Pairing rules

- A keyboard with no paired computer is open: the lights pulse white, one pulse every 1.5 seconds. **There is no time limit and no code.**
- The first computer that pairs closes it. Another computer is then refused and forgotten.
- Holding Accept and Refuse together for 5 seconds disconnects the computer, forgets it and opens pairing again. **Both keys also send their normal command when you press them.**
- The link is encrypted. Without a code, it cannot prove which computer is on the other side.

## Lights from the computer

The keyboard shows only what the computer sends. It never guesses a state. **No program in this repository sends the states yet.**

Send HID output report number 3 with exactly four bytes, one for each agent, 1 to 4:

| Byte | State | Light |
|---|---|---|
| 0 | No agent | Off |
| 1 | Working | Blue, breathing every 3 seconds |
| 2 | Waiting for you | Amber, on 0.6 s, off 0.4 s |
| 3 | Finished | Green, steady |
| 4 | Stopped | Red, steady |

- A report with another length, or with a byte above 4, is ignored completely.
- The lights go off **10 seconds** after the last good report, and at once if Bluetooth drops. Send the states every few seconds, even without a change.
- The program limits the sum of the lights to 40 mA, calculated. Four bright lights are dimmed together.

Find the device by vendor 0x303A, product 0x8001, usage page 0xFF60, usage 1. An example in Python follows. Install its package first: `python3 -m pip install hidapi`. It was run without a keyboard, where it ends with "Keyboard not found". The rest is **not tested**:

```python
import sys
import time
import hid

states = [int(x) for x in sys.argv[1:5]]   # for example: 1 2 3 0
assert len(states) == 4 and all(0 <= s <= 4 for s in states)
path = next((d["path"] for d in hid.enumerate(0x303A, 0x8001)
             if d["usage_page"] == 0xFF60 and d["usage"] == 1), None)
if path is None:
    sys.exit("Keyboard not found")
keyboard = hid.device()
keyboard.open_path(path)
while True:
    keyboard.write(bytes([3, *states]))    # report number, then agents 1 to 4
    time.sleep(3)
```

The system can ask for a permission before a program opens a keyboard, for example "Input Monitoring" on macOS.

## Factory test

It checks keys, dial and lights without Bluetooth. Not tested on hardware.

1. Connect USB. Open the port: `arduino-cli monitor -p PORT`.
2. Send a capital `T`. The keyboard answers `ESSAI rev B1`.
3. The four lights change together: red, green, blue, 0.7 seconds each.
4. Press each key and turn the dial:

   | You do | It prints |
   |---|---|
   | Accept to Refuse | `TOUCHE 1` to `TOUCHE 6` |
   | Agent 1 to 4 | `TOUCHE 7` to `TOUCHE 10` |
   | Push the dial | `TOUCHE 11` |
   | Turn the dial | `MOLETTE 1` one way, `MOLETTE -1` the other way. A fast turn gives larger numbers |

5. Send a capital `F` to stop, or unplug USB.

During the test, no key and no wheel step goes to the computer. The pairing gesture still works, so do not hold Accept and Refuse together.

## Tests

Logic, on your computer. Expected last line: `22 passés, 0 échoués`, 22 passed and 0 failed.

```sh
c++ -std=c++17 command-keyboard/firmware/tests/essais.cpp -o essais && ./essais
```

Pins, against the KiCad board. Python 3, nothing to install. Expected last line: `14 pins compared, 0 different`.

```sh
python3 command-keyboard/firmware/tests/check_pins.py
```

## Before you sell or share built units

- Replace the USB vendor and product numbers in `hid->pnp(...)`. 0x303A belongs to Espressif.
- Ship the notices of the Arduino core and ESP-IDF. See [LICENSING.md](../../LICENSING.md).
- The radio module has its own approvals. They do not cover your complete object.
