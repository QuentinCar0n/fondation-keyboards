# Printing the base, knob and keycaps

[Command keyboard](../README.md) · Before: [Parts list](parts-list.md) · Next: [Board](board.md)

> Never built, and no part has been printed for this version. The sizes come from the files. The print times come from a slicer. Fits are not tested.

![Print orientation: base upright on its flat bottom, knob with its head down, keycaps with the top up](images/print-orientation.webp)

**The knob:** `knob.3mf` is already head down. `knob.stl` is head up, so turn it over before you print it.

All other files already lie in the right direction. Do not rotate them.

## Files

Each part exists as 3MF to print, STL, and STEP to edit. All print files are closed solids.

| Part | Print | Size | Volume of one solid |
|---|---|---|---|
| Base | [`base.3mf`](../print/base.3mf) | 152.6 x 89.8 x 42.5 mm | 149.1 cm3 |
| Knob | [`knob.3mf`](../print/knob.3mf) | 21 x 21 x 19 mm | 5.78 cm3 |
| Six white caps | [`keycaps-white-x6.3mf`](../print/keycaps-white-x6.3mf) | 62 x 40 x 8.05 mm together, 18 x 18 x 8.05 mm each | 1.06 cm3 |
| Four frosted caps | [`keycaps-frosted-x4.3mf`](../print/keycaps-frosted-x4.3mf) | 40 x 40 x 8.05 mm together | 1.06 cm3 |

Single caps are in the same folder: `keycap-K1` to `K6` for Accept, Continue, Dictate, Next chat, Stop, Refuse, and `keycap-A1` to `A4` for the agents.

## Base and knob

| Setting | Value used in the slicer |
|---|---|
| Material | PETG, cold white. PLA fits the design too, but it softens at a lower temperature |
| Nozzle | 0.4 mm |
| Layer | 0.20 mm |
| Walls | 4 |
| Infill | 15% |
| Supports | None, for both parts |
| Base | Upright on its flat bottom. About 2 h 50 and 94 g |
| Knob | Head down. About 29 min and 4.5 g |

Times and weights: Bambu Studio 02.09.02.62, Bambu Lab A1, PETG Basic profile. Other printers differ.

The base has one bridge of 21 mm above the antenna. This is the hardest place of the print. Do not use carbon-filled or metal-filled filament: it can block the radio.

## Keycaps

Print them in resin, with the top up.

- White opaque resin for K1 to K6.
- Translucent resin for A1 to A4. A clear cap needs a matt surface to spread the light.
- The thinnest place of the roof is 1.0 mm. The icons are cut 0.3 mm deep, with lines of 0.62 mm.
- No resin was chosen. Follow the maker of your resin for exposure, washing and curing. Ask a print shop to keep the supports away from the cross in the stem.
- The files hold one colour. In the pictures the icons are black, green or red. For that, fill the grooves with paint and wipe the top. Not tested.

The Accept cap has a small raised bar, so that you can find it by touch.

Shop caps are the other way. See [alternatives](parts-list.md#alternatives).

## First test prints

Do these before you order the board. Buy the loose parts that they need first: the switches, the inserts and one loose encoder EC11E15244G1. That encoder is extra and is not in the cost summary.

| Print | Check | Pass |
|---|---|---|
| One corner of the base with a screw hole | Melt one insert in | It stands straight, in line with the hole, and is flush |
| The part with the 21 mm bridge | Look at the sag | Less than 0.3 mm |
| The knob | Push it on the encoder shaft, 10 times | It holds, and comes off by hand |
| One cap | Push it on a switch, 10 times | It holds, comes off by hand, and the cross does not crack |
| The complete base | Measure the board pocket | 146.6 x 64.6 mm, within 0.2 mm |

To print only a part of the base, cut the model in your slicer.

If a fit is wrong, change it in the script, not with the scale of the slicer.

## Hardware in the base

- Six M3 inserts in 4.0 mm holes, at most 5.5 mm long. The holes lean with the board, 25 degrees from vertical.
- One steel bar in the cradle on the floor.
- Four adhesive feet in the round recesses.

[Assembly](assembly.md) shows how to fit them.

## Change the shape

The scripts in `source/` make the same parts. They were run on 2026-12-29 from a clean copy on macOS, with Python 3.12 and the package versions below. The packages were installed with `uv`; the `pip` line itself was not tested. The results have the same sizes and volumes as the files in `print/`.

Work on a copy, because the scripts write next to themselves:

```sh
cp -R command-keyboard/source my-source
cd my-source
python3.12 -m venv venv
venv/bin/python -m pip install build123d==0.15.0 trimesh==5.2.6 networkx==3.7 lxml==6.2.1
venv/bin/python socle/socle.py
venv/bin/python givre/capuchon.py
venv/bin/python modele/galets.py
```

| Script | Makes |
|---|---|
| `socle/socle.py` | `socle/socle.*` (base), `socle/bouton.*` (knob), `socle/lest.stl` (steel bar, only to look at) |
| `givre/capuchon.py` | `givre/galet.*`, one cap without an icon. Checks that it clears the switch |
| `modele/galets.py` | `modele/pieces/galet_*.stl` and `.step`, ten caps with icons, and `encre_*.step`, the shape of the paint |

Run them in this order: the last script needs the cap from the second one.

- **Sizes:** edit `params.py` for the base and knob. `INSERT_D` is the insert hole, `BOUTON_D` the knob diameter. Its key positions and texts do not change the board. The copy in `givre/` is not used by the two cap scripts.
- **Icons:** edit the table `D` in `modele/galets.py`.
- **Cap fit:** edit the cross in `givre/capuchon.py`. It is 4.10 mm long, 1.35 mm wide in one arm and 1.18 mm in the other.
- **Font:** the numbers use Avenir Next, a font of macOS. On another system, choose a font that you have.
- **Direction:** `socle/bouton.stl` comes out with its head up. Turn it over to print.
- The scripts do not write 3MF files. Import the STL into your slicer.
