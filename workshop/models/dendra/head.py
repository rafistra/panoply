# helm taring babi hutan: topi kulit berbentuk kerucut, tiga baris keping taring, tali pemisah, kenop, pelindung pipi perunggu -> kepala.npy
from toolkit import *
from scipy.interpolate import PchipInterpolator as PC
K=Kaku(); CZ=-.006; AX,AZ=.1010,.1230; YP=.226; W_=np.radians; dt=lambda Q:(Q-[0,0,CZ])*[1,0,1]; rj=lambda Q:Q-[0,-.02,CZ]
def rim(t): a=np.abs(np.mod(np.asarray(t,float)+np.pi,2*np.pi)-np.pi); return np.interp(a,W_([0,50,80,110,150,180]),[.050,.046,.030,.022,.004,-.002])
_v=np.linspace(0,1,41); _k=np.clip(1-(1-_v)**1.55,0,1); _k=np.maximum(_k,.02*(_v>0)); _k[0]=0; fk=PC(_v,_k)
def Hh(t,v,o=0.):      # v 0 di puncak .. 1 di tepi
    t,v=np.broadcast_arrays(np.asarray(t,float),np.asarray(v,float)); y=YP+(rim(t)-YP)*v; k=fk(np.clip(v,0,1)); p=np.stack([AX*k*np.sin(t),y,CZ+AZ*k*np.cos(t)],-1)
    if np.ndim(o)==0 and o==0: return p
    e=1e-3; n=np.cross(Hh(t+e,np.maximum(v,.01))-Hh(t-e,np.maximum(v,.01)),Hh(t,np.clip(v+e,.01,1))-Hh(t,np.clip(v-e,.009,1))); n=u_(n+1e-15); n=n*np.sign((n*rj(p)).sum(-1,keepdims=True)); return p+n*np.broadcast_to(np.asarray(o,float),t.shape)[...,None]
m=irisan(-.02,.14,('dT',)); F_=m.dT; g=m.g; t_=np.linspace(-np.pi,np.pi,73); v_=np.linspace(.05,1,30); print('jarak helm ke kepala mm',round(float(sampel(F_,g.lo,g.h,Hh(t_[:,None],v_[None])).min())*1000,1))
ts=np.linspace(-np.pi,np.pi,97); vs=np.r_[0,.02,np.linspace(.06,1,26)]; K.lembar('kabuto_topi__topi',Hh,ts,vs,0.,.0028,rj); K.lembar('kabuto_dalam__flanel',Hh,ts[::2],vs[::2],-.0036,.0030,rj)
a_=ts[:-1]; K.pipa('kabuto_topi__topi',Hh(a_,1.,.0010),.0034,True,ns=7); K.pipa('kabuto_dalam__flanel',Hh(a_[::2],.995,-.0030),.0030,True,ns=6)
# tiga baris keping taring; arah lengkungnya bergantian
def panjang(t): p=Hh(np.full(80,t),np.linspace(.03,1,80)); return np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))])
BR=[(.948,.700,40),(.660,.415,32),(.375,.170,21)]; rng=np.random.default_rng(12); u=np.linspace(-1,1,7); s=np.linspace(0,1,10)
for j,(va,vb,n) in enumerate(BR):
    dT_=2*np.pi/n; ar=1 if j%2 else -1
    for i in range(n):
        t0=(i+.5*(j%2))*dT_+rng.normal(0,.010); lb=1.+rng.normal(0,.03); V,U=np.meshgrid(s,u,indexing='ij'); lebar=np.clip(np.minimum(V,1-V)/.07,0,1)**.5*.10+.90; tt=t0+dT_*(.475*lb*U*lebar+ar*.42*((1-(2*V-1)**2)-.5)); vv=va+(vb-va)*V+.006*(1-np.abs(U))*0
        tb=.0031+.0032*np.sqrt(np.clip(1-U**2,0,1))*(.75+.25*np.sin(np.pi*V)); tb=np.where(np.abs(U)>.99,.0024,tb); tb[[0,-1]]=.0024; S_=Hh(tt,vv,tb); m_=kisi(S_); c=S_.reshape(-1,3); m_=m_ if (m_[1]*rj(c)).sum()>0 else (m_[0],-m_[1],m_[2][:,::-1])
        w=np.array([1,.985,.95])*rng.uniform(.86,1.04); wr=np.repeat((w[None]*(1-.16*np.abs(U.reshape(-1))**3-.10*(np.abs(2*V.reshape(-1)-1)>.95))[:,None]),1,0); K.tambah('kabuto_taring__taring',m_[:3]+(None,np.clip(wr,0,1)))
        for sv in(.08,.92):      # lubang jahitan di kedua ujung
            q=np.arange(5)*2*np.pi/5; tc=t0+dT_*ar*.42*((1-(2*sv-1)**2)-.5); P_=Hh(np.full(5,tc)+dT_*.085*np.cos(q)/1.,np.full(5,va+(vb-va)*sv)+(vb-va)*.026*np.sin(q),.0068); n_=u_(rj(P_)); f=np.array([[0,1,2],[0,2,3],[0,3,4]]); f=f if np.cross(P_[1]-P_[0],P_[2]-P_[0])@n_[0]>0 else f[:,::-1]; K.tambah('kabuto_taring__tali_topi',(P_,n_,f))
