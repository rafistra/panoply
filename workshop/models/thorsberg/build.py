# Prajurit Jermanik dengan helm topeng Thorsberg sekitar tahun 220: topeng perak berlubang T, dua cakram dada, tunik dan jubah dari rawa
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/roman/kit.py').read(),'roman/kit.py','exec'))
Z=Zirah('thorsberg'); K=Z.K
Z.bahan('besi','besi_tempa','besi_gelap','besi_terang','perunggu','perunggu_terang','linen','linen_cawat','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','kayu_gagang','kayu','kayu_perisai','tali_pegangan','tepi_perisai','kulit','tepi_sepatu','kuningan','tulang_gagang','gelap','rantai','emas_sepuh','perak',perak_topeng='perak #c6c8c6',bilah_emas='perak #cdb075',rantai_kuning='rantai #b08a48',kain_gelap='wol_halus #2c2623',wol_celana='wol_halus #6f4030',wol_tunik='wol_halus #97402f',wajik='wol_halus #7e3427',tenun_gelap='pita #2c3a55',tenun_terang='pita #c9a55a',wol_jubah='wol_halus #33472f',umbai_kuning='pita #cfa63f',umbai_hitam='pita #26221f',kulit_sepatu='kulit #5f3d27',selempang_='kulit #6d4028',kayu_abu='kayu_tombak #a78d63',muka=dict(jenis='ubin',peta='shield.jpg',kasar=.75))
Z.celana('celana','wol_celana',gombrong=.0)
Z.sepatu_tali('sepatu','kulit_sepatu',tinggi=.060)
Z.tunika(n=9000,hem=-.960,lengan=.515,lengan_prof=[(0,.005),(.20,.007),(.38,.005),(.515,.003)])
q_w=lambda P:np.abs((P[:,1]+.7*np.abs(P[:,0])+5)%.030-.015)+0*P[:,0]; lg=lambda P:np.abs(P[:,0])-.205
Z.hias_kain('tunik__wol_tunik','wajik',lg,lambda P:.0026-np.abs((P[:,1]*.9+P[:,2]*1.1+5)%.042-.021),o=.0005,bagi=1); Z.hias_kain('tunik__wol_tunik','wajik',lg,lambda P:.0026-np.abs((P[:,1]*.9-P[:,2]*1.1+5)%.042-.021),o=.0005,bagi=1)
f,_=Z.jalan_lengan(); ck=f(ALL-.012); tk=u_(f(ALL-.012,1)); s_=lambda P:(P*[1,1,1]*np.where(P[:,:1]>0,1.,-1.)*[1,0,0]+P*[0,1,1]-ck)@tk
Z.hias_kain('tunik__wol_tunik','tenun_gelap',lg,lambda P:s_(P)+.024,lambda P:.020-s_(P),o=.0009,bagi=1); Z.hias_kain('tunik__wol_tunik','tenun_terang',lg,lambda P:s_(P)+.021,lambda P:-.002-s_(P),lambda P:.0034-np.abs((P[:,1]+P[:,2]+5)%.0125-.00625),o=.0016,bagi=2)
Z.hamata('rantai',n=14000,hem=-.880,lengan=.205,tepi='rantai_kuning',tepi_w=.011,tepi_di=('hem','lengan'))
KP=Kaku(); LB=.70; g=sarung_pedang(KP,LB,[(0,.0290),(.6,.0275),(.95,.0240),(1,.0200)],kulit='kulit_sarung',logam='perunggu_terang',gelang=(.13,.31),ujung=.055,mulut=.020,nm='pedang',pang=3.,gelang_h=.006,cincin=False)
xs=np.linspace(-1,1,17); [KP.isi('pedang__bilah_emas',[Sj.pita(np.stack([0*xs,.220+.1275*xs,z*(.0118+.0050*np.sqrt(np.clip(1-(xs*1.02)**8,0,1)))],1),np.repeat([[1.,0,0]],17,0),.0030,.0062)]) for z in(1,-1)]; [kepala_griffin(KP,'pedang__bilah_emas',[0,y,.0155],[0,a,.25],[0,0,1.],sk=.34,jenis='elang') for y,a in((.345,1.),(.095,-1.))]
gagang_sarung(KP,'pedang__kayu_gagang',GP=0.062); bubut(KP,'pedang__kayu_gagang',[-.004,-.002,.012,.020,.022],[.010,.030,.034,.026,.012],24); bubut(KP,'pedang__kayu_gagang',[-.100,-.098,-.086,-.070,-.060,-.058],[.004,.020,.030,.029,.018,.008],24)
for y,r in((.010,.0345),(-.080,.0305)): a=np.linspace(0,2*np.pi,13)[:-1]; paku(KP,'pedang__perunggu_terang',np.stack([r*np.cos(a),0*a+y,r*np.sin(a)],1),np.stack([np.cos(a),0*a,np.sin(a)],1),.0042,.0026)
Z.telamon(KP,g,w=.0250,nm_tali='selempang',bahan='selempang_',pit=(68,76),yaw=(-8,0))
c,n_=titik_tali(Z,'selempang__',-.430); u=u_(np.cross([0,1.,0],n_)); v=np.cross(n_,u); K.pipa('selempang__perunggu_terang',c+np.array([[x*.018,y*.022] for x,y in((-1,-1),(1,-1),(1,1),(-1,1))])@np.stack([u,v])+n_*.0030,.0028,True,ns=7); K.pipa('selempang__perunggu_terang',np.array([c-v*.022+n_*.004,c+v*.024+n_*.006]),.0020,ns=6)
Z.tambah_medan(('selempang__',)); F=Z.muka_badan(1)
for sg in(1,-1):      # dua cakram di dada atas
    x0,y0=sg*.078,-.292; a=np.linspace(0,2*np.pi,25)[:-1]; q=F(np.array([x0-.03,x0+.03,x0,x0]),np.array([y0,y0,y0-.03,y0+.03]),0.); n_=u_(np.cross(q[1]-q[0],q[3]-q[2])); u=u_(np.cross([0,1.,0],n_)); v=np.cross(n_,u); R_=.066; rr=np.concatenate([F(x0+r*np.cos(a),y0+r*np.sin(a),0.) for r in(.02,.045,.063)]); c=np.array([x0,y0,0.]); c[2]=(((rr-c)@n_).max()+.0030)/n_[2]
    Fd=lambda x,y,o=0.,c=c,u=u,v=v,n_=n_:(lambda x,y,o:c+x[...,None]*u+y[...,None]*v+o[...,None]*n_)(*KET(x,y,o))
    bubut(K,'medali__perunggu',[-.0140,-.0138,-.0010,.0008],[.0002,R_*.90,R_,R_*.97],48,R=np.stack([u,n_,np.cross(u,n_)],1),T=c); K.pipa('medali__emas_sepuh',Fd(R_*np.cos(a2:=np.linspace(0,2*np.pi,45)[:-1]),R_*np.sin(a2),0*a2+.0008),.0026,True,ns=8)
    wj=[wajah_bulat(.0505*np.sin(t),.0505*np.cos(t),.0098,.0052) for t in np.arange(9)*2*np.pi/9]; timbul(K,'medali__emas_sepuh',Fd,lambda x,y:sum(w(x,y) for w in wj),1.,(-.063,.063),(-.063,.063),71,71,.0016,topeng_=lambda x,y:(np.hypot(x,y)>.0620)|(np.hypot(x,y)<.0385)); timbul(K,'medali__perak',Fd,lambda x,y:0*x+.0010*np.cos(np.hypot(x,y)*900)*(np.hypot(x,y)<.012),1.,(-.040,.040),(-.040,.040),31,31,.0014,topeng_=lambda x,y:np.hypot(x,y)>.0395)
    [K.pipa('medali__emas_sepuh',Fd(r*np.cos(a2),r*np.sin(a2),0*a2+.0022),w_,True,ns=6) for r,w_ in((.0385,.0018),(.0350,.0010),(.0115,.0014))]; K.bola('medali__emas_sepuh',c+n_*.0020,.0062,(1,1,.8),2); KV=Kanvas(.078,.078)
    if sg>0: [KV.orang((qx*.0215-.003,qy*.0185-.0125),.0250,balik=qx,rok=.30,v=170,helm=True,duduk=True,kanan=((.15,.60),(.24,.70)),kiri=((-.14,.58),(-.20,.44)),kaki=((.14,.02),(.24,.10))) for qx in(1,-1) for qy in(1,-1)]
    else: [kuda_(KV,(.0240*np.cos(t),.0240*np.sin(t)),.0115,balik=1 if np.sin(t)>0 else -1,v=170) for t in np.arange(6)*np.pi/3+.3]; [KV.garis([(.0135*np.cos(t+x*.5),.0135*np.sin(t+x*.5)) for x in(-.5,0,.5)],[.001,.0030,.0008],150) for t in np.arange(3)*2*np.pi/3]
    relief_warna(K,'medali',lambda x,y,o=0.,Fd=Fd:Fd(x,y,o),KV,'emas_sepuh',tinggi=.0034,n=(44,44),dasar=.0012)
