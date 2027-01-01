# Pemimpin Musgu sekitar 1852 menurut pelat "Musgu Chief" dan teks Barth (1857), dengan zirah kulit Musgum gambar MacLeod (1912)
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/africa/kit.py').read(),'africa/kit.py','exec'))
Z=Zirah('musgu'); K=Z.K
Z.bahan('tali_kulit','besi','kayu',celemek='kulit #6e4527',cawat='katun #b59c72',kerbau='kulit #b0885a',bulu='rambut #5b4630',jahitan='kulit #4d2f1c',tanduk='polos #2b211b',cincin='polos #8a7350',manik='polos #2a1f1a',anyam='linen #b7975f',anyam_gelap='linen #6d4c2c',bulu_terang='polos #ddd5c2',bulu_gelap='polos #3a3029',kayu_tombak='kayu #7a5632',besi_lempar='besi_gelap #5d5a57',rambut_kepala='polos #17110e')
Z.kain_lilit('celemek','cawat',atas=-.585,hem=-.840,kibar=.006,lipat=.002,tebal=.0062,longgar=.0016)
for t0,lb,y1 in((0,.135,-.945),(180,.150,-.955)): Z.celemek('celemek','celemek',y0=-.590,y1=y1,t0=t0,lebar=lambda v,lb=lb:lb*(.92+.20*v),tebal=.0040,ruang=.0035,lipat=.007,nl=4,bawah=lambda a:-.012*np.cos(a*2.2)+.006*np.sin(a*9),nu=45)
Z.sabuk('celemek','tali_kulit',y=-.588,w=.0090,tebal=.0036,ujung=0)
# zirah: satu lembar kulit kerbau kaku, bulu di dalam, bertumpuk di depan; pinggirnya dijahit tali kulit
Z.baju('zirah','kerbau',hem=-.735,lengan=0.,tebal=.0090,jarak=.0020,longgar=.020,kibar=.020,lipat=.001,nl=3,leher=-.150,dekolte=.075,kerut=.0006,buka='silang',tepi='jahitan',tepi_w=.0060,tepi_di=('leher','hem','buka','lengan'),n=22000)
U=np.minimum(Z.B,.2); t=np.linspace(0,2*np.pi,101)[:-1]; d=np.stack([np.sin(t),0*t,np.cos(t)],1); r=radius(U,Z.lo,Z.h,np.stack([0*t,0*t-.728,0*t+Z.CZ],1),d,.42); Z.umbai_badan('zirah','bulu',np.stack([0*t,0*t-.731,0*t+Z.CZ],1)+d*(r-.004)[:,None],.034,r=.0016,naik=.003,m=5)
for i,(a,y) in enumerate([(a,y) for a in np.linspace(-150,150,70) for y in(0,)]):      # bulu pendek di garis leher
    q=W(a); dd=np.array([np.sin(q),0,np.cos(q)]); y0=-.168-.055*np.clip(np.cos(q),0,1); rr=float(radius(U,Z.lo,Z.h,np.array([[0,y0,Z.CZ]]),dd[None],.3)[0]); p=np.array([0,y0,Z.CZ])+dd*(rr-.002); K.pipa('zirah__bulu',np.array([p,p+dd*.008+[0,-.006,0],p+dd*.011+[0,-.022,0]]),np.array([.0016,.0015,.0004]),ns=3)
