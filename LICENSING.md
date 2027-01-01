# Licensing

Copyright 2026 QuentinCar0n.

| Files | Licence |
|---|---|
| `*/pcb`, `*/factory`, `*/print`, `*/model`, `*/bom.csv` | [CERN-OHL-S-2.0](LICENSES/CERN-OHL-S-2.0.txt) |
| `*/firmware`, `scripts`, `.github`, and the Python scripts in `*/source` | [MIT](LICENSES/MIT.txt) |
| `images`, `*/images`, `docs`, `*/docs`, README files and the other pages | [CC BY 4.0](LICENSES/CC-BY-4.0.txt) |
| Code blocks in the guides | [MIT](LICENSES/MIT.txt) |

`*/source` also holds data and exported shapes (`.json`, `.step`). They are hardware files, under CERN-OHL-S-2.0.

Shapes produced by the scripts, such as cases and keycaps, are hardware and stay under CERN-OHL-S-2.0.

Source location for the hardware: https://github.com/QuentinCar0n/fondation-keyboards

The hardware is provided without any warranty, including of merchantability, satisfactory quality and fitness for a particular purpose. See the CERN-OHL-S-2.0 for conditions.

## Parts made by others

| Part | Where | Source and licence |
|---|---|---|
| Kailh PG1316S footprint | `keyboard-78/pcb` | [marbastlib](https://github.com/ebastler/marbastlib) by ebastler, Marble and contributors, [CERN-OHL-P-2.0](LICENSES/marbastlib-CERN-OHL-P-2.0.txt). Modified December 2026: silkscreen, cap model, embedded datasheet, group and extra fields removed, keep-out arcs turned into short lines, 3D model link removed, name changed |
| Standard symbols, footprints and 3D models | boards and assembled models | [KiCad libraries](https://www.kicad.org/libraries/license/), CC BY-SA 4.0 with the KiCad design exception. The EC11E footprint is an edited copy. `keyboard-78/pcb/fondation78.pretty` holds edited copies too, except the switch above and the two staple footprints, which are our own |
| Factory design rules (`*.kicad_dru`) | both boards | Copyright 2023 Cimos, [MIT](LICENSES/factory-rules-MIT-Cimos.txt) |
| Code of conduct | `CODE_OF_CONDUCT.md` | [Contributor Covenant 2.1](https://www.contributor-covenant.org/version/2/1/code_of_conduct/), CC BY 4.0. Contact text added |
| Archivo font | `keyboard-78/source/fonts` | [SIL OFL 1.1](LICENSES/OFL-1.1-Archivo.txt) |

The firmware is built with these projects. They are not copied here:

- [ZMK](https://github.com/zmkfirmware/zmk), MIT, on Zephyr, Apache-2.0
- [Arduino core for ESP32](https://github.com/espressif/arduino-esp32), LGPL-2.1, on ESP-IDF, Apache-2.0

A compiled firmware must ship with the notices of these projects. This repository contains source code only. The [78-key firmware guide](keyboard-78/docs/firmware.md) says which notices you need.

## Credits

The ideas that inspired both keyboards are credited in the [README](README.md#inspiration). No file, drawing or picture from those products is used here. Datasheets are linked, not copied.

No patent or design-right clearance has been done. Do your own checks before making these keyboards for sale.
