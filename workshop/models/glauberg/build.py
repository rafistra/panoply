# Pemimpin Kelt Glauberg, Hessen, abad ke-5 SM: patung batu "Keltenfuerst" (mahkota daun, zirah berpanel, perisai kecil lonjong, pedang) dan isi makam 1 (torc emas, tombak)
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/greek/kit.py').read(),'greek/kit.py','exec'))
exec(compile(open('/home/claude/zirah/bengkel/europe/bronze.py').read(),'europe/bronze.py','exec'))
Z=Zirah('glauberg'); K=Z.K
Z.bahan('perunggu','perunggu_terang','emas','besi','besi_tempa','linen','linen_putih','kulit_sabuk','tali_kulit','kulit_sepatu','tepi_sepatu','sol','papan','tali_pegangan','gagang','kayu_tombak','rambut_kepala',wol_celana='wol #46566b',wol_tunik='wol #b58a45',kulit_zirah='kulit #7b4526',tepi_zirah='kulit #4a2a1a',kulit_daun='kulit #6b4a2a',muka='kulit #96613a',tepi_perisai='kulit #5a3520')
Z.celana('celana','wol_celana',bawah=-1.572,prof=((-.72,.006),(-.95,.008),(-1.10,.006),(-1.20,.004),(-1.55,.003)),tebal=.0062,lipat=.0020)
Z.sepatu('sepatu','kulit_sepatu',tinggi=.040,tepi='tepi_sepatu')
Z.baju('tunik','wol_tunik',hem=-.800,leher=-.138,lengan=.060,longgar=.002,lengan_prof=[(0,.003),(.06,.005)],kibar=.012,lipat=.006,ikat=-.60,cekik=.006,tepi='linen',tepi_w=.008,tepi_di=('hem','lengan'))
# zirah: linen berlapis dan kulit; panel bahu bertangga di depan, kelopak daun di punggung, baris kotak di pinggang, rumbai pendek
A_=Cangkang.ATAS; h6=lambda g:halus_garis(g,6); bw=-.300
Z.pteruges('zirah','kulit_zirah',y0=-.590,panjang=.082,n=44,lapis=1,isi=.93,teb=.0034,kembang=.004)
gd=h6([(0,bw),(.176,bw),(.176,bw),(.176,-.112),(.176,-.112),(.160,-.075),(.142,-.010),(.138,.070),(.144,.160),(.152,A_),(.152,A_)]); gb=h6([(0,bw),(.166,bw),(.166,bw),(.166,-.112),(.166,-.112),(.148,-.080),(.128,-.015),(.122,.070),(.134,.160),(.152,A_),(.152,A_)])
Cd,Cb=zirah_cangkang(Z,'zirah','linen_putih',gd,gb,leher=(.078,-.172,-.134),kembang=.004,y_bawah=-.60,kerah=0.,teb=.0042,rr=.0026,tepi='tepi_zirah',medan=False,ruang=.005,h=.0085); Fd,Fb=luar_teb(Cd,.0042),luar_teb(Cb,.0042)
nk='zirah__kulit_zirah'; nt='zirah__tepi_zirah'
def panel(F,g,b='kulit_zirah',teb=.0024,rim='tepi_zirah',rr=.0013,h=.007): lembar_garis(K,f'zirah__{b}',lambda x,s,o=0.:F(x,s,np.asarray(o,float)+.0002),g,teb=teb,luar=Cd.luar if F is Fd else Cb.luar,rim=f'zirah__{rim}' if rim else None,rr=rr,h=h)
# depan: panel dari bahu ke dada, tepi bawah berundak
for s in(1,-1):
    und=[(.030,.060),(.030,.018),(.052,.018),(.052,-.008),(.076,-.008),(.076,-.034),(.100,-.034),(.100,-.058),(.126,-.058),(.126,-.078),(.146,-.078)]
    atas=[(.1385,-.020),(.1345,.070),(.1400,.160),(.1470,A_-.010),(.092,A_-.010),(.0875,.215)]
    dalam=[(.064,.178),(.046,.135),(.034,.095)]
    panel(Fd,np.array(und+atas+dalam)*[s,1],h=.0085); g2=np.array(und)+[0,-.013]; g2[:,0]-=.0; K.pipa(nt,(lambda p:Fd(p[:,0]*s,p[:,1],.0006))(isi_jarak(g2[1:],.006)),.0013,ns=5)