# lidah kulit tegak di belakang leher
pb=Z.bahu_atas(np.array([0.]),np.array([-.085]),.0)[0]; zl=-.128; lb=lambda v:.118*np.interp(v,[0,.25,.60,.85,1],[1.,1.04,1.02,.84,.50]); FL=lambda a,v:(lambda a,v:np.stack([a*lb(v),-.196+.178*v,zl-.014*v+.055*a**2],-1))(*np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float))); K.lembar('zirah__kerbau',FL,np.linspace(-1,1,31),np.linspace(0,1,21),-.0035,.0070,lambda Q:0*Q-[0,0,1.])
kl=np.concatenate([FL(0*(e:=np.linspace(.05,1,18))-1,e),FL(np.linspace(-1,1,21),1.)[1:-1],FL(0*e+1,e[::-1])]); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(kl,axis=0),axis=1))]; q=np.arange(0,L[-1],.0135); c=np.stack([np.interp(q,L,kl[:,j]) for j in range(3)],1); [K.bola('zirah__jahitan',v,.0072,(.80,.80,1.0),1) for v in c]
for s in(1,-1): cX,nX=Z.tali_sudut('zirah','tali_kulit',[(s*37,-.222),(s*13,-.318),(-s*13,-.422),(-s*37,-.518)],w=.0075,teb=.0030,off=.0012); [K.bola('zirah__tali_kulit',cX[j]+nX[j]*.0015,.0062,(1,1,.8),1) for j in(0,-1)]
Z.sabuk('zirah','tali_kulit',y=-.545,w=.0062,tebal=.0036,ujung=0); R_=float(radius(U,Z.lo,Z.h,np.array([[0,-.545,Z.CZ]]),np.array([[np.sin(W(-62)),0,np.cos(W(-62))]]),.4)[0])+.008; p=np.array([R_*np.sin(W(-62)),-.545,Z.CZ+R_*np.cos(W(-62))]); K.bola('zirah__tali_kulit',p,.0085,(1,1,1),2); [K.pipa('zirah__tali_kulit',np.array([p,p+[-.008*k,-.045,.004],p+[-.014*k,-.110,.002]]),.0026,ns=6) for k in(.5,1.6)]
# kalung rapat dan terompet tanduk di dada
Z.kalung_manik('tanduk','manik',y=-.126,r=.0046,turun=.010,n=2)
c,N_=Z.tali_sudut('tanduk','tali_kulit',[(-19,-.405),(-12,-.452),(0,-.470),(12,-.452),(19,-.400)],w=.0020,teb=.0010,off=.0004); e=np.linspace(0,1,len(c)); rt=np.interp(e,[0,.08,.5,.9,1],[.0052,.0060,.0118,.0190,.0200]); hc=c+N_*(rt+.0010)[:,None]; K.pipa('tanduk__tanduk',hc,rt,ns=14); j=len(c)-2; tg=u_(hc[-1]-hc[-5]); a1=u_(np.cross(tg,[.1,.2,1.])); a2=np.cross(tg,a1); th=np.linspace(0,2*np.pi,25)[:-1]; [K.pipa('tanduk__cincin',hc[-1-k]+rt[-1-k]*1.02*(np.cos(th)[:,None]*a1+np.sin(th)[:,None]*a2),.0024,True,ns=7) for k in(0,5)]; K.pipa('tanduk__tanduk',np.array([hc[0],hc[0]+(hc[0]-hc[4])*.6]),np.array([.0052,.0038]),ns=10)
for s,jj in((-1,4),(1,-9)):      # tali leher sampai ke tanduk, diikat melingkar di kedua ujungnya
    q0=hc[jj]; aj=float(np.degrees(np.arctan2(q0[0],q0[2]-Z.CZ))); cT,_=Z.tali_sudut('tanduk','tali_kulit',[(s*52,-.150),(s*30,-.250),(aj,q0[1]+.045)],w=.0050,teb=.0030,off=.0034); tg=u_(hc[jj+1]-hc[jj-1]); K.pipa('tanduk__tali_kulit',np.array([cT[-3],cT[-1],(cT[-1]+q0)/2+N_[jj]*rt[jj]*.6,q0+N_[jj]*(rt[jj]+.0006)]),.0024,ns=6); a1=N_[jj]; a2=np.cross(tg,a1); tz=np.linspace(0,2*np.pi,21)[:-1]; K.pipa('tanduk__tali_kulit',q0+(rt[jj]+.0008)*(np.cos(tz)[:,None]*a1+np.sin(tz)[:,None]*a2),.0022,True,ns=6)
