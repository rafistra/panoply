# Pangeran Numidia sekitar 130 SM menurut isi makam Es Soumaa, El Khroub (helm bertelinga, baju rantai, pedang, mata tombak); pakaian menurut Strabo
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/africa/kit.py').read(),'africa/kit.py','exec'))
Z=Zirah('numidia'); K=Z.K
Z.bahan('perunggu','besi','rantai','tali_kulit','kulit','kulit_sabuk','papan','tepi_perisai','tali_pegangan','kayu_tombak','linen','emas',wol_tunik='wol_halus #e2d7be',pinggir='pita #702431',alas='kulit #6d4a2b',kulit_pinggir='kulit #5a3822',sol='kulit #6b4526',tali_sandal='kulit #5a351d',wol_jubah='wol #70402a',wol_jumbai='wol #5c3222',besi_helm='besi_gelap #5b5048',kayu_aras='kulit #6a3c22',gagang_tulang='polos #d5c6a2',rambut_kepala='polos #17110e',muka='kulit #a5825a')
Z.baju('tunik','wol_tunik',hem=-1.190,lengan=.255,longgar=.005,lengan_prof=[(0,.006),(.12,.014),(.255,.034)],kibar=.055,lipat=.022,nl=10,leher=-.124,ikat=-.600,tepi='pinggir',tepi_w=.040,tepi_di=('hem',))
Z.sandal('sandal','sol','tali_sandal',tebal=.0070,lebih=.0050,jenis='silang',lebar=.0065,ikat=2)
Z.baju('zirah','rantai',hem=-.845,lengan=.030,tebal=.0062,longgar=.0035,lengan_prof=[(0,.004),(.03,.006)],kibar=.018,lipat=.005,leher=-.132,dekolte=.050,kerut=0,ikat=-.600,tepi='kulit_pinggir',tepi_w=.006,tepi_di=('leher','lengan'))
for sg in(1,-1):      # lapisan bahu yang dikait di dada
    Z.tali_badan('zirah','rantai',[(sg*.070,-.225,-.130),(sg*.086,-.172,-.095),(sg*.098,-.140,-.030),(sg*.092,-.155,.055),(sg*.066,-.245,.125),(sg*.052,-.325,.140)],w=.074,teb=.0050,off=.0016); sb=.037
    c,N_=Z.tali_badan('zirah','kulit_pinggir',[(sg*.050,-.160,.070),(sg*.032,-.245,.130),(sg*.016,-.325,.145)],w=.0060,teb=.0034,off=.0050)
