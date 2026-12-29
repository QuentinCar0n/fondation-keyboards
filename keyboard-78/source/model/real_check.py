"""Real KiCad board (all part bodies) against the case, caps and wires."""
import json,sys,cadquery as cq
from pathlib import Path
R=Path(__file__).resolve().parent; sys.path.insert(0,str(R)); import parts as m
S=cq.importers.importStep(str(R/"board_real.step")).translate((0,0,-1.0)).solids().vals()
def bb(q): b=q.BoundingBox(); return b
def is_sw(q):
    b=bb(q);x,y=(b.xmin+b.xmax)/2,-(b.ymin+b.ymax)/2
    return b.xlen<14 and any(abs(x-k["cx"])<7.4 and abs(y-k["cy"])<7.1 for k in m.K)
el=[q for q in S if not is_sw(q)]
out={"solids":len(S),"not under a key":len(el),"hits":[]}
case={"tray":m.tray(),"frame":m.frame(),"cover":m.cover(),"knob":m.knob()}
for n,c in case.items():
    c=c.val(); cb=bb(c)
    for q in el:
        b=bb(q)
        if b.xmax<cb.xmin or b.zmin>cb.zmax or b.zmax<cb.zmin or b.ymax<cb.ymin: continue
        v=c.intersect(q).Volume()
        if v>.01: out["hits"].append((n,round(v,3),[round(t,2) for t in(b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax)]))
def under(q):                                   # tall parts under caps, outside the switch body
    b=bb(q); return b
out["tallest under a cap besides the switch, mm"]=round(max(bb(q).zmax for q in S if bb(q).xmax<276 and bb(q).xlen<2.5 and bb(q).ylen<1.2 and bb(q).zmin>-.1),2)
b=m.electronics()["battery"].val()
out["battery hits"]=[round(b.intersect(q).Volume(),3) for q in el if b.intersect(q).Volume()>.01]
print(json.dumps(out,indent=1)); (R/"real_check.json").write_text(json.dumps(out,indent=1))
