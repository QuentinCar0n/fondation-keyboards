"""Hand calculation (beams, small deflection), not a test. Whole keyboard on its feet, and between two ribs under one key."""
import json
from pathlib import Path
E_NYLON=1500.; E_RESIN=2200.; E_FR4=20000.; F=5.0          # N/mm2 (typical low values), and a firm press of 5 N; typing is about 0.6 N
def sect(parts):
    """parts: (width,z0,z1,E). Returns EI about the common neutral axis."""
    a=sum(b*(t-s)*e for b,s,t,e in parts); zc=sum(b*(t-s)*e*(s+t)/2 for b,s,t,e in parts)/a
    return sum(e*(b*(t-s)**3/12+b*(t-s)*((s+t)/2-zc)**2) for b,s,t,e in parts)
out={}
for name,E in(("nylon",E_NYLON),("resin",E_RESIN)):
    ribs=7*1.2; W=125.3
    # cut across the depth, bending along the length: floor, walls (tray + frame), board not glued to the tray so its own stiffness only is added
    tray=[(W,-3.0,-1.8,E),(6*1.2,-1.8,-1.0,E),(2*5.0,-1.8,3.0,E)]
    ei=sect(tray)+E_FR4*115.3*1.0**3/12
    span=128.                                              # largest distance between feet along x
    along=F*span**3/(48*ei)
    eiy=sect([(38.1,-3.0,-1.8,E),(1.2,-1.8,-1.0,E)])+E_FR4*38.1/12 # one 38.1 mm strip between columns, along the depth
    deep=F*47.**3/(48*eiy); deep6=F*94.**3/(48*eiy)   # with, without the three centre feet
    floor=F*19.05**3/(48*(E*19.05*1.2**3/12)); brd=F*19.05**3/(192*(E_FR4*19.05/12))
    out[name]=dict(sag_between_feet_long_mm=round(along,3),sag_between_feet_deep_mm=round(deep,3),same_without_centre_feet_mm=round(deep6,3),board_between_ribs_mm=round(brd,4))
print(json.dumps(out,indent=1)); Path(__file__).with_name("stiffness.json").write_text(json.dumps(out,indent=1))
