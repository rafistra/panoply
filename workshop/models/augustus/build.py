# Augustus menurut patung Prima Porta: zirah berelief, tunik merah, mantel di pinggul, kaki telanjang. Letak tokoh relief dari notes.md (persen lebar dan tinggi zirah)
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/roman/kit.py').read(),'roman/kit.py','exec'))
Z=Zirah('augustus'); K=Z.K
Z.bahan('linen','linen_cawat','kulit_sabuk','rambut_kepala',gading_pucat='polos #ddd3bd',wol_tunik='wol_halus #9c2f28',wol_jubah='wol_halus #a8322b',lidah_merah='kulit #9a3a30',lidah_biru='kulit #35507f',rumbai_biru='linen #3f5f95',relief_merah='polos #a13a2e',relief_biru='polos #3c5c92',relief_rusa='polos #8f5a38',kayu_tongkat='kayu #4a2f20')
Z.cawat('cawat','linen_cawat',sabuk=None,turun=-.80)
Z.tunika(hem=-1.075,lengan=.17)
Z.rambut(janggut=False,nm='rambut',garis=((0,.050),(.30,.054),(.55,.056),(.95,.040),(1.25,-.012),(1.50,.006),(1.75,-.040),(2.10,-.090),(3.15,-.100)),tebal=.0080)
otot_perunggu(Z,'zirah','gading_pucat',y0=-.610,ptera=None,bahu=False,turun=.050,y_leher=-.222,k=.85)
Z.pteruges('zirah','lidah_merah',y0=-.625,panjang=.255,n=26,lapis=2,seli='lidah_biru',kembang=.030,rumbai='rumbai_biru')
Z.pteruges_bahu('zirah','lidah_merah',s0=.025,s1=.115,n=11,sudut=120)
F=muka_jala(Z,'zirah__gading_pucat'); KV=Kanvas(.34,.42); W0,H0=.34,.42; Pz=lambda X,Y:(-(.5-X/100.)*.335 if False else (X/100.-.5)*.335,(.5-Y/100.)*.41)      # foto: kiri gambar = kanan pemakai = x negatif
m,b='relief_merah','relief_biru'
c=Pz(49,11); KV.warna(b).poli([Pz(33,10),Pz(36,1),Pz(49,-3),Pz(62,1),Pz(65,10),Pz(60,6),Pz(49,2),Pz(38,6)],105); KV.warna(None).garis([Pz(40,8),Pz(35,3)],.007,170); KV.garis([Pz(58,8),Pz(63,3)],.007,170); KV.bulat(Pz(49,9),.013,160,.016); KV.bulat(Pz(49,4),.0085,205,.010); KV.bulat(Pz(49,7),.0070,190,.008)      # Caelus
for i in range(4): kuda_(KV,(Pz(40+6*i,0)[0],Pz(0,27-3.5*i)[1]),.047,v=120+18*i,leher=1.05)      # kereta Sol
KV.warna(b).bulat(Pz(16,29),.0165,120); KV.warna(None).bulat(Pz(16,29),.0120,60); [KV.garis([Pz(16,29),(Pz(16,29)[0]+.0150*np.cos(t),Pz(16,29)[1]+.0150*np.sin(t))],.0026,190) for t in np.arange(6)*np.pi/3]; KV.poli([Pz(8,26),Pz(20,26),Pz(22,20),Pz(9,20)],130); KV.orang((Pz(16,0)[0],Pz(0,25)[1]),.072,rok=.05,v=150,kanan=((.16,.72),(.34,.68)),jubah=None)
KV.orang((Pz(80,0)[0],Pz(0,32)[1]),.100,balik=-1,rok=.06,v=135,sayap=[(-.42,1.05)],kanan=((.16,.70),(.25,.92))); KV.warna(None).orang((Pz(76,0)[0],Pz(0,24)[1]),.070,balik=-1,rok=.10,v=165,kanan=((.15,.72),(.28,.80)))      # Aurora digendong
h0=.155; KV.orang((Pz(36,0)[0],Pz(0,77)[1]),h0,rok=.36,v=170,helm=b,baju=None,kain=m,jubah=[(-.10,.80),(-.02,.78),(-.10,.30),(-.26,.28),(-.22,.60)],kanan=((.16,.64),(.33,.66)),kiri=((-.14,.62),(-.10,.48)))
KV.warna(b); [KV.garis([(Pz(36,0)[0]+x*h0,Pz(0,77)[1]+.50*h0),(Pz(36,0)[0]+x*1.45*h0,Pz(0,77)[1]+.37*h0)],.0050,150) for x in np.linspace(-.095,.095,6)]; KV.warna(None); hx,hy=Pz(38,75); KV.bulat((hx,hy),.016,140,.007); KV.garis([(hx+.012,hy+.002),(hx+.022,hy+.009)],[.008,.005],160); [KV.garis([(hx+x,hy-.004),(hx+x*1.1,hy-.016)],.0030,130) for x in(-.011,-.006,.007,.012)]
g=KV.orang((Pz(61,0)[0],Pz(0,77)[1]),.160,balik=-1,rok=.30,v=165,janggut=True,kanan=((.14,.70),(.20,.92)),kiri=((-.12,.66),(.02,.78)))
KV.warna(b); [KV.garis([g((x*.10,.30)),g((x*.13,.05))],.0095,140) for x in(-1,1)]; a0=g((.20,.55)); a1=g((.20,1.34)); KV.garis([a0,a1],.0040,190); [KV.bulat((a0[0],a0[1]+(a1[1]-a0[1])*q),.0085,200) for q in(.55,.80)]; KV.warna(None); elang_(KV,a1,.030,v=200)      # Parthia dengan panji
for X,bk in((7,1),(91,-1)):      # dua perempuan duduk
    x0,y0_=Pz(X,58); KV.poli([(x0-.020*bk,y0_-.002),(x0+.024*bk,y0_-.004),(x0+.020*bk,y0_+.020),(x0-.016*bk,y0_+.030)],130); KV.garis([(x0-.012*bk,y0_+.030),(x0+.014*bk,y0_+.026),(x0+.020*bk,y0_)],[.022,.018,.012],160); KV.garis([(x0-.012*bk,y0_+.028),(x0-.010*bk,y0_+.056)],[.022,.020],165); KV.bulat((x0-.004*bk,y0_+.070),.0095,195,.011); KV.garis([(x0-.006*bk,y0_+.054),(x0+.008*bk,y0_+.042),(x0+.018*bk,y0_+.046)],.0065,185)
