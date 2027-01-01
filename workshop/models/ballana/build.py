# Raja Nobadia dari Ballana sekitar tahun 430: mahkota, pedang, dan pelindung tangan dari makam 80; zirah kulit dan perisai dari makam 3 Qustul
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/africa/kit.py').read(),'africa/kit.py','exec'))
Z=Zirah('ballana'); K=Z.K
Z.bahan('perak','besi','tali_kulit','papan','tali_pegangan','kayu_tombak',linen_tunik='linen #e2d6bb',jalur='pita #4c2340',sol='kulit #b08d5c',tali_sandal='kulit #4a2d1a',zirah_kulit='kulit #4a281a',zirah_rusuk='kulit #5a3221',timah='perak #8f8f8c',kulit_sabuk='kulit #4a2c1a',garnet='polos #7c1a1c',akik='polos #a8452a',kuarsa='polos #ddd6c8',yaspis='polos #55623a',manik_putih='polos #e4ddcb',rambut_kepala='polos #15110e',muka=dict(jenis='ubin',peta='shield.jpg',kasar=.8),tepi_perisai='kulit #3c2216')
Z.baju('tunik','linen_tunik',hem=-1.060,lengan=.255,longgar=.0045,lengan_prof=[(0,.005),(.255,.020)],kibar=.050,lipat=.020,nl=9,leher=-.124,ikat=-.600)
for sg in(1,-1):
    for t0 in(0,180): Z.jalur('tunik','jalur',t0,sg*.085,.0165,-.200,-.600,off=.0010,teb=.0016,nv=24,nu=7); Z.jalur('tunik','jalur',t0,sg*.085,.0165,-.585,-1.046,off=.0034,teb=.0018,halus=(1.5,1.5),nv=28,nu=7)
Z.tambah_medan(('tunik__jalur',))
Z.sandal('sandal','sol','tali_sandal',tebal=.0055,lebih=.0050,jenis='jepit',lebar=.0090,ikat=1)
# zirah dada kulit: deretan tonjolan kecil, dua rusuk sejajar di leher dan lubang lengan
def tonjol(t,y): x=np.sin(t)*.17; z=np.cos(t)*.17; s=np.arctan2(x,z)*.155/.0125; r=y/.0115; cx=(s+.5*(np.floor(r)%2))%1-.5; cy=r%1-.5; return .0034*np.clip(1-(cx**2+cy**2)*3.2,0,1)
Z.baju('zirah','zirah_kulit',hem=-.655,lengan=0.,tebal=.0070,jarak=.0032,longgar=.0035,kibar=.008,lipat=.001,leher=-.160,dekolte=.110,leher_lebar=.030,kerut=0,tepi='zirah_rusuk',tepi_w=.009,tepi_di=('leher','hem','lengan'))
for t0 in(0.,180.): Z.lempeng_badan('zirah','zirah_kulit',lambda v:np.interp(v,[0,.18,.30,1],[.100,.120,.150,.165]),-.262 if t0==0 else -.215,-.632,t0=t0,ruang=.0014,teb=.0030,tepi=.0022,jns_tepi='zirah_rusuk',relief=lambda x,v:(lambda s,r:.0042*np.clip(1-(((s+.5*(np.floor(r)%2))%1-.5)**2+(r%1-.5)**2)*3.4,0,1))(x/.0128,v*.37/.0118),nu=83 if t0==0 else 61,nv=85 if t0==0 else 63,halus=(4.,4.))
for dy,dr in((0,0),(.016,.016)): Z.tali_sudut('zirah','zirah_rusuk',[(-62,-.190-dy*.4),(-40,-.214-dy),(-18,-.238-dy),(0,-.244-dy),(18,-.238-dy),(40,-.214-dy),(62,-.190-dy*.4)],w=.0078,teb=.0050,off=.0020)
for y in(-.36,-.46,-.56):
    for sg in(1,-1): Z.tali_sudut('zirah','tali_kulit',[(sg*80,y),(sg*92,y-.004),(sg*104,y)],w=.0070,teb=.0026,off=.0022)
