# Penunggang Lucania dari makam berlukis Paestum: tunik merah berpola ombak, sabuk perunggu, pita dada bersilang, helm berbulu, perisai cekung
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/roman/kit.py').read(),'roman/kit.py','exec'))
Z=Zirah('lucania'); K=Z.K
Z.bahan('besi','besi_tempa','besi_gelap','besi_terang','perunggu','perunggu_terang','linen','linen_cawat','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','kayu_gagang','kayu','kayu_perisai','tali_pegangan','tepi_perisai','kulit','tepi_sepatu','kuningan','tulang_gagang','gelap','kulit_perisai',wol_tunik='wol_halus #8e2b22',pita_hitam='pita #26201e',ombak='polos #e6ddc6',pita_kuning='perunggu_terang #c09a50',bulu_merah='rambut #7d2420',bulu_putih='rambut #e2d8c2',muka=dict(jenis='ubin',peta='shield.jpg',kasar=.55))
hm=-.885; Z.tunika(hem=hm,lengan=.17,tepi='pita_hitam',tepi_w=.046,tepi_di=('hem','lengan')); CZ=Z.CZ
saw=lambda u:(u%1)**1.5
ob=lambda P:(hm+.012+.021*saw(np.arctan2(P[:,0],P[:,2]-CZ)*34/(2*np.pi)))-P[:,1]
Z.hias_kain('tunik__pita_hitam','ombak',ob,lambda P:P[:,1]-(hm+.008),lambda P:.25-np.abs(P[:,0]),o=.0011,bagi=1); rl=lambda P:np.hypot(P[:,0],P[:,2]-CZ)-.95*(P[:,1]+.165)
Z.hias_kain('tunik__wol_tunik','pita_hitam',lambda P:.140-rl(P),bagi=1); Z.hias_kain('tunik__wol_tunik','ombak',lambda P:(.112+.018*saw(np.arctan2(P[:,0],P[:,2]-CZ)*17/(2*np.pi)))-rl(P),lambda P:rl(P)-.108,o=.0017,bagi=1)
for sg in(1,-1): Z.tali_penuh('selempang','pita_kuning',[-sg*.082,-.180,-.015],[sg*.120,-.600,.06],[sg*.120,-.600,-.06],w=.0235,teb=.0018,off=.0012 if sg>0 else .0036)
Z.lapis_dari('selempang'); F=Z.muka_badan(1); ya=-.372
c=F(np.array([0.]),np.array([ya]),.0015)[0]; bubut(K,'selempang__perunggu_terang',[0,.0006,.004,.007,.0074],[.0004,.0215,.0195,.0090,.0004],32,R=np.stack([[1.,0,0],[0,0,1.],[0,-1.,0]],1),T=c)
Z.sabuk('sabuk','perunggu_terang',y=-.600,w=.0400,ujung=0); ts=Z.sabuk_teb
for v in(-.90,.90): P_=np.array([Z.Sb(t,v,ts+.0002) for t in np.linspace(-np.pi,np.pi,151)[:-1]]).reshape(-1,3); [K.bola('sabuk__perunggu',p,.0013,(1,1,1),0) for p in P_]
def kait(yv,t0=0.,sk=1.,ujung=1):      # kait berbadan tonggeret, ujungnya kepala hewan
    G=lambda x,y,o:np.asarray(Z.Sb(t0+np.asarray(x,float)/.150,(np.asarray(y,float)+yv)/.040,ts+np.asarray(o,float))).reshape(-1,3); e=np.linspace(0,1,15); k='sabuk__perunggu_terang'; K.pipa(k,G(.046-.052*e,0*e,.0036+0*e),np.interp(e,[0,.10,.30,.50,.62,.72,1],[.0030,.0075,.0092,.0062,.0042,.0048,.0040]),ns=12); K.pipa(k,G(np.array([-.006,-.018,-.032,-.040,-.042]),np.zeros(5),np.array([.0044,.0062,.0064,.0046,.0010])),np.array([.0042,.0036,.0030,.0024,.0014]),ns=8); [K.bola(k,G([.044],[s_*.0052],[.0062])[0],.0032,(1,1,1),1) for s_ in(1,-1)]; [K.pipa(k,G(.040-.026*e,s_*(.0070*np.sin(np.pi*e*.8+.3)),.0075+0*e),.0011,ns=4) for s_ in(1,-1)]; [K.bola('sabuk__gelap',G([-.050-.022*i],[0.],[.0006])[0],.0026,(1,1,.4),1) for i in range(3)]
