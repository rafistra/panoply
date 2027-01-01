# Tentara bayaran Yunani Timur di Mesir sekitar 590 SM: helm Ionia, zirah linen, perisai Gorgon dari Karkemish
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/greek/kit.py').read(),'greek/kit.py','exec'))
Z=Zirah('ionia'); K=Z.K
AS='assets/site/armours/ionia/'; im=kanvas(128,128,'#e4dac2'); [garis(im,q,'#b9ab8c',2) for q in([(0,0),(1,0)],[(0,0),(0,1)],[(0,1),(1,1)],[(1,0),(1,1)])]; simpan_cat(im,AS+'quilt.jpg',aus=.1); meander(AS+'meander.jpg',dasar='#b5803c',garis_='#4a3016',n=8)
Z.bahan('besi','besi_tempa','perunggu','perunggu_terang','linen','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','gading','kulit_perisai','tali_pegangan','tepi_sepatu','gagang',relief_=dict(jenis='ubin',peta='relief.jpg',normal='relief_n.jpg',kuat=1.,logam=1,kasar=.38),khiton='linen #ece5d5',ungu='pita #5d3157',gading_linen='linen #e4dac2',merah='pita #96302a',biru='pita #2f4f86',merah_sabuk='pita #8f2f2a',bulu_putih='polos #e0dacb',bulu_putih2='polos #cfc6b2')
Z.sandal(naik=.034)
Z.baju('tunik','khiton',hem=-.915,leher=-.135,lengan=.12,longgar=.004,kibar=.046,lipat=.028,nl=13,tepi='ungu',tepi_w=.008,tepi_di=('hem','lengan'),ikat=-.60)
betis_hoplit(Z,y0=-1.060,y1=-1.480,lutut=.036,nu=33,nv=45)
linotoraks(Z,bahan='gading_linen',tepi='merah',panjang=.120,n=20,lapis=1)
F=Z.keliling_badan(-.60,-.40,.0006)      # jahitan kotak
for y in np.arange(-.575,-.400,.030): K.pipa('zirah__biru',F(np.linspace(-np.pi,np.pi,121)[:-1],0*np.arange(120)+y,.0004),.0007,True,ns=3)
for t in np.linspace(-np.pi,np.pi,33)[:-1]: y=np.linspace(-.590,-.412,14); K.pipa('zirah__biru',F(0*y+t,y,.0004),.0007,ns=3)
Z.sabuk('sabuk','merah_sabuk',y=-.596,w=.0240,ujung=.14)
H=Helm(Z,AX=.1010,AF=.1230,AB=.1270,Yb=.040,Yt=.172,pang=2.1,profil=[(0,1),(.18,1.02),(.40,.955),(.62,.80),(.80,.57),(.92,.34),(1,.03)]); H.kubah('perunggu_terang',gulung=0)
H.dinding_garis('perunggu_terang',[(180,.122),(150,.120),(128,.110),(112,.088),(104,.060),(98,.030),(90,.012),(70,.006),(50,.004),(20,.004),(0,.005)],lu=lambda t,d:np.clip((q_(t)-92)/24,0,1)*(-.022*np.exp(-((d-.062)/.024)**2)+.016*np.clip((d-.086)/.030,0,1)**1.6)); Fw=H.Fd; H.tepi_garis('perunggu_terang',jarak=.0045)
H.pipi('perunggu_terang',engsel='perunggu',panjang=.122,y0=.010,lebar_x=.0975,tengah=((0,.004),(.4,.022),(1,.030)),profil=((0,.026),(.10,.034),(.26,.036),(.34,.050),(.50,.054),(.80,.053),(.95,.048),(1,.040)),tepi='perunggu')
a=np.linspace(W(-66),W(66),61); f1=.02+.215*np.clip(1-np.abs(a)/W(66),0,1)**.8; nmV=H.tahap('dahi',20,[0,.02,.14])+'__perunggu_terang'; K.lembar(nmV,lambda t,v:H(t,np.interp(t,a,f1)*np.asarray(v),.0030),a,np.linspace(0,1,7),0.,.0014,lambda Q:Q-[0,.02,0]); [K.pipa(nmV,np.concatenate([H(a,f1*k,.0046),H(a[::-1],0*a+.004+.05*(1-k),.0046)]),w,True,ns=6) for k,w in((1.,.0017),(.84,.0010))]
hq=peta_tinggi(gorgon(kanvas_abu(384,384),ular=12),1.8); FH=lambda a,y,o:H(np.asarray(a)/.11,np.asarray(y)/H.LP,o); relief_di(K,nmV,FH,hq,0.,.0165,.030,.030,.0070,n=44,dasar=.0046)
nmL=H.tahap('hias',36,[0,-.02,.06])+'__perunggu_terang'
for sg in(1,-1):      # teratai di sisi kubah dan pita meander di tengkuk
    for k in range(-3,4): q=np.linspace(0,1,9); K.pipa(H.tahap('gambar',16,[0,.03,.06])+'__perunggu_terang',FH(sg*(.155+.030*np.sin(k*.36)*q**1.2),.045+.040*np.cos(k*.30)*q,.0008),np.array([.0010,.0016,.0020,.0022,.0022,.0019,.0015,.0010,.0005]),ns=4)
