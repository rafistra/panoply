# Kirasir Prancis 1815, resimen ke-1: kirasa pola 1810 (Musée de l'Armée 21098), helm 1810, kolet biru, pedang pola An XIII
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/europe/modern.py').read(),'europe/modern.py','exec'))
Z=Zirah('kirasir1815'); K=Z.K
Z.bahan('baja','besi','besi_tempa','linen','linen_putih','sol','tali_kulit',celana_kulit='wol_halus #d9cfb4',bot_hitam='kulit #1d1b1b',kolet='wol_halus #26304f',merah='wol_halus #a3262a',merah_tua='wol #97232a',baja_kilap=dict(jenis='anyam',tekstur='steel',ubin=.14,kuat=.14,warna='#c6c9cd',logam=1,kasar=.24,dua=True),kuningan='emas #c39a48',kulit_putih='kulit #e2dccb',pita_putih='linen #e8e3d4',jambul='polos #1a1817',bulu_hitam='bulu #2a2523',benang='polos #161c31',gagang='kulit #2b211d',kawat='emas #b8934a',timah='polos #d8d5cb')
Z.celana('celana','celana_kulit',bawah=-1.170,prof=((-.72,.010),(-.95,.008),(-1.10,.004),(-1.17,.002)),lipat=.0040)
Z.sepatu('bot','bot_hitam',tinggi=.430,tepi='bot_hitam',longgar=.007,tebal=.0050)
T,L=Z.tungkai(-1.000,-1.172,.0125); Kb=Kaku(); u=np.linspace(-np.pi,np.pi,49); v=np.linspace(0,1,13)      # kelepak kaku di atas lutut, bagian belakangnya lebih rendah
S=lambda a,b,o=0.:(lambda a,b,o:(lambda q,x:q+u_(T.luar(q))*(o+.010*np.clip(1-b,0,1)**1.6)[...,None])(T(a,np.clip(.030*np.clip(-np.cos(a),0,1)+(L-.030*np.clip(-np.cos(a),0,1))*b,0,L)),0))(*bc_(a,b,o))
Kb.lembar('bot__bot_hitam',S,u,v,0.,.0034,T.luar); [Kb.pipa('bot__bot_hitam',S(u[:-1],0*u[:-1]+b,.0017),.0026,True,ns=6) for b in(0.,1.)]
for n,m in Kb.hasil().items(): K.tambah(n,m); K.tambah(n,cermin([m])[0])
Z.tambah_medan(('bot',))
HP=lambda a:.120*(1-ss((np.abs(a)-1.75)/.35))+.018*np.clip(np.cos(a),0,1)
Z.baju('kolet','kolet',hem=-.865,lengan=ALL-.050,tebal=.0054,longgar=.003,lengan_prof=[(0,.006),(.25,.006),(.42,.004),(ALL,.002)],kibar=.012,lipat=.003,leher=-.144,ikat=-.585,hem_prof=HP,kerut=.0008,n=18000,buka='tengah')
datar_depan(Z,'celana__celana_kulit')      # sesudah Z.baju, karena lapisan kain berikutnya memulihkan bentuk dari simpanan
haluskan_ketiak(Z,'kolet__kolet'); kelim_bawah(Z,'kolet__kolet','kolet__merah',lambda a:-.865+HP(a))
DR=depan_rapat(Z); [bulat_kancing(K,'kolet__timah',DR(0.,y,.0006)[()],[0,0,1.],.0068) for y in np.linspace(-.185,-.640,10)]; jahitan(K,'kolet','benang',DR(-.014,np.linspace(-.165,-.70,41),.0012)); F=Muka(Z,-.90,-.15); kerah_tegak(Z,'kerah','merah',tinggi=.054,turun=.026)
for sg in(1,-1):      # lipatan ekor kolet merah di belakang
    K.lembar('kolet__merah',lambda a,b,sg=sg:F(np.pi-sg*(.05+.30*np.asarray(a)*(.25+.75*np.asarray(b))+0*np.asarray(b)),-.700-.150*np.asarray(b)+0*np.asarray(a),.0022),np.linspace(0,1,9),np.linspace(0,1,11),0.,.0014,F.luar); bulat_kancing(K,'kolet__timah',F(np.array([np.pi-sg*.16]),np.array([-.662]),.0024)[0],[-.0+sg*.16,0,-1],.0080)
