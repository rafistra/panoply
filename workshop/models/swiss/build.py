# Prajurit halberd Konfederasi Swiss sekitar 1480: Amtliche Berner Chronik (Diebold Schilling). Salib putih kecil dijahit, sallet, baju rantai, setengah zirah, halberd Met 48.149.34.
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/greek/kit.py').read(),'greek/kit.py','exec'))
exec(compile(open('/home/claude/zirah/bengkel/europe/infantry.py').read(),'europe/infantry.py','exec'))
Z=Zirah('swiss'); K=Z.K
Z.bahan('rantai','baja','besi','besi_tempa','besi_gelap','kuningan','linen','linen_putih','kulit_sabuk','tali_kulit','kulit_sarung','sol','gagang','kulit_sepatu','tepi_sepatu','kayu_tombak','rambut_kepala',biru='wol_halus #2f2d33',merah='wol_halus #84281f',merah_kaki='wol_halus #84281f',biru_kaki='wol_halus #2f2d33',salib='pita #ece6d6',kayu_gg='polos #6a4426',benang='polos #d8cfba')
kk=telapak(Z,'celana','merah_kaki')
Z.celana('celana','merah',bawah=-1.560,prof=((-.72,.003),(-.95,.003),(-1.10,.0025),(-1.20,.0015),(-1.56,.0010)),lipat=.0012)
m=Z.J['celana__merah']; f=np.asarray(m[2]); x=np.asarray(m[0])[f][:,:,0].mean(1)      # celana dua warna: kaki kiri biru, kaki kanan merah
k1,_=potong_(m,x<=0); k2,u2=potong_(m,x>0); Z.J['celana__merah']=tuple(k1); Z.J['celana__biru']=tuple(k2)
m=Z.J['celana__merah_kaki']; f=np.asarray(m[2]); x=np.asarray(m[0])[f][:,:,0].mean(1); k1,_=potong_(m,x<=0); k2,_=potong_(m,x>0); Z.J['celana__merah_kaki']=tuple(k1); Z.J['celana__biru_kaki']=tuple(k2)
Z.sepatu('sepatu','kulit_sepatu',tinggi=.030,lancip=.060,naik=.004,tepi='tepi_sepatu',tepi_w=.005); Z.W['_kaki']=kk
Z.baju('wams','merah',hem=-.790,lengan=ALL-.012,tebal=.0070,longgar=.004,lengan_prof=[(0,.010),(.10,.014),(.22,.008),(.34,.004),(ALL,.001)],kibar=.010,lipat=.004,leher=-.104,kerah=.016,ikat=-.600,cekik=.004,kerut=.0010)
Z.baju('rantai','rantai',hem=-.860,lengan=.215,tebal=.0040,longgar=.003,lengan_prof=[(0,.003),(.16,.006),(.215,.012)],kibar=.018,lipat=.006,nl=11,leher=-.126,ikat=-.600,cekik=.008,kerut=.0008,n=22000)
Z.zirah_dada('zirah','baja',y0=-.590,y_leher=-.196,y_ketiak=-.372,ruang=.007,teb=.0018,relief=lambda t,y:.018*np.clip(np.cos(t),0,1)**1.3*np.exp(-((y+.430)/.110)**2),kembang=.008,tepi=.0036,nu=45,nv=33)
Z.rok_bilah('zirah','baja',-.585,3,h=.034,kembang=.0070,paku_='besi_tempa'); Z.tambah_medan(('zirah__baja',))
F=muka_halus(Z,1)      # pelat bawah (plackart) menumpuk di dada, runcing di tengah
g=[(x,-.352-.055*abs(x)/.10+.030*np.exp(-(x/.020)**2)) for x in np.linspace(-.098,.098,23)][::-1]; gb=[(x,-.578) for x in np.linspace(-.098,.098,12)]; lembar_garis(K,'zirah__baja',lambda a,y,o=0.:F(a,y,np.asarray(o)+.0010),gb+g,.0016,lambda Q:0*Q+[0,0,1.],rim=True,rr=.0016,h=.008); paku(K,'zirah__besi_tempa',F(np.array([0.]),np.array([-.336]),.0026),[[0,0,1.]],.0050,.0030)
Z.tali_bahu('zirah','kulit_sabuk',x=.098,y0=-.255,lebar=.013,logam='besi_tempa',off=.0072)
v=np.asarray(Z.J['zirah__kulit_sabuk'][0]); q=ss((-.150-v[:,1])/.040); Wt=Z.W['zirah__kulit_sabuk']*(1-q)[:,None]; Wt[:,0]+=q; Z.W['zirah__kulit_sabuk']=Wt      # ujung tali menempel di pelat, tidak ikut bahu yang terangkat
Z.tambah_medan(('zirah__baja',))
# salib putih: dua pita kain dijahit menyilang di dada kiri atas dan di punggung (di baju rantai dan zirah orang Bern, menurut kronik)
for sg,cx,cy in((1,.0,-.268),(-1,.0,-.300)):
    G=muka_halus(Z,sg); w=.0085; a=.050
    for dx,dy,ww,hh,o in((0,0,w,a,.0010),(0,.006,a*.86,w,.0024)): U_=np.linspace(-1,1,17 if ww>hh else 5); V_=np.linspace(-1,1,17 if hh>ww else 5); K.lembar('salib__salib',lambda u,v,ww=ww,hh=hh,o=o,dy=dy:G(cx+ww*np.asarray(u),cy+dy+hh*np.asarray(v),o),U_,V_,0.,.0011,lambda Q,sg=sg:0*Q+[0,0,sg*1.])
    paku(K,'salib__besi_tempa',np.array([G(np.array([cx+x]),np.array([cy+y]),.0036)[0] for x,y in((0,.044),(0,-.044),(.037,.006),(-.037,.006))]),[[0,0,sg*1.]],.0024,.0014)