# belakang: pelat bahu melengkung, garis tengah, kelopak daun bersusun
for s in(1,-1):
    panel(Fb,np.array([(.006,.190),(.006,.150),(.040,.118),(.080,.108),(.112,.118),(.1195,.130),(.1310,.165),(.1470,A_-.010),(.098,A_-.010),(.060,.208)])*[s,1])
def kelopak(F,c,rot=0,L=.102,w=.0255):      # kelopak daun runcing bertepi gelap, tersusun berselang seperti di punggung patung
    e=np.linspace(0,np.pi,11); x=w*np.sin(e)**1.75; tp=np.r_[np.c_[x,-L/2*np.cos(e)],np.c_[-x[1:-1],L/2*np.cos(e[1:-1])]]; a=W(rot); R=np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]]).T; panel(F,tp@R+c,'linen',.0022,rr=.0017,h=.012)
for sy in(.052,-.048,-.148):
    kelopak(Fb,(0,sy)); [kelopak(Fb,(s*.096,sy),L=.096,w=.0215) for s in(1,-1) if sy<0]
for s in(1,-1):
    kelopak(Fb,(s*.100,.060),s*-4,L=.076,w=.019); [kelopak(Fb,(s*.048,sy)) for sy in(.002,-.098)]; kelopak(Fb,(s*.048,.078),s*-4,L=.050,w=.020); kelopak(Fb,(s*.048,-.176),L=.050,w=.020)
# baris kotak di pinggang, depan dan belakang
def kotak(F,x,s,w,h): panel(F,[(x-w,s-h),(x+w,s-h),(x+w,s+h),(x-w,s+h)],'kulit_zirah',.0026,None,h=.02); 
for F,xm in((Fd,.168),(Fb,.158)):
    for j,s0 in enumerate((-.270,-.241,-.212,-.183) if F is Fd else (-.270,-.241,-.212)):
        for i in range(-7,8):
            x=(i+.5*(j%2))*.0250
            if abs(x)<xm-.012 and (j<2 or F is Fb or abs(x)>.028+(j-2)*.020): kotak(F,x,s0,.0082,.0082)
    for s0 in(-.288,): x=np.linspace(-xm,xm,61); K.pipa(nt,F(x,0*x+s0,.0008),.0026,ns=6)
for s in(1,-1):      # penutup sisi: pita kulit yang diikat
    f=lambda u,v:Cd(s*(.1625+.0125*np.asarray(u)),-.292+.170*np.asarray(v)); K.lembar(nk,f,np.linspace(-1,1,7),np.linspace(0,1,25),.0046,.0022,Cd.luar)
    for v in(.14,.38,.62,.86): p=f(np.array([0.]),np.array([v]))[0]; n=normal_F(Cd,np.array([s*.1625]),np.array([-.292+.170*v]))[0]; paku(K,'zirah__perunggu_terang',(p+n*.0066)[None],[n],.0046,.0030)
