#!/usr/bin/env python3
"""Draws the key maps and the test point maps (SVG) from the layout, firmware and KiCad files.

Usage, from any folder: python3 scripts/pictures/diagrams.py
Needs only the Python standard library. Stops with an error if a key or a pad has no label.
SPDX-License-Identifier: MIT
"""
import json
import math
import re
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CMD, K78 = ROOT / "command-keyboard", ROOT / "keyboard-78"
W = 900
INK, SOFT, LINE = "#16233B", "#56637A", "#B4C0CF"
BG, CARD, SHADE, BLUE, PALE = "#F3F6FA", "#FFFFFF", "#DFE7F0", "#1769AA", "#D6EBFA"
AMBER, RED, GREEN = "#A65300", "#B3261E", "#1B7A3D"
FONT = "-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"


class Svg:
    """Small SVG writer. It records text boxes and refuses overlapping text."""

    def __init__(self, height, title, desc):
        self.h, self.out, self.boxes = height, [], []
        self.head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {height}" width="{W}" height="{height}" role="img" '
                     f'aria-labelledby="t d" font-family="{FONT}">\n<title id="t">{escape(title)}</title>\n<desc id="d">{escape(desc)}</desc>')
        self.rect(0, 0, W, height, BG, r=12)

    def rect(self, x, y, w, h, fill="none", stroke="none", r=0, sw=1, dash=""):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')

    def circle(self, x, y, r, fill="none", stroke="none", sw=1, dash=""):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')

    def path(self, d, fill="none", stroke=LINE, sw=1.0):
        self.out.append(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>')

    def text(self, x, y, s, size=12.0, fill=INK, anchor="start", weight=400, room=None):
        assert size >= 11, s
        w = len(s) * size * (.5 if weight < 600 else .53)
        if room and w > room:
            raise SystemExit(f"text too wide for its box: {s!r} {w:.0f} > {room:.0f}")
        x0 = x - (w / 2 if anchor == "middle" else w if anchor == "end" else 0)
        box = (x0, y - size * .75, x0 + w, y + size * .2)
        assert x0 >= 4 and box[2] <= W - 4, f"text leaves the picture: {s!r}"
        for b, t in self.boxes:
            if box[0] < b[2] and b[0] < box[2] and box[1] < b[3] and b[1] < box[3]:
                raise SystemExit(f"text overlap: {s!r} and {t!r}")
        self.boxes.append((box, s))
        self.out.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}">{escape(s)}</text>')

    def save(self, path):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(self.head + "\n" + "\n".join(self.out) + "\n</svg>\n")
        print(path.relative_to(ROOT), f"{path.stat().st_size / 1000:.0f} kB")


# ---------- KiCad reader
def sexp(text):
    stack = [[]]
    for m in re.finditer(r'"((?:[^"\\]|\\.)*)"|([()])|([^\s()"]+)', text):
        if m[2] == "(":
            stack.append([])
        elif m[2] == ")":
            done = stack.pop()
            stack[-1].append(done)
        else:
            stack[-1].append(m[1] if m[1] is not None else m[3])
    return stack[0][0]


def board(path):
    """Returns the footprints by reference and the outline as an SVG path function."""
    root = sexp(path.read_text())
    sub = lambda e, n: [q for q in e if isinstance(q, list) and q[0] == n]
    parts, edges = {}, []
    for e in root:
        if not isinstance(e, list):
            continue
        if e[0] == "footprint":
            at = [float(v) for v in sub(e, "at")[0][1:]] + [0.0]
            prop = {p[1]: p[2] for p in sub(e, "property")}
            pads, a = {}, math.radians(at[2])
            for p in sub(e, "pad"):
                px, py = (float(v) for v in sub(p, "at")[0][1:3])
                net = sub(p, "net")
                pads.setdefault(p[1], (at[0] + px * math.cos(a) + py * math.sin(a), at[1] - px * math.sin(a) + py * math.cos(a), net[0][-1].lstrip("/") if net else ""))
            parts[prop["Reference"]] = dict(x=at[0], y=at[1], value=prop["Value"], pads=pads)
        elif e[0] in ("gr_line", "gr_arc") and ["layer", "Edge.Cuts"] in e:
            edges.append([tuple(float(v) for v in sub(e, n)[0][1:]) for n in ("start", "mid", "end") if sub(e, n)])

    def outline(fx, fy):
        left, d, here = list(edges), [], None
        while left:
            near = lambda p: here is not None and math.dist(p, here) < .01
            hit = next((s for s in left if near(s[0]) or near(s[-1])), None)
            if hit is None:
                hit = left[0]
                d.append(f"M{fx(hit[0][0]):.1f} {fy(hit[0][1]):.1f}")
                here = hit[0]
            left.remove(hit)
            seg = hit if near(hit[0]) else hit[::-1]
            here = seg[-1]
            if len(seg) == 3:
                d.append(f"Q{2 * fx(seg[1][0]) - (fx(seg[0][0]) + fx(here[0])) / 2:.1f} {2 * fy(seg[1][1]) - (fy(seg[0][1]) + fy(here[1])) / 2:.1f} {fx(here[0]):.1f} {fy(here[1]):.1f}")
            else:
                d.append(f"L{fx(here[0]):.1f} {fy(here[1]):.1f}")
        return " ".join(d) + "Z"
    return parts, outline