for y_ in(.017,-.017): kait(y_)
betis_hoplit(Z,y0=-1.035,y1=-1.495)
b='perunggu_terang'; H=Helm(Z,AX=.1000,AF=.1190,AB=.1220,Yb=.036,Yt=.160,pang=2.1,profil=[(0,1),(.05,.995),(.25,.985),(.275,1.012),(.42,.970),(.60,.840),(.77,.630),(.90,.370),(1,.03)],rim=lambda t:.026*np.exp(-((q_(t)-90)/14)**4)-.066*ss((q_(t)-104)/16),relief=lambda t,f:.0030*np.exp(-np.abs(np.abs(np.sin(t))*(1.04-f)/.06)**1.4)*ss((f-.28)/.05)); H.kubah(b,gulung=.0018,nu=145,nv=37); H.tengkuk_pelat(b,lebar=.017,w=66,miring=.15,rusuk=0)
a=np.linspace(-np.pi,np.pi,181)[:-1]; H.garis_kubah(b,a,0*a+.262,.0022,tutup=True,nm='kubah'); H.pita_busur(b,-70,70,.0,.235,teb=.0014,nm='dahi',urut=20); H.garis_kubah(b,np.linspace(W(-70),W(70),49),0*np.linspace(0,1,49)+.035,.0016,o=.0018,nm='dahi'); q=H.tahap('hias',17,(0,.02,.12)); [paku(K,f'{q}__perunggu',H(W(sg*(62+4*i)),.085,.003)[None],H.n(W(sg*(62+4*i)),.085)[None],.0026,.0022) for sg in(1,-1) for i in range(3)]
H.bulu_samping('bulu_sisi',tinggi=.19,t=90,f=.60,logam='perunggu',nm='jambul',lb=.017,condong=.15,lengkung=.25) if False else None
q=H.tahap('jambul',6,(0,.24,0)); c=H.pusat(.0); K.pipa(f'{q}__perunggu',np.stack([np.linspace(-.058,.058,13),c[1]+.006-.10*(np.linspace(-.058,.058,13)/.105)**2*.62,0*np.linspace(0,1,13)+c[2]],1),.0042,ns=7); rg=np.random.default_rng(4)
def gumpal(p0,d0,d1,L,n,sb,sb2,tepi=.28):      # gumpal bulu: isi merah, tepi putih
    for i in range(n): u=rg.normal(0,1,3); w='bulu_putih' if np.hypot(u[0],u[2])>1.9 or rg.uniform()<tepi*.35 else 'bulu_merah'; e=np.linspace(0,1,9); a0=u_(d0+u*sb); a1=u_(d1+u*sb2); d=u_(np.outer(1-e,a0)+np.outer(e,a1)); K.pipa(f'{q}__{w}',p0+u*.0032+np.cumsum(np.r_[[0*a0],.5*(d[1:]+d[:-1])],0)*L*rg.uniform(.85,1.05)/8,.0023*np.interp(e,[0,.3,.8,1],[.8,1,.9,.15]),ns=4)
p=c+[0,.008,0]; gumpal(p+[0,0,.006],np.array([0,1.,.15]),np.array([0,-.35,1.]),.155,150,.10,.16); gumpal(p-[0,0,.006],np.array([0,1.,-.15]),np.array([0,-.35,-1.]),.155,150,.10,.16); gumpal(p-[0,0,.012],np.array([0,.55,-1.]),np.array([0,-1.,-.16]),.31,150,.07,.07)
for sg in(1,-1): x=sg*.056; y=c[1]+.006-.10*(.056/.105)**2*.62; K.pipa(f'{q}__perunggu',np.array([[x,y-.002,c[2]],[x+sg*.006,y+.030,c[2]]]),np.array([.0042,.0058]),ns=9); gumpal(np.array([x+sg*.006,y+.026,c[2]]),np.array([sg*.10,1.,0]),np.array([sg*.35,1.,-.25]),.16,95,.045,.11)
T=Kaku(); b_=hasta(T,L=2.10,mata=.40,bentuk=((0,.10,.25,.45,.75,1),(.0085,.0085,.0135,.0150,.0095,.0006))) if True else 0; e=np.linspace(0,1,70); T.pipa('tombak__tali_kulit',np.stack([.0128*np.cos(e*12*np.pi),-.14+.07*e,.0128*np.sin(e*12*np.pi)],1),.0016,ns=5)
for n_ in list(T.Z): T.Z[n_.replace('tombak__','lembing__')]=T.Z.pop(n_)
c=Cat(.90,.90,'#e2d8c0'); c.bulat((0,0),.135,'#c79a3c'); rr=.235; nd=26
for i in range(nd):
    t=2*np.pi*i/nd; d=np.array([-np.sin(t),np.cos(t)]); n_=np.array([np.cos(t),np.sin(t)]); p=rr*n_; [c.poli([p,p+d*.020+n_*k*.020,p+d*.052+n_*k*.024,p+d*.034+n_*k*.004],'#8e2b22') for k in(1,-1)]
tt=np.linspace(0,2*np.pi,90); c.garis([(rr*np.cos(x),rr*np.sin(x)) for x in tt],'#8e2b22',.006); [c.bulat((.375*np.cos(x),.375*np.sin(x)),.0085,'#8e2b22') for x in np.arange(56)*2*np.pi/56]; c.simpan(AS(Z)+'shield.jpg')
S=Kaku(); dl,bl,HZ=aspis(S,R=.44,dalam_=.090,bibir=.050)
Z.selesai(['tunik','sabuk','betis','selempang','helm','lembing','perisai'],'helm',kanan=dict(K=T,grup='lembing',nama='lembing',r=.0125,titik=(-.40,-.52,.225),lantai=b_),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=HZ,r=.0082,hadap=65))
