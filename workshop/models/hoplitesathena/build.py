# Hoplites Athena sekitar 440 SM menurut stamnos Pelukis Achilles: zirah kain, helm Attika, perisai Gorgon
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/greek/kit.py').read(),'greek/kit.py','exec'))
Z=Zirah('hoplitesathena'); K=Z.K
AS='assets/site/armours/hoplitesathena/'; meander(AS+'meander.jpg',dasar='#e9e1cd',garis_='#2a2526',n=8)
im=kanvas(768,768,'#8c3327'); c=.5; hitam='#1d1714'; kulit='#d9c8a4'; P_=lambda x,y,s=.20:(c+x*s,c-y*s)      # kepala Gorgon: muka terang di tengah ular hitam
for i in range(16): a=2*np.pi*i/16; q=np.linspace(0,1,18); w=[P_(np.cos(a+.40*np.sin(t*5.5+i))*(.70+.42*t),np.sin(a+.40*np.sin(t*5.5+i))*(.70+.42*t)) for t in q]; garis(im,w,hitam,8); bulat(im,w[-1],.0125,hitam)
poli(im,[P_(.80*np.cos(a),.82*np.sin(a)) for a in np.linspace(0,2*np.pi,60)],hitam); poli(im,[P_(.60*np.cos(a),-.06+.62*np.sin(a)) for a in np.linspace(0,2*np.pi,60)],kulit)
for a in np.linspace(-1.2,1.2,11): bulat(im,P_(.62*np.sin(a),.02+.58*np.cos(a)),.0165,hitam,kulit,2)
for sg in(1,-1):
    garis(im,[P_(sg*.06,.24),P_(sg*.20,.34),P_(sg*.42,.25)],hitam,5); poli(im,[P_(sg*(.24+.16*np.cos(a)),.12+.095*np.sin(a)) for a in np.linspace(0,2*np.pi,30)],'#efe6cf',hitam,3); bulat(im,P_(sg*.235,.12),.013,hitam); garis(im,[P_(sg*.14,-.10),P_(sg*.34,-.16),P_(sg*.44,-.34)],hitam,3); bulat(im,P_(sg*.66,.02),.020,kulit,hitam,3)
garis(im,[P_(-.06,.18),P_(-.07,.0),P_(-.14,-.08),P_(-.05,-.11),P_(.05,-.11),P_(.14,-.08),P_(.07,.0),P_(.06,.18)],hitam,4)
poli(im,[P_(-.36,-.20),P_(.36,-.20),P_(.28,-.38),P_(0,-.43),P_(-.28,-.38)],'#8c3327',hitam,4); [poli(im,[P_(-.33+.083*k,-.205),P_(-.255+.083*k,-.205),P_(-.255+.083*k,-.275),P_(-.33+.083*k,-.275)],'#f3ecd9',hitam,1) for k in range(8)]; [poli(im,[P_(sg*.24,-.20),P_(sg*.31,-.20),P_(sg*.275,-.37)],'#f3ecd9',hitam,2) for sg in(1,-1)]
poli(im,[P_(-.085,-.30),P_(.085,-.30),P_(.07,-.52),P_(0,-.58),P_(-.07,-.52)],'#b0503c',hitam,3); [garis(im,[P_(x,-.60-.03*np.cos(x*6)),P_(x*1.15,-.74+.10*abs(x))],hitam,4) for x in np.linspace(-.36,.36,11)]; simpan_cat(im,AS+'shield.jpg',aus=.4)
Z.bahan('besi','besi_tempa','perunggu','perunggu_terang','linen','linen_putih','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','gading','kulit_perisai','tali_pegangan','tepi_sepatu','bulu_kuda','rambut_kepala','gagang',khiton='linen #e9e2d0',hitam='polos #241f20',garis_hitam='pita #2a2526',bulu_putih='polos #ddd6c6',muka=dict(jenis='ubin',peta='shield.jpg'),meander_=dict(jenis='ubin',peta='meander.jpg'))
Z.sandal(naik=.034)
Z.baju('tunik','khiton',hem=-.915,leher=-.135,lengan=.06,longgar=.004,kibar=.046,lipat=.028,nl=13,ikat=-.60)
betis_hoplit(Z,y0=-1.045,y1=-1.510,lutut=.040)
linotoraks(Z,tepi='garis_hitam',panjang=.190,n=22,lapis=1); Z.pita_badan('zirah','meander_',-.470,-.412,off=.0006,teb=.0010,uv=2.5,nv=9); Z.pita_badan('zirah','garis_hitam',-.600,-.590,off=.0008,teb=.0010)
def bintang_(F_,c,R,nm,sinar=8):
    for k in range(sinar):
        a=2*np.pi*k/sinar; p=np.array([[c[0]+R*np.cos(a),c[1]+R*np.sin(a)],[c[0]+R*.26*np.cos(a+np.pi/sinar),c[1]+R*.26*np.sin(a+np.pi/sinar)],[c[0],c[1]],[c[0]+R*.26*np.cos(a-np.pi/sinar),c[1]+R*.26*np.sin(a-np.pi/sinar)]]); V=F_(p); n_=u_(np.cross(V[1]-V[0],V[2]-V[0])); n_=n_*np.sign(n_@np.array([0,.6,.8])); I_=np.array([[0,1,2],[0,2,3]]); ok=np.cross(V[1]-V[0],V[2]-V[0])@n_>0; K.tambah(nm,(V,np.repeat(n_[None],4,0),I_ if ok else I_[:,::-1]))
