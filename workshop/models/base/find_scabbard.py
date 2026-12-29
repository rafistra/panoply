# cari letak sarung yang menempel di pinggul kiri; jubah boleh tertekan sedikit di bagian rok
import numpy as np,json,itertools,weapons as Sj
from scipy import ndimage as N
M=np.load('medan2_male.npz'); sab=M['sab0'] if 'sab0' in M else M['sab']; lo,h=M['lo'],float(M['h'])
hL=M['hL']; at=lambda p,F=None:N.map_coordinates(sab if F is None else F,((np.asarray(p)-lo)/h).reshape(-1,3).T,order=1,mode='constant',cval=.2)
ss=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
R0=.0155; t=np.linspace(0,.755,30); th=np.linspace(.03,.17,7); best=None; ym=-.645; z0=-.01
for fi in np.radians(np.arange(28,76,3)):
    d=np.array([np.sin(fi),0,np.cos(fi)]); r=np.arange(.40,.05,-.001); s=at(np.array([0,ym,z0])+r[:,None]*d); r_=r[np.where(s<R0)[0][0]]; Mm0=np.array([0,ym,z0])+r_*d
    for lp in(0,.006,.012,.018):
     Mm=Mm0+lp*d
     for al in np.radians(np.arange(42,64,2)):
        for ps in np.radians(np.arange(-30,50,3)):
            dr=np.array([np.sin(ps)*np.cos(al),-np.sin(al),-np.cos(ps)*np.cos(al)]); p=Mm+t[:,None]*dr; s=at(p); jauh=np.maximum(0,s-R0); masuk=np.maximum(0,.0165-at(p,hL))
            q=at(Mm-th[:,None]*dr); w=1.5-t
            c=(jauh**2*w).sum()*1e4+(masuk**2).sum()*6e5+lp*300+(np.maximum(0,.022-q)**2).sum()*1e5+((np.degrees(al)-52)/12)**2*3+max(0,p[-1,0]-.36)*50
            if best is None or c<best[0]: best=(c,np.degrees(fi),np.degrees(al),np.degrees(ps),Mm,dr,s)
c,fi,al,ps,Mm,dr,s=best; print('biaya',round(c,2),'sudut',fi,al,ps,'mulut',Mm.round(3),'arah',dr.round(3)); print('ke rantai mm',(at(Mm+t[:,None]*dr,hL)*1000).round()[::3]); print('jarak ke jubah mm',(s*1000).round()[::3])
p=Mm+np.linspace(0,.7,40)[:,None]*dr; e=np.eye(3)*.012; n=np.stack([at(p+e[i])-at(p-e[i]) for i in range(3)],1); n/=np.linalg.norm(n,axis=1,keepdims=True); n=n[:22].mean(0); Z=n-dr*(n@dr); Z/=np.linalg.norm(Z)
json.dump({'mulut':Mm.tolist(),'arah':dr.tolist(),'luar':Z.tolist()},open('scabbard.json','w')); print('sisi luar',Z.round(2))
