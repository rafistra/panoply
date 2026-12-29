# pelindung lengan (kote) kiri, lalu dicerminkan -> kote.npy
from toolkit import *
import gc
S0,E0,H0=P['shoulder'],P['elbow'],P['hand']; f1=u(E0-S0); f2=u(H0-E0); L1,L2=np.linalg.norm(E0-S0),np.linalg.norm(H0-E0); o1=u(np.array([1,0,0.])-f1*f1[0]); q1=np.cross(f1,o1); o2=u(-telap-f2*(-telap@f2)); q2=np.cross(f2,o2); pch=P['hand']*.40+P['finger-3-1']*.60
if not os.path.exists(SINI+'kote_medan.npz') or 'ulang' in sys.argv:
  with antre():
    hw=BW[:,[i for i,n in enumerate(nama) if n.endswith('_ki') and n[:4] in('tang','jari','hast','siku','leng')]].sum(1); hv=v[b][hw[b]>.5]; gk=Grid(hv.min(0)-.045,hv.max(0)+.045,.003); fc=v[Fb]; sel=((fc.max(1)>gk.lo-.02)&(fc.min(1)<hv.max(0)+.07)).all(1)&(hw[Fb].max(1)>.02); da=bertanda(gk,trimesh.Trimesh(v,Fb[sel],process=False)); 
    sb=trimesh.Trimesh(v,Fb[sel],process=False); la_=aw[sel]; eA=tapis(gk,sb,la_,da); eT=tapis(gk,sb,~la_,da); dl=da<0; dAA=np.where(dl&(eA<eT),da,eA); dTT=np.where(dl&(eT<=eA),da,eT); X,Y,Z=gk.X,gk.Y,gk.Z; c_=lambda n:(X-S0[0])*n[0]+(Y-S0[1])*n[1]+(Z-S0[2])*n[2]; dlm=-np.cos(np.arctan2(c_(q1),c_(o1)))
    da=np.minimum(dAA,dTT+.07*ss((dlm+.55)/.8)+.10*ss((c_(f1)-.10*L1)/.05)).astype(np.float32); ar=np.minimum(gk.S(gk.tutup(da,.016,.004,2,True),.005),da+.003).astype(np.float32); np.savez(SINI+'kote_medan.npz',ar=ar,lo=gk.lo,hi=hv.max(0)+.045)
