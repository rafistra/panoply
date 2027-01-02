# Perwira Romawi akhir sekitar 320 dengan helm Berkasovo I
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/eastern/kit.py').read(),'eastern/kit.py','exec'))
Z=Zirah('berkasovo'); K=Z.K
Z.bahan('rantai','besi','besi_tempa','perunggu','perunggu_terang','perak','linen','kulit_sabuk','tali_kulit','kulit_sarung','kulit_sepatu','tepi_sepatu','sol','kayu_tombak','papan','tepi_perisai','tali_pegangan','gading',wol_tunik='wol #ddd2b8',pita_ungu='pita #5d2b4d',wol_celana='wol #7c6a4c',wol_jubah='wol #8a5a33',emas_sepuh='emas #d2a247',kaca_hijau='polos #1f6b46',kaca_oniks='polos #2e1b2c',kaca_putih='polos #d9d3cb',kaca_biru='polos #27447f',muka='kulit #86291f')
for k_ in('kaca_hijau','kaca_oniks','kaca_putih','kaca_biru'): Z.BH[k_]['kasar']=.16
Z.celana('celana','wol_celana',bawah=-1.545,prof=((-.72,.006),(-.95,.008),(-1.10,.007),(-1.20,.003),(-1.50,.0015),(-1.55,.0012)))
Z.sepatu('sepatu','kulit_sepatu',tinggi=.050,tepi='tepi_sepatu')
Z.baju('tunik','wol_tunik',hem=-1.06,lengan=ALL-.014,longgar=.004,lengan_prof=[(0,.004),(.25,.006),(.42,.004),(ALL,.002)],kibar=.044,lipat=.024,tepi='pita_ungu',tepi_w=.018,tepi_di=('hem','lengan'),ikat=-.590)
Z.baju('rantai','rantai',hem=-.90,lengan=.235,tebal=.0050,longgar=.004,lengan_prof=[(0,.005),(.20,.008),(.235,.012)],kibar=.026,lipat=.010,ikat=-.590,n=25000)
Z.sabuk('sabuk','kulit_sabuk',y=-.592,w=.0290,tebal=.0038,logam='perunggu',keping=11,jns_keping='kotak',ujung=.20)
Z.jubah('jubah','wol_jubah',y1=-1.30,geser=-62,bros='perunggu_terang',bros_jenis='busur',lipat=.016)
Z.rambut(janggut=False,nm='rambut')
H=Helm(Z,AX=.1010,AF=.1210,AB=.1240,Yb=.034,Yt=.160,pang=2.15,profil=[(0,1),(.20,.985),(.42,.905),(.62,.77),(.80,.57),(.92,.35),(1,.03)],rim=lambda t:.007*np.exp(-((np.abs(t)-.36)/.20)**2)-.005*np.exp(-(t/.12)**2)); E='emas_sepuh'; B3=('kaca_hijau','kaca_oniks','kaca_biru')
H.kubah(E,gulung=.0014); H.pita_datar(E,-.01,.185,teb=.0016,mutiara=E); H.pita_tegak(E,sudut=(-90,90),w0=.0120,w1=.0120,f0=.19,f1=.93,teb=.0016,nm='pitasamping',paku_='perak',jarak=.032,tepi=E)
H.hidung(E,w=.0080,panjang=.058,f0=.06,ujung=1.9,alis=E)
q=H.tahap('jambul',8,[0,.20,0]); t,f=H.garis_puncak(0.,.10,121); P0=H(t,f,.0016); nn=N.gaussian_filter1d(H.n(t,f),3,axis=0,mode='nearest'); nn[:,0]=0; nn=u_(nn); a=np.linspace(-1,1,9); Lp=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P0,axis=0),axis=1))]
def jb(h0,w_,cb): 
    S_=P0[:,None]+a[None,:,None]*w_*np.array([1.,0,0])+nn[:,None]*(h0+cb*(1-a**2))[None,:,None]; m=kisi(S_); ok=(m[1].reshape(S_.shape)*nn[:,None]).sum()>0; K.tambah(f'{q}__{E}',m[:3] if ok else (m[0],-m[1],m[2][:,::-1])); return S_
jb(0.,.0140,.0100); jb(.0300,.0125,.0016); S_=P0[:,None]+a[None,:,None]*.0125*np.array([1.,0,0])+nn[:,None]*.0265; m=kisi(S_); ok=(m[1].reshape(S_.shape)*nn[:,None]).sum()<0; K.tambah(f'{q}__{E}',m[:3] if ok else (m[0],-m[1],m[2][:,::-1]))
for sg in(1,-1): K.pipa(f'{q}__{E}',P0+[sg*.0125,0,0]+nn*.0285,.0022,ns=6)
for i,x in enumerate(np.linspace(.008,Lp[-1]-.008,14)):
    j=int(np.searchsorted(Lp,x)); j=min(j,120)
    for sg in(1,-1): K.pipa(f'{q}__{"perak" if i%2 else E}',np.array([P0[j]+[sg*.0085,0,0]+nn[j]*.0060,P0[j]+[sg*.0085,0,0]+nn[j]*.0285]),.0021,ns=7)
