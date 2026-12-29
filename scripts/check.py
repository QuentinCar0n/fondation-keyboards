#!/usr/bin/env python3
"""Repository checks. Python 3.9 or later, standard library only.

    python3 scripts/check.py            all local checks
    python3 scripts/check.py --web      also open every web link (slow, some shops refuse robots)
"""
import csv, json, re, struct, subprocess, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
errors, notes = [], []


def tracked():
    out = subprocess.run(["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
                         cwd=ROOT, capture_output=True, text=True, check=True).stdout
    return [ROOT / p for p in out.split("\0") if p and (ROOT / p).is_file()]


FILES = tracked()
rel = lambda p: p.relative_to(ROOT).as_posix()


# --- Links ---------------------------------------------------------------
def slug(title):
    title = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", title).replace("`", "")
    return re.sub(r"[^\w\- ]", "", title.strip().lower()).replace(" ", "-")


def body(p):
    return re.sub(r"^(```|~~~).*?^\1", "", p.read_text("utf-8"), flags=re.S | re.M)


def anchors(p):
    seen, out = Counter(), set()
    for t in re.findall(r"^#{1,6}\s+(.+?)\s*#*$", body(p), flags=re.M):
        s = slug(t)
        out.add(s if not seen[s] else f"{s}-{seen[s]}")
        seen[s] += 1
    return out | set(re.findall(r'<a (?:id|name)="([^"]+)"', p.read_text("utf-8")))


def links():
    web, n = set(), 0
    for p in (f for f in FILES if f.suffix == ".md"):
        text = re.sub(r"`[^`\n]*`", "", body(p))
        found = re.findall(r"\]\(<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\)", text)
        found += re.findall(r'(?:src|href)="([^"]+)"', text)
        web |= set(re.findall(r"https?://[^\s)<>\"|\]]+", text))
        for u in found:
            if re.match(r"[a-z]+:", u):
                continue
            n += 1
            path, _, frag = u.partition("#")
            path = path.replace("%20", " ")
            target = p if not path else (ROOT / path[1:] if path[0] == "/" else p.parent / path)
            if not target.exists():
                errors.append(f"{rel(p)}: broken link {u}")
            elif ROOT not in [target.resolve(), *target.resolve().parents]:
                errors.append(f"{rel(p)}: link leaves the repository: {u}")
            elif frag and target.suffix == ".md" and frag not in anchors(target):
                errors.append(f"{rel(p)}: missing heading {u}")
    for p in (f for f in FILES if f.name == "bom.csv"):
        web |= set(re.findall(r"https?://[^\s,;\"]+", p.read_text("utf-8")))
    notes.append(f"links: {n} local links read")
    return web


# --- Parts list against board ---------------------------------------------
def footprints(board):
    """Reference -> (value, attributes) of every footprint, from the KiCad file."""
    out = {}
    for block in re.split(r"\n\t\(footprint ", board.read_text("utf-8"))[1:]:
        ref = re.search(r'\(property "Reference" "([^"]*)"', block)
        val = re.search(r'\(property "Value" "([^"]*)"', block)
        attr = re.search(r"\n\t\t\(attr ([^)]*)\)", block)
        if ref:
            out[ref[1]] = (val[1] if val else "", attr[1].split() if attr else [])
    return out