# ---------- 78 keys, three layers
BASE = {"ESC": "Esc", "GRAVE": "`", "MINUS": "-", "EQUAL": "=", "BSPC": "Delete", "TAB": "Tab", "LBKT": "[", "RBKT": "]", "BSLH": "\\",
        "CAPS": "Caps", "SEMI": ";", "SQT": "'", "RET": "Enter", "LSHFT": "Shift", "RSHFT": "Shift", "COMMA": ",", "DOT": ".", "FSLH": "/",
        "UP": "Up", "DOWN": "Down", "LEFT": "Left", "RIGHT": "Right", "LCTRL": "Ctrl", "LALT": "Option", "RALT": "Option", "LGUI": "Command", "RGUI": "Command", "SPACE": "Space",
        "C_BRI_DN": "Dim", "C_BRI_UP": "Brighter", "C_AC_DESKTOP_SHOW_ALL_WINDOWS": "Mission|Control", "C_AC_SEARCH": "Search", "C_VOICE_COMMAND": "Dictation",
        "LOCK_MAC": "Lock Mac", "C_PREV": "Previous", "C_PP": "Play", "C_NEXT": "Next", "C_MUTE": "Mute", "C_VOL_DN": "Volume -", "C_VOL_UP": "Volume +",
        "DEL": "Forward|delete", "GLOBE": "Globe", "HOME": "Home", "END": "End", "PG_UP": "Page up", "PG_DN": "Page|down",
        "FD_STOP": "Stop", "FD_NEXT": "Next chat", "FD_REFUSE": "Refuse", "FD_ACCEPT": "Accept", "FD_CONTINUE": "Continue", "FD_DICTATE": "Dictate",
        **{f"FD_AGENT{i}": f"Agent {i}" for i in range(1, 5)}, **{f"F{i}": f"F{i}" for i in range(1, 13)}, **{f"N{i}": str(i) for i in range(10)}}
OTHER = {"mo FOND": "Command|layer", "mo FN": "Fn", "studio_unlock": "Unlock|Studio", "hold_boot 0 0": "Boot|hold 1.5 s", "sys_reset": "Restart", "batt": "Type|battery",
         "out OUT_USB": "Use USB", "out OUT_BLE": "Use|Bluetooth", "out OUT_TOG": "USB/BT|switch", "hold_btclr BT_CLR_CMD 0": "Unpair|hold 1.5 s",
         **{f"bt BT_SEL {i}": f"Bluetooth|{i + 1}" for i in range(5)}}
TURN = {"C_VOL_UP C_VOL_DN": "Volume", "C_BRI_UP C_BRI_DN": "Bright", "PG_DN PG_UP": "Scroll"}


def label(token, sends):
    if token.startswith("kp FD_"):
        return f"{BASE[token[3:]]}|+ {sends[token[3:]]}"
    if token.startswith("kp "):
        code = token[3:]
        return BASE[code] if code in BASE else code if re.fullmatch("[A-Z]", code) else BASE[code]
    return OTHER[token]


