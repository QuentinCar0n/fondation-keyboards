"""Writes interface.json. Shared coordinates of layout.json: mm, x right, y down (towards user), z=0 PCB top."""
import json, os
H=os.path.dirname(os.path.abspath(__file__))
L=json.load(open(H+"/../layout.json")); r=lambda v:round(v,3)
# half span of the wire arms per key width. Must stay outside the switch pads (7.35) and inside the cap wall.
ARM={1.5:10.2,1.75:12.4,2.25:17.0,6:53.2}
BAR_Y=7.5; STAPLE_Y=1.5; HALF_PITCH=1.5
sw=[];wires=[];holes=[];keep=[]
for k in L["keys"]:
    cx,cy,w=k["cx"],k["cy"],k["w_u"]
    sw.append(dict(ref=k["id"],key=k["id"],name=k["name"],x=cx,y=cy,rot_allowed_deg=[0,180],populate=True,role="main"))
    if w==6:
        for s,t in((-1,"L"),(1,"R")):
            sw.append(dict(ref=k["id"]+t,key=k["id"],name=k["name"]+" fallback "+t,x=r(cx+s*43),y=cy,rot_allowed_deg=[0,180],populate=False,
              role="fallback, in parallel with "+k["id"]+" (same row, column and diode). Fit these two INSTEAD of the main switch and the wires"))
    if w not in ARM: continue
    a=ARM[w]
    for side in((1,-1) if w==6 else (1,)):
        wid=k["id"]+("_front" if side>0 else "_rear")
        wires.append(dict(id=wid,key=k["id"],wire_d=0.8,bar_y=r(cy+side*BAR_Y),arm_x=[r(cx-a),r(cx+a)],arm_end_y=r(cy+side*0.75),staple_y=r(cy+side*STAPLE_Y)))
        for s in(-1,1):
            ax=cx+s*a
            for h in(-1,1):
                holes.append(dict(id=f"{wid}_{'L' if s<0 else 'R'}{'ab'[h>0]}",type="plated",x=r(ax+h*HALF_PITCH),y=r(cy+side*STAPLE_Y),drill=0.8,pad=1.2,net="none or GND"))
            holes.append(dict(id=f"{wid}_{'L' if s<0 else 'R'}_slot",type="NPTH slot",x=r(ax),y=r(cy+side*0.7),size_x=1.1,size_y=1.6,why="the arm tip dips below the PCB surface at rest"))
            y0,y1=sorted((cy-side*0.2,cy+side*8.0))
            keep.append(dict(id=wid+("_armL" if s<0 else "_armR"),x0=r(ax-2.15),x1=r(ax+2.15),y0=r(y0),y1=r(y1),rule="no top parts; tracks under mask allowed outside the holes"))
        y0,y1=sorted((cy+side*7.0,cy+side*8.0))
        keep.append(dict(id=wid+"_bar",x0=r(cx-a-.6),x1=r(cx+a+.6),y0=r(y0),y1=r(y1),rule="no top parts, no vias with solder bumps; tracks under mask allowed"))
d=dict(units="mm",status="DRAFT, calculated, not built, not tested",coordinates="same as ../layout.json: x right, y down towards user, z=0 PCB top",
 principle="One PG1316S per key. Keys of 1.5u and more also have a 0.8 mm spring steel anti-tilt wire: bar clipped in the cap, two bent arms, each tip held under a wire staple soldered in the PCB. Kailh's own 1.5u, 2u and space cap drawings show clips for round wire of the same kind. 1.25u has none.",
 switch=dict(part="Kailh CPG1316S01D02",orientation="The two moving wings must face left and right (13.5 mm side along x). Footprint rotation 0 or 180 only, never 90, or no cap fits.",
   frame=[13.5,13.0],land_pattern_outline=[14.7,14.0],
   cap_travel=1.8,cap_top_z_rest=4.3,cap_top_z_pressed=2.5,cap_skirt_z_rest=1.95,cap_skirt_z_pressed=0.15),
 staple=dict(what="U of 0.5 mm tinned copper-clad steel or tinned copper wire, hand soldered from below after reflow",pitch_x=3.0,inner_height_above_pcb=0.95,top_z=1.45,bottom_protrusion_max=0.6,count=sum(h["type"]=="plated" for h in holes)//2),
 top_parts_under_caps="Outside every switch frame: nothing taller than 0.10 mm inside a cap skirt ring (cap edge to 1.0 mm inside), nothing taller than 1.3 mm elsewhere under a cap. Under the switch: see the Kailh drawing",
 bottom="Case: leave 0.8 mm clear below the staple holes.",
 switches=sw,wires=wires,holes=holes,keepouts=keep)
json.dump(d,open(H+"/interface.json","w"),indent=1)
print(len(sw),len(wires),len(holes),len(keep))
