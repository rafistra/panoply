# pelindung lengan (kolluk): pelat luar polos bertepi perak, pelat dalam di pergelangan, dua tali, dan lidah rantai di punggung tangan. Bentuknya perkiraan -> lengan.npy
from toolkit import *
from scipy.interpolate import RegularGridInterpolator as RG
k=Kaku(); q=np.load(SINI+'luar_atas.npz'); lo,h=q['lo'],float(q['h']); lat=None
f1=u_(P['elbow']-P['shoulder']); f2=u_(P['hand']-P['elbow']); L1=np.linalg.norm(P['elbow']-P['shoulder']); lat=u_(np.array([1.,0,0])-f2*f2[0]); dep=np.cross(f2,lat); dep=dep if dep[2]>0 else -dep
i0=int(round((.10-lo[0])/h)); gl=np.array([lo[0]+i0*h,lo[1],lo[2]]); F=q['lg'][i0:].copy(); Q=np.stack(np.meshgrid(*[gl[i]+h*np.arange(F.shape[i]) for i in range(3)],indexing='ij'),-1); s1=(Q-P['shoulder'])@f1; F=np.minimum(F,np.maximum(q['lz'][i0:],s1-1.02*L1-.02)); del s1
g=Grid([.18,-.96,-.10],[.42,-.46,.22],.004); QG=np.stack([g.X,g.Y,g.Z],-1); dt=sampel(np.load(SINI+'medan.npz')['dA'],np.array([-.47,yF-.04,-.40]),.004,QG).astype(F4)
ss_=np.linspace(-.060,.262,42); al=np.linspace(-np.pi,np.pi,61); PC=lambda s:P['elbow']+f2*np.asarray(s,float)[...,None]; Dr=np.cos(al)[:,None]*lat+np.sin(al)[:,None]*dep
RT=np.array([radius(F,gl,h,np.broadcast_to(PC(np.array(s)),Dr.shape),Dr,.085) for s in ss_]); RT[:,-1]=RT[:,0]; R3=np.concatenate([RT[:,:-1]]*3,1); R3=N.maximum_filter(R3,(5,5)); S3=N.gaussian_filter(R3,(4.,3.),mode='nearest'); S3+=np.minimum(np.maximum(R3-S3,0).max(1,keepdims=True)*.5,.002); n=60; RT=S3[:,n:2*n+1]; fr=RG((ss_,al),RT,bounds_error=False,fill_value=None)
rad=lambda t,s:fr(np.stack(np.broadcast_arrays(np.asarray(s,float),np.mod(np.asarray(t,float)+np.pi,2*np.pi)-np.pi),-1)).reshape(np.broadcast(t,s).shape)
Sr=lambda t,s,o=0.:(lambda t,s:PC(s)+(np.cos(t)[...,None]*lat+np.sin(t)[...,None]*dep)*(rad(t,s)+o)[...,None])(*np.broadcast_arrays(np.asarray(t,float),np.asarray(s,float)))
luar=lambda Q:Q-PC((Q-P['elbow'])@f2); tq=W(-38); T0=W(106); SW=.246; SE=-.040; OF,TB=.0014,.0015
print('jari-jari pergelangan, tengah, siku mm',[round(float(rad(tq,s))*1000) for s in(.24,.12,0.,-.04)])
# ================= pelat luar: dari pergelangan sampai menutup siku, ujung sikunya membulat =================
Th=lambda s:T0*np.sqrt(np.clip(1-(np.clip(.050-s,0,1)/(.050-SE+.0008))**2.3,0,1)); sv=lambda v:SE+(SW-SE)*np.where(v<.35,.35*(np.clip(v,0,.35)/.35)**1.7,v)
So=lambda a,v,o=0.:Sr(tq+a*Th(sv(v)),sv(v),o); vv=np.linspace(0,1,37); aa=np.linspace(-1,1,25)
k.lembar('kolluk__pelat_kaki',So,aa,vv,OF,TB,luar,uv=lambda a,v:np.stack([.5+.5*a*np.maximum(Th(sv(v))/T0,.02),(sv(v)-SE)/(SW-SE)],-1))
E_=np.concatenate([So(np.full(36,-1.),vv[:-1],OF+TB*.5),So(aa[:-1],np.full(24,1.),OF+TB*.5),So(np.full(36,1.),vv[::-1][:-1],OF+TB*.5)]); k.pipa('kolluk__pelat_polos',E_,.0017,True,ns=7)
v_=np.linspace(.50,.93,30); 
for s_ in(.030,.150): t=np.linspace(-.985,.985,41); k.pipa('kolluk__pelat_polos',Sr(tq+t*T0,np.full(41,s_),OF+TB+.0002),.0011,ns=5)
# ================= pelat dalam di pergelangan, dengan tiga engsel di satu sisi dan dua tali di sisi lain =================
ti=tq+np.pi; H1=np.pi-T0-W(5); s0=.128; Sd=lambda a,v,o=0.:Sr(ti+a*H1*np.sqrt(np.clip(1-(np.clip(.22-v,0,1)/.225)**2.6*.55,0,1)),s0+(SW-s0)*v,o); a1=np.linspace(-1,1,15); v1=np.linspace(0,1,16)
k.lembar('kolluk__pelat_kaki',Sd,a1,v1,OF,TB,luar,uv=lambda a,v:np.stack([.5+a*.5,.58+.42*v],-1)); E_=np.concatenate([Sd(np.full(15,-1.),v1[:-1],OF+TB*.5),Sd(a1[:-1],np.full(14,1.),OF+TB*.5),Sd(np.full(15,1.),v1[::-1][:-1],OF+TB*.5),Sd(a1[::-1][:-1],np.zeros(14),OF+TB*.5)]); k.pipa('kolluk__pelat_polos',E_,.0014,True,ns=6)
te=tq+np.pi-(np.pi-T0)-0.; tm1=tq+T0+W(2.5); tm2=tq-T0-W(2.5)
for s_ in(.150,.187,.224):
    k.pipa('kolluk__pelat_polos',Sr(np.full(5,tm1),np.linspace(s_-.0085,s_+.0085,5),OF+.0014),.0026,ns=8); [k.lembar('kolluk__pelat_polos',lambda a,b,s_=s_,g_=g_:Sr(tm1+g_*a,s_+b*.0058),np.linspace(.04,.22,4),np.linspace(-1,1,3),OF+TB,.0010,luar) for g_ in(1,-1)]
