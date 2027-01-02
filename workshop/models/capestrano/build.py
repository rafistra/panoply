# Prajurit Capestrano sekitar 550 SM: cakram dada dan punggung, topi lebar berjambul, pedang di dada, kapak dan tombak
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/roman/kit.py').read(),'roman/kit.py','exec'))
Z=Zirah('capestrano'); K=Z.K
Z.bahan('besi','besi_tempa','besi_gelap','besi_terang','perunggu','perunggu_terang','linen','linen_cawat','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','kayu_gagang','kayu','kayu_perisai','tali_pegangan','tepi_perisai','kulit','tepi_sepatu','kuningan','tulang_gagang','gelap',merah_oker='pita #9c3c2a',kain_cawat='linen #cbb48c',merah_pudar='linen #9c3c2a',kulit_topi='kulit #5a4028',bulu_gelap='rambut #33251c',tali_merah='kulit #9c3c2a')
Z.cawat('cawat','kain_cawat',sabuk=None,turun=-.865,sisi=.235)
for n_ in range(5): Z.sabuk('cawat','tali_merah' if n_%2==0 else 'kain_cawat',y=-.628+.0185*n_,w=.0088,tebal=.0046,ujung=0)
F=Z.muka_badan(1); Fc=muka_jala(Z,'cawat__kain_cawat',halus=2.)      # pita kunci persegi di dua tepi segitiga depan
mk_=np.array([(0,0),(0,1),(1,1),(1,.25),(.45,.25),(.45,.6),(.7,.6)])
for sg in(1,-1):
    A=np.array([sg*.118,-.655]); B=np.array([sg*.010,-.850]); u=u_(B-A); v=np.array([-u[1],u[0]])*sg; n=9; st=np.linalg.norm(B-A)/n
    for off in(.004,.030): Pq=A+u*np.linspace(0,1,24)[:,None]*np.linalg.norm(B-A)-v*off*1.; K.pipa('cawat__tali_merah',Fc(Pq[:,0],Pq[:,1],.0016),.0013,ns=5)
    for i in range(n): Pq=A+u*(st*(i+.08+.84*mk_[:,:1]))-v*(.008+.018*mk_[:,1:]); K.pipa('cawat__tali_merah',Fc(Pq[:,0],Pq[:,1],.0016),.0014,ns=5)
Z.sandal(naik=.010,silang=1,tali='tali_merah',lebar=.0085)
U0=np.minimum(np.minimum(Z.B,Z.L),.2)
def cakram(s_,x,y):      # cakram dada (1) dan punggung (-1)
    Fm=Z.muka_badan(s_); q=[Fm(np.array([x+.085*np.sin(a)]),np.array([y+.085*np.cos(a)]),0.)[0] for a in np.linspace(0,2*np.pi,17)[:-1]]; c=np.mean(q,0); n=np.linalg.svd(np.array(q)-c)[2][2]; n=n*np.sign(n[2]*s_); h=max(float((np.array(q)-c)@n.T if False else max((p-c)@n for p in q)),float((Fm(np.array([x]),np.array([y]),0.)[0]-c)@n))+.0015; ux=u_(np.cross([0,1.,0],n)); R=np.stack([ux,n,np.cross(ux,n)],1); c=c+n*h
    bubut(K,'zirah__perunggu_terang',[0,.0005,.0040,.0100,.0125,.0118,.0070,.0040,.0040],[.0004,.1000,.1015,.0990,.0935,.0870,.0820,.0800,.0003],64,R=R,T=c); K.pipa('zirah__perunggu',c+n*.0052+np.stack([.074*np.cos(a)*ux+.074*np.sin(a)*np.cross(n,ux) for a in np.linspace(0,2*np.pi,65)[:-1]]),.0016,True,ns=6); return c,n
c1,n1=cakram(1,.030,-.330); c2,n2=cakram(-1,.010,-.300)
Z.tali_penuh('zirah','tali_merah',[-.088,-.11,0],[-.055,-.255,.13],[-.060,-.225,-.13],.0190,teb=.0030) if False else None
def bahu(x,w,bahan,n=1,sela=.0):      # tali dari cakram dada lewat bahu ke cakram punggung
    for i in range(n):
        xx=x+(i-(n-1)/2)*sela; e=np.linspace(0,1,49); y0,y1=-.250,-.225; Pq=[]
        for q in e: a=np.pi*q; d=np.array([0,np.sin(a),np.cos(a)]); c=np.array([xx*(1-.15*np.cos(a)**2),-.235,-.010]); r=max(float(radius(U0,Z.lo,Z.h,(c+[k*w,0,0])[None],d[None],.3)[0]) for k in(-1,-.5,0,.5,1)); Pq.append(c+d*(r+.0026))
        Pq=np.array(Pq); sg=np.sign(x); m=np.linspace(0,1,13)[:-1,None]
        ud=.030+sg*.074+(i-(n-1)/2)*sela; up=.010+sg*.074+(i-(n-1)/2)*sela      # kedua ujung terselip di bawah cakram dada dan cakram punggung
        A_=Z.muka_badan(1)(ud+(Pq[2,0]-ud)*m[:,0],-.285+(Pq[2,1]+.285)*m[:,0],.0026); B_=Z.muka_badan(-1)(up+(Pq[-3,0]-up)*m[:,0],-.255+(Pq[-3,1]+.255)*m[:,0],.0026)[::-1]
        Pq=np.concatenate([A_,Pq[2:-2],B_]); Pq=N.gaussian_filter1d(Pq,2.0,axis=0,mode='nearest'); tg=u_(np.gradient(Pq,axis=0)); pus=np.stack([Pq[:,0]*.9,0*Pq[:,0]-.235,0*Pq[:,0]-.010],1); nn=u_(Pq-pus); nn=u_(nn-tg*(nn*tg).sum(1,keepdims=True)); sb=u_(N.gaussian_filter1d(np.cross(tg,nn),3,axis=0,mode='nearest')); K.isi(f'zirah__{bahan}',[Sj.pita(Pq,sb,.0028,w)])
    return Pq,sb
