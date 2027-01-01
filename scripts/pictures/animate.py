"""Animations of the two keyboards, made from the GLB models of this repository.

blender -b -P scripts/pictures/animate.py -- SHOT [--draft] [--frames 0,20,40] [--threads 8] [--out out]

SHOT is duo, command, dial, open-command or open-78. It writes numbered PNG files.
scripts/pictures/encode.sh turns them into the WebP files of the README.
"""
import argparse
import json
import math
import sys
from pathlib import Path

import bpy
from mathutils import Euler, Matrix, Vector

ROOT = Path(__file__).resolve().parents[2]
ap = argparse.ArgumentParser()
ap.add_argument("shot", choices=["duo", "command", "dial", "open-command", "open-78"])
ap.add_argument("--draft", action="store_true")
ap.add_argument("--frames", default="")
ap.add_argument("--threads", type=int, default=8)
ap.add_argument("--out", default="out")
a = ap.parse_args(sys.argv[sys.argv.index("--") + 1:])

TILT = math.radians(25)                                  # slope of the command keyboard
UP = Vector((0, -math.sin(TILT), math.cos(TILT)))        # direction out of its board
# Colours of the state lights, linear
BLUE, AMBER, GREEN, RED, OFF = (.02, .16, 1), (1, .42, .0), (.0, .62, .10), (1, .02, .015), (.75, .78, .82)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene


def load(path, name):
    """Import one GLB in millimetres under an empty. Returns the empty and its parts by name."""
    before = set(sc.objects)
    bpy.ops.import_scene.gltf(filepath=str(ROOT / path))
    new = [o for o in sc.objects if o not in before]
    root = bpy.data.objects.new(name, None)
    sc.collection.objects.link(root)
    parts = {}
    for o in [o for o in new if o.type == "MESH"]:
        m = Matrix.Scale(1000, 4) @ o.matrix_world
        o.parent = None
        o.data.transform(m)
        o.matrix_world = Matrix()
        o.parent = root
        parts[o.name] = o
    for o in new:
        if o.type != "MESH":
            bpy.data.objects.remove(o)
    return root, parts


def centre(o):
    """Middle of a part, read from its points: Blender updates bound_box too late for us."""
    v = [x.co for x in o.data.vertices]
    return Vector([(min(c[i] for c in v) + max(c[i] for c in v)) / 2 for i in range(3)])


def bsdf(o):
    return next(n for n in o.data.materials[0].node_tree.nodes if n.type == "BSDF_PRINCIPLED")


def split_keys(parts, root, cut):
    """The 78-key model has one mesh for each colour. Cut the named ones into one object for each key."""
    keys = json.loads((ROOT / "keyboard-78/source/layout.json").read_text())["keys"]
    out = {k["id"]: [] for k in keys}
    for name in [n for n in parts if n.startswith(cut)]:
        o = parts.pop(name)
        me = o.data
        groups = {}
        for p in me.polygons:
            c = p.center
            k = min(keys, key=lambda k: max(abs(c.x - k["cx"]) - k["cap_w"] / 2, abs(-c.y - k["cy"]) - k["cap_d"] / 2))
            groups.setdefault(k["id"], []).append(p.index)
        for kid, faces in groups.items():
            index, verts, polys = {}, [], []
            for f in faces:
                poly = []
                for v in me.polygons[f].vertices:
                    co = tuple(round(x, 4) for x in me.vertices[v].co)
                    if co not in index:
                        index[co] = len(verts)
                        verts.append(co)
                    poly.append(index[co])
                if len(set(poly)) == len(poly):
                    polys.append(poly)
            m = bpy.data.meshes.new(f"{kid} {name}")
            m.from_pydata(verts, [], polys)
            m.update()
            for p in m.polygons:
                p.use_smooth = True
            m.set_sharp_from_angle(angle=math.radians(28))
            m.materials.append(me.materials[0])
            n = bpy.data.objects.new(m.name, m)
            sc.collection.objects.link(n)
            n.parent = root
            out[kid].append(n)
        bpy.data.objects.remove(o)
    return out, {k["id"]: k for k in keys}


