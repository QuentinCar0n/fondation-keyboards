"""One mesh per layer and colour: a GLB that turns smoothly. Metres and Y up, as glTF wants."""
import numpy as np, trimesh, functools
from trimesh.visual.material import PBRMaterial
from trimesh.visual import TextureVisuals
PBR={"B9BDC2":(.9,.3),"A8ADB5":(.6,.45),"131C30":(.0,.55),"1C2A47":(.0,.5),"DCE8F1":(.0,.38),"9FB6CC":(.0,.42),"5FB4E8":(.0,.4),"0B1F4B":(.1,.35)}
YUP=np.array([[1,0,0],[0,0,1],[0,-1,0]])*.001
cache={}
def tess(shape,tol=.04,ang=.3):
    h=shape.hashCode() if hasattr(shape,"hashCode") else id(shape.wrapped)
    if h not in cache:
        V=[];F=[];n=0
        for f in shape.Faces():
            v,t=f.tessellate(tol,ang); V+= [q.toTuple() for q in v]; F+=[(a+n,b+n,c+n) for a,b,c in t]; n+=len(v)
        cache[h]=(shape,np.array(V),np.array(F))
    return cache[h][1:]
def hexof(c):
    r=c.toTuple()[:3]; return "%02X%02X%02X"%tuple(round(255*x**(1/2.2)) for x in r)
def write(A,path):
    S=trimesh.Scene(base_frame="keyboard")
    for g in A.children:
        S.graph.update(frame_to=g.name,frame_from="keyboard",matrix=np.eye(4)); acc={}
        for ch in g.children:
            T=np.array([[ch.loc.wrapped.Transformation().Value(i,j) for j in(1,2,3,4)] for i in(1,2,3)])
            for sh in ch.shapes:
                for so in (sh.Solids() or [sh]):
                    v,f=tess(so); acc.setdefault(hexof(ch.color),[]).append((v@T[:,:3].T+T[:,3],f))
        for hx,ls in acc.items():
            n=0;V=[];F=[]
            for v,f in ls: V.append(v);F.append(f+n);n+=len(v)
            me,ro=PBR.get(hx,(0.,.6)); rgb=[int(hx[i:i+2],16) for i in(0,2,4)]
            m=trimesh.Trimesh(np.vstack(V)@YUP.T,np.vstack(F),process=False); m.vertex_normals
            m.visual=TextureVisuals(material=PBRMaterial(name=f"{g.name}_{hx}",baseColorFactor=[*(int(255*(c/255)**2.2) for c in rgb),255],metallicFactor=me,roughnessFactor=ro))
            S.add_geometry(m,node_name=f"{g.name}_{hx}",geom_name=f"{g.name}_{hx}",parent_node_name=g.name)
    S.export(str(path)); print({k:len(v.faces) for k,v in S.geometry.items()},(S.extents*1000).round(2))