Z.bilah_bahu('bahu','baja',-.030,.135,4,sudut=100,paku_='besi_tempa',bentuk=lambda a,v:.006*np.exp(-((v-.25)/.20)**2)*np.clip(1-a**2,0,1))
Z.pelindung_lengan('lengan','baja',x0=-.040,sudut=140,siku=.018,tali='tali_kulit',tepi=.0017,relief=lambda a,x:.0018*np.exp(-(a/.08)**2)+.016*np.exp(-((x+.014)/.026)**2)*np.clip(1-a**2,0,1))
Z.rambut(janggut=False)
H=Helm(Z,AX=.1030,AF=.1230,AB=.1290,Yb=.040,Yt=.172,pang=2.1,profil=[(0,1),(.20,.99),(.42,.91),(.62,.77),(.80,.55),(.92,.33),(1,.04)]); H.kubah('baja',gulung=0); H.rusuk_puncak('baja',x=0.,r=.0030)
H.dinding_garis('baja',[(180,.094),(160,.092),(138,.086),(115,.080),(95,.074),(80,.066),(70,.052),(62,.030),(55,.010),(50,.004),(40,.002),(20,.001),(0,.001)],lu=lambda t,d:.085*np.clip((d-.030)/.064,0,1)**1.25*ss((q_(t)-112)/58)**1.2,rr=.0024)
q=H.tahap('paku',30,[0,.05,.04]); a=W(np.arange(0,360,24.)+12); paku(K,f'{q}__besi_tempa',H(a,0*a+.10,.0014),H.n(a,0*a+.10),.0036,.0022); H.tali_dagu('tali_kulit')
# Schweizerdegen: belati-pedang pendek bergagang huruf I di pinggul kiri
Z.sabuk('sabuk','kulit_sabuk',y=-.612,w=.0120,logam='kuningan',ujung=.12)
LB=.52; lb=[(0,.0210),(.4,.0190),(.8,.0125),(.95,.0060),(1,.0004)]; KP=Kaku(); g=sarung_pedang(KP,LB,lb,logam='besi_tempa',gelang=(.05,.17),nm='degen'); gagang_degen(KP,'degen'); Z.gantung(KP,g,sisi=1,lengan_=False,tali_w=.0080)
T=Kaku(); halberd(T,'halberd',1.00,-.84)
pr=u_(np.array([-.20,1.,.12])); gk=np.array([-.235,-.400,.285]); mt=np.array([-1.,-.1,.25]); mt=u_(mt-pr*(pr@mt))
Z.ikut=dict(janggut='wams')
Z.selesai(['celana','sepatu','wams','rantai','zirah','salib','bahu','lengan','sabuk','helm','degen','halberd'],'helm',kanan=dict(K=T,grup='halberd',nama='halberd',r=.0160,titik=gk.tolist(),poros=pr.tolist(),mata=mt.tolist(),dua_tangan=dict(r=.0160,nama='halberd_kiri',titik=(gk-pr*.27).tolist(),poros=pr.tolist())))
