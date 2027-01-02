# Stechzeug Nuremberg sekitar 1500: zirah adu tombak tumpul. Helm mulut kodok dibaut ke dada dan punggung, tanpa pelindung kaki
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/europe/plate.py').read(),'europe/plate.py','exec'))
Z=Zirah('stechzeug'); K=Z.K
Z.bahan('baja','besi_gelap','besi_tempa','kuningan','linen','tali_kulit','sol','lubang','sarung_kulit','kayu_tombak',hose='wol_halus #6f2a26',wams='wol_halus #d8cbb0',kulit_sepatu='kulit #33251c',gelap='polos #14110f',kulit_tartsche='kulit #4a3524',tali_rami='pita #cdbb93')
Z.celana('celana','hose',bawah=-1.56,prof=((-.72,.004),(-.95,.003),(-1.10,.0025),(-1.20,.0015),(-1.57,.0010)),lipat=.0012)
Z.sepatu('sepatu','kulit_sepatu',tinggi=.058,lancip=.0)
Z.baju('wams','wams',hem=-.735,lengan=ALL-.020,lengan_prof=[(0,.005),(.20,.004),(ALL,.000)],tebal=.0060,longgar=.003,kibar=.010,lipat=.003,leher=-.110,ikat=-.580)
kotak=lambda t,y:np.exp(-((y+.385)/.140)**4)*(.072*np.exp(-((np.degrees(t)+46)/27)**2)+.030*np.exp(-((np.degrees(t)-32)/34)**2))
with ukuran_uv(Z,1,1): Z.zirah_dada('dada','baja',y0=-.575,y_leher=-.215,y_ketiak=-.400,ruang=.008,teb=.0030,relief=lambda t,y:np.where(np.cos(t)>0,kotak(t,y),0),kembang=.008,tepi=.0042,nu=61,nv=33,sisi=88)
Z.tambah_medan(('dada__',))
Fm=Z.muka_badan(1)
def titik_dada(x,y,o=0.): return Fm(np.array([x]),np.array([y]),np.array([o]))[0]
# penyangga depan dan palang belakang untuk tombak, di sisi kanan
p=titik_dada(-.135,-.440); a=np.linspace(0,1,9); z0=p[2]
K.pipa('dada__baja',np.stack([-.135-.004*a,-.440+0*a,z0-.010+.062*a],1),.0105); K.pipa('dada__baja',np.stack([-.172+.066*a,-.432+.030*(2*a-1)**2,0*a+z0+.046],1),.0085)      # penyangga depan: lengan pendek dengan cekungan untuk tombak
paku(K,'dada__kuningan',np.array([titik_dada(-.135,-.415,.001),titik_dada(-.135,-.465,.001)]),np.repeat([[-.3,0,1.]],2,0),.0060,.0040)
Fs=Z.keliling_badan(-.56,-.30); tt=W(np.linspace(-50,-128,15)); q=Fs(tt,0*tt-.462,.0085); q=N.gaussian_filter1d(q,1.5,axis=0,mode='nearest'); q0=Fs(tt[:1],0*tt[:1]-.462,-.002); e=q[-1]; ekor=e+np.array([[-.010,.002,-.05],[-.016,.006,-.10],[-.018,.004,-.145],[-.018,-.014,-.165],[-.018,-.034,-.160]]); K.pipa('dada__baja',np.concatenate([q0,q[1:],Cs(np.arange(6),np.concatenate([e[None],ekor]))(np.linspace(.4,5,18))]),.0080)      # palang belakang: menahan pangkal tombak
paku(K,'dada__kuningan',Fs(W(np.array([-60.,-78.])),np.array([-.462,-.462]),.0160),np.stack([np.sin(W(np.array([-60.,-78.]))),[0,0],np.cos(W(np.array([-60.,-78.])))],1),.0055,.0036)
F=tabung_rok(Z,-.570,-.870,ruang=.006,kembang=.22)
for a_,b_ in((-88,88),(92,268)): bilah_rok(Z,'rok','baja',F,-.572,-.712,4,a_,b_,uv=(1,1),rim='baja',rr=.0015,paku_='kuningan',sisi=(1,),nu=61)
bilah_rok(Z,'rok','baja',F,-.706,-.868,3,lambda y:4+14*np.clip((-.700-y)/.15,0,1),lambda y:0*y+88,lebih=.0035,rim='baja',rr=.0015,rim_tepi='baja',rr_tepi=.0030,paku_='kuningan')
Z.tambah_medan(('rok__',))
gelang(Z,'lengan','baja',.075,.215,4,rim='baja',paku_='kuningan')
gelang(Z,'lengan','baja',.300,.490,4,rim='baja',paku_='kuningan',sisi=(-1,))
siku(Z,'lengan','baja',rim='baja',rr=.0022,paku_='kuningan',sayap=50,kipas=False,lekuk=.0)
Z.tambah_medan(('lengan__',),badan=False)
kubah_bahu(Z,'bahu','baja',sisi=(1,-1),rim='baja',rr=.0026,lame=3,rim_lame='baja',paku_='kuningan',sayap_d=-56,sayap_b=-50,gd=50.,gb=50.,luar_=128.)
Z.tambah_medan(('bahu__',),badan=False)
# manifer: sarung kiri yang kaku, satu pelat dari jari sampai siku
Z.sarung_tangan('sarungtangan','sarung_kulit',tebal=.0017,lengan=.055)
def manifer():
    sarung_pelat(Z,'sarungtangan','baja',gaya='mitten',sisi=(1,),manset=.185,kembang=.020,rim='baja',rr=.0024,uv_jari=(1,1),ruang=.0050,runcing=.10)
