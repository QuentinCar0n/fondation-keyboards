<p align="center">
  <img src="images/animated/duo.webp" alt="The two keyboards side by side: a wave runs over the keys, the dials turn and the agent keys light up" width="100%">
</p>

<h1 align="center">Fondation keyboards</h1>

<p align="center">
  Two open hardware keyboards made for working with AI agents.<br>
  See what your agents are doing. Answer them with one key.
</p>

<p align="center">
  <a href="command-keyboard/README.md"><b>Command keyboard</b></a> ·
  <a href="keyboard-78/README.md"><b>78-key keyboard</b></a> ·
  <a href="#how-it-was-made"><b>How it was made</b></a> ·
  <a href="docs/README.md"><b>Documentation</b></a>
</p>

## The command keyboard

![An agent key turns from blue to amber, the Accept key is pressed, and the agent key turns green](images/animated/command.webp)

Ten keys and a dial that sit beside your normal keyboard. The top row is your agents, the bottom row is your answers.

Each agent has its own frosted key, and its colour says where the work stands:

| Blue, breathing | Amber, blinking | Green | Red |
|---|---|---|---|
| Working | Waiting for you | Finished | Stopped |

In the animation, agent 2 needs an answer. You press **Accept**, and it finishes its work.

The other keys are **Continue**, **Dictate**, **Next chat**, **Stop** and **Refuse**. The dial scrolls. Every switch sits in a socket, so you can change one by hand. A steel bar in the base keeps it still on the desk.

[Explore the command keyboard](command-keyboard/README.md)

## The 78-key keyboard

![The magnetic dial of the 78-key keyboard turns, then the arrow keys are pressed](images/animated/dial.webp)

A complete Mac layout, about 9 mm thick at the keys. It works over Bluetooth with five devices, or over USB-C.

The dial is held by a magnet: it lifts off, and a sensor under the case reads it without contact. Hold the light blue **F** key and the same keyboard sends the agent commands: Enter accepts, Delete refuses, Space continues.

[Explore the 78-key keyboard](keyboard-78/README.md)

## What is inside

Each keyboard opens like a stack. Every layer you see is in this repository.

![The command keyboard opens layer by layer: keycaps, switches, board, steel bar and base](images/animated/open-command.webp)

From top to bottom: resin keycaps and knob, MX switches, a night blue board with its ESP32-S3 radio module, the steel bar, the printed base and its feet.

![The 78-key keyboard opens layer by layer: keycaps, switches, board and case](images/animated/open-78.webp)

Here: 78 keycaps, low-profile Kailh switches with steel wires under the wide keys, a 1 mm board with its nRF52840 module, and the case.

## How it was made

Both keyboards start as code and end as files that a factory or a 3D printer can read.

```mermaid
flowchart LR
  A["Layout<br>positions and sizes"] --> B["Case and keycaps<br>Python scripts"]
  A --> C["Board<br>KiCad"]
  B --> D["3D model"]
  C --> D
  C --> E["Firmware<br>ZMK and Arduino"]
  D --> F["Animations<br>Blender"]
```

1. **The layout comes first.** For the 78-key keyboard, [one file](keyboard-78/source/layout.json) holds the place and size of each key. The caps and the 3D model read it, so they stay aligned.
2. **Shapes are written, not drawn.** The cases, knobs and keycaps are Python scripts that use build123d and CadQuery. Change a number, run the script, and you get a new part to print.
3. **The boards are made in KiCad.** The blue face of the command keyboard is the board itself, with its labels printed on it. The 78-key board carries 183 parts on a sheet 1 mm thick.
4. **The firmware gives it behaviour.** The command keyboard runs its own small program: keys, dial, and lights that go out when the computer stops talking. The 78-key keyboard uses ZMK, with our own driver for the dial.
5. **Everything meets in 3D.** Board, case, switches and caps are put together in one model. The animations on this page are rendered from it, with [this script](scripts/pictures/animate.py).

| The 78-key board | The command board |
|---|---|
| ![78-key board, parts side](keyboard-78/images/pcb-parts-side.webp) | ![Command keyboard board, visible side](command-keyboard/images/pcb-visible-side.webp) |

The reasons behind each choice are in [design choices](docs/design-choices.md).

## Turn it around

| Command keyboard | 78-key keyboard |
|---|---|
| ![Command keyboard turning](images/turn-command.webp) | ![78-key keyboard turning](images/turn-78.webp) |
| [Open the 3D model](command-keyboard/model/command-keyboard.stl) | [Open the 3D model](keyboard-78/model/keyboard78.stl) |

## Make it yours

This is a design project. No unit has been built yet, no app is linked to the agent keys yet, and every picture is a computer render. Each keyboard page shows where its files stand.

| | Command keyboard | 78-key keyboard |
|---|---|---|
| Discover | [Overview](command-keyboard/README.md) | [Overview](keyboard-78/README.md) |
| Print | [Base, knob and caps](command-keyboard/docs/printing.md) | [Case and caps](keyboard-78/docs/printing.md) |
| Assemble | [Step by step, with pictures](command-keyboard/docs/assembly.md) | [Step by step, with pictures](keyboard-78/docs/assembly.md) |
| Program | [Firmware](command-keyboard/docs/firmware.md) | [Firmware](keyboard-78/docs/firmware.md) |
| Use | [User manual](command-keyboard/docs/user-manual.md) | [User manual](keyboard-78/docs/user-manual.md) |

All the pages are in the [documentation](docs/README.md). Ideas and reviews are welcome: see [how to contribute](CONTRIBUTING.md).

## Inspiration

The command keyboard takes general ideas from the Work Louder Creator Micro 2 and Codex Micro: lit keys that show a state, a dial and a heavy base. The 78-key keyboard takes general ideas from the EMO Altar II: a very thin body, a 75% layout and a removable dial.

This project is independent. It is not affiliated with, endorsed by or sponsored by Work Louder, OpenAI or Electronic Materials Office, and contains none of their files, logos or artwork. Product names belong to their owners.

## Licences

Hardware under CERN-OHL-S-2.0, firmware and scripts under MIT, pictures and documentation under CC BY 4.0. Details in [LICENSING.md](LICENSING.md).
