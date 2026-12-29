from skeleton import *
from view2 import render
import cv2
C={'tangan':(190,200,210),'sarung_tangan':(120,118,118),'telapak':(60,100,160),'baju_rantai':(100,98,98)}
def gb(nn,pose,az,sg=1,sc=2000):
    c=P['hand']*[sg,1,1]; R,T=dunia(pose); i=ix['tangan_ki' if sg>0 else 'tangan_ka']; c=T[i]+R[i]@(maju*[sg,1,1]*.05); pr=[]
    for n in nn: a,m,f=kulitkan(n,pose); k=(np.linalg.norm(a[f].mean(1)-c,axis=1)<.17); pr.append(((a-[c[0],0,c[2]],m,f[k]),C[n]))
    return render(pr,az,380,430,sc,c[1])
E_=genggam('ki')
A=['tangan','baju_rantai']; Bm=['sarung_tangan','telapak','baju_rantai']
cv2.imwrite('t.jpg',np.vstack([np.hstack([gb(A,{},z) for z in(-1.4,.2,1.8,3.2)]),np.hstack([gb(Bm,{},z) for z in(-1.4,.2,1.8,3.2)]),np.hstack([gb(['tangan'],E_,z) for z in(-1.4,.2,1.8,3.2)]),np.hstack([gb(Bm,E_,z) for z in(-1.4,.2,1.8,3.2)])]))