manifer()
# cakram ketiak kanan dengan takik untuk tombak
besagew(Z,'dada','baja',(-.188,-.322,.06),(-.30,.05,1.),r=.082,gantung_=(-.150,-.222,.045),takik=.28)
# tameng kecil berlapis kulit, tergantung di dada kiri
n_=u_(np.array([.42,.05,1.])); ax=u_(np.cross([0,1.,0],n_)); up=np.cross(n_,ax); cT=np.array([.098,-.400,.06]); wT,hT=.135,.158
def TS(u,v,o=0.):
    u,v,o=np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float),np.asarray(o,float)); su=np.sign(u)*np.abs(u); k=1-.06*np.abs(v)**6; return cT+(wT*su*k)[...,None]*ax+(hT*v*(1-.05*np.abs(u)**6))[...,None]*up+(.030*v**2-.014*u**2+o)[...,None]*n_
g_=jarak_luar(Z,TS(np.linspace(-1,1,25)[:,None],np.linspace(-1,1,25)[None]),n_)+.004; TF=lambda u,v,o=0.:TS(u,v,o)+n_*g_; pelat(K,'tartsche','kulit_tartsche',TF,np.linspace(-1,1,33),np.linspace(-1,1,33),.013,lambda Q:0*Q+n_,uv=(3,3),rim='kulit_tartsche',rr=.0070)
for u in(-.16,.16):      # dua tali lewat lubang di papan, diikat di depan dan di dada
    a=TF(np.array(u),np.array(.30),.0135); b=TF(np.array(u),np.array(.30),-.001); d=titik_dada(float(b[0]),float(b[1])-.0,.000); K.pipa('tartsche__tali_rami',np.stack([a,a+n_*.004,b,b+(d-b)*.5,d]),.0042); K.bola('tartsche__tali_rami',a+n_*.003,.0075,(1,1,.8),1); K.bola('tartsche__kuningan',d,.0080,(1,1,.6),1)