def keymap_78():
    layout = json.loads((K78 / "source/layout.json").read_text())
    keys = sorted(layout["keys"], key=lambda k: (k["row"], k["cx"]))
    text = (K78 / "firmware/boards/arm/fondation78/fondation78.keymap").read_text()
    sends = {n: c.lstrip("N") for n, c in re.findall(r"#define (FD_\w+) FD\((\w+)\)", text)}
    layers = []
    for name in ("mac_layer", "fn_layer", "fondation_layer"):
        body = text[text.index(name + " {"):]
        binds = [" ".join(b.split()) for b in re.search(r"\bbindings = <(.*?)>;", body, re.S)[1].split("&")[1:]]
        assert len(binds) == len(keys) == 78, (name, len(binds))
        layers.append((binds, re.search(r"sensor-bindings = <&inc_dec_kp (.*?)>", body)[1]))
    unit, rowh, top, left = 56.4, 45.0, 104, 13
    block = 6 * rowh + 62
    s = Svg(int(top + 3 * block - 40), "Key map of the 78-key keyboard",
            "Three layers: Mac, Fn held, and Fondation held. Each layer shows what every key and the dial send.")
    s.text(20, 34, "78-key keyboard: key map", 20, weight=700)
    s.text(20, 56, "Three layers, read from the firmware. Not tested on hardware, because no keyboard has been built.", 13, SOFT)
    heads = [("Mac layer", "active by default. Small grey text: the name of the key"), ("Fn layer", "hold Fn, the bottom left key. Dashed keys keep their Mac function. Empty keys send nothing"),
             ("Fondation layer", "hold the top right key. Keys send Ctrl + Option + Shift + the code shown. Dial: Page Down, Page Up")]
    for n, ((binds, turn), (head, note)) in enumerate(zip(layers, heads)):
        y0 = top + n * block
        s.text(20, y0 - 12, f"{n + 1}. {head}", 15, weight=700)
        s.text(178, y0 - 12, note, 12.5, SOFT)
        for k, b in zip(keys, binds):
            u = layout["pitch"]
            x, y, w, h = left + (k["cx"] / u - k["w_u"] / 2) * unit + 1.5, y0 + k["row"] * rowh + 1.5, k["w_u"] * unit - 3, rowh - 3
            held = (n == 1 and k["name"] == "Fn") or (n == 2 and k["name"] == "Fondation")
            keep, off = b == "trans" and not held, b == "none"
            t = "Held" if held else label(layers[0][0][keys.index(k)], sends) if keep else "" if off else label(b, sends)
            special = n > 0 and not (keep or off or held) or b in ("mo FN", "mo FOND")
            s.rect(x, y, w, h, BLUE if held else SHADE if off else PALE if special else CARD, BLUE if special or held else LINE, 6, 1, "3 3" if keep else "")
            lines, ink = t.split("|") if t else [], CARD if held else SOFT if keep else INK
            cap = k["name"] if n == 0 and re.fullmatch(r"F\d+", k["name"]) else ""
            one = len(t) == 1
            step, size = 12.5, 16 if one else 11
            y1 = y + h / 2 + (6 if one else 4) - (len(lines) - 1) * step / 2 + (5.5 if cap else 0)
            if cap:
                s.text(x + w / 2, y1 - 12.5, cap, 11, SOFT, "middle", room=w)
            for i, q in enumerate(lines):
                s.text(x + w / 2, y1 + i * step, q, size, ink, "middle", 600 if held or one else 400, room=w + 6)
        dx, dy = left + layout["dial"]["cx"] / layout["pitch"] * unit, y0 + layout["dial"]["cy"] / layout["pitch"] * rowh
        s.circle(dx, dy, 24.5, PALE, BLUE)
        s.text(dx, dy - 2, "Dial", 11, INK, "middle", 700)
        s.text(dx, dy + 11, TURN[turn], 11, INK, "middle")
    s.save(K78 / "docs/images/key-map.svg")


# ---------- command keyboard
HID = {**{0x68 + i: f"F{13 + i}" for i in range(8)}, **{0x1E + i: str(i + 1) for i in range(4)}, 0x4D: "End"}
ENGLISH = {"Accepter": "Accept", "Continuer": "Continue", "Dictée": "Dictate", "Chat suivant": "Next chat", "Arrêter": "Stop", "Refuser": "Refuse"}


