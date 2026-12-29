# Contributing

Thank you for looking at this project. Neither keyboard has been built yet, so reviews and measurements help more than new features.

## Most useful now

1. Read a schematic or a board and report what looks wrong. Use the "Design review" issue form.
2. Measure a real part that the design depends on. The open points are in the known issues of the [command keyboard](command-keyboard/README.md) and the [78-key keyboard](keyboard-78/README.md).
3. Build a small test sample, for example one keycap on one switch, and share the numbers.
4. Follow a guide and tell us where you got stuck.

If you build a complete board, follow the test plan of that keyboard and open a "Build report" issue. Bad results are as useful as good ones.

## Rules for changes

- **Say what is true.** Write "calculated", "estimated" or "not tested" when that is the case. Do not write that something works before a built unit shows it.
- **Give a source** for each part number, price and dimension. Add the date to a price.
- **One subject for each pull request.**
- **Bring only what you may share.** No CAD models, drawings or datasheets from a manufacturer unless their licence allows it. Link to them instead. Add each outside part to [LICENSING.md](LICENSING.md).
- **No personal data:** no local folder paths, no serial numbers, no location in photos.
- Write documentation in short, plain English sentences.

By opening a pull request you agree that your work is published under the licence of the files that you change. See [LICENSING.md](LICENSING.md).

## Files that go together

| If you change | Update also |
|---|---|
| A schematic or a board | The other one, `pcb/schematic.pdf`, `factory/`, `bom.csv`, the board pictures and the pin map |
| A pin | The firmware pin table, then the pin check |
| A case or cap script | The files in `print/` and `model/` |
| The key map | The firmware guide, the user manual and the key map picture |
| A part | `bom.csv`, `factory/bom-assembly.csv` and the parts list page |

## Checks before you open a pull request

This one needs Python 3.9 or later and a git clone. It does not run in a downloaded ZIP file:

```sh
python3 scripts/check.py
```

It reads the links, compares the assembly lists with the boards, checks that the print files are closed, and looks for secrets and local paths. Add `--web` to open the web links too. Some shops refuse robots, so read those by hand.

Firmware logic, on your computer:

```sh
c++ -std=c++17 command-keyboard/firmware/tests/essais.cpp -o essais && ./essais
python3 command-keyboard/firmware/tests/check_pins.py
sh keyboard-78/firmware/tests/run.sh
```

Boards, with KiCad 10:

```sh
kicad-cli pcb drc --schematic-parity --severity-error --exit-code-violations command-keyboard/pcb/clavier.kicad_pcb
kicad-cli pcb drc --schematic-parity --severity-error --exit-code-violations keyboard-78/pcb/fondation78.kicad_pcb
```

GitHub runs the same checks on each pull request.

## Releases

Versions end in `-design` until a unit has been built and has passed its test plan. There will be no 1.0 before that. Each release is listed in the [changelog](CHANGELOG.md).

## Conduct

The [code of conduct](CODE_OF_CONDUCT.md) applies here. For security problems, read [SECURITY.md](SECURITY.md).