a,b=[TF(np.array(u),np.array(.30),.0160) for u in(-.16,.16)]; x=np.linspace(0,1,13)[:,None]; K.pipa('tartsche__tali_rami',a+(b-a)*x+n_*(.003)-up*(.010*np.sin(np.pi*x)),.0040)
# helm mulut kodok
rg=[(-.300,.172,-.222,-.152,.132,.10,.045),(-.262,.142,-.195,-.130,.112,.15,.030),(-.205,.122,-.140,-.116,.098,.25,.010),(-.150,.118,-.095,-.114,.093,.38,0),(-.095,.136,-.050,-.120,.097,.50,.006),(-.045,.168,-.015,-.128,.106,.60,.016),(-.008,.205,.014,-.132,.114,.66,.026),(.012,.228,.036,-.133,.118,.70,.030),(.052,.172,.062,-.131,.115,.55,.012)]
H=HelmPelat(Z,rg+ring_tempurung(.052,.172,.062,-.131,.115,.154,-.012,m0=.55,ls0=.012,p1=.82)); 
g_h=np.linspace(0,1,801); k_h=H.kol(g_h); hl=N.gaussian_filter1d(k_h,26,axis=0,mode='nearest'); w_h=ss((g_h-.05)/.08)*ss((H.fy(.118)-g_h)/.07); k_h[:,[2,3,4,6]]+=(hl-k_h)[:,[2,3,4,6]]*w_h[:,None]; at_=g_h>H.fy(.052); k_h[at_,6]*=np.clip(k_h[at_,4]/.115,0,1)**1.5; H.kol=Pc(g_h,k_h); tg_=k_h[:,2:4]+(k_h[:,0:2]-k_h[:,2:4])*H.k; tg_=tg_+(N.gaussian_filter1d(tg_,38,axis=0,mode='nearest')-tg_)*w_h[:,None]; H.garis_sisi=Pc(g_h,tg_)
def dasar_h(t,f,s=H):      # seperti HelmPelat.dasar, tetapi garis sisi kepala dihaluskan supaya lekuk paruh depan tidak merambat ke belakang
    t,f=np.broadcast_arrays(np.asarray(t,float),np.asarray(f,float)); f=np.clip(f,0,1); k=s.kol(f); yF,zF,yB,zB,w,m,ls=[k[...,i] for i in range(7)]; M_=s.garis_sisi(f); My,Mz=M_[...,0],M_[...,1]; c,sn=np.cos(t),np.sin(t); a=(np.sqrt(sn**2+s.e**2)-s.e)/(np.sqrt(1+s.e**2)-s.e); C=np.where(c>0,(1-m)*np.abs(c)+m*(1-a),np.abs(c)); return np.stack([w*sn,My+(np.where(c>0,yF,yB)-My)*C+ls*sn**2,Mz+(np.where(c>0,zF,zB)-Mz)*C],-1)
H.dasar=dasar_h; n_asli=H.n; n_kutub=n_asli(np.linspace(-np.pi,np.pi,73)[:-1],np.full(72,.965)).mean(0); n_kutub[0]=0; n_kutub/=np.linalg.norm(n_kutub)
def n_h(t,f):      # di ubun-ubun semua arah disatukan supaya tebal pelat bertemu rapat di satu titik
    t,f=np.broadcast_arrays(np.asarray(t,float),np.asarray(f,float)); q=n_asli(t,np.minimum(f,.985)); b=ss((f-.93)/.065)[...,None]; q=q*(1-b)+n_kutub*b; return q/np.linalg.norm(q,axis=-1,keepdims=True)