FD=lambda p:np.array([Z._titik_dada(a,b)+[0,0,.0012] for a,b in p]); q=np.linspace(0,2*np.pi,33)[:-1]; K.pipa('zirah__hitam',FD(np.stack([.027*np.cos(q),-.441+.027*np.sin(q)],1)),.0016,True,ns=5); bintang_(FD,(0,-.441),.022,'zirah__hitam')
for sg,F in Z.EP.items(): bintang_(lambda p,F=F:F(p[:,0],p[:,1],.0062),(0.,.24),.62,'zirah__hitam') if False else [K.pipa('zirah__hitam',F(np.array([0.,.55*np.cos(a)]),np.array([.25,.25+.070*np.sin(a)]),.0056),np.array([.0030,.0006]),ns=4) for a in np.arange(8)*np.pi/4]
H=Helm(Z,AX=.1000,AF=.1200,AB=.1230,Yb=.040,Yt=.166,pang=2.1,profil=[(0,1),(.20,.985),(.42,.905),(.62,.77),(.80,.56),(.92,.34),(1,.03)]); H.kubah('perunggu_terang',gulung=0)
H.dinding_garis('perunggu_terang',[(180,.092),(150,.090),(128,.080),(112,.058),(106,.030),(100,.010),(92,.006),(78,.012),(66,.016),(50,.012),(34,.006),(16,.006),(6,.012),(0,.018)],lu=lambda t,d:.014*np.clip((d-.06)/.03,0,1)**2*(q_(t)>105)-.010*np.sin(np.clip(d/.09,0,1)*np.pi)*np.clip((q_(t)-105)/30,0,1)); H.tepi_garis('perunggu_terang',jarak=.004)
a=np.linspace(W(-74),W(74),61); f=.02+.16*np.clip(1-np.abs(a)/W(74),0,1)**1.3; nmh=H.tahap('dahi',20,[0,.02,.14])+'__perunggu_terang'; K.lembar(nmh,lambda t,v:H(t,.0+np.interp(t,a,f)*np.asarray(v),.0008+.016*np.exp(-(q_(t)/16)**2)*(1-np.asarray(v))+.0020),a,np.linspace(0,1,7),0.,.0014,lambda Q:Q-[0,.02,0]); K.pipa(nmh,H(a,f,.0032),.0018,ns=6)
for sg in(1,-1): e=np.linspace(0,1,40); rr=.019*(1-e*.88); K.pipa(nmh,H(W(80)*sg+sg*(rr*np.cos(e*12.5+2.6))/.10,.075+(rr*np.sin(e*12.5+2.6))/H.LP,.0030),np.interp(e,[0,1],[.0032,.0018]),ns=6)
H.jambul_sikat('bulu_kuda',tinggi=.060,tiang=.040,ekor=.26,alas='hitam',warna2='bulu_putih'); Z.rambut(janggut=True)
KP=Kaku(); g=sarung_xiphos(KP,LB=.46,gagang='gagang'); Z.telamon(KP,g,w=.0065)
S=Kaku(); dl,bl,HZ=aspis(S,R=.46,bibir=.055)
Z.ikut=dict(janggut='tunik')
T=Kaku(); b=dory(T,L_atas=1.32,bawah=-1.10,mata=.28,r=.0125)
Z.selesai(['sepatu','tunik','betis','zirah','helm','pedang','tombak','perisai'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0125,titik=(-.40,-.52,.225),lantai=b),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=HZ,r=.0082,hadap=65))