for v,r in((.974,.0030),(.680,.0032),(.395,.0031),(.150,.0029)):      # tali pilin pemisah baris
    n=126; a=np.linspace(-np.pi,np.pi,n+1)[:-1]; L=np.linalg.norm(np.diff(Hh(np.append(a,np.pi),v),axis=0),axis=1).sum(); pl=2*np.pi*round(L/.016)
    for ph in(0,np.pi): f_=a/(2*np.pi)*pl+ph; K.pipa('kabuto_tali__tali_topi',Hh(a+.0*f_,v+.0075*np.cos(f_),.0040+.0014*np.sin(f_)),r*.62,True,ns=4)
# kenop di puncak
bubut(K,'kabuto_kenop__perunggu',YP-.012+np.array([-.002,.004,.010,.014,.017,.021,.028,.035,.040,.0425]),np.array([.0215,.0205,.0130,.0075,.0072,.0112,.0142,.0125,.0070,.0004]),22,T=np.array([0,0,CZ]))
# pelindung pipi: meruncing ke rahang, dijahit di sisi dalam tepi topi
m=irisan(-.17,.09,('dT',)); rw=tabel_(m.dT,m.g.lo,m.g.h,CZ,-.150,.08,3.,4.,naik=.002); ys=np.array([-.096,-.088,-.070,-.045,-.018,.010,.040]); FD=PC(ys,W_([58,50,45,46,50,54,56])); FB=PC(ys,W_([68,77,85,90,92,93,93]))
def Sp(a,y): a,y=np.broadcast_arrays(np.asarray(a,float),np.asarray(y,float)); yy=np.clip(y,ys[0],ys[-1]); t=FD(yy)+(FB(yy)-FD(yy))*a; w=ss((y+.050)/.085); r0=rw(t,y)+.0062; hr=np.linalg.norm((Hh(t,1.)-[0,0,CZ])*[1,0,1],axis=-1)-.0070; r=r0*(1-w)+np.maximum(r0,hr)*w; return np.stack([r*np.sin(t),y,CZ+r*np.cos(t)],-1)
KP=Kaku(); us=np.linspace(0,1,13); vy=np.r_[ys[0],-.0935,np.linspace(-.088,.040,22)]; KP.lembar('kabuto_pipi__perunggu',Sp,us,vy,0.,.0013,dt)
e=np.concatenate([Sp(0*vy,vy),Sp(us[1:],us[1:]*0+.040),Sp(0*vy[1:]+1,vy[::-1][1:]),Sp(us[::-1][1:-1],us[1:-1]*0+ys[0])]); n=u_(dt(e)); KP.pipa('kabuto_pipi__perunggu',e+n*.0007,.0015,True,ns=6); KP.pipa('kabuto_pipi__tali_topi',e-n*.0006,.0016,True,ns=5)
for a in(.18,.5,.82):      # jahitan tali kulit yang menahan pelindung pipi di tepi topi
    ta=float(FD(.02)+(FB(.02)-FD(.02))*a); y0=float(rim(ta)); p1=Sp(a,y0-.012)+u_(dt(Sp(a,y0-.012)))*.0022; KP.pipa('kabuto_pipi__tali_topi',np.array([p1,p1*.5+Hh(ta,.985,.0052)*.5+u_(dt(p1))*.0012,Hh(ta,.985,.0056),Hh(ta,.955,.0040)]),.0015,ns=6)
for n_,L in KP.Z.items(): K.isi(n_,L); K.isi(n_,cermin(L))
simpan('kepala.npy',K.hasil()); jumlah(K.hasil())