H.n=n_h      # belakang dan sisi helm rata, tanpa bekas sambungan ring
H.lapisan(.05,bahan='gelap',o=-.007)
fl=H.fy(.011); fk=H.fy(.050)
H.lempeng('depan','baja',lambda v:104-4*v,0.,fl,o=.0008,urut=20,nu=73,nv=29,rim='baja',rr=.0030,teb=.0026,geser=(0,-.02,.16))
rus=lambda t,f,p:.0026*sum(np.exp(-((p[...,0]-c*(1-.35*np.clip(-p[...,2]/.13,0,1)))/.0040)**2) for c in(-.075,-.054,-.034,-.016,0,.016,.034,.054,.075))*ss((p[...,1]-.055)/.03)*ss((.11-p[...,2])/.05)*ss((p[...,2]-.012)/.060)      # rusuk hanya di depan ubun-ubun, belakang licin
H.tempurung('baja',fk,0.,teb=.0026,geser=(0,.10,-.06),relief=rus,nv=33)
e=np.linspace(-W(84),W(84),41); pipa_uv(K,H.tahap('tempurung',10,(0,.10,-.06))+'__baja',H(e,0*e+fk,.0016),.0032)
deret_paku(K,'kabuto_depan__kuningan',lambda t,f:H(t,f,.0034),W(np.linspace(-96,96,60)),0*np.linspace(0,1,60)+H.fy(-.225),.034,.0040,.0024,0.,H._lu)
deret_paku(K,'kabuto_tempurung__kuningan',lambda t,f:H(t,f,.0030),W(np.linspace(-80,80,60)),0*np.linspace(0,1,60)+H.fy(.068),.030,.0036,.0022,0.,H._lu)
for sg in(1,-1): t=W(sg*np.linspace(96.,96.,12)); f=np.linspace(.06,fl*.94,12); deret_paku(K,'kabuto_depan__kuningan',lambda a,b:H(a,b,.0034),t,f,.030,.0040,.0024,0.,H._lu)
# engsel depan dan gesper belakang: pelat yang dibaut ke dada dan punggung
q=H.tahap('baut',5,(0,-.04,.10)); FB=Z.muka_badan(-1)
def engsel(Fb,w,y0,y1,ta,nm_):
    n=13; s=np.linspace(0,1,n); up_=H(np.array([ta]),np.array([.035]),.0042)[0]; A=Fb(0*s,y0+(y1-y0)*s,0*s+.0085); A[:,0]=0; A=N.gaussian_filter1d(A,1.5,axis=0,mode='nearest'); P_=np.concatenate([up_[None],(up_+A[0])[None]/2,A]); N_=np.repeat([[1.,0,0]],len(P_),0); K.isi(f'{q}__baja',[Sj.pita(P_,N_,.0040,w)])
    for y in np.linspace(y0+(y1-y0)*.25,y1-(y1-y0)*.12,2):
        for x in(-w*.55,w*.55): zc=float(np.interp(-y,-A[:,1],A[:,2])); c=np.array([0,y,zc+.0016*np.sign(zc-Z.CZ)]); paku(K,f'{q}__kuningan',np.array([[x,y,c[2]]]),np.array([[0,0,np.sign(c[2]-Z.CZ)]]),.0085,.0070)
engsel(Fm,.034,-.300,-.400,0.,'depan'); engsel(FB,.026,-.235,-.350,np.pi,'belakang')
# tombak turnamen: batang tebal, pelindung tangan bentuk corong, mata mahkota
T=Kaku(); g=.0165; prof=[(-1.02,.022),(-.55,.027),(-.16,.028),(-.085,g),(.085,g),(.125,.030),(.60,.033),(1.4,.029),(2.02,.024)]; yy=np.linspace(-1.02,2.02,70); r_=Pc([a for a,_ in prof],[b for _,b in prof])(yy); T.loft('tombak__kayu_tombak',yy,0.,r_,r_,nj=20)
a_=np.linspace(0,2*np.pi,49); vs=np.linspace(0,1,14); VP=lambda a,v:(lambda a,v:np.stack([(.032+.118*np.clip(1-v,0,1)**1.15)*np.cos(a),.105+.150*v,(.032+.118*np.clip(1-v,0,1)**1.15)*np.sin(a)],-1))(*np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float))); pelat(T,'tombak','baja',VP,a_,vs,.0022,lambda Q:Q*[1,0,1]+[0,.05,0],rim='baja',rr=.0036,sisi='ac',tutup=True); paku(T,'tombak__kuningan',VP(np.linspace(0,2*np.pi,13)[:-1],0*np.zeros(12)+.10)+0,np.stack([np.cos(np.linspace(0,2*np.pi,13)[:-1]),0*np.zeros(12)+.6,np.sin(np.linspace(0,2*np.pi,13)[:-1])],-1),.0045,.0045)
yc=np.linspace(1.985,2.060,8); T.loft('tombak__baja',yc,0.,np.interp(yc,[1.985,2.04,2.06],[.0262,.030,.026]),np.interp(yc,[1.985,2.04,2.06],[.0262,.030,.026]),nj=20)
for k in range(3): a=2*np.pi*k/3+.3; d=np.array([np.cos(a),0,np.sin(a)]); T.pipa('tombak__baja',np.array([d*.012+[0,2.045,0],d*.026+[0,2.065,0],d*.034+[0,2.090,0],d*.035+[0,2.112,0]]),.0085); T.bola('tombak__baja',d*.035+[0,2.114,0],.0098,(1,1,1),1)
Z.selesai(['celana','wams','sepatu','dada','rok','lengan','bahu','sarungtangan','tartsche','helm','tombak'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0175,titik=(-.37,-.60,.25),poros=(0,1.,.0),lantai=-1.02))
