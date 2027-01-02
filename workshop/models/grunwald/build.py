# Ksatria Polandia sekitar 1410: basinet Olsztyn, kirys berlapis kain menurut Borowek, pelat lengan dan kaki
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/eastern/kit.py').read(),'eastern/kit.py','exec'))
Z=Zirah('grunwald'); K=Z.K
Z.bahan('rantai','baja','besi','besi_gelap','besi_tempa','linen','kulit_sabuk','tali_kulit','sol','papan','tepi_perisai','tali_pegangan','gagang','kulit','kuningan',hose='wol_halus #6b4c34',berlapis='kapitan #cbbd97',kain_kirys='beludru #7c2024',kulit_sarung='kulit #2c1f1a',muka=dict(jenis='ubin',peta='shield.jpg',kasar=.62))
import os; AS=os.path.join(os.getcwd(),'assets/site/armours',Z.id)+'/'; os.makedirs(AS,exist_ok=True)

im=kanvas(640,800,'#274a7c'); cx,cy=.5,.52; a=np.linspace(-1.30,1.30,40); luar_=[(cx+.27*np.sin(q*1.15),cy+.02+.216*np.cos(q*1.15)) for q in a]; dl_=[(cx+.235*np.sin(q*1.05),cy-.050+.188*np.cos(q*1.05)) for q in a[::-1]]; poli(im,luar_+dl_,'#d6a53c','#5c431a',3)
poli(im,[(cx+(.120 if k%2==0 else .048)*np.sin(k*np.pi/6),.34-(.120 if k%2==0 else .048)*.8*np.cos(k*np.pi/6)) for k in range(12)],'#d6a53c','#5c431a',3); simpan_cat(im,AS+'shield.jpg',aus=.4)
Z.celana('celana','hose',bawah=-1.545,prof=((-.72,.003),(-.95,.003),(-1.10,.0025),(-1.20,.0015),(-1.55,.0010)),lipat=.0012)
Z.sepatu('sepatu','baja',tinggi=.060)
Z.baju('berlapis','berlapis',hem=-.80,lengan=ALL-.016,tebal=.0075,longgar=.001,lengan_prof=[(0,.002),(.25,.003),(.42,.002),(ALL,.001)],kibar=.012,lipat=.004,leher=-.108,ikat=-.590,n=12000)
Z.baju('rantai','rantai',hem=-.845,lengan=.300,tebal=.0050,longgar=.001,lengan_prof=[(0,.002),(.30,.004)],kibar=.022,lipat=.008,leher=-.118,ikat=-.590,n=18000)
Z.pelindung_kaki('kaki','baja',y0=-1.140,y1=-1.545,sudut=112,lebih=.0048,tali='tali_kulit',relief=lambda a,x:.0045*np.exp(-(a/.10)**2),tepi=.0018,nu=25,nv=29)
Z.pelindung_kaki('paha','baja',y0=-.800,y1=-1.035,sudut=84,lebih=.0060,tali='tali_kulit',n_tali=2,relief=lambda a,x:.0035*np.exp(-(a/.15)**2),tepi=.0018,nu=23,nv=25); Z.tambah_medan(('kaki','paha'))
Z.pelindung_kaki('lutut','baja',y0=-1.005,y1=-1.170,sudut=98,lebih=.0055,tali='tali_kulit',n_tali=1,relief=lambda a,x:.019*np.exp(-((x-.080)/.046)**2)*np.clip(1-np.abs(a)**2.5,0,1)+.0030*(np.exp(-((x-.030)/.006)**2)+np.exp(-((x-.132)/.006)**2)),tepi=.0018)
Z.bilah_bahu('lengan','baja',.005,.245,5,sudut=112,paku_='besi_tempa')
Z.pelindung_lengan('lengan','baja',x0=-.030,sudut=150,siku=.018,tali='tali_kulit',tepi=.0016,relief=lambda a,x:.0024*np.exp(-(a/.08)**2)+.012*np.exp(-((x+.010)/.030)**2)*np.clip(1-a**2,0,1))
Z.sarung_tangan('sarungtangan','baja',tebal=.0028,lengan=.035)
Z.baju('kirys','kain_kirys',hem=-.775,lengan=0,tebal=.0090,longgar=.004,kibar=.016,lipat=.002,leher=-.150,ikat=-.580,cekik=.008,tepi='kulit',tepi_w=.007,tepi_di=('hem','leher'),kerut=0,n=14000)
U=np.minimum(Z.B,.2)
def paku_bulat(y,sudut,r=.0038):
    t=W(np.asarray(sudut,float)); d=np.stack([np.sin(t),0*t,np.cos(t)],-1); c=np.stack([0*t,0*t+y,0*t+Z.CZ],-1); R=radius(U,Z.lo,Z.h,c,d,.34); k=R<.30; paku(K,'kirys__kuningan',(c+d*(R+.0002)[:,None])[k],d[k],r,.0024)
