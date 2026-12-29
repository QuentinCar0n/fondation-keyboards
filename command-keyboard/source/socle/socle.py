"""Socle imprimé, paramétrique. socle.py [dossier de params.py] : sert aux deux versions.

Y va vers l'arrière du bureau, Z vers le haut. Tout s'imprime posé sur le fond, sans support.
La paroi arrière est perpendiculaire à la pente : le pied va plus loin que les touches.
"""
import json, math, sys
from pathlib import Path
RAC = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAC))
from build123d import *
import params as p
ICI = RAC / "socle"; ICI.mkdir(exist_ok=True)

A = math.radians(p.ANGLE); CA, SA, TA = math.cos(A), math.sin(A), math.tan(A)
LARG = p.CARTE_L + 2 * (p.JEU + p.BORD)
PENTE = p.BORD + 2 * p.JEU + p.CARTE_H + p.VISIERE
PROF, HARR = PENTE * CA, p.AVANT + PENTE * SA
SOL = PROF + HARR * TA
U0 = p.BORD + p.JEU
def lieu(x, u, n):
    s = U0 + u; return (x - p.CARTE_L / 2, s * CA - n * SA, p.AVANT + s * SA + n * CA)
DESSUS = Plane(origin=lieu(0, 0, 0), x_dir=(1, 0, 0), z_dir=(0, -SA, CA))
def sur_pente(x0, u0, x1, u1, n0, n1, r=0.0):
    f = Rectangle(x1 - x0, u1 - u0) if not r else RectangleRounded(x1 - x0, u1 - u0, r)
    return DESSUS * Pos((x0 + x1) / 2, (u0 + u1) / 2, n0) * extrude(f, n1 - n0)
def sous(n): return DESSUS * Pos(50, 38, n - 100) * Box(500, 500, 200)
AU_SOL = Pos(0, 50, 100) * Box(500, 500, 200)

# --- Volume plein : avant vertical, arrière perpendiculaire à la pente
xm = p.CARTE_L / 2
avant = Pos(0, PROF * .5, 0) * extrude(RectangleRounded(LARG, PROF, 8), 90) & Pos(0, PROF * .8 - 100, 50) * Box(500, 200 , 200)
ar = sur_pente(xm - LARG / 2, PENTE - U0 - PENTE * .95, xm + LARG / 2, PENTE - U0, -140, 0, 8) 
coupe = DESSUS * Pos(xm, PENTE * .35 - U0 + 200, -70) * Box(500, 400, 300)
plein = (avant + (ar & coupe)) & sous(0) & AU_SOL
plein = plein.solids().sort_by(SortBy.VOLUME)[-1].clean()
plein = chamfer(plein.faces().sort_by(Axis.Z)[0].edges(), 1.2)
haut = plein.faces().filter_by(lambda f: abs(f.normal_at().Z - CA) < 1e-3 and f.area > 1000)[0]
plein = fillet(haut.edges(), 0.8)

# --- Logement, cavité
j = p.JEU
loge = sur_pente(-j, -j, p.CARTE_L + j, p.CARTE_H + j, -p.CARTE_E, 5, p.CARTE_R + j)
y0 = lieu(0, p.APPUI, -p.CARTE_E)[1]
c1 = Pos(0, y0 + PROF * .3, p.FOND) * extrude(RectangleRounded(p.CARTE_L - 2 * p.APPUI, PROF * .6, 4), 90)
c2 = sur_pente(p.APPUI, p.CARTE_H * .30, p.CARTE_L - p.APPUI, p.CARTE_H - p.APPUI, -140, -p.CARTE_E, 4) & Pos(0, 50, p.FOND + 100) * Box(500, 500, 200)
cav = (c1 + c2) & sous(-p.CARTE_E)
corps = plein - loge - cav

# --- Colonnes des vis, dans l'axe des vis ; poteaux verticaux
dedans = plein & Pos(0, 50, 101) * Box(500, 500, 200) & sous(-p.CARTE_E)
for x, u in p.VIS: corps += (DESSUS * Pos(x, u, -100) * extrude(Circle(4.6), 100)) & dedans
for x, u in p.POTEAUX:
    c = lieu(x, u, -p.CARTE_E); corps += (Pos(c[0], c[1], 0) * extrude(Circle(3), 90)) & dedans
for x, u in p.VIS:
    corps -= DESSUS * Pos(x, u, -p.CARTE_E - p.INSERT_P) * extrude(Circle(p.INSERT_D / 2), p.INSERT_P + 5)
    corps -= DESSUS * Pos(x, u, -p.CARTE_E - .6) * Cone(p.INSERT_D / 2, p.INSERT_D / 2 + .5, 1.2)