T6=TabungBadan(np.minimum(Z.B,.2),Z.lo,Z.h,Z.CZ,-.66,-.60,.0012,None,None); t=np.linspace(-np.pi,np.pi,45)[:-1]; Pt=np.stack([T6.r(t,0*t-.645)*np.sin(t),0*t-.645,Z.CZ+T6.r(t,0*t-.645)*np.cos(t)],1); N_=np.stack([np.sin(t),0*t,np.cos(t)],1); paku(K,'zirah__timah',Pt,N_,.0048,.0022)
Z.tambah_medan(('zirah',)); Z.sabuk('sabuk','kulit_sabuk',y=-.600,w=.0200,tebal=.0036,logam='perak',ujung=.10)
# pedang pendek berujung miring di dalam sarung perak berpola
LB=.300; KP=Kaku(); g=sarung_pedang(KP,LB,[(0,.0165),(.9,.0160),(1,.0140)],kulit='perak',logam='perak',gelang=(.20,),nm='pedang',gelang_h=.005,ujung=.02,lebih=.0042,tt=.0078,cincin=False); rg=np.random.default_rng(3)
for s in(1,-1):
    for i in range(9):
        for sx in(-1,1): e=np.linspace(0,1,13); c=np.array([sx*.0088,.066+.027*i,s*.0084]); r=.0066*(1-.62*e); KP.pipa('pedang__timah',c+np.stack([sx*r*np.cos(e*7.5),r*np.sin(e*7.5),0*e],1),.0012,ns=5)
[KP.pipa('pedang__manik_putih',np.stack([.0218*np.cos(a_),0*a_+y,.0088*np.sin(a_)],1),.0021,True,ns=5) for a_ in[np.linspace(0,2*np.pi,25)[:-1]] for y in(.030,.0345,.039)]
KP.loft('pedang__perak',[-.098,-.094,-.084,-.074,-.064,-.054,-.044,-.034,-.024,-.014,-.004,.006,.014],0.,[.0150,.0165,.0140,.0162,.0138,.0160,.0136,.0160,.0136,.0160,.0145,.0165,.0165],[.0095,.0108,.0094,.0104,.0092,.0102,.0092,.0102,.0092,.0102,.0095,.0102,.0100],nj=18,pang=2.6); KP.bola('pedang__garnet',[0,-.099,0],.0098,(1,.5,.75),2)
Z.gantung(KP,g if len(g)>1 else [g[0]],sisi=1,pit=(66,74,82),yaw=(-8,0,8),zz=(.0,.03,.06))
Z.kalung_manik('perhiasan','akik',y=-.150,r=.0052,n=2,jarak=.014,turun=.040,jns=['akik','kuarsa','akik','yaspis']); Z.gelang('perhiasan','perak','hasta',.205,n=1,r=.0058,sisi='kanan')
# pelindung tangan pemanah: dua sayap perak di punggung tangan kiri
T_,ke_,_=Z.di_anggota('hasta',.170,.250,.0030); K2=Kaku()
def sayap(u,v): u,v=np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float)); return T_(-1.25*u,.006+.066*v,.0016+.0030*np.sin(np.pi*v))
u=np.linspace(-1,1,33); v=np.linspace(0,1,15); K2.lembar('pelindung_tangan__perak',lambda a,b:sayap(a*(.30+.70*np.sin(np.pi*np.clip(np.asarray(b)*.86+.08,0,1))**.6),b),u,v,0.,.0016,lambda Q:T_.luar(Q)); [K2.pipa('pelindung_tangan__perak',sayap(s*k*(.30+.70*np.sin(np.pi*np.clip(v*.86+.08,0,1))**.6),v)+T_.luar(sayap(s*k*.8,v))*.02,.0011,ns=5) for s in(1,-1) for k in(.72,.97)]; [K2.pipa('pelindung_tangan__tali_kulit',T_(np.linspace(-np.pi,np.pi,41)[:-1],0*np.linspace(0,1,40)+x,.0010),.0022,True,ns=6) for x in(.016,.060)]; Z.pasang_anggota(K2,'hasta_','kiri')
# mahkota perak makam 80
Z.rambut(janggut=True); Z.rambut_keriting(tebal=.0080,tinggi=.002,ikal=.0022,n=10000,nm='ikal')
H=Helm(Z,AX=.0960,AF=.1090,AB=.1140,Yb=.046,Yt=.136,pang=2.1,profil=[(0,1),(.5,1.01),(1,1.02)]); q=H.tahap('mahkota',10,(0,.14,0)); a=np.linspace(0,2*np.pi,145)[:-1]; C=lambda t,f,o=0.:(lambda t,f,o:(lambda r:np.stack([r*np.sin(t),.046+.010*np.cos(t)+.086*f,-.003+r*np.cos(t)],-1))(H.Re(t)*(1+.01*f)+o))(*np.broadcast_arrays(np.asarray(t,float),np.asarray(f,float),np.asarray(o,float)))
K.lembar(f'{q}__perak',C,np.linspace(0,2*np.pi,121),np.linspace(0,1,9),0.,.0018,lambda Q:Q*[1,0,1])
for f in(0.,1.): K.pipa(f'{q}__perak',C(a,f,.0010),.0036,True,ns=8)
for f in(.16,.84): [K.bola(f'{q}__perak',C(x,f,.0022),.0046,(1,1,1),1) for x in np.linspace(0,2*np.pi,57)[:-1]]
for x in np.linspace(0,2*np.pi,19)[:-1]:      # elang bermahkota yang timbul
    n=np.array([np.sin(x),0,np.cos(x)]); s=np.array([np.cos(x),0,-np.sin(x)]); p=C(x,.46,.0022); K.pipa(f'{q}__perak',np.array([p+[0,-.016,0],p+[0,-.004,0]+n*.002,p+[0,.008,0]+n*.001]),np.array([.0026,.0058,.0036]),ns=7); K.bola(f'{q}__perak',p+[0,.0125,0]+s*.001+n*.002,.0042,(1,1,1),1); K.pipa(f'{q}__perak',np.array([p+[0,.016,0],p+[0,.0235,0]+n*.001]),np.array([.0030,.0016]),ns=6); [K.pipa(f'{q}__perak',np.array([p+s*k*.004+[0,.005,0],p+s*k*.0088+[0,-.002,0],p+s*k*.0074+[0,-.016,0]]),np.array([.0016,.0026,.0010]),ns=5) for k in(1,-1)]
