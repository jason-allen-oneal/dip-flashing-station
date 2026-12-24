from pathlib import Path
import numpy as np
import os
from mesh_checks import mesh, contours, check_ring, spans

# Mesh filenames are relative to this script, not the caller's working directory.
os.chdir(Path(__file__).resolve().parent)
def eq(a,b):
 assert np.allclose(a,b,atol=.004,rtol=0),(a,b)
def read(f,dim):
 t=mesh(f).astype(float)
 eq(np.ptp(t.reshape(-1,3),axis=0),dim)
 eq(t[:,:,2].min(),0)
 print(f,'manifold edges and bounds',dim)
 return t
bp=[(7.87,91.33),(56.13,90.06),(7.87,8.78),(56.13,15.13),(12.95,39.26),(40.89,39.26)]
lp=[(9,14),(55,14),(9,80),(55,80)]
ears=[(x,y) for x in (-.5,64.5) for y in (10,99)]
for f,width in [('Base',70),('Mega-check',64)]:
 t=read(f,[width,109,23.2])
 rings=contours(t,8.4)
 for p in bp:
  check_ring(rings,p,(4.6,4.6));check_ring(rings,p,(2.1,2.1))
  for z in (2.01,4.5,8.39):
   xs=spans(t,p[1],z)
   eq(xs[abs(xs-p[0])<1.3],p[0]+np.array([-1.05,1.05]))
 for y in (107.05,108,108.95):
  for z in (9.01,16.4,23.1):
   xs=spans(t,y,z)
   eq(xs[(xs>5)&(xs<58)],[7.3,19.7,35.63,51.23])
  for x in (13.50,43.43):
   eq(spans(t[:,:,[2,0,1]],x,y),[0,9])
 if f=='Base':
  for z in [8.45,15.8,23.1]:
   eq(spans(t,52,z),[0,2,62,64])
   eq(spans(t[:,:,[1,0,2]],32,z),[0,2,107,109])
  for p in ears: check_ring(contours(t,23.2),p,[1.7,1.7])
 print('Six pilot bores, 6 mm rises, 2.1 mm pilots and 12.4/15.6 by 14.2 connector reliefs OK')
t=read('Lid',[70,109,6.8])*[-1,1,-1]+[64,0,30]
for p in ears: check_ring(contours(t,23.2),p,[2.45,2.45])
for p in lp:
 for dia in (4,1.7):check_ring(contours(t,23.9),p,[dia,dia])
for x,y in [(54.099,99.077),(51,99),(57,99),(32,96),(44,96)]:
 eq(spans(t[:,:,[2,0,1]],x,y),[27.6,30])
assert not any(16<r[:,0].min() and r[:,0].max()<60 and r[:,1].min()>90 for r in contours(t,30))
# Probe both the top and underside; distinguish sockets, solid webs and status openings.
inset=9.5
L=13.8
for v,z,h in [(t,30,2.4),(read('Deck-check',[50,70,1]),1,1)]:
 r=contours(v,z)
 for x in (21.35,42.15):check_ring(r,[x,26.5],[11.7,23])
 for i in range(3):check_ring(r,[L+18.7/6+i*41.2/3,56],[18.7/3,7])
 if z==1:
  for p in lp:check_ring(r,p,[2.3,2.3])
 for d in (.02,h/2,h-.02):
  xs=spans(v,25,z-d)
  eq(xs[(xs>12)&(xs<52)],[15.5,27.2,36.3,48])
  ys=spans(v,56,z-d)
  led=ys[(ys>L-.01)&(ys<47.51)]
  eq(led,[13.8,20.03333,27.53333,33.76667,41.26667,47.5])
  eq(57-led[[0,-1]],[43.2,9.5])
  eq(np.diff(led)[1::2],[7.5,7.5])
  for x in [21.35,42.15]:
   pts=spans(v[:,:,[1,0,2]],x,z-d)
   eq(pts[(pts>14)&(pts<39)],[15,38])
 for x,y in [(31.75,26.5),(L+10,56),(L+23.7,56)]:
  eq(spans(v[:,:,[2,0,1]],x,y),[z-h,z])
print('Socket windows 11.7 x 23; 9.1 solid between. LED row 33.7 x 7; 2 solid 7.5 webs; right inset',inset)
print('Lid fits Z23.2; 15.5 stack, 46 x 66 perf pattern, closure axes, LED and DIP access, solid upper panel OK')