def around(o, angle, axis, centre):
    """Turn a part whose origin is not on its own axis."""
    o.matrix_local = Matrix.Translation(centre) @ Matrix.Rotation(angle, 4, axis) @ Matrix.Translation(-centre)


def ease(x):
    x = max(0., min(1., x))
    return x * x * x * (x * (6 * x - 15) + 10)


def press(t, t0, down=.05, hold=.03, up=.10):
    """0 to 1 to 0: how far a key is down at the moment t. Time loops from 0 to 1."""
    d = (t - t0) % 1
    if d < down:
        return ease(d / down)
    if d < down + hold:
        return 1
    return 1 - ease((d - down - hold) / up)


def mix(c, d, k):
    return tuple(x + (y - x) * k for x, y in zip(c, d))


class Command:
    def __init__(self, loc=(0, 0, 0), turn=0.):
        self.root, self.p = load("command-keyboard/model/command-keyboard.glb", "command")
        self.root.location = loc
        self.root.rotation_euler = Euler((0, 0, turn))
        self.moving = {}
        for k in [f"K{i}" for i in range(1, 7)] + [f"A{i}" for i in range(1, 5)]:
            self.moving[k] = [o for n, o in self.p.items() if n.startswith(k + " ") and not any(w in n for w in ("boîtier", "dessus", "broches", "support"))]
        self.axis = centre(self.p["Bouton"])
        self.glow = {}
        for i in range(1, 5):
            cap = next(o for o in self.moving[f"A{i}"] if "encre" not in o.name and "tige" not in o.name)
            m = cap.data.materials[0]
            n = bsdf(cap)
            for l in list(m.node_tree.links):
                if l.to_node == n:
                    m.node_tree.links.remove(l)
            n.inputs["Alpha"].default_value = 1
            n.inputs["Roughness"].default_value = .42
            n.inputs["Transmission Weight"].default_value = .25
            n.inputs["Subsurface Weight"].default_value = .0
            lamp = bpy.data.lights.new(f"state {i}", "POINT")
            lamp.shadow_soft_size = 2.5
            lo = bpy.data.objects.new(f"state {i}", lamp)
            sc.collection.objects.link(lo)
            lo.parent = self.root
            lo.location = centre(cap) - UP * 5
            self.glow[i] = (n, lamp)
            self.light(i, OFF, 0)

    def light(self, i, colour, power):
        n, lamp = self.glow[i]
        base = mix((.80, .82, .85), colour, .88 * min(1, power))
        n.inputs["Base Color"].default_value = (*base, 1)
        n.inputs["Emission Color"].default_value = (*colour, 1)
        n.inputs["Emission Strength"].default_value = .55 * power
        lamp.color = colour
        lamp.energy = 9000 * power

    def press(self, key, k):
        for o in self.moving[key]:
            o.location = -UP * 3.2 * k

    def dial(self, angle):
        around(self.p["Bouton"], angle, UP, self.axis)


class Board78:
    def __init__(self, loc=(0, 0, 0), turn=0., cut=("Keys_", "Switches_")):
        self.root, self.p = load("keyboard-78/model/keyboard78.glb", "k78")
        self.root.location = loc
        self.root.rotation_euler = Euler((0, 0, turn))
        self.keys, self.info = split_keys(self.p, self.root, cut)
        self.knob = self.p["Case_DCE8F1"]
        self.axis = centre(self.knob)
        self.by_name = {k["name"]: i for i, k in self.info.items()}

    def press(self, kid, k):
        for o in self.keys[kid]:
            o.location = (0, 0, -1.5 * k)

    def dial(self, angle):
        around(self.knob, angle, Vector((0, 0, 1)), self.axis)


def material(name, col, rough):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    n = m.node_tree.nodes["Principled BSDF"]
    n.inputs["Base Color"].default_value = (*col, 1)
    n.inputs["Roughness"].default_value = rough
    return m


