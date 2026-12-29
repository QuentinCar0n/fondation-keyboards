# Fondation keyboards

![Both keyboards side by side: the thin 78-key keyboard and the command keyboard](images/duo.webp)

Two open hardware keyboards for working with AI agents. Boards, cases, keycaps, firmware and the scripts that generate them are all here.

[![Checks](https://github.com/QuentinCar0n/fondation-keyboards/actions/workflows/checks.yml/badge.svg)](https://github.com/QuentinCar0n/fondation-keyboards/actions/workflows/checks.yml)

> **Status: design files only.** No unit of either keyboard has been built. The checks below ran on files, not on hardware. Do not order boards from this repository without your own review.

| Command keyboard | 78-key keyboard |
|---|---|
| ![Command keyboard turning](images/turn-command.webp) | ![78-key keyboard turning](images/turn-78.webp) |
| Six command keys, four lit agent keys and a dial | Thin 75% layout with a dial and a command layer |
| Bluetooth, USB-C power, no battery, hot-swap switches | Bluetooth and USB, battery, soldered switches |
| [Open the command keyboard](command-keyboard/README.md) | [Open the 78-key keyboard](keyboard-78/README.md) |

All pictures are computer renders.

## A closer look

![78-key keyboard, three-quarter view](keyboard-78/images/hero.webp)

| Inside the 78-key keyboard | Every layer |
|---|---|
| ![Switches and board without keycaps](keyboard-78/images/inside.webp) | ![Exploded view of the 78-key keyboard](keyboard-78/images/exploded.webp) |
| **Command keyboard** | **Every layer** |
| ![Command keyboard, three-quarter view](command-keyboard/images/hero.webp) | ![Exploded view of the command keyboard](command-keyboard/images/exploded.webp) |

The routed 78-key board:

![78-key board, parts side](keyboard-78/images/pcb-parts-side.webp)

## State of the files

| | Command keyboard | 78-key keyboard |
|---|---|---|
| Schematic | Done, 0 errors, 6 library warnings | Done, 0 errors |
| Board layout | Routed, 0 errors, 0 open links, 36 silkscreen warnings | Routed, 0 errors, 0 open links |
| Pins against datasheets | Checked on paper | Checked on paper |
| Factory files | Gerbers, drill, positions (**unbuilt draft**) | Gerbers, drill, positions (**unbuilt draft**) |
| Case and keycaps | STEP, STL, 3MF | STEP, STL |
| Firmware | Compiles, 22 logic tests pass | Compiles, 16 dial logic tests pass |
| Guides | Written, not followed by anyone yet | Written, not followed by anyone yet |
| Built and tested | **No** | **No** |

"0 errors" means that KiCad found no rule violation. It does not mean that the board works. Each keyboard lists its [known](command-keyboard/README.md#known-issues) [issues](keyboard-78/README.md#known-issues).

## Documentation

The [documentation index](docs/README.md) links every page. The main ones:

| | Command keyboard | 78-key keyboard |
|---|---|---|
| What it is | [Overview](command-keyboard/README.md), [specifications](command-keyboard/docs/specifications.md) | [Overview](keyboard-78/README.md), [specifications](keyboard-78/docs/specifications.md) |
| Get the parts | [Parts and prices](command-keyboard/docs/parts-list.md), [board](command-keyboard/docs/board.md), [printing](command-keyboard/docs/printing.md) | [Parts and prices](keyboard-78/docs/parts-list.md), [board](keyboard-78/docs/board.md), [printing](keyboard-78/docs/printing.md) |
| Build it | [Assembly](command-keyboard/docs/assembly.md), [firmware](command-keyboard/docs/firmware.md), [test plan](command-keyboard/docs/test-plan.md) | [Assembly](keyboard-78/docs/assembly.md), [firmware](keyboard-78/docs/firmware.md), [test plan](keyboard-78/docs/test-plan.md) |
| Use and repair it | [User manual](command-keyboard/docs/user-manual.md), [troubleshooting](command-keyboard/docs/troubleshooting.md) | [User manual](keyboard-78/docs/user-manual.md), [troubleshooting](keyboard-78/docs/troubleshooting.md) |

How the project fits together: [architecture](docs/architecture.md), [design choices](docs/design-choices.md), [glossary](docs/glossary.md), [changelog](CHANGELOG.md).

## Help wanted

Reviews and measurements are welcome in the [issues](https://github.com/QuentinCar0n/fondation-keyboards/issues/new/choose). The most useful ones now:

- The contact positions on a real Kailh PG1316S switch. Its drawing does not agree with itself by 0.7 mm. See [what to measure](keyboard-78/docs/board.md#before-you-order).
- A 6u space bar on one PG1316S switch with steel wires. See [the sample](keyboard-78/docs/printing.md#space-bar-sample).
- A second look at both schematics, above all the battery path of the 78-key keyboard.
- One printed "Galet" keycap on a real MX switch.

Read [CONTRIBUTING.md](CONTRIBUTING.md) first. Report security problems [in private](SECURITY.md).

## 3D models

GitHub opens the STL files in its 3D viewer:

- [Command keyboard](command-keyboard/model/command-keyboard.stl)
- [78-key keyboard](keyboard-78/model/keyboard78.stl)

Coloured GLB versions are in the same folders. The complete STEP assemblies are in the [releases](https://github.com/QuentinCar0n/fondation-keyboards/releases).

## Licences

Hardware is under CERN-OHL-S-2.0, firmware and scripts under MIT, pictures and documentation under CC BY 4.0. Parts made by others keep their own licences. See [LICENSING.md](LICENSING.md).

## Inspiration

The command keyboard takes general ideas from the Work Louder Creator Micro 2 and Codex Micro: lit keys that show a state, a dial and a heavy base. The 78-key keyboard takes general ideas from the EMO Altar II: a very thin body, a 75% layout and a removable dial.

This project is independent. It is not affiliated with, endorsed by or sponsored by Work Louder, OpenAI or Electronic Materials Office. It contains none of their design files, logos or artwork. Product names belong to their owners.

No patent or design-right clearance has been done. Do your own checks before making these for sale.
