# Sapeur Prancis di parit pengepungan sekitar 1690: helm pengepungan berat (Met 14.25.493), pelat dada tahan peluru, justaucorps biru, cangkul parit
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/europe/pike_shot.py').read(),'europe/pike_shot.py','exec'))
Z=Zirah('sapeur'); K=Z.K
Z.bahan('besi','besi_tempa','kuningan','linen_putih','sol','tali_kulit','kulit_sabuk','kulit_sarung','gagang',kaus='wol_halus #b9b0a0',culotte='wol_halus #8d8578',sepatu='kulit #2f221b',veste='wol_halus #8c3129',biru='wol_halus #2f3f5e',manset='wol_halus #86302a',kancing='emas #b28d4a',hitam_berat=dict(jenis='anyam',tekstur='steel',ubin=.16,kuat=.9,warna='#4a4840',logam=.9,kasar=.50,dua=True),kayu='polos #8a6844',besi_kerja='logam_kusam #6b6660',gesper='emas #b28d4a',sarung='kulit #9a7a50')
Z.celana('culotte','culotte',bawah=-1.180,prof=((-.62,.006),(-.74,.012),(-.95,.014),(-1.10,.008),(-1.18,.002)),lipat=.0034,n=10000)
Z.selubung_kaki('kaus','kaus',-1.150,tebal=.0052,naik=.0038)
pita_lutut(Z,'kaus','kulit_sabuk',y=-1.168,w=.0070,simpul=False)
Z.sepatu('sepatu','sepatu',tinggi=.028,tumit=.0,longgar=.002,tepi='sepatu')
def gesper_(K2):      # gesper kuningan di punggung kaki
    V=np.asarray(Z.J['sepatu__sepatu'][0]); V=V[V[:,0]>0]; c=V[(np.abs(V[:,1]-(yA+.006))<.006)]; c=c[c[:,2]>c[:,2].max()-.012].mean(0); d=np.array([.22,0,1.]); d=d/np.linalg.norm(d); x=np.cross([0,1.,0],d); up=u_(np.array([0,1.,0])*.85+d*.55); t=np.cross(x,up); c=c+up*.004
    K2.isi('sepatu__sepatu',[Sj.pita(c+np.outer(np.linspace(-.030,.030,9),x)-np.outer(np.linspace(-1,1,9)**2*.020,up),np.repeat([t],9,0),.0030,.0085)]); K2.pipa('sepatu__gesper',c+up*.0022+np.array([x*a+t*b for a,b in((-.014,-.011),(.014,-.011),(.014,.011),(-.014,.011))]),.0017,True,ns=6); K2.pipa('sepatu__gesper',c+up*.0026+np.array([t*-.011,t*.011]),.0011,ns=5)
Z.tiap_kaki(gesper_)
Z.baju('veste','veste',hem=-.860,lengan=ALL-.030,lengan_prof=[(0,.003),(.27,.002),(ALL,.001)],tebal=.0040,longgar=.0025,kibar=.030,lipat=.004,leher=-.140,ikat=-.590,belah=[('depan',-.640)],n=13000)
Z.kancing('veste','kancing',-.165,-.640,12,r=.0046)
Z.baju('jas','biru',hem=-1.050,lengan=ALL-.052,lengan_prof=[(0,.007),(.12,.007),(.27,.007),(ALL,.010)],tebal=.0056,longgar=.003,kibar=.105,lipat=.026,nl=11,pinggang=-.585,leher=-.137,ikat=-.585,cekik=.004,buka='tengah',buka_y=-1.2,belah=[('depan',-.600),('samping',-.70),('belakang',-.660)],n=26000)
Z.kancing('jas','kancing',-.160,-.600,12,r=.0056,dx=.017,o=-.0002)
F=Z.muka_badan(1)
for sg in(1,-1):      # tutup saku berkancing
    P2=[(sg*(.090+.052*a),y) for a,y in((-1,-.742),(1,-.736),(1.04,-.775),(.5,-.790),(0,-.782),(-.5,-.796),(-1,-.782))][::sg]; lembar_garis(K,'jas__biru',lambda x,y,o=0.:F(x,y,np.asarray(o)+.0040),np.array(P2),.0034,lambda Q:0*Q+[0,0,1.]); [K.bola('jas__kancing',F(np.array([sg*(.090+.052*a)]),np.array([-.772]),.0078)[0],.0048,(1,1,.7),1) for a in(-.5,0,.5)]
