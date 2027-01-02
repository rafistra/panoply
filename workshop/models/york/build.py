# Prajurit bangsawan Anglia dari York sekitar 760: helm Coppergate dengan tirai rantai, baju rantai pendek, jubah berbros, pedang bercuping, perisai bundar, pisau panjang
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/europe/early.py').read(),'europe/early.py','exec'))
Z=Zirah('york'); K=Z.K
Z.bahan('baja','besi','besi_gelap','linen','kulit','kulit_muda','kulit_sabuk','tali_kulit','kulit_sarung','kulit_sepatu','tepi_sepatu','sol','papan','tepi_perisai','tali_pegangan','gagang','rambut_kepala',rantai='rantai #8d8f95',besi_helm='logam #55504e',kuningan='perunggu_terang #c49a4c',perak='emas #cbc9c2',wol_tunik='wol #b08a3e',pita_tenun='pita #8f3326',wol_celana='wol #4b4038',wol_jubah='wol #2f4f5c',tepi_jubah='pita #b88e46',muka='wol #d8c9a2'); Z.BH['besi_helm'].update(kasar=.46); Z.BH['rantai']['ubin']=.028
# ================= gambar ukiran kuningan =================
A=Atlas(Z,'brass',1024,KUNING_); UV={}
def pita_tulis(nm,teks,x,y,W_=168): Pn=Ukir(W_,8.4,6.,KUNING_); Pn.alas(.12); tulis(Pn,teks,3.,W_-3.,4.2,5.2,H=.85); UV[nm]=A.panel(x,y,Pn,gelap=1.3)
pita_tulis('depan','IN·NOMINE·DNI·NOSTRI·IHV·SCS·SPS·DI',0,0); pita_tulis('belakang','ET·OMNIBVS·DECEMVS·AMEN·OSHERE·XPI',0,60); pita_tulis('kiri','IN·NOMINE·DNI·NOSTRI·IHV·SCS',0,120,120); pita_tulis('kanan','SPS·DI·ET·OMNIBVS·DECEMVS',0,180,120)
Pn=Ukir(120,14,6.,KUNING_); Pn.alas(.35)      # alis: guratan miring
for x in np.arange(-8,126,2.1): Pn.gores([(x,0),(x+4.2,5),(x+5.6,10),(x+5.2,14)],.62,.85,sela=.12,lunak=.4)
UV['alis']=A.panel(0,240,Pn)
Pn=Ukir(38,112,6.,KUNING_); Pn.alas(.10)      # pelindung hidung: dua hewan berjalin, makin ke bawah menjadi anyaman
Pn.jalin(11.5,50,15,56,4,16,tb=1.05); 
for sg in(1,-1): q=lambda L:[(19+sg*x,y) for x,y in L]; Pn.ular(q([(9,22),(3,17),(-4,22),(-8,31),(-2,38),(5,44),(2,51)]),1.5); Pn.ular(q([(13,30),(8,36),(3,30),(-2,26)]),.8,kepala=False,manik_=False); Pn.garis2(q([(5,10),(9,13),(6,16)]),.5)
Pn.bulat((19,14),1.7,1.); Pn.bulat((19,33),1.5,1.); UV['hidung']=A.panel(740,0,Pn)
Pn=Ukir(20,20,6.,KUNING_); UV['polos']=A.panel(740,700,Pn); A.simpan('ukir_kuningan')
# ================= pakaian =================
Z.celana('celana','wol_celana',bawah=-1.565,prof=((-.72,.008),(-.95,.011),(-1.10,.009),(-1.25,.004),(-1.55,.0015)),n=9500)
Z.sepatu('sepatu','kulit_sepatu',tinggi=.060,tepi='tepi_sepatu')
Z.baju('tunik','wol_tunik',hem=-1.10,lengan=ALL-.012,longgar=.003,lengan_prof=[(0,.004),(.25,.006),(.42,.004),(ALL,.0015)],kibar=.040,lipat=.022,tepi='pita_tenun',tepi_w=.016,tepi_di=('hem','lengan'),ikat=-.590,leher=-.140,n=14000)
Z.baju('rantai','rantai',hem=-.840,lengan=.200,tebal=.0050,longgar=.004,lengan_prof=[(0,.005),(.200,.008)],kibar=.020,lipat=.010,ikat=-.590,leher=-.150,n=18000)
Z.sabuk('sabuk','kulit_sabuk',y=-.590,w=.0130,logam='kuningan',ujung=.15)
LB=.74; lb=[(0,.0275),(.5,.0262),(.86,.0230),(.95,.0155),(1,.0008)]
KP=Kaku(); g=sarung_pedang(KP,LB,lb,logam='kuningan',gelang=(.085,),nm='sarung',ujung=.040,gelang_h=.012); Z.gantung(KP,g,sisi=1,logam='kuningan'); Z.tambah_medan(('sarung',))
# pisau panjang bermata satu, tergantung miring di pinggul kanan
KS=Kaku(); ls=[(0,.0165),(.6,.0165),(.80,.0125),(1,.0010)]; gs=sarung_pedang(KS,.30,ls,kulit='kulit',logam='kuningan',gelang=(.05,),nm='sax',ujung=.022,mulut=.012,gelang_h=.008); gagang_pedang(KS,'sax__gagang',GP=.046,w=.0118,t=.0088,lilit=0); balok(KS,'sax__kuningan',np.array([-.050,-.049,-.044,-.043]),np.array([.0100,.0125,.0125,.0100]),np.array([.0075,.0095,.0095,.0075]),2.4); Z.gantung(KS,gs,sisi=-1,logam='kuningan',pit=(40,50,60,70))
Z.jubah_mulus('jubah','wol_jubah',y1=-1.18,geser=-58,lebar=70.,lipat=.016,tepi='tepi_jubah',tepi_w=.022,bros='kuningan',halangan=('sarung__',))
# ================= helm Coppergate =================
Z.rambut(janggut=True,n=3000); ringan(K,'janggut__rambut',.5)
YB,YW=.050,-.036
H=Helm(Z,AX=.1045,AF=.1225,AB=.1215,CZ=0.,Yb=YB,Yt=.166,pang=2.15,profil=[(0,1),(.22,.965),(.45,.875),(.66,.735),(.83,.535),(.94,.315),(1,.03)])
H.kubah('besi_helm',teb=.0018,gulung=0,lapis='linen'); qk='kabuto_kubah'
Fw=lambda t,y,o=0.:(lambda t,y,o:(lambda r:np.stack([r*np.sin(t),y,r*np.cos(t)],-1))(H.Re(t)+o))(*np.broadcast_arrays(np.asarray(t,float),np.asarray(y,float),np.asarray(o,float)))
xe=lambda y:np.interp(y,[YW,0.,.020,.034,.044,.050,.0505],[.0900,.0895,.0870,.0800,.0685,.0520,.0120]); zt=np.linspace(0,1.45,600); tdx=lambda x:np.interp(x,Fw(zt,0*zt)[:,0],zt); te=lambda y:tdx(xe(y))
ys=np.r_[np.linspace(YW,.020,9),.027,.034,.039,.044,.0475,.0505]; us=np.linspace(0,1,73); K.lembar(f'{qk}__besi_helm',lambda u,y:Fw(te(y)+(2*np.pi-2*te(y))*u,y),us,ys,0.,.0018,lambda Q:Q*[1,0,1])
# sambungan: pita dahi, pita tengah, dan keping segitiga tampak sebagai lembar bertumpuk
t=np.linspace(-np.pi,np.pi,97); alur=H(t,0*t+.20,.0022); K.pipa(f'{qk}__besi_helm',alur[:-1],.0010,True,ns=4)
for sg in(1,-1):
    for x0 in(.0385,-.0385):      # tepi pita samping
        tt,ff=jalur_dome(H,'x',x0,.20,.86,21); p=H(tt,ff,.0018)*[sg,1,1]; K.pipa(f'{qk}__besi_helm',p,.0009,ns=4)
    tt,ff=H.garis_puncak(sg*.043,.20,45); k=ff<.80; p=H(tt,ff,.0018); [K.pipa(f'{qk}__besi_helm',p[i],.0009,ns=4) for i in(np.flatnonzero(k&(np.arange(45)<22)),np.flatnonzero(k&(np.arange(45)>22)))]
    a=np.array([sg*W(q) for q in(28,62,118,150)]); paku(K,f'{qk}__besi_helm',H(a,0*a+.17,.0016),H.n(a,0*a+.17),.0024,.0010)