Pb,Sb_=bahu(-.100,.0210,'tali_merah'); bahu(.108,.0042,'tali_merah',3,.0105)
k_=int(np.argmin(np.abs(Pb[:30,1]+.222))); ty=u_(Pb[k_+1]-Pb[k_-1]); sx=u_(Sb_[k_]-ty*(Sb_[k_]@ty)); nz=np.cross(sx,ty); flip=1. if nz[2]>0 else -1.; Rb=np.stack([sx*flip,ty,nz*flip],1); balok(K,'zirah__perunggu_terang',np.array([-.018,-.017,.017,.018]),np.array([.021,.023,.023,.021]),np.array([.0012,.0018,.0018,.0012]),6.,nn=16,ke=lambda Q:Q@Rb.T+Pb[k_]+Rb[:,2]*.0034)
for dy in(-.008,.010): Z.pita_badan('zirah','tali_merah',-.395+dy+.0035,-.395+dy-.0035,off=.0008,teb=.0024)
pp=Z.muka_badan(1)(np.array([.118]),np.array([-.222]),.0030)[0]
Z.tambah_medan(('zirah__',))
kalung_batang(Z,'kalung','perunggu_terang',y=-.140,r=.0048,condong=.018,celah=9.,pilin=0.); kalung_batang(Z,'kalung','perunggu_terang',y=-.152,r=.0048,condong=.026,celah=7.,pilin=0.); kalung_batang(Z,'kalung','perunggu_terang',y=-.166,r=.0048,condong=.034,celah=6.,pilin=0.); Fm=Z.muka_badan(1); p=Fm(np.zeros(1),np.array([-.212]),.003)[0]; balok(K,'kalung__perunggu_terang',np.array([-.014,-.013,.013,.014]),np.array([.011,.012,.012,.011]),np.array([.0015,.0022,.0022,.0015]),6.,nn=16,ke=lambda Q:Q+p)
Z.gelang_lengan('kalung','tali_merah',.100,.138,1,sudut=179.5,teb=.0016,naik=.0022,tumpang=1.0,cembung=.0008,kembang=0.,nu=45,nv=5); Z.satu_sisi(('kalung__tali_merah',),-1); Z.gelang_lengan('kalung','perunggu_terang',.095,.112,1,sudut=179.5,teb=.0014,naik=.0022,tumpang=1.,cembung=.0010,kembang=0.,nu=45,nv=5)
# pedang di depan dada: dari bahu kanan (x-) ke pinggul kiri (x+), gagang di atas
KP=Kaku(); LB=.58; g=sarung_pedang(KP,LB,[(0,.0235),(.5,.0230),(.95,.0225),(1,.0200)],kulit='kulit_sarung',logam='perunggu',gelang=(.08,.30),ujung=.075,ujung_w=.006,nm='pedang',pang=4.); balok(KP,'pedang__perunggu',np.array([-.050,-.046,-.02,.02,.046,.050]),np.array([.006,.010,.012,.012,.010,.006]),np.array([.008,.012,.014,.014,.012,.008]),2.6,nn=14,ke=lambda Q:np.stack([Q[...,1],Q[...,0]*0+.010+Q[...,0]*0,Q[...,2]],-1)) if False else palang_pedang(KP,'pedang__perunggu',.012,L=.050,h=.0090,t=.0125,turun=-.010)
for x in(-.0085,.0085): KP.pipa('pedang__perunggu',np.array([[x,.004,0],[x*1.1,-.018,0],[x*.9,-.040,0],[x*1.3,-.058,0]]),np.array([.0072,.0085,.0062,.0085]),ns=10); KP.bola('pedang__perunggu',[x*1.25,-.074,0],.0098,(.9,1.15,1),2); KP.pipa('pedang__perunggu',np.array([[x*1.6,-.050,.004],[x*1.9,-.034,.007],[x*.8,-.026,.011]]),.0030,ns=6)
KP.pipa('pedang__perunggu',np.array([[-.040,-.100,0],[-.022,-.088,0],[0,-.084,0],[.022,-.088,0],[.040,-.100,0]]),np.array([.0045,.0080,.0090,.0080,.0045]),ns=10)
KD=Kaku(); balok(KD,'pedang__kulit_sarung',np.array([.06,.065,.24,.26]),np.array([.011,.013,.011,.004]),np.array([.004,.006,.005,.002]),3.,nn=14); KD.pipa('pedang__tulang_gagang',np.array([[0,.062,0],[0,.030,0],[0,-.004,0]]),np.array([.0075,.0065,.0090]),ns=10); [KP.tambah(n_,(np.asarray(m[0])+[.004,.02,.0165],)+tuple(m[1:])) for n_,m in KD.hasil().items()]
A=np.array([-.088,-.262]); B=np.array([.120,-.640]); d=u_(B-A); Fp=Z.muka_badan(1); ss_=np.linspace(-.10,.60,36); Pq=np.stack([Fp(A[0]+d[0]*s_,A[1]+d[1]*s_,0.) for s_ in ss_]); zl=Pq[:,2]; k=np.polyfit(ss_,zl,1); sel=float(np.max(zl-np.polyval(k,ss_)))+.013; o=np.array([A[0],A[1],np.polyval(k,0.)+sel]); Y_=u_(np.array([d[0],d[1],k[0]])); Xn=u_(np.cross(Y_,[0,0,1.])); Zn=np.cross(Xn,Y_); R=np.stack([Xn,Y_,Zn],1); [K.tambah(n_,(np.asarray(m[0])@R.T+o,np.asarray(m[1])@R.T)+tuple(m[2:])) for n_,m in KP.hasil().items()]
for s_,(xb,yb) in((.10,(-.072,-.235)),(.30,(.118,-.360))): a=o+Y_*s_; n_=12; e=np.linspace(0,1,n_); Q=Fp(a[0]+(xb-a[0])*e,a[1]+(yb-a[1])*e,.002); Q[:,2]=np.maximum(Q[:,2],a[2]-.006-(.05*e)); K.isi('pedang__tali_merah',[Sj.pita(Q,np.repeat([u_(np.cross(Q[-1]-Q[0],[0,0,1.]))],n_,0),.0026,.0100)])
H=Helm(Z,AX=.1010,AF=.1180,AB=.1200,Yb=.052,Yt=.166,pang=2.1,profil=SETENGAH_BOLA); H.kubah('perunggu_terang',gulung=.0016)
H.pinggiran('kulit_topi',lebar=lambda t:.205+0*t,turun=lambda t,v:.16*v**1.3,nm='pinggiran',nu=145,nv=17,gulung=.0050,teb=.0060); q=H.tahap('pinggiran',40,(0,-.05,0)); t=np.linspace(0,2*np.pi,145)[:-1]; p0=H.dasar(t,0*t); dd=u_(p0*[1,0,1]-[0,0,H.CZ]); K.pipa(f'{q}__tali_merah',p0+dd*.187+np.stack([0*t,0*t-.16*.187*(.187/.205)**.3+.0060,0*t],1),.0028,True,ns=6); H.tali_dagu('tali_kulit',nm='pinggiran')
H.jambul_sikat('bulu_gelap',tinggi=.085,lebar=.0115,f0=.05,ekor=.10,alas='tali_merah',dudukan=.034,n=1100,r=.0021,nm='jambul')
T=Kaku(); b=hasta(T,L=1.90,mata=.30,r=.0120,bentuk=((0,.14,.26,.50,.80,1),(.0088,.0095,.0220,.0260,.0150,.0006))); a=np.linspace(0,1,40); T.pipa('tombak__tali_merah',np.stack([.0135*np.cos(a*40),.40+.06*a,.0135*np.sin(a*40)],1),.0022,ns=5)
G=Kaku(); G.pipa('kapak__kayu',np.array([[0,y,0] for y in np.linspace(-.22,.24,14)]),np.interp(np.linspace(0,1,14),[0,.1,.9,1],[.0125,.0110,.0110,.0120]),ns=12); balok(G,'kapak__besi_tempa',np.array([-.030,-.024,0,.030,.070,.094,.096]),np.array([.012,.014,.0165,.0150,.0240,.0320,.0325]),np.array([.0105,.0120,.0165,.0085,.0040,.0010,.0004]),3.,nn=14,ke=lambda Q:np.stack([Q[...,2],.205+Q[...,1],Q[...,0]],-1)[...,[0,1,2]])
Z.selesai(['cawat','sepatu','zirah','kalung','pedang','helm','tombak','kapak'],'helm',kanan=dict(K=G,grup='kapak',nama='kapak',r=.0125,titik=(-.34,-.50,.26)),kiri=dict(K=T,grup='tombak',nama='tombak',r=.0120,titik=(.40,-.54,.215),lantai=b))
