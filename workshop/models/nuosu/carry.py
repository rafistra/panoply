# selendang kulit bercakram tulang dari bahu kanan ke pinggul kiri, pedang lurus tanpa pelindung tangan dalam sarung lak hitam, tombak panjang (ruang sendiri: ujung bawah di titik nol) -> bawaan.npy, tombak.npy
from toolkit import *
pi=np.pi; K=Kaku(); rng=np.random.default_rng(12); Z=muat('zirah.npy'); CZ=-.015
# ---- selendang: garis di atas zirah, didorong keluar sampai tidak menyentuh apa pun
q=np.load(SINI+'luar_atas.npz'); zq=np.load(SINI+'luar_zirah.npz'); KZ=Kulit(np.minimum(zq['zr'],.2),zq['lo'],float(zq['h'])); D_=np.concatenate([titik_permukaan(m[0],m[2],.004) for m in Z.values()]); kt=cKDTree(D_)
v=np.concatenate([Z[n][0] for n in('zirah__lak_sisik','zirah__lak_tepi')]); az=np.arctan2(v[:,0],v[:,2]-CZ); ra=np.hypot(v[:,0],v[:,2]-CZ)
def rok_r(t,y): k=(np.abs((az-t+pi)%(2*pi)-pi)<.12)&(np.abs(v[:,1]-y)<.030); return ra[k].max() if k.any() else .2
H_=np.array([.262,-.668,.010])      # titik gantung di pinggul kiri
dep=np.array([[-.100,-.100,-.040],[-.098,-.150,.045],[-.072,-.220,.100],[-.018,-.330,.125],[.060,-.440,.125],[.140,-.540,.110],[.205,-.610,.075]]); blk=np.array([[.205,-.615,-.085],[.130,-.530,-.145],[.045,-.420,-.160],[-.030,-.300,-.160],[-.080,-.190,-.130],[-.102,-.120,-.085]]); P0=np.vstack([dep,[[.245,-.660,.030],[.250,-.668,-.020]],blk,dep[:1]]); n=len(P0); c=Cs(np.arange(n),P0,bc_type='periodic')(np.linspace(0,n-1,241)[:-1])
LZ=lambda p:KZ.at(p)
for it in range(60):      # jarak ke kain .006, jarak ke zirah .0062
    nn=KZ.n(c); at=c[:,1]>-.56; f=KZ.at(c); c=c+nn*(np.where(at,np.where(f<.0065,.0065-f,(.0065-f)*.3),0))[:,None]*.5; d,i=kt.query(c); kl=np.maximum(.0072-d,0)*(d<.05); ar=np.where(at[:,None],nn,u_((c-[0,0,CZ])*[1,0,1])); c=c+ar*kl[:,None]
    for j in np.where(~at)[0]:
        t=np.arctan2(c[j,0],c[j,2]-CZ); r=np.hypot(c[j,0],c[j,2]-CZ); rb=rok_r(t,c[j,1])+.0075
        if r<rb: c[j,[0,2]]=[rb*np.sin(t),CZ+rb*np.cos(t)]
    for j,ii in enumerate(kt.query_ball_point(c,.024)):      # di atas zirah, tidak menyelip di baliknya
        if at[j] and ii: q_=D_[ii]-c[j]; t_=q_@nn[j]; k=(np.linalg.norm(q_-np.outer(t_,nn[j]),axis=1)<.0175)&(np.abs(t_)<.022); k.any() and (need:=t_[k].max()+.0036)>0 and c.__setitem__(j,c[j]+nn[j]*need*.6)
    c=N.gaussian_filter1d(c,1.6 if it<50 else .7,axis=0,mode='wrap')