# dua jambul rendah bersilang: pita bertulisan diapit dua rusuk
q=H.tahap('jambul',12,[0,.15,.02]); tt0,ff0=H.garis_puncak(0.,.10,81); m=40
def pita_jambul(ta,fa,tb,fb,uv,ujung=True):      # a dan b: garis tepi kiri dan kanan (t,f)
    Pa,Pb=H(ta,fa,.0018),H(tb,fb,.0018); nc=u_(H.n(ta,fa)+H.n(tb,fb)); n_=len(Pa); e=np.linspace(-1,1,n_); S=lambda u,v,o=0.:(lambda i,w:(Pa[i]*(1-w)+Pb[i]*w)+nc[i]*(.0012+np.asarray(o))[...,None])(np.round((np.asarray(u)+1)/2*(n_-1)).astype(int),((np.asarray(v)+1)/2)[...,None]); kulit_uv(K,f'{q}__ukir_kuningan',S,uv,o=np.zeros(1),us=e,vs=np.linspace(-1,1,3))
    for p in(Pa,Pb): gunduk(K,f'{q}__kuningan',p,nc,.0031,.0056,nj=8)
    if ujung:
        c=(Pa[-1]+Pb[-1])/2; s_=(Pa[-1]-Pb[-1])/2; d=u_(Pa[-1]-Pa[-4]); a=np.linspace(0,np.pi,9); gunduk(K,f'{q}__kuningan',c+np.cos(a)[:,None]*s_+np.sin(a)[:,None]*d*np.linalg.norm(s_),nc[-1],.0031,.0056,nj=8,tutup=False)