def keymap_command():
    core, ino = (CMD / "firmware/clavier_v2/noyau.h").read_text(), (CMD / "firmware/clavier_v2/clavier_v2.ino").read_text()
    codes = [HID[int(c, 16)] for c in re.search(r"CODES\[NB_TOUCHES\] = \{(.*?)\}", core)[1].split(",")]
    pins = re.search(r"BROCHE\[NB_TOUCHES\] = \{(.*?)\}", ino)[1].replace(" ", "").split(",")
    assert "MODIFS = 0x01 | 0x02 | 0x04" in core and len(codes) == len(pins) == 11
    p = {}
    exec((CMD / "source/params.py").read_text(), p)
    f, x0, y0 = 5.9, 19, 92
    fx, fy = (lambda x: x0 + x * f), (lambda u: y0 + (p["CARTE_H"] - u) * f)
    s = Svg(612, "Key map of the command keyboard", "Seen from above: four agent keys and the dial at the back, six command keys in front, with what each sends.")
    s.text(20, 34, "Command keyboard: key map", 20, weight=700)
    s.text(20, 56, "Seen from above, USB at the back. Read from the firmware. Not tested on hardware, because no keyboard has been built.", 13, SOFT)
    s.text(fx(p["USB_X"]), 80, "USB-C", 12, SOFT, "middle")
    s.rect(fx(p["USB_X"]) - 26, y0 - 6, 52, 10, SHADE, LINE, 3)
    s.rect(x0, y0, p["CARTE_L"] * f, p["CARTE_H"] * f, "#E9EFF6", LINE, 22)
    for i, (ref, name, col, row, _) in enumerate(p["TOUCHES"]):
        x, y, a = fx(p["COLS"][col]), fy(p["RANGS"][row]), ref[0] == "A"
        w, h = 126, 132
        s.rect(x - w / 2, y - h / 2, w, h, PALE if a else CARD, BLUE if a else LINE, 18, 1.4)
        s.text(x, y - 30, f"Agent {name}" if a else ENGLISH[name], 17, INK, "middle", 700)
        s.text(x, y - 12, f"lit, label: {name}" if a else f"label: {name}", 11.5, SOFT, "middle")
        s.text(x, y + 14, "Ctrl Option Shift", 12.5, INK, "middle", room=w)
        s.text(x, y + 32, "+ " + codes[i], 15, BLUE, "middle", 700)
        s.text(x, y + 52, f"{ref}, GPIO {pins[i]}", 11, SOFT, "middle")
    x, y = fx(p["MOLETTE"][0]), fy(p["MOLETTE"][1])
    s.circle(x, y, 66, CARD, INK, 1.6)
    s.text(x, y - 34, "Dial", 17, INK, "middle", 700)
    s.text(x, y - 14, "Turn: mouse wheel", 12, INK, "middle")
    s.text(x, y + 8, "Push:", 12, INK, "middle")
    s.text(x, y + 22, "Ctrl Option Shift", 12, INK, "middle")
    s.text(x, y + 39, "+ " + codes[10], 14, BLUE, "middle", 700)
    y = y0 + p["CARTE_H"] * f + 34
    s.text(20, y, "Held keys", 14, weight=700)
    s.text(150, y, "Accept + Refuse for 5 seconds: forget the paired computer and open pairing.", 13)
    s.text(150, y + 20, "Agent 4 while you connect USB: start in update mode.", 13)
    s.text(20, y + 52, "Agent lights", 14, weight=700)
    x = 150
    for color, t, w in (("#C5CFDB", "0 off", 68), ("#2F7DF6", "1 working", 100), ("#F2A100", "2 waiting", 98), ("#22A559", "3 finished", 100), ("#D7362B", "4 stopped", 0)):
        s.circle(x + 7, y + 47.5, 6.5, color)
        s.text(x + 20, y + 52, t, 13)
        x += w + 10
    s.text(150, y + 74, "The computer sends the four numbers. The lights go off 10 seconds after the last message.", 13, SOFT)
    s.save(CMD / "docs/images/key-map.svg")


# ---------- test points
def tag(s, x, y, tx, ty, name, color=BLUE):
    """Pad with a leader line to a name tag centred on tx, ty."""
    w = len(name) * 7.4 + 14
    s.path(f"M{x:.1f} {y:.1f}L{tx:.1f} {ty:.1f}", stroke=color, sw=1.3)
    s.circle(x, y, 5.5, "#F2C14E", color, 1.6)
    s.rect(tx - w / 2, ty - 10, w, 20, CARD, color, 5, 1.3)
    s.text(tx, ty + 4.3, name, 12, color, "middle", 700)


