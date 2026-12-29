# Case and keycaps, 78-key keyboard

> **Status: never printed.** The files are closed solids and fit each other in the model. No part was ever printed, so fit, warping and strength are not tested.

[Overview](../README.md) · [Specifications](specifications.md) · [Parts list](parts-list.md) · [Assembly](assembly.md)

![Exploded view: feet, tray, board, battery, frame, strip cover, caps and knob](../images/exploded.webp)

## Files

All sizes are in mm. Every part has an STL file. The complete parts also have a STEP file.

| Part | File in [`print`](../print) | Quantity | Size | Volume |
|---|---|---|---|---|
| Tray | `case/tray` | 1 | 306.3 x 125.3 x 3.0 | 55.7 cm3 |
| Frame | `case/frame` | 1 | 306.3 x 125.3 x 3.0 | 12.2 cm3 |
| Strip cover | `case/strip_cover` | 1 | 24.7 x 100.4 x 6.3 | 4.7 cm3 |
| Knob | `case/knob` | 1 | 16.8 x 16.8 x 6.4 | 0.9 cm3 |
| Cap 1u | `keycaps/cap_1u` | 66 | 17.5 x 17.5 x 2.4 | 0.31 cm3 |
| Cap 1u with bar, for F and J | `keycaps/cap_1u_homing` | 2 | 17.5 x 17.5 x 2.7 | 0.31 cm3 |
| Cap 1.25u: both Command keys, right Shift | `keycaps/cap_1.25u` | 3 | 22.3 x 17.5 x 2.4 | 0.38 cm3 |
| Cap 1.5u: Esc, Delete, Tab | `keycaps/cap_1.5u` | 3 | 27.0 x 17.5 x 2.4 | 0.46 cm3 |
| Cap 1.75u: Caps Lock, Return | `keycaps/cap_1.75u` | 2 | 31.8 x 17.5 x 2.4 | 0.53 cm3 |
| Cap 2.25u: left Shift | `keycaps/cap_2.25u` | 1 | 41.3 x 17.5 x 2.4 | 0.68 cm3 |
| Cap 6u: Space | `keycaps/cap_6u` | 1 | 112.8 x 17.5 x 2.4 | 1.85 cm3 |

The case is 73.5 cm3 and the 78 caps are 27.1 cm3. [`quantities.json`](../print/keycaps/quantities.json) agrees with the layout.

Print a few spare 1u caps. The clips are thin.

## Material

| Part | First choice | Other | Avoid |
|---|---|---|---|
| Tray, frame, strip cover | MJF nylon PA12, black | tough resin | brittle resin: it can crack at the screws |
| Knob | MJF nylon PA12 or tough resin | | |
| Caps | tough resin, or MJF nylon | | FDM: the clips are only 0.4 mm thick |

These choices are not tested. Standard resin is brittle and gets soft with heat.

**Size risk:** one print service gives +/- 0.4% above 100 mm. On this case that is +/- 1.2 mm. The gap between board and tray is 0.3 mm on each side. A long part can be too small for the board, or bent. Ask for the expected tolerance and warping, or use the split files.

**Metal:** an aluminium case needs a plastic window at the antenna, at the right edge near the USB socket. No such file exists. Also check that no metal touches the back of the board.

## Settings and orientation

At a print service, upload the STEP file, choose mm, and let the service place the part. Ask it to keep the inner side of the caps clean and free of support marks.

For your own printer, as a starting point (**not tested**):

- **Tray:** underside on the bed. The screw and foot recesses face down.
- **Frame:** the model is drawn top side up. Print it upside down only if your support marks on the visible side are worse.
- **Strip cover and knob:** resin, tilted, supports outside only. Keep the snap groove and the three small snap beads free.
- **Caps:** resin, tilted, supports on the outside edge. The clips inside must stay free.
- **Layer height:** 0.05 mm or less for caps and knob. 0.2 mm for tray and frame.
- **Smallest details:** 0.4 mm clip walls and lips, 0.5 mm ribs, 0.66 mm wire slots. Ask the service if it can make them.

## Split files for small printers

| File | Size | Bed needed |
|---|---|---|
| `split_tray_1` (left) | 145.5 x 125.3 mm | 180 mm |
| `split_tray_2` (right) | 160.8 x 125.3 mm | 180 mm |
| `split_frame_1` (left) | 177.5 x 125.3 mm | 200 mm, or diagonal on 180 mm |
| `split_frame_2` (rear right bar) | 103.9 x 5.8 mm | any |
| `split_frame_3` (front right corner) | 128.8 x 24.8 mm | 180 mm |

The strip cover is 100.4 mm long and needs no split.

The cuts are flat, with a 0.1 mm gap and **no pins or tabs**. The tray is cut 145.5 mm from the left edge, the frame 177.5 mm from the left edge. The seams never sit above each other, so the frame holds both tray parts together. To join them (**not tested**):

1. Sand the cut faces flat. Do not shorten them.
2. Lay the tray parts upside down on a flat plate covered with tape or film.
3. Push both against a straight ruler. Glue the cut with epoxy. Let it harden as its maker says.
4. Check that the board drops in without force. Do this before you glue the frame.
5. Screw the frame parts to the tray, then put a little glue in the frame seams.
6. Three feet cover the tray seam. They help to hold it, but the 1.2 mm floor stays weak there.