# --- Lest : barre carrée entre deux berceaux, tenue par des nervures qui s'écrasent et un adhésif
lx, ly, lz = p.LEST; ym = p.LEST_Y + ly / 2
lest = Pos(0, ym, p.FOND + lz / 2) * Box(lx, ly, lz)
JL = .3
for sx in (-1, 1):
    corps += Pos(sx * (lx / 2 + JL + 1), ym, p.FOND + 3.5) * Box(2, ly + 2 * JL + 4, 9)
    for sy in (-1, 1):
        corps += Pos(sx * (lx / 2 - 8), ym + sy * (ly / 2 + JL + 1), p.FOND + 3.5) * Box(18, 2, 9)
        corps += Pos(sx * (lx / 2 - 8), ym + sy * (ly / 2 + JL), p.FOND + 3.5) * extrude(Polygon((-.5, 0), (.5, 0), (0, -sy * .45), align=None), 4.4)

# --- Antenne sous la visière ; encoche ouverte pour la prise : aucune fiche USB-C ne touche
mx = p.MODULE_X
corps -= sur_pente(mx - 10.5, p.CARTE_H - 20, mx + 10.5, p.CARTE_H + p.ANTENNE_DEPASSE + 1.2, -p.CARTE_E - 4.6, -p.CARTE_E + .4)
corps -= sur_pente(p.USB_X - 6.8, p.CARTE_H - 12, p.USB_X + 6.8, p.CARTE_H + 40, -p.CARTE_E - 5.6, -p.CARTE_E)
corps -= sur_pente(p.USB_X - 6.8, p.CARTE_H, p.USB_X + 6.8, p.CARTE_H + 40, -p.CARTE_E - 5.6, 5)

if p.MOLETTE: corps -= sur_pente(mx + 8, p.CARTE_H - 6, mx + 17.5, p.CARTE_H - 1.2, -p.CARTE_E - 1.6, -p.CARTE_E)   # condensateurs du module

for x0, u0, x1, u1, d in getattr(p, 'DEGAGE', []): corps -= sur_pente(x0, u0, x1, u1, -p.CARTE_E - d, -p.CARTE_E)

# --- Patins
for x in (-1, 1):
    for y in (p.PATIN_RETRAIT, SOL - p.PATIN_ARRIERE):
        corps -= Pos(x * (LARG / 2 - 11), y, 0) * extrude(Circle(p.PATIN_D / 2), p.PATIN_P)
solides = corps.solids(); corps = max(solides, key=lambda s: s.volume)

vol = lambda q: 0 if q is None else sum(s.volume for s in q.solids())
ant = lieu(p.MODULE_X, p.CARTE_H, -p.CARTE_E - 0.8)
d_ant = math.dist((max(p.LEST_Y, min(ant[1], p.LEST_Y + ly)), p.FOND + lz), ant[1:])
bb = corps.bounding_box(); cm = corps.center(CenterOf.MASS)
faits = {"taille_mm": [round(v, 1) for v in (bb.size.X, bb.size.Y, bb.size.Z)], "volume_cm3": round(corps.volume / 1000, 1),
    "surface_cm2": round(corps.area / 100, 1), "centre_masse_mm": [round(v, 2) for v in (cm.X, cm.Y, cm.Z)], "solide_valide": bool(corps.is_valid), "nb_solides": len(solides),
    "lest_touche_socle_mm3": round(vol(corps & lest), 2), "lest_masse_g": round(lx * ly * lz / 1000 * 7.85), "lest_centre_y": ym,
    "lest_antenne_mm": round(d_ant, 1), "profondeur_sol_mm": round(SOL, 2), "profondeur_haut_mm": round(PROF, 2), "arriere_mm": round(HARR, 2)}
export_step(corps, str(ICI / "socle.step")); export_stl(corps, str(ICI / "socle.stl"), tolerance=0.02, angular_tolerance=0.1); export_stl(lest, str(ICI / "lest.stl"))
if p.MOLETTE:                               # bouton : s'imprime tête en bas, sans support
    r, h = p.BOUTON_D / 2, p.BOUTON_H
    q = chamfer((Pos(0, 0, 0) * extrude(Circle(r), h)).faces().sort_by(Axis.Z)[-1].edges(), .8)
    for i in range(36): q -= Rot(0, 0, i * 10) * Pos(r + .25, 0, 1.2) * extrude(Circle(.65), h - 3.2)
    q -= extrude(Circle(4.2), 6.3)          # dégage le canon ; le méplat commence à 14,5 mm de la carte (fiche Alps)
    q -= Pos(0, 0, 6.2) * extrude(Circle(3.08) - Pos(0, 3.08 + 1.57, 0) * Rectangle(8, 6.16), 9.8)
    b = q.solids()[0]; export_stl(b, str(ICI / "bouton.stl"), tolerance=0.02, angular_tolerance=0.1); export_step(b, str(ICI / "bouton.step")); faits["bouton_cm3"] = round(b.volume / 1000, 2); faits["bouton_valide"] = bool(b.is_valid)
(ICI / "faits.json").write_text(json.dumps(faits, ensure_ascii=False, indent=1)); print(json.dumps(faits, ensure_ascii=False))