Z.pelindung_lengan('jas','manset',x0=.085,x1=AL2-.034,penuh=True,tali=None,teb=.0050,tepi=.0026,lebih=.0065,relief=lambda a,x:.017*np.clip((.215-x)/.13,0,1)**.9+.004)
PL=pita_leher(Z,'kravat','linen_putih',y=-.117,w=.0120,turun=.010)
Z.zirah_dada('dada','hitam_berat',y0=-.610,y_leher=-.198,y_ketiak=-.382,ruang=.009,teb=.0050,relief=lambda t,y:np.where(np.cos(t)>0,.0060*np.exp(-np.abs(t)/.09)*np.clip((-.235-y)/.08,0,1)+.022*np.clip(np.cos(t),0,1)**1.6*np.exp(-np.abs((y+.430)/.130)**2.),0),kembang=.005,tepi=.0056,nu=53,nv=35)
Z.tambah_medan(('dada',))
for sg in(1,-1):
    w_=Z.tali_badan('dada','kulit_sabuk',[[sg*.100,-.230,-.11],[sg*.108,-.150,-.02],[sg*.104,-.205,.08],[sg*.088,-.300,.14],[sg*.084,-.335,.15]],w=.0150,teb=.0036,n=50); p,n_=w_[0][-1],w_[1][-1]; K.bola('dada__besi_tempa',p+n_*.0046+[0,.006,0],.0080,(1,1,.7),2)
    for i in(9,40): K.bola('dada__besi_tempa',w_[0][i]+w_[1][i]*.0036,.0050,(1,1,.7),1)
F=Z.muka_badan(1); a=np.linspace(-.13,.13,9); paku(K,'dada__besi_tempa',F(a,0*a-.560,.0020),u_(np.stack([a*3,0*a,0*a+1],1)),.0050,.0032)
for sg in(1,-1): Z.tali_badan('kravat','linen_putih',[[sg*.008,-.149,.085],[sg*.016,-.200,.12],[sg*.020,-.262,.14],[sg*.026,-.318,.15]],w=.0190,teb=.0022,off=.0036+.0018*(sg>0),n=30)
kb=Z.muka_badan(1)(np.array([0.]),np.array([-.146]),.004)[0]; kp=PL(0.,-.1,.002); K.bola('kravat__linen_putih',kb,.0125,(1.5,1.05,.85),2); kt=(kp+kb)/2+[0,.006,.002]; e=np.linspace(0,1,9)[:,None]; K.pipa('kravat__linen_putih',(1-e)**2*kp+2*e*(1-e)*kt+e**2*kb,np.array([.0085]*6+[.0095,.0100,.0090]),ns=10)      # simpul: dari lilitan leher, lewat bibir kerah, ke ujung kravat
Z.sabuk('ikat','kulit_sabuk',y=-.590,w=.0165,logam='kuningan',ujung=.09); Z.tambah_medan(('ikat__kulit_sabuk',))
LB=.60; lb=[(0,.0150),(.6,.0135),(.92,.0090),(1,.0004)]; KP=Kaku(); g=sarung_pedang(KP,LB,lb,logam='kuningan',gelang=(.05,.16),nm='pedang',gelang_h=.008); hulu_rapier(KP,'pedang',.012,logam='kuningan',gagang='gagang',jenis='palang',L=.045,GP=.085); Z.gantung(KP,g,sisi=1,pit=(48,54,60,66),zz=(-.02,.01,-.05,-.08,.04,.07),luar=12.)
Z.sarung_tangan('sarungtangan','sarung',tebal=.0026,lengan=.03)
H=Helm(Z,AX=.1075,AF=.1290,AB=.1320,Yb=.030,Yt=.176,pang=2.1,profil=[(0,1),(.25,.985),(.50,.91),(.70,.77),(.85,.56),(.95,.33),(1,.05)],rim=lambda t:.014*np.exp(-(np.arctan2(np.sin(t),np.cos(t))/.70)**2),relief=lambda t,f:.0040*(np.exp(-(np.arctan2(np.sin(t),np.cos(t))/.09)**2)+np.exp(-(np.arctan2(np.sin(t-np.pi),np.cos(t-np.pi))/.09)**2))*np.clip((1-f)/.2,0,1))
H.kubah('hitam_berat',teb=.0050,gulung=.0030); tL=lambda t:.050+.022*np.clip(-np.cos(t),0,1)**.7; lL=lambda t,v:.003*v+.024*np.clip((np.asarray(v)-.45)/.55,0,1)**1.6
H.dinding('hitam_berat',tL,lL,t0=60.,t1=300.,teb=.0046,nv=17,gulung=.0026,nm='leher')
q=H.tahap('leher',40,(0,-.05,0)); a=W(np.linspace(68,292,15)); d_=np.stack([np.sin(a),0*a,np.cos(a)],-1); v_=.86; p_=H.dasar(a,0*a)+d_*(lL(a,v_)+.0040)
p_[:,1]-=tL(a)*v_-.002; paku(K,f'{q}__besi_tempa',p_,u_(d_+[0,.35,0]),.0044,.0030)
q=H.tahap('pelatmuka',60,(0,-.02,.14)); TM=W(66.)
def FM(a,b,o=0.):      # lempeng muka: dua takik mata di tepi atas, lunas tegak di tengah, ujung bawah menyempit
    a,b,o=_bc(a,b,o); v=(1-b)/2; t=TM*a*(1-.30*v**2); td=np.degrees(t); ya=.034-.046*(np.exp(-((td-20)/9.5)**2)+np.exp(-((td+20)/9.5)**2)); yb=-.128+.030*np.abs(a)**2; y=ya+(yb-ya)*v; r=H.Re(t)+.0085+.010*np.exp(-np.abs(t)/.16)*np.clip((.03-y)/.05,0,1)-.018*np.clip((-.055-y)/.07,0,1)**1.5; return np.stack([(r+o)*np.sin(t),y,H.CZ+(r+o)*np.cos(t)],-1)