## Print these first

1. One 1u cap, one 1.5u cap and the knob.
2. The strip cover. It holds the snap groove, the USB opening and the switch slot.
3. Test: the cap must click on a loose switch and come off again. The 0.81 mm wire must snap into the 1.5u clips and turn. The magnet must fit the knob. The knob must snap on the cover and turn.
4. The space bar sample below.
5. Only then the tray, the frame and all caps.

## Space bar sample

The space bar is 6u wide on one switch. Two steel wires should keep it level. No stabiliser is sold for this switch, and this design is the biggest open point.

You need one 6u cap, two wires, four staples and three switches, on a test board of about 130 x 25 mm, 1.0 mm thick. **No file for this test board exists.** To make one, copy the area around SK72 from the KiCad board. Two more switch places, SK79 and SK80, are 43 mm left and right of the centre.

Check:

1. Can you put both wires under their staples and then clip the cap on? The front and rear wires point at each other, so the cap cannot slide under both sets of staples. The planned way is to hook the wires first, hold both bars up, then press the cap clips down on the bars.
2. Press at the far left, the centre and the far right. The cap must stay level and come back up.
3. Listen for rattle.

If the wires fail, SK79 and SK80 can replace the centre switch and the wires. But the cap file has clips only in the centre, so **a new cap is needed for that version**. It does not exist yet.

## Legends

The print files have **no letters**. The pictures show legends that only exist in the images. Options, none of them tested:

| Option | Remark |
|---|---|
| White waterslide decals with clear coat | the option in the parts list. Wear is not known |
| Laser marking | needs a dark cap with a light layer or a pigment that reacts. Ask the service |
| UV printing | needs a holder for 78 small caps |
| Blank caps | the cheapest. Use the [key map](user-manual.md#key-map) |

The font in the pictures is Archivo, included in [`source/fonts`](../source/fonts) under its own open licence.

## Hardware positions

The nine round recesses in the underside, 8.2 mm wide, are for the feet. The 18 small holes with a cone are for M2 x 5 flat head screws. They go from below through the tray (2.2 mm holes) into the frame or the strip cover (1.7 mm holes).

Positions in mm from the left edge and the rear edge, seen from above:

| Group | Positions (from left, from rear) |
|---|---|
| Rear, frame | (11.5, 2.4) (80.5, 2.4) (150.5, 2.4) (220.5, 2.4) (273.5, 2.4) |
| Left, frame | (2.4, 27.5) (2.4, 67.5) (2.4, 105.5) |
| Front, frame | (11.5, 123.0) (85.5, 123.0) (155.5, 123.0) (225.5, 123.0) (294.5, 123.0) |
| Right, frame | (304.0, 109.5) |
| Strip cover | (283.8, 2.4) (304.0, 13.5) (304.0, 55.5) (304.0, 95.5) |
| Feet | (19.5, 15.5) (147.5, 15.5) (267.5, 19.5) (83.5, 62.5) (147.5, 62.5) (210.5, 62.5) (19.5, 109.5) (147.5, 109.5) (286.5, 109.5) |

Looking at the underside, left and right are swapped.

## Change the parts

The case and caps come from Python scripts in [`source`](../source). They need Python 3.12 or 3.13 and two packages. This was run on macOS on 2026-12-29 with CadQuery 2.8.0 and trimesh 5.2.6. From the root of the repository:

```sh
rm -rf /tmp/k78-source
cp -R keyboard-78/source /tmp/k78-source
cd /tmp/k78-source
mkdir -p case/out caps/out
python3.13 -m venv venv
venv/bin/pip install cadquery==2.8.0 trimesh==5.2.6
```

The two `out` folders must exist, or the exports stop with an error. Then run what you need:

| Command | Result | Time in our run |
|---|---|---|
| `python3 layout.py` | writes `layout.json` in the current folder | seconds |
| `python3 caps/interface.py` | writes `caps/interface.json`: wires, staples and holes | seconds |
| `venv/bin/python model/check.py` | 62 geometry checks. Result: 62 of 62 passed | 2.5 min |
| `venv/bin/python model/real_check.py` | routed board against the case. Result: no collision | 1.5 min |
| `python3 model/stiffness.py` | bending estimate | seconds |
| `venv/bin/python model/build.py parts` | case STL and STEP in `case/out` | 1.5 min |
| `venv/bin/python model/build.py caps` | cap STL and STEP in `caps/out` | 1.5 min |
| `venv/bin/python model/build.py glb` | `model/keyboard78.glb` | 4.5 min |
| `venv/bin/python model/build.py step` | `model/keyboard78.step` | 2 min |

The times are for seven scripts at once on one computer. Exported names start with `DRAFT_`. The case and cap files made this way had the same size and volume as the files in `print`.

`real_check.py` does not cover the battery connector J2, which has no 3D body in the board model. If you change `layout.py`, the board and firmware must change too. The scripts do not do that.
