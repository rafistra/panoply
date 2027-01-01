# Prajurit Kreta dari timbunan Afrati sekitar 620 SM: helm pemuda bersayap, zirah lonceng pendek, mitra
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/greek/kit.py').read(),'greek/kit.py','exec'))
Z=Zirah('afrati'); K=Z.K
AS='assets/site/armours/afrati/'; im=kanvas(128,64,'#7d2a24'); [kotak_(im,(i*.25,j*.5,(i+1)*.25,(j+1)*.5),'#e0d3b4') for i in range(4) for j in range(2) if (i+j)%2] if 'kotak_' in globals() else [poli(im,[(i*.25,j*.5),((i+1)*.25,j*.5),((i+1)*.25,(j+1)*.5),(i*.25,(j+1)*.5)],'#e0d3b4') for i in range(4) for j in range(2) if (i+j)%2]; simpan_cat(im,AS+'checks.jpg',aus=.1)
Z.bahan('besi','besi_tempa','perunggu','perunggu_terang','linen','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','gading','kulit_perisai','tali_pegangan','tepi_sepatu','bulu_kuda','gagang',wol_tunik='wol_halus #7d2a24',kotak_kain=dict(jenis='ubin',peta='checks.jpg'),muka='kulit #a04a32',bulu_merah='polos #7a2620')
Z.sandal(naik=.034)
Z.baju('tunik','wol_tunik',hem=-.960,leher=-.135,lengan=.12,longgar=.004,kibar=.030,lipat=.016,ikat=-.62)
Z.pita_badan('tunik','kotak_kain',-.962,-.915,off=.0012,teb=.0012,uv=14.)
Z.sabuk('sabuk','kulit_sabuk',y=-.632,w=.0200,logam='perunggu',ujung=0)
F0=Z.keliling_badan(-.86,-.62,.004,halus=(4.,5.)); G0=F0.T; yy=np.linspace(-.83,-.66,9); rm=lambda t:np.max([G0.r(t,0*t+y) for y in yy],0); Fm=lambda a,y,o=0.:(lambda a,y,o:(lambda t,r:np.stack([r*np.sin(t),y,G0.CZ+r*np.cos(t)],-1))(a/.135,rm(a/.135).reshape(a.shape)+.0070+o+.010*np.exp(-((y+.740)/.060)**2)))(*np.broadcast_arrays(np.asarray(a,float),np.asarray(y,float),np.asarray(o,float)))
th=np.linspace(np.pi,2*np.pi,41); G=np.stack([.119*np.cos(th),-.672+.168*np.sin(th)],1); lembar_garis(K,'mitra__perunggu_terang',Fm,np.vstack([G,np.stack([np.linspace(.119,-.119,31)[1:-1],np.full(29,-.672)],1)]),.0012,lambda Q:(Q-[0,0,Z.CZ])*[1,0,1],rim=True,rr=.0021)
for k,w in((.90,.0015),(.84,.0009),(.56,.0011)): K.pipa('mitra__perunggu_terang',Fm(.119*k*np.cos(th),-.676+.168*k*np.sin(th),.0012),w,ns=5)
for x in(-.108,0,.108): q=np.linspace(0,2*np.pi,21)[:-1]; K.pipa('mitra__perunggu_terang',Fm(x+.0105*np.cos(q),-.664+.0105*np.sin(q),.0010),.0013,True,ns=5); K.isi('mitra__tali_kulit',[Sj.pita(np.array([Fm(np.array([x]),np.array([y]),.0016+o)[0] for y,o in((-.656,0.),(-.645,.001),(-.630,.003))]),np.repeat([[1.,0,0]],3,0),.0016,.0042)])
Z.zirah_dada('zirah','perunggu_terang',y0=-.600,y_leher=-.205,y_ketiak=-.390,ruang=.007,teb=.0014,relief=lonceng(.95),kembang=.018,tepi=.0030,nu=81,nv=69); Z.tambah_medan(('zirah__',))
Fv=Z.muka_badan(1); Fb=Z.muka_badan(-1)
for j in range(3):
    x=np.linspace(0,1,26); xs=(.010+.088*x); ys=-.450-.011*j-.096*x**1.5
    for sg in(1,-1): r=np.linspace(0,1,26); th=-.6-r*3.0*np.pi; sp=np.stack([xs[-1]+.000+(.016-.004*j)*(1-r*.8)*np.cos(th)+0,ys[-1]-.006+(.016-.004*j)*(1-r*.8)*np.sin(th)],1); K.pipa('zirah__perunggu_terang',Fv(sg*xs,ys,.0008),.0016,ns=5); j==0 and K.pipa('zirah__perunggu_terang',Fv(sg*sp[:,0],sp[:,1],.0008),.0015,ns=5)
