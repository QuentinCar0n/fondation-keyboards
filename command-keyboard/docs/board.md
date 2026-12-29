# Board

[Command keyboard](../README.md) · Before: [Printing](printing.md) · Next: [Assembly](assembly.md)

> Never built. The factory files are **unbuilt drafts**. No factory has accepted them. Do not order before you finish the [review list](#review-list-before-you-order), and print the base and knob first.

| Parts side, hidden under the keyboard | Visible side |
|---|---|
| ![Board, parts side: radio module, sockets, USB connector](../images/pcb-parts-side.webp) | ![Board, visible side: key labels and encoder](../images/pcb-visible-side.webp) |

KiCad shows its default green here. The board is meant to be night blue.

**Mind the sides.** KiCad and the factory files call the parts side "front" or "top". In the finished keyboard that side is **underneath**. Only the encoder ENC1 sits on the visible side.

## How it works

```mermaid
flowchart LR
  USB["J1 USB-C"] -->|5 V| REG["U3 regulator 3.17 V"] --> MCU["U1 ESP32-S3 module"]
  USB -->|D+ D-| ESD["U2 ESD protection"] --> MCU
  USB -->|5 V| LS["U4 level shifter"]
  USB -->|5 V| LED["D4 to D1 agent lights"]
  MCU -->|GPIO38| LS --> LED
  KEYS["10 switches, 1k each"] --> MCU
  ENC["ENC1 dial with push"] --> MCU
  MCU -. Bluetooth .-> PC["Computer"]
```

- Each key joins one pin to ground. There is no matrix, so all keys can be held together.
- R23 and R24 set the regulator: 0.55 V x (1 + 39 / 8.2) = 3.166 V.
- The lights need a stronger data signal than the module gives. U4 lifts it to 5 V. R26 holds the data line low at start.
- The light data goes through agent 4 first, then 3, 2 and 1.

The full circuit is in the [schematic PDF](../pcb/schematic.pdf).

## Pin map

| Control | GPIO | Module pad | Net |
|---|---|---|---|
| Accept, K1 | 14 | 22 | MCU_K1 |
| Continue, K2 | 13 | 21 | MCU_K2 |
| Dictate, K3 | 12 | 20 | MCU_K3 |
| Next chat, K4 | 11 | 19 | MCU_K4 |
| Stop, K5 | 10 | 18 | MCU_K5 |
| Refuse, K6 | 18 | 11 | MCU_K6 |
| Agent 1, A1 | 21 | 23 | MCU_A1 |
| Agent 2, A2 | 47 | 24 | MCU_A2 |
| Agent 3, A3 | 48 | 25 | MCU_A3 |
| Agent 4, A4 | 0, boot pin | 27 | MCU_A4 |
| Dial push | 17 | 10 | MCU_ROT_SW |
| Dial A | 16 | 9 | MCU_ROT_A |
| Dial B | 15 | 8 | MCU_ROT_B |
| Light data | 38 | 31 | LED_3V |
| USB D-, D+ | 19, 20 | 13, 14 | USB_DM, USB_DP |
| Serial TX, RX | 43, 44 | 37, 36 | TXD, RXD |

GPIO3, 45 and 46 are not connected, which gives the correct start settings. GPIO35 to 37 are not used.

## Test points

![Test points on the parts side of the board, with the use of each one](images/test-points.svg)

All eight are on the parts side. Reach them before the board goes into the base.

| Point | Printed name | Net | Use |
|---|---|---|---|
| TP1 | GND | GND | Black probe |
| TP2 | TX | TXD | Serial output, 3.17 V level |
| TP3 | RX | RXD | Serial input, 3.17 V level |
| TP4 | BOOT | MCU_A4 | To GND at start: update mode |
| TP5 | LED | LED_5V | Light data after U4. Not a supply |
| TP6 | 5V | VBUS | USB supply |
| TP7 | 3V2 | +3V2 | Must read 3.07 to 3.27 V |
| TP8 | EN | EN | To GND for a moment: restart |

## Checked against the datasheets

The pins and pads of these parts were compared with the maker's document on 2026-12-29. This is a check on paper.

| Part | Datasheet |
|---|---|
| U1 ESP32-S3-WROOM-1-N8R2, all 41 pads | [Espressif](https://www.espressif.com/sites/default/files/documentation/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf) |
| U2 USBLC6-2SC6 | [ST](https://www.st.com/resource/en/datasheet/usblc6-2.pdf) |
| U3 TLV75901PDRVR. The KiCad symbol is named TLV75801PDRV, with the same pins | [TI](https://www.ti.com/lit/ds/symlink/tlv759p.pdf) |
| U4 SN74AHCT1G125DBVR | [TI](https://www.ti.com/lit/ds/symlink/sn74ahct1g125.pdf) |
| D1 to D4 SK6812MINI-E, mounting direction included | [OPSCO, through LCSC](https://www.lcsc.com/datasheet/C5149201.pdf) |
| J1 TYPE-C-31-M-12 | [HRO, through LCSC](https://www.lcsc.com/datasheet/C165948.pdf) |
| ENC1 EC11E15244G1 | [Alps, through LCSC](https://www.lcsc.com/datasheet/C370970.pdf) |
| JK1 to JK6, JA1 to JA4 sockets | [HanElectricity, through LCSC](https://www.lcsc.com/datasheet/C41430893.pdf) |

## KiCad files

Use KiCad 10 with its standard libraries. Open `pcb/clavier.kicad_pro`.

- Two footprints of our own are in `pcb/clavier.pretty`. All others come from the KiCad libraries. The project finds them through the normal KiCad settings, with no path to change.
- `factory/panneau.kicad_pcb` is the panel: one board, two rails, eight break-off tabs. It opens too, but its folder has no copy of `clavier.pretty`. The footprints are stored in the board file, so nothing is missing on the board.
- The comments, net names and sheet texts are partly French.

Check a clean copy, from the root of the repository:

```sh
kicad-cli sch erc --severity-all -o erc.rpt command-keyboard/pcb/clavier.kicad_sch
kicad-cli pcb drc --schematic-parity --severity-all -o drc.rpt command-keyboard/pcb/clavier.kicad_pcb
kicad-cli pcb drc --severity-all -o panel.rpt command-keyboard/factory/panneau.kicad_pcb
```

Result with KiCad 10.0.8: 0 errors, 0 open links and 0 differences with the schematic. Six electrical warnings remain, all "symbol differs from the library copy". On the board and on the panel, 36 silkscreen warnings remain.

### What the rule check does not look at

The project turns 14 checks off: duplicate, extra and missing footprint, footprint filters, footprint type, library footprint issues, library footprint mismatch, missing courtyard, plated and unplated holes inside a courtyard, dangling track, dangling via, track not centred on a via, and tuning profile geometry.

With all of them on, the main board still has 0 errors. The new warnings are 39 footprints that differ from the library copy, 4 ground vias that end on one side, and 3 tracks not centred on a via. The panel adds 52 missing courtyards and 63 unknown libraries, from its break-off holes, tooling holes and our own footprints. A person has not reviewed these one by one.

## Factory files

| File | Use |
|---|---|
| [`factory/gerbers/`](../factory/gerbers) | Copper, mask, paste, silkscreen, outline, two drill files |
| [`factory/bom-assembly.csv`](../factory/bom-assembly.csv) | 22 part types, 60 parts, with order codes |
| [`factory/positions.csv`](../factory/positions.csv) | Position, side and rotation of the same 60 parts |
| [`factory/netlist-test.d356`](../factory/netlist-test.d356) | Electrical test of the bare board |

There is no paste file for the visible side. This is correct: its only part, ENC1, is through-hole.

| Value | Board | Factory limit, read 2026-12-29 |
|---|---|---|
| Track and gap | 0.15 mm | 0.10 mm |
| Via | 0.6 mm with a 0.3 mm hole. 0.2 mm holes under the module | 0.15 mm hole |
| Tabs | 8 of 5 mm, with 0.5 mm holes at 0.8 mm pitch | Within the JLCPCB panel rules |
| Rails | 6 mm and more | 5 mm |

Limits from the [JLCPCB capability page](https://jlcpcb.com/capabilities/pcb-capabilities).

## Review list before you order

Do not pay while one line is open.

- [ ] The base and the knob are printed and the [first prints](printing.md#first-test-prints) passed.
- [ ] You read the [known issues](../README.md#known-issues), above all the missing fuse.
- [ ] You ran the three KiCad checks above.
- [ ] You made the zip file again and looked at every layer in the preview of the factory.
- [ ] The factory agreed in writing to the panel, with the radio module 6.1 mm past the board edge, in the cut-out of the rail.
- [ ] The factory agreed to ENC1 on the opposite side, or you delete its line from **both** `bom-assembly.csv` and `positions.csv` and solder it by hand on the visible side.
- [ ] The rotation of each part is right in the preview. Look first at U1, U2, U3, U4, J1, D1 to D4 and the ten sockets. The rotations were **not** checked against the factory library.
- [ ] The lights D1 to D4 are reverse mount: they sit on the parts side and shine through the board.
- [ ] Every part is in stock. Two [replacements](parts-list.md#board-parts) are listed.
- [ ] You accept that this is a first prototype, and you ordered the smallest quantity.

## Order, step by step

The names below follow the JLCPCB form. They can change. **Not tested**: nobody has placed this order. Price of the bare panel: not known.

1. Make the zip file, from the root of the repository:

   ```sh
   zip -j command-keyboard-gerbers.zip command-keyboard/factory/gerbers/*.gbr command-keyboard/factory/gerbers/*.drl
   ```

   It holds 10 files: eight Gerbers and two drill files.
2. Upload it on the order page. Check that the size read is about 146 x 87 mm and that there are 2 layers.
3. Set the board:

   | Setting | Value |
   |---|---|
   | Base material | FR-4 |
   | Layers | 2 |
   | Quantity | The smallest that the form allows |
   | Delivery format | Panel by customer, 1 design, 1 x 1 |
   | Thickness | 1.6 mm |
   | Colour | Blue. The exact shade is not known before you see it |
   | Silkscreen | White |
   | Surface finish | ENIG. The job file says "None" because KiCad does not store this choice |
   | Outer copper | 1 oz (35 um) |
   | Via covering | Tented |
   | Smallest via hole | 0.2 mm, under the module |
   | Castellated holes | No |
   | Impedance control | No |
   | Board outline tolerance | Standard |
   | Electrical test | Full, flying probe |
   | Order number on the board | Remove, or place it on a rail |
   | Confirm production file | Yes |

4. Turn assembly on:

   | Setting | Value |
   |---|---|
   | Type | **Standard**, not Economic. Economic places parts on one side only |
   | Side | Both sides. Without ENC1: the top side only |
   | Quantity | 2, the smallest that was known on 2026-12-28 |
   | Edge rails and tooling holes | Added by the customer. The panel has four tooling holes and four marks |
   | Confirm parts placement | Yes |

5. Upload `bom-assembly.csv` and `positions.csv`. The 60 parts must all be found.
6. Check each part, its rotation and its side in the preview. Correct the rotation there. Do not edit the file by guess.
7. Write in the notes: "ESP32 module U1 extends 6.1 mm beyond the board edge into the rail cut-out. Please confirm. D1 to D4 are reverse mount. ENC1 is on the bottom side."
8. Compare the total with the [cost summary](parts-list.md#cost-summary). Wait for the answer of the factory before you pay.

When the panels arrive, break off the rails and file the tabs flat. The base leaves 0.3 mm of air around the board. Hold the board near the tabs, and never pull on the radio module.

## Change the board

1. Copy the repository. Edit the schematic, then the board, in `pcb/`.
2. Run the checks above until there are 0 errors and 0 differences.
3. Make the panel again by hand in KiCad. **The script that made the first panel is not published.** For a text change only, you can edit the same text in `factory/panneau.kicad_pcb`.
4. Export the factory files:

   ```sh
   cd command-keyboard/factory
   kicad-cli pcb export gerbers --no-protel-ext -l F.Cu,B.Cu,F.Paste,F.SilkS,B.SilkS,F.Mask,B.Mask,Edge.Cuts -o gerbers/ panneau.kicad_pcb
   kicad-cli pcb export drill --format excellon --excellon-separate-th -o gerbers/ panneau.kicad_pcb
   kicad-cli pcb export ipcd356 -o netlist-test.d356 panneau.kicad_pcb
   kicad-cli pcb export pos --format csv --units mm --side both --exclude-dnp -o positions-kicad.csv panneau.kicad_pcb
   ```

5. The last file uses the KiCad column names. Rename `Ref`, `PosX`, `PosY`, `Side`, `Rot` to `Designator`, `Mid X`, `Mid Y`, `Layer`, `Rotation`, then replace `positions.csv`.
6. Run `python3 scripts/check.py` from the root, and the [pin check](firmware.md#tests).

The key labels are text on the visible side (`B.Silkscreen`). To translate them, change the six texts in both board files, then do steps 2, 4 and 6.
