import numpy as np
from scipy import ndimage as N
M=np.load('medan2_male.npz'); lo,h,lo2,h2=M['lo'],float(M['h']),M['lo2'],float(M['h2'])
at=lambda F,p,l,q:N.map_coordinates(F,((np.asarray(p,float)-l)/q).T,order=1,mode='constant',cval=.2)
for y in(-.10,-.13,-.15,-.17,-.19):
    for z in(-.08,-.03,.03,.09):
        xs=np.arange(0,.32,.002); p=np.stack([xs,xs*0+y,xs*0+z],1); a=at(M['luar'],p,lo2,h2); b=at(M['kulit'],p,lo,h); e=lambda q:round(float(xs[np.where(q<0)[0].max()]),3) if (q<0).any() else None
        print('y',y,'z',z,'tepi luar x',e(a),'kulit',e(b))
b=np.load('medan_male.npz'); print(b['lo'],b['h'])
for y in(-.13,-.15,-.17):
    for z in(-.08,-.03,.03):
        xs=np.arange(0,.32,.002); p=np.stack([xs,xs*0+y,xs*0+z],1); print('lama',y,z,[round(float(xs[np.where(at(b[k],p,b['lo'],float(b['h']))<0)[0].max()]),3) if (at(b[k],p,b['lo'],float(b['h']))<0).any() else None for k in('luar','gam')])
