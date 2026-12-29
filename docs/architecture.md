# Architecture

> Neither keyboard has been built. This page describes the design.

## Which keyboard

| | Command keyboard | 78-key keyboard |
|---|---|---|
| Purpose | A few commands beside your normal keyboard | Your normal keyboard, plus the same commands |
| Controls | 6 command keys, 4 lit agent keys, dial with push | 78 keys, dial without push |
| Power | USB-C, no battery | Lithium battery, charged over USB-C |
| Connection | Bluetooth | Bluetooth or USB |
| Switches | MX, changed by hand | Kailh PG1316S, soldered by reflow |
| Soldering at home | None if the factory assembles the board | Wire holders for the wide keys, plus a debug probe for the first load |
| Difficulty | Lower | High |

Start with the command keyboard if this is your first build.

## How the parts work together

```mermaid
flowchart LR
  subgraph C["Command keyboard"]
    CK["10 MX switches"] --> CM["ESP32-S3 module"]
    CD["Encoder with push"] --> CM
    CM --> CL["4 state lights"]
    CP["USB-C 5 V"] --> CR["3.17 V regulator"] --> CM
  end
  subgraph K["78-key keyboard"]
    KK["78 switches and diodes"] --> KM["nRF52840 module"]
    KD["Magnet and AS5600 sensor"] --> KM
    KU["USB-C"] --> KC["Charger"] --> KB["Lithium cell"] --> KM
    KU --> KM
  end
  CM -- "Bluetooth keyboard and wheel" --> H["Computer"]
  H -- "4 state bytes" --> CM
  KM -- "Bluetooth or USB keyboard" --> H
```

## The shared command set

Both keyboards send the same shortcuts: Ctrl + Option + Shift with one more key.

| Command | Key | Command keyboard | 78-key keyboard, Fondation key held |
|---|---|---|---|
| Accept | F13 | Accept | Enter |
| Continue | F16 | Continue | Space |
| Dictate | F17 | Dictate | D |
| Next chat | F18 | Next chat | Tab |
| Stop | F19 | Stop | Esc |
| Refuse | F20 | Refuse | Delete |
| Agent 1 to 4 | 1 to 4 | Agent keys | 1 to 4 |

**No app answers to these shortcuts yet.** Any program that can react to a keyboard shortcut can use them.

An app that listens to Accept should protect its user. It should act only on a request that is visible on the screen, and ask again on the screen for a risky one. Any paired keyboard can send the same shortcut.

## State lights

Only the command keyboard has them. The computer writes four bytes to HID output report 3, one byte for each agent. The keyboard turns the lights off when no report has come for 10 seconds, so an old state never stays on. The [firmware guide](../command-keyboard/docs/firmware.md) gives the values. No program in this repository sends them yet.

## Where things are

| Folder, in each keyboard | Content | Made from |
|---|---|---|
| `pcb` | KiCad project: the source of the board | Edited in KiCad |
| `factory` | Draft files for a factory | Exported from the KiCad board |
| `source` | Scripts for the case, knob and caps | Edited by hand |
| `print` | Files for a printer | Exported by the scripts |
| `model` | Complete keyboard to look at | Board plus printed parts |
| `firmware` | Program and its tests | Edited by hand |
| `docs` | Guides and their pictures | Edited by hand |

Some names in the command keyboard are French: `clavier` is keyboard, `panneau` is panel, `noyau` is core, `essais` is tests, `socle` is base, `capuchon` is keycap and `galet` is the name of our cap shape.
