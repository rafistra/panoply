# Ras Makonnen Wolde Mikael menurut foto Lafayette 1902; perisai, pedang, dan sarung menurut benda sezaman
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/africa/kit.py').read(),'africa/kit.py','exec'))
Z=Zirah('ethiopia'); K=Z.K
Z.bahan('besi','kuningan','emas','perak','kulit_sabuk','tali_kulit','tali_pegangan',katun_putih='katun #e8e1cf',sutra_kemeja='sutra #d2c49e',jalur_sutra='sutra #b5a273',sutra_pinggang='sutra #e6dcc2',beledu='beludru #4a1420',lapis_sutra='sutra #2d5f62',sulam='pita #c19a4a',lidah=dict(jenis='ubin',peta='lappet.jpg',kasar=.9,dua=True),rambut_kepala='polos #16120f',surai='rambut #a37c48',surai_gelap='rambut #6a4c2c',putih='linen #ece6d8',sarung_merah='kulit #7a2a22',kayu_gagang='kayu #7a4528',papan='kulit #6a4a31',tepi_perisai='perak #b6a06a',muka=dict(jenis='ubin',peta='shield.jpg',kasar=.55))
Z.celana('celana','katun_putih',bawah=-1.560,prof=((-.72,.012),(-.95,.022),(-1.15,.018),(-1.32,.009),(-1.48,.0045),(-1.57,.0025)),gombrong=.006,lipat=.006)
Z.baju('kemeja','sutra_kemeja',hem=-1.255,lengan=ALL-.012,longgar=.004,lengan_prof=[(0,.006),(.25,.010),(ALL-.10,.007),(ALL,.002)],kibar=.050,lipat=.020,nl=11,leher=-.116,tepi='jalur_sutra',tepi_w=.012,tepi_di=('hem','lengan'))
Z.sabuk('ikat_pinggang','sutra_pinggang',y=-.560,w=.060,tebal=.0060,ujung=0); Z.sabuk('ikat_pinggang','kulit_sabuk',y=-.585,w=.030,tebal=.0040,ujung=0,keping=0)
for t in range(-60,61,15): Z.jimat('ikat_pinggang','kulit_sabuk',[(t,-.585,.0155,.0235)],tb=.0120)
# lembd: jubah bahu beledu, lidah kain bersulam di depan dan punggung
im=kanvas(340,980,(74,20,32)); d=ImageDraw.Draw(im); W_,H_=im.size; ps=(206,166,84); rng=np.random.default_rng(3); px=lambda x,y:(W_*x,H_*y)
for _ in range(26000): x,y=rng.uniform(0,W_),rng.uniform(0,H_); k=int(rng.normal(0,6)); d.point([x,y],fill=(74+k,20+k,32+k))
for x in(.055,.945): d.line([px(x,0),px(x,1)],fill=ps,width=16); [d.ellipse([W_*(x+(.055 if x<.5 else -.055))-9,y-9,W_*(x+(.055 if x<.5 else -.055))+9,y+9],fill=ps) for y in range(10,H_,34)]
e=np.linspace(.02,.72,200); d.line([px(.5+.10*np.sin(y*30),y) for y in e],fill=ps,width=10)
for i,y in enumerate(np.linspace(.05,.70,20)): sg=1 if i%2 else -1; x0=.5+.10*np.sin(y*30); d.line([px(x0,y),px(x0+sg*.12,y-.016),px(x0+sg*.20,y-.008)],fill=ps,width=8); d.ellipse([W_*(x0+sg*.21)-15,H_*(y-.008)-15,W_*(x0+sg*.21)+15,H_*(y-.008)+15],fill=ps)
for cy in(.715,.905):      # dua bulatan di ujung lidah, seperti di foto Ras Makonnen
    for r,w in((.40,12),(.30,7),(.13,9)): d.ellipse([W_*(.5-r),H_*(cy-r*.20),W_*(.5+r),H_*(cy+r*.20)],outline=ps,width=w)
    for a in np.arange(12)*np.pi/6: d.line([(W_*(.5+.17*np.cos(a)),H_*(cy+.034*np.sin(a))),(W_*(.5+.27*np.cos(a)),H_*(cy+.054*np.sin(a)))],fill=ps,width=7)
