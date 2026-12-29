"""Exports: STL and STEP per printed part, assembled STEP, assembled GLB. Usage: build.py [parts|caps|step|glb]"""
import sys,json
sys.path.insert(0,__file__.rsplit("/",1)[0])
import parts as m, cadquery as cq
from cadquery import exporters as X
R=m.R; what=sys.argv[1]
hexc=lambda h:cq.Color(*[(int(h[i:i+2],16)/255)**2.2 for i in(0,2,4)],1)
COL=dict(case="131C30",cover="1C2A47",frost="DCE8F1",mod="9FB6CC",accent="5FB4E8",ink="16233B",board="0B1F4B",steel="B9BDC2",black="15171B",battery="A8ADB5",rubber="0E0F12",knob="DCE8F1")
def save(s,p,step=True):
    X.export(s,str(p)+".stl",tolerance=.02,angularTolerance=.15)
    if step: X.export(s,str(p)+".step")
MOD={"Esc","Delete","Tab","Caps","Enter","LShift","RShift","Fn","LCtrl","LOpt","ROpt","LCmd","RCmd","Up","Down","Left","Right"}|{f"F{i}" for i in range(1,13)}
role=lambda k:"accent" if k["name"]=="Fondation" else "mod" if k["name"] in MOD else "frost"
def legend(k):
    n=k["name"]; t=m.LEG.get(n,n)
    if not t: return None
    f=str(R/"fonts/Archivo-SemiBold.ttf"); z=m.TOP-.005; w=k["cap_w"]/2; T=lambda s,size,x,y,h="left":cq.Workplane("XY",origin=(x,y,z)).text(s,size,.03,fontPath=f,halign=h,valign="center",combine=False)
    if n in m.SH: return T(n,4.0,-w+2.3,-3.6).union(T(m.SH[n],3.4,-w+2.3,3.6))
    if len(t)==1: return T(t,5.0,0,1.2 if n in"FJ" else 0,"center")
    if n[0]=="F" and n[1:].isdigit(): return T(t,3.3,0,0,"center")
    return T(t,2.9,-w+2.0,-4.6)
if what=="parts":
    t,f=m.tray(),m.frame()
    for n,s in dict(tray=t,frame=f,strip_cover=m.cover(),knob=m.knob()).items(): save(s,R/f"case/out/DRAFT_{n}")
    for n,s,x in(("tray",t,140),("frame",f,172)):
        i=0
        for h in m.halves(s,x):
            for q in h.solids().vals(): i+=1; save(cq.Workplane(obj=q),R/f"case/out/DRAFT_split_{n}_{i}",False)
elif what=="caps":
    for w in(1,1.25,1.5,1.75,2.25,6): save(m.cap(w),R/f"caps/out/DRAFT_cap_{w}u")
    save(m.cap(1,True),R/"caps/out/DRAFT_cap_1u_homing")
    from collections import Counter; c=Counter((k["w_u"],k["name"] in "FJ") for k in m.K); json.dump({f"{a}u{' homing' if b else ''}":n for (a,b),n in c.items()},open(R/"caps/out/quantities.json","w"),indent=1); print(c)
else:
    glb=what=="glb"; A=cq.Assembly(name="keyboard_78"); col={k:hexc(v) for k,v in COL.items()}
    G={g:cq.Assembly(name=g) for g in("Case","Board","Switches","Keys")}
    for n,s,c in(("tray",m.tray(),"case"),("frame",m.frame(),"case"),("strip_cover",m.cover(),"cover"),("knob",m.knob(),"knob")): G["Case"].add(s,name=n,color=col[c])
    ft=m.foot(0,0); sc=m.screw(0,0)
    for i,(x,y) in enumerate(m.FEET): G["Case"].add(ft,name=f"foot_{i}",loc=cq.Location((x,y,0)),color=col["rubber"])
    for i,(x,y) in enumerate(m.SCREWS_F+m.SCREWS_C): G["Case"].add(sc,name=f"screw_{i}",loc=cq.Location((x,y,0)),color=col["steel"])
    real=R/"model/board_real.step"; e=m.electronics(); G["Board"].add(e["battery"],name="battery",color=col["battery"]);
    for i,q in enumerate(cq.importers.importStep(str(real)).translate((0,0,-1.0)).solids().vals()):    # KiCad board; its switch bodies are left out, ours are drawn
        b=q.BoundingBox(); x,y=(b.xmin+b.xmax)/2,-(b.ymin+b.ymax)/2
        if b.xlen>200: G["Board"].add(q,name="pcb",color=col["board"]); continue
        if any(abs(x-k["cx"])<7.4 and abs(y-k["cy"])<7.1 for k in m.K) and not(b.xlen<2 and b.ylen<1.2): continue
        G["Board"].add(q,name=f"part_{i}",color=col["steel" if (b.xlen>10 and b.zmin>.5) or (y<2.5 and 281<x<291) else "black"])
    G["Board"].add(m.magnet(),name="magnet",color=col["steel"])
    sw=m.switch(); stl=m.staple()
    pl=[h for h in m.I["holes"] if h["type"]=="plated"]
    for i in range(0,len(pl),2): G["Switches"].add(stl,name=f"staple_{i//2}",loc=cq.Location(((pl[i]["x"]+pl[i+1]["x"])/2,-pl[i]["y"],0)),color=col["steel"])
    for k in m.K:
        at=cq.Location((k["cx"],-k["cy"],0)); G["Switches"].add(sw,name="sw_"+k["id"],loc=at,color=col["steel"])
        for j,(a,side) in enumerate(m.WIRES.get(k["w_u"],[])): G["Switches"].add(m.wire(a,side),name=f"wire_{k['id']}_{j}",loc=at,color=col["steel"])
        G["Keys"].add(m.cap(k["w_u"],k["name"] in "FJ"),name="cap_"+k["id"],loc=at,color=col[role(k)])
        if glb:
            l=legend(k)
            if l is not None: G["Keys"].add(l,name="legend_"+k["id"],loc=at,color=col["ink"])
    for g in G.values(): A.add(g)
    if glb: import merge; merge.write(A,R/"model/keyboard78.glb")
    else: A.export(str(R/"model/keyboard78.step"))
