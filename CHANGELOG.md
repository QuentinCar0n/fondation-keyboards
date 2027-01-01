# Changelog

Versions end in `-design` as long as no unit has been built.

## Unreleased

- The main README is now a presentation: what the keyboards do, what is inside and how they were made
- Five new animations, with the scripts that make them in `scripts/pictures`

## v0.3.0-design, 2026-12-29

Documentation release. The boards, factory files, print files and the behaviour of both firmwares are the same as in v0.2.0-design.

### Added

- For each keyboard: specifications, parts list, board and ordering guide, printing guide, illustrated assembly guide, firmware guide, user manual, test plan, and troubleshooting with repair
- Documentation index, architecture, design choices and glossary
- A paper review of both boards, pin by pin against the datasheets of the main parts
- `keyboard-78/firmware/setup.sh`, which prepares the ZMK workspace, and a HEX file from `build.sh` for the first load
- `command-keyboard/firmware/tests/check_pins.py`, which compares the firmware pins with the board
- `scripts/check.py` and automatic checks on GitHub
- Contributing guide, code of conduct, security page and issue forms

### Corrected in the documents

- 78-key: the case takes 18 screws of M2 x 5, not ten of M2 x 4. Heat-set inserts do not fit
- 78-key: the first load needs a probe that accepts 1.8 V, not a Raspberry Pi Debug Probe
- 78-key: USB alone does not power the radio module, so the first load now comes with a limited 3.7 V supply
- 78-key: about 9 mm thick at the keys with the listed feet, not 8.6 mm
- 78-key: the listed 5.0 mm battery cell has no room to swell. No suitable cell is sourced yet
- 78-key: battery life is now given for the 240 mAh cell in the parts list
- 78-key: the pinouts of the dial sensor, power switch, transistor and battery connector are now checked against their datasheets

### Known issues

New ones were found and are not fixed in the files. Read the list of the [command keyboard](command-keyboard/README.md#known-issues) and of the [78-key keyboard](keyboard-78/README.md#known-issues).

## v0.2.0-design, 2026-12-29

- 78-key: routed board with draft factory files, corrected case, nine feet
- New renders and turntables

## v0.1.0-design, 2026-12-29

- First public files of both keyboards. The 78-key board was not finished. Do not use this version