for x in np.linspace(.36,2*np.pi-.36,15):      # kobra bercakram di tepi atas
    n=np.array([np.sin(x),0,np.cos(x)]); p=C(x,1.,.0006); K.pipa(f'{q}__perak',np.array([p,p+[0,.010,0]+n*.0016,p+[0,.022,0]-n*.0008,p+[0,.032,0]+n*.0030]),np.array([.0036,.0072,.0056,.0030]),ns=8); K.bola(f'{q}__perak',p+[0,.0325,0]+n*.0052,.0040,(1,1,1),1); K.bola(f'{q}__perak',p+[0,.0415,0]+n*.0020,.0068,(.9,1,.9),2)
p=C(0.,.72,.004); K.bola(f'{q}__perak',p+[0,0,.008],.0150,(.85,1,1.05),2); K.bola(f'{q}__perak',p+[0,-.008,.022],.0092,(.8,.8,1.2),2); K.bola(f'{q}__garnet',p+[0,.010,.0195],.0042,(.8,1.2,.6),1); e=np.linspace(0,1,16)
for sg in(1,-1): r=.0135*(1-.45*e); K.pipa(f'{q}__perak',p+np.stack([sg*(.011+.007*e),.004+r*np.sin(1.2+e*5.2),.006-r*np.cos(1.2+e*5.2)],1),.0038*(1-.55*e),ns=7); K.bola(f'{q}__garnet',p+[sg*.0078,.002,.019],.0024,(1,1,1),1)
B0=C(0.,1.,0.)+[0,.0,.002]; K.pipa(f'{q}__perak',np.array([p+[0,.012,.004],B0+[0,.012,.004],B0+[0,.030,0]]),.0052,ns=8); L=lambda x,y:B0+np.array([x,y,0.])
ke=lambda Q:np.stack([B0[0]+Q[:,0],B0[1]+Q[:,1],B0[2]+Q[:,2]],1); th=np.linspace(-1.30,1.30,25); luar=[(.066*np.sin(x),.082-.060*np.cos(x)) for x in th]; dlm=[(.060*np.sin(x)*.96,.094-.046*np.cos(x)) for x in th[::-1]]; keping(K,f'{q}__perak',luar+dlm,-.0022,.0022,ke,.0016)
[K.bola(f'{q}__garnet',L(.061*np.sin(x),.0865-.0520*np.cos(x))+[0,0,.0026],.0044,(1,1,.6),1) for x in np.linspace(-1.05,1.05,9)]
keping(K,f'{q}__perak',[(-.034,.052),(.034,.052),(.030,.090),(.022,.140),(.018,.176),(.0,.184),(-.018,.176),(-.022,.140),(-.030,.090)],-.0026,.0026,ke,.0018); [K.pipa(f'{q}__perak',np.array([L(sg*x0,.060),L(sg*x1,.172)])+[0,0,.0030],np.array([.0030,.0018]),ns=6) for sg in(1,-1) for x0,x1 in((.004,.0025),(.020,.0115))]; K.bola(f'{q}__garnet',L(0,.076)+[0,0,.0032],.0135,(1,1,.45),3); K.pipa(f'{q}__perak',L(0,.076)+np.stack([.0150*np.cos(a[::6]),.0150*np.sin(a[::6]),0*a[::6]+.0030],1),.0018,True,ns=6)
for x,y in((-.017,.178),(.017,.178),(-.026,.132),(.026,.132)): K.bola(f'{q}__akik',L(x,y)+[0,0,.0032],.0070,(1,1,.8),2); K.pipa(f'{q}__perak',L(x,y)+np.stack([.0078*np.cos(a[::8]),.0078*np.sin(a[::8]),0*a[::8]+.0020],1),.0016,True,ns=5)
for sg in(1,-1): K.pipa(f'{q}__perak',np.array([L(sg*.030,.060),L(sg*.046,.082),L(sg*.040,.104),L(sg*.046,.120)])+[0,0,.001],np.array([.0024,.0044,.0044,.0022]),ns=7); K.bola(f'{q}__perak',L(sg*.046,.126)+[0,0,.001],.0052,(1,1,.7),1)
# tombak berbilah lebar 195 cm
T=Kaku(); tongkat(T,'tombak',-1.060,.300,.0125,.0120,bahan='kayu_tombak'); T.loft('tombak__perak',[.120,.123,.280,.300],0.,[.0130,.0145,.0135,.0120],[.0130,.0145,.0135,.0120],nj=14); T.loft('tombak__perak',[.296,.300,.318,.340,.346],0.,[.0145,.0185,.0140,.0175,.0120],[.0145,.0185,.0140,.0175,.0120],nj=16); T.loft('tombak__besi',[-1.114,-1.10,-1.060,-1.055],0.,[.0006,.0045,.0105,.0100],[.0006,.0045,.0105,.0100],nj=10)
e=np.linspace(0,1,34); w=np.interp(e,[0,.03,.08,.14,.20,.30,.80,.93,.985,1],[.010,.026,.034,.032,.0245,.0240,.0235,.0190,.0080,.0006]); y=.340+.500*e; keping(T,'tombak__besi',[(a_,b) for a_,b in zip(w,y)]+[(-a_,b) for a_,b in zip(w[::-1],y[::-1])],-.0022,.0022,lambda Q:Q,.0016); T.pipa('tombak__besi',np.array([[0,.34,0],[0,.80,0]]),np.array([.0052,.0010]),ns=8)
# perisai kulit bundar 70 cm bercap pilin
im=kanvas(900,900,(92,58,36)); d=ImageDraw.Draw(im); W_=im.size[0]; rng=np.random.default_rng(6)
for _ in range(60000): x,y=rng.uniform(0,W_,2); k=int(rng.normal(0,9)); d.ellipse([x-2,y-2,x+2,y+2],fill=(92+k,58+k,36+k))
for i in range(-9,10):
    for j in range(-9,10):
        x0,y0=W_/2+(i+.5*(j%2))*W_*.066,W_/2+j*W_*.057; R0=np.hypot(x0-W_/2,y0-W_/2)
        if R0<W_*.455 and R0>W_*.09: th=np.linspace(0,11,40); r=W_*.026*(1-th/13); pt=[(x0+a_*np.cos(b+i),y0+a_*np.sin(b+i)) for a_,b in zip(r,th)]; d.line([(u+3,v+3) for u,v in pt],fill=(124,84,54),width=7); d.line(pt,fill=(50,29,18),width=7)
