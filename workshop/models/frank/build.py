# Bangsawan Frank dari makam 1782 Krefeld-Gellep sekitar 525: helm Spangenhelm bersepuh, pedang bercincin, pisau panjang, kapak lempar, tombak besi panjang, perisai bundar; tanpa baju zirah
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/europe/early.py').read(),'europe/early.py','exec'))
Z=Zirah('frank'); K=Z.K; EMAS_S=(208,164,78)
Z.bahan('baja','besi','besi_gelap','linen','kulit_muda','kulit_sabuk','tali_kulit','kulit_sarung','tepi_sepatu','sol','kayu_tombak','papan','tepi_perisai','tali_pegangan','gagang','rambut_kepala',rantai='rantai #85878d',sepuh='perunggu_terang #d2a24a',emas='emas #dcae44',garnet='polos #7c0f18',batu_putih='polos #e4ddca',sepatu_bulu='kulit #6e4c30',wol_tunik='wol_halus #c8b083',pita_merah='pita #8e2230',wol_celana='wol_halus #8c6f4b',wol_jubah='wol #35583a',tepi_jubah='pita #9a2636',muka='wol #e0d6bd'); Z.BH['garnet'].update(kasar=.14); Z.BH['emas'].update(kasar=.24)
# ================= ukiran helm =================
A=Atlas(Z,'gilt',1024,EMAS_S); UV={}; k=6.
Pn=Ukir(168,21,k,EMAS_S); Pn.alas(.08); Pn.manik([(0,1.3),(168,1.3)],.55,1.5); Pn.manik([(0,19.7),(168,19.7)],.55,1.5)      # sulur anggur, buah, dan burung
c=np.array([(x,10.5+4.6*np.sin(x/168*2*np.pi*6)) for x in np.linspace(0,168,160)]); Pn.gores(c,.55,.9,sela=.15)
for i in range(12):
    x=7+14*i; up=-1 if i%2 else 1; y=10.5-up*3.2; a=np.linspace(0,4.6,24); Pn.gores(np.stack([x+np.cos(a*up+1.57*up)*np.linspace(4.6,1.6,24),y-up*.4+np.sin(a*up+1.57*up)*np.linspace(4.2,1.4,24)],1),.42,.85,sela=.12)
    if i%3==0: [Pn.bulat((x+dx*1.5,y+(dy*1.35)*up*-1),.78,1.1) for dy,w in((-1.2,1),(0,2),(1.2,1)) for dx in np.linspace(-(w-1)/2,(w-1)/2,w)]
    elif i%3==1: Pn.kelompok([[(x-2.6,y+.2,.4),(x-.6,y,1.5),(x+1.3,y-.8,.9),(x+2.4,y-1.2,.35)],[(x-.5,y+1,.35),(x-.3,y+2.6,.3)]],sela=.25)
    else: Pn.kelompok([[(x,y+2.2,.3),(x,y,1.5),(x,y-2.2,.3)],[(x-2.2,y,.3),(x,y,1.2),(x+2.2,y,.3)]],sela=.2)