Z.tali_sudut('zirah','rantai',[(138,-.240),(180,-.232),(222,-.240)],w=.110,teb=.0050,off=.0016)
T6=Z.tali_sudut('zirah','perunggu',[(-17,-.300),(0,-.296),(17,-.300)],w=.0080,teb=.0030,off=.0078); c,N_=T6; [paku(K,'zirah__perunggu',(c[i]+N_[i]*.0016)[None],N_[i][None],r,.0040) for i,r in((3,.0085),(25,.0110),(46,.0085))]
Z.tambah_medan(('zirah',))
for y in(-.592,-.624): Z.sabuk('sabuk','kulit_sabuk',y=y,w=.0140,tebal=.0036,ujung=0)
# pedang lurus 72 cm, sarung kayu aras berlapis kulit, pita perunggu
LB=.560; KP=Kaku(); g=sarung_pedang(KP,LB,[(0,.0300),(.45,.0285),(.72,.0240),(.90,.0130),(1,.0015)],kulit='kayu_aras',logam='perunggu',gelang=(.02,.24),nm='pedang',gelang_h=.016,ujung=.045,lebih=.0040,tt=.0080)
KP.loft('pedang__gagang_tulang',[-.128,-.122,-.108,-.096,-.084,-.072,-.060,-.048,-.036,-.024,-.010,.006,.016],0.,[.0200,.0245,.0230,.0140,.0118,.0140,.0118,.0140,.0118,.0140,.0150,.0290,.0300],[.0110,.0130,.0125,.0102,.0094,.0102,.0094,.0102,.0094,.0102,.0105,.0115,.0110],nj=18,pang=2.4)
Z.gantung(KP,g,sisi=1,pit=(54,62,70),yaw=(-12,-4,4),zz=(-.01,.02,.05))
for z in(1,-1): Z.tali_badan('pedang','tali_kulit',[(-.095,-.142,-.004*z),(-.060,-.230,.112*z),(.060,-.420,.130*z),(.150,-.560,.055*z)],w=.016,teb=.0030,off=.0082 if z>0 else .0016)
Z.jubah('jubah','wol_jubah',y1=-1.300,geser=-58,lebar=70.,bros='perunggu',bros_jenis='bundar',rumbai='wol_jumbai',naik=.016,y0=-.134,lipat=.018,kembang=.06,tebal=.0040)
Z.rambut(janggut=True)
H=Helm(Z,AX=.1120,AF=.1230,AB=.1280,Yb=-.004,Yt=.232,pang=2.1,profil=[(0,.97),(.08,1.0),(.20,.965),(.36,.83),(.54,.62),(.70,.42),(.84,.245),(.93,.135),(1,.035)],rim=lambda t:(.052*ss((1.18-np.abs(np.arctan2(np.sin(t),np.cos(t))))/.30)-.030*np.exp(-((np.abs(np.arctan2(np.sin(t),np.cos(t)))-1.75)/.42)**2)-.016*np.clip(-np.cos(t),0,1)))
def telinga(t,f):      # dua telinga manusia timbul di sisi
    t,f=np.broadcast_arrays(np.asarray(t,float),np.asarray(f,float)); a=np.abs(np.arctan2(np.sin(t),np.cos(t))); u=(1.66-a)*.112; w=(f-.185)*.236; w2=w-.10*u; r=np.hypot((u+.10*w)/.0150,w2/.0245); th=np.arctan2(w2,u+.10*w); luar=.0095*np.exp(-((r-1.)/.20)**2)*np.clip(1.25-.9*np.exp(-((th-.1)/.55)**2)*(u>0),0,1.3); dlm=.0055*np.exp(-((np.hypot((u-.001)/.0085,(w2-.002)/.0140)-1)/.28)**2)*(u<.006); cup=.0060*np.exp(-((u+.0005)/.0070)**2-((w2+.0230)/.0070)**2); alas_=.0030*np.clip(1.25-r,0,.35)/.35
    return luar+dlm+cup+alas_+.0009*np.sin(t*5+1)*np.sin(f*9)
H.relief=telinga; H.kubah('besi_helm',teb=.0018,nu=191,nv=61,gulung=.0016,lapis='alas'); rg=np.random.default_rng(5)
for sg in(1,-1):      # kepang rambut di tengkuk
    for i in range(6):
        t=np.pi+sg*(.10+.17*i); p=H(t,.0,-.012); e=np.linspace(0,1,40); q=p+np.stack([.004*np.sin(e*3+i)*sg,-.118*e*rg.uniform(.85,1.05)+.020,-.004*e-.010*e*np.abs(np.cos(t))],1); K.pipa('kabuto_kepang__rambut_kepala',q,.0052*(1+.24*np.abs(np.sin(e*np.pi*9)))*np.interp(e,[0,.9,1],[1,.85,.4]),ns=7)
Z.HT['kabuto_kepang']=(2,[0,-.02,-.06],0,1)
T=Kaku(); tombak_lengkap(T,-1.112,.890,.30,.0125,'tombak',bentuk=((0,.16,.26,.50,.82,1),(.0095,.0100,.0190,.0240,.0150,.0006)),besi='besi')
S=Kaku(); SF=bundar(.300,.030); perisai_lingkar(S,R=.300,cembung=.030,TK=.008,tepi='tepi_perisai',umbo='muka',umbo_r=.075,umbo_h=.045,pegang=('tengah',-.046),paku_pegang=False)
for i,(dx,dy) in enumerate(((.052,.02),(.070,-.03))):
    S.pipa('lembing__kayu_tombak',np.array([[dx+.030,-.620+dy,-.058],[dx,0,-.050],[dx-.030,.610+dy,-.054]]),.0068,ns=8); u=u_(np.array([-.030,.610,-.004])); v=np.array([dx-.030,.600+dy,-.054]); S.pipa('lembing__besi',np.stack([v,v+u*.05,v+u*.12]),np.array([.0080,.0062,.0008]),ns=8)
dl,bk=dalam_dari(SF); Z.ikut=dict(janggut='helm',rambut='helm',lembing='perisai')
Z.selesai(['tunik','sandal','zirah','sabuk','pedang','jubah','helm','tombak','perisai'],'jubah',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0125,titik=(-.40,-.52,.215),lantai=-1.116),perisai=dict(K=S,dalam=dl,belakang=bk(.008),HZ=[0,0,-.046],r=.0094))