t=np.linspace(W(118),W(242),25); n=22; da=(t[-1]-t[0])/n
for i in range(n): a0=t[0]+i*da; u=np.array([0,0,.78,.78,.30,.30,.52])*da+a0; v=np.array([-.064,-.052,-.052,-.0615,-.0615,-.0565,-.0565])-.012; K.pipa(nmL,Fw((u-2*np.pi*(u>np.pi))*RH,v,.0010),.0009,ns=4) if (u>np.pi).all()==(u>np.pi).any() else None
H.jambul_sikat('bulu_putih',tinggi=.060,warna2='bulu_putih2',ekor=.24,alas='perunggu',n=540); tf,ff=H.garis_puncak(0.,.10,81); i=int(np.argmin(np.abs(H(tf,ff,0.)[:,2]-(H.CZ+.086)))); p=H(np.array([0.]),np.array([.50]),.004)[0]; kotak_=np.array([[-.010,0,0],[.010,0,0],[.010,.022,-.002],[-.010,.022,-.002]])+p; K.pipa(nmV,kotak_,.0016,True,ns=5); K.pipa(nmV,kotak_[[0,2]],.0012,ns=4); K.pipa(nmV,kotak_[[1,3]],.0012,ns=4); K.tambah(nmV,(kotak_-[0,0,.0008],np.tile([0,0,1.],(4,1)),np.array([[0,1,2],[0,2,3]])))
Z.rambut(janggut=True)
KP=Kaku(); g=sarung_xiphos(KP,LB=.50); Z.telamon(KP,g)
S=Kaku(); dl,bl,HZ=aspis(S,R=.35,dalam_=.055,bibir=.014,pang=2.,muka='perunggu',tangan=.240,jumbai=False,anyam=False); R1=.336; zf=lambda r:-.055*np.clip(np.asarray(r)/R1,0,1)**2; Fp=lambda a,r,o:np.stack([r*np.sin(a),r*np.cos(a),zf(r)+o],-1)
im=kanvas_abu(1400,1400); BT=[(.535,.045,'kelinci',20),(.630,.050,'anjing',20),(.725,.050,'kijang',20),(.820,.050,'kelinci',26),(.925,.062,'kuda',18)]
for r_,s_,jn,n_ in BT:
    for i in range(n_): a=2*np.pi*i/n_; jj=jn if jn!='anjing' or i%3 else 'kelinci'; hewan(im,(.5+r_/2*np.cos(a),.5-r_/2*np.sin(a)),s_*2.05,rot=np.degrees(a)-90,jenis=jj,balik=-1)
o=lukis(im)
for r_ in(.487,.583,.678,.773,.868,.982): [o.bulat((r_*np.cos(a),r_*np.sin(a)),.0085,210) for a in np.linspace(0,2*np.pi,int(r_*190))]
# muka perisai: bentuk besar Gorgon dari jala, ukiran halus (hewan, titik, ular) dari peta normal yang dihitung dari gambar tinggi yang sama
N_=1400; c_=(np.arange(N_)+.5)/N_*2-1; X_,Y_=np.meshgrid(c_,-c_); hb=peta_tinggi(im,1.0); gg=gorgon(kanvas_abu(900,900),ular=18); hg=peta_tinggi(gg,1.3); hk=peta_tinggi(gg,11.); dg=lambda x,y,h:np.where(np.hypot(x,y)<.478,h(np.clip(x/.476,-1,1),np.clip(y/.476,-1,1)),0.)
hh=.0032*hb(X_,Y_)*(np.hypot(X_,Y_)>.478)+.0150*(dg(X_,Y_,hg)-dg(X_,Y_,hk)); gy,gx=np.gradient(hh,2*R1/N_); n_=np.stack([-gx,-gy,1+0*gx],-1); n_/=np.linalg.norm(n_,axis=-1,keepdims=True); Image.fromarray(((n_*.5+.5)*255+.5).astype(np.uint8)).save(AS+'relief_n.jpg',quality=92)
cel=np.clip((N.gaussian_filter(hh,9)-hh)/.0030,0,1)[...,None]; w_=np.array([188,146,80.])*(1-cel)+np.array([92,66,34.])*cel; Image.fromarray(np.clip(w_,0,255).astype(np.uint8)).save(AS+'relief.jpg',quality=88)
a=np.linspace(0,2*np.pi,161); r=np.r_[.0005,np.linspace(.008,.168,26),np.linspace(.180,R1,16)]; A_,R_=np.meshgrid(a,r,indexing='ij'); x,y=R_*np.sin(A_)/R1,R_*np.cos(A_)/R1; S_=Fp(A_,R_,.0010+.0200*dg(x,y,hk)); m=kisi(S_); ok=m[1][:,2].sum()>0; n_=(m[1] if ok else -m[1]).reshape(S_.shape).copy(); n_[0]=n_[-1]=u_(n_[0]+n_[-1]); S.tambah('perisai__relief_',(m[0],n_.reshape(-1,3),m[2] if ok else m[2][:,::-1],np.stack([.5+.5*x,.5-.5*y],-1).reshape(-1,2)))
T=Kaku(); b=dory(T,L_atas=1.02,bawah=-1.10,mata=.27,r=.0125)
Z.ikut=dict(janggut='tunik')
Z.selesai(['sepatu','tunik','betis','zirah','sabuk','helm','pedang','tombak','perisai'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0125,titik=(-.40,-.52,.225),lantai=b),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=HZ,r=.0082,hadap=65))
