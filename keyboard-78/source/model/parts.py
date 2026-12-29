"""Every solid of the 78-key keyboard, mm. CAD axes: X right, Y = -y of layout.json (towards the back), Z up, z=0 = PCB top."""
import json, math, functools
from pathlib import Path
import cadquery as cq
R=Path(__file__).resolve().parent.parent
L=json.load(open(R/"layout.json")); I=json.load(open(R/"caps/interface.json")); H=json.load(open(R/"pcb/heights.json"))
K=L["keys"]; KEY={k["id"]:k for k in K}; C=L["case"]; P=L["pcb"]; B=H["battery"]
DX,DY=L["dial"]["cx"],-L["dial"]["cy"]
FLOOR_B,FLOOR_T=-3.0,-1.8          # tray floor
WALL=3.0; STRIP=4.6; ROOF=3.6      # frame top, strip top, underside of the strip roof
XS,YS=276.1,-94.9                  # inner corner of the strip cover
CLR=0.3                            # case to board
SCREWS_F=[(6,3.15),(75,3.15),(145,3.15),(215,3.15),(268,3.15),(-3.15,-22),(-3.15,-62),(-3.15,-100),(6,-117.45),(80,-117.45),(150,-117.45),(220,-117.45),(289,-117.45),(298.45,-104)]
SCREWS_C=[(278.3,3.15),(298.45,-8),(298.45,-50),(298.45,-90)]
def box(x0,x1,y0,y1,z0,z1): return cq.Workplane("XY",origin=(x0,y0,z0)).box(x1-x0,y1-y0,z1-z0,centered=False)
def cyl(x,y,r,z0,z1): return cq.Workplane("XY",origin=(x,y,z0)).circle(r).extrude(z1-z0)
def rr(x0,x1,y0,y1,r,z0,z1): return box(x0,x1,y0,y1,z0,z1).edges("|Z").fillet(r)
def outer(z0,z1): return rr(C["x0"],C["x1"],-C["y1"],-C["y0"],C["corner_r"],z0,z1)
def board_shape(g,z0,z1):
    """Board outline grown by g, battery notch excluded, USB tab included."""
    t=P["usb_tab"]
    s=rr(P["x0"]-g,P["x1"]+g,-P["y1"]-g,-P["y0"]+g,P["corner_r"]+g,z0,z1)
    return s.union(box(t["x0"]-g,t["x1"]+g,-2,-t["y0"]+g,z0,z1))
# ---------- case
def tray():
    s=outer(FLOOR_B,0.0).faces("<Z").edges().chamfer(0.5)
    s=s.cut(board_shape(CLR,-1.0,0.1))                          # seat of the board
    s=s.cut(rr(P["x0"]+1.6,P["x1"]-1.6,-P["y1"]+1.6,-P["y0"]-1.6,2,FLOOR_T,-0.9))
    ribs=[]
    for r in range(1,6): ribs.append(box(0,XS if r<5 else P["x1"]-1,-r*19.05-.6,-r*19.05+.6,FLOOR_T-.1,-1.0))
    keep=[(h["x"],-h["y"]) for h in I["holes"]]
    for i in range(1,8):
        x=i*38.1-9.5
        for r in range(6):
            y=-(r+.5)*19.05
            if all(abs(x-a)>2.2 or abs(y-b)>9 for a,b in keep): ribs.append(box(x-.6,x+.6,y-9.5,y+9.5,FLOOR_T-.1,-1.0))
    ribs.append(box(XS-.6,XS+.6,-28,-1,FLOOR_T-.1,-1.0)); ribs.append(box(XS-.6,XS+.6,-94,-73,FLOOR_T-.1,-1.0))
    ribs.append(cyl(DX,DY,5,FLOOR_T-.1,-1.0))
    for b in ribs: s=s.union(b)
    s=s.cut(box(B["x0"]-.5,P["x1"]+CLR,-B["y1"]-.7,-B["y0"]+.7,FLOOR_T,0.1))    # battery well
    for x,y in SCREWS_F+SCREWS_C:
        s=s.cut(cyl(x,y,1.1,FLOOR_B-1,1)).cut(cq.Workplane("XY",origin=(x,y,FLOOR_B)).circle(1.95).workplane(offset=1.1).circle(1.1).loft())
    for x,y in FEET: s=s.cut(cyl(x,y,4.1,FLOOR_B-.1,FLOOR_B+.5))
    return s
FEET=[(14,-10),(142,-10),(262,-14),(78,-57),(142,-57),(205,-57),(14,-104),(142,-104),(281,-104)]
def opening(z0,z1,g=0.475):
    """Hole of the frame around the key field: main block plus the Right key."""
    a=rr(.775-g,XS+3,-114.3+.775-g,-.775+g,1.6,z0,z1)
    b=rr(200,295.3-.775+g,-114.3+.775-g,-95.25-.775+g,1.6,z0,z1)
    return a.union(b)
