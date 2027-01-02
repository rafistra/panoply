# Prajurit garnisun Birka sekitar 950: celana longgar, baju luar bergaya timur, rantai, lempeng lamelar besi, topi runcing berkerucut perak, pedang, kapak, perisai
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/europe/early.py').read(),'europe/early.py','exec'))
Z=Zirah('birka'); K=Z.K
Z.bahan('baja','besi','besi_gelap','linen','kulit_sabuk','tali_kulit','kulit_sarung','kulit_sepatu','tepi_sepatu','sol','kayu_tombak','papan','tepi_perisai','tali_pegangan','gagang','rambut_kepala',rantai='rantai #83868c',lamel='besi #8b8e93',tali_lamel='kulit #8a5a30',perak='emas #d2d0c9',perunggu_='perunggu_terang #b98a48',wol_celana='wol #7c2f26',wol_lilitan='wol #6c6f5a',wol_kaftan='wol_halus #2f4b46',pita_sutra='pita #c9a75a',sutra='wol_halus #2b4a78',bulu='wol #7a6450',merah='wol #9a3426',pucat='polos #d8ceb4'); Z.BH['rantai']['ubin']=.028
Z.celana('celana','wol_celana',bawah=-1.215,prof=((-.72,.014),(-.90,.026),(-1.05,.032),(-1.15,.030),(-1.215,.014)),gombrong=.020,lipat=.0060,n=11000)
lilitan(Z,'lilit','wol_lilitan',-1.180,gel=.052)
Z.sepatu('sepatu','kulit_sepatu',tinggi=.060,tepi='tepi_sepatu')
Z.baju('kaftan','wol_kaftan',hem=-1.060,lengan=ALL-.010,longgar=.003,lengan_prof=[(0,.003),(.25,.005),(.42,.004),(ALL,.0015)],kibar=.042,lipat=.020,tepi='pita_sutra',tepi_w=.020,tepi_di=('hem','lengan','leher'),ikat=-.590,belah=[('depan',-.72)],leher=-.136,n=14000)
Z.baju('rantai','rantai',hem=-.930,lengan=.300,tebal=.0048,longgar=.003,lengan_prof=[(0,.004),(.300,.008)],kibar=.024,lipat=.010,ikat=-.590,belah=[('depan',-.80),('belakang',-.80)],leher=-.146,n=17000)
Z.badan_lempeng('lamelar','lamel',-.845,-.205,w=.0270,h=.086,step=.0560,jenis='lamelar',teb=.0012,cembung=.0018,tali='tali_lamel',lengan_batas=.150,nt=3); Z._lidah_bahu('lamelar','kulit_sabuk',x=.092,lebar=.026,y0=-.300,a0=9.,a1=167.,teb=.0028,naik=.0084,kaku=.3); Z.tambah_medan(('lamelar__lamel','lamelar__kulit_sabuk')); Z.lengan_lempeng('lamelar','lamel',s0=-.060,s1=.150,w=.0240,h=.0600,step=.0440,jenis='lamelar',teb=.0012,cembung=.0016,nt=3,setengah=105,tali='tali_lamel'); Z.tambah_medan(('lamelar__lamel',))
Z.sabuk('sabuk','kulit_sabuk',y=-.592,w=.0115,logam='perunggu_',keping=13,jns_keping='kotak',ujung=.20)
LB=.76; lb=[(0,.0265),(.3,.0252),(.7,.0218),(.90,.0160),(.97,.0085),(1,.0004)]; KP=Kaku(); g=sarung_pedang(KP,LB,lb,logam='perunggu_',gelang=(.075,),nm='pedang',ujung=.045); gagang_pedang(KP,'pedang__gagang')
for y0,L in((.012,.049),(-.052,.037)): palang_pedang(KP,'pedang__besi_gelap',y0,L=L,h=.0078,t=.0105); [KP.bola('pedang__perak',[x,y0,sg*.0104],.0017,(1,1,.5),1) for x in np.linspace(-L*.78,L*.78,7) for sg in(1,-1)]      # lekuk kecil tipe E, di sini sebagai bintik perak
for x,h,w in((0,.0215,.0105),(.0205,.0150,.0088),(-.0205,.0150,.0088)): e=np.linspace(0,1,7); balok(KP,'pedang__besi_gelap',-.058-e*h,np.maximum(w*np.sqrt(np.clip(1-e**2.6,0,1)),.0012),np.maximum(.0096*np.sqrt(np.clip(1-e**2.6,0,1)),.0010),2.3,x=x)
Z.gantung(KP,g,sisi=1,logam='perunggu_')
# ================= topi runcing berkerucut perak =================
Z.rambut(janggut=True,n=5000); ringan(K,'janggut__rambut',.6)
H=Helm(Z,AX=.0935,AF=.1110,AB=.1100,Yb=.046,Yt=.262,pang=2.0,profil=[(0,1),(.14,.985),(.32,.86),(.50,.66),(.68,.42),(.84,.215),(.95,.095),(1,.030)],condong=-.010,relief=lambda t,f:.0011*np.sin(4*t+6*f)*np.clip(f*3,0,1)*np.clip((1-f)*4,0,1))
H.kubah('sutra',teb=.0024,gulung=0,lapis='linen'); q=H.tahap('pita',20,[0,.04,.03]); t=np.linspace(-np.pi,np.pi,97); H.putar(f'{q}__bulu',lambda a,b,o=0.:H(a,b,np.asarray(o)+.0045*np.sin(np.pi*np.clip((np.asarray(b)+.06)/.20,0,1))**.5+.0006*np.sin(61*a+40*b)),t,np.linspace(-.055,.135,8),.0016,.0024)
for k in range(4):      # jahitan berpita benang perak
    f=np.linspace(.15,.84,25); a=W(45+90*k); p=H(0*f+a,f,.0028); gunduk(K,f'{q}__perak',p,H.n(0*f+a,f),.0036,.0010,pang=4,nj=6)