lengan_manset(Z,'kolet','merah',.150,AL2-.050,tebal=.0022,lebih=.0016,tepi=.0012)
epolet(Z,'epolet','merah',tali='merah',n=36,pj=.056,x0=.096,x1=.184)
Z.sabuk('sabuk','kulit_putih',y=-.655,w=.0190,logam='kuningan',ujung=.0)
rl=lambda t,y:np.where(np.cos(t)>0,.030*np.clip(np.cos(t),0,1)**1.5*np.exp(-((y+.45)/.120)**2)+.0055*np.exp(-np.abs(t)/.07)*np.clip((-.250-y)/.06,0,1),0)
TD=TabungBadan(np.minimum(Z.B,.2),Z.lo,Z.h,Z.CZ,-.640,-.150,.0105,None,None,halus=(3.5,4.)); Z.T=TD; G=[]; y_=np.linspace(-.66,-.15,103); tm=N.gaussian_filter1d(np.interp(y_,[-.60,-.400,-.370,-.335,-.280,-.235,-.200,-.170],[86,86,76,60,54,57,64,70]),2.,mode='nearest'); TM=lambda y:W(np.interp(y,y_,tm))
def kirasa(depan):      # leher bulat, puncak bahu lebar, lubang lengan cekung
    def F(a,b):
        a,b=bc_(a,b); xa=np.abs(a); y0=-.610-(.026*np.clip(np.cos(W(86)*a),0,1)**5 if depan else 0*a); yt=np.interp(xa,[0,.20,.42,.60,.72,.90,1.],[-.222,-.219,-.203,-.184,-.176,-.178,-.186] if depan else [-.172,-.172,-.171,-.170,-.170,-.176,-.186]); y=y0+(yt-y0)*(b+1)/2; t=TM(y)*a; t=t if depan else np.pi-t; r=TD.r(t,y)+rl(t,y)+.018*np.clip((-.560-y)/.05,0,1)**2; return np.stack([r*np.sin(t),y,TD.CZ+r*np.cos(t)],-1)
    return F
for d in(True,False): G.append(pelat_tepi(K,'zirah',kirasa(d),0.,TD.luar,'baja_kilap',nu=65,nv=41,sudut=(.0,.0),teb=.0032,gulung=.0030))
lr=lambda q:u_((q-[0,0,Z.CZ])*[1,0,1]); e_=lambda n:np.linspace(-1,1,n)
for i,g in enumerate(G):      # paku kuningan di sekeliling tepi, dan kelim merah (fraise) bertepi putih yang menyembul di leher, ketiak, dan pinggang
    a=np.r_[e_(9)*.93,0*e_(5)+.955,0*e_(5)-.955]; b=np.r_[0*e_(9)-.945,e_(5)*.62-.25,e_(5)*.62-.25]; p=g(a,b); paku(K,'zirah__kuningan',p+lr(p)*.0032,lr(p),.0052,.0034); a=np.linspace(-.36,.36,5); p=g(a,0*a+.945); paku(K,'zirah__kuningan',p+lr(p)*.0032,lr(p),.0050,.0034)
    for s_ in(1,-1): a=np.array([.48,.58])*s_; p=g(a,0*a+.93); paku(K,'zirah__kuningan',p+lr(p)*.0032,lr(p),.0062,.0018)
    def jl(a,b,ke,lb,nm_i,i=i): p=g(a,b); n_=lr(p); K.isi(f'zirah__merah_tua',[Sj.pita(p+ke*lb*.5-n_*.0030,u_(ke+0*p),.0055,lb*.62)]); K.isi('zirah__pita_putih',[Sj.pita(p+ke*lb*1.02-n_*.0024,u_(ke+0*p),.0066,.0026)])
    m=71; c=np.linspace(-.995,.995,m); p0,p1=g(c,0*c+.995),g(c,0*c+.90); ke=u_(p0-p1); jl(c,0*c+.995,ke,.0165,0)
    p0,p1=g(c,0*c-.995),g(c,0*c-.93); ke=u_(u_(p0-p1)+lr(p0)*.25); jl(c,0*c-.995,ke,.0210,1)
