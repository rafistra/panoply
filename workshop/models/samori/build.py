# Sofa, prajurit infanteri Samori Ture, 1887, menurut uraian Péroz dan gambar Binger
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/africa/kit.py').read(),'africa/kit.py','exec'))
Z=Zirah('samori'); K=Z.K
Z.bahan('besi','besi_gelap','kuningan','tali_kulit',celana='katun #c9b78f',baju=dict(jenis='ubin',peta='strip.jpg',kasar=.95,dua=True),garis_merah='wol #8f2c24',jimat='kulit #6e3320',jimat2='kulit #84492c',tali_merah='wol #9a2a22',kulit_sarung='kulit #6b2f1d',gagang_kulit='kulit #4a2a1a',kuningan_tua='kuningan #8c6c34',kantong='kulit #7a4a2a',tanduk='polos #2b221c',sol='kulit #a8804e',tali_sandal='kulit #7b522d',kopiah='katun #cfb06a',jerami='anyaman #bd9a58',jerami_gelap='anyaman #7a552c',kayu_popor='kayu #5c3a22',batu_api='polos #55504a',rambut_kepala='polos #17110e')
rng=np.random.default_rng(2); im=kanvas(1300,520,(192,150,74)); d=ImageDraw.Draw(im); W_,H_=im.size
for i in range(14): k=int(rng.normal(0,7)); d.rectangle([W_*i/14,0,W_*(i+1)/14,H_],fill=(192+k,150+k,74+int(k*.6)))
for _ in range(60000): x,y=rng.uniform(0,W_),rng.uniform(0,H_); k=int(rng.normal(0,8)); d.line([x,y,x,y+rng.uniform(3,9)],fill=(192+k,150+k,74+k),width=2)
for i in range(14): x=W_*i/14; d.line([x,0,x,H_],fill=(138,102,48),width=5); [d.line([x-5,y,x+5,y+5],fill=(120,88,42),width=2) for y in range(0,H_,16)]
simpan_cat(im,AS(Z)+'strip.jpg',aus=.12,seed=3)
Z.celana('celana','celana',bawah=-1.440,prof=((-.72,.024),(-.90,.046),(-1.10,.056),(-1.26,.050),(-1.38,.030),(-1.425,.006),(-1.45,.002)),gombrong=.012,lipat=.0085,n=15000)
Z.baju('sarrau','baju',hem=-.890,lengan=.330,longgar=.006,lengan_prof=[(0,.008),(.18,.018),(.330,.026)],kibar=.030,lipat=.016,nl=9,leher=-.124,dekolte=.060,tepi='garis_merah',tepi_w=.014,tepi_di=('leher','hem')); Z.peta_silinder(['sarrau__baju'],-.905,-.100)
# jimat kulit di dada, bahu, dan punggung atas
Dj=[(-34,-.235,.022,.025),(-14,-.290,.026,.022),(12,-.262,.022,.026),(33,-.300,.025,.022),(-38,-.335,.021,.021),(-6,-.372,.024,.026),(24,-.390,.021,.022),(46,-.390,.022,.025),(-28,-.425,.025,.021),(4,-.455,.022,.022),(146,-.235,.024,.022),(168,-.270,.022,.026),(192,-.240,.026,.022),(216,-.262,.022,.022),(156,-.335,.022,.022),(182,-.350,.025,.021),(206,-.335,.021,.025)]
Z.jimat('jimat','jimat',[q+((7*(-1)**i),) for i,q in enumerate(Dj) if i%3],tb=.0095,tepi='jimat2'); Z.jimat('jimat','jimat2',[q+((-6*(-1)**i),) for i,q in enumerate(Dj) if not i%3],tb=.0095,tepi='jimat')
# kantong peluru dan tanduk mesiu di pinggul kanan
Z.sabuk('kantong','tali_kulit',y=-.600,w=.0115,tebal=.0036,ujung=0); KB=Kaku(); keping(KB,'kantong__kantong',bulatkan(.175,.135,.022),-.0160,.0160,lambda q:q+[0,-.100,0],.0060); keping(KB,'kantong__jimat',[(-.085,-.040),(.085,-.040),(.085,-.095),(.045,-.125),(0,-.134),(-.045,-.125),(-.085,-.095)],.0150,.0195,lambda q:q,.0016); KB.bola('kantong__kuningan_tua',[0,-.112,.0205],.0085,(1,1,.6),2); [KB.pipa('kantong__tali_kulit',np.array([[s*.055,-.040,0],[s*.052,-.012,0],[s*.050,.006,0]]),.0040,ns=7) for s in(1,-1)]
balik=lambda K_,s_=(-1,-1,1):[K_.Z.__setitem__(n_,[(np.asarray(m_[0])*s_,np.asarray(m_[1])*s_,*m_[2:]) for m_ in L_]) for n_,L_ in list(K_.Z.items())]; balik(KB,(1,-1,-1))      # sumbu y benda yang digantung menunjuk ke bawah
Z.gantung(KB,[[.050,0,0],[-.050,0,0]],sisi=-1,pit=(90,),yaw=(0,),zz=(.02,.05,.08),tali='tali_kulit',luar=19.)
KT=Kaku(); e=np.linspace(0,1,24); c=np.stack([.050*np.sin(e*2.1),-.235*e,0*e],1); KT.pipa('kantong__tanduk',c,np.interp(e,[0,.85,1],[.0230,.0095,.0070]),ns=14); KT.pipa('kantong__kuningan_tua',c[:2]+[0,.004,0],.0238,ns=14); KT.pipa('kantong__kuningan_tua',c[-3:]+[0,-.002,0],.0098,ns=10); KT.pipa('kantong__tali_kulit',np.array([c[1]+[.024,0,0],[.020,.045,0],[0,.062,0],[-.020,.045,0],c[1]-[.024,0,0]]),.0030,ns=6)
balik(KT); Z.gantung(KT,[[0,-.062,0]],sisi=-1,pit=(90,),yaw=(-60,-40),zz=(-.10,-.07,-.04),tali='tali_kulit',luar=15.)
# pedang melengkung dengan tali wol merah dari bahu kanan
LB=.600; KP=Kaku(); g=sarung_pedang(KP,LB,[(0,.0190),(.6,.0200),(.88,.0220),(1,.0140)],RC=1.05,kulit='kulit_sarung',logam='jimat2',gelang=(.05,.28),nm='pedang',gelang_h=.014,ujung=.05,lebih=.0044,cincin=True); gagang_pedang(KP,'pedang__gagang_kulit',GP=.050,w=.0130,lilit=.0052); KP.bola('pedang__kuningan_tua',[0,-.064,0],.0205,(1,.85,.8),3); KP.loft('pedang__kuningan_tua',[-.050,-.048,-.042,-.040],0.,[.0130,.0150,.0150,.0130],[.0100,.0115,.0115,.0100],nj=14); KP.loft('pedang__gagang_kulit',[.004,.006,.018,.020],0.,[.0175,.0205,.0205,.0190],[.0100,.0120,.0120,.0110],nj=16)
Z.gantung(KP,g,sisi=1,pit=(50,58,66),yaw=(-12,-4,4),zz=(-.02,.01,.04),tali='tali_merah')
for z in(1,-1): c,_=Z.tali_badan('pedang','tali_merah',[(-.100,-.140,-.004*z),(-.064,-.230,.112*z),(.050,-.410,.135*z),(.140,-.545,.075*z),(.172,-.600,.028*z),(.180,-.640,.016*z)],w=.0130,teb=.0070,off=.0080)
Z.sandal('sandal','sol','tali_sandal',tebal=.0062,lebih=.0050,jenis='silang',lebar=.0080,ikat=1)
# rambut dicukur, janggut dagu, kopiah kuning, topi jerami yang tergantung di punggung
Z.rambut(janggut=True,garis=((0,.067),(.55,.064),(.95,.050),(1.25,.020),(1.50,.020),(1.75,.010),(2.10,.000),(3.15,-.004)),tebal=.0026)
H=Helm(Z,AX=.0950,AF=.1080,AB=.1130,Yb=.038,Yt=.168,pang=2.15,profil=[(0,1),(.22,1.0),(.48,.95),(.68,.82),(.84,.58),(.94,.32),(1,.03)],rim=lambda t:.014*np.cos(t)-.004,relief=lambda t,f:.0022*np.sin(t*3+f*5)*np.clip(f*2,0,1)+.0014*np.sin(t*7-f*9)*f); H.kubah('kopiah',teb=.0030,nu=121,nv=37,nm='kopiah',gulung=.0026,lapis='kopiah'); K.bola('kabuto_kopiah__kopiah',H(0.,.999)*[0,1,1]+[0,-.0005,0],.0052,(1,.45,1),2)
q=H.tahap('kopiah',5,(0,.1,0)); t=np.linspace(0,2*np.pi,121)[:-1]; K.pipa(f'{q}__jerami_gelap',H(t,.13,.0004),.0012,True,ns=5)
U=np.minimum(Z.B,Z.L); pc=np.array([0,-.300,0.]); zz=-float(radius(U,Z.lo,Z.h,np.array([[x,y,Z.CZ] for x in(-.06,0,.06) for y in(-.22,-.30,-.38)]),np.repeat([[0,0,-1.]],9,0),.4).max())+Z.CZ-.014
a=np.linspace(0,2*np.pi,73); nr=np.linspace(0,1,23); rr=np.interp(nr,[0,.10,.30,.46,.50,.60,1],[.0006,.020,.060,.082,.086,.104,.200]); hh=np.interp(nr,[0,.10,.30,.46,.50,.60,1],[.170,.160,.095,.018,.010,.004,-.016]); miring_=.30
def topi(a,r,o=0.): a,r=np.broadcast_arrays(np.asarray(a,float),np.asarray(r,float)); R=np.interp(r,nr,rr); h=np.interp(r,nr,hh)+.0016*np.sin(r*150)+.006*np.sin(a*3)*np.clip(r-.6,0,1); x=R*np.cos(a); y=R*np.sin(a); return np.stack([x,pc[1]+y*np.cos(miring_),zz-h-o],-1)
K.lembar('topi_jerami__jerami',topi,a,np.linspace(0,1,49),0.,.0034,lambda Q:0*Q-[0,0,1.]); [K.pipa('topi_jerami__jerami_gelap',topi(a[:-1],r,.0040),.0016,True,ns=5) for r in(.50,.72,.98)]; rg=np.random.default_rng(5)
for i in range(90): b=rg.uniform(0,6.283); s=rg.uniform(.25,1); pu=topi(0.,0.); K.pipa('topi_jerami__jerami',np.array([pu+[0,0,.004],pu+[.018*s*np.cos(b),.018*s*np.sin(b),-.045],pu+[.048*s*np.cos(b),.040*s*np.sin(b)-.012,-.088*rg.uniform(.8,1.1)]]),np.array([.0016,.0013,.0005]),ns=3)
for sg in(1,-1): Z.tali_badan('topi_jerami','tali_kulit',[(sg*.030,-.262,.128),(sg*.072,-.180,.070),(sg*.088,-.140,.0),(sg*.084,-.170,-.075),(sg*.078,-.255,-.130)],w=.0060,teb=.0030,off=.0130)
T=Kaku(); senapan(T,'senapan',yb=-1.060,yt=.345,jenis='batu',gelang=3,logam='kuningan_tua')
Z.ikut=dict(janggut='helm',rambut='helm',jimat='sarrau')
Z.selesai(['celana','sarrau','kantong','pedang','sandal','helm','topi_jerami','senapan'],'topi_jerami',kanan=dict(K=T,grup='senapan',nama='senapan',r=.0165,titik=(-.42,-.53,.235),lantai=-1.064))