def part(s, fx, fy, x, y, w, h, name="", dash="", size=11.5):
    s.rect(fx(x - w / 2), fy(y - h / 2), fx(w) - fx(0), fy(h) - fy(0), "#C9D4E1" if not dash else "none", SOFT, 3, 1, dash)
    if name:
        s.text(fx(x), fy(y) + 4, name, size, INK, "middle")


def rows(s, y, data, cols, step=22):
    for i, line in enumerate(data):
        if i % 2 == 1:
            s.rect(14, y + i * step - 15, W - 28, step, "#E9EFF6", r=4)
        for x, t in zip(cols, line):
            s.text(x, y + i * step, t, 12.5, SOFT if i == 0 else INK, weight=700 if i == 0 or x == cols[0] else 400)


def points_command():
    P, outline = board(CMD / "pcb/clavier.kicad_pcb")
    net = {n: v["pads"]["1"][2] for n, v in P.items() if n.startswith("TP")}
    assert net == dict(TP1="GND", TP2="TXD", TP3="RXD", TP4="MCU_A4", TP5="LED_5V", TP6="VBUS", TP7="+3V2", TP8="EN"), net
    assert P["U4"]["pads"]["4"][2] == "LED_5V"
    f, x0, y0 = 5.6, 41, 128
    fx, fy = (lambda x: x0 + (x - 50) * f), (lambda y: y0 + (y - 50) * f)
    s = Svg(752, "Test points of the command keyboard", "Board seen from the parts side, with the USB connector, the radio module and test points TP1 to TP8.")
    s.text(20, 34, "Command keyboard: test points", 20, weight=700)
    s.text(20, 56, "Component side, which is the underside of the finished keyboard. Left and right are swapped compared with the keys.", 13, SOFT)
    s.text(20, 74, "The board has no battery connector and no power switch. USB-C is the only supply. Positions from the KiCad file.", 13, SOFT)
    s.path(outline(fx, fy), "#E3EAF3", INK, 1.6)
    for r in P:
        if re.fullmatch(r"J[KA]\d", r):
            s.circle(fx(P[r]["x"]), fy(P[r]["y"]), 5, "none", LINE)
            s.rect(fx(P[r]["x"] - 7), fy(P[r]["y"] - 7), 14 * f, 14 * f, "none", LINE, 6)
            s.text(fx(P[r]["x"]), fy(P[r]["y"]) + 26, r, 11, SOFT, "middle")
        if re.fullmatch(r"H\d", r):
            s.circle(fx(P[r]["x"]), fy(P[r]["y"]), 9, BG, INK)
    part(s, fx, fy, P["U1"]["x"], P["U1"]["y"], 18, 25.5, "U1 radio module")
    part(s, fx, fy, P["J1"]["x"], 53.0, 9, 7.3, "J1 USB-C", size=11)
    part(s, fx, fy, P["U3"]["x"], P["U3"]["y"], 2, 2)
    s.text(fx(P["U3"]["x"]) - 12, fy(P["U3"]["y"]) + 4, "U3", 11, INK, "end")
    part(s, fx, fy, P["U4"]["x"], P["U4"]["y"], 2.8, 2.9)
    s.text(fx(P["U4"]["x"]) - 12, fy(P["U4"]["y"]) + 4, "U4", 11, INK, "end")
    part(s, fx, fy, P["ENC1"]["x"] - 2.5, P["ENC1"]["y"] - 7.5, 13.2, 12.5, "ENC1 behind", "4 3", 11)
    at = lambda n: (fx(P[n]["x"]), fy(P[n]["y"]))
    for n, tx, ty, c in (("TP8", 118, 104, SOFT), ("TP7", 176, 104, RED), ("TP1", 380, 104, GREEN), ("TP2", 400, fy(55.8), SOFT), ("TP3", 400, fy(58.6) + 9, SOFT), ("TP4", 400, fy(61.4) + 18, SOFT),
                         ("TP5", 400, fy(82.5), AMBER), ("TP6", 640, fy(76), RED)):
        tag(s, *at(n), tx, ty, n, c)
    y = y0 + 64 * f + 34
    s.text(20, y, "What each point is", 14, weight=700)
    rows(s, y + 24, [("Point", "On the board", "Net", "Use"),
                     ("TP1", "GND", "GND", "Black lead of the meter for all measurements"),
                     ("TP6", "5V", "VBUS", "Supply from USB. Measure this first: about 5 V"),
                     ("TP7", "3V2", "+3V2", "Output of regulator U3. It must read 3.07 to 3.27 V"),
                     ("TP5", "LED", "LED_5V", "Data for the lights after U4. This is a signal, not a supply"),
                     ("TP8", "EN", "EN", "Module enable. Short to TP1 for a moment to restart the module"),
                     ("TP4", "BOOT", "MCU_A4", "Also the Agent 4 key. Held to TP1 at start: update mode"),
                     ("TP2, TP3", "TX, RX", "TXD, RXD", "Serial port of the module, 3.2 V level")], (26, 110, 210, 300))
    s.text(20, y + 24 + 8 * 22 + 6, "Before the first power-up: no short between TP6 and TP1, between TP7 and TP1, or between TP6 and TP7. Not tested on hardware.", 13, RED, weight=600)
    s.save(CMD / "docs/images/test-points.svg")


