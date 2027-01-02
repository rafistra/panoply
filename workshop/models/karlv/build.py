# Karl V di Mühlberg 1547: zirah kavaleri ringan Desiderius Helmschmid 1544, seperti lukisan Tiziano 1548. Baja terang, pita emas, selempang dan jambul merah
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/europe/plate.py').read(),'europe/plate.py','exec'))
Z=Zirah('karlv'); K=Z.K
def tekstur_karl(Z,nm='pitaemas',lebar=.17,tinggi=512):
    """satu ubin: pelat baja polos, satu pita emas di tengah yang diapit deretan lengkung runcing (festoon)"""
    W_,H_=512,256; E_=Etsa(W_,H_); g=Etsa(W_,H_); f=Etsa(W_,H_); c=W_/2; b=lebar*W_/2; E_.poli([(c-b,-4),(c+b,-4),(c+b,H_+4),(c-b,H_+4)])
    for sg in(1,-1):
        g.garis([(c+sg*(b-6),-4),(c+sg*(b-6),H_+4)],2.5); q=_kurva([(c+sg*b,0),(c+sg*(b+20),H_*.10),(c+sg*(b+30),H_*.34),(c+sg*(b+52),H_*.50)],30); r=q*[1,-1]+[0,H_]; p=np.concatenate([q,r[::-1]]); f.garis(p,7.); E_.garis(p,3.); [E_.bulat(c+sg*(b+14),H_*.5,7)]
        t=np.linspace(0,1,120); g.garis(np.stack([c+sg*.62*b*np.sin(2*np.pi*t),t*H_],1),4); [g.garis(np.stack([c+sg*b*.34*(1+0*a)+sg*9*np.cos(a),H_*y+9*np.sin(a)],1),2.5) for y in(.25,.75) for a in[np.linspace(0,5.2,20)]]
    e,gl,fs=E_.hasil(),g.hasil(),f.hasil(); return jadi_etsa(Z,nm,e,dasar='#c0c3c8',emas_w='#c8a14c',garis_gelap=np.clip(gl*e+.45*fs*(1-e),0,1),kasar=(.26,.34),timbul_=.9,bintik=.06)