q=H.tahap('kerucut',10,[0,.12,0]); yk=lambda f:f; f=np.linspace(.80,.995,12); t=np.linspace(-np.pi,np.pi,33); H.putar(f'{q}__perak',H,t,f,.0012,.0030); [K.pipa(f'{q}__perak',H(t,0*t+x,.0046)[:-1],.0013,True,ns=5) for x in(.80,.845,.93)]
a=np.linspace(-np.pi,np.pi,15)[:-1]; G=[H(a+(.22 if i%2 else 0),0*a+x,.0044) for i,x in enumerate((.822,.866,.886,.906))]; [paku(K,f'{q}__perak',g_,H.n(a,0*a+x),.0015,.0012) for g_,x in zip(G,(.822,.866,.886,.906))]
top=H(0.,.995,0.)*[0,1,0]+np.array([0,0,H(0.,.995,0.)[2]*.5+H(np.pi,.995,0.)[2]*.5]); K.bola(f'{q}__perak',top+[0,.0055,0],.0070,(1,1.1,1),2); ar=W(-38)
for i,(da,fa) in enumerate(((-.30,.50),(-.05,.43),(.20,.50),(.42,.56))):      # empat bola perak pada tali pendek
    f=np.linspace(.93,fa,14); a_=ar+da*np.linspace(.1,1,14)**.8; p=H(a_,f,.0052); p[0]=top+(p[1]-top)*.3; p=np.vstack([top+[0,.004,0],p]); K.pipa(f'{q}__perak',p,.0010,ns=5); n_=H.n(a_[-1],f[-1]); c=p[-1]+n_*.0022; K.bola(f'{q}__perak',c,.0068,(1,1.2,1),2)
# ================= kapak dan perisai =================
T=Kaku(); kapak(T,'kapak',yk=.34,YP=-.46,r=.0125,logam='baja',kayu='kayu_tombak',depan=.135,atas=.086,bawah=.090,leher=.016,belakang=.020)
S=Kaku(); RS=.430; dl,bl=perisai_lingkar(S,RS,.0,TK=.009,muka='merah',umbo='besi',umbo_h=.066,umbo_r=.076,tepi='tepi_perisai',paku_='besi'); papan_hemat(S,RS,0.,.009,muka='merah')
for k in range(4):      # dua juring pucat, garis papan
    if k%2: continue
    a0=np.pi/2*k; F=lambda u,v,o=0.,a0=a0:(lambda a,r,o:np.stack([r*np.sin(a),r*np.cos(a),.0006+o],-1))(*np.broadcast_arrays(a0+(np.asarray(u)+1)*np.pi/4,.060+(np.asarray(v)+1)/2*(.424-.060),np.asarray(o))); S.lembar('perisai__pucat',F,np.linspace(-1,1,15),np.linspace(-1,1,5),0.,.0005,lambda Q:0*Q+[0,0,1.])
Z.ikut=dict(janggut='helm'); hitung(Z,24,T=T,S=S)
Z.selesai(['celana','lilit','sepatu','kaftan','rantai','lamelar','sabuk','pedang','helm','kapak','perisai'],'helm',kanan=dict(K=T,grup='kapak',nama='kapak',r=.0127,titik=(-.335,-.54,.215),poros=(.055,.40,-.215),mata=(-.75,0,-.45)),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=[0,0,-.046],r=.0098))