def frame():
    s=outer(0.02,WALL).faces(">Z").edges().fillet(0.9)
    s=s.cut(opening(-1,5))
    s=s.cut(box(XS-.15,320,YS-.15,30,-1,10))                    # room for the strip cover
    for x,y in SCREWS_F: s=s.cut(cyl(x,y,.85,-1,2.4))
    return s
def cover():
    s=outer(0.02,STRIP).intersect(box(XS,320,YS,30,-1,10))
    s=s.faces(">Z").edges().fillet(0.8)
    s=s.cut(rr(XS+.9,P["x1"]+CLR,YS+.9,.8,1.2,-1,ROOF))          # cavity
    u=H["usb_c"]; s=s.cut(box(u["cx"]-4.75,u["cx"]+4.75,.5,8,-1,3.5))
    s=s.cut(box(XS+.45,XS+2,-26.2,-21.2,-1,1.3))                 # relief for three small parts of the real board
    s=s.cut(box(P["x1"]-1,320,-81.6,-75.2,-1,2.6)).cut(box(C["x1"]-1.8,320,-83.0,-73.8,-1,3.0))   # power switch: slot with a wider mouth
    s=s.union(cyl(DX,DY,7.0,STRIP-.1,6.3)).union(cyl(DX,DY,4.8,3.0,ROOF+.1))
    ring=cq.Workplane("XY",origin=(DX,DY,5.0)).circle(7.5).circle(6.7).extrude(.6); s=s.cut(ring)       # snap groove
    s=s.cut(cyl(DX,DY,3.9,3.7,8))                                # pocket of the magnet stem, floor 0.7
    for x,y in SCREWS_C: s=s.cut(cyl(x,y,.85,-1,2.6))
    return s
def knob():
    s=cyl(DX,DY,8.4,4.9,10.4).faces(">Z").edges().fillet(1.2)
    s=s.cut(cyl(DX,DY,7.2,4.8,6.7))
    s=s.union(cyl(DX,DY,3.6,4.0,6.8)).cut(cyl(DX,DY,3.03,3.9,6.5))
    for a in range(0,360,12):
        t=math.radians(a); s=s.cut(cyl(DX+8.55*math.cos(t),DY+8.55*math.sin(t),.35,5.6,8.8))
    for a in range(0,360,120):                                   # three snap beads, into the groove of the cover
        s=s.union(box(6.85,7.5,-1,1,5.1,5.5).rotate((0,0,0),(0,0,1),a+6).translate((DX,DY,0)))
    return s.cut(cyl(DX,DY+5.4,.7,10.1,11))                      # position dot
def magnet(): return cyl(DX,DY,3.0,4.0,6.5)
def foot(x,y): return cyl(x,y,4.0,FLOOR_B-1.3,FLOOR_B+.45).faces("<Z").edges().fillet(.4)
def screw(x,y): return cyl(x,y,1.0,FLOOR_B+.9,1.9).union(cq.Workplane("XY",origin=(x,y,FLOOR_B+.05)).circle(1.85).workplane(offset=1.05).circle(1.0).loft())
# split print: tray cut at one x, frame at another, so the seams never line up
def halves(s,x): return s.intersect(box(-50,x-.05,-200,50,-20,30)), s.intersect(box(x+.05,400,-200,50,-20,30))
# ---------- keycaps, centred on the switch, z in the assembled rest position
TOP,SK,RI=4.3,1.95,3.55
@functools.lru_cache(None)
def cap(w_u,homing=False):
    w=w_u*19.05-1.55; d=17.5
    s=rr(-w/2,w/2,-d/2,d/2,2.2,SK,TOP).faces(">Z").edges().fillet(.5)
    s=s.cut(rr(-w/2+.75,w/2-.75,-d/2+.75,d/2-.75,1.45,SK-1,RI))
    for sx in(-1,1):
        for sy in(-1,1):
            x0,x1=sorted((sx*5.0,sx*6.95)); f=lambda a,b:sorted((sy*a,sy*b))
            y=f(6.575,6.975); s=s.union(box(x0,x1,*y,2.05,RI+.1))                                  # hook
            y=f(6.375,6.6); s=s.union(box(x0,x1,*y,2.05,2.45))                                     # lip under the wing ear
            y=f(2.75,3.25); s=s.union(box(x0,x1,*y,RI-.517,RI+.1))                                 # seat rib
            x0,x1=sorted((sx*6.9,sx*min(8.1,w/2-.5))); s=s.union(box(x0,x1,*y,RI-.7,RI+.1))        # stop
    for wr in WIRES.get(w_u,[]):
        a,side=wr
        for x in [v for v in CLIPS[w_u] if abs(v)<a-1]:
            for sx in(-1,1):
                y=side*7.5
                c=box(sx*x-.8,sx*x+.8,*sorted((side*6.62,side*8.1)),2.35,RI+.1).cut(cq.Workplane("YZ",origin=(sx*x-1,y,3.13)).circle(.44).extrude(2)).cut(box(sx*x-1,sx*x+1,y-.33,y+.33,2,3.13))
                s=s.union(c)
    if w_u==6:                                                   # stiffening ribs, clear of the switch and the fallback switches
        for x0,x1 in((8.6,34.8),):
            for sx in(-1,1):
                a,b=sorted((sx*x0,sx*x1))
                for y in(-4,0,4): s=s.union(box(a,b,y-.4,y+.4,3.1,RI+.1))
    if homing: s=s.union(box(-2.2,2.2,-6.3,-5.7,TOP-.05,TOP+.35))
    return s
