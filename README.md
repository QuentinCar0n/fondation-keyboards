# Fondation keyboards

![Both keyboards side by side: the thin 78-key keyboard and the command keyboard](images/duo.webp)

Two open hardware keyboards for working with AI agents. Boards, cases, keycaps, firmware and the scripts that generate them are all here.

> **Status: design files only.** No unit of either keyboard has been built. The checks below ran on files, not on hardware. Do not order boards from this repository without your own review.

| Command keyboard | 78-key keyboard |
|---|---|
| ![Command keyboard turning](images/turn-command.webp) | ![78-key keyboard turning](images/turn-78.webp) |
| Six command keys, four lit agent keys and a dial | Thin 75% layout with a dial and a command layer |
| [Files and build guide](command-keyboard/README.md) | [Files and build guide](keyboard-78/README.md) |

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
| Schematic | Done, 0 errors | Done, 0 errors |
| Board layout | Routed, 0 errors, 0 open links | Routed, 0 errors, 0 open links |
| Factory files | Gerbers, drill, positions (draft) | Gerbers, drill, positions (draft) |
| Case and keycaps | STEP, STL, 3MF | STEP, STL |
| Firmware | Compiles, 22 logic tests pass | Compiles, 16 dial logic tests pass |
| Built and tested | No | No |

"0 errors" means that KiCad found no rule violation. It does not mean that the board works.

## Help wanted

Reviews are welcome in the [issues](https://github.com/QuentinCar0n/fondation-keyboards/issues). The most useful ones now:

- A measurement of the contact positions on a real Kailh PG1316S switch. Two sources disagree by 0.7 mm. See the [78-key risks](keyboard-78/README.md#main-risks).
- A second look at the 78-key schematic, above all the dial sensor and the power path.
- Experience with a 6u space bar on a PG1316S switch.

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
