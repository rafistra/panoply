# Bangsawan Kipchak sekitar 1240 menurut kurgan Chungul: kaftan sutra, rantai, helm sepuh emas dengan setengah topeng
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/eastern/kit.py').read(),'eastern/kit.py','exec'))
Z=Zirah('kipchak'); K=Z.K
Z.bahan('rantai','rantai_gelap','besi','besi_gelap','besi_tempa','perak','emas','linen','tali_kulit','sol','gagang','kulit','tanduk','urat','tali_busur','bulu_panah','kayu_panah','rambut_kepala','tepi_sepatu',kulit_bot='kulit #5b3220',wol_celana='wol #5a4b38',sutra_kaftan='sutra #97262a',sutra_biru='sutra #27355f',emas_sepuh='emas #d3a446',sutra_sabuk='sutra #5b2740',kulit_sarung='kulit #2c1f1a',pita_puncak='sutra #97262a')
Z.celana('celana','wol_celana',bawah=-1.40,prof=((-.72,.012),(-.95,.026),(-1.10,.024),(-1.22,.010),(-1.40,.002)))
Z.sepatu('bot','kulit_bot',tinggi=.290,tepi='tepi_sepatu',longgar=.003)
Z.baju('kaftan','sutra_kaftan',hem=-1.14,lengan=ALL-.012,longgar=.003,lengan_prof=[(0,.005),(.25,.007),(.42,.004),(ALL,.002)],kibar=.060,leher=-.118,lipat=.030,nl=12,buka='silang',tepi='sutra_biru',tepi_w=.030,tepi_di=('hem','lengan','buka'),ikat=-.590)
Z.baju('rantai','rantai',hem=-.90,lengan=.285,tebal=.0052,longgar=.004,lengan_prof=[(0,.005),(.22,.008),(.285,.012)],kibar=.034,lipat=.010,leher=-.124,ikat=-.590,n=26000)
Z.sabuk('sabuk','sutra_sabuk',y=-.590,w=.0125,logam='emas_sepuh',keping=13,jns_keping='kotak',ujung=.24)
U=np.minimum(Z.B,Z.L); t=np.linspace(W(14),W(346),141); d=np.stack([np.sin(t),0*t,np.cos(t)],-1); yy=-.150-.030*np.cos(t); R=radius(U,Z.lo,Z.h,np.stack([0*t,yy,0*t-.003],-1),d,.26); R=np.maximum(N.gaussian_filter1d(R,14,mode='nearest'),R-.006); p0=np.stack([0*t,yy,0*t-.003],-1)+d*(R+.0075)[:,None]
for k in(0,np.pi): a=t*26+k; K.pipa('grivna__emas',p0+.0026*(np.cos(a)[:,None]*d+np.sin(a)[:,None]*np.array([0,1.,0])),.0030,ns=7)
[K.bola('grivna__emas',q,.0070,(1,1,1),2) for q in(p0[0],p0[-1])]; Z.tambah_medan(('grivna',))
Z.rambut(janggut=False,nm='rambut')
H=Helm(Z,AX=.1030,AF=.1210,AB=.1220,Yb=.024,Yt=.196,profil=[(0,1),(.16,.985),(.36,.905),(.56,.755),(.75,.54),(.90,.29),(1,.04)]); E='emas_sepuh'
H.kubah(E,gulung=.0016); H.pita_datar(E,0,.115,teb=.0012,tepi=E); e=np.linspace(-np.pi,np.pi,181)
for k in(0,np.pi): K.pipa('kabuto_dahi__'+E,H(e[:-1],.0575+.030*np.sin(e[:-1]*18+k),.0034),.0013,True,ns=5)
H.puncak(E,((0,.016),(.004,.013),(.008,.008),(.016,.0065),(.018,.0085),(.021,.0085),(.023,.005),(.026,.0006))); H.K.pipa('kabuto_puncak__'+E,np.stack([.0085*np.cos(e[::9][:-1]),H.ya+.006+.0085*np.sin(e[::9][:-1]),0*e[::9][:-1]+H.za],1),.0018,True,ns=6)
q=H.tahap('pitakain',16,[0,.05,-.14]); e=np.linspace(0,1,18)
for sg in(1,-1): p=np.stack([sg*(.006+.018*e+.010*np.sin(5*e)),H.ya-.002+.012*np.sin(e*3)-.20*e**1.5,H.za-.006-.155*np.sqrt(e)-.02*e],1); K.isi(f'{q}__pita_puncak',[Sj.pita(p,np.repeat([[1.,0,0]],18,0),.0014,.0110)])
H.topeng('besi',y0=-.046,y1=.030,sudut=70.,jarak=.0085,mata=((.033,-.002),(.0165,.0080)),relief=lambda x,y:.0200*np.exp(-(x/.0100)**2)*ss((.016-y)/.045)*1.0+.0042*np.exp(-((y-.0125-.005*np.cos(x*55))/.0042)**2)*(np.abs(x)<.062),engsel=None,tepi='besi_tempa',nv=61)
H.tirai('rantai_gelap',rb=.150,mk=.07,buka=0.,muka=-.036,cincin='besi_tempa',n=15000)
LB=.80; lb=[(0,.0170),(.4,.0160),(.78,.0145),(.84,.0150),(.95,.0100),(1,.0005)]
KP=Kaku(); g=sarung_pedang(KP,LB,lb,RC=1.9,logam='perak',gelang=(.10,.36),nm='sabel',gelang_h=.013,ujung=.055); palang_pedang(KP,'sabel__perak',.012,L=.050,h=.0050,t=.0070,ujung=1.5); gagang_pedang(KP,'sabel__gagang',w=.0125,t=.0090,lilit=0); bonggol(KP,'sabel__perak',-.044,'kacang',r=.0135,t=.0075); Z.gantung(KP,g,sisi=1,logam='emas_sepuh')
KW=Kaku(); g=tabung_panah(KW,L=.66,w0=.046,w1=.072,hias='perak'); Z.gantung(KW,g,sisi=-1,pit=(44,50,56),yaw=(-6,0,6),zz=(-.03,0,.03),tali_w=.0060)
BS=Kaku(); busur(BS)
Z.ikut=dict(rambut='helm')
Z.selesai(['celana','bot','kaftan','rantai','sabuk','grivna','helm','sabel','panah','busur'],'helm',kiri=dict(K=BS,grup='busur',nama='busur',r=.0128,titik=(.40,-.60,.24),poros=(.05,1,.16),mata=(1,0,-.25)))