q=np.load(SINI+'kote_medan.npz'); ar=q['ar']; gk=Grid(q['lo'],q['hi'],.003); X,Y,Z=gk.X,gk.Y,gk.Z; pro=lambda c,n:(X-c[0])*n[0]+(Y-c[1])*n[1]+(Z-c[2])*n[2]
sU,sF=pro(S0,f1)/L1,pro(E0,f2)/L2; pU=np.arctan2(pro(S0,q1),pro(S0,o1)); pF=np.arctan2(pro(E0,q2),pro(E0,o2)); rU=np.sqrt(pro(S0,q1)**2+pro(S0,o1)**2)
rng=np.random.default_rng(3); n3=gk.S(rng.standard_normal(gk.n).astype(np.float32),.02); n3/=n3.std()
kt=ar-.0185-.0012*n3+.0090*ss((sF-.90)/.14); tlp=pro(P['hand']*.45+P['finger-3-1']*.55,telap); mjx=pro(P['hand'],maju)
ujung=np.where(sF>.97,np.maximum(tlp-.004,mjx-.078),-1.); atas=(-.17+.50*ss((1-np.cos(pU))/2))*L1-sU*L1; atas=np.where(sF<0,atas,-1.)
jala(gk,'kote__kain_hitam',mx(kt,-(kt+.0040),atas,ujung),4000)
dl_=np.where(sF<.02,2.35-np.abs(pU),2.35-np.abs(pF))*-.045; kr=kt-.0024; jala(gk,'kote__rantai_hitam',mx(kr,-(kr+.0040),atas+.006,np.maximum(sF-.965,0)*L2+np.where(sF>.965,.0005,-1.),dl_),7000)
K=Kaku(); lo,h=gk.lo,gk.h; krs=N.gaussian_filter(kr,1.2)
rF_=lambda s,p:radius(krs,lo,h,E0+f2*(np.asarray(s)*L2)[...,None],np.cos(p)[...,None]*o2+np.sin(p)[...,None]*q2,.11,.0,90)
ss_=np.linspace(.10,.99,46); pp=np.linspace(-np.pi,np.pi,73); SS,PP=np.meshgrid(ss_,pp,indexing='ij'); RT_=N.gaussian_filter(rF_(SS,PP),(1.4,1.6),mode=('nearest','wrap')); from scipy.interpolate import RegularGridInterpolator as RG; RI=RG((ss_,pp),RT_,bounds_error=False,fill_value=None)
def SFo(p,s): s,p=np.broadcast_arrays(np.asarray(s,float),np.asarray(p,float)); r=RI(np.stack([s,p],-1)).reshape(s.shape); return E0+f2*(s*L2)[...,None]+(np.cos(p)*r)[...,None]*o2+(np.sin(p)*r)[...,None]*q2
rj=lambda Q:Q-E0-((Q-E0)@f2)[...,None]*f2
# shino: enam bilah besi tegak, tiap bilah tiga ruas
P6=[-1.60,-.96,-.32,.32,.96,1.60]
for p_ in P6:
    for a,b_ in((.17,.405),(.42,.645),(.66,.885)): s=np.linspace(a,b_,9); q,n=tata(SFo,p_*(1-.10*s),s,.0014,rj); K.isi('kote__lak',cembung(q,n,.0098-.0022*s,.0052,7))
for y_ in(.4125,.6525):
    for a_ in range(5): p=np.linspace(P6[a_]+.17,P6[a_+1]-.17,3); q,n=tata(SFo,p,y_+0*p,.0012,rj); K.pipa('kote__tali_nila',q,.0020,ns=5)
# kanmuri-ita: tiga pelat berengsel di pangkal lengan
rU_=lambda s,p:radius(krs,lo,h,S0+f1*(np.asarray(s)*L1)[...,None],np.cos(p)[...,None]*o1+np.sin(p)[...,None]*q1,.10,.0,80)
s2=np.linspace(.04,.5,24); p2=np.linspace(-1.5,1.5,40); A,B_=np.meshgrid(s2,p2,indexing='ij'); R2=RG((s2,p2),N.gaussian_filter(rU_(A,B_),1.6,mode='nearest'),bounds_error=False,fill_value=None)
def SUp(p,s): s,p=np.broadcast_arrays(np.asarray(s,float),np.asarray(p,float)); r=R2(np.stack([s,p],-1)).reshape(s.shape); return S0+f1*(s*L1)[...,None]+(np.cos(p)*r)[...,None]*o1+(np.sin(p)*r)[...,None]*q1
rj1=lambda Q:Q-S0-((Q-S0)@f1)[...,None]*f1
for c in(-.66,0,.66):
    us=np.linspace(c-.305,c+.305,8); vs=np.linspace(.10,.31,6); K.lembar('kote__lak',SUp,us,vs,.0010,.0022,rj1); A_,V_=tepian(SUp,us,vs); q,_=tata(SUp,A_,V_,.0028,rj1); K.pipa('kote__tepi_lak',q,.0017,True,ns=5)