im=kanvas_abu(320,320); singa_tegak(im,(.5,.5),.95); hl=peta_tinggi(im); [relief_di(K,'zirah__perunggu_terang',Fv,(lambda u,v,sg=sg:hl(np.asarray(u)*-sg,v)),sg*.064,-.338,.062,.074,.0024,n=50) for sg in(1,-1)]
im=kanvas_abu(320,320); o=lukis(im); o.bulat((0,.05),.44,190); o.bulat((0,.05),.32,130); o.bulat((0,.05),.10,240); o.garis([(.0,-.30),(.34,-.52),(.26,-.90),(.42,-.90)],.085,200); o.garis([(-.08,-.30),(-.38,-.56),(-.70,-.66)],.085,200); o.bulat((.10,.62),.15,210); o.poli([(-.05,.66),(.26,.66),(.10,.98)],230); o.garis([(.10,.98),(-.14,.94),(-.26,.66)],.040,230); hp=peta_tinggi(im); Fs=Z.keliling_badan(-.60,-.36,.0008); [relief_di(K,'zirah__perunggu_terang',lambda a,y,o:Fs(np.asarray(a)/.15,y,o),(lambda u,v,sg=sg:hp(np.asarray(u)*-sg,v)),sg*W(60)*.15,-.452,.060,.066,.0024,n=30) for sg in(1,-1)]
H=Helm(Z,AX=.1000,AF=.1220,AB=.1250,Yb=.036,Yt=.168,pang=2.1,profil=[(0,1),(.20,.995),(.42,.925),(.62,.79),(.80,.57),(.92,.34),(1,.03)]); H.kubah('perunggu_terang',gulung=0)
GC=[(180,.130),(150,.128),(128,.120),(110,.106),(110,.106),(94,.110),(70,.122),(45,.126),(28,.134),(13,.140),(13,.140),(9.5,.124),(9,.088),(11,.066),(11,.066),(20,.065),(32,.056),(43,.034),(43,.034),(33,.016),(20,.010),(11,.013),(6.5,.020),(3.5,.029),(3.5,.029),(0,.031)]
H.dinding_garis('perunggu_terang',GC,lu=lambda t,d:np.clip((q_(t)-84)/22,0,1)*(-.020*np.exp(-((d-.066)/.022)**2)+.002*np.clip((d-.09)/.02,0,1)+.012*np.clip((d-.112)/.018,0,1)**2)+.012*np.clip(1-q_(t)/50,0,1)*np.clip(d/.06,0,1)); H.tepi_garis('perunggu_terang',jarak=.0045); Fw=H.Fd
im=kanvas_abu(768,576); o=lukis(im,s=.75); A_=768/576
def pemuda(c,b):      # pemuda bersayap memegang ular, dari samping
    o=lukis(im,c,.60); g=lambda q,t,v=200:o.garis([(x*b,y*A_) for x,y in q],t,v); g([(-.02,.20),(-.04,-.02)],.20); o.poli([(-.15*b,.02*A_),(.12*b,.02*A_),(.20*b,-.20*A_),(-.20*b,-.20*A_)],225); g([(.08,-.20),(.17,-.42),(.14,-.66),(.26,-.68)],.085); g([(-.08,-.20),(-.12,-.44),(-.26,-.64),(-.14,-.68)],.085); o.bulat((.02*b,.42*A_),.115,225,.125); g([(-.06,.50),(-.13,.34),(-.11,.22)],.060,180); g([(.02,.24),(.24,.16),(.40,.30)],.060); g([(-.02,.18),(.22,.02),(.42,.04)],.060)
    for i in range(5): g([(-.06,.20),(-.26-.05*i,.34-.06*i),(-.50-.02*i,.46-.135*i)],.050,170+12*i)
    g([(-.12,.16),(.06,.04)],.026,255)