WIRES={1.5:[(10.2,-1)],1.75:[(12.4,-1)],2.25:[(17.0,-1)],6:[(53.2,-1),(53.2,1)]}
CLIPS={1.5:[8.4],1.75:[8.6],2.25:[8.8,14.5],6:[9.5,22,36,50]}
def wire(a,side,dz=0.):
    """Anti-tilt wire: bar in the cap, arms down to the staples."""
    zb=3.13+dz; ye=side*.75; yb=side*7.5; ys=side*1.5; zs=.5
    zt=zs-(zb-zs)*(abs(ys-ye)/abs(yb-ys))
    p=[(-a,ye,zt),(-a,yb,zb),(a,yb,zb),(a,ye,zt)]; s=None
    for u,v in zip(p,p[1:]):
        d=cq.Vector(*v)-cq.Vector(*u); c=cq.Solid.makeCylinder(.4,d.Length,cq.Vector(*u),d); s=cq.Workplane(obj=c) if s is None else s.union(cq.Workplane(obj=c))
    for q in p[1:3]: s=s.union(cq.Workplane("XY").sphere(.4).translate(q))
    return s
def staple(): return box(-1.75,1.75,-.25,.25,.95,1.45).union(box(-1.75,-1.25,-.25,.25,-1.6,1.4)).union(box(1.25,1.75,-.25,.25,-1.6,1.4))
# ---------- switch: our own simplified envelope of the PG1316S, from its datasheet
def switch():
    b=box(-6.75,6.75,-6.1,6.1,0,.3).cut(box(-4.6,4.6,-4.8,4.8,-1,1)).union(box(-4.4,4.4,-4.6,4.6,.05,1.45))
    for s in(-1,1):
        wing=cq.Workplane("XZ").polyline([(s*2.2,1.45),(s*2.5,1.75),(s*6.2,3.4),(s*6.65,2.9),(s*6.45,2.8),(s*6.1,3.1)]).close().extrude(12.2).translate((0,6.1,0))
        ears=box(*sorted((s*5.4,s*6.3)),-6.5,6.5,3.05,3.35)
        b=b.union(wing).union(ears)
    return b
def pcb():
    s=board_shape(0,-1.0,0); n=P["battery_notch"]
    s=s.cut(box(n["x0"],310,-n["y1"],-n["y0"],-2,1))
    pts=[(h["x"],-h["y"]) for h in I["holes"] if h["type"]=="plated"]
    s=s.cut(cq.Workplane("XY",origin=(0,0,-2)).pushPoints(pts).circle(.4).extrude(4))
    for h in I["holes"]:
        if h["type"]!="plated": s=s.cut(box(h["x"]-h["size_x"]/2,h["x"]+h["size_x"]/2,-h["y"]-h["size_y"]/2,-h["y"]+h["size_y"]/2,-2,1))
    return s
def electronics():
    m=H["module"]; u=H["usb_c"]
    return dict(module=box(m["cx"]-7.75,m["cx"]+7.75,-m["cy"]-5.25,-m["cy"]+5.25,.02,2.2),
      usb=box(u["cx"]-4.47,u["cx"]+4.47,-2.0,5.4,.02,3.26).edges("|Y").fillet(1.2).cut(box(u["cx"]-4.1,u["cx"]+4.1,0,6,.4,2.9)),
      sensor=box(DX-2.45,DX+2.45,DY-1.95,DY+1.95,.1,1.75),
      battery=rr(B["x0"],B["x1"],-B["y1"],-B["y0"],1.5,B["z0"],B["z1"]))
LEG={"Esc":"esc","Delete":"delete","Tab":"tab","Caps":"caps","Enter":"return","LShift":"shift","RShift":"shift","Fn":"fn","LCtrl":"control","LOpt":"option","ROpt":"option","LCmd":"command","RCmd":"command","Space":"","Fondation":"F","Up":"↑","Down":"↓","Left":"←","Right":"→"}
SH=dict(zip("`1234567890-=[]\\;',./",'~!@#$%^&*()_+{}|:"<>?'))