Z.tambah_medan(('zirah',))
for sg in(1,-1):      # tali bahu bersisik kuningan, kait berujung lidah di dada
    w_=Z.tali_badan('zirah','merah_tua',[[sg*.108,-.225,-.115],[sg*.112,-.155,-.03],[sg*.110,-.190,.06],[sg*.094,-.300,.13],[sg*.086,-.395,.15]],w=.0165,teb=.0042,n=60); Z.tali_pola('zirah','kuningan',w_,.0158,jarak=.0108,lb=.0068,tg=.0034); p,n_=w_[0][-1],w_[1][-1]; lidah(K,'zirah__kuningan',p+n_*.0022,n_,np.array([0,1.,0]),.026,.0150,.0034); paku(K,'zirah__kuningan',p+n_*.0045+[0,-.004,0],n_,.0070,.0050); q=np.array([p+[sg*.0,-.020,0]+n_*.001,p+[0,-.046,0]-n_*.001]); K.isi('zirah__tali_kulit',[Sj.pita(q,np.repeat([[1.,0,0]],2,0),.0028,.0080)]); paku(K,'zirah__kuningan',q[1]+n_*.0026+[0,.004,0],n_,.0055,.0036)
t=np.linspace(-np.pi,np.pi,97); T2=TabungBadan(np.minimum(Z.B,.2),Z.lo,Z.h,Z.CZ,-.62,-.54,.0012,None,None,halus=(2.,2.)); yy=-.578-.016*np.clip(np.cos(t),0,1)**5; p=np.stack([T2.r(t,yy)*np.sin(t),yy,Z.CZ+T2.r(t,yy)*np.cos(t)],1); sabuk_=p; K.isi('zirah__kulit_putih',[Sj.pita(p,np.repeat([[0,1.,0]],97,0),.0026,.0125)])
gp=T2.r(np.array(0.),np.array(-.594)); c=np.array([0,-.594,Z.CZ+float(gp)+.0042]); K.pipa('zirah__kuningan',c+np.array([[x*.0185,y*.0165,0] for x,y in((-1,-1),(-1,1),(1,1),(1,-1))]),.0026,True,ns=6); K.pipa('zirah__kuningan',c+np.array([[-.0185,0,.0006],[.0185,0,.0020]]),.0018,ns=6)
Z.tambah_medan(('zirah','epolet'))      # tali silang lewat di atas tali bahu bersisik
PG=lambda i,a,b,o=.0075:(lambda p:(p+lr(p)*o)[0])(G[i](np.array([a]),np.array([b])))
K0=Z.K; Z.K=Kaku(); w_=Z.tali_badan('kantong','kulit_putih',[[-.105,-.655,-.15],[-.060,-.628,-.15],PG(1,.28,-.38),PG(1,.60,.30),PG(1,.74,.74),PG(1,.78,.97),[.112,-.134,-.030],PG(0,.77,.97),PG(0,.71,.84),PG(0,.56,.66),PG(0,.33,.46),PG(0,.08,.24),[-.060,-.430,.16],[-.165,-.580,.05],[-.165,-.625,-.06],[-.080,-.645,-.15],[-.030,-.655,-.155]],w=.0230,teb=.0030,off=.0035,n=120); K1=Z.K; Z.K=K0
tc,tn=w_; jl_=np.where(tc[:,1]>-.584)[0]; sl=slice(jl_[0],jl_[-1]+1); d=np.linalg.norm((tc-[.100,-.185,.050])*[1,.8,.8],axis=1); tc=tc+np.outer(np.exp(-(d/.040)**2)*.0048,u_(np.array([0,.62,.78]))); K.isi('kantong__kulit_putih',[Sj.pita(tc[sl],u_(np.cross(np.gradient(tc,axis=0),tn))[sl],.0030,.0230)])      # kedua ujungnya masuk ke balik sabuk kirasa; di dekat bahu kiri talinya sedikit terangkat karena melintas di atas tali bersisik
U=np.minimum(getattr(Z,'BT',Z.B),.2); yk=-.668; zb=float(radius(U,Z.lo,Z.h,np.array([[-.045,yk,Z.CZ]]),np.array([[0,0,-1.]]),.34)[0]); q=Kaku(); q.loft('kantong__bot_hitam',np.linspace(-.050,.050,7),0.,np.interp(np.linspace(0,1,7),[0,.5,1],[.078,.083,.085]),.017,nj=24,pang=6.); R_=np.diag([-1.,1,-1]); c=np.array([-.045,yk,Z.CZ-zb-.026]); [K.tambah(n,(np.asarray(m[0])@R_+c,np.asarray(m[1])@R_)+tuple(m[2:])) for n,m in q.hasil().items()]
for sg in(1,-1): x=c[0]+sg*.074; r_=sabuk_[sabuk_[:,2]<Z.CZ]; a=r_[np.argmin(np.abs(r_[:,0]-x))]; K.isi('kantong__kulit_putih',[Sj.pita(halus_garis([[x,-.574,a[2]-.0032],[x,-.592,a[2]-.0045],c+[sg*.074,.064,.007],c+[sg*.074,.046,.003]],6),np.repeat([[1.,0,0]],len(halus_garis([[x,-.574,a[2]-.0032],[x,-.592,a[2]-.0045],c+[sg*.074,.064,.007],c+[sg*.074,.046,.003]],6)),0),.0026,.0110)])      # dua tali kecil dari sabuk ke kantong
Z.sarung_tangan('sarungtangan','kulit_putih',tebal=.0024,lengan=.048); Z.pelindung_lengan('sarungtangan','kulit_putih',x0=.095,sudut=150,penuh=True,tali=None,teb=.0026,tepi=.0016,lebih=.0040,relief=lambda a,x:.020*np.clip((.215-x)/.13,0,1)**1.4)
# helm: batok baja, balutan bulu hitam, pet depan dan belakang bertepi kuningan, jengger kuningan, ekor bulu kuda
H=Helm(Z,AX=.1030,AF=.1200,AB=.1220,Yb=.020,Yt=.182,profil=[(0,1),(.25,.985),(.50,.925),(.70,.79),(.86,.58),(.95,.35),(1,.004)]); E='kuningan'
H.kubah('baja_kilap',gulung=0,nu=81,nv=21); H.pinggiran('bot_hitam',lebar=lambda t:.046*np.clip(np.cos(t*90/74),0,1)**.55+.001,turun=lambda t,v:.55*v,t0=-72,t1=72,gulung=.0030,jns_gulung=E,nm='pet'); H.pinggiran('bot_hitam',lebar=lambda t:.040*np.clip(-np.cos((np.mod(t,2*np.pi)-np.pi)*90/70+np.pi),0,1)**.55+.001,turun=lambda t,v:1.0*v,t0=112,t1=248,gulung=.0026,jns_gulung=E,nm='pet_belakang',urut=41)
q=H.tahap('balut',20,[0,.05,.03]); H.putar(f'{q}__bulu_hitam',lambda a,b,o:H(a,.02+.35*b,.0016+.0095*np.sin(np.pi*np.clip(b,0,1))**.55+.0012*np.sin(a*37+b*9)*np.sin(np.pi*b)+o),np.linspace(-np.pi,np.pi,121),np.linspace(0,1,13),.0010); rg=np.random.default_rng(8)
for i in range(640): a=rg.uniform(-np.pi,np.pi); f=rg.uniform(.05,.35); d=np.array([rg.normal(0,.030),-rg.uniform(.02,.07)]); s=np.linspace(0,1,3); K.pipa(f'{q}__bulu_hitam',H(a+d[0]*s,np.clip(f+d[1]*s,.0,1),.0085*np.sin(np.pi*np.clip((f+d[1]*s-.02)/.35,0,1))**.55+.0016+.0032*np.sin(np.pi*s*.6)),np.array([.0013,.0013,.0002]),ns=3)
t_,f_=H.garis_puncak(0.,f0=.36,n=61); PB=H(t_,f_,0.); PB=PB[:int(len(PB)*.985)]; L_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(PB,axis=0),axis=1))]; e=np.linspace(0,1,61); PB=np.stack([np.interp(e*L_[-1],L_,PB[:,k]) for k in range(3)],1); tg=np.interp(e,[0,.06,.18,.34,.55,.80,1],[.030,.058,.082,.078,.060,.036,.014]); tg=N.gaussian_filter1d(tg,2,mode='nearest'); nr=u_(np.stack([0*e,np.interp(e,[0,.2,.5,1],[.62,.96,1.,.55]),np.interp(e,[0,.2,.5,1],[.90,.42,.02,-.62])],1)); nr=u_(N.gaussian_filter1d(nr,4,axis=0,mode='nearest')); D_=PB+nr*tg[:,None]; q=H.tahap('jengger',9,[0,.14,0])
def FJ(a,b): a,b=bc_(a,b); g=lambda X:np.stack([np.interp((a+1)/2,e,X[:,i]) for i in range(3)],-1); w=(b+1)/2; return g(PB-nr*.002)*(1-w[...,None])+g(D_)*w[...,None]
for sg in(1,-1):
    K.lembar(f'{q}__{E}',lambda a,b,sg=sg:FJ(a,b)+(lambda a,b:np.stack([sg*(.0165-.0085*np.clip((b+1)/2,0,1)**.7+.0016*np.abs(np.sin((a+1)*26+b*2.2))*np.clip(1-b**2,0,1)),0*a,0*a],-1))(*bc_(a,b)),np.linspace(-1,1,97),np.linspace(-1,1,9),0.,.0012,lambda Q,sg=sg:0*Q+[sg,0,0]); x=np.linspace(-1,1,61)
    [K.pipa(f'{q}__{E}',FJ(x,0*x+b)+[sg*o,0,0],r,ns=6) for b,o,r in((-.94,.0172,.0026),(.97,.0082,.0022))]