def stage(target, size, floor):
    """Desk and three soft lamps, scaled to the subject."""
    me = bpy.data.meshes.new("desk")
    r = 9000
    me.from_pydata([(-r, -r, floor), (r, -r, floor), (r, r, floor), (-r, r, floor)], [], [(0, 1, 2, 3)])
    me.materials.append(material("desk", (.60, .63, .67), .7))
    sc.collection.objects.link(bpy.data.objects.new("desk", me))
    T = Vector(target)
    for pos, l1, l2, e in (((-3, 3.5, 5), 5, 3, 420), ((5, -1, 3.5), 2, 4, 150), ((-1, -6, 3), 6, 1.5, 90)):
        d = bpy.data.lights.new("lamp", "AREA")
        d.shape = "RECTANGLE"
        d.size, d.size_y, d.energy = l1 * size, l2 * size, e * size * size
        o = bpy.data.objects.new("lamp", d)
        o.location = T + Vector(pos) * size
        o.rotation_euler = (T - o.location).to_track_quat("-Z", "Y").to_euler()
        sc.collection.objects.link(o)
    w = bpy.data.worlds.new("world")
    sc.world = w
    w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (.75, .82, .92, 1)
    w.node_tree.nodes["Background"].inputs[1].default_value = .35


cam = bpy.data.cameras.new("camera")
cam.clip_end = 20000
camera = bpy.data.objects.new("camera", cam)
sc.collection.objects.link(camera)
sc.camera = camera


def look(target, azimuth, elevation, distance, lens):
    e, z = math.radians(elevation), math.radians(azimuth)
    d = Vector((math.sin(z) * math.cos(e), -math.cos(z) * math.cos(e), math.sin(e)))
    camera.location = Vector(target) + d * distance
    camera.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler()
    cam.lens = lens


TAU = 2 * math.pi
if a.shot == "duo":
    N, W, H = 84, 1280, 720
    k = Board78((-148, -20, 4.3))
    c = Command((0, 22, 2))
    stage((0, 0, 0), 100, 0)

    def frame(t):
        for kid, i in k.info.items():                   # a wave that runs over the keys from left to right
            k.press(kid, press(t, .04 + .42 * i["cx"] / 290 + .05 * i["cy"] / 115, .035, .01, .07))
        for n in range(1, 7):
            c.press(f"K{n}", press(t, .50 + .035 * n, .035, .01, .07))
        for n, col in zip(range(1, 5), (BLUE, AMBER, GREEN, RED)):
            on = ease((t - .50 - .05 * n) / .08) * (1 - ease((t - .90) / .09))
            c.light(n, col, .05 + .95 * on)
        turn = ease((t - .45) / .45) * TAU / 2
        c.dial(-turn * 2)
        k.dial(-turn * 2)
        look((2, -18, 8), -18 + 3 * math.sin(TAU * t), 38, 1020, 74)

elif a.shot == "command":
    N, W, H = 96, 1080, 720
    c = Command((0, 0, 2))
    stage((0, 45, 20), 100, 0)
    # Each agent works (blue, breathing), then one asks (amber). Accept is pressed, and it ends in green.

    def frame(t):
        breathe = .72 + .28 * math.sin(TAU * 4 * t)
        out = 1 - ease((t - .92) / .07)
        ask, done = ease((t - .22) / .05), ease((t - .48) / .05)
        col = mix(mix(BLUE, AMBER, ask), GREEN, done)
        c.light(2, col, (breathe * (1 - ask) + ask) * out + breathe * (1 - out))
        if out < 1:
            c.light(2, mix(BLUE, GREEN, out), 1 * out + breathe * (1 - out))
        c.light(1, BLUE, breathe)
        c.light(3, GREEN, .9)
        c.light(4, BLUE, .72 + .28 * math.sin(TAU * 4 * t + 2))
        c.press("K1", press(t, .40, .04, .04, .07))
        c.press("K4", press(t, .84, .04, .02, .06))
        c.dial(-TAU * ease((t - .56) / .26))
        look((0, 40, 20), -24 + 4 * math.sin(TAU * t), 36, 560, 88)

