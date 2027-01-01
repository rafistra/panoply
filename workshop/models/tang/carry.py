# hengdao (pedang lurus) tergantung dua tali di pinggul kiri, dan tombak panjang (ruang sendiri: ujung bawah di titik nol, y ke atas) -> bawaan.npy, tombak.npy
from toolkit import *
K=Kaku(); q=np.load(SINI+'luar_zirah.npz'); qa=np.load(SINI+'luar_atas.npz'); R0=muat('rok.npy')
KH=Kaku(); LS=.720; w_,t_=.0155,.0088      # sarung 72 cm, gagang 19 cm
def batang(nm,y,w,t,pang=3.): balok(KH,nm,np.asarray(y,float),w,t,pang,nn=18)
batang('hengdao__lak_hitam',[-LS,-LS+.002,-.004,0],w_,t_); batang('hengdao__perak',[-LS-.0015,-LS-.001,-LS+.036,-LS+.037],w_+.0010,t_+.0010); batang('hengdao__perak',[-.020,-.019,.001,.0015],w_+.0012,t_+.0012)
SG=(-.110,-.290)
for y0 in SG: batang('hengdao__perak',[y0-.011,y0-.010,y0+.010,y0+.011],w_+.0011,t_+.0011); t=np.linspace(0,2*np.pi,15)[:-1]; KH.pipa('hengdao__perak',np.stack([w_+.0075+.0070*np.cos(t),y0+.0070*np.sin(t),0*t],1),.0014,True,ns=6)
batang('hengdao__perak',[.0020,.0030,.0075,.0085],.0235,.0120,2.6); y=np.linspace(.0085,.170,40); batang('hengdao__kulit_hitam',y,.0135+.0005*np.sin(y*1100),.0092+.0005*np.sin(y*1100),2.4); batang('hengdao__perak',[.160,.161,.172,.173],.0146,.0102,2.4); t=np.linspace(0,2*np.pi,33)[:-1]; KH.pipa('hengdao__perak',np.stack([.0230*np.cos(t),.190+.0205*np.sin(t),0*t],1),.0044,True,ns=8)
G=KH.hasil(); A=np.concatenate([titik_permukaan(m[0],m[2],.008) for m in G.values()]); X=np.concatenate([titik_permukaan(m[0],m[2],.008) for D in(muat('zirah.npy'),R0) for n,m in D.items()]); kt=cKDTree(X)
def lengan(sd):      # titik lengan pada pose siaga
    sg=1 if sd=='ki' else -1; Kn=muat('kain.npy'); v=np.concatenate([MANEKIN['tangan'][0],muat('lengan.npy')['kolluk__kulit_lengan'][0],Kn['jubah__kain_jubah'][0]]); v=v*[sg,1,1]; v=v[(v[:,0]>.16)&(v[:,1]<-.25)&((v[:,0]>.235)|(v[:,1]>-.6))]; f1=u_(P['hand']-P['elbow']); pr=(v-P['elbow'])@f1; Rs,Rk=sumbu([0,0,1],16),sumbu([0,0,1],-8); bw=np.clip(pr/.04+.5,0,1)[:,None]; u=v-P['elbow']; return (((u@Rk.T)*bw+u*(1-bw)+P['elbow']-P['shoulder'])@Rs.T+P['shoulder'])*[sg,1,1]
ka=cKDTree(lengan('ki')); best=None; YS=-.600
for yaw in(-5,5,15):
    for pit in(24,32,40,48):
        dr=np.array([np.sin(W(yaw))*np.cos(W(pit)),-np.sin(W(pit)),-np.cos(W(yaw))*np.cos(W(pit))]); up=u_(np.array([0,1.,0])-dr*dr[1]); R=np.stack([up,-dr,np.cross(up,-dr)],1)      # sisi bercincin menghadap ke atas
        for zz in(.04,.08,.12):
            for x in np.arange(.150,.340,.005):
                T_=np.array([x,YS-.050,zz])-R@np.array([w_,SG[0],0]); Q=A@R.T+T_; d,_=kt.query(Q,distance_upper_bound=.05)
                if d.min()>.0035: break
            else: continue
            dl=np.minimum(ka.query(Q,distance_upper_bound=.2)[0],.2).min(); low=Q[:,1].min(); n_=x+max(0,.015-dl)*25+max(0,yF+.10-low)*5+abs(pit-34)*.0006+abs(zz-.08)*.1
            if best is None or n_<best[0]: best=(n_,yaw,pit,zz,x,R,T_,dl,low)
