import numpy as np,json
src=open('pas2.py').read(); exec(src[:src.index("data={}")])
from scipy import ndimage as N
M=np.load('medan2_male.npz'); lo,h,lo2,h2=M['lo'],float(M['h']),M['lo2'],float(M['h2']); kulit,luar=M['kulit'],M['luar']
at=lambda F,p,l,q:N.map_coordinates(F,((np.asarray(p)-l)/q).T,order=1,mode='constant',cval=.2)
f=lambda p:np.minimum(at(luar,p,lo2,h2),at(kulit,p,lo,h)); jb=lambda p:at(kulit,p,lo,h); cf=lambda p:at(luar,p,lo2,h2)
ym=sum(celah)/2; bz=(H['muka_atas'][0][:,2].max()+H['belakang_atas'][0][:,2].min())/2
L=np.load('lapis2_male.npy',allow_pickle=True)[0]; hd=L['tudung_rantai'][0]; hd=hd[hd[:,1]>0]; zm=(hd[:,2].min()+hd[:,2].max())/2
T=np.array([0,-ym,zm-bz]); P=np.concatenate([H[n][0] for n in('muka_bawah','belakang_bawah')]); P=P[P[:,1]<.012]+T
az=np.degrees(np.arctan2(P[:,0],P[:,2]-T[2])); print('T',T.round(3))
for a in range(-180,180,20):
    m=abs((az-a+180)%360-180)<8
    if not m.any(): continue
    q=P[m].mean(0); y=np.arange(q[1]-.02,.0,.001); s=np.stack([y*0+q[0],y,y*0+q[2]],1); g=lambda F:(lambda k:round(float(y[k[-1]]-q[1])*1000) if len(k) else -99)(np.where(F(s)<0)[0]); print(a,q.round(3),'harus naik mm: total',g(f),'jubah',g(jb),'tudung',g(cf))
B=L['manekin'][0]
for x in(.08,.107,.12): 
    m=(abs(abs(B[:,0])-x)<.006)&(B[:,1]>-.3)&(B[:,1]<-.08); print('kulit pundak x',x,B[m,1].max().round(3)); 
    for n in('gambeson','baju_rantai','tudung_rantai','jubah'): v=L[n][0]; m=(abs(abs(v[:,0])-x)<.006)&(v[:,1]>-.35)&(v[:,1]<-.02); print('   ',n,v[m,1].max().round(3) if m.any() else None)