UV['sulur']=A.panel(0,0,Pn)
Pn=Ukir(66,21,k,EMAS_S); Pn.alas(.08); Pn.manik([(0,1.3),(66,1.3)],.55,1.5); Pn.manik([(0,19.7),(66,19.7)],.55,1.5)      # topeng manusia di antara dua singa
Pn.kelompok([[(33,7,4.4),(33,11,4.),(33,15.5,1.8)]],sela=.3); [Pn.bulat((33+e*1.7,9),.7,1.25) for e in(-1,1)]; Pn.garis2([(33,8.6),(33,12)],.45,1.2); Pn.garis2([(31.3,13.7),(34.7,13.7)],.35,1.2); [Pn.garis2([(33+e*4.4,4.4),(33+e*5.6,8),(33+e*5.2,12)],.5,.95) for e in(-1,1)]
for e in(-1,1): q=lambda L:[(33+e*x,y,w) for x,y,w in L]; Pn.kelompok([q([(8.5,7,1.9),(11,6.2,2.7),(13.5,8.5,2.6),(20,9,2.5),(25,9.5,2.8)]),q([(12.5,10,1.3),(11,14,.9),(9.4,16.6,1.)]),q([(14.5,10.5,1.2),(14.6,14,.9),(13.,16.8,1.)]),q([(24.5,11,1.7),(23.2,14,.9),(21.6,16.8,1.)]),q([(26.4,11,1.6),(27.4,14,.9),(26.,16.8,1.)]),q([(27.5,8,.6),(30.5,6,.5),(29.5,3.6,.7)])],sela=.35,gurat=[(q([(12,4.6,1),(14.5,8.5,1)]),.3),(q([(13.5,4.8,1),(15.8,8.2,1)]),.3)]); Pn.bulat((33+e*10.2,5.8),.5,1.3)
UV['singa']=A.panel(0,140,Pn)
Pn=Ukir(40,150,5.,EMAS_S); Pn.alas(.25)      # bilah: tusukan tanda kecil di tepi, rusuk di tengah
for y in np.arange(4,148,3.0):
    for x in(4.5,35.5): Pn.lingkar((x,y),.95,.28,.75)
    for x in(8.,32.): Pn.garis2([(x-.9,y+.8),(x,y-.8),(x+.9,y+.8)],.22,.7)