K.isi(f'{q}__{E}',[Sj.pita(D_,np.repeat([[1.,0,0]],61,0),.0020,.0085)]); m0=D_[3]*.45+PB[3]*.55+[0,0,.004]      # wajah Medusa di ujung depan jengger, disederhanakan
K.lembar(f'{q}__{E}',lambda u,v:(lambda u,v:m0+np.stack([u*.0165*(1-.25*v**2),v*.036-.003,.0085*np.sqrt(np.clip(1-u**2*.9,0,1))],-1))(*bc_(u,v)),np.linspace(-1,1,13),np.linspace(-1,1,9),0.,.0012,lambda Q:0*Q+[0,0,1.]); K.bola(f'{q}__{E}',m0+[0,.006,.010],.0125,(.85,1.1,.55),2); K.bola(f'{q}__{E}',m0+[0,.002,.0165],.0030,(.8,1.6,1),1); [K.bola(f'{q}__{E}',m0+[sg*.0048,.008,.0158],.0019,(1.3,.8,.7),1) for sg in(1,-1)]; [K.pipa(f'{q}__{E}',m0+np.array([[.0085*np.cos(a),.008+.011*np.sin(a),.011],[.0135*np.cos(a+.3),.008+.017*np.sin(a+.3),.012],[.0150*np.cos(a),.008+.021*np.sin(a),.009]]),np.array([.0024,.0020,.0010]),ns=5) for a in np.linspace(-.4,np.pi+.4,9)]
q=H.tahap('jambul',7,[0,.20,0]); p0=D_[1]+nr[1]*.001; bubut(K,f'{q}__{E}',[0,.004,.012,.018,.021],[.0060,.0100,.0105,.0075,.0060],16,T=p0+[0,-.004,0]); ax=u_(np.array([0,1.,.30]))      # sikat kecil (houpette) di ujung depan
for i in range(170): a,r_=rg.uniform(0,2*np.pi),rg.uniform(0,1)**.5; d=u_(ax+np.array([np.cos(a),0,np.sin(a)])*r_*.20); b=p0+[0,.014,0]+np.array([np.cos(a),0,np.sin(a)])*r_*.0050; K.pipa(f'{q}__jambul',np.array([b,b+d*.030,b+d*rg.uniform(.050,.058)]),[.0015,.0014,.0006],ns=4)
q=H.tahap('ekor',6,[0,.16,-.08]); nb_=61      # ekor bulu kuda keluar dari sepanjang punggung jengger, lalu jatuh ke punggung
UB=np.minimum(Z.B,.2); Zb=lambda p:sampel(UB,Z.lo,Z.h,p); gr=Kulit(UB,Z.lo,Z.h)
for i in range(405):
    s0=rg.uniform(.60,1.0); j=s0*60; b=np.array([np.interp(j,np.arange(61),D_[:,k]) for k in range(3)])+[rg.uniform(-.0070,.0070),.0005,0]; s=np.linspace(0,1,12); Lh=rg.uniform(.44,.52)+(1-s0)*.16; x1=b[0]*4.6*rg.uniform(.6,1.)+rg.normal(0,.006); x1=np.clip(x1,-.029,.029); zb=H(np.pi,.0)[2]-.044-rg.uniform(0,.030); z=b[2]+(zb-b[2])*(1-np.exp(-s*5.2)); y=b[1]+.010*np.sin(np.clip(s*6,0,1)*np.pi)-Lh*np.clip(s-.04,0,1)**1.12; p=np.stack([b[0]+(x1-b[0])*ss(s*1.8),y,z],1); k=H(np.pi,np.clip((y-H.Yb)/(H.Yt-H.Yb),0,1)**1.0)[:,2]-.010; p[:,2]=np.where((y>H.Yb-.05)&(s>.10),np.minimum(p[:,2],np.where(y>H.Yb,k,zb+.004)),p[:,2])
    for _ in range(5): dd=Zb(p); p=p+gr.n(p)*np.clip(.006+.012*(i%7)/7-dd,0,.03)[:,None]*(y<-.10)[:,None]
    p=N.gaussian_filter1d(p,.9,axis=0,mode='nearest'); K.pipa(f'{q}__jambul',p,np.interp(s,[0,.15,.8,1],[.0020,.0029,.0025,.0008]),ns=3)
