# Prajurit berperisai Pasukan Hitam sekitar 1480: setengah zirah pelat, sallet, pavis Santo Georgius menurut Wien Museum 126135
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/eastern/kit.py').read(),'eastern/kit.py','exec'))
Z=Zirah('corvinus'); K=Z.K
Z.bahan('rantai','baja','besi','besi_gelap','besi_tempa','linen','kulit_sabuk','tali_kulit','sol','kulit_sarung','gagang','kulit','tepi_perisai','papan','tali_pegangan',kulit_sepatu='kulit #2b211c',hose='wol_halus #8c2a28',jaket='wol #2a2729',muka=dict(jenis='ubin',peta='shield.jpg',kasar=.55))
import os; AS=os.path.join(os.getcwd(),'assets/site/armours',Z.id)+'/'; os.makedirs(AS,exist_ok=True)

from eastern.saint import santo,gagak,daun; im=kanvas(640,1170,'#7a1f22'); P_=lambda pts,c,g='#23160f',t=3:poli(im,pts,c,g,t); L_=lambda pts,c,t=5:garis(im,pts,c,t); PR='#c9c6bb'; EM='#cf9f3f'; HJ='#3f6b3c'; asp=640/1170
L_([(.05,.028),(.95,.028),(.95,.972),(.05,.972),(.05,.028)],EM,8)
for sg,pan in((-1,'kiri'),(1,'kanan')):
    x0=.5+sg*.335; ys=np.linspace(.90,.24,40); L_([(x0+.022*np.sin(y*26)*sg,y) for y in ys],HJ,9)
    for i,y in enumerate(np.linspace(.86,.30,11)):
        s_=1 if i%2 else -1; x1=x0+.022*np.sin(y*26)*sg; daun(im,x1,y,s_); i%3==0 and bulat(im,(x1-s_*.020,y-.004),.015,EM,'#5c3c12',2)
    bulat(im,(x0,.150),.118,EM,'#4a2f10',5); bulat(im,(x0,.150),.098,'#25426e','#4a2f10',3); hx,hy=.072,.064*1.05
    pr_=[(x0-hx,.150-hy),(x0+hx,.150-hy),(x0+hx,.150+.01),(x0,.150+hy*1.15),(x0-hx,.150+.01)]
    if sg<0: P_(pr_,PR); [P_([(x0-hx*k,y),(x0+hx*k,y),(x0+hx*k2,y+.0165),(x0-hx*k2,y+.0165)],'#a8292a',None) for y,k,k2 in((.150-hy,1,1),(.150-hy+.033,1,1),(.150-hy+.066,1,1),(.150-hy+.099,.62,.36))]
    else: P_(pr_,'#2b4a7c'); gagak(im,x0-.008,.143,1.05)
