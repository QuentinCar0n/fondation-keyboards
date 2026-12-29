"""Capuchon « Galet », dessin Fondation : carré très arrondi, flancs presque droits, creux doux. Tige MX.
capuchon.py -> galet.stl/.step (0 en bas de jupe). S'imprime en résine, dessus vers le haut."""
import json
from pathlib import Path
from build123d import *
ICI = Path(__file__).resolve().parent
L, R, H, PENTE_D = 18.0, 4.4, 8.05, 2.0           # côté, rayon, hauteur, dépouille
MUR, CREUX, A_CREUX = 1.3, 1.15, 7.1               # paroi, profondeur du creux, demi-largeur du creux
POST_Z0, POST_Z1, CAVITE = 1.5, 5.1, 5.9          # la tige dépasse de 3,6 ; course 4 : la cavité dégage le boîtier
RS = (A_CREUX**2 + CREUX**2) / (2 * CREUX)
corps = extrude(RectangleRounded(L, L, R), H, taper=PENTE_D)
corps = fillet(corps.faces().sort_by(Axis.Z)[-1].edges(), .8)
sph = Pos(0, 0, H - CREUX + RS) * Sphere(RS)
corps = corps - sph
vide = extrude(RectangleRounded(L - 2 * MUR, L - 2 * MUR, R - MUR), CAVITE, taper=PENTE_D)
corps = corps - vide
poteau = Pos(0, 0, POST_Z0) * Cylinder(2.75, CAVITE + .2 - POST_Z0, align=(Align.CENTER, Align.CENTER, Align.MIN))
croix = Pos(0, 0, POST_Z0 - .01) * (Box(4.10, 1.35, POST_Z1 - POST_Z0, align=(Align.CENTER, Align.CENTER, Align.MIN)) + Box(1.18, 4.10, POST_Z1 - POST_Z0, align=(Align.CENTER, Align.CENTER, Align.MIN)))
g = corps + poteau - croix
assert g.is_valid and len(g.solids()) == 1
# Course complète sur un switch MX monté sans plaque (cotes au-dessus de la carte)
bas = Pos(0, 0, 5) * Box(15.6, 15.6, 1.0, align=(Align.CENTER, Align.CENTER, Align.MIN))
haut = loft([Pos(0, 0, 6.0) * RectangleRounded(14.0, 14.0, .7), Pos(0, 0, 11.6) * RectangleRounded(11.2, 11.6, .7)])
boitier = bas + haut - Pos(0, 0, 11.6) * Box(7.4, 6.2, 12)
Z0 = 15.2 - POST_Z1
chocs = []
for c in [0, 1, 2, 3, 3.5, 4.0]:
    i = (Pos(0, 0, Z0 - c) * g) & boitier; chocs.append(round(sum(x.volume for x in i.solids()) if i else 0, 3))
print("contact capuchon/boîtier, mm3, course 0 à 4 :", chocs); assert max(chocs) == 0
export_stl(g, str(ICI / "galet.stl"), tolerance=.003, angular_tolerance=.04); export_step(g, str(ICI / "galet.step"))
import trimesh; q = trimesh.load(ICI / "galet.stl"); q.merge_vertices(digits_vertex=4); q.update_faces(q.nondegenerate_faces()); q.remove_unreferenced_vertices(); assert q.is_watertight; q.export(ICI / "galet.stl")
f = dict(volume_mm3=round(g.volume, 1), masse_g_resine=round(g.volume * 1.15e-3, 2), boite=[round(v, 2) for v in g.bounding_box().size], dessus_carte_mm=round(Z0 + H, 2), contact_course_mm3=max(chocs), toit_mini_mm=round(H - CREUX - CAVITE, 2))
(ICI / "galet.json").write_text(json.dumps(f, indent=1)); print(f)