for c in(-.33,.33): q,_=tata(SUp,c,np.linspace(.12,.29,4),.0030,rj1); K.pipa('kote__besi_gelap',q,.0030,ns=6)
# tekko: dua pelat di punggung tangan
kts=N.gaussian_filter(kt,1.0); am=np.linspace(-.075,.062,40); al=np.linspace(-.060,.060,36); A,B_=np.meshgrid(am,al,indexing='ij'); org=pch+A[...,None]*maju+B_[...,None]*lebar; HT_=radius(kts,lo,h,org,-telap,.07,-.02,100); HT_=N.gaussian_filter(np.maximum(HT_,N.gaussian_filter(HT_,4)),1.6,mode='nearest'); HI=RG((am,al),HT_,bounds_error=False,fill_value=None)
jr=[(P[f'finger-{i}-1']-pch)@lebar for i in(2,3,4,5)]
def STk(a,v,a0=-.052,a1=.054):   # a -1..1 melintang, v 0..1 pergelangan -> buku jari
    a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); m_=a0+(a1-a0)*v; w=.034+.009*np.sin(np.clip(v*1.25,0,1)*np.pi/2); c=.002; l_=c+a*w*np.sqrt(np.clip(1-np.clip((v-.80)/.42,0,1)**2,0,1)); h_=HI(np.stack([m_,l_],-1)).reshape(a.shape)-.0025*np.abs(a)**3+sum(.0030*np.exp(-((l_-j)/.0065)**2) for j in jr)*ss((v-.56)/.12); return pch+m_[...,None]*maju+l_[...,None]*lebar-h_[...,None]*telap
rk=lambda Q:-telap+0*Q
for a,b_ in((0,.50),(.535,1)):
    us=np.linspace(-1,1,21 if a else 13); vs=np.linspace(a,b_,8); K.lembar('kote__lakkecil',STk,us,vs,.0008,.0024,rk); A_,V_=tepian(STk,us,vs); q,_=tata(STk,A_,V_,.0026,rk); 
    K.pipa('kote__tepi_lak',q,.0017,True,ns=5)
A_,V_=tepian(STk,np.linspace(-1.05,1.05,13),np.linspace(-.02,1.03,12)); q,_=tata(STk,A_,V_,.0008,rk); K.pipa('kote__tali_jingga',q,.0024,True,ns=6)
# tali pergelangan dan tali melingkari telapak
p=np.linspace(-np.pi,np.pi,49)[:-1]
for s_ in(.925,.957): q,_=tata(SFo,p,s_+0*p,.0022,rj); K.pipa('kote__tali_jingga',q,.0034,True,ns=5)
kl=krs; q,n=tata(SFo,-.75,.94,.0035,rj); simpul(K,'kote__tali_jingga',q,n,-f2,.024,.0024,.8,6)
a_,b_=P['finger-3-1'],P['finger-3-2']; ax_=u(b_-a_); c_=a_+(b_-a_)*.50; sg_=v[BW[:,ix['jari31_ki']]>.5]; sg_=sg_[np.abs((sg_-c_)@ax_)<.007]; e1=u(np.cross(ax_,telap)); e2=np.cross(ax_,e1); d_=sg_-c_; th=np.arctan2(d_@e2,d_@e1); rr=np.hypot(d_@e2,d_@e1)
t=np.linspace(0,2*np.pi,21)[:-1]; r_=np.array([rr[np.argsort(np.abs((th-x+np.pi)%(2*np.pi)-np.pi))[:5]].max() for x in t])+.0012; rg_=c_+(np.cos(t)*r_)[:,None]*e1+(np.sin(t)*r_)[:,None]*e2; K.pipa('kote__tali_jingga',rg_,.0017,True,ns=5)   # gelang tali di jari tengah
i_=int(np.argmin(rg_@telap)); q,_=tata(STk,.08,.985,.0022,rk); K.pipa('kote__tali_jingga',np.array([rg_[i_],(rg_[i_]+q)/2-telap*.0025,q]),.0016,ns=5)
D={n:m[:3] for n,m in K.hasil().items()}; lapis.update(D)
for n in list(lapis):
    a,nn,f=lapis[n]; lapis[n]=(np.concatenate([a,a*mir]),np.concatenate([nn,nn*mir]),np.concatenate([f,f[:,::-1]+len(a)]))
simpan('kote.npy',lapis); jumlah(lapis)
