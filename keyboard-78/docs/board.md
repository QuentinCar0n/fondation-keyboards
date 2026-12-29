# Board, 78-key keyboard

> **Status: never built.** The board is routed and passes the file checks. The factory files are unbuilt drafts, revision A1. Do the [review list](#before-you-order) first.

[Overview](../README.md) · [Specifications](specifications.md) · [Parts list](parts-list.md) · [Printing](printing.md) · [Assembly](assembly.md) · [Firmware](firmware.md)

- [Schematic, PDF](../pcb/schematic.pdf)
- [KiCad 10 project](../pcb)
- [Draft factory files](../factory)

| Parts side | Back |
|---|---|
| ![Board from the parts side: 78 switch positions, and the electronics strip at the right](../images/pcb-parts-side.webp) | ![Board from the back: no parts, only traces and wire staple holes](../images/pcb-back.webp) |

## How it works

```mermaid
flowchart LR
  USB[USB-C J1] --> F1[Fuse F1]
  F1 --> CHG[Charger U3<br/>100 mA]
  F1 --> VBUS[Module USB pin]
  USB <--> ESD[Protection U2] <--> MOD
  CHG --> BAT[(LiPo cell<br/>J2 or TP6, TP7)]
  BAT --> SW[Power switch SW1]
  SW --> MOD[Radio module U1<br/>makes 3.3 V]
  VBUS --> MOD
  MOD --> Q1[Transistor Q1] --> DIAL[Dial sensor U4]
  DIAL <--> MOD
  KEYS[78 switches and diodes<br/>6 rows x 14 columns] --> MOD
```

- The charger sits on the battery side of the power switch. The cell charges with the switch OFF.
- The module gets its power only through the power switch. USB does not replace the battery.
- Each column is driven high. Current goes through the switch, then the diode, to the row.
- All parts are on the key side. The back has no parts.

## Pin map

The complete map is [`pcb/pinmap.json`](../pcb/pinmap.json). `P1.08` means port 1, pin 8.

| Function | Module pins, in order |
|---|---|
| Rows 0 to 5 | P0.13, P0.16, P0.15, P0.17, P0.19, P0.21 |
| Columns 0 to 13 | P0.27, P0.00, P0.01, P0.26, P0.04, P0.05, P0.06, P0.07, P0.08, P1.08, P1.09, P0.11, P0.12, P0.14 |
| Dial data, clock | P0.20, P0.23 |
| Dial power, active low | P0.22 |
| Reset | P0.18 |

P0.00 and P0.01 are normally for a clock crystal. This board has none, so the firmware uses the internal clock.

## Test points

![Test points of the electronics strip, seen from the key side](images/test-points.svg)

Positions are in mm from the KiCad origin: x to the right, y towards the user.

| Point | Mark | Net | x, y |
|---|---|---|---|
| TP1 | D | SWDIO | 291.8, 4.6 |
| TP2 | C | SWDCLK | 294.0, 4.6 |
| TP3 | R | NRESET | 291.8, 7.2 |
| TP4 | V | +3V3 (module VDD) | 294.0, 7.2 |
| TP5 | G | GND | 291.8, 9.8 |
| TP6 | + | VBAT | 277.3, 27.4 |
| TP7 | none, right of `+` | GND | 279.8, 27.4 |

Some nets have no test point. Use these pads:

| Net | Pad | x, y |
|---|---|---|
| VBUS, straight from USB | F1 pad 1, rear end | 282.4, 9.7 |
| VBUS_F, after the fuse | F1 pad 2, front end | 282.4, 11.5 |
| VDDH, after the power switch | SW1 pad 1, front pad | 291.2, 80.7 |
| VDDH, near the module | C1, right end | 278.5, 22.2 |
| DIAL_3V3 | C8, front end | 281.4, 80.7 |

## Open and check the KiCad project

You need KiCad 10 with its standard libraries. The project opens from the `pcb` folder alone. The edited footprints are in `fondation78.pretty`. The radio module footprint and the 3D models come from the KiCad libraries.

KiCad writes files next to the project, so work on a copy. From the root of the repository:

```sh
rm -rf /tmp/k78-check
cp -R keyboard-78/pcb /tmp/k78-check
cd /tmp/k78-check
kicad-cli sch erc --severity-all --exit-code-violations fondation78.kicad_sch
kicad-cli pcb drc --severity-all --schematic-parity --exit-code-violations fondation78.kicad_pcb
```

Result with KiCad 10.0.8 on 2026-12-29: 0 violations, 0 unconnected items, 0 schematic differences. The project ignores three board notices: footprint filters, track not centred on a via, and tuning profiles. "0 errors" does not mean that the board works.

`kicad-cli` is inside the KiCad application on macOS: `KiCad.app/Contents/MacOS/kicad-cli`.

## Factory files

| File | Content |
|---|---|
| [`factory/gerbers`](../factory/gerbers) | 8 Gerber layers, 2 drill files, 1 job file |
| [`factory/bom-assembly.csv`](../factory/bom-assembly.csv) | 183 fitted parts in 21 lines |
| [`factory/positions.csv`](../factory/positions.csv) | position and rotation of the same 183 parts |

On 2026-12-29 the Gerbers and drill files were exported again and compared: the same except for the dates. Parts list, positions and board have the same 183 references, footprints and part numbers.

Not in the parts list on purpose: SK79 and SK80 (space bar fallback, not fitted), staples ST1 to ST14 (you solder them), test points and fiducials.

### Make your own files

Continue in the same copy:

```sh
mkdir gerbers
kicad-cli pcb export gerbers --no-protel-ext --layers F.Cu,B.Cu,F.Paste,F.SilkS,B.SilkS,F.Mask,B.Mask,Edge.Cuts --output gerbers/ fondation78.kicad_pcb
kicad-cli pcb export drill --format excellon --excellon-separate-th --output gerbers/ fondation78.kicad_pcb
kicad-cli pcb export pos --format csv --units mm --side both --exclude-dnp --output positions.csv fondation78.kicad_pcb
```

If you changed the board, copy your new files over the draft before the next step. Otherwise the next step packs the published draft. From the root of the repository:

```sh
cp /tmp/k78-check/gerbers/* keyboard-78/factory/gerbers/
cp /tmp/k78-check/positions.csv keyboard-78/factory/
```

Update `bom-assembly.csv` by hand.

### Make the upload files

JLCPCB wants other column names, and some part numbers are missing from the draft list. From the root of the repository, this writes three files to `/tmp/k78-order`:

```sh
mkdir -p /tmp/k78-order
(cd keyboard-78/factory/gerbers && zip -q -r /tmp/k78-order/gerbers.zip .)
python3 - <<'PY'
import csv
SRC, OUT = "keyboard-78/factory/", "/tmp/k78-order/"
LCSC = {"CPG1316S01D02": "C42372112", "1N4148WT-7": "C83482", "B3U-1000P": "C231329",
        "0805L050YR": "C207022", "MCP73831T-2ACI/OT": "C424093", "SM02B-SURS-TF(LF)(SN)": "C566239",
        "PCM12SMTR": "C221841", "AS5600-ASOM": "C79815", "AO3401A": "C15127"}
with open(OUT + "bom.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["Comment", "Designator", "Footprint", "LCSC Part #"])
    for r in csv.DictReader(open(SRC + "bom-assembly.csv", encoding="utf-8")):
        code = r["LCSC"] or LCSC.get(r["MPN"], "")
        w.writerow([r["MPN"], r["Designator"], r["Footprint"], code])
        if not code:
            print("no LCSC number:", r["Designator"], r["MPN"])
with open(OUT + "positions.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["Designator", "Mid X", "Mid Y", "Rotation", "Layer"])
    for r in csv.DictReader(open(SRC + "positions.csv", encoding="utf-8")):
        w.writerow([r["Ref"], r["PosX"], r["PosY"], r["Rot"], r["Side"]])
PY
```

It prints the two parts without a number: U1 and D79. F1 keeps the name from the board, with the number of the 0805L050WR reel. That is intended. The upload itself is not tested.

## Before you order

1. **Measure one real switch.** Buy a few PG1316S first. Kailh's land pattern puts contact 2 at +2.5 mm from the centre. This board uses the marbastlib position, +1.8 mm. Kailh's own bottom view agrees better with +1.8 mm, so no change is advised. Print the board at 100% and lay the switch on it, or check with a caliper: each contact must sit on its own pad.
2. **Check the diode under the switch.** The diode sits in the light window of the switch and is about 0.65 mm high. Press a real switch by hand over a loose diode. The free height when pressed is not known.
3. **Build the space bar sample.** See [printing](printing.md#space-bar-sample).
4. Read the schematic with someone who knows electronics, above all the power path.
5. Run the KiCad checks above.
6. Check stock of the module, the switch, the sensor and the power switch.
7. Read the known issues in the [overview](../README.md#known-issues).

Checked on 2026-12-29 against datasheets, on paper only: AS5600, PCM12, AO3401A, JST SUR, MCP73831, MDBT50Q, USB socket and USB protection. Their pins and nets agree with the board.

## Ordering guide

This guide uses JLCPCB as an example, from its public pages read on 2026-12-29. No order form was filled in, so some names can differ. **Not tested.**

### 1. Bare board

Upload `gerbers.zip`. Set these values and leave the others at their defaults:

| Field | Value | Why |
|---|---|---|
| Base material | FR-4 | |
| Layers | 2 | |
| Size | 296.4 x 119.5 mm | read from the files |
| Quantity | 5 | the minimum |
| Product type | single board, not a panel | panels end at 250 x 250 mm |
| Different designs | 1 | |
| Thickness | **1.0 mm** | the default is 1.6 mm, which does not fit the case |
| Colour | blue in the design. Any colour works | look only |
| Silkscreen | white | |
| Surface finish | **ENIG** | flat pads for the small parts |
| Outer copper | 1 oz | the design rules use it |
| Via covering | tented | set in the board file |
| Smallest hole | 0.3 mm | read from the drill file |
| Smallest track and gap | 0.14 mm and 0.127 mm | board rules |

A keyboard board can carry an extra charge. It is in the estimated price.

### 2. Assembly

| Field | Value | Why |
|---|---|---|
| Type | **Standard** | Economic reflows at 255 C, Standard at 240 C. The lower one is safer for the switches |
| Side | top | all parts are there |
| Quantity | 2 | the minimum |
| Edge rails | ask the factory, see below | |
| Confirm part placement | yes | rotations were not checked with the factory library |

Upload `bom.csv` and `positions.csv` from the step above.

**Ask this in writing before you pay.** Standard assembly asks for edge rails, and this board has none. It is longer than the 250 mm panel limit. The USB socket passes the rear edge and the power switch lever passes the right edge. The factory must confirm:

- that it accepts a single board of 296 x 119 mm, 1.0 mm thick, and how it holds it
- how it prevents warping with 78 switches on it
- that it will first solder one or two switches as a trial
- the reflow profile, with the [Kailh datasheet](https://www.kailhswitch.com/uploads/15927/files/CPG1316S01D02-data-sheet.pdf) attached

### 3. Consigned parts

Parts that the factory does not stock must be sent to it. That is likely for the module, and possible for the switches and the power switch. From the [JLCPCB page](https://jlcpcb.com/help/article/how-to-consign-parts-to-jlcpcb):

1. Register the parts and the quantity. Wait for approval before you ship.
2. Give the maker, the part number, the unit price and a proof of purchase.
3. Pay the fee: 2% of the value, at least 10 USD.
4. Pay the deposits for import duty and 13% VAT. The page says that they are refunded after use.
5. Ship to the Hong Kong address that the site then shows.
6. Ask first which packing it accepts for the switches: tape, tray or loose.

Send parts for two boards plus losses. The parts list plans 170 switches and 3 modules.

### 4. Look at the placement preview

- All 78 switches: rotation 0, moving wings to the left and right.
- U1: antenna end at the right edge.
- U2, U3, U4, Q1: pin 1 at the mark on the silkscreen.
- D1 to D78: the line on the diode at pad 1, the row side.
- J1 mouth to the rear. J2 mouth to the battery notch. SW1 lever to the right.
- SK79 and SK80 empty.

Stop if one rotation is wrong. Do not correct it by guess: ask the factory.

### 5. When the boards arrive

Do the [checks before power](assembly.md#3-check-for-shorts). A visual check at the factory does not test this board.

## Ideas for the next board

These are not faults that stop revision A1. They came from the review of 2026-12-29.

- A power path for the charger, so that it can end the charge while the keyboard runs. A safety timer and a temperature input.
- Protection against a reversed battery.
- A window or light guide for the charge LED, and access to the reset button.
- Leave out C8. Each dial start takes a short dip of the 3.3 V rail, calculated at 0.6 V. Without C8 it is about 0.07 V. Measure it on the first board before you decide.
- 27 ohm in the two USB data lines, 4.7 ohm in the USB supply, and larger capacitors at the module, as in the maker circuits.
- A dial sensor that uses less power.