Z.tambah_medan(('medali__',))
mantel(Z,y1=-1.190,geser=-76,lebar=52,bros=None,ruang=.018,lipat=.016,tepi='umbai_kuning',tepi_w=.010)
V=np.asarray((Z.J if 'jubah__wol_jubah' in Z.J else K.hasil())['jubah__wol_jubah'][0]); ymin=V[:,1].min(); yv=np.arctan2(V[:,0],V[:,2]-Z.CZ); rv=np.hypot(V[:,0],V[:,2]-Z.CZ); kb=V[:,1]<ymin+.05; b_t=np.linspace(-np.pi,np.pi,260); K2=Kaku()      # rumbai di tepi bawah jubah
for i,t in enumerate(b_t):
    d=np.abs(np.angle(np.exp(1j*(yv-t)))); j=np.flatnonzero((d<.03)&kb)
    if len(j)<2: continue
    y_=V[j,1].min(); k=j[V[j,1]<y_+.008]; r=rv[k].mean(); p=np.array([r*np.sin(t),y_+.004,Z.CZ+r*np.cos(t)]); K2.pipa('jubah__'+('umbai_hitam' if (i//2)%2 else 'umbai_kuning'),p+np.array([[0,0,0],[.001*np.sin(i),-.022,.001*np.cos(i*2)],[.002*np.sin(i*1.7),-.045,.002*np.cos(i)]]),np.array([.0017,.0016,.0008]),ns=4)
Z.pasang_lentur(K2,cerminkan=False)
F=Z.muka_badan(1); p=F(np.array([-.112]),np.array([-.160]),.003)[0]; n_=u_(np.array([-.25,.45,1.])); u=u_(np.cross([0,1.,0],n_)); v=np.cross(n_,u); G=lambda x,y,z:p+u*x+v*y+n_*z; K.pipa('jubah__perunggu_terang',np.array([G(-.016,.026,.004),G(.016,.026,.004)]),.0042,ns=10); K.pipa('jubah__perunggu_terang',np.array([G(0,.026,.005),G(0,.016,.015),G(0,.002,.014),G(0,-.010,.005),G(0,-.034,.003)]),np.array([.0036,.0040,.0040,.0036,.0030]),ns=10)
H=Helm(Z,AX=.1030,AF=.1200,AB=.1235,Yb=.030,Yt=.150,pang=2.15,profil=PROFIL_BULAT,rim=lambda t:-.040*ss((q_(t)-96)/28)); H.kubah('kain_gelap',gulung=.0016,nu=61,nv=15)
for i in range(5): H.pita_busur('bilah_emas',64,177,.060+.172*i,.060+.172*i+.112,teb=.0013,nm='kubah',cermin_=True,bentuk=lambda t,i=i:-.018*np.cos(np.clip((np.abs(t)-W(64))/W(113),0,1)*np.pi))
H.pita_datar('bilah_emas',f0=-.005,f1=.045,teb=.0016,nm='kubah',o=.0008); [H.pita_tegak('bilah_emas',sudut=(s0,),w0=.0070,w1=.0040,f0=.0,f1=.97,teb=.0018,nm='kubah',o=.0012,paku_='emas_sepuh',jarak=.034) for s0 in(64,-64,180)]
dT=lambda t,y:np.maximum(np.minimum(np.minimum((W(41)-np.abs(t))*.11,.006+.0150*np.sin(np.pi*np.clip(np.abs(t)/W(41),0,1))**.8-y),y+.026),np.minimum(np.minimum((W(13.5)-np.abs(t))*.115,-.010-y),y+.066))
M=topeng_terbuka(H,'perak_topeng','perunggu',dT,y0=-.142,y1=.058,sudut=86,k=.55,nu=97,nv=71)
th=np.linspace(-1,1,41); yt=.006+.0150*np.sin(np.pi*np.abs(th))**.8; s1=np.linspace(0,1,9); tl=np.concatenate([np.stack([W(41)*th,yt],1),np.stack([W(41)+0*s1,.006-.032*s1],1)[1:],np.stack([W(41)-(W(41)-W(13.5))*s1,-.026+0*s1],1)[1:],np.stack([W(13.5)+0*s1,-.026-.040*s1],1)[1:],np.stack([W(13.5)*(1-2*s1),-.066+0*s1],1)[1:],np.stack([-W(13.5)+0*s1,-.066+.040*s1],1)[1:],np.stack([-W(13.5)-(W(41)-W(13.5))*s1,-.026+0*s1],1)[1:],np.stack([-W(41)+0*s1,-.026+.032*s1],1)[1:-1]]); K.pipa('kabuto_topeng__emas_sepuh',M(tl[:,0],tl[:,1],.0008),.0021,True,ns=8)
q=H.tahap('hias',17,(0,.02,.12)); y0h,y1h=.030,.060; tt=np.linspace(-W(80),W(80),35)      # pita rambut: gulungan miring dipisah kawat manik
Gh=lambda t,v,o=0.:H(t,(-.02+.215*np.asarray(v)),.0034+np.asarray(o))
K.lembar(f'{q}__emas_sepuh',lambda t,v:Gh(t,v,-.0022),np.linspace(-W(82),W(82),81),np.linspace(0,1,5),0.,.0014,H.luar)
for i,t in enumerate(tt):
    sg=np.sign(t) if abs(t)>.02 else 0; e=np.linspace(0,1,7); K.pipa(f'{q}__emas_sepuh',Gh(t+sg*.045*(e-.5),.06+.88*e,.0006),.0040*np.sin(np.pi*np.clip(e*.8+.10,0,1))**.5,ns=7)
    if i<34: tm=(t+tt[i+1])/2; sg=np.sign(tm) if abs(tm)>.02 else 0; e=np.linspace(0,1,15); K.pipa(f'{q}__perak',Gh(tm+sg*.045*(e-.5),.05+.90*e,.0006),.0010+.0006*np.cos(np.arange(15)*np.pi),ns=5)
[K.pipa(f'{q}__emas_sepuh',Gh(e:=np.linspace(-W(82),W(82),81),0*e+v,.0004),.0018,ns=6) for v in(0.,1.)]; [K.bola(f'{q}__emas_sepuh',Gh(W(-78+4*i),1.09,.0006),(.0030),(1.,.8,.8),1) for i in range(40)]
H.tengkuk_pelat('bilah_emas',lebar=.022,w=62,miring=.35,rusuk=0,nm='kubah'); [cakram_di(K,'kabuto_topeng__perunggu_terang',M(sg*W(78),-.070,.0016),[np.sin(sg*W(78)),0,np.cos(sg*W(78))],.0085,ns=16) for sg in(1,-1)]
T=Kaku(); b_=hasta(T,L=2.40,mata=.25,r=.0125,tumit='kayu_tombak'); T.bola('tombak__perunggu_terang',[0,.02,.0125],.0030,(1,1,1),1)
c=Cat(.97,.97,'#b39565',px=900); rg=np.random.default_rng(5); xb=np.array([-.485,-.385,-.27,-.16,-.045,.07,.17,.29,.385,.485])
for i in range(9): k=.90+.14*rg.random(); c.poli([(xb[i],-.49),(xb[i+1],-.49),(xb[i+1],.49),(xb[i],.49)],'#%02x%02x%02x'%tuple(int(min(x*k,255)) for x in(179,149,101))); [c.garis([(xb[i]+(xb[i+1]-xb[i])*u+.004*np.sin(y*9+u*20),y) for y in np.linspace(-.49,.49,14)],'#9a7c4e',.0016) for u in rg.random(5)]
[c.garis([(x,-.49),(x,.49)],'#5e4526',.0035) for x in xb[1:-1]]; c.simpan(AS(Z)+'shield.jpg')
S=Kaku(); SP=bundar_(.485,.004); qp=perisai_siap(S,SP,muka='muka',dalam='kayu_perisai',tepi='perunggu',TK=.0095,nu=31,nv=45); umbo(S,SP,'perunggu_terang',r=.056,h=.050,flens=.026,paku_=6); F=titik_muka(SP); a=np.linspace(0,2*np.pi,73)[:-1]; paku(S,'perisai__perunggu_terang',F(.474*np.cos(a),.474*np.sin(a),.001),np.repeat([[0,0,1.]],72,0),.0040,.0020); a=np.linspace(0,2*np.pi,121); S.lembar('perisai__perunggu',lambda t,v:(lambda t,v:F((.466+.019*v)*np.cos(t),(.466+.019*v)*np.sin(t),.0006))(*KET(t,v)),a,np.linspace(0,1,3),0.,.0008,lambda Q:0*Q+[0,0,1.])
Z.selesai(['celana','sepatu','tunik','rantai','selempang','medali','jubah','helm','pedang','tombak','perisai'],'pedang',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0125,titik=(-.40,-.52,.215),lantai=b_),perisai=qp)