pemuda((.27,.52),1); pemuda((.73,.52),-1); o=lukis(im,(.5,.52),.9); y=np.linspace(-1,1,60); [o.garis([(sg*.105*np.sin((v+1)*np.pi*1.5),v*.62*A_) for v in y],.030,235) for sg in(1,-1)]; [o.garis([(sg*.105*np.sin(0)+sg*.0,.62*A_),(sg*.10,.68*A_),(sg*.18,.62*A_)],.040,235) for sg in(1,-1)]; hm=peta_tinggi(im,1.0)
for sg in(1,-1): timbul(K,H.tahap('gambar',16,[0,.03,.06])+'__perunggu_terang',lambda u,v,o,sg=sg:H(sg*(W(98)-W(50)*np.asarray(u)),.33+.27*np.asarray(v),o),hm,.0042,nu=92,nv=70,dasar=.0004,topeng_=lambda u,v:hm(u,v)<.02)
a=np.linspace(W(-82),W(82),61); nmV=H.tahap('dahi',20,[0,.02,.14])+'__perunggu_terang'; f1=.115+.055*np.maximum(0,1-np.abs(np.abs(np.degrees(a))-16)/10); K.lembar(nmV,lambda t,v:H(t,.0+np.interp(t,a,f1)*np.asarray(v),.0030),a,np.linspace(0,1,5),0.,.0014,lambda Q:Q-[0,.02,0]); K.pipa(nmV,np.concatenate([H(a,f1,.0042),H(a[::-1],0*a+.003,.0042)]),.0016,True,ns=6)
FH=lambda a,y,o:H(np.asarray(a)/.10,np.asarray(y)/H.LP,o)
for sg in(1,-1): roset(K,nmV,FH,sg*W(82)*.10,.012,R=.0165,o=.0050); roset(K,H.tahap('hias',36,[0,-.02,.06])+'__perunggu_terang',Fw,sg*.056,-.108,R=.0140,o=.0010)
for i in range(26):      # deret segitiga di pita leher
    a0=(118+124*i/25)*np.pi/180; a0=a0 if a0<np.pi else a0-2*np.pi; keping(K,H.tahap('hias',36,[0,-.02,.06])+'__perunggu_terang',Fw,a0*RH,-.100,[(-.0036,-.0045),(.0036,-.0045),(0,.0045)],o=.0016,teb=.0005)
huruf={'N':[(0,0),(0,1),(1,0),(1,1)],'E':[(1,1),(0,1),(0,.5),(.8,.5),(0,.5),(0,0),(1,0)],'O':[(.5,0),(0,.5),(.5,1),(1,.5),(.5,0)],'P':[(0,0),(0,1),(.9,1),(.9,.5)],'L':[(0,0),(0,1),(.7,.7)],'I':[(.5,0),(.5,1)],'S':[(1,1),(0,.75),(1,.4),(0,0)]}
for i,c in enumerate('NEOPOLIS'): q=np.array(huruf[c]); K.pipa(nmV,FH(-.050+.0125*i+.007*q[:,0]+.003,.024+.0085*q[:,1]+0*q[:,0],.0010),.00055,ns=4)
H.jambul_sikat('bulu_kuda',tinggi=.060,warna2='bulu_merah',ekor=.20)
KP=Kaku(); g=sarung_xiphos(KP,LB=.50,gagang='gagang'); Z.telamon(KP,g)
S=Kaku(); dl,bl,HZ=aspis(S,R=.425,bibir=.050); zf=lambda r:-.100*np.clip(np.asarray(r)/.375,0,1)**3.2; Fp=lambda x,y,o:(lambda x,y,o:np.stack([x,y,zf(np.hypot(x,y))+o],-1))(*np.broadcast_arrays(np.asarray(x,float),np.asarray(y,float),np.asarray(o,float))); roset(S,'perisai__perunggu_terang',Fp,0.,0.,R=.155,o=.0010,r=.0040)
T=Kaku(); b=dory(T,L_atas=1.02,bawah=-1.10,mata=.28,r=.0125,tumit='besi')
Z.selesai(['sepatu','tunik','sabuk','mitra','zirah','helm','pedang','tombak','perisai'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0125,titik=(-.40,-.52,.225),lantai=b),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=HZ,r=.0082,hadap=65))