simpan_cat(im,AS(Z)+'lappet.jpg',aus=.12,seed=4); uv_=lambda a,v:np.stack([np.asarray(a)*.5+.5,np.asarray(v)],-1); cuping=lambda a:-.070*np.abs(np.sin(np.pi*np.clip(a,-1,1)))**.7
Z.tambah_medan(('ikat_pinggang',)); lidah_=lambda v:np.interp(v,[0,.25,.52,.60,.70,.79,.815,.84,.91,.96,.985,1],[.074,.066,.046,.050,.060,.046,.040,.046,.058,.044,.026,.006])
for t0,y1 in((21,-.625),(-21,-.625),(158,-.585),(-158,-.585)): Z.celemek('lembd','lidah',y0=-.200,y1=y1,t0=t0,lebar=lidah_,tebal=.0040,ruang=.0040,lipat=.0010,sudut=8,uv=uv_,nv=61,tepi=None)
Z.tambah_medan(('lembd',)); Z.jubah('lembd','beledu',y1=-.310,y0=-.128,profil=([.128,.20,.25,.31],[171,172,170,166]),tebal=.0046,ruang=.006,lipat=.003,nl=7,kembang=0.,tepi='sulam',tepi_w=.010,tepi_teb=.0016,batas=.285)
Z.kalung('lembd','beledu',y=-.131,r=.0095,miring=.002,ruang=-.0025); Z.tambah_medan(('lembd',))
# lempeng perak berjalur di dada menutup belahan jubah; kemiringannya mengikuti dada
VL=np.concatenate([np.asarray(m_[0]) for D_ in(Z.J,K.hasil()) for n_,m_ in D_.items() if n_.startswith('lembd')]); zm=lambda y:float(VL[(np.abs(VL[:,0])<.030)&(np.abs(VL[:,1]-y)<.012)][:,2].max()); z1,z2=zm(-.170),zm(-.228); ml=(z1-z2)/.058; letak=lambda q:q+np.stack([0*q[:,0],0*q[:,0]-.199,z1+(q[:,1]-.029)*ml+.0012],1)
keping(K,'lembd__perak',bulatkan(.050,.064,.004),0.,.0034,letak,.0012); [keping(K,'lembd__emas',bulatkan(.0042,.056,.0015),.0030,.0052,lambda q,dx=dx:letak(q+[dx,0,0]),.0008) for dx in(-.018,-.009,0,.009,.018)]
Z.rambut(janggut=True)
F,KL=Z.pita_wajah('perak',phi=116,g0=.006,g1=.050,o=.0052,teb=.0018,nm='pita',urut=6,geser=(0,.02,.12),nu=97,nv=9); Z.pita_wajah('putih',phi=119,g0=-.004,g1=.012,o=.0036,teb=.0016,nm='kain_dahi',urut=7,geser=(0,.02,.10))
for v,b,r,n in((.06,'emas',.0024,64),(.94,'emas',.0024,64)): p=F(np.linspace(-1,1,n*2),v); K.pipa(f'kabuto_pita__{b}',p+KL.n(p)*.002,r,ns=6)
for i,a in enumerate(np.linspace(-.95,.95,23)): p=F(a,.5); n=KL.n(p[None])[0]; paku(K,'kabuto_pita__emas',(p+n*.0018)[None],n[None],.0085,.0034); K.bola('kabuto_pita__perak',p+n*.0062,.0032,(1,1,1),1); q=F(a,1.02); nq=KL.n(q[None])[0]; paku(K,'kabuto_pita__emas',(q+nq*.004)[None],u_(nq+[0,.5,0])[None],.0070,.0030)
for a in np.linspace(-.97,.97,61): p=F(a,.01); n=KL.n(p[None])[0]; K.pipa('kabuto_pita__emas',np.stack([p+n*.003,p+n*.0055+[0,-.006,.001],p+n*.0055+[0,-.012,.001]]),np.array([.0012,.0016,.0026]),ns=5)
Z.surai('surai',n=1700,phi=(-122,122),g=(.040,.072),panjang=lambda p:np.interp(np.abs(p),[0,50,90,122],[.160,.175,.165,.120]),keluar=1.,naik=.28,maju=.06,jatuh=.26,r=.0011,o=.0040,bahan2='surai_gelap',isi2=.28,nm='surai',urut=4)
# shotel di tangan kanan; sarungnya di pinggul kanan
RC=.400; LB=.560
def shotel(T):
    e=np.linspace(0,1,44); a=e*LB/RC*1.18; lr=.10; x=np.where(e<.16,0.,-RC*(1-np.cos(np.clip(a-.19,0,9)))); y=.016+np.where(e<.16,e*LB*1.18,.16*LB*1.18+RC*np.sin(np.clip(a-.19,0,9))); d=u_(np.stack([np.gradient(x),np.gradient(y)],1)); n=np.stack([-d[:,1],d[:,0]],1); w=np.interp(e,[0,.1,.5,.85,1],[.0135,.0130,.0150,.0110,.0006]); Pt=np.vstack([np.stack([x,y],1)-n*w[:,None],(np.stack([x,y],1)+n*w[:,None])[::-1]]); keping(T,'shotel__besi',[tuple(q) for q in Pt],-.0019,.0019,lambda q:q,.0013); T.pipa('shotel__besi',np.stack([x,y,0*x],1),.0034*np.interp(e,[0,.9,1],[1,.6,.1]),ns=6)
    T.loft('shotel__kayu_gagang',[-.066,-.062,-.050,-.030,.0,.030,.046,.056,.058],0.,[.0230,.0250,.0235,.0135,.0115,.0135,.0225,.0240,.0220],[.0110,.0125,.0120,.0100,.0095,.0100,.0118,.0120,.0105],nj=18,pang=2.8); T.loft('shotel__kuningan',[-.084,-.080,-.068,-.066],0.,[.0060,.0120,.0170,.0150],[.0050,.0090,.0110,.0095],nj=16)
