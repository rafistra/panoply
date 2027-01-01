# Ksatria Santo Yohanes di Rhodos 1522: pelat dada dari Rhodos, kain luar merah bersalib putih, sallet terbuka
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/greek/kit.py').read(),'greek/kit.py','exec'))
Z=Zirah('ksatriarhodos'); K=Z.K
Z.bahan('rantai','baja','besi','besi_gelap','besi_tempa','kuningan','linen','kulit_sabuk','tali_kulit','kulit_sarung','sol','gagang','tepi_sepatu','kulit',hose='wol_halus #35302f',merah='wol_halus #a8282a',salib='pita #ece6d8',kulit_gelap='kulit #3c2a20')
Z.celana('celana','hose',bawah=-1.545,prof=((-.72,.003),(-.95,.003),(-1.10,.0025),(-1.20,.0015),(-1.55,.0010)),lipat=.0012)
Z.sepatu('kaki','kulit_gelap',tinggi=.030,lancip=.0)
def sabaton(K2):      # bilah melintang di atas sepatu, dari mata kaki ke ujung kaki
    g=Grid(Z.lo,Z.lo+(np.array(Z.B.shape)-.5)*Z.h,Z.h); V=np.asarray(Z.J['kaki__kulit_gelap'][0]); V=V[V[:,0]>0]; p=V[V[:,1]<yF+.050][:,[0,2]]; c0=p.mean(0); w,v=np.linalg.eigh(np.cov(p.T)); d=v[:,1]*np.sign(v[1,1]); q=(p-c0)@d; a0,a1=q.min(),q.max(); L=a1-a0; D=np.array([d[0],0,d[1]]); E_=np.array([d[1],0,-d[0]]); n=9; U=np.minimum(Z.B,.2)
    def kulit_(s_,a):      # s_ 0 mata kaki .. 1 ujung; penampang tegak lurus arah kaki, sinar dari sumbu telapak
        s_,a=np.broadcast_arrays(np.asarray(s_,float),np.asarray(a,float)); k=a0+L*(.30+.70*s_); c=np.stack([c0[0]+d[0]*k,0*k+yF+.018+.030*(1-s_)**1.6,c0[1]+d[1]*k],-1); dr=np.cos(a)[...,None]*np.array([0,1.,0])+np.sin(a)[...,None]*E_; r=radius(U,Z.lo,Z.h,c.reshape(-1,3),dr.reshape(-1,3),.12).reshape(k.shape); return c,dr,r
    ss_=np.linspace(0,.985,40); aa=np.linspace(W(-96),W(96),25); S_,A_=np.meshgrid(ss_,aa,indexing='ij'); c,dr,r=kulit_(S_,A_); r=np.maximum(N.gaussian_filter(r,(1.6,1.6),mode='nearest'),r-.001); from scipy.interpolate import RegularGridInterpolator as RG; gr=RG((ss_,aa),c+dr*r[...,None],bounds_error=False,fill_value=None); gd_=RG((ss_,aa),dr,bounds_error=False,fill_value=None)
    F=lambda x,a,o:(lambda x,a,o:gr(np.stack([x,a],-1))+gd_(np.stack([x,a],-1))*o[...,None])(*np.broadcast_arrays(np.asarray(x,float),np.asarray(a,float),np.asarray(o,float)))
    for i in range(n):
        x0=.985*i/n; x1=min(.985*(i+1.30)/n,.985); K2.lembar('kaki__baja',lambda b,a,x0=x0,x1=x1:F(x0+(x1-x0)*np.asarray(b),a,.0042+.0016*(1-np.asarray(b))+.0012*np.sin(np.pi*np.asarray(b))),np.linspace(0,1,5),aa,0.,.0013,lambda Q:Q-[c0[0],yF,0]+[0,.05,0] if False else (Q-np.array([c0[0],yF,0]))*[1,1,0]+[0,.02,0])
    K2.pipa('kaki__baja',F(0*aa+.985,aa,.0050),.0022,ns=6)
