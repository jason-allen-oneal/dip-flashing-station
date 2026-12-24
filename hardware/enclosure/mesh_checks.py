"""Existing binary-STL mesh checks used by the P4 enclosure validator."""
import numpy as np
from collections import Counter,defaultdict

def mesh(name):
 t=np.fromfile(name+'.stl',dtype='3f4,(3,3)f4,u2',offset=84)['f1']
 edges=Counter(tuple(sorted((tuple(a),tuple(b)))) for tri in t for a,b in zip(tri,np.roll(tri,1,axis=0)))
 assert set(edges.values())=={2}
 return t

def contours(t,z):
 # Boundary rings of coplanar triangles, including through-holes and engraved details.
 rings=defaultdict(set)
 for tri in t[np.all(np.isclose(t[:,:,2],z,atol=.0001),axis=1),:,:2]:
  for a,b in zip(tri,np.roll(tri,1,axis=0)):
   a,b=tuple(a),tuple(b);rings[a]^={b};rings[b]^={a}
 rings={k:v for k,v in rings.items() if v}
 assert all(len(v)==2 for v in rings.values())
 outlines=[]
 while rings:
  v=next(iter(rings));loop=[]
  while v in rings:
   choices=rings.pop(v);loop.append(v);v=next((p for p in choices if p in rings),loop[0])
  outlines.append(np.array(loop,dtype=float))
 return sorted(outlines,key=lambda r: -np.prod(np.ptp(r,axis=0)))

def mid(r):return (r.min(0)+r.max(0))*.5
def check_ring(rings,point,dims):
 r=min(rings,key=lambda r:np.linalg.norm(mid(r)-point)+np.linalg.norm(np.ptp(r,axis=0)-dims));assert np.allclose(mid(r),point,atol=.004) and np.allclose(np.ptp(r,axis=0),dims,atol=.004),(mid(r),np.ptp(r,axis=0),point,dims);return r

def spans(t,y,z):
 # Horizontal ray intersections with actual triangles.
 A=t[:,0].astype(float);B=t[:,1]-A;C=t[:,2]-A;D=B[:,1]*C[:,2]-B[:,2]*C[:,1];D[abs(D)<1e-9]=np.nan
 u=((y-A[:,1])*C[:,2]-(z-A[:,2])*C[:,1])/D;v=((z-A[:,2])*B[:,1]-(y-A[:,1])*B[:,2])/D
 return np.unique(np.round((A[:,0]+u*B[:,0]+v*C[:,0])[(u>=-1e-7)&(v>=-1e-7)&(u+v<=1+1e-7)],4))
