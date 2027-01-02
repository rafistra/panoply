# Zirah no. 13 di gudang senjata Churburg (Castel Coira, Tirol Selatan), buatan Italia utara sekitar 1360-1390
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/europe/medieval.py').read(),'europe/medieval.py','exec'))
Z=Zirah('churburg'); K=Z.K
Z.bahan('rantai','baja','besi_gelap','besi_tempa','kuningan','linen','kulit_sabuk','tali_kulit','sol','gagang','lubang','sarung_kulit','kulit_sarung',hose='wol_halus #40485a',berlapis='kapitan #c9b88f',kulit_sepatu='kulit #33241c',pita_kuningan='logam_kilap #c39a4c')
Z.celana('celana','hose',bawah=-1.545,prof=((-.72,.003),(-.95,.003),(-1.10,.0025),(-1.20,.0015),(-1.55,.0010)),lipat=.0012)
Z.sepatu('sepatu','kulit_sepatu',tinggi=.050,lancip=.032)
Z.baju('berlapis','berlapis',hem=-.820,lengan=ALL-.020,tebal=.0066,longgar=.001,lengan_prof=[(0,.002),(.25,.002),(.42,.001),(ALL,.000)],kibar=.012,lipat=.003,leher=-.108,ikat=-.580,n=8000)
kaki(Z,'baja',y0=-.835,y_kaki=-1.555,sayap=.038,sayap_bentuk='ginjal',lame_atas=0,miring=.012,lutut=.016)
Z.baju('rantai','rantai',hem=-.800,lengan=.215,tebal=.0044,longgar=.001,lengan_prof=[(0,.002),(.10,.002),(.215,.006)],kibar=.018,lipat=.006,leher=-.116,ikat=-.585,n=17000)
# dada: satu lempeng tengah dan empat lempeng di tiap sisi, tanpa pelat punggung
Ty,Tv=zip(*[(0,-.214),(16,-.208),(27,-.192),(40,-.190),(47,-.214),(56,-.288),(68,-.358),(82,-.388),(104,-.394)]); yt=Pc(np.array(Ty,float),np.array(Tv)); yb=lambda d:-.578-.006*np.cos(W(d)*2)
B0=np.minimum(Z.B,.2); F0=Z.keliling_badan(-.605,-.165,lebih=.0070,halus=(3.,3.)); lu=F0.T.luar
F=lambda t,y,o=0.:F0(t,y,np.asarray(o,float)+.030*np.clip(np.cos(t),0,1)**1.2*np.exp(-((np.asarray(y,float)+.375)/.115)**2)+.006*np.exp(-((np.asarray(y,float)+.60)/.030)**2))
def lempeng(a,b,o,nu,pinggir):
    G=lambda u,v,e=0.:(lambda u,v,e:(lambda d:F(W(d),yb(np.abs(d))+(yt(np.abs(d))-yb(np.abs(d)))*v,o+e))(a+(b-a)*u))(*_bc2(u,v,e)); us=np.linspace(0,1,nu); vs=np.linspace(0,1,27); pelat(K,'dada','baja',G,us,vs,.0015,lu,rim='baja',rr=.0018)
    w=.0062; d_=a+(b-a)*us; p=G(us,0*us+1)-[0,1,0]*np.array([0,w+.002,0]); H_=lambda u,z,e=0.:(lambda u,z,e:(lambda d:F(W(d),yt(np.abs(d))+z,o+e+.0016))(a+(b-a)*u))(*_bc2(u,z,e)); c=H_(us[1:-1],-w-.0016,.0004); wd=u_(H_(us[1:-1],0.)-H_(us[1:-1],-2*w)); K.isi('dada__pita_kuningan',[Sj.pita(c,wd,.0010,w)])
    for e in pinggir:      # pita kuningan di sisi tegak dan paku tali kulit di baliknya
        uu=.0115*57.3/.155/(b-a) if b>a else 0; uu=abs(uu)*.55; ue=e*(1-uu)+(1-e)*uu; v=np.linspace(.03,.94,31); p=G(0*v+ue,v,.0019); wd=u_(G(0*v+ue+.02,v)-G(0*v+ue-.02,v)); paku(K,'dada__besi_tempa',G(0*v[::4]+ue,v[::4],.0016),lu(G(0*v[::4]+ue,v[::4])),.0032,.0018)
    q=np.linspace(.08,.92,max(3,int((b-a)/9)) if b>a else max(3,int((a-b)/9))); paku(K,'dada__kuningan',H_(q,0*q-w-.0016,.0012),lu(H_(q,0*q)),.0021,.0014); paku(K,'dada__besi_tempa',G(q,0*q+.035,.0016),lu(G(q,0*q+.035)),.0032,.0018)