for i,x in enumerate(np.linspace(.010,Lp[-1]-.010,13)): j=min(int(np.searchsorted(Lp,x)),120); K.bola(f'{q}__{B3[i%3]}',P0[j]+nn[j]*.0320,.0046,(1,1,1),2)
for i,(x,f_) in enumerate([(0,.10),(13,.10),(-13,.10),(27,.11),(-27,.11),(41,.10),(-41,.10),(58,.10),(-58,.10),(118,.10),(-118,.10),(140,.10),(-140,.10),(162,.10),(-162,.10)]): H.batu(B3[(i+1)//2%3],W(x),f_,.0062 if i else .0095,.0050,.0030,dudukan=E,kotak=(i+1)//2%3==0)
for sg in(1,-1):
    for f_ in(.36,.56,.76): H.batu(B3[int(f_*10)%3],W(sg*90),f_,.0058,.0048,.0030,dudukan=E,nm='batu',o=.0026)
    for x,f_,k_ in((28,.36,0),(50,.34,2),(40,.56,1),(130,.36,0),(152,.34,2),(141,.56,1)): H.batu(B3[k_],W(sg*x),f_,.0062,.0052,.0032,dudukan=E,kotak=k_==0)
def pd(Kc,G,q):
    for a_,b_,k_,r in((-.45,.52,'kaca_hijau',(.0080,.0060)),(.35,.50,'kaca_hijau',(.0080,.0060)),(-.30,-.10,'kaca_oniks',(.0060,.0090)),(.30,-.25,'kaca_oniks',(.0060,.0085))):
        p=G(np.array(a_),np.array(b_)); Kc.bola(f'{q}__{k_}',p+[.0016,0,0],.006,(.55,r[1]/.006,r[0]/.006),2); e_=np.linspace(0,2*np.pi,19)[:-1]; Kc.pipa(f'{q}__{E}',p+np.stack([0*e_+.0018,r[1]*1.15*np.sin(e_),r[0]*1.15*np.cos(e_)],1),.0011,True,ns=5)
H.pipi(E,panjang=.128,profil=((0,.060),(.14,.062),(.34,.056),(.55,.044),(.80,.034),(1,.020)),tengah=((0,-.012),(.35,.004),(.7,.022),(1,.034)),engsel='kulit_sabuk',mutiara=E,dekor=pd,gulung=.0014)
H.tengkuk(E,n=1,w=40,h=.072,luar_=.020,nm='tengkuk',y0=.030)
LB=.75; lb=[(0,.0250),(.5,.0240),(.86,.0210),(.95,.0130),(1,.0006)]
KP=Kaku(); g=sarung_pedang(KP,LB,lb,logam='perunggu',gelang=(.10,.22),nm='spatha',ujung=.05); palang_pedang(KP,'spatha__gading',.010,L=.040,h=.0110,t=.0150); gagang_pedang(KP,'spatha__gading',lilit=.016); KP.bola('spatha__gading',[0,-.060,0],.021,(1.15,.85,.9),3); Z.gantung(KP,g,sisi=1,logam='perunggu')
T=Kaku(); tombak_lengkap(T,-1.10,1.04,.26,.0125,'tombak',bentuk=((0,.16,.28,.45,.80,1),(.0085,.0092,.0170,.0225,.0130,.0006)),besi='besi')
def Sf(u,v): u,v=np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float)); a=np.arctan2(u,v); r=np.maximum(np.abs(u),np.abs(v)); return np.stack([.425*r*np.sin(a),.525*r*np.cos(a),-.055*r**2],-1)
aa=np.linspace(0,2*np.pi,97)
S=Kaku(); dl,bl=perisai_lingkar(S,.5,.055,TK=.009,umbo='besi',umbo_r=.075,umbo_h=.065,paku_=None); sk_=np.array([.85,1.05,1.])
S2=Kaku()
for n_,m_ in S.hasil().items(): ks=sk_ if n_.split('__')[1] in('muka','papan','tepi_perisai') else np.ones(3); S2.tambah(n_,(m_[0]*ks,u_(m_[1]/ks))+tuple(m_[2:]))
S=S2; dl2=lambda x,y:np.hypot(x/.85,y/1.05)<.512; bl2=lambda x,y:-.055*np.minimum(np.hypot(x/.85,y/1.05)/.5,1)**2-.013
Z.ikut=dict(rambut='helm')
Z.selesai(['celana','sepatu','tunik','rantai','sabuk','jubah','helm','spatha','tombak','perisai'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0125,titik=(-.40,-.52,.215),lantai=-1.112),perisai=dict(K=S,dalam=dl2,belakang=bl2,HZ=[0,0,-.046],r=.0098,bawah=-.525))