def parts(name, board, bom):
    fitted = {r for r, (_, a) in footprints(ROOT / board).items()
              if not {"dnp", "exclude_from_bom", "board_only"} & set(a)}
    listed = []
    with open(ROOT / bom, encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            refs = [r.strip() for r in row["Designator"].split(",")]
            if len(refs) != int(row["Qty"]):
                errors.append(f"{bom}: quantity {row['Qty']} but {len(refs)} references: {refs[:3]}")
            listed += refs
    for r, c in Counter(listed).items():
        if c > 1:
            errors.append(f"{bom}: {r} is listed {c} times")
    if fitted - set(listed):
        errors.append(f"{name}: on the board but not in {bom}: {sorted(fitted - set(listed))}")
    if set(listed) - fitted:
        errors.append(f"{name}: in {bom} but not on the board: {sorted(set(listed) - fitted)}")
    notes.append(f"parts: {name}, {len(listed)} fitted parts compared")


# --- Print files -----------------------------------------------------------
def meshes():
    n = 0
    for p in (f for f in FILES if f.suffix == ".stl" and "print" in f.parts):
        d = p.read_bytes()
        count = struct.unpack_from("<I", d, 80)[0] if len(d) > 84 else 0
        if count and len(d) == 84 + 50 * count:
            tris = [[d[84 + 50 * i + 12 + 12 * k:84 + 50 * i + 24 + 12 * k] for k in range(3)] for i in range(count)]
        else:
            v = [tuple(m) for m in re.findall(rb"vertex\s+(\S+)\s+(\S+)\s+(\S+)", d)]
            tris = [v[i:i + 3] for i in range(0, len(v), 3)]
        edges = Counter()
        for a, b, c in tris:
            if a == b or b == c or a == c:
                continue
            for e in ((a, b), (b, c), (c, a)):
                edges[e] += 1
        bad = sum(1 for (a, b), k in edges.items() if edges.get((b, a), 0) != k)
        if not tris or bad:
            errors.append(f"{rel(p)}: mesh is not closed ({bad} open edges)")
        n += 1
    notes.append(f"meshes: {n} print files read")


# --- Text hygiene ------------------------------------------------------------
PRIVATE = [
    (r"/Users/[A-Za-z]|/home/[a-z]|C:\\Users\\|/var/folders", "local folder path"),
    (r"gh[pousr]_[A-Za-z0-9]{20}|github_pat_|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY|xox[bap]-", "secret"),
    (r"[\w.+-]+@(gmail|icloud|outlook|hotmail|yahoo|me|live|proton)\.[a-z]+", "personal email"),
]


def hygiene():
    for p in FILES:
        if p == Path(__file__).resolve():
            continue
        data = p.read_bytes()
        text = data.decode("latin-1")
        for rx, what in PRIVATE:
            if re.search(rx, text):
                errors.append(f"{rel(p)}: {what}")
        if p.suffix == ".md" and "\u2014" in data.decode("utf-8"):
            errors.append(f"{rel(p)}: em dash")
        if len(data) > 25_000_000:
            errors.append(f"{rel(p)}: larger than 25 MB, use a release")


def status():
    for p in ("README.md", "command-keyboard/README.md", "keyboard-78/README.md"):
        if not re.search(r"never (been )?built|no unit .{0,40}been built", (ROOT / p).read_text("utf-8"), re.I):
            errors.append(f"{p}: the status line that says that nothing was built is missing")


def web_links(urls):
    import concurrent.futures as cf, urllib.error, urllib.request

    def get(u):
        try:
            rq = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (link check)"})
            return u, urllib.request.urlopen(rq, timeout=20).status
        except urllib.error.HTTPError as e:
            return u, e.code
        except Exception as e:  # noqa: BLE001
            return u, type(e).__name__

    with cf.ThreadPoolExecutor(16) as pool:
        for u, s in pool.map(get, sorted(urls)):
            if s in (404, 410):
                errors.append(f"dead web link: {u}")
            elif s != 200:
                notes.append(f"web: {s} {u}")


web = links()
parts("command-keyboard", "command-keyboard/pcb/clavier.kicad_pcb", "command-keyboard/factory/bom-assembly.csv")
parts("keyboard-78", "keyboard-78/pcb/fondation78.kicad_pcb", "keyboard-78/factory/bom-assembly.csv")
meshes()
hygiene()
status()
if "--web" in sys.argv:
    web_links({u.rstrip(".,;:") for u in web})
print("\n".join(notes))
print("\n".join("ERROR " + e for e in errors) or "All checks passed.")
sys.exit(bool(errors))