for s_ in(.165,.215):
    k.lembar('kolluk__tali_kulit',lambda a,b,s_=s_:Sr(a,s_+b*.0050),np.linspace(tm2-.42,tm2+.42,13),np.linspace(-1,1,3),OF+TB+.0002,.0020,luar); p=np.array([Sr(tm2+a,s_+b,OF+TB+.0030) for a,b in((-.10,-.0076),(-.10,.0076),(.20,.0076),(.20,-.0076))]); p=np.concatenate([np.linspace(p[i],p[(i+1)%4],4)[:-1] for i in range(4)]); k.pipa('kolluk__pelat_polos',p,.0013,True,ns=6); k.pipa('kolluk__pelat_polos',np.array([Sr(tm2+a,s_,o) for a,o in((-.10,.0062),(.05,.0066),(.21,.0068))]),.0010,ns=5); paku(k,'kolluk__pelat_polos',np.array([Sr(tm2+a,s_,OF+TB+.0020) for a in(-.35,.35)]),np.array([luar(Sr(tm2+a,s_)) for a in(-.35,.35)]),.0022,.0014)
# tali di bawah siku, dari tepi ke tepi pelat luar
s_=.060; k.lembar('kolluk__tali_kulit',lambda a,b:Sr(a,s_+b*.0062,.0004+.0030*ss((T0-np.abs(np.mod(a-tq+np.pi,2*np.pi)-np.pi)+.06)/.12)),np.linspace(tq+T0-.20,tq+2*np.pi-T0+.20,27),np.linspace(-1,1,3),0.,.0021,luar); tb=ti+.2; p=np.array([Sr(tb+a,s_+b,.0040) for a,b in((-.15,-.0090),(-.15,.0090),(.17,.0090),(.17,-.0090))]); p=np.concatenate([np.linspace(p[i],p[(i+1)%4],4)[:-1] for i in range(4)]); k.pipa('kolluk__pelat_polos',p,.0014,True,ns=6); k.pipa('kolluk__pelat_polos',np.array([Sr(tb+a,s_,o) for a,o in((-.15,.0040),(.02,.0044),(.18,.0046))]),.0011,ns=5)
# ================= penutup punggung tangan: beludru merah berlapis, tergantung pada tepi pelat =================
Q=QG; X,Y,Z=g.X,g.Y,g.Z; a=(X-P['hand'][0])*fdir[0]+(Y-P['hand'][1])*fdir[1]+(Z-P['hand'][2])*fdir[2]; s2=(Q-P['elbow'])@f2; jb=P['finger-2-1']-P['finger-5-1']; dor=u_(np.cross(fdir,jb)); dor=dor*np.sign(dor@lat); yl=(Q-P['hand']-fdir*.045)@dor; tl=u_(jb-fdir*(jb@fdir)); lr=(Q-(P['finger-2-1']+P['finger-5-1'])/2)@tl
rw=float(RT[np.argmin(np.abs(ss_-.246)),:].mean()); rj=np.sqrt(((Q-PC(s2))**2).sum(-1))-np.interp(s2,[.20,.246,.300],[rw,rw,.014])+.0010; rj=np.maximum(rj,s2-.300); halus=lambda p,q,k:(lambda t:p*t+q*(1-t)-k*t*(1-t))(np.clip(.5+.5*(q-p)/k,0,1))
f=halus(dt-.0040,rj-.0010,.022); f=g.S(f.astype(F4),.0045); f=np.minimum(f,dt-.0036); f=np.where(s2<.250,np.minimum(f,rj-0.*rj),f); ujung=a-(.090-.35*np.clip(np.abs(lr)-.018,0,.05)); bts=mx(ujung.astype(F4),(.238-s2).astype(F4),(-.004-yl-.10*np.clip(.03-a,0,.05)).astype(F4),(lr-.040).astype(F4))
jala(g,'x',mx(f,-(f+.0046),bts),3400); m=[np.asarray(a_) for a_ in lapis.pop('x')[:3]]; k.tambah('kolluk__rantai',m); jala(g,'x',mx((np.hypot(f+.0014,bts+.0006)-.0038).astype(F4),(.262-s2).astype(F4)),2300); m=[np.asarray(a_) for a_ in lapis.pop('x')[:3]]; k.tambah('kolluk__besi',m)
o={}
for n,m in k.hasil().items(): m=m[:4] if n.endswith('pelat_kaki') else m[:3]; c=cermin([m])[0]; o[n+'#ki'],o[n+'#ka']=m,c
simpan('lengan.npy',o); jumlah(o)
