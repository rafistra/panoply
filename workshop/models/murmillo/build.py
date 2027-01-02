# Murmillo sekitar tahun 70: helm berjambul tinggi berelief Roma (MANN 5674), perisai besar, satu pelindung kaki pendek
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/roman/kit.py').read(),'roman/kit.py','exec'))
Z=Zirah('murmillo'); K=Z.K
Z.bahan('besi','besi_tempa','besi_gelap','besi_terang','perunggu','perunggu_terang','linen','linen_cawat','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','kayu_gagang','kayu','kayu_perisai','tali_pegangan','tepi_perisai','kulit','tepi_sepatu','kuningan','tulang_gagang','gelap',kain_bantal='linen #d6ccb4',perunggu_pudar='perunggu_terang #c0a060',tali_gelap='kulit #4a3324',muka=dict(jenis='ubin',peta='shield.jpg',kasar=.6),rusuk='kayu #5a3c26')
Z.cawat('cawat','linen_cawat',sabuk='kulit_sabuk',logam=None,y=-.590,turun=-.960,w=.048,sisi=.19); [Z.K.pipa('cawat__tali_gelap',Z.Sb(np.linspace(0,2*np.pi,121)[:-1],v,.0036),.0016,True,ns=5) for v in(-.5,0,.5)]
Z.bantalan_kaki('bantalan','kain_bantal',y0=-1.030,y1=-1.500,tebal=.016,gel=.050,tali='tali_gelap',sisi=1)
def hiasan(a,x): a_=a*.065; v=(x-.050)-1.1*np.abs(a_); r=.0020*np.exp(-(v/.0030)**2)*(x>.045)*(x<.19); b=.0045*np.exp(-((a_/.010)**2+((x-.205)/.034)**2))+.0040*np.exp(-((a_/.0085)**2+((x-.160)/.010)**2)); return r+b+.010*ss((.035-x)/.035)
Z.pelindung_kaki('betis','perunggu_terang',y0=-1.170,y1=-1.492,sudut=104,lebih=.0060,relief=hiasan,tali='tali_gelap',n_tali=3,nu=45,nv=67); Z.satu_kaki(('betis__',),1)
Z.manica_kain('lengan','kain_bantal',n=14,tebal=.0070,sisi=-1,tali='tali_gelap',tangan=True)
lub=[(t,y,.0074) for j,y in enumerate((.026,.009,-.008,-.025)) for t in np.arange(8.5+4.6*(j%2),58,9.2)]
H=helm_pinggiran(Z,'perunggu_pudar',Yt=.180,depan=.085,samping=.095,belakang=.095,lengkung=.55,turun_b=.75,lubang=lub,y1=-.155,dagu=.78,kerah=.038)
G=[(.105,.120),(.128,.150),(.150,.200),(.168,.262),(.168,.262),(.160,.284),(.10,.302),(.03,.308),(-.05,.296),(-.110,.258),(-.146,.196),(-.158,.120),(-.148,.060)]; H.jambul_pelat('perunggu_pudar',G,isi=.026,rusuk=(.008,),titik=None); g=halus_garis(np.array(G),8); [K.pipa('kabuto_jambul__perunggu_pudar',np.stack([0*g[:,0]+x,g[:,1],g[:,0]],1),.0062,ns=8) for x in(-.0075,.0075)]
KV=Kanvas(.34,.13,px=2600); KV.orang((0,-.052),.108,rok=.20,v=185,helm=True,kanan=((.16,.66),(.20,.95)),kiri=((-.16,.62),(-.22,.46))); KV.garis([(.022,-.050),(.022,.056)],.0026,200)
for sg in(1,-1): KV.orang((sg*.050,-.052),.072,balik=-sg,rok=.10,v=160,lutut=((-.02,.18),(.14,.22)),kanan=((.16,.70),(.30,.80))); KV.orang((sg*.100,-.050),.082,balik=-sg,rok=.24 if sg>0 else .04,v=155,kanan=((-.12,.55),(-.16,.42))); KV.garis([(sg*.135,-.050),(sg*.135,.030)],.0045,150); KV.bulat((sg*.135,.018),.014,165,.016); KV.garis([(sg*.122,-.004),(sg*.148,-.004)],.006,150); KV.bulat((sg*.135,.042),.0085,175)
relief_helm(H,KV,'perunggu_pudar',tinggi=.0078,f=.47,n=(140,66))
T=Kaku(); gladius_terhunus(T,jenis='pompeii',LB=.45)
c=Cat(.60,1.00,'#c0922f',px=900); [c.garis([(x,-.5),(x,.5)],'#a67c26',.004) for x in np.linspace(-.27,.27,10)]; c.bingkai(.018,.026,'#4a2c1a'); [c.poli([(sx*.235,sy*.425),(sx*.115,sy*.425),(sx*.115,sy*.398),(sx*.207,sy*.398),(sx*.207,sy*.290),(sx*.235,sy*.290)],'#4a2c1a') for sx in(1,-1) for sy in(1,-1)]; c.simpan(AS(Z)+'shield.jpg')
S=Kaku(); SP=scutum(.50,1.00,.18,'persegi'); qp=perisai_siap(S,SP,muka='muka',dalam='kayu_perisai',genggam=.046); spina(S,SP,'rusuk',w0=.008,w1=.012,h1=.010); umbo(S,SP,'perunggu_terang',r=.046,h=.042,flens=.020)
Z.selesai(['cawat','bantalan','betis','lengan','helm','pedang','perisai'],'helm',kanan=dict(K=T,grup='pedang',nama='pedang',r=.0135,titik=(-.36,-.60,.22)),perisai=qp)
