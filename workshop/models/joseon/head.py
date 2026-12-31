# helm cheomju: empat pelat besi pada empat bilah, tepi lebar, kenop berumbai, pelindung leher tiga baris lempeng -> kepala.npy
from toolkit import *
K=Kaku(); rng=np.random.default_rng(5); ZC=.004; YR=.032
# mangkuk: s = 0 (tepi) sampai 1 (puncak); melebar ke bawah dan menyempit ke atas
SY=np.array([0,.10,.25,.42,.58,.72,.84,.93,1.]); YY=np.array([0,.022,.058,.098,.134,.163,.186,.200,.208]); RR=np.array([1.,.995,.975,.905,.785,.620,.420,.235,.085]); fy,fr=Cs(SY,YY),Cs(SY,RR); AX,AZ=.1070,.1250
def M(t,s,o=0.):
    t,s=np.broadcast_arrays(np.asarray(t,float),np.asarray(s,float)); r=fr(s); P0=np.stack([AX*r*np.sin(t),YR+fy(s),ZC+AZ*r*np.cos(t)],-1); e=1e-3
    dt=np.stack([AX*r*np.cos(t),0*t,-AZ*r*np.sin(t)],-1); s2=np.clip(s,e,1-e); ds=np.stack([AX*fr(s2,1)*np.sin(t),fy(s2,1),AZ*fr(s2,1)*np.cos(t)],-1); n=u_(np.cross(ds,dt)); n=n*np.sign((n*[1,.3,1]*(P0-[0,YR+.03,ZC])).sum(-1,keepdims=True)); return P0+n*(np.asarray(o)[...,None] if np.ndim(o) else o)
luar=lambda Q:Q-np.array([0,YR+.03,ZC]); D8=np.pi/4
for i in range(4): K.lembar('kabuto_mangkuk__besi_lak',lambda a,b:M(a,b),np.linspace(i*np.pi/2-.02+D8*0,(i+1)*np.pi/2+.02,25),np.linspace(0,1,24),.0008*(i%2)*0,.0015,luar)
# empat bilah penguat bertepi gelombang di sambungan pelat, dengan paku
for i in range(4):
    t0=i*np.pi/2; vs=np.linspace(.0,.985,46); lb=lambda s:(.0125-.0040*s+.0016*np.abs(np.sin(s*np.pi*9)))/(np.maximum(fr(s),.12)*(AZ if i%2 else AX)); K.lembar('kabuto_bilah__besi_lak',lambda a,b,t0=t0:M(t0+a*lb(b),b),np.linspace(-1,1,5),vs,.0016,.0014,luar)
    K.pipa('kabuto_bilah__besi_lak',M(np.full(46,t0),vs,.0032),.0017,ns=6)
    for s in np.linspace(.07,.90,8):
        for sg in(1,-1): p=M(np.array([t0+sg*lb(s)*.62]),np.array([s]),.0030); n=u_(M(np.array([t0+sg*lb(s)*.62]),np.array([s]),.0040)-p); paku(K,'kabuto_bilah__paku',p,n,.0030,.0018)
# pita tepi dan tepi lebar 4 cm, 6,5 cm di depan, miring sedikit ke bawah
a=np.linspace(0,2*np.pi,97); K.lembar('kabuto_tepi__besi_lak',lambda a_,b:M(a_,b),a,np.linspace(.0,.085,4),.0030,.0014,luar)
def lebar(t): return .040+.026*np.clip(np.cos(t),0,1)**3
def T(t,u):      # u = 0 di mangkuk, 1 di ujung
    t,u=np.broadcast_arrays(np.asarray(t,float),np.asarray(u,float)); L=lebar(t)*u; mir=.30; n=u_(np.stack([np.sin(t)/AX,0*t,np.cos(t)/AZ],-1)*[1,0,1]); return np.stack([AX*np.sin(t),0*t+YR+.0015,ZC+AZ*np.cos(t)],-1)+n*(.0012+L*np.cos(mir))[...,None]-np.array([0,1.,0])*(L*np.sin(mir)+.004*u**2)[...,None]
K.lembar('kabuto_tepi__besi_lak',T,a,np.linspace(0,1,7),0.,.0014,lambda Q:0*Q+[0,1.,0]); K.pipa('kabuto_tepi__besi_lak',T(a[:-1],1.),.0019,True,ns=7)
for t in np.linspace(0,2*np.pi,29)[:-1]: p=M(np.array([t+.11]),np.array([.045]),.0044); paku(K,'kabuto_tepi__paku',p,u_(p*[1,0,1]-[0,0,ZC]),.0032,.0018)
# kenop: dudukan berkelopak, leher, permata; rumbai merah tua di bawahnya
pc=np.array([0,YR+.208,ZC]); fr_=lambda Q:pc+Q[:,[0,2,1]]*[1,1,1]
th=np.linspace(0,2*np.pi,73); us=np.linspace(0,1,5); K.lembar('kabuto_kenop__kuningan',lambda a_,b:M(a_,np.clip(1-b*(.150+.028*np.cos(a_*8)),.6,1)),th,us,.0030,.0013,luar)
prof=[(.0125,.000),(.0128,.004),(.0088,.008),(.0072,.013),(.0074,.0165),(.0115,.0195),(.0150,.0250),(.0155,.0305),(.0125,.0370),(.0070,.0430),(.0020,.0475),(.0003,.0490)]
t_=np.linspace(0,2*np.pi,21)[:-1]; S=np.array([[pc+[r*np.sin(x),y,r*np.cos(x)] for x in t_] for r,y in prof]); m=kisi(S,True); K.tambah('kabuto_kenop__kuningan',m[:3] if (m[1]*(m[0]-pc-[0,.02,0])).sum()>0 else (m[0],-m[1],m[2][:,::-1]))
for i in range(64):      # helai rumbai: keluar dari leher kenop lalu jatuh di atas mangkuk
    t=rng.uniform(0,2*np.pi); s1=rng.uniform(.52,.66); ss_=np.linspace(.985,s1,9); q=M(np.full(9,t)+rng.normal(0,.05)*np.linspace(0,1,9)**2,ss_,.0050+.0062*rng.uniform(.2,1)*np.ones(9)); q=np.concatenate([[pc+[.0060*np.sin(t),.0135,.0060*np.cos(t)],pc+[.0135*np.sin(t),.0125,.0135*np.cos(t)]],q[1:]]); K.pipa('kabuto_rumbai__rumbai',Cs(np.arange(len(q)),q)(np.linspace(0,len(q)-1,11)),.0025*np.linspace(1,.55,11),ns=5)