d=kt.query(c)[0]; print('selendang ke zirah mm',round(d.min()*1000,1),'ke kain mm',round(KZ.at(c[c[:,1]>-.5]).min()*1000,1)); nq=np.where((c[:,1]>-.56)[:,None],KZ.n(c),u_((c-[0,0,CZ])*[1,0,1])); nq=u_(N.gaussian_filter1d(nq,5,axis=0,mode='wrap')); c2,n2=np.vstack([c,c[:2]]),np.vstack([nq,nq[:2]]); pita_di(K,'selendang__kulit_cokelat',c2,n2,.0145,.0028,-.0012); ln=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(c2,axis=0),axis=1))]); X_=u_(np.cross(u_(np.gradient(c2,axis=0)),n2))
for s0 in np.arange(.006,ln[-1]-.01,.0262):      # cakram tulang bundar berlubang tengah
    p=np.array([np.interp(s0,ln,c2[:,k]) for k in range(3)]); m=u_(np.array([np.interp(s0,ln,n2[:,k]) for k in range(3)])); x=u_(np.cross(m,[.3,1.,.1])); R_=np.stack([x,m,np.cross(x,m)],1); bubut(K,'selendang__tulang',[0,.0022,.0034,.0036,.0030],[.0116,.0116,.0098,.0055,.0022],16,R=R_,T=p+m*.0024); K.bola('selendang__kulit_cokelat',p+m*.0054,.0026,(1,1,1),0)
# ---- pedang 79 cm: sarung 62 cm
KH=Kaku(); LS=.640; w_,t_=.0200,.0098; B=lambda nm,y,w,t,pang=2.6,k=KH,nn=18:balok(k,nm,np.asarray(y,float),w,t,pang,nn=nn)
B('pedang__lak_hitam',[-LS,-LS+.002,-LS+.020,-.004,0],[w_*.80,w_*.90,w_,w_*1.04,w_*1.04],t_); SG=(-.075,-.235)
for y0 in(-.030,-.155,-.300,-.420,-.560): B('pedang__perak',[y0-.0085,y0-.0078,y0+.0078,y0+.0085],w_*1.04+.0010,t_+.0010)
B('pedang__perak',[-LS-.0016,-LS-.001,-LS+.030,-LS+.031],[w_*.84,w_*.93+.001,w_+.0012,w_+.0010],t_+.0011); B('pedang__lak_merah',[-LS+.034,-LS+.035,-LS+.042,-LS+.043],w_+.0008,t_+.0008)
for y0 in SG:
    for k in range(4): w=np.linspace(0,2*pi,25)[:-1]; yy=y0-.009+.006*k; KH.pipa('pedang__tali_kulit',np.stack([np.sign(np.cos(w))*np.abs(np.cos(w))**.8*(w_*1.04+.0022),yy+0*w,np.sign(np.sin(w))*np.abs(np.sin(w))**.8*(t_+.0022)],1),.0022,True,ns=5)
B('pedang__perak',[.0006,.0012,.0110,.0118],[.0165,.0176,.0172,.0160],[.0098,.0108,.0106,.0096]); B('pedang__lak_hitam',[.0118,.0124,.060,.128,.1286],[.0138,.0140,.0128,.0138,.0136],[.0094,.0096,.0092,.0096,.0094],2.2)
for y0 in(.045,.085,.120): B('pedang__perak',[y0-.0030,y0-.0026,y0+.0026,y0+.0030],.0143,.0103,2.2)
bubut(KH,'pedang__perak',[.1286,.1292,.1330,.1352,.1364],[.0150,.0225,.0235,.0190,.0060],26)      # cakram di pangkal gagang
A_=np.concatenate([titik_permukaan(m[0],m[2],.006) for m in KH.hasil().values()]); BJ=muat('kain.npy'); LGN=muat('lengan.npy'); TN=np.concatenate([titik_permukaan(BJ['celana__kain_celana'][0],BJ['celana__kain_celana'][2],.008),titik_permukaan(BJ['lutut__kain_lutut'][0],BJ['lutut__kain_lutut'][2],.008),c]); ktb=cKDTree(np.concatenate([D_,TN])); sb=np.concatenate([BJ['baju__kain_baju'][0],LGN['lengan__lak_lengan'][0]]); lg=lengan_siaga('ki',sb); ka=cKDTree(lg); best=None; sb_=c[np.argmin(c[:,1])]; print('titik terendah selendang',sb_.round(3))
for (pit,yaw),Rm in arah_pedang((-8,2,12,22),(18,26,34,42,50)):
    for zz in(-.02,.02,.06,.10,.13):
        for xx in np.arange(.18,.36,.005):
            T_=np.array([xx,-.640,zz])-Rm@np.array([w_,SG[0],0]); Q=A_@Rm.T+T_; d,_=ktb.query(Q,distance_upper_bound=.05)
            if d.min()>.0042: break
        else: continue
        dl=np.minimum(ka.query(Q,distance_upper_bound=.2)[0],.2).min(); g1=Rm@np.array([w_+.004,SG[0],0])+T_; n_=xx+max(0,.016-dl)*25+max(0,yF+.16-Q[:,1].min())*5+abs(pit-32)*.0006+.6*np.linalg.norm(g1-sb_)*.3
        if best is None or n_<best[0]: best=(n_,pit,yaw,zz,xx,Rm,T_,dl,Q[:,1].min())