santo(im); P_([(.455,.872),(.545,.872),(.545,.925),(.5,.952),(.455,.925)],PR); [P_([(.455,y),(.545,y),(.545,y+.011),(.455,y+.011)],'#a8292a',None) for y in(.872,.894,.916)]; simpan_cat(im,AS+'shield.jpg',aus=.55)
Z.celana('celana','hose',bawah=-1.545,prof=((-.72,.003),(-.95,.003),(-1.10,.0025),(-1.20,.0015),(-1.55,.0010)),lipat=.0012)
Z.sepatu('sepatu','kulit_sepatu',tinggi=.050)
Z.baju('jaket','jaket',hem=-.820,lengan=ALL-.012,tebal=.0065,longgar=.003,lengan_prof=[(0,.003),(.25,.006),(.42,.004),(ALL,.001)],kibar=.018,lipat=.010,leher=-.104,ikat=-.580)
Z.baju('rantai','rantai',hem=-.855,lengan=.170,tebal=.0048,longgar=.001,lengan_prof=[(0,.002),(.17,.004)],kibar=.022,lipat=.008,leher=-.112,ikat=-.580,n=21000)
Z.zirah_dada('zirah','baja',y0=-.600,y_leher=-.196,y_ketiak=-.372,ruang=.008,relief=lambda t,y:.026*np.clip(np.cos(t),0,1)**1.5*np.exp(-((y+.40)/.115)**2)+.0040*np.exp(-(((y+.47-.10*np.abs(np.sin(t)))/.006)**2))*np.clip(np.cos(t),0,1)**.5,kembang=.012,tepi=.0036,nu=49,nv=41)
Z.rok_bilah('zirah','baja',-.592,5,h=.036,kembang=.0065,paku_='besi_tempa'); Z.tambah_medan(('zirah',))
Z.bilah_bahu('lengan','baja',-.050,.250,6,sudut=108,paku_='besi_tempa',bentuk=lambda a,v:.010*np.exp(-((v-.25)/.20)**2)*np.clip(1-a**2,0,1))
Z.pelindung_lengan('lengan','baja',x0=-.035,sudut=150,siku=.020,tali='tali_kulit',tepi=.0018,relief=lambda a,x:.0022*np.exp(-(a/.08)**2)+.018*np.exp(-((x+.012)/.026)**2)*np.clip(1-a**2,0,1))
Z.sarung_tangan('sarungtangan','baja',tebal=.0028,lengan=.040)
Z.sabuk('sabuk','kulit_sabuk',y=-.585,w=.0130,logam='besi_tempa',ujung=.0)
Z.tudung('tudung','rantai',rb=.118,muka=((0,-.020),(.050,.064)),tebal=.0056,jarak=.0026,n=12000)
H=Helm(Z,AX=.1060,AF=.1240,AB=.1260,Yb=.030,Yt=.170,profil=[(0,1),(.20,.985),(.42,.905),(.62,.765),(.80,.56),(.93,.32),(1,.05)],condong=-.004); q_=lambda t:np.degrees(np.minimum(t,2*np.pi-t)); ek=lambda t:np.clip((q_(t)-95)/85,0,1)
H.kubah('baja',gulung=0); H.rusuk_puncak('baja',x=0.,r=.0024); H.dinding('baja',lambda t:.046+.050*ek(t)**1.3,lambda t,v:.004*v+(.150*ek(t)**2.2)*np.clip(v,0,1)**1.25,t0=62.,nu=121,nv=25,gulung=.0026)
H.topeng('baja',y0=-.052,y1=.064,sudut=78.,jarak=.0240,mata=((.034,.020),(.0300,.0030)),relief=lambda x,y:.010*np.clip(1-(x/.075)**2,0,1)*np.clip((.016-y)/.05,0,1)+.006*np.exp(-((y-.011)/.0045)**2),engsel=None,tepi='baja',nu=75,nv=51); a=W(np.arange(-165,180,30.)); paku(K,'kabuto_kubah__besi_tempa',H(a,.10,.0016),H.n(a,.10+0*a),.0034,.0020)
LB=.74; lb=[(0,.0230),(.3,.0215),(.7,.0180),(.92,.0110),(1,.0004)]
KP=Kaku(); g=sarung_pedang(KP,LB,lb,logam='besi_tempa',gelang=(.05,.18),nm='sarung'); Z.gantung(KP,g,sisi=1)
T=Kaku(); pedang_tangan(T,'pedang',LB,lb,logam='baja',hias='besi',palang=.070,GP=.050,bong='cakram',br=.022); [T.bola('pedang__besi',[sg*.072,.054+sg*.010,0],.0080,(1,1.3,.8),2) for sg in(1,-1)]
S=Kaku(); WP,HP=.62,1.16; AT=.494
def SP(u,v): u,v=np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float)); rs=ss((.26-np.abs(u))/.09); return np.stack([u*WP/2*(1-.02*v**2),v*HP/2-AT-.010*u**2*v,-.090*np.abs(u)**1.8+.046*rs*(1-.35*np.clip(v,0,1)**6)],-1)
perisai_papan(S,SP,TK=.014,nu=61,nv=33,tepi='tepi_perisai',pegang=('tengah',-.046)); dl,B_=dalam_dari(SP); bl=B_(.014)
Z.ikut={}
Z.selesai(['celana','sepatu','jaket','rantai','zirah','lengan','sarungtangan','sabuk','tudung','helm','sarung','pedang','perisai'],'helm',kanan=dict(K=T,grup='pedang',nama='pedang',r=.0135,titik=(-.36,-.60,.25),poros=(-.20,1.,.42),mata=(0,-.4,1.)),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=[0,0,-.046],r=.0098,hadap=30,letak=[[.34,-.562,.24],[.36,-.562,.22],[.32,-.562,.28],[.30,-.562,.32],[.38,-.562,.20]],poros=[[0,1,0]]))