_,yaw,pit,zz,x,Rt,Tt,dl,low=best; print('hengdao yaw',yaw,'miring',pit,'z',zz,'x',round(x,3),'ke lengan mm',round(dl*1000,1),'terendah',round(low,3))
for n,m in G.items(): K.tambah(n,putar(m,Rt,Tt))
CZ=-.015; sb=np.concatenate([R0['sabuk__kulit_hitam'][0]]); az=np.arctan2(sb[:,0],sb[:,2]-CZ); ra=np.hypot(sb[:,0],sb[:,2]-CZ); kl=(sb[:,1]>YS-.02)
def Sb(t,y,o): r=np.percentile(ra[kl&(np.abs(az-t)<.08)],90)+o; return np.array([r*np.sin(t),y,CZ+r*np.cos(t)])
for y0 in SG:
    p1=Rt@np.array([w_+.0140,y0,0])+Tt; t0=np.arctan2(p1[0],p1[2]-CZ); pa,pb=Sb(t0,YS+.018,.0030),Sb(t0,YS-.020,.0040); mid=(pb+p1)/2+np.array([np.sin(t0),0,np.cos(t0)])*.006; c=Cs(np.arange(4),np.array([pa,pb,mid,p1]))(np.linspace(0,3,22)); ar=u_((c-[0,0,CZ])*[1,0,1])
    for _ in range(25): d=kt.query(c)[0]; c=c+ar*(N.gaussian_filter1d(np.maximum(.0040-d,0)*(np.arange(22)>7)*(np.arange(22)<21),1.2)*.9)[:,None]
    K.pipa('hengdao__tali_kulit',c,.0026,ns=6); a=Sb(t0,YS,0.); n_=np.array([np.sin(t0),0,np.cos(t0)]); w=np.linspace(0,2*np.pi,17)[:-1]; K.pipa('hengdao__tali_kulit',a+np.outer(np.cos(w)*.0195,[0,1.,0])+np.outer(np.sin(w)*.0060,n_)-n_*.0015,.0024,True,ns=6)
o={n:m[:3] for n,m in K.hasil().items()}; simpan('bawaan.npy',o); jumlah(o)
# ================= tombak 2,55 m: gagang kayu merah, mata baja bertulang, rumbai merah =================
KT=Kaku(); LT=2.245; y=np.r_[.050,np.linspace(.055,LT,26)]; balok(KT,'tombak__kayu_merah',y,.0142-.0022*y/LT,.0142-.0022*y/LT,2.,nn=14); bubut(KT,'tombak__besi',[(0,.0015),(.012,.0075),(.045,.0142),(.085,.0156),(.090,.0148)],nn=14) if 0 else balok(KT,'tombak__besi',np.array([0,.012,.045,.085,.090]),np.array([.0015,.0075,.0142,.0158,.0150]),np.array([.0015,.0075,.0142,.0158,.0150]),2.,nn=14)
balok(KT,'tombak__besi',np.array([LT-.075,LT-.073,LT-.01,LT+.045,LT+.062]),np.array([.0130,.0140,.0140,.0105,.0100]),np.array([.0130,.0140,.0140,.0098,.0070]),2.,nn=14)
yb=np.array([0,.010,.045,.090,.150,.205,.232,.243]); wb=np.array([.0098,.0130,.0215,.0235,.0185,.0105,.0045,.0006]); tb=np.array([.0062,.0060,.0056,.0050,.0042,.0032,.0022,.0006]); s=np.linspace(0,yb[-1],26); w1,t1=np.interp(s,yb,N.gaussian_filter1d(wb,.3,mode='nearest')),np.interp(s,yb,tb); a=np.array([0,.5*np.pi,np.pi,1.5*np.pi]); S=np.stack([np.stack([w1*np.cos(x),LT+.058+s,t1*np.sin(x)],1) for x in a],1)
for i in range(4): g=np.stack([S[:,i],S[:,(i+1)%4]],1); m=kisi(g); cc_=g.mean((0,1))*[1,0,1]; c0=g.mean(1)*[0,1,0]; ok=(m[1]*((m[0]-np.repeat(c0,2,0)))).sum()>0; KT.tambah('tombak__baja',m[:3] if ok else (m[0],-m[1],m[2][:,::-1]))
rng=np.random.default_rng(4)
for i in range(64): f=i*2.39996; r0=.0135; L=.115+rng.uniform(-.02,.012); e=np.array([np.cos(f),0,np.sin(f)]); KT.pipa('tombak__rambut_merah',np.array([[0,LT-.045,0]+e*r0,[0,LT-.056,0]+e*(r0+.014),[0,LT-.045-L*.6,0]+e*(r0+.017+rng.uniform(-.003,.004)),[0,LT-.045-L,0]+e*(r0+.011+rng.uniform(-.004,.006))]),.0026,ns=5)
balok(KT,'tombak__emas',np.array([LT-.050,LT-.049,LT-.038,LT-.037]),.0158,.0158,2.,nn=16)
o={n:m[:3] for n,m in KT.hasil().items()}; simpan('tombak.npy',o); jumlah(o); print('tombak m',round(max(m[0][:,1].max() for m in o.values()),3))
