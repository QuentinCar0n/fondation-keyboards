"""Dix capuchons Galet gravés, prêts à imprimer, et leur encre. galets.py"""
import sys, json, math
from pathlib import Path
R = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(R / "givre")]
from build123d import *
S = R / "modele/pieces"; S.mkdir(parents=True, exist_ok=True)
L, H, CREUX, A_ = 18., 8.05, 1.15, 7.1; RS = (A_**2 + CREUX**2) / (2 * CREUX); F, PROF = .62, .3
base = import_step(str(R / "givre/galet.step")).solids()[0]
centre = Pos(0, 0, H - CREUX + RS)
def trait(*pts):
    s = None
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        l = math.hypot(x1 - x0, y1 - y0); q = Pos((x0 + x1) / 2, (y0 + y1) / 2) * Rot(0, 0, math.degrees(math.atan2(y1 - y0, x1 - x0))) * SlotCenterToCenter(l, F); s = q if s is None else s + q
    return s
def arc(r, cy, a0, a1, n=14): return trait(*[(r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)])
carre = lambda w, r: RectangleRounded(w, w, r) - RectangleRounded(w - 2 * F, w - 2 * F, max(.05, r - F))
D = {"K1": trait((-2.2, -.1), (-.65, -1.65), (2.3, 1.7)), "K2": trait((-2.4, 0), (2.4, 0)) + trait((.7, 1.7), (2.4, 0), (.7, -1.7)),
     "K3": Pos(0, 1.05) * (RectangleRounded(2.1, 3.5, 1.049) - RectangleRounded(2.1 - 2 * F, 3.5 - 2 * F, 1.049 - F)) + arc(1.8, .1, 185, 355) + trait((0, -1.7), (0, -2.8)),
     "K4": trait((-2, 1.7), (-.3, 0), (-2, -1.7)) + trait((.4, 1.7), (2.1, 0), (.4, -1.7)), "K5": carre(3.6, .6), "K6": trait((-1.7, 1.7), (1.7, -1.7)) + trait((1.7, 1.7), (-1.7, -1.7))}
for i in "1234": D["A" + i] = Pos(-4.1, 3.7) * Text(i, font_size=3.9, font="Avenir Next", font_style=FontStyle.BOLD if False else FontStyle.REGULAR)
faits = {}
for n, d in D.items():
    colonne = extrude(d, 12); outil = colonne & (centre * Sphere(RS + PROF)); g = base - outil
    encre = outil - centre * Sphere(RS)
    if n == "K1":                                                   # repère au toucher : barre arrondie de 0,35 mm
        g += Pos(0, -4.9, H - CREUX + RS - math.sqrt(RS**2 - 4.9**2) - .15) * Rot(0, 0, 0) * extrude(SlotOverall(3.6, .7), .5)
    sol = g.solids(); assert len(sol) == 1 and g.is_valid, n
    g = sol[0]; export_step(g, str(S / f"galet_{n}.step")); export_stl(g, str(S / f"galet_{n}.stl"), tolerance=.01, angular_tolerance=.08)
    e = Compound(encre.solids()); export_step(e, str(S / f"encre_{n}.step"))
    faits[n] = [round(g.volume, 1), len(encre.solids())]
print(faits)
import trimesh
for f in sorted(S.glob("galet_*.stl")):
    m = trimesh.load(f); m.merge_vertices(digits_vertex=4); m.update_faces(m.nondegenerate_faces()); m.remove_unreferenced_vertices(); assert m.is_watertight, f; m.export(f)
print("dix maillages étanches")