# ================= pelindung leher: tiga baris lempeng dari pelipis ke belakang =================
A0=W(62); hgt=.0425
def NK(t,y,o=0.):      # y = jarak turun dari tepi mangkuk
    t,y=np.broadcast_arrays(np.asarray(t,float),np.asarray(y,float)); fl=.006*(y/.12)+.020*(y/.12)**2; pb=np.clip((np.pi-np.abs(t))/np.pi,0,1); n=np.stack([np.sin(t),0*t,np.cos(t)],-1); return np.stack([(AX-.0035)*np.sin(t),YR+.004-y,ZC+(AZ-.0035)*np.cos(t)],-1)+n*(fl+np.asarray(o))[...,None]
nl=np.array([1.,0,1.])
nkr=lambda t,y:u_(np.stack([np.sin(t),0*t+.15,np.cos(t)],-1))
KL=np.linspace(A0,2*np.pi-A0,65); K.lembar('kabuto_leher__kulit_dalam',lambda a_,b:NK(a_,b),KL,np.linspace(.0,3*hgt-.004,8),-.0022,.0016,lambda Q:Q*nl)
nk=36; lw=(2*np.pi-2*A0)/nk; TB=.0013; A_=.0020; NP=0
exec(open(SINI+'plate.py',encoding='utf8').read())
for i in range(3):
    for m_ in range(nk):
        c_=A0+lw*(m_+.5); y0,y1=i*hgt+(.004 if i==0 else 0),(i+1)*hgt+(.007 if i<2 else 0); pot=0 if i<2 else .016*np.clip((.55-min(c_-A0,2*np.pi-A0-c_))/.55,0,1)**1.5
        j=lempeng_(K,'kabuto_leher__pelat',lambda C,S_:NK(C,-S_),lambda C,S_:nkr(C,-S_),c_,lw,-y0,-y1+pot,lambda S_:.0008+0*S_,bb=1,warna=rng.uniform(.82,1.12)); NP+=1; j(c_,-y0-.0085,0,.0040,.0021); j(c_+lw*.46,-y0-hgt*.66,lw*.27,0,.0017)
print('lempeng leher',NP)
q=np.concatenate([NK(KL,0*KL+3*hgt-.016*np.clip((.55-np.minimum(KL-A0,2*np.pi-A0-KL))/.55,0,1)**1.5,.0022),NK(np.full(14,2*np.pi-A0),np.linspace(3*hgt-.020,.004,14),.0022)]); q2=NK(np.full(14,A0),np.linspace(.004,3*hgt-.020,14),.0022); K.pipa('kabuto_leher__tepi_kulit',np.concatenate([q2,q]),.0036,ns=7)
# tali dagu dari kedua sisi, diikat di bawah dagu
z=np.load(SINI+'medan.npz')['dT']; KW=Kulit(z,np.array([-.47,yF-.04,-.40]),.004); c=Cs(np.arange(6),np.array([NK(np.array(A0+.10),np.array(.070),-.0045),[.074,-.066,.052],[.050,-.103,.060],[.024,-.122,.064],[.006,-.126,.065],[0,-.126,.0655]]))(np.linspace(0,5,34)); c[8:]=KW.tempel(c[8:],.0030,4); c=N.gaussian_filter1d(c,1.2,axis=0,mode='nearest')
for sg in(1,-1): K.pipa('kabuto_tali__tali_dagu',c*[sg,1,1],.0023,ns=6)
pk=c[-1]; K.bola('kabuto_tali__tali_dagu',pk+[0,0,.0022],.0052,(1.3,1,.9),2)
for sg,L in((1,.036),(-1,.030)): e=Cs(np.arange(4),np.array([pk+[0,0,.003],pk+[sg*.004,-.010,.007],pk+[sg*.007,-.022,.0085],pk+[sg*.009,-L,.009]]))(np.linspace(0,3,10)); K.pipa('kabuto_tali__tali_dagu',e,.0021,ns=6)
# lapisan dalam dari kapas
K.lembar('kabuto_dalam__kapas',lambda a_,b:M(a_,b),np.linspace(0,2*np.pi,61),np.linspace(.02,1,22),-.0052,.0042,luar)
o={n:(m if n.endswith('__pelat') else m[:3]) for n,m in K.hasil().items()}; simpan('kepala.npy',o); jumlah(o); H=MANEKIN['manekin'][0]; H=H[H[:,1]>YR]; t=np.arctan2(H[:,0]/AX,(H[:,2]-ZC)/AZ); r=np.hypot(H[:,0]/AX,(H[:,2]-ZC)/AZ); sy=np.interp(H[:,1]-YR,YY,SY); print('kepala ke mangkuk mm',round(((fr(sy)-r)*AX).min()*1000,1),'tinggi',round(max(m[0][:,1].max() for m in o.values())-YR,3))