tali_dagu_sisik(H,'tali_kulit',E)
q=H.tahap('roset',16,[0,.02,.10])
for sg in(1,-1): c=H(sg*np.pi/2,.05,.0125); n_=np.array([sg*1.,0,0]); bubut(K,f'{q}__{E}',[0,.0012,.0030,.0042,.0060],[.0190,.0185,.0120,.0060,.0004],26,R=np.stack([[0,1.,0],n_,np.cross([0,1.,0],n_)],1),T=c-n_*.003)
c=H(W(84),.20,.010); K.pipa(f'{q}__{E}',np.array([c,c+[.004,.045,0]]),np.array([.0048,.0055]),ns=10)      # tabung bulu hias di sisi kiri, kosong di medan perang
# pedang pola An XIII: bilah lurus 97 cm beralur dua, pelindung kuningan bercabang tiga
LB=.97; lb=[(0,.0178),(.5,.0165),(.93,.0135),(.985,.0060),(1,.0005)]
KP=Kaku(); g=sarung_pedang(KP,LB*.97,lb,kulit='besi',logam='besi_tempa',gelang=(.08,.34),nm='sarung',gelang_h=.008); Z.gantung(KP,g,sisi=1,pit=(58,64,70),tali='kulit_putih')
T=Kaku(); bilah_pedang(T,'pedang__baja',LB,lb,YB=.059,jenis='alur',tb=.0038); gagang_pedang(T,'pedang__gagang',GP=.056,w=.0138,t=.0105); q=np.linspace(0,1,150); T.pipa('pedang__kawat',np.stack([.0146*np.cos(q*2*np.pi*10),-.050+.100*q,.0112*np.sin(q*2*np.pi*10)],1),.0008,ns=4)
bonggol(T,'pedang__kuningan',-.056,'kacang',r=.0200,t=.0150); palang_pedang(T,'pedang__kuningan',.058,L=.034,h=.0050,t=.0220,L2=.040); e=np.linspace(0,1,25)
T.pipa('pedang__kuningan',np.stack([.012+.052*np.sin(np.pi*np.clip(e*1.04,0,1))**.55,-.068+.128*e,0*e],1),.0038,ns=8)
for o_,w0,h0 in((.018,.050,.020),(.034,.042,.004),(.046,.030,-.014)): x=np.sin(np.pi*e)**.7; T.pipa('pedang__kuningan',np.stack([.012+w0*x,(-.066+(.060+.066)*e)+h0*np.sin(np.pi*e)*.6,o_*np.sin(np.pi*e**.75)],1),.0031,ns=7)
Z.ikut=dict(kerah='kolet')
Z.selesai(['celana','bot','kolet','epolet','sabuk','zirah','kantong','sarungtangan','helm','sarung','pedang'],'helm',kanan=dict(K=T,grup='pedang',nama='palash',r=.0140,titik=(-.36,-.60,.25),poros=(-.20,1.,.42),mata=(0,-.4,1.)))