for sg in(1,-1):
    for a,b,o in((84,103,.0006),(66,87,.0024),(48,69,.0042),(23,51,.0060)): lempeng(sg*a if sg>0 else -b,sg*b if sg>0 else -a,o,13 if b-a<24 else 17,(1,) if sg>0 else (0,))
lempeng(-26,26,.0078,29,(0,1))
x=np.linspace(0,1,15)
for sg in(1,-1): K.pipa('dada__baja',F(W(sg*23*(1-x)),-.258-.088*x,.0104),.0034,ns=8); paku(K,'dada__besi_tempa',F(W(sg*23*(1-x[1::6])),-.258-.088*x[1::6],.0132),lu(F(W(sg*23*(1-x[1::6])),-.258-.088*x[1::6])),.0026,.0014)
for sg in(1,-1): Z.tali_penuh('dada','kulit_sabuk',[sg*.112,-.172,-.018],[sg*.104,-.232,Z.CZ+.10],[-sg*.128,-.500,Z.CZ-.02],w=.0095,off=.0010)
y_=-.505; a=np.linspace(W(101),W(259),49); d=np.stack([np.sin(a),0*a,np.cos(a)],-1); R=radius(np.minimum(Z.B,.2),Z.lo,Z.h,np.array([0,y_,Z.CZ])+0*d,d,.34); R=np.maximum(N.gaussian_filter1d(R,2.,mode='nearest'),R)+.0012; p=np.array([0,y_,Z.CZ])+d*R[:,None]; K.isi('dada__kulit_sabuk',[Sj.pita(p,np.repeat([[0,1.,0]],49,0),.0026,.0095)]); c=p[24]; K.pipa('dada__besi_tempa',c+np.array([[x,y,-.0030] for x,y in((-.011,-.013),(.011,-.013),(.011,.013),(-.011,.013))]),.0016,True,ns=6); K.pipa('dada__besi_tempa',np.array([c+[0,-.013,-.0030],c+[0,.013,-.0030]]),.0013,ns=5)
Z.tambah_medan(('dada__',))
# lengan: pelat lengan atas setengah terbuka, siku bersayap jantung, pelindung lengan bawah berengsel, semuanya bertepi kuningan
PK='pita_kuningan'
gelang(Z,'lengan','baja',.050,.205,1,sudut=112.,uv=(1,1),rim=PK,rr=.0026,naik=.0045,cembung=.004,nu=35,nv=11,paku_='kuningan')
gelang(Z,'lengan','baja',.300,.498,1,uv=(1,1),rim=PK,rr=.0026,cembung=.004)
siku(Z,'lengan','baja',rim=PK,rr=.0030,lebar=30,sayap=46,naik_sayap=.012,kipas=False,uv=(1,1),paku_='kuningan')
Z.tambah_medan(('lengan__',),badan=False)
sarung_pelat(Z,'sarungtangan','baja',gaya='jari',manset=.070,kembang=.030,rim=PK,rr=.0030,bahan_jari='baja',paku_='kuningan')
H=Basinet(Z,[(0,.046),(30,.046),(44,.040),(50,.010),(58,-.055),(68,-.092),(82,-.102),(110,-.100),(145,-.090),(180,-.086)],Yb=.050,Yt=.240,condong=-.024)
H.cangkang('baja'); H.aventail('rantai',rb=.198,jarak=.0122,n=14000,a0=46.,jumlah=18,paku_='kuningan',naik=.011)
H.moncong('baja',pita=PK,lubang=[(-x,y) for i,y in enumerate((-.040,-.050,-.060,-.070,-.080)) for x in np.arange(.020,.060-.003*i,.0085)+.004*(i%2)])
LB=.80; lb=[(0,.0240),(.3,.0220),(.7,.0165),(.92,.0100),(1,.0004)]
Z.sabuk('sabuk','kulit_sabuk',y=-.735,w=.0150,tebal=.0036,logam='kuningan',keping=14,jns_keping='bulat',ujung=.10)
KP=Kaku(); g=sarung_pedang(KP,LB,lb,logam='kuningan',gelang=(.05,.18),nm='sarung'); Z.gantung(KP,g,sisi=1,logam='besi_tempa')
T=Kaku(); pedang_tangan(T,'pedang',LB,lb,logam='baja',hias='besi',palang=.092,GP=.056,bong='cakram',br=.025)
Z.ikut=dict(sabuk='sarung',betis='paha')
Z.selesai(['celana','berlapis','sepatu','paha','rantai','dada','lengan','sarungtangan','sarung','helm','pedang'],'helm',kanan=dict(K=T,grup='pedang',nama='pedang',r=.0140,titik=(-.36,-.60,.25),poros=(-.20,1.,.42),mata=(0,-.4,1.)))