for y in np.arange(8,146,6.): Pn.garis2([(20,y-2.2),(21.8,y),(20,y+2.2),(18.2,y),(20,y-2.2)],.25,.7)
UV['bilah']=A.panel(440,140,Pn)
Pn=Ukir(30,30,6.,EMAS_S); UV['polos']=A.panel(760,140,Pn); A.simpan('ukir_sepuh')
# ================= pakaian menurut surat Sidonius =================
Z.celana('celana','wol_celana',bawah=-1.075,prof=((-.72,.008),(-.95,.011),(-1.05,.006),(-1.20,.004)),n=8000)
Z.sepatu('sepatu','sepatu_bulu',tinggi=.105,tepi='tepi_sepatu',tepi_w=.010,longgar=.002)
Z.baju('tunik','wol_tunik',hem=-1.050,lengan=ALL-.26,longgar=.0015,lengan_prof=[(0,.003),(.25,.005),(ALL,.004)],kibar=.022,lipat=.014,tepi='pita_merah',tepi_w=.026,tepi_di=('hem','lengan','leher'),ikat=-.590,leher=-.145,n=16000)
Z.sabuk('sabuk','kulit_sabuk',y=-.592,w=.0155,logam='emas',keping=0,ujung=.14)
for t in(-.16,.22,.34): p=Z.Sb(t,0.,.0006); n_=u_(Z.luar(p)); F=lambda a,b,o=0.,t=t:Z.Sb(t+np.asarray(a)*.055,np.asarray(b)*.72,np.asarray(o)+.0004); K.lembar('sabuk__emas',F,np.linspace(-1,1,5),np.linspace(-1,1,4),0.,.0022,Z.luar); K.lembar('sabuk__garnet',lambda a,b,o=0.,F=F:F(np.asarray(a)*.72,np.asarray(b)*.66,.0022+np.asarray(o)),np.linspace(-1,1,5),np.linspace(-1,1,4),0.,.0006,Z.luar)
# pedang bercincin dengan manik batu
LB=.76; lb=[(0,.0285),(.5,.0278),(.88,.0250),(.96,.0155),(1,.0008)]; KP=Kaku(); g=sarung_pedang(KP,LB,lb,logam='sepuh',gelang=(.085,),nm='pedang',ujung=.045,gelang_h=.013); gagang_pedang(KP,'pedang__emas',GP=.044,w=.0138,t=.0098,lilit=.0062)
for y0,L,h in((.012,.041,.0078),(-.052,.034,.0062)): balok(KP,'pedang__emas',y0+np.array([-1,-.9,-.35,.35,.9,1])*h,np.array([.94,1,1,1,1,.94])*L,np.array([.0118,.0132,.0120,.0120,.0132,.0118]),3.2)
balok(KP,'pedang__emas',-.058-np.array([0,.002,.009,.0155,.0170]),np.array([.0235,.0230,.0130,.0055,.0035]),np.array([.0105,.0102,.0070,.0045,.0030]),2.6)
for z in(1,-1): e=np.linspace(0,2*np.pi,21)[:-1]; KP.pipa('pedang__emas',np.stack([.0215+.0095*np.cos(e),-.0640+.0095*np.sin(e),0*e],1),.0030,True,ns=8) if z>0 else None
e=np.linspace(0,2*np.pi,21)[:-1]; KP.pipa('pedang__emas',np.stack([.0300+0*e,-.0690+.0075*np.cos(e),.0075*np.sin(e)],1),.0024,True,ns=7)      # dua cincin yang saling mengait di kepala gagang
R_=np.array([[1.,0,0],[0,0,-1.],[0,1.,0]]); bubut(KP,'pedang__batu_putih',np.array([-.006,-.0055,0,.0055,.006])+.0165,np.array([.0040,.0100,.0125,.0100,.0040]),20,R=R_,T=np.array([0,.160,0])); bubut(KP,'pedang__garnet',np.array([.0225,.0240,.0245]),np.array([.0055,.0048,.0003]),14,R=R_,T=np.array([0,.160,0])); KP.pipa('pedang__tali_kulit',np.array([[-.030,.160,.0105],[-.012,.160,.0140],[0,.160,.0165],[.012,.160,.0140],[.030,.160,.0105]]),.0018,ns=6)
Z.telamon(KP,g,w=.0120,bahan='kulit_sabuk',bahu=-.108); angkat_tali(Z,'pedang__kulit_sabuk'); Z.tambah_medan(('pedang',))
# pisau panjang di depan kanan, kapak lempar di belakang kanan
KS=Kaku(); ls=[(0,.0155),(.6,.0160),(.82,.0120),(1,.0010)]; gs=sarung_pedang(KS,.25,ls,kulit='kulit_sarung',logam='sepuh',gelang=(.045,),nm='sax',ujung=.022,mulut=.014,gelang_h=.008); gagang_pedang(KS,'sax__gagang',GP=.044,w=.0115,t=.0088,lilit=0); balok(KS,'sax__sepuh',np.array([-.049,-.048,-.043,-.042]),np.array([.0095,.0120,.0120,.0095]),np.array([.0075,.0092,.0092,.0075]),2.4); Z.gantung(KS,gs,sisi=-1,logam='sepuh',pit=(44,54,64,74),x0=.10); Z.tambah_medan(('sax',))
KX=Kaku(); nmx='kapak'      # fransisca: kepala kapak melengkung naik, mata di +x
tongkat(KX,f'{nmx}__kayu_tombak',-.330,.052,.0118,.0108,bahan='kapak__kayu_tombak') if False else KX.pipa(f'{nmx}__kayu_tombak',np.array([[0,y,0] for y in np.linspace(-.335,.050,9)]),np.array([.0135,.0120,.0112,.0110,.0110,.0112,.0115,.0115,.0112]),ns=12)
q=np.linspace(0,1,23); cx=-.022+.150*q; cy=.010+.062*q**1.7-.010*np.sin(np.pi*q); hh=np.interp(q,[0,.14,.28,.45,.7,.9,1],[.0150,.0190,.0165,.0165,.0260,.0410,.0500]); tz=np.interp(q,[0,.06,.15,.30,.45,.8,1],[.0100,.0128,.0158,.0110,.0070,.0032,.0002]); u=np.linspace(-1,1,13); dr=u_(np.stack([-np.gradient(cy),np.gradient(cx)],1))
for sg in(1,-1): S_=np.stack([cx[:,None]+dr[:,:1]*hh[:,None]*u+.010*q[:,None]**3*(1-u**2),cy[:,None]+dr[:,1:]*hh[:,None]*u,sg*tz[:,None]*np.clip(1-np.abs(u)**7,0,1)**.5],-1); m=kisi(S_); KX.tambah(f'{nmx}__baja',m[:3] if m[1][:,2].sum()*sg>0 else (m[0],-m[1],m[2][:,::-1]))
Z.gantung(KX,[np.array([-.0125,-.030,0])],sisi=-1,pit=(78,84,70),x0=.155,zz=(-.05,-.03,-.01),logam=None)
Z.jubah_mulus('jubah','wol_jubah',y1=-1.20,geser=-58,lebar=70.,lipat=.016,tepi='tepi_jubah',tepi_w=.045,bros='emas',halangan=('pedang__',))
# ================= Spangenhelm bersepuh =================
Z.rambut(janggut=True,n=3000); ringan(K,'janggut__rambut',.5)
H=Helm(Z,AX=.1005,AF=.1180,AB=.1190,CZ=-.002,Yb=.022,Yt=.186,pang=2.1,profil=[(0,1),(.15,.985),(.35,.905),(.55,.765),(.75,.545),(.90,.315),(1,.14)])
H.kubah('sepuh',teb=.0016,gulung=0,lapis='kulit_muda'); qb=H.tahap('bilah',30,[0,.10,.02]); TB=W(np.arange(6)*60+30)
wb=lambda f:np.interp(f,[.10,.16,.30,.50,.70,.86,.97],[.0500,.0330,.0175,.0130,.0120,.0130,.0150])
for t0 in TB:
    def F(u,v,o=0.,t0=t0): u,v=np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float)); f=.115+.85*(v+1)/2; r=H.Re(t0)*np.maximum(H.r_(np.clip(f,0,1)),.05); return H(t0+np.clip(u*wb(f)/r,-.515,.515),f,np.asarray(o)+.0004+.0016*np.clip(1-np.abs(u),0,1)**1.5)
    K.lembar(f'{qb}__sepuh',F,np.linspace(-1,1,9),np.linspace(-1,1,17),0.,.0014,H.luar); kulit_uv(K,f'{qb}__ukir_sepuh',F,UV['bilah'],9,17,o=.0017)
    for sg in(1,-1): v=np.linspace(-.97,.97,17); K.pipa(f'{qb}__sepuh',F(sg*.985+0*v,v,.0014),.0010,ns=4); v=np.linspace(-.90,.92,8); p=F(sg*.80+0*v,v,.0018); paku(K,f'{qb}__sepuh',p,H.luar(p),.0027,.0020)
    v=np.linspace(-.93,.95,19); K.pipa(f'{qb}__sepuh',F(0*v,v,.0016),.0011,ns=5)
