# Prajurit Bizantium dengan sifon tangan api Yunani sekitar 950 menurut naskah Vat. gr. 1605
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/greek/kit.py').read(),'greek/kit.py','exec'))
Z=Zirah('apiyunani'); K=Z.K
Z.bahan('besi','besi_gelap','besi_tempa','perunggu','linen','kulit_sabuk','tali_kulit','kulit_sarung','sol','gagang','tepi_sepatu','kayu',merah='wol_halus #7c2822',merah_dalam='wol_halus #7c2822',bot_='kulit #6b4426',tudung_='wol #4b3222',sifon_='logam #a8934f',gelang_='logam #6e4c2c',kayu_gagang='polos #6b4526')
Z.baju('kemeja','linen',hem=-.940,lengan=.060,tebal=.0058,longgar=.002,kibar=.012,lipat=.006,leher=-.110,ikat=-.600)
Z.baju('tunik','merah',hem=-1.000,lengan=.300,tebal=.0046,longgar=.002,lengan_prof=[(0,.000),(.18,.001),(.30,.010)],kibar=.064,lipat=.030,leher=-.122,ikat=-.615,cekik=.014)
Z.dalam_tertutup('kemeja','tunik',-.165)
from scipy.interpolate import RegularGridInterpolator as RG_      # panel sisi badan di bawah ketiak: pada pose diam lengan dan badan tunik menyatu, jadi tanpa panel ini terlihat celah saat lengan terangkat
_r=RG_((np.array([-.52,-.46,-.42,-.38,-.325]),W(np.array([62,75,85,95,105,118]))),np.array([[.150,.155,.155,.153,.151,.147],[.155,.158,.162,.163,.161,.159],[.158,.161,.168,.168,.165,.168],[.166,.168,.166,.160,.158,.172],[.162,.162,.158,.152,.152,.164]])-.0015,bounds_error=False,fill_value=None)
for sg in(1,): K.lembar('tunik__merah_dalam',lambda t,y,sg=sg:(lambda t,y:np.stack([sg*_r(np.stack([y,t],-1))*np.sin(t),y,Z.CZ+_r(np.stack([y,t],-1))*np.cos(t)],-1))(*np.broadcast_arrays(np.asarray(t,float),np.asarray(y,float))),W(np.linspace(62,118,17)),np.linspace(-.52,-.325,17),0.,.0008,lambda Q:(np.asarray(Q)-[0,0,Z.CZ])*[1,0,1])
Z.sepatu('bot','bot_',tinggi=.240,tepi='tepi_sepatu',longgar=.003)
Z.sabuk('sabuk','kulit_sabuk',y=-.612,w=.0150,logam='perunggu',ujung=.14)
KP=Kaku(); LB=.70; lb=[(0,.0220),(.5,.0200),(.90,.0150),(1,.0008)]; g=sarung_pedang(KP,LB,lb,logam='perunggu',gelang=(.05,.18),nm='pedang'); palang_pedang(KP,'pedang__besi_gelap',.010,L=.042,h=.0060,t=.0090); gagang_pedang(KP,'pedang__gagang',GP=.045); bonggol(KP,'pedang__besi_gelap',-.045,'bola',r=.016); Z.telamon(KP,g,w=.0100)
H=Helm(Z,AX=.1000,AF=.1190,AB=.1260,Yb=.046,Yt=.255,pang=2.1,profil=[(0,1),(.14,.99),(.30,.91),(.46,.77),(.62,.58),(.78,.37),(.92,.17),(1,.03)],condong=-.022,relief=lambda t,f:.0022*np.sin(3*t+5*f)*np.exp(-((f-.5)/.3)**2)); H.kubah('tudung_',gulung=.0026)
H.dinding_garis('tudung_',[(180,.158),(160,.157),(138,.150),(118,.138),(100,.126),(86,.116),(77,.104),(72,.080),(66,.046),(54,.016),(38,.003),(18,.000),(0,.000)],lu=lambda t,d:.018*np.clip((d-.100)/.05,0,1)*ss((q_(t)-90)/40)-.014*np.sin(np.clip(d/.12,0,1)*np.pi)*ss((q_(t)-64)/40),rr=.0024)
# sifon tangan: sumbu tabung +x, tangan kanan di gagang piringan belakang (sumbu y)
T=Kaku(); R9=np.array([[0,1.,0],[-1.,0,0],[0,0,1.]])      # bubut menyusuri y dipetakan ke +x
bubut(T,'sifon__sifon_',np.array([0,.002,.030,.034,.300,.304,.360,.430,.505,.520,.560,.562]),np.array([.002,.060,.066,.068,.068,.066,.056,.032,.019,.0165,.0165,.0110]),40,R=R9,T=np.array([.075,0,0]))
for x in(.110,.175,.240,.310,.372): T.pipa('sifon__gelang_',np.stack([0*e_+x,.0685*np.cos(e_),.0685*np.sin(e_)],1) if False else np.stack([0*np.arange(48)+x,.0690*np.cos(np.arange(48)*np.pi/24),.0690*np.sin(np.arange(48)*np.pi/24)],1),.0045,True,ns=7)
T.pipa('sifon__gelang_',np.stack([0*np.arange(36)+.600,.0185*np.cos(np.arange(36)*np.pi/18),.0185*np.sin(np.arange(36)*np.pi/18)],1),.0034,True,ns=6)
bubut(T,'sifon__sifon_',np.array([0,.001,.006,.009,.010]),np.array([.004,.088,.092,.088,.004]),44,R=R9,T=np.array([.045,0,0])); T.pipa('sifon__besi_gelap',np.array([[.050,0,0],[.080,0,0]]),.016,ns=14)
y=np.linspace(-1,1,21); T.pipa('sifon__kayu_gagang',np.stack([0*y,.052*y,0*y],1),.0120,ns=12); [T.pipa('sifon__sifon_',np.array([[0,sg*.052,0],[.020,sg*.060,0],[.047,sg*.058,0]]),.0070,ns=8) for sg in(1,-1)]
xh=.275; q=np.linspace(0,1,16); T.pipa('sifon__kayu_gagang',np.stack([xh+.0*q-.030*np.sin(q*np.pi*.5)**6,-.062-.190*q,0*q],1),.0135*np.interp(q,[0,.1,.9,1],[1.15,1,1,.9]),ns=12); T.pipa('sifon__gelang_',np.array([[xh,-.060,0],[xh,-.076,0]]),.0185,ns=14)
T.pipa('sifon__sifon_',np.array([[.585,.016,0],[.590,.040,0],[.612,.050,0],[.640,.046,0]]),.0052,ns=8); bubut(T,'sifon__sifon_',np.array([0,.002,.012,.013]),np.array([.004,.012,.013,.006]),18,R=np.eye(3),T=np.array([.640,.044,0]))      # lampu penyala di mulut
mt=u_(np.array([.62,0,.785])); p0=np.array([-.245,-.520,.130])
Z.selesai(['kemeja','bot','tunik','sabuk','helm','pedang','sifon'],'helm',kanan=dict(K=T,grup='sifon',nama='gagang belakang sifon',r=.0120,titik=tuple(p0),poros=(0,1,0),mata=tuple(mt),dua_tangan=dict(r=.0135,nama='gagang bawah sifon',titik=tuple(p0+mt*xh+np.array([0,-.165,0])),poros=(0,1,0))))
