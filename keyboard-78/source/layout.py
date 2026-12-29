"""Shared geometry, mm. Origin: top-left of key block, x right, y down (towards user), z=0 on PCB top. Writes layout.json."""
import json
U=19.05; GAP=1.55
R=[
 [("Esc",1.5)]+[(f"F{i}",1) for i in range(1,13)],
 [(c,1) for c in "`1234567890-="]+[("Delete",1.5)],
 [("Tab",1.5)]+[(c,1) for c in "QWERTYUIOP[]\\"],
 [("Caps",1.75)]+[(c,1) for c in "ASDFGHJKL;'"]+[("Enter",1.75)],
 [("LShift",2.25)]+[(c,1) for c in "ZXCVBNM,./"]+[("RShift",1.25),("Up",1)],
 [("Fn",1),("LCtrl",1),("LOpt",1),("LCmd",1.25),("Space",6),("RCmd",1.25),("ROpt",1),("Left",1),("Down",1),("Right",1)],
]
keys=[]
for r,row in enumerate(R):
    x=0
    for n,w in row:
        keys.append(dict(id=f"K{len(keys)+1}",name=n,row=r,w_u=w,cx=round((x+w/2)*U,3),cy=round((r+.5)*U,3),cap_w=round(w*U-GAP,3),cap_d=round(U-GAP,3)))
        x+=w
    print(r,len(row),x)
keys.append(dict(id="K78",name="Fondation",row=0,w_u=1,cx=round(14*U,3),cy=round(.5*U,3),cap_w=round(U-GAP,3),cap_d=round(U-GAP,3)))
d=dict(units="mm",pitch=U,cap_gap=GAP,keys=keys,
 dial=dict(cx=286.15,cy=83.0,max_diameter=17.0,note="in the strip, just above the Right key"),
 pcb=dict(x0=-.5,y0=-.5,x1=295.8,y1=114.8,corner_r=3,thickness=1.0,usb_tab=dict(x0=280.65,x1=291.65,y0=-4.6),battery_notch=dict(x0=277.0,y0=29.0,y1=72.0,note='open to the right edge')),
 electronics_strip=dict(x0=277,y0=0,x1=295.3,y1=94.0,note="dial zone y 73.5 to 94; the rest: controller, battery, USB-C on rear edge; max 4.0 mm above PCB"),
 case=dict(x0=-5.5,y0=-5.5,x1=300.8,y1=119.8,corner_r=7))
assert len(keys)==78
assert len({k['name'] for k in keys})==78
json.dump(d,open("layout.json","w"),indent=1); print(len(keys))
