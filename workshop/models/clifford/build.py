# George Clifford, Earl of Cumberland, Greenwich 1586 (Met 32.130.6): baja cokelat kebiruan dengan pita emas, mawar Tudor, bunga lili, dan dua huruf E
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/europe/plate.py').read(),'europe/plate.py','exec'))
Z=Zirah('clifford'); K=Z.K
def tekstur_greenwich(Z):
    """satu ubin = satu pita emas beranyam (tengah) dan satu pita gelap dengan tali simpul, bunga lili, dan mawar. lebar:tinggi = 1:2"""
    W_,H_=512,1024; E_=Etsa(W_,H_); g=Etsa(W_,H_); x0,x1=150,362; E_.poli([(x0,-4),(x1,-4),(x1,H_+4),(x0,H_+4)])
    for x in(x0-9,x1+9): E_.garis([(x,-4),(x,H_+4)],3.)
    t=np.linspace(0,1,400); cx=(x0+x1)/2
    for x in(x0+14,x1-14): g.garis([(x,-4),(x,H_+4)],3.)
    for ph,am in((0,62),(np.pi,62)): x=cx+am*np.sign(np.sin(2*np.pi*4*t+ph))*np.abs(np.sin(2*np.pi*4*t+ph))**.62; g.garis(np.stack([x,t*H_],1),5.5)
    for k in range(8): y=H_*(k+.5)/8; huruf_E2(g,cx,y,46,4.) if k%2==0 else [g.garis(_kurva([(cx+sg*4,y+44),(cx+sg*34,y+14),(cx+sg*18,y-20),(cx,y),(cx+sg*6,y+14)],30),3.6) for sg in(1,-1)]; [g.garis(np.stack([cx+sg*(74+13*np.cos(a)),H_*k/8+13*np.sin(a)],1),3.2) for sg in(1,-1) for a in [np.linspace(0,2*np.pi,24)]]
    # pita gelap berpusat di tepi ubin (x=0 dan x=W_)
    def simpul(y0,y1):      # tali emas dengan dua lingkar samping
        s=np.linspace(0,1,160); ym=(y0+y1)/2; r=(y1-y0)/2
        for sg in(1,-1): P_=_kurva([(0,y0),(sg*16,y0+r*.35),(sg*70,ym-r*.45),(sg*92,ym),(sg*64,ym+r*.30),(sg*20,ym+r*.02),(-sg*18,ym+r*.45),(0,y1)],80); E_.garis(P_,6.)
    fleur(E_,0,205,235); mawar(E_,0,610,82); simpul(330,520); simpul(700,890); simpul(890,1024+84) 
    return jadi_etsa(Z,'etsa',E_.hasil()*(1-.0*g.hasil()),dasar='#33292b',emas_w='#c2963f',garis_gelap=g.hasil()*E_.hasil(),kasar=(.33,.36))