ia,fa=H.garis_puncak(.0068,.055,81); ib,fb=H.garis_puncak(-.0068,.055,81)
pita_jambul(ia[40:],fa[40:],ib[40:],fb[40:],UV['belakang']); pita_jambul(ia[:41][::-1],fa[:41][::-1],ib[:41][::-1],fb[:41][::-1],lambda a,b:UV['depan'](-np.asarray(a),-np.asarray(b)),False)
for sg in(1,-1):
    a1,f1=jalur_dome(H,'x',.0068,.135,.955,33); b1,f2=jalur_dome(H,'x',-.0068,.135,.955,33); pita_jambul(*((a1,f1,b1,f2) if sg>0 else (-a1,f1,-b1,f2)),UV['kiri'] if sg>0 else lambda a,b:UV['kanan'](-np.asarray(a),-np.asarray(b)))
# alis kuningan beralur yang menjadi bingkai lubang mata, ujungnya kepala hewan
q=H.tahap('alis',14,[0,.01,.14]); J=halus_garis([(.0085,.043),(.0160,.052),(.0300,.0585),(.0470,.0600),(.0640,.0565),(.0780,.0470),(.0875,.0330),(.0925,.0150),(.0940,-.006),(.0940,-.030)],5); tj=tdx(J[:,0]); dome=J[:,1]>YB; LPf=lambda y:(y-H.Yb)/H.LP
p=np.where(dome[:,None],H(tj,np.maximum(LPf(J[:,1]),0),.0016),Fw(tj,J[:,1],.0016)); p=N.gaussian_filter1d(p,1,axis=0,mode='nearest'); n_=u_(p*[1,0,1]/np.array([H.AX,1,H.AF])**2); e=np.linspace(0,1,len(p)); K2=Kaku(); fn=gunduk(K2,'ukir_kuningan',p,n_,.0072*np.interp(e,[0,.06,.2,.7,.84,.9,.97,1],[.75,.95,1.,.92,.80,.98,.70,.45]),.0052*np.interp(e,[0,.1,.8,.9,1],[.9,1,.9,1.15,.5]),uv=UV['alis'],nj=10)
t_=u_(np.gradient(p,axis=0)); s_=np.cross(t_,n_); ed=p-s_*.0080*np.sign((s_[len(p)//2]@[0,1.,0])); K2.pipa('kuningan',ed+n_*.0006,.0016,ns=6)
i=int(.90*len(p)); [K2.bola('kuningan',fn(i)+s_[i]*sg*.0030-n_[i]*.0006,.0015,(1,1,1),1) for sg in(1,-1)]; a=np.linspace(0,4.4,18); K2.pipa('kuningan',fn(len(p)-5)[None]+(s_[-5]*np.cos(a)[:,None]+t_[-5]*np.sin(a)[:,None])*np.linspace(.0052,.0016,18)[:,None]-n_[-5]*.0022,.0010,ns=4)
for nn,mm in K2.hasil().items(): K.tambah(f'{q}__{nn}',mm); K.tambah(f'{q}__{nn}',cermin([mm])[0])
# pelindung hidung condong ke depan
q=H.tahap('hidung',10,[0,-.02,.20]); z0=H.AF+.0030; Fh=lambda x,y,o=0.:(lambda x,y,o:np.stack([x,y-.35*o*0,z0+.44*np.clip(.046-y,0,1)+.0035*(1-(x/.018)**2)+o],-1))(*np.broadcast_arrays(np.asarray(x,float),np.asarray(y,float),np.asarray(o,float)))
g_=halus_garis([(0,.0560),(.0075,.0530),(.0100,.0440),(.0135,.0340),(.0172,.0240),(.0172,.0240),(.0128,.0120),(.0098,-.0040),(.0088,-.0220),(.0100,-.0400),(.0108,-.0500),(.0080,-.0580),(0,-.0615)],4); g_=np.vstack([g_,g_[::-1][1:-1]*[-1,1]])
keping_uv(K,f'{q}__ukir_kuningan',g_,Fh,lambda x,y:UV['hidung'](np.asarray(x)/.0190,(np.asarray(y)+.0030)/.0590),teb=.0026,h=.004,luar=lambda Q:0*Q+[0,.4,1.],rim=f'{q}__kuningan',rr=.0021)
# kepala hewan di antara alis
p=Fh(0*np.linspace(0,1,14),np.linspace(.073,.034,14),.0022); p[:,2]=np.maximum(p[:,2],H(0.,LPf(np.maximum(p[:,1],YB)),.0030)[:,2]); e=np.linspace(0,1,14); fn=gunduk(K,f'{q}__kuningan',p,[0,.25,1.],.0088*np.interp(e,[0,.25,.5,.8,1],[.80,1.,.85,.62,.40]),.0062*np.interp(e,[0,.3,.7,1],[.9,1.15,.85,.5]),nj=10); [K.bola(f'{q}__besi_gelap',fn(4)+np.array([sg*.0052,0,-.0012]),.0015,(1,1,1),1) for sg in(1,-1)]
for i in(7,9,11): a=np.linspace(-1,1,7); K.pipa(f'{q}__kuningan',fn(i)+np.stack([a*.0062,-.002*np.abs(a),-.0042*a**2],1),.0008,ns=4)
# pita kuningan di tepi bawah dan kawat gantungan
q=H.tahap('tepi',20,[0,-.03,0]); t=np.linspace(te(YW)+.06,2*np.pi-te(YW)-.06,81); gunduk(K,f'{q}__kuningan',Fw(t,0*t+YW+.0035,.0014),lambda_n:=u_(Fw(t,0*t,0.)*[1,0,1]),.0058,.0028,pang=4,nj=8); k=slice(16,65); K.pipa(f'{q}__besi_gelap',Fw(t[k],0*t[k]+YW-.0042,.0026),.0012,ns=5)
# pelindung pipi berengsel besi
q=H.tahap('pipi',24,[0,-.15,.03]); K2=Kaku(); sx=lambda z:H.AX*np.clip(1-(np.abs(z)/np.where(z>0,H.AF,H.AB))**2.15,.02,1)**(1/2.15)
def Fp(a,b,o=0.):
    a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); v=np.clip((1-b)/2,0,1); zf=np.interp(v,[0,.25,.5,.75,.90,1],[.0580,.0700,.0810,.0900,.0920,.0860]); zb=np.interp(v,[0,.25,.5,.75,.92,1],[-.0320,-.0250,-.0080,.0200,.0430,.0560]); z=(zf+zb)/2-a*(zf-zb)/2; g=1-.20*v**1.6; x=(sx(np.minimum(z,.088))+.0030)*g; nx=u_(np.stack([x/.0115,z/.0157],-1)); o=np.asarray(o)+0*a; return np.stack([x+nx[...,0]*o,-.0420-.128*v,z+nx[...,1]*o],-1)
lu=lambda Q:Q*[1,0,.5]; pelat_tepi(K2,'x',Fp,0.,lu,'besi_helm',nu=19,nv=25,sudut=(.0,.0),teb=.0018,gulung=.0022,jns_gulung='kuningan')
zh=.016; a=-(zh-.013)/.045; L1=np.array([Fw(tdx(0)+np.arctan2(sx(np.array(zh)),zh),y,.0022) for y in(-.0060,-.0200,-.0380)]); L2=np.array([Fp(a,b,.0026) for b in(.94,.72,.56)]); az=np.repeat([[0,0,1.]],3,0); K2.isi('x__besi_gelap',[Sj.pita(L1,az,.0018,.0125),Sj.pita(L2,az,.0018,.0125)]); pz=(L1[-1]+L2[0])/2
for i in range(5): z_=zh-.0112+.0056*i; K2.pipa('x__besi_gelap',np.array([pz-[0,0,zh-z_+.0022],pz-[0,0,zh-z_-.0022]])+[.0010,0,0],.0034,ns=8)
K2.pipa('x__besi_gelap',np.array([pz+[.0010,0,-.0160],pz+[.0010,0,.0160]]),.0014,ns=6); paku(K2,'x__besi_gelap',np.array([L1[0]+[.0014,-.003,-.006],L1[0]+[.0014,-.003,.006],L2[2]+[.0014,.003,-.006],L2[2]+[.0014,.003,.006]]),[[1.,0,0]],.0019,.0012)
for b in(.35,-.15,-.55): rantai_cincin(K2,'x__kuningan',np.array([Fp(.95,b,.0012),Fp(1.02,b-.01,.0020),Fp(1.14,b-.02,.0010)]),.0026,.0007,[1.,0,0])
for nn,mm in K2.hasil().items(): mm=mm[:4]; K.tambah(nn.replace('x__',q+'__'),mm); K.tambah(nn.replace('x__',q+'__'),cermin([mm])[0])
H2=Helm(Z,AX=H.AX+.0012,AF=H.AF+.0012,AB=H.AB+.0012,CZ=0.,Yb=YW-.0045,Yt=.166,pang=2.15); H2.tirai('rantai',rb=.158,mk=.045,buka=80,cincin='besi_gelap',n=13000); H2.tali_dagu(z=.020,turun=.118)
# ================= pedang dan perisai =================
T=Kaku(); pedang_tangan(T,'pedang',LB,lb,logam='baja',hias='perak',palang=.046,GP=.046,bong=None,ht=.0080); palang_pedang(T,'pedang__perak',-.052,L=.036,h=.0060,t=.0105)
for x,h,w in((0,.0230,.0108),(.0190,.0150,.0085),(-.0190,.0150,.0085)): balok(T,'pedang__perak',-.057-np.linspace(0,1,7)*h,np.maximum(w*np.sqrt(np.clip(1-np.linspace(0,1,7)**2.6,0,1)),.0012),np.maximum(.0092*np.sqrt(np.clip(1-np.linspace(0,1,7)**2.6,0,1)),.0010),2.3,x=x)
S=Kaku(); RS=.420; dl,bl=perisai_lingkar(S,RS,.040,TK=.009,umbo='besi',umbo_h=.088,umbo_r=.076,paku_='besi'); papan_hemat(S,RS,.040,.009); zs=lambda r:-.040*(r/RS)**2+.0006
for k in range(8):      # jahitan dan penguat kecil kuningan di muka perisai
    a=W(45*k+22.5); c=.290*np.array([np.sin(a),np.cos(a)]); kubah_=None; bubut(S,'perisai__kuningan',np.array([-.002,.0030,.0042]),np.array([.0170,.0150,.0003]),16,R=np.array([[1.,0,0],[0,0,-1.],[0,1.,0]]),T=np.array([*c,zs(.290)]))
Z.ikut=dict(janggut='helm'); hitung(Z,24,T=T,S=S)
Z.selesai(['celana','sepatu','tunik','rantai','sabuk','sarung','sax','jubah','helm','pedang','perisai'],'helm',kanan=dict(K=T,grup='pedang',nama='pedang',r=.0135,titik=(-.36,-.60,.25),poros=(-.20,1.,.42),mata=(0,-.4,1.)),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=[0,0,-.046],r=.0098))