Z.tambah_medan(('zirah__',))
# ikat pinggang, pedang La Tene di sisi kanan
Z.sabuk('sabuk','kulit_sabuk',y=-.578,w=.0125,ujung=0); Z.cakram_sabuk('sabuk','perunggu_terang',r=.022,bonggol_=.006,cincin_=1)
LB=.55; lb=[(0,.0205),(.5,.0190),(.80,.0150),(1,.0012)]
KP=Kaku(); g=sarung_pedang(KP,LB,lb,kulit='perunggu',logam='perunggu_terang',gelang=(.05,.15),nm='pedang',gelang_h=.007,ujung=.110,ujung_w=.0012); bubut(KP,'pedang__perunggu_terang',np.array([-.006,-.0055,0,.0055,.006]),np.array([.0004,.0140,.0165,.0140,.0004]),22,R=np.array([[1.,0,0],[0,0,1.],[0,1.,0]]).T,T=np.array([0,.020+LB+.008,0])); gagang_pedang(KP,'pedang__gagang',GP=.045,lilit=0); palang_pedang(KP,'pedang__besi_tempa',.008,L=.030,h=.0060,t=.0090,turun=.012); palang_pedang(KP,'pedang__besi_tempa',-.047,L=.024,h=.0050,t=.0085,turun=-.014); KP.bola('pedang__besi_tempa',[0,-.066,0],.0125,(.9,1.1,.85),3); Z.gantung(KP,g,sisi=-1)
# torc emas dengan tiga bandul seperti kuncup
Z.kalung('torc','emas',y=-.122,r=.0052,miring=.018,ruang=.0015); q=np.asarray(K.hasil()['torc__emas'][0]); zt=q[np.abs(q[:,0])<.02][:,2].max(); qt=q[(np.abs(q[:,0])<.02)&(q[:,2]>zt-.004)].mean(0)
Gt=Z.muka_badan(1,lebih=.004)
for i,x in enumerate((-.024,0.,.024)):
    pr=np.array([[0,.0040],[.004,.0062],[.010,.0040],[.016,.0052],[.024,.0078],[.032,.0068],[.040,.0030],[.046,.0044],[.052,.0032],[.056,.0004]]); a=W(-x*420); y0=qt[1]-.003; L=pr[:,0]; px=x+np.sin(a)*-L*1.0; py=y0-np.cos(a)*L; pz=np.maximum(np.array([float(Gt(u,v)[...,2]) for u,v in zip(px,py)])+pr[:,1]*.8,0); pz=N.gaussian_filter1d(pz,1.5,mode='nearest'); pz[0]=max(pz[0],qt[2]-.001); K.pipa('torc__emas',np.stack([px,py,pz],1),pr[:,1],ns=14); K.pipa('torc__emas',np.stack([px[3:5].mean()+.0070*np.cos(np.linspace(0,2*np.pi,17)[:-1]),py[3:5].mean()+0*np.arange(16),pz[3:5].mean()+.0070*np.sin(np.linspace(0,2*np.pi,17)[:-1])],1),.0013,True,ns=5)
for x in np.r_[np.linspace(.5,2*np.pi-.5,22)]: pass
gelang_lengan_(Z,'gelang','perunggu_terang',AL1-.120,n=3,r=.0036,jarak=.0092,sisi=(1,),atas=True); gelang_lengan_(Z,'gelang','emas',AL2-.055,n=1,r=.0042,sisi=(-1,))
Z.rambut(janggut=True,nm='rambut',garis=((0,.064),(.55,.060),(.95,.040),(1.25,-.012),(1.50,.008),(1.75,-.060),(2.10,-.115),(3.15,-.125)))
# tutup kepala: topi kulit berhias daun, pita dahi, dan dua daun besar
H=Helm(Z,AX=.0960,AF=.1180,AB=.1210,Yb=.036,Yt=.142,pang=2.1); H.kubah('kulit_daun',teb=.0028,gulung=.0022); b='__kulit_daun'
H.pita_datar('kulit_zirah',f0=.0,f1=.13,teb=.0022,tepi='tepi_zirah',nm='dahi'); q=H.tahap('hias',15,[0,.02,.14])
daun=lambda L,w:[(w*np.sin(e)**1.1,-L/2*np.cos(e)) for e in np.linspace(0,np.pi,9)]+[(-w*np.sin(e)**1.1,L/2*np.cos(e)) for e in np.linspace(0,np.pi,9)[1:-1]]
for t_ in(-26,0,26): H.tempel('kulit_zirah',daun(.060,.014),t0=W(t_),f0=.32,teb=.0018,nm='hias',tepi='tepi_zirah')
for f_,ts in((.36,(70,110,150,180,210,250,290)),(.66,(90,135,180,225,270))):
    for t_ in ts: H.tempel('kulit_zirah',daun(.062,.018),t0=W(t_),f0=f_,teb=.0018,nm='hias',tepi='tepi_zirah')