Z.bahan('baja','kuningan','rantai','besi_tempa','linen','linen_putih','kulit_sabuk','tali_kulit','sol','gagang','kulit_sarung','kayu_tombak','sarung_kulit','emas',hose='wol_halus #2a2524',wams='wol_halus #3a2b28',sepatu='kulit #221b18',merah='sutra #9c2f3a',bulu_merah='beludru #a3202b',pita_merah='pita #a8323a',pitaemas=tekstur_karl(Z),pilin=tekstur_tali(Z,warna='#c49c48'),rambut_kepala='polos #4d3a30')
AL='pitaemas'; PL='pilin'; EM='emas'
Z.celana('celana','hose',bawah=-1.555,prof=((-.72,.004),(-.95,.003),(-1.10,.0025),(-1.20,.0015),(-1.56,.0010)),lipat=.0012)
Z.sepatu('sepatu','sepatu',tinggi=.050,lancip=.0)
Z.baju('wams','wams',n=9000,hem=-.660,lengan=ALL-.030,lengan_prof=[(0,.003),(.20,.002),(ALL,.000)],tebal=.0054,longgar=.003,kibar=.014,lipat=.004,leher=-.120,ikat=-.580)
Z.gorget('wams','linen_putih',y0=-.122,y1=-.172,sisi=178,ruang=.0025,teb=.0018,kerah=.002)
Z.baju('rantai','rantai',hem=-.662,lengan=ALL-.040,lengan_prof=[(0,.002),(.20,.002),(.30,.0025),(ALL,.0015)],tebal=.0054,longgar=.002,kibar=.024,lipat=.003,leher=-.150,ikat=-.590,n=13500)
with ukuran_uv(Z,5,1.): Z.gorget('dada',AL,y0=-.152,y1=-.262,sisi=178,ruang=.004,kerah=.006,tepi=EM)
Z.tambah_medan(('dada__',))
with ukuran_uv(Z,2.6,-5.): Z.zirah_dada('dada',AL,y0=-.578,y_leher=-.224,y_ketiak=-.385,ruang=.007,teb=.0020,relief=lambda t,y:.030*np.clip(np.cos(t),0,1)*np.exp(-((y+.45)/.12)**2)+.008*np.clip(np.cos(t),0,1)**18+.008*np.clip(-np.cos(t),0,1)*np.exp(-((y+.33)/.10)**2),kembang=.005,tepi=.0046,jns_tepi=PL,bawah=lambda t:-.020*np.clip(np.cos(t),0,1)**6,nu=61,nv=37)
Z.tambah_medan(('dada__',))
F=tabung_rok(Z,-.572,-.900,ruang=.005,kembang=.10)
for a,b in((-88,88),(92,268)): bilah_rok(Z,'rok',AL,F,-.576,-.680,3,a,b,uv=(2.6,1.6),rim=EM,rr=.0012,paku_=EM,sisi=(1,),nu=61)
def tb(y): return 78-10*np.clip((-.68-y)/.2,0,1)
bilah_rok(Z,'rok',AL,F,-.672,-.895,7,lambda y:5+14*np.clip((-.70-y)/.12,0,1)**.8,tb,uv=(1,3.4),rim=EM,rr=.0011,rim_tepi=PL,rr_tepi=.0028,paku_=EM,lebih=.003,bawah=lambda u:-.018*(1-u**2)+.004)
Z.tambah_medan(('rok__',))
gelang(Z,'lengan',AL,.110,.215,3,uv=(3,1.8),rim=EM,paku_=EM)
siku(Z,'lengan',AL,rim=PL,rr=.0022,uv=(4,1.),paku_=EM,sayap=46,kipas=False,lekuk=0.)
Z.tambah_medan(('lengan__',),badan=False)
kubah_bahu(Z,'bahu',AL,sisi=(1,-1),uv=(3,3.5),rim=PL,rr=.0028,lame=5,rim_lame=EM,paku_=EM,sayap_d=-72,sayap_b=-66,gd=60.,luar_=138.)
sarung_pelat(Z,'sarungtangan',AL,gaya='jari',uv=(1,1.5),uv_manset=(3,1.6),rim=PL,rr=.0022,bahan_jari='baja',runcing=.12,manset=.085,kembang=.018,paku_=EM)
# kalung Bulu Domba Emas dengan pita merah
t=np.linspace(0,2*np.pi,97)
a=np.linspace(-np.pi*.60,np.pi*.60,71); Fd=Z.muka_badan(1); x=.060*np.sin(a*.83); y=np.interp(np.abs(a),[0,.5,1.1,1.9],[-.318,-.285,-.232,-.180]); p=Fd(x,y,0*x+.0030); p=N.gaussian_filter1d(p,2.,axis=0,mode='nearest'); K.isi('kalung__pita_merah',[Sj.pita(p,np.repeat([[0,1.,0]],len(p),0)*.6+np.stack([-np.sign(x)*.8,0*x,0*x],1),.0018,.0045)])
c=Fd(np.array([0.]),np.array([-.322]),np.array([.0055]))[0]
K.pipa('kalung__emas',c+np.stack([.0045*np.cos(t[::8]),.006+.0045*np.sin(t[::8]),0*t[::8]],1)[:-1],.0013,True,ns=6)
bd=np.array([[-.013,-.006,0],[-.005,-.001,.003],[.005,-.001,.003],[.013,-.005,0]])+c; K.pipa('kalung__emas',bd,np.array([.0042,.0062,.0062,.0040]),ns=8)      # domba kecil yang tergantung di tengah
for xx in(-.011,-.007,.007,.011): K.pipa('kalung__emas',c+np.array([[xx,-.004,0],[xx*1.15,-.019,0]]),.0017,ns=5)
K.bola('kalung__emas',c+[.015,-.009,0],.0042,(1,1.2,1),1); K.bola('kalung__emas',c+[-.015,-.008,0],.0034,(1,1.3,1),1)
Z.tambah_medan(('bahu__','dada__','rok__'),badan=True)
# selempang merah dari bahu kiri ke pinggul kanan
for k,o_ in((-1,.0016),(1,.0016),(0,.0040)): Z.tali_penuh('selempang','merah',(.118+.019*k,-.24,-.035),(-.185+.002*k,-.625+.026*k,.02),(-.150,-.60+.026*k,-.11),w=.0165,teb=.0026,off=o_,kendur=.010)      # tiga lipatan kain
sm_=Z.keliling_badan(-.90,-.50)(W(np.array([-97.])),np.array([-.640]),np.array([.012]))[0]; K.bola('selempang__merah',sm_,.026,(.75,1,1.1),2)      # simpul di pinggul kanan dengan dua ujung kain
for dz,L_ in((.030,.19),(-.022,.23)): a=np.linspace(0,1,17); ys=sm_[1]-.010-L_*a; p=Z.keliling_badan(-.92,-.50)(np.arctan2(0*a+sm_[0],sm_[2]-Z.CZ+dz*a**.5),ys,0*a+.010+.004*np.sin(a*9)); K.isi('selempang__merah',[Sj.pita(p,np.repeat([[0,0,1.]],17,0)+np.stack([.35*np.sin(a*7),0*a,0*a],1),.0022,.010+.016*a)])
# burgonet: tempurung dengan rusuk emas, pelindung dahi, pipi, dan tengkuk; kain merah di tepinya, jambul merah di belakang
Z.rambut(janggut=True); Z.ikut=dict(janggut='helm')
rg=[(-.108,.078,-.158,-.130,.094,.10,0),(-.090,.088,-.132,-.114,.086,.10,0),(-.050,.098,-.090,-.107,.087,.10,0),(.010,.108,-.040,-.110,.096,.10,0),(.036,.121,.000,-.117,.1035,.10,0),(.060,.119,.045,-.121,.1045,.12,0)]
H=HelmPelat(Z,rg+ring_tempurung(.060,.119,.045,-.121,.1045,.158,.000,m0=.12)); H.lapisan(H.fy(.050))
uvs=lambda p:np.stack([.5+np.degrees(np.arcsin(np.clip(p[...,0]/.108,-1,1)))/62,(np.arctan2(-p[...,2],np.maximum(p[...,1],0)+.02)*.13-np.minimum(p[...,1],0))/.060],-1)
fb=H.fy(.054); H.tempurung(AL,fb,.0,uv=uvs,sisi_=86.,o=.0006)
e=np.linspace(W(95),W(265),41); pipa_uv(K,H.tahap('tempurung',10,(0,.02,-.16))+'__'+PL,H(e,0*e+.002,.0014),.0026)
H.sirip(EM,lambda a:.011*np.sin(np.pi*np.clip(.05+.90*a,0,1))**.5,H.fy(.085),H.fy(-.060,True),w=(.0095,.0060,.0040),urut=10,geser=(0,.02,-.16),nm='tempurung',rim=PL,rr=.0026)
# pelindung dahi yang menonjol
q=H.tahap('dahi',20,(0,.03,.14)); TD=70
def dahi(u,v,o=0.):
    u,v,o=np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float),np.asarray(o,float)); t=W(TD)*u; p=H(t,0*t+fb,.0024); n=H.n(t,0*t+fb)*[1,0,1]; n=u_(n*[.55,1,1]); L_=.050*np.clip(1-np.abs(u)**2.6,.03,1)**.8; return p+n*(v*L_)[...,None]+np.stack([0*v,-.012*v-.010*v**2*np.abs(u)+.004*np.exp(-(u/.10)**2)*v+o,0*v],-1)