for y in(-.215,-.560): paku_bulat(y,np.linspace(-58,58,13) if y<-.3 else np.linspace(-32,32,7)); paku_bulat(y+.02,180+np.linspace(-55,55,12))
for s_ in(1,-1):
    for y in np.linspace(-.25,-.53,7): paku_bulat(y,[s_*66]); paku_bulat(y,[180+s_*58])
for y in np.linspace(-.24,-.53,7): paku_bulat(y,[180.])
for y in(-.625,-.668,-.711,-.754):
    q=np.arange(0,360,18.); paku_bulat(y,np.r_[q-2.2,q+2.2],.0034)
for s_ in(1,-1): paku_bulat(-.205,[180+s_*40],.0062)
Z.sabuk('sabuk','kulit_sabuk',y=-.722,w=.0230,tebal=.0036,logam='kuningan',keping=18,jns_keping='kotak',ujung=0); Z.cakram_sabuk('sabuk','kuningan',t=W(26),r=.027)
H=Helm(Z,AX=.1040,AF=.1220,AB=.1290,Yb=.034,Yt=.224,pang=2.1,profil=[(0,1),(.14,.985),(.32,.90),(.52,.74),(.72,.49),(.89,.215),(1,.035)],condong=-.022); q_=lambda t:np.degrees(np.minimum(t,2*np.pi-t))
H.kubah('baja',gulung=0); H.dinding('baja',lambda t:np.interp(q_(t),[46,56,72,100,130,180],[.110,.130,.138,.130,.118,.112]),lambda t,v:-.012*v*np.clip((90-q_(t))/40,0,1)+.010*v**2*np.clip((q_(t)-110)/60,0,1),t0=46.,nu=65,nv=13,gulung=.0018)
kon=lambda x,y:.082*np.clip(1-np.sqrt((x/.080)**2+((y+.048)/.072)**2),0,1)**.92+.0055*np.exp(-((y-.0165)/.0055)**2)*np.clip(1-np.abs(x)/.085,0,1)**.5
H.topeng('baja',y0=-.118,y1=.052,sudut=72.,jarak=.0135,mata=((.033,.0050),(.0265,.0038)),relief=kon,engsel='besi_tempa',tepi='baja',nu=71,nv=57)
for i,(a_,y_) in enumerate([(a,y) for a in(14,19,24,29,34) for y in(-.070,-.058,-.046,-.034)]): r=float(H.ff([[W(-a_),y_]])[0])+.0022; K.bola('kabuto_topeng__besi_gelap',[r*np.sin(W(-a_)),y_,-.010+r*np.cos(W(a_))],.0024,(1,1,.5),1)
H.tirai('rantai',rb=.158,mk=.06,buka=0,muka=-.085,turun=.105,n=10000)
a=np.linspace(-.97,.97,26); p=H.GD(a,0*a-.86); paku(K,'kabuto_dinding__kuningan',p+u_((p-[0,0,H.CZ])*[1,0,1])*.0015,(p-[0,0,H.CZ])*[1,0,1],.0028,.0030)
LB=.80; lb=[(0,.0240),(.3,.0220),(.7,.0165),(.92,.0100),(1,.0004)]
KP=Kaku(); g=sarung_pedang(KP,LB,lb,logam='besi_tempa',gelang=(.05,.18),nm='sarung'); Z.gantung(KP,g,sisi=1,logam='besi_tempa')
T=Kaku(); pedang_tangan(T,'pedang',LB,lb,logam='baja',hias='besi',palang=.095,GP=.056,bong='cakram',br=.026)
S=Kaku(); dl,bl,_s=perisai_lengkap(S,'segitiga',.42,.55,cekung=.045,atas=-.02,cekung_atas=.006,tegak=.012,paku_='besi_tempa')
Z.ikut={}
Z.selesai(['celana','sepatu','berlapis','rantai','kaki','paha','lutut','lengan','sarungtangan','kirys','sabuk','helm','sarung','pedang','perisai'],'helm',kanan=dict(K=T,grup='pedang',nama='pedang',r=.0140,titik=(-.36,-.60,.25),poros=(-.20,1.,.42),mata=(0,-.4,1.)),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=[0,0,-.050],r=.0098))