q=H.tahap('daun',10,[0,.10,-.06])
def lobus(s):      # bantalan berbentuk daun benalu: lebar membulat di atas, menyempit di bawah dekat rahang
    v=np.linspace(0,1,33); y=-.055+.300*v; cx=np.interp(v,[0,.15,.4,.7,1],[.096,.112,.122,.110,.080]); cx=N.gaussian_filter1d(cx,2,mode='nearest'); w=.074*np.sqrt(np.clip(1-(np.abs(v-.58)/np.where(v>.58,.42,.58))**np.where(v>.58,2.2,1.75),0,1)); u=np.sin(np.linspace(-np.pi/2,np.pi/2,25)); U,V=np.meshgrid(u,v,indexing='ij'); zc=-.055-.030*(V-.35)**2*2+.030*np.abs(U)**2*0
    X=cx+w*U; Y=np.broadcast_to(y,X.shape); tb=.0165*np.sqrt(np.clip(1-U**2,0,1))*np.clip(w/.04,0,1)**.5+.0006; zz=zc-.10*np.clip(X-.10,0,1)*.6
    for sg in(1,-1): S=np.stack([s*X,Y,zz+sg*tb],-1); m=kisi(S); K.tambah(q+b,m[:3] if m[1][:,2].sum()*sg>0 else (m[0],-m[1],m[2][:,::-1]))
    kl=np.concatenate([np.stack([s*(cx+w),y,zz[-1]],1),np.stack([s*(cx-w),y,zz[0]],1)[::-1]]); K.pipa(q+'__tepi_zirah',isi_jarak(kl,.006,True),.0021,True,ns=6)
    return zz
for s in(1,-1):
    lobus(s)
    for y_ in(.050,.098): p=H(s*W(104),(y_-.036)/H.LP*.80,.0015); K.isi(q+'__tali_kulit',[Sj.pita(np.array([p+[-s*.004,0,.004],p+[s*.006,0,-.006],[s*.112,y_,-.060]]),np.repeat([[0,1.,0]],3,0),.0030,.0070)])
T=Kaku(); tombak_lengkap(T,-1.10,1.00,.30,.0120,'tombak',bentuk=((0,.16,.28,.44,.80,1),(.0092,.0098,.0200,.0255,.0130,.0006)),besi='besi')
# perisai kecil lonjong: papan berlapis kulit, rusuk tegak dan bonggol berbentuk kumparan
S=Kaku(); SP=lonjong(.34,.66,bulge=.022,tegak=.014,pang=2.1); dl,bl,HZ=perisai_bentuk(S,SP,rt=.0052,nu=31,nv=61); kum=lambda v:.0075+.030*np.clip(1-(v/.36)**2,0,1)**1.3
rusuk_perisai(S,'perisai__besi_tempa',SP,kum,lambda v:.0065+.030*np.clip(1-(v/.36)**2,0,1)**1.3)
e=np.linspace(0,2*np.pi,81)[:-1]; S.pipa('perisai__tepi_perisai',np.array([SP(.0+.84*np.sin(a)/max(np.sqrt(max(1-abs(.86*np.cos(a))**2.1,.02)),.3)*np.sqrt(max(1-abs(np.cos(a))**2.1,0))*1. if False else .86*np.sign(np.sin(a)),.86*np.cos(a)) for a in e]) if False else np.stack([.146*np.sin(e),.284*np.cos(e),-.022*(.86*np.sin(e))**2-.014*(.86*np.cos(e))**2+.0006],1),.0022,True,ns=5)
Z.ikut=dict(janggut='helm',rambut='helm')
Z.selesai(['celana','sepatu','tunik','zirah','sabuk','pedang','torc','gelang','helm','tombak','perisai'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0120,titik=(-.40,-.52,.215),lantai=-1.112),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=HZ,r=.0098,bawah=-.33))