Z.tiap_kaki(sabaton)
Z.kaki_pelat('baja',y0=-.845,sayap=.040,y_kaki=-1.575,sayap_bentuk='bundar')
Z.baju('zirah','rantai',hem=-.700,lengan=ALL-.030,lengan_prof=[(0,.002),(.20,.001),(ALL,.000)],tebal=.0036,longgar=.002,kibar=.010,lipat=.003,leher=-.092,ikat=-.590)
Z.zirah_dada('zirah','baja',y0=-.580,y_leher=-.196,y_ketiak=-.372,ruang=.008,teb=.0018,relief=lambda t,y:.026*np.clip(np.cos(t),0,1)**1.3*np.exp(-((y+.385)/.110)**2),kembang=.008,tepi=.0042,nu=45,nv=33)
Z.rok_bilah('zirah','baja',-.575,3,h=.036,kembang=.0070,paku_='besi_tempa'); Z.tambah_medan(('zirah__baja',))
for sg in(1,-1): Z.lempeng_badan('zirah','baja',lambda v:.098*(1-.10*v**2)*np.sqrt(np.clip(1-np.clip((v-.72)/.30,0,1)**2*.55,.05,1)),-.690,-.885,t0=sg*33,ruang=.006,teb=.0016,tepi=.0024,relief=lambda a,b:.0024*np.exp(-(np.asarray(a)/.06)**2)) 
Z.tambah_medan(('zirah__baja',))
Z.bilah_bahu('bahu','baja',-.038,.150,5,sudut=112,paku_='besi_tempa',bentuk=lambda a,v:.008*np.exp(-((v-.25)/.20)**2)*np.clip(1-a**2,0,1))
Z.gelang_lengan('lengan','baja',.120,.225,1,sudut=172.,teb=.0014,naik=.0036,tumpang=1.,cembung=.0020,kembang=.0,nu=35,nv=9)
Z.pelindung_lengan('lengan','baja',x0=-.040,sudut=160,siku=.024,tali='tali_kulit',tepi=.0018,relief=lambda a,x:.0020*np.exp(-(a/.08)**2)+.020*np.exp(-((x+.014)/.026)**2)*np.clip(1-a**2,0,1))
K2=Kaku(); Tl=Z.lengan_tabung(-.040,.06,.0060); c=Tl(np.array([W(30)]),np.array([-.004]))[0]; n_=u_(Tl.luar(c[None])[0]); d=u_(AF2-n_*(AF2@n_)); t_=np.cross(d,n_); r_=np.linspace(.02,1,10); an=np.linspace(0,2*np.pi,33); Sy=lambda r,a:(lambda r,a:c+(r*.055*np.cos(a))[...,None]*t_+(r*.055*np.sin(a))[...,None]*d+(.006+.010*r**2)[...,None]*n_)(*np.broadcast_arrays(np.asarray(r,float),np.asarray(a,float))); K2.lembar('lengan__baja',Sy,r_,an,0.,.0014,lambda Q:0*Q+n_); K2.pipa('lengan__baja',Sy(0*an[:-1]+1,an[:-1]),.0018,True,ns=6); Z._anggota(K2,'hasta_')
Z.sarung_tangan('sarungtangan','baja',tebal=.0028,lengan=.045)
Z.baju('rompi','merah',hem=-.840,lengan=-.022,tebal=.0040,longgar=.008,kibar=.030,lipat=.008,leher=-.150,leher_lebar=.02,ikat=-.600,cekik=.004,kerut=0,belah=[('samping',-.64)])
m_=Z.J['rompi__merah']; V_=np.array(m_[0],float); w_=np.exp(-((np.abs(V_[:,0])-.080)/.026)**2-((V_[:,1]+.180)/.034)**2)*(V_[:,2]>Z.CZ); Z.J['rompi__merah']=(V_+np.asarray(m_[1])*(w_*.0065)[:,None],)+tuple(m_[1:])      # kain sedikit terangkat di sudut pelat dada
for sg in(1,-1):      # salib putih lurus di depan dan punggung
    F=Z.muka_badan(sg); y=np.linspace(-.190 if sg>0 else -.155,-.836,60); K.isi('rompi__salib',[Sj.pita(N.gaussian_filter1d(F(0*y,y,np.where(y>-.27,.0044,.0022)),1.2,axis=0,mode='nearest'),np.repeat([[1.,0,0]],60,0),.0014,.0150)])
Z.pita_badan('rompi','salib',-.415,-.385,off=.0018,teb=.0014,nv=5)
W_=np.array(Z.W['rompi__merah'],float); q=ss((-.215-np.asarray(Z.J['rompi__merah'][0])[:,1])/.060); W_*=(1-q)[:,None]; W_[:,0]+=q; Z.W['rompi__merah']=W_      # kain tanpa lengan ikut badan, bukan lengan
H=Helm(Z,AX=.1010,AF=.1220,AB=.1290,Yb=.044,Yt=.186,pang=2.1,profil=[(0,1),(.20,.99),(.42,.91),(.62,.77),(.80,.55),(.92,.33),(1,.05)]); H.kubah('baja',gulung=0)
for r_,x in((.0042,0.),(.0018,.0052)): H.rusuk_puncak('baja',x=x,r=r_,nm='rusuk')
H.dinding_garis('baja',[(180,.118),(160,.116),(138,.110),(115,.106),(95,.106),(76,.104),(66,.100),(66,.100),(61,.070),(58,.034),(53,.012),(53,.012),(40,.006),(20,.004),(0,.004)],lu=lambda t,d:.042*np.clip((d-.050)/.068,0,1)**1.5*ss((q_(t)-118)/50)-.004*np.sin(np.clip(d/.11,0,1)*np.pi)*ss((q_(t)-70)/40),rr=.0024); H.tepi_garis('baja',jarak=.0060,titik=.0150,r=.0019)
q=H.tahap('paku',30,[0,.05,.04]); a=W(np.arange(0,360,20.)+10); paku(K,f'{q}__kuningan',H(a,0*a+.10,.0014),H.n(a,0*a+.10),.0036,.0022); H.tali_dagu('tali_kulit')
LB=.86; lb=[(0,.0215),(.4,.0185),(.8,.0135),(.95,.0080),(1,.0004)]; KP=Kaku(); g=sarung_pedang(KP,LB,lb,logam='besi_tempa',gelang=(.05,.18),nm='pedang'); Z.sabuk('pedang','kulit_sabuk',y=-.612,w=.0110,logam='kuningan',ujung=.10); Z.gantung(KP,g,sisi=1)
T=Kaku(); pedang_tangan(T,'pedang',LB,lb,logam='baja',hias='kuningan',palang=.081,GP=.058,bong='cakram',br=.022)
Z.selesai(['celana','kaki','betis','paha','zirah','bahu','lengan','sarungtangan','rompi','helm','pedang'],'helm',kanan=dict(K=T,grup='pedang',nama='pedang',r=.0135,titik=(-.36,-.60,.25),poros=(-.20,1.,.42),mata=(0,-.4,1.)))