T=Kaku(); H2=Kaku(); shotel(H2)
for n,m in H2.hasil().items(): T.tambah(n,(m[0]+np.where(n.endswith('__besi'),1,0)*np.array([0,.040,0]),)+tuple(m[1:]))
KP=Kaku(); g=sarung_pedang(KP,LB,[(0,.0190),(.5,.0200),(.85,.0150),(1,.0070)],RC=.380,kulit='sarung_merah',logam='sarung_merah',gelang=(.08,),nm='sarung_shotel',ujung=.02,lebih=.0040,tt=.0078,cincin=False); q=RC*0+.380; aa=(LB+.014)/q; KP.bola('sarung_shotel__kuningan',[-q*(1-np.cos(aa)),.020+q*np.sin(aa),0],.0110,(1,1,1),2); Z.gantung(KP,g,sisi=-1,pit=(20,30,40),yaw=(-8,0,8),zz=(.0,.03,.06),tali='tali_kulit')
# perisai gasha 52 cm: beledu biru tua, hiasan perak berlapis emas
R_=.260; im=kanvas(960,960,(22,26,48)); d=ImageDraw.Draw(im); W_=im.size[0]; c0=W_/2; em,eg,pr=(178,146,82),(112,88,46),(196,192,182); rng=np.random.default_rng(5); cin=lambda f0,f1,c:[d.ellipse([c0-f*c0]*2+[c0+f*c0]*2,outline=c,width=2) for f in np.linspace(f0,f1,int((f1-f0)*c0/1.5)+2)]
def pel(f0,f1,a,w0,w1,c,g=eg):
    ca,sa=np.cos(a),np.sin(a); Pt=[(c0+c0*(f*ca-s*sa),c0+c0*(f*sa+s*ca)) for f,s in((f0,-w0),(f1,-w1),(f1,w1),(f0,w0))]; d.polygon(Pt,fill=c,outline=g); m=[(np.array(p)+np.array([c0+c0*(f0+f1)/2*ca,c0+c0*(f0+f1)/2*sa])*.45)/1.45 for p in Pt]; d.line([tuple(v) for v in m+[m[0]]],fill=g,width=5); [d.ellipse([v[0]-5,v[1]-5,v[0]+5,v[1]+5],fill=pr) for v in m]