q=H.tahap('dahi',20,[0,.05,.05]); H.putar(f'{q}__sepuh',H,np.linspace(-np.pi,np.pi,73),np.linspace(.0,.130,4),.0016,.0024); 
for a,b,j in((-22,22,'singa'),(22,101,'sulur'),(101,180,'sulur'),(180,259,'sulur'),(259,338,'sulur')): n_=int(abs(b-a)/5)+1; kulit_uv(K,f'{q}__ukir_sepuh',permukaan_helm(H,W(a),W(b),.006,.126),UV[j],n_,4,o=.0044)
for f in(.002,.130): t=np.linspace(-np.pi,np.pi,73)[:-1]; K.pipa(f'{q}__sepuh',H(t,0*t+f,.0036),.0015,True,ns=5)
t=np.linspace(-np.pi,np.pi,37)[:-1]; n0=u_(H.n(t,0*t+.02)*[1,0,1]); K.lembar(f'{q}__besi',lambda t,v:H(t,0*t+.0,.0006)-np.array([0,1.,0])*(.0110*np.asarray(v))[...,None],np.linspace(-np.pi,np.pi,73),np.linspace(0,1,3),0.,.0016,lambda Q:Q*[1,0,1]); rantai_cincin(K,f'{q}__besi_gelap',H(np.linspace(W(66),W(294),90),.0,.0032)-[0,.0098,0],.0032,.0008,[1.,.3,.2])
q=H.tahap('puncak',12,[0,.15,0]); yp=float(H(0.,.985)[1]); bubut(K,f'{q}__sepuh',yp+np.array([-.0030,.0006,.0024,.0032,.0036,.0120,.0150,.0210,.0235,.0240]),np.array([.0200,.0205,.0195,.0060,.0042,.0036,.0040,.0078,.0068,.0004]),28,T=np.array([0,0,H.CZ])); K.pipa(f'{q}__sepuh',np.stack([.0200*np.cos(np.linspace(0,6.283,29)[:-1]),0*np.linspace(0,1,28)+yp+.0012,.0200*np.sin(np.linspace(0,6.283,29)[:-1])+H.CZ],1),.0016,True,ns=5)
H.pipi('sepuh',panjang=.128,profil=((0,.034),(.10,.036),(.35,.033),(.60,.026),(.82,.017),(.95,.010),(1,.004)),tengah=((0,.006),(.4,.008),(.75,-.004),(1,-.016)),engsel='kulit_muda',tepi='besi',paku_='sepuh',y0=.004)
H2=Helm(Z,AX=H.AX,AF=H.AF,AB=H.AB,CZ=H.CZ,Yb=.0105,Yt=.186,pang=2.1); H2.tirai('rantai',rb=.142,mk=.05,buka=88,n=11000); H2.tali_dagu(z=.020)
# ================= tombak besi panjang (ango) dan perisai =================
T=Kaku(); T.pipa('ango__kayu_tombak',np.array([[0,y,0] for y in np.linspace(-1.105,-.405,9)]),np.interp(np.linspace(0,1,9),[0,.1,.8,1],[.0095,.0125,.0140,.0120]),ns=14); ya=np.array([-.440,-.438,-.400,-.340,-.300,.20,.70,1.085,1.100]); T.pipa('ango__besi',np.stack([0*ya,ya,0*ya],1),np.array([.0140,.0152,.0146,.0120,.0098,.0088,.0068,.0056,.0052]),ns=12)
bubut(T,'ango__sepuh',np.array([-.006,-.005,.005,.006])-.425,np.array([.0148,.0166,.0166,.0148]),16)
y=np.linspace(0,1,13); w=np.interp(y,[0,.12,.30,.6,1],[.0060,.0110,.0100,.0062,.0004]); balok(T,'ango__baja',1.095+.100*y,w,np.interp(y,[0,.3,1],[.0052,.0048,.0004]),1.4,nn=12)
for a in(0,np.pi/2): 
    for sg in(1,-1): T.pipa('ango__baja',np.array([[0,1.125,0],[sg*.0100*np.cos(a),1.108,sg*.0100*np.sin(a)],[sg*.0180*np.cos(a),1.080,sg*.0180*np.sin(a)]]),np.array([.0042,.0036,.0008]),ns=6) if a==0 else None