elif a.shot == "dial":
    N, W, H = 72, 1080, 720
    k = Board78((0, 0, 4.3))
    stage((268, -62, 3), 70, 0)
    arrows = [k.by_name[n] for n in ("Left", "Down", "Right", "Up")]

    def frame(t):
        k.dial(-TAU * ease(t / .55))
        for n, kid in enumerate(arrows):
            k.press(kid, press(t, .54 + .08 * n, .04, .02, .08))
        look((262, -66, 6), 30 + 4 * math.sin(TAU * t), 40, 360, 74)

elif a.shot == "open-command":
    N, W, H = 40, 1080, 1000                            # opening only: encode.sh plays it back to close
    c = Command((0, 0, 40))
    stage((0, 45, 60), 130, 0)
    for n, col in zip(range(1, 5), (BLUE, AMBER, GREEN, RED)):
        c.light(n, col, .8)
        c.glow[n][1].energy = 0
    PCB = ("SOT", "WSON", "C_0", "R_0", "LED", "ESP32", "Circuit", "Prise", "Codeur", "Face")

    def lift(n):
        if n.startswith("Patin"): return Vector((0, 0, -26)), 0
        if n.startswith("Lest"): return Vector((0, 0, 48)), .28
        if n.startswith("Insert"): return Vector(), 0
        if n.startswith("Vis"): return UP * 126, .12
        if n.startswith(PCB): return UP * 96, .22
        if n.startswith("Bouton"): return UP * 160, .0
        if n[0] in "KA" and n[1].isdigit():
            if "support" in n: return UP * 96, .22
            if any(w in n for w in ("boîtier", "dessus", "tige", "broches")): return UP * 126, .12
            return UP * 160, 0
        return Vector(), 0

    plan = {n: lift(n) for n in c.p}

    def frame(t):
        for n, (v, late) in plan.items():
            c.p[n].location = v * ease((t - late) / .70)
        e = ease(1.25 * t)
        look((0, 40 - 18 * e, 62 + 56 * e), -30 + 12 * e, 24, 520 + 290 * e, 78)

else:
    N, W, H = 40, 1280, 860
    k = Board78((-148, 60, 30), cut=("Keys_",))
    stage((0, 0, 40), 120, 0)
    plan = {"Case_0E0F12": (-14, 0), "Case_B9BDC2": (-8, 0), "Board_": (34, .22), "Switches": (58, .12), "Case_1C2A47": (112, .04), "Case_DCE8F1": (136, 0)}

    def frame(t):
        for n, o in k.p.items():
            z, late = next((v for p, v in plan.items() if n.startswith(p)), (0, 0))
            o.location = (0, 0, z * ease((t - late) / .70))
        for kid, i in k.info.items():                   # the caps leave in a wave
            z = 86 * ease((t - .22 * i["cx"] / 290) / .70)
            for o in k.keys[kid]:
                o.location = (0, 0, z)
        e = ease(t)
        look((0, 0, 32 + 48 * e), -28 + 8 * e, 27, 800 + 90 * e, 74)

r = sc.render
r.engine = "CYCLES"
sc.cycles.device = "CPU"
sc.cycles.samples = 16 if a.draft else 72
sc.cycles.use_adaptive_sampling = True
sc.cycles.adaptive_threshold = .03
sc.cycles.use_denoising = True
sc.cycles.max_bounces = 7
r.use_persistent_data = True
r.threads_mode = "FIXED"
r.threads = a.threads
r.resolution_x, r.resolution_y = W, H
r.resolution_percentage = 50 if a.draft else 100
r.image_settings.file_format = "PNG"
sc.view_settings.view_transform = "AgX"
sc.view_settings.look = "AgX - Medium High Contrast"
out = Path(a.out).resolve()
out.mkdir(parents=True, exist_ok=True)
opening = a.shot.startswith("open")
for f in [int(x) for x in a.frames.split(",")] if a.frames else range(N):
    frame(f / (N - 1) if opening else f / N)
    r.filepath = str(out / f"{a.shot}-{f:03d}.png")
    bpy.ops.render.render(write_still=True)
    print("DONE", a.shot, f, flush=True)