Z.bahan('kuningan','baja','kayu_tombak','linen','kulit_sabuk','tali_kulit','sol','gagang','lubang',hose='wol_halus #6a2023',celana_atas='beludru #6f2024',wams='wol_halus #3a2a26',sepatu_kulit='kulit #2c201b',emas='emas #bd9140',gelap='logam #473b3c',besi_tempa='logam #574846',etsa=tekstur_greenwich(Z),sarung_kulit='kulit #6b4a35')
AL='etsa'; EM='emas'
Z.celana('celana','hose',bawah=-1.555,prof=((-.72,.003),(-.95,.003),(-1.10,.0025),(-1.20,.0015),(-1.56,.0010)),lipat=.0012,n=8500)
Z.baju('wams','wams',hem=-.690,lengan=ALL-.020,lengan_prof=[(0,.004),(.20,.003),(ALL,.000)],tebal=.0055,longgar=.003,kibar=.008,lipat=.002,leher=-.120,ikat=-.580,n=12500)
Z.celana('pofc','celana_atas',bawah=-.850,prof=((-.60,.004),(-.68,.014),(-.77,.024),(-.83,.014),(-.86,.003)),lipat=.0070,tebal=.0070,n=9000); Z.W['_celana']=('celana',None)      # celana dalam manekin sudah tertutup celana ketat
Z.sepatu('kaki','sepatu_kulit',tinggi=.040,lancip=.0)
sepatu_besi(Z,'kaki',AL,ujung='bulat',n=10,uv=(3,1.2),uv_ujung=(3,.35),rim=EM,rr=.0020,paku_=EM)
kaki(Z,AL,y0=-.825,uv_paha=(3,1.15),uv_lutut=(3,.8),uv_betis=(4,1.9),sudut=128,rim=EM,rr=.0022,sayap=.034,sayap_bentuk='bundar',bahan_sayap=AL,uv_sayap=(2,.3),logam=EM,lame_atas=2,miring=.012,betis_rusuk=.001,rusuk=.001)
with ukuran_uv(Z,5,.5): Z.gorget('dada',AL,y0=-.150,y1=-.255,sisi=178,ruang=.004,kerah=.006)
Z.tambah_medan(('dada__',))
# dada "peascod": memanjang dan meruncing di bawah
with ukuran_uv(Z,3,-1.55): Z.zirah_dada('dada',AL,y0=-.560,y_leher=-.222,y_ketiak=-.385,ruang=.007,teb=.0020,relief=lambda t,y:.020*np.clip(np.cos(t),0,1)*np.exp(-((y+.40)/.12)**2)+.046*np.clip(np.cos(t),0,1)**5*np.exp(-((y+.545)/.115)**2)+.008*np.clip(-np.cos(t),0,1)*np.exp(-((y+.33)/.10)**2),kembang=.003,tepi=.0036,jns_tepi=EM,bawah=lambda t:-.052*np.clip(np.cos(t),0,1)**7,nu=61,nv=37)
Z.tambah_medan(('dada__',))
F=tabung_rok(Z,-.560,-.800,ruang=.005,kembang=.24)
bilah_rok(Z,'rok',AL,F,-.562,-.640,2,92,268,uv=(4,.35),rim=EM,rr=.0012,paku_=EM,sisi=(1,),nu=61)
bilah_rok(Z,'rok',AL,F,-.563,-.755,6,lambda y:2+20*np.clip((-.655-y)/.10,0,1)**.7,lambda y:0*y+90,uv=(2,.9),rim='gelap',rr=.0011,rim_tepi=EM,rr_tepi=.0026,paku_=EM,lebih=.002,atas=lambda u:-.026*np.clip(-u,0,1)**2,bawah=lambda u:-.011*np.abs(np.sin(np.pi*2*(u+1)))**.7+.020*np.clip(-u-.55,0,1))
Z.tambah_medan(('rok__',))
gelang(Z,'lengan',AL,.066,.212,4,uv=(3,.75),rim='gelap',paku_=EM)
gelang(Z,'lengan',AL,.300,.490,1,uv=(3,1.0),rim=EM,rr=.0016,cembung=.002)
siku(Z,'lengan',AL,rim=EM,rr=.0022,uv=(1.6,1.),paku_=EM,sayap=44,kipas=False,lekuk=0.,naik_sayap=.012,depan=118)
Z.tambah_medan(('lengan__',),badan=False)
kubah_bahu(Z,'bahu',AL,sisi=(1,-1),uv=(3,1.6),rim=EM,rr=.0024,ruang=.0105,luar_=132.,lame=4,rim_lame='gelap',paku_=EM,sayap_d=-70,sayap_b=-70,gd=62.,pangkat=2.2)
sarung_pelat(Z,'sarungtangan',AL,gaya='jari',uv=(1,.62),uv_manset=(3,.62),rim=EM,rr=.0020,bahan_jari='gelap',runcing=.28,manset=.095,kembang=.020,paku_=EM)
rg=[(-.178,.104,-.168,-.112,.094,.10,0),(-.160,.090,-.150,-.100,.084,.12,0),(-.128,.112,-.118,-.101,.085,.34,0),(-.096,.128,-.088,-.105,.090,.46,0),(-.062,.147,-.055,-.113,.097,.62,0),(-.030,.168,-.026,-.118,.102,.74,.002),(-.016,.175,-.010,-.120,.103,.76,.003),(.002,.147,.004,-.121,.104,.58,.002),(.026,.1465,.026,-.122,.105,.55,.002),(.048,.1455,.047,-.122,.105,.54,.000)]
H=HelmPelat(Z,rg+ring_tempurung(.048,.146,.047,-.122,.105,.152,.000,m0=.54)); H.lapisan(.06)
fb=H.fy(.070); fn_=H.fy(-.160); 
uvs=lambda p:np.stack([np.degrees(np.arcsin(np.clip(p[...,0]/.108,-1,1)))/56,(np.arctan2(-p[...,2],np.maximum(p[...,1],0)+.02)*.13-np.minimum(p[...,1],0))/.20],-1)
H.tempurung(AL,fb,fn_+.02,uv=uvs)
H.lempeng('leher','gelap',180,0.,fn_+.045,o=.0012,urut=10,nu=73,nv=7,tutup=True,rim=EM,rr=.0036,sisi='a',geser=(0,.02,-.16))
H.sirip(AL,lambda a:.046*np.sin(np.pi*np.clip(.06+.90*a,0,1))**.75,H.fy(.085),H.fy(-.055,True),w=(.0085,.0036,.0026),urut=10,geser=(0,.02,-.16),nm='tempurung',uv=(2.6,1),melintang=(.5,.72),rim=EM,rr=.0030)
sm=lambda a,b:(lambda u:a+(b-a)*halus1(np.abs(u),.55,1.))
Gd=H.lempeng('dagu',AL,102,fn_+.02,sm(H.fy(-.088),H.fy(.002)),o=.0020,urut=20,nu=61,nv=15,uv=(3,-.42),rim=EM,rr=.0018,geser=(0,-.06,.13))
Ga=H.lempeng('mulut',AL,98,sm(H.fy(-.104),H.fy(-.045)),sm(H.fy(-.018),H.fy(.022)),o=.0040,urut=25,nu=65,nv=21,uv=(3,-.60),rim=EM,rr=.0018,geser=(0,.0,.17))
Gv=H.lempeng('visor',AL,96,sm(H.fy(-.024),H.fy(-.002)),sm(H.fy(.082),H.fy(.068)),o=.0062,urut=30,nu=65,nv=21,uv=(3,-.36),rim=EM,rr=.0018,geser=(0,.07,.17))
fs=H.fy(.013); H.celah('visor',Gv,7,50,lambda t:fs+0*t,w=.0036,e=.0007)
a=[(x,y) for i,y in enumerate(np.linspace(-.084,-.036,5)) for x in np.arange(7+5*(i%2),50,10.)]; H.titik('mulut',Ga,[x for x,_ in a],[H.fy(y) for _,y in a],r=.0031,cermin_=True)
H.titik('visor',Gv,[88],[H.fy(.025)],r=.0120,h=.0050,bahan=EM,e=.0004)
# tombak turnamen ramping, dicat, seperti di lukisan kecil Hilliard
T=Kaku(); g=.0155; yy=np.linspace(-1.02,2.05,80); r_=Pc([-1.02,-.50,-.15,-.080,.080,.125,.55,1.4,2.05],[.018,.023,.024,g,g,.027,.028,.023,.014])(yy); T.loft('tombak__kayu_tombak',yy,0.,r_,r_,nj=18)
a_=np.linspace(0,2*np.pi,49); VP=lambda a,v:(lambda a,v:np.stack([(.029+.072*np.clip(1-v,0,1)**1.3)*np.cos(a),.100+.120*v,(.029+.072*np.clip(1-v,0,1)**1.3)*np.sin(a)],-1))(*np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float))); pelat(T,'tombak',AL,VP,a_,np.linspace(0,1,12),.0020,lambda Q:Q*[1,0,1]+[0,.05,0],uv=(4,.7),rim=EM,rr=.0028,sisi='ac',tutup=True)
yc=np.linspace(2.02,2.10,8); rc=np.interp(yc,[2.02,2.05,2.10],[.0155,.0165,.006]); T.loft('tombak__baja',yc,0.,rc,rc,nj=16)
Z.selesai(['celana','wams','pofc','kaki','betis','paha','dada','rok','lengan','bahu','sarungtangan','helm','tombak'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0160,titik=(-.37,-.60,.25),poros=(0,1.,.0),lantai=-1.02))
