# Prajurit Akrotiri sekitar 1600 SM menurut frisa miniatur West House: perisai menara kulit sapi, tombak sangat panjang, helm gading
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/greek/kit.py').read(),'greek/kit.py','exec'))
Z=Zirah('akrotiri'); K=Z.K
AS='assets/site/armours/akrotiri/'; r0=np.random.default_rng(5)
im=kanvas(640,1024,'#e9e0cb')
for i in range(62):
    x,y=r0.uniform(.04,.96),r0.uniform(.03,.97); R_=r0.uniform(.012,.030); q=np.linspace(0,2*np.pi,14)[:-1]; f=1+.30*np.sin(2*q+i)+.18*np.sin(4*q+2*i); poli(im,[(x+R_*a*np.cos(b),y+R_*.62*a*np.sin(b)) for a,b in zip(f,q)],'#8a3f2a')
simpan_cat(im,AS+'shield.jpg',aus=.5)
Z.bahan('besi','perunggu','perunggu_terang','emas','linen','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','gading','tepi_sepatu','bulu_kuda','papan','tali_pegangan','rambut_kepala',gading_babi='polos #e9dfc6',kulit_topi='kulit #2c2a2c',biru='polos #3f6488',jambul_biru='polos #27364f',merah='pita #8f3526',kilt='linen #ece4d2',rumbai='linen #d9cba8',tepi_merah='kulit #8a3f2a',muka=dict(jenis='ubin',peta='shield.jpg'))
Z.baju('tunik','linen',hem=-.655,leher=-.135,lengan=.045,longgar=.002,kibar=.006,lipat=.004,ikat=-.60,cekik=.006)
rok(Z,'rok','kilt',hem=-.930,tepi='merah',tepi_w=.008,tepi_di=('hem',),kibar=.036,lipat=.022,nl=10); Z.sabuk('rok','merah',y=-.603,w=.0100,ujung=0)
H=helm_babi(Z,AX=.1030,AF=.1210,AB=.1240,Yt=.226,pita=('kulit_topi','biru','kulit_topi'),tepi_pipi='biru'); ekor_puncak(H,'jambul_biru',L=.36,n=160,pangkal=.012); K.bola(H.tahap('puncak',10,[0,.16,0])+'__kulit_topi',H.pusat(.006),.0140,(1,1.05,1),2); a=np.arange(8)*np.pi/4; [K.bola(H.tahap('puncak',10,[0,.16,0])+'__gading_babi',H.pusat(.004)+[.0135*np.cos(x),.0,.0135*np.sin(x)],.0032,(1,1,1),1) for x in a]
KP=Kaku(); g=pedang_perunggu(KP,.79,[(0,.0240),(.10,.0200),(.5,.0165),(.9,.0110),(1,.0030)],gagang='kayu_tombak',GP=.048,bahu=.031,r=.0180,ujung=.030); 
ye=.020+.79+.018; KP.bola('pedang__kulit_sarung',[0,ye,0],.0140,(1,1,.9),2); r1=np.random.default_rng(1)
for i in range(26): a=r1.uniform(0,2*np.pi); q=np.linspace(0,1,7); KP.pipa('pedang__rumbai',np.stack([.008*np.cos(a)*(1+1.2*q),ye+.008+.185*q,.008*np.sin(a)*(1+1.2*q)],1),.0019*np.linspace(1.1,.6,7),ns=4)
Z.telamon(KP,g,w=.0120)
T=Kaku(); tombak_lengkap(T,-1.10,1.65,.25,.0125,'tombak',besi='perunggu_terang',kayu='kayu_tombak')
S=Kaku(); SP0=menara(.60,1.05,lengkung=.14,atap=0.); SP=lambda u,v:(lambda S_,v:S_*np.stack([1-.05*(np.asarray(v)+1)/2,1+0*np.asarray(v),1+0*np.asarray(v)],-1))(SP0(u,v),np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float))[1]); dl,bl,HZ=perisai_bentuk(S,SP,tepi='tepi_merah',rt=.0075,TK=.009); tali_perisai(S,SP,.60,1.05)
Z.selesai(['tunik','rok','helm','pedang','tombak','perisai'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0125,titik=(-.40,-.52,.235),lantai=-1.10),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=HZ,r=.0098,bawah=-.53))