# rambut pendek dan topi anyaman dua tingkat dengan mahkota bulu
Z.rambut_keriting(tebal=.0060,tinggi=.000,ikal=.0016,n=9000)
H=Helm(Z,AX=.0965,AF=.1100,AB=.1160,Yb=.040,Yt=.178,pang=2.05,profil=[(0,1.30),(.05,1.22),(.12,1.06),(.18,1.0),(.46,.985),(.50,1.05),(.55,1.06),(.60,.99),(.90,1.02),(.95,1.08),(1.0,1.0)],relief=lambda t,f:.0017*np.sin(f*58)+.0011*np.sin(t*60+f*14)); H.kubah('anyam',teb=.0036,nu=181,nv=61,nm='topi',gulung=.0022,lapis='anyam'); q=H.tahap('topi',4,(0,.12,0))
for f in(.30,.66): K.pipa('kabuto_topi__anyam_gelap',H(np.linspace(0,2*np.pi,91)[:-1],f,.0015),.0030,True,ns=6)
yT=float(H(0.,.98)[1]); K.lembar('kabuto_topi__anyam',lambda a,v:(lambda a,v:np.stack([.0955*np.asarray(v)*np.sin(a),0*a*v+yT-.010,H.CZ+.108*np.asarray(v)*np.cos(a)],-1))(*np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float))),np.linspace(0,2*np.pi,49),np.linspace(.01,1,4),0.,.0030,lambda Q:0*Q+[0,1.,0])
rg=np.random.default_rng(8); D_=[]
for lp,(f,cd) in enumerate(((.97,.20),(.95,.10))):
    for i in range(30): t=(i+.5*lp)*12+rg.normal(0,2); D_.append((t,f,.215*rg.uniform(.82,1.06),.0105,cd+rg.uniform(-.04,.06),cd+.14+rg.uniform(-.05,.08),'bulu_gelap' if rg.random()<.30 else 'bulu_terang'))
_bulu_hias(H,'bulu_terang',D_,nm='bulu',urut=7,o=-.010,n=9,na=3)
T=Kaku(); tombak_lengkap(T,-1.112,.900,.45,.0135,'tombak',bentuk=((0,.12,.20,.46,.80,1),(.0110,.0110,.0250,.0490,.0260,.0006)),besi='besi',kayu='kayu_tombak'); y=np.arange(-1.06,.84,.030); [T.loft('tombak__kayu_tombak',[v-.004,v-.0025,v+.0025,v+.004],0.,[.0130,.0146,.0146,.0130],[.0130,.0146,.0146,.0130],nj=12) for v in y if abs(v)>.07]
# dua besi lempar goliyo di tangan kiri: batang tipis, kait besar melengkung, dan duri samping
B=Kaku()
def goliyo(dx,pt,sk=1.):
    c,s_=np.cos(W(pt)),np.sin(W(pt)); ke=lambda Q:np.stack([(Q[:,0]*c-Q[:,1]*s_)*sk,(Q[:,0]*s_+Q[:,1]*c)*sk,Q[:,2]+dx],1); e=np.linspace(0,1,26); B.pipa('besi_lempar__besi_lempar',ke(np.array([[0,-.150,0],[0,.05,0],[0,.150,0]])),.0055,ns=8); th=np.interp(e,[0,1],[np.pi,np.pi-4.0]); cx=np.stack([.072+.072*np.cos(th),.150+.085*np.sin(th)],1); tgx=u_(np.gradient(cx,axis=0)); nn=np.stack([-tgx[:,1],tgx[:,0]],1); w=.0125*np.interp(e,[0,.25,.7,1],[.45,1.,1.05,.03]); keping(B,'besi_lempar__besi_lempar',[tuple(v) for v in np.vstack([cx+nn*w[:,None],(cx-nn*w[:,None])[::-1]])],-.0020,.0020,ke,.0014)
    for y0,L_,sg in((.060,.085,-1),(.115,.070,-1),(.085,.060,1)): keping(B,'besi_lempar__besi_lempar',[(0,y0-.010),(sg*L_*.55,y0+.012),(sg*L_,y0+.050),(sg*L_*.45,y0+.032),(0,y0+.014)][::sg],-.0018,.0018,ke,.0010)
    keping(B,'besi_lempar__besi_lempar',[(-.014,-.150),(.014,-.150),(.010,-.185),(0,-.215),(-.010,-.185)],-.0018,.0018,ke,.0010); B.pipa('besi_lempar__tali_kulit',ke(np.stack([.0068*np.cos(np.linspace(0,60,150)),np.linspace(-.060,.050,150),.0068*np.sin(np.linspace(0,60,150))],1)),.0015,ns=4)
goliyo(.0085,5); goliyo(-.0085,-7,.96)
Z.ikut=dict(rambut='helm')
Z.selesai(['celemek','zirah','tanduk','helm','tombak','besi_lempar'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0135,titik=(-.41,-.52,.215),lantai=-1.116),kiri=dict(K=B,grup='besi_lempar',nama='besi_lempar',r=.0150,titik=(.36,-.56,.24),poros=(.10,1,.25)))