cin(.49,.54,em); cin(.885,.925,em); [d.ellipse([c0+c0*f*np.cos(a)-6,c0+c0*f*np.sin(a)-6,c0+c0*f*np.cos(a)+6,c0+c0*f*np.sin(a)+6],fill=pr) for f,n in((.515,40),(.905,64)) for a in np.arange(n)*2*np.pi/n]
for i in range(8): a=i*np.pi/4; pel(.56,.87,a,.060,.075,em)
for i in range(8):
    a=(i+.5)*np.pi/4; pel(.74,.87,a,.050,.100,em); x,y=c0+c0*.655*np.cos(a),c0+c0*.655*np.sin(a); r=.052*c0; Pt=[(x+r*np.cos(b)*(1.5 if np.cos(b)<0 else 1)*np.cos(a)-r*np.sin(b)*np.sin(a),y+r*np.cos(b)*(1.5 if np.cos(b)<0 else 1)*np.sin(a)+r*np.sin(b)*np.cos(a)) for b in np.linspace(0,6.283,25)]; d.polygon(Pt,fill=pr,outline=em)
for i in range(16): a=(i+.5)*np.pi/8; x,y=c0+c0*(.64 if i%2 else .79)*np.cos(a),c0+c0*(.64 if i%2 else .79)*np.sin(a); d.ellipse([x-26,y-26,x+26,y+26],fill=em,outline=eg,width=5); d.ellipse([x-9,y-9,x+9,y+9],fill=pr)
for sy in(-1,1):
    for sx in(-1,0,1): x,y=c0+sx*.15*c0,c0+sy*.33*c0; d.rectangle([x-.065*c0,y-.045*c0,x+.065*c0,y+.045*c0],fill=em,outline=eg,width=6); d.ellipse([x-12,y-12,x+12,y+12],fill=pr)
simpan_cat(im,AS(Z)+'shield.jpg',aus=.12,seed=8)
def SF(u,v):
    u,v=np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float)); a=np.arctan2(u,v)+0.; r=np.maximum(np.abs(u),np.abs(v)); z=np.interp(r,[0,.16,.20,.50,.90,.97,1],[.120,.112,.108,.070,.010,.002,.006]); return np.stack([R_*r*np.sin(a),R_*r*np.cos(a),z],-1)
S=Kaku(); perisai_papan(S,SF,TK=.006,nu=57,nv=57,rt=.0055,pegang=('tengah',-.040),paku_pegang=False,uv=lambda u,v:(lambda p:np.stack([.5+p[...,0]/(2*R_),.5-p[...,1]/(2*R_)],-1))(SF(u,v))); S.bola('perisai__perak',[0,0,.114],.043,(1,1,.55),3); S.bola('perisai__emas',[0,0,.136],.012,(1,1,.7),2); dl,bk=dalam_dari(SF)
Z.ikut=dict(janggut='helm',rambut='helm')
Z.selesai(['celana','kemeja','ikat_pinggang','lembd','helm','sarung_shotel','shotel','perisai'],'helm',kanan=dict(K=T,grup='shotel',nama='shotel',r=.0120,titik=(-.37,-.55,.24),poros=(-.10,1,.45)),perisai=dict(K=S,dalam=dl,belakang=bk(.006),HZ=[0,0,-.040],r=.0098))