S=Kaku(); RS=.420; dl,bl=perisai_lingkar(S,RS,.028,TK=.009,umbo=None,paku_='sepuh',tepi='batu_putih',rt=.0062); papan_hemat(S,RS,.028,.009); ru=.083; pr=np.array([(1.42,.0008),(1.41,.0030),(1.02,.0038),(1.,.0060),(.985,.030),(.93,.040),(.70,.056),(.40,.068),(.14,.074),(.075,.076),(.070,.088),(.155,.0895),(.165,.0915),(.15,.0935),(.004,.0940)])
bubut(S,'perisai__besi',pr[::-1,1],pr[::-1,0]*ru,48,R=R_)
for k in range(5): a=W(72*k); c=1.21*ru*np.array([np.sin(a),np.cos(a)]); e=np.linspace(0,np.pi/2,6); bubut(S,'perisai__sepuh',np.r_[-.001,np.sin(e)*.0085],np.r_[.0118,np.maximum(np.cos(e)*.0118,.0002)],18,R=R_,T=np.array([*c,.0026]))
for sg in(1,-1): c=np.array([0,sg*.215]); e=np.linspace(0,np.pi/2,5); bubut(S,'perisai__sepuh',np.r_[-.001,np.sin(e)*.0055],np.r_[.0105,np.maximum(np.cos(e)*.0105,.0002)],16,R=R_,T=np.array([*c,-.0070])); 
Z.ikut=dict(janggut='helm'); hitung(Z,24,T=T,S=S)
Z.selesai(['celana','sepatu','tunik','sabuk','pedang','sax','kapak','jubah','helm','ango','perisai'],'helm',kanan=dict(K=T,grup='ango',nama='ango',r=.0094,titik=(-.41,-.52,.215),lantai=-1.107),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=[0,0,-.046],r=.0098))