KV.garis([Pz(13,44),Pz(16,40)],.0045,200); KV.warna(b).garis([Pz(83,58),Pz(83,40)],.0035,170); KV.warna(None).bulat(Pz(83,39),.010,180,.0055)
grifin_(KV,Pz(12,80),.050,v=145); KV.orang((Pz(12,0)[0],Pz(0,75)[1]),.062,rok=.10,v=175,kanan=((.14,.66),(.24,.74)))      # Apollo
KV.warna('relief_rusa').bulat(Pz(77,78),.026,140,.0115); KV.garis([Pz(83,76),Pz(87,71)],[.010,.008],160); [KV.garis([Pz(x,79),Pz(x+2,84)],.0042,130) for x in(70,73,80,83)]; KV.warna(None).orang((Pz(76,0)[0],Pz(0,79)[1]),.066,rok=.10,v=180,kanan=((.14,.68),(.20,.86)),kain=m,jubah=[(-.10,.82),(-.02,.80),(-.05,.35),(-.25,.50),(-.28,.80)])      # Diana
x0,y0_=Pz(42,92); KV.garis([(x0-.052,y0_-.006),(x0-.010,y0_),(x0+.022,y0_+.006)],[.012,.020,.024],160); KV.garis([(x0+.022,y0_+.006),(x0+.034,y0_+.024)],[.024,.018],170); KV.bulat((x0+.038,y0_+.040),.0095,200,.011); [KV.bulat((x0+.004+.012*i,y0_+.020),.0065,190) for i in range(2)]; KV.garis([(x0+.046,y0_+.002),(x0+.058,y0_+.020),(x0+.056,y0_+.034)],[.004,.008,.013],185)      # Tellus dengan tanduk buah
relief_warna(K,'zirah',F,KV,'gading_pucat',tinggi=.0075,n=(210,250),geser=(0,-.222-.205))
Z._lidah_bahu('zirah','gading_pucat',x=.088,lebar=.036,y0=-.300,a0=18,a1=150,teb=.0022,kaku=.6,gulung='gading_pucat',bentuk=lambda e:1-.35*ss((e-.80)/.2)-.10*np.sin(e*np.pi))
serong_=lambda X,Y,Z_:(Y-(-.690+.42*np.clip(X,-.2,.2)*0-.05*np.sin(X*9))).astype(F4)
Z.kain_lilit('jubah','wol_jubah',atas=-.650,hem=-1.00,hem_prof=lambda a:-.22*np.clip(np.sin(a),-.35,1)+.03*np.cos(a),kibar=.040,lipat=.030,nl=8,tebal=.0060,longgar=.008,n=15000)
Z.tambah_medan(('jubah__',)) if False else None
T_=TabungBadan(np.minimum(Z.B,.2),Z.lo,Z.h,Z.CZ,-.90,-.50,.0,None,None); a=np.linspace(0,2*np.pi,97)[:-1]
for i in range(4): y=-.668+.030*np.sin(a)-.020*i*(1+.3*np.sin(a*2+i)); r=T_.r(a,y)+.012+.003*np.sin(a*5+i); K.pipa('jubah__wol_jubah',np.stack([r*np.sin(a),y,T_.CZ+r*np.cos(a)],1),.0150*(1+.12*np.sin(a*4+i*1.7)),True,ns=10)
Z.tambah_medan(('jubah__wol_jubah',))
Z.celemek('jubah','wol_jubah',y0=-.660,y1=-1.335,t0=78,lebar=lambda v:.060+.030*v,tebal=.0060,ruang=.010,lipat=.016,nl=5,nu=49,nv=33,medan=False)
T=Kaku(); tongkat(T,'tongkat',-.62,.72,.0125,.0125,bahan='kayu_tongkat'); bubut(T,'tongkat__kayu_tongkat',.72+np.array([-.004,.004,.012,.030,.050,.064,.072]),[.0125,.0175,.0120,.0205,.0190,.0100,.0006],18); bubut(T,'tongkat__kayu_tongkat',-.62+np.array([-.014,-.012,.0,.004]),[.0006,.012,.015,.0125],16)
Z.ikut=dict(rambut='cawat')
Z.selesai(['cawat','tunik','zirah','jubah','tongkat'],'jubah',kiri=dict(K=T,grup='tongkat',nama='tongkat',r=.0130,titik=(.38,-.60,.24),poros=(.10,1,-.12)))