for r in(.475,.468): d.ellipse([W_*(.5-r),W_*(.5-r),W_*(.5+r),W_*(.5+r)],outline=(48,28,17),width=7)
simpan_cat(im,AS(Z)+'shield.jpg',aus=.2,seed=4)
S=Kaku(); R_=.350; SF=bundar(R_,.045); perisai_papan(S,SF,TK=.008,nu=41,nv=41,rt=.0060,pegang=('tengah',-.046),paku_pegang=False,uv=lambda u,v:(lambda p:np.stack([.5+p[...,0]/(2*R_),.5-p[...,1]/(2*R_)],-1))(SF(u,v)))
bubut(S,'perisai__tepi_perisai',np.array([0,.004,.014,.040,.080,.112,.118]),np.array([.046,.044,.030,.020,.0115,.0045,.0004]),32,R=np.array([[1.,0,0],[0,0,-1.],[0,1.,0]]),T=np.array([0,0,0.]))
dl,bk=dalam_dari(SF); Z.ikut=dict(janggut='helm',ikal='helm')
Z.selesai(['tunik','sandal','zirah','sabuk','pedang','perhiasan','pelindung_tangan','helm','tombak','perisai'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0125,titik=(-.40,-.52,.215),lantai=-1.118),perisai=dict(K=S,dalam=dl,belakang=bk(.008),HZ=[0,0,-.046],r=.0094))
