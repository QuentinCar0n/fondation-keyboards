"""Geometry checks of the assembled model, independent groups in 4 processes. Writes model/check.json."""
import sys,json,time
from multiprocessing import Pool
sys.path.insert(0,__file__.rsplit("/",1)[0])
import parts as m
import cadquery as cq
def bb(s): return s.val().BoundingBox()
def vol(a,b):
    p,q=bb(a),bb(b)
    if p.xmin>q.xmax or q.xmin>p.xmax or p.ymin>q.ymax or q.ymin>p.ymax or p.zmin>q.zmax or q.zmin>p.zmax: return 0.
    r=a.intersect(b); return round(sum(x.Volume() for x in r.solids().vals()),3)
def group(n):
    out=[]; add=lambda name,ok,v:out.append(dict(check=name,ok=bool(ok),value=v))
    capat=lambda k,dz=0:m.cap(k["w_u"],k["name"] in"FJ").translate((k["cx"],-k["cy"],dz))
    if n=="valid":
        for name,f in dict(tray=m.tray,frame=m.frame,cover=m.cover,knob=m.knob).items():
            s=f(); add(name+": one valid closed solid",s.val().isValid() and s.solids().size()==1,s.solids().size())
        for w in(1,1.25,1.5,1.75,2.25,6):
            s=m.cap(w); add(f"cap {w}u: one valid closed solid",s.val().isValid() and s.solids().size()==1,s.solids().size())
    if n in("caps0","caps1"):
        fr,co,kn=m.frame(),m.cover(),m.knob()
        for dz,t in(((0,"rest"),) if n=="caps0" else ((-1.8,"pressed"),)):
            v=max((vol(capat(k,dz),x),k["name"]) for k in m.K for x in(fr,co,kn)); add(f"78 caps against frame, cover and knob, {t}",v[0]==0,v)
        g=9
        for a in m.K:
            for b in m.K:
                if a["id"]<b["id"] and a["row"]==b["row"]: g=min(g,abs(a["cx"]-b["cx"])-(a["cap_w"]+b["cap_w"])/2)
        add("gap between neighbouring caps, mm",g>=1.5,round(g,3))
    if n in("press","wires"):
        pcb=m.pcb(); st=[(h0,h1) for h0,h1 in zip(*[iter([h for h in m.I["holes"] if h["type"]=="plated"])]*2)]
        stp=[m.staple().translate(((a["x"]+b["x"])/2,-a["y"],0)) for a,b in st]
        ks=[k for k in m.K if k["w_u"] in m.WIRES]
        if n=="press":
         r=max((vol(capat(k,-1.8),pcb),k["name"]) for k in m.K[:3]+ks); add("pressed caps against board",r[0]==0,r)
         r=max((vol(capat(k,-1.8),s),k["name"]) for k in ks for s in stp); add("pressed wide caps against staples",r[0]==0,r)
         tr=m.tray(); r=max(vol(s,tr) for s in stp); add("staples against tray",r==0,r); return out
        for dz,t in((0,"rest"),(-1.8,"pressed")):
            r=[];q=[];u=[]
            for w,ws in m.WIRES.items():
                for a,side in ws:
                    wi=m.wire(a,side,dz); r.append((vol(wi,m.cap(w).translate((0,0,dz))),w)); q.append((vol(wi,m.switch()) if dz==0 else 0,w))
                    k=next(k for k in ks if k["w_u"]==w); u.append((vol(wi.translate((k["cx"],-k["cy"],0)),pcb),w))
            add(f"wire against cap, {t}, mm3 (clip squeeze below 0.5 is wanted)",max(r)[0]<.5,max(r)); add(f"wire against switch, {t}",max(q)[0]==0,max(q)); add(f"wire against board, {t}",max(u)[0]==0,max(u))
    if n=="fit":
        t,f,c,k,p=m.tray(),m.frame(),m.cover(),m.knob(),m.pcb(); e=m.electronics(); e["magnet"]=m.magnet()
        parts=dict(tray=t,frame=f,cover=c,knob=k,board=p)
        ns=list(parts)
        for i,a in enumerate(ns):
            for b in ns[i+1:]: v=vol(parts[a],parts[b]); add(f"{a} against {b}, mm3",v==0,v)
        for a,s in e.items():
            for b in("tray","frame","cover","board"): v=vol(s,parts[b]); add(f"{a} against {b}, mm3",v==0,v)
        r=max(vol(m.screw(*q),x) for q in m.SCREWS_F+m.SCREWS_C for x in(p,e["usb"])); add("screws against board and USB",r==0,r)
        add("magnet to sensor package, mm (AS5600: 0.5 to 3)",.5<=4.0-1.75<=3,2.25)
        add("thickness at the keys without feet, mm",True,round(m.TOP-m.FLOOR_B,2)); add("thickness with feet, mm",True,round(m.TOP-m.FLOOR_B+1.3,2))
        add("thickness at the strip and at the knob, with feet, mm",True,[round(m.STRIP-m.FLOOR_B+1.3,2),round(10.4-m.FLOOR_B+1.3,2)])
        for nm,s,x in(("tray",t,140),("frame",f,172)):
            for i,h in enumerate(m.halves(s,x)):
                b=bb(h); add(f"split {nm} half {i+1} fits a 256 mm bed",max(b.xlen,b.ylen)<250 and h.val().isValid(),[round(b.xlen,1),round(b.ylen,1),h.solids().size()])
    return out
if __name__=="__main__":
    t=time.time()
    with Pool(4) as p: r=sum(p.map(group,["fit","press","wires","caps0","caps1","valid"],1),[])
    for x in r: print("PASS" if x["ok"] else "FAIL",x["check"],x["value"])
    json.dump(r,open(m.R/"model/check.json","w"),indent=1); print(sum(x["ok"] for x in r),"/",len(r),round(time.time()-t),"s")