_,pit,yaw,zz,xx,Rm,T_,dl,low=best; print('pedang miring',pit,'yaw',yaw,'z',zz,'x',round(xx,3),'lengan mm',round(dl*1000,1),'terendah',round(low,3))
for nn_,m in KH.hasil().items(): K.tambah(nn_,putar(m,Rm,T_))
for y0 in SG:      # tali dari selendang ke lilitan sarung
    p1=Rm@np.array([w_*1.04+.0015,y0,0])+T_; i=int(np.argmin(np.linalg.norm(c2-p1,axis=1)+.4*np.abs(c2[:,1]-p1[1]-.03))); pa=c2[i]+n2[i]*.0030; mid=(pa+p1)/2+u_((pa+p1)/2*[1,0,1])*.008; g=Cs(np.arange(4),np.array([c2[i]-X_[i]*.0150*np.sign(X_[i][1]+1e-9)*-1*0+n2[i]*.004+[0,.012,0],pa+[0,-.010,0],mid,p1]))(np.linspace(0,3,24))
    for _ in range(25): d=ktb.query(g)[0]; g=g+u_(g*[1,0,1]+[0,0,-CZ])*(N.gaussian_filter1d(np.maximum(.0042-d,0)*(np.arange(24)>8)*(np.arange(24)<23),1.2)*.9)[:,None]
    K.pipa('selendang__tali_kulit',g,.0029,ns=6)
    w=np.linspace(0,2*pi,17)[:-1]; K.pipa('selendang__tali_kulit',c2[i]+np.outer(np.cos(w)*.0172,X_[i])+np.outer(np.sin(w)*.0062,n2[i])+n2[i]*.0012,.0024,True,ns=6)
o={n:m[:3] for n,m in K.hasil().items()}; simpan('bawaan.npy',o); jumlah(o)
# ---- tombak 3,5 m: gagang kayu, mata 30 cm
KT=Kaku(); LT=3.20; y=np.r_[.060,np.linspace(.065,LT,34)]; balok(KT,'tombak__kayu',y,.0148-.0030*y/LT,.0148-.0030*y/LT,2.,nn=14); balok(KT,'tombak__besi',np.array([0,.012,.055,.095,.100]),np.array([.0015,.0080,.0150,.0164,.0156]),np.array([.0015,.0080,.0150,.0164,.0156]),2.,nn=14); balok(KT,'tombak__besi',np.array([LT-.090,LT-.088,LT-.01,LT+.035,LT+.055]),np.array([.0130,.0140,.0132,.0095,.0085]),np.array([.0130,.0140,.0132,.0090,.0064]),2.,nn=14)
yb=np.array([0,.015,.050,.095,.170,.215,.238,.248]); wb=np.array([.0080,.0110,.0195,.0215,.0165,.0098,.0040,.0006]); tb=np.array([.0060,.0060,.0054,.0050,.0040,.0030,.0020,.0006]); s=np.linspace(0,yb[-1],26); w1,t1=np.interp(s,yb,wb),np.interp(s,yb,tb); a=np.array([0,.5*pi,pi,1.5*pi]); S=np.stack([np.stack([w1*np.cos(x),LT+.050+s,t1*np.sin(x)],1) for x in a],1)
for i in range(4): g=np.stack([S[:,i],S[:,(i+1)%4]],1); m=kisi(g); c0=g.mean(1)*[0,1,0]; ok=(m[1]*((m[0]-np.repeat(c0,2,0)))).sum()>0; KT.tambah('tombak__baja',m[:3] if ok else (m[0],-m[1],m[2][:,::-1]))
for k in range(9): w=np.linspace(0,2*pi,15)[:-1]; KT.pipa('tombak__tali_kulit',np.stack([.0135*np.cos(w),LT-.100-.0046*k+.0006*np.sin(w),.0135*np.sin(w)],1),.0022,True,ns=5)
o={n:m[:3] for n,m in KT.hasil().items()}; simpan('tombak.npy',o); jumlah(o); print('tombak m',round(max(m[0][:,1].max() for m in o.values()),3))