pelat(K,q,AL,dahi,np.linspace(-1,1,41),np.linspace(0,1,9),.0016,lambda Q:0*Q+[0,1.,0],uv=(3,1),rim=PL,rr=.0024,sisi='bcd')
# pipi
for sg in(1,-1): H.lempeng('pipi',AL,26,lambda u:H.fy(-.100)+.02*u*sg*0,lambda u:H.fy(.050),o=.0030,urut=30,nu=23,nv=17,tengah=sg*76,uv=(1,2),rim=PL,rr=.0020,geser=(0,-.06,.08))
H.titik('pipi',lambda t,f,e=0.:H(t,f,.0046+e),[72,78,84,75,81],[H.fy(-.030)]*3+[H.fy(-.040)]*2,r=.0022)
H.titik('pipi',lambda t,f,e=0.:H(t,f,.0046+e),[62,76,90],[H.fy(.040)]*3,r=.0045,h=.0030,bahan=EM)
# kain merah berkerut di tepi helm
q=H.tahap('kain',40,(0,.02,.12)); a=np.linspace(0,1,121); tq=np.interp(a,[0,.27,.33,.67,.73,1],[-52,-50,-46,46,50,52]); fq=np.interp(a,[0,.27,.33,.67,.73,1],[H.fy(-.085),H.fy(.020),H.fy(.046),H.fy(.046),H.fy(.020),H.fy(-.085)]); tq,fq=[N.gaussian_filter1d(x,3,mode='nearest') for x in(tq,fq)]; p=H(W(tq),fq,.0030); K.pipa(f'{q}__pita_merah',p,.0064+.0006*np.sin(a*2*np.pi*17)+.0005*np.sin(a*2*np.pi*29+1),ns=9)
for sg in(1,-1): K.bola(f'{q}__pita_merah',H(np.array(W(sg*104.)),np.array(H.fy(-.020)),.008),.0130,(.6,1,1),2)
# jambul bulu merah
q=H.tahap('jambul',50,(0,.10,-.10)); t0=np.array(W(180.)); f0=np.array(H.fy(.035,True)); c=H(t0,f0,.0025); n=H.n(t0,f0); K.pipa(f'{q}__emas',np.stack([c-n*.002,c+n*.010,c+n*.026+[0,.006,0]]),np.array([.0110,.0085,.0095]),ns=10)
bulu_jambul(K,f'{q}__bulu_merah',c+n*.022+[0,.005,0],(0,.42,-1.),.135,n=92,sebar=1.5,lengkung=1.7,lebar=.027,jatuh=(0,-1.,.15),seed=4,ns=10)
T=Kaku(); tombak_lengkap(T,-1.02,1.30,.20,.0135,'tombak',bentuk=((0,.16,.28,.46,.80,1),(.0088,.0095,.0170,.0215,.0120,.0006)),besi='baja',kayu='kayu_tombak'); yy=np.linspace(1.285,1.335,6); T.loft('tombak__emas',yy,0.,0*yy+.0155,0*yy+.0155,nj=14)
Z.selesai(['celana','sepatu','wams','rantai','dada','rok','lengan','bahu','sarungtangan','kalung','selempang','helm','tombak'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0140,titik=(-.37,-.60,.25),poros=(0,1.,.0),lantai=-1.02))