def points_78():
    P, outline = board(K78 / "pcb/fondation78.kicad_pcb")
    net = {n: v["pads"]["1"][2] for n, v in P.items() if n.startswith("TP")}
    assert net == dict(TP1="SWDIO", TP2="SWDCLK", TP3="NRESET", TP4="+3V3", TP5="GND", TP6="VBAT", TP7="GND"), net
    s = Svg(1192, "Test points of the 78-key keyboard", "Board seen from above, then an enlarged view of the right strip with USB, battery connector, power switch and test points TP1 to TP7.")
    s.text(20, 34, "78-key keyboard: test points", 20, weight=700)
    s.text(20, 56, "Board seen from the parts side, which is the key side. Positions from the KiCad file. The strip cover must be off.", 13, SOFT)
    f, x0, y0 = 2.8, 34, 92
    gx, gy = (lambda x: x0 + x * f), (lambda y: y0 + y * f)
    s.path(outline(gx, gy), "#E3EAF3", INK, 1.4)
    for r, v in P.items():
        if re.fullmatch(r"S?K\d+[LR]?|SK\d+", r):
            s.rect(gx(v["x"] - 6.75), gy(v["y"] - 6.5), 13.5 * f, 13 * f, "none", LINE, 3)
        if "fallback" in v["value"]:
            s.text(gx(v["x"]), gy(v["y"]) + 4, "spare", 11, SOFT, "middle")
    s.rect(gx(274.6), gy(-7), 23.6 * f, 95 * f, "none", BLUE, 6, 1.8, "6 4")
    s.text(gx(150), gy(120.8) + 4, "Dashed frame: the strip, enlarged below", 12.5, BLUE, "middle", 600)
    f, x0, y0 = 13.2, 100, 524
    fx, fy = (lambda x: x0 + (x - 276) * f), (lambda y: y0 + y * f)
    yb = 33.4
    s.out.append(f'<clipPath id="c"><rect x="{fx(274.4):.1f}" y="{fy(-7):.1f}" width="{23.4 * f:.1f}" height="{(yb + 7) * f:.1f}"/></clipPath><g clip-path="url(#c)">')
    s.path(outline(fx, fy), "#E3EAF3", INK, 1.6)
    s.out.append("</g>")
    j = P["J1"]
    part(s, fx, fy, j["x"], j["y"], 8.94, 7.3, "J1 USB-C", size=12)
    part(s, fx, fy, P["U1"]["x"], P["U1"]["y"], 15.5, 10.5, "U1 radio module", size=12)
    part(s, fx, fy, P["U3"]["x"], P["U3"]["y"], 2.9, 2.8, "U3")
    fu = P["F1"]
    part(s, fx, fy, fu["x"], fu["y"], 1.4, 2.1, "F1", size=11)
    part(s, fx, fy, P["J2"]["x"], P["J2"]["y"], 5, 3.4)
    s.text(fx(P["J2"]["x"]), fy(P["J2"]["y"]) + 14, "J2 battery", 11, INK, "middle")
    part(s, fx, fy, P["SW2"]["x"], P["SW2"]["y"], 4.2, 2.5, "SW2 reset", size=11)
    j1, j2 = P["J2"]["pads"]["1"], P["J2"]["pads"]["2"]
    assert (j1[2], j2[2]) == ("VBAT", "GND") and P["SW1"]["pads"]["1"][1] > P["SW1"]["pads"]["2"][1]
    tag(s, fx(j1[0]), fy(j1[1]), 66, fy(21.9), "J2 pad 1 +", RED)
    s.circle(fx(j2[0]), fy(j2[1]), 5, "#F2C14E", GREEN, 1.6)
    s.text(fx(286.4), fy(31.8), "battery notch, cell goes here", 12, SOFT, "middle")
    xr = 440
    for n, ty, c in (("TP2", 3.6, SOFT), ("TP1", 3.0, SOFT), ("TP4", 6.4, RED), ("TP3", 7.9, SOFT), ("TP5", 10.8, GREEN)):
        tag(s, fx(P[n]["x"]), fy(P[n]["y"]), 232 if n in ("TP1", "TP3") else xr, fy(ty), {"TP4": "TP4 VDD", "TP5": "TP5 GND"}.get(n, n), c)
    tag(s, fx(P["TP6"]["x"]), fy(P["TP6"]["y"]), 56, fy(25.4), "TP6 +", RED)
    tag(s, fx(P["TP7"]["x"]), fy(P["TP7"]["y"]), 56, fy(29.2), "TP7 -", GREEN)
    # power switch, own inset
    sx, sy, g = 540, 520, 15.0
    s.rect(sx - 14, sy - 36, 350, 270, CARD, LINE, 8)
    s.text(sx, sy - 14, "Power switch SW1, further down the strip", 13, INK, weight=700)
    hx, hy = (lambda x: sx + 96 + (x - 284) * g), (lambda y: sy + 14 + (y - 72) * g)
    s.path(f"M{hx(279.6)} {hy(72)}H{hx(295.8)}V{hy(84.6)}H{hx(279.6)}", "#E3EAF3", INK, 1.4)
    b = P["SW1"]
    part(s, hx, hy, 293.4, b["y"], 3.4, 6.9, "SW1")
    for pad, t in (("1", "VDDH"), ("2", "VBAT"), ("3", "not used")):
        px, py, pn = b["pads"][pad]
        assert (pn == t) or pad == "3"
        s.circle(hx(px), hy(py), 5, "#F2C14E", BLUE, 1.5)
        s.text(hx(px) - 10, hy(py) + 4, f"pad {pad}: {t}", 11.5, INK, "end")
    s.text(hx(290.2), hy(73.6), "OFF: lever to the back", 11, SOFT, "end")
    s.text(hx(290.2), hy(83.7), "ON: lever towards the user", 11, SOFT, "end")
    s.text(sx, sy + 222, "As marked on the board. Not tested: check with a meter.", 12, AMBER, weight=600)
    y = 1004
    s.text(20, y, "What each point is", 14, weight=700)
    rows(s, y + 22, [("Point", "On the board", "Net", "Use"),
                     ("TP5", "G", "GND", "Black lead of the meter for all measurements"),
                     ("TP4", "V", "+3V3", "VDD: about 1.8 V blank, 3.3 V after the first start of the firmware"),
                     ("TP6, TP7", "+ (TP6)", "VBAT, GND", "TP6 battery plus, TP7 battery minus. First load: 3.7 V supply, 100 mA limit"),
                     ("TP1, TP2, TP3", "D, C, R", "SWDIO, SWDCLK, NRESET", "Programming probe, with TP4 as reference voltage and TP5 as ground"),
                     ("F1, both pads", "", "VBUS, VBUS_F", "USB supply before and after the fuse: about 5 V")], (26, 130, 220, 400), 21)
    s.text(20, y + 22 + 6 * 21 + 6, "Before the first power-up: no short between TP4 and TP5, TP6 and TP7, or F1 and TP5. Connect no battery yet.", 13, RED, weight=600)
    s.text(20, y + 22 + 6 * 21 + 26, "Connector J2: pad 1 is battery plus, pad 2 is minus. Battery makers do not agree on wire order: check with a meter.", 13, SOFT)
    s.save(K78 / "docs/images/test-points.svg")


if __name__ == "__main__":
    keymap_78()
    keymap_command()
    points_command()
    points_78()