pelat_tepi(K,q,FM,0.,lambda Q:(Q-[0,0,-.02])*[1,0,1],'hitam_berat',nu=61,nv=27,sudut=(.0,.0),teb=.0042,gulung=.0030)
v=np.linspace(0,1,15); tp=np.array([H(0.,f,.0062) for f in np.linspace(.02,.50,15)]); pb=FM(0*v,1-.5*v[::-1]*0-0*v)[:1]; bar=np.concatenate([FM(np.zeros(6),np.linspace(.35,.96,6),.0050),tp[1:]]); K.isi(f'{q}__hitam_berat',[Sj.pita(N.gaussian_filter1d(bar,.8,axis=0,mode='nearest'),np.repeat([[1.,0,0]],len(bar),0),.0052,np.interp(np.linspace(0,1,len(bar)),[0,.3,.5,1],[.024,.0125,.0100,.0090]))])
p=tp[-1]; n_=H.n(0.,.50); K.bola(f'{q}__besi_tempa',p+n_*.003,.0090,(1,1,.8),2); a=np.linspace(0,2*np.pi,21)[:-1]; c=p+n_*.013; yy=np.cross(n_,[1.,0,0]); K.pipa(f'{q}__besi_tempa',c+np.outer(np.cos(a)*.0095,n_)+np.outer(np.sin(a)*.0095,yy),.0022,True,ns=6); a2=np.linspace(-1,1,2)
paku(K,f'{q}__besi_tempa',FM(np.array([0.,0.]),np.array([.52,.80]),.0110),[[0,0,1.]]*2,.0048,.0030); H.tali_dagu('tali_kulit')
for sg in(1,-1): K.isi(f'{q}__tali_kulit',[Sj.pita(np.array([FM(np.array([sg*.97]),np.array([b]),-.0006)[0] for b in(.1,.1)]+[H(sg*W(78.),.03,.0010)])+np.array([[0,0,0],[sg*.002,.004,-.004],[0,0,0]]),np.repeat([[0,1.,0]],3,0),.0026,.0075)])
T=Kaku(); e=np.linspace(0,1,14); T.loft('cangkul__kayu',-.34+.98*e,0.,np.interp(e,[0,.1,.5,1],[.0170,.0150,.0150,.0165]),np.interp(e,[0,.1,.5,1],[.0200,.0165,.0165,.0190]),nj=14); yk=.60
T.loft('cangkul__besi_kerja',np.array([yk-.030,yk-.028,yk+.028,yk+.030]),0.,np.array([.018,.0235,.0235,.018]),np.array([.021,.0270,.0270,.021]),nj=18)
e=np.linspace(0,1,17); zz=.018+.215*e; yy=yk-.050*e**2; T.pipa('cangkul__besi_kerja',np.stack([0*e,yy,zz],1),np.interp(e,[0,.7,1],[.0130,.0085,.0012]),ns=6)      # ujung runcing
zz=-.018-.185*e; yy=yk-.055*e**2; w=np.interp(e,[0,.15,.6,1],[.016,.018,.032,.046]); S_=np.stack([0*e,yy,zz],1); T.isi('cangkul__besi_kerja',[Sj.pita(S_,np.repeat([[1.,0,0]],17,0),np.interp(e,[0,.5,1],[.014,.007,.0022])[:,None],w)])
Z.ikut=dict(kravat='dada')
Z.selesai(['culotte','kaus','sepatu','veste','jas','dada','ikat','pedang','sarungtangan','helm','cangkul'],'helm',kanan=dict(K=T,grup='cangkul',nama='cangkul',r=.0160,titik=(-.36,-.60,.25),poros=(-.20,1.,.42),mata=(0,-.4,1.)))
