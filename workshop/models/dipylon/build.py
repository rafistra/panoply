# Prajurit Athena gaya Dipylon sekitar 750 SM menurut krater Louvre A 530: perisai berpinggang, dua tombak, helm berjambul
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/greek/kit.py').read(),'greek/kit.py','exec'))
Z=Zirah('dipylon'); K=Z.K
AS='assets/site/armours/dipylon/'; im=kanvas(820,1024,'#2e211a'); krem='#d6c6a0'
def petak_(y0,y1):
    poli(im,[(.0,y0),(1,y0),(1,y1),(.0,y1)],krem); n=14
    for i in range(-n,2*n): [garis(im,[(i/n,y0),(i/n+sg*(y1-y0)*1.25,y1)],'#2e211a',4) for sg in(1,-1)]
    garis(im,[(0,y0),(1,y0)],krem,6); garis(im,[(0,y1),(1,y1)],krem,6)
petak_(.10,.30); petak_(.70,.90); poli(im,[(0,0),(1,0),(1,.085),(0,.085)],'#2e211a'); poli(im,[(0,.915),(1,.915),(1,1),(0,1)],'#2e211a'); [garis(im,[(0,y),(1,y)],krem,5) for y in(.345,.365,.635,.655)]; simpan_cat(im,AS+'shield.jpg',aus=.6)
meander(AS+'meander.jpg',dasar='#dccfae',garis_='#7a2c24',n=8)
Z.bahan('besi','besi_gelap','perunggu','perunggu_terang','linen','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','gading','tepi_sepatu','bulu_kuda','papan','tali_pegangan','rambut_kepala','emas',wol_krem='wol_halus #dccfae',topi='kulit #47301f',muka=dict(jenis='ubin',peta='shield.jpg'),meander_=dict(jenis='ubin',peta='meander.jpg'),tepi_hitam='kulit #2e211a')
Z.sandal(naik=.036)
Z.baju('tunik','wol_krem',hem=-.945,leher=-.135,lengan=.12,longgar=.004,kibar=.036,lipat=.014,ikat=-.60); Z.pita_badan('tunik','meander_',-.944,-.900,off=.0016,teb=.0012,uv=4.)
Z.sabuk('sabuk','kulit_sabuk',y=-.600,w=.0200,logam=None,ujung=0)
H=Helm(Z,AX=.1000,AF=.1180,AB=.1210,Yb=.040,Yt=.215,pang=2.1,profil=[(0,1),(.16,.97),(.36,.85),(.56,.66),(.76,.42),(.90,.22),(1,.09)]); H.kubah('topi',gulung=.0030)
q=H.tahap('dahi',20,[0,.05,.03]); a=np.linspace(0,2*np.pi,73)[:-1]; [K.pipa(f'{q}__tali_kulit',H(a,0*a+f,.0010),.0015,True,ns=5) for f in(.06,.10)]; [K.pipa(f'{q}__tali_kulit',H(0*np.arange(24)+t,np.linspace(.10,.97,24),.0012),.0014,ns=5) for t in(0,np.pi/2,np.pi,-np.pi/2)]
for sg in(1,-1): p=Cs(range(4),np.array([H(W(88),.03,.002),[.0890,-.055,.030],[.050,-.110,.058],[0,-.124,.066]]))(np.linspace(0,3,24))*[sg,1,1]; K.pipa(H.tahap('tali',45,[0,-.03,.05])+'__tali_kulit',p,.0018,ns=5)
top=H.pusat(0.); nj=H.tahap('jambul',8,[0,.22,0]); bubut(K,f'{nj}__perunggu_terang',np.array([0,.003,.006,.060,.066,.080,.082]),np.array([.0190,.0180,.0105,.0080,.0115,.0110,.0030]),24,R=np.eye(3),T=top-[0,.005,0])
e=np.linspace(0,1,61); c=top+Cs([0,.15,.32,.50,.68,.85,1.],np.array([[0,.046,.112],[0,.073,.058],[0,.0785,0],[0,.066,-.062],[0,.026,-.118],[0,-.040,-.158],[0,-.112,-.176]]))(e); tg=u_(np.gradient(c,axis=0)); nn=np.stack([0*e,-tg[:,2],tg[:,1]],1); nn*=np.sign((nn*(c-(top+[0,-.06,-.05]))).sum(1))[:,None]      # dari atas dahi, lewat puncak tiang, jatuh ke belakang
K.isi(f'{nj}__topi',[Sj.pita(c,np.repeat([[1.,0,0]],61,0),.0070,.0085)]); r0=np.random.default_rng(4)
for k in range(8):      # rumpun rambut terpisah seperti duri di lukisan vas
    u0=.05+.90*k/7; i=int(u0*60)
    for j in range(46): p=c[i]+[r0.uniform(-.007,.007),0,0]+tg[i]*r0.uniform(-.011,.011); d=u_(nn[i]+tg[i]*(.35+r0.normal(0,.05))+[r0.normal(0,.06),0,0]); h=.058*r0.uniform(.85,1.05)*(1.25 if k==7 else 1); K.pipa(f'{nj}__bulu_kuda',np.array([p,p+d*h*.5,p+d*h+tg[i]*h*.10]),.0018*np.array([1,1.1,.5]),ns=4)
KP=Kaku(); g=sarung_pedang(KP,.58,[(0,.0210),(.5,.0190),(.88,.0150),(1,.0010)],kulit='kulit_sarung',logam='perunggu',gelang=(.05,.18),nm='pedang',gelang_h=.008,ujung=.035); gagang_pedang(KP,'pedang__gading',GP=.050,lilit=0); palang_pedang(KP,'pedang__besi_gelap',.010,L=.030,h=.0060,t=.0080); palang_pedang(KP,'pedang__besi_gelap',-.052,L=.030,h=.0060,t=.0085); Z.telamon(KP,g,w=.0100)
T=Kaku(); b=_dua_tombak(T,bawah=-1.02,L=.92,mata=.25,r=.0095,beda=.07)
S=Kaku(); SP=dipylon_(.80,1.00,pinggang=.475,bulge=.06); dl,bl,HZ=perisai_bentuk(S,SP,tepi='tepi_hitam',rt=.0085,TK=.010,nv=121); tali_perisai(S,SP,.80,1.00,x=.45)
Z.selesai(['sepatu','tunik','sabuk','helm','pedang','tombak','perisai'],'helm',kanan=dict(K=T,grup='tombak',nama='dua tombak',r=.0165,titik=(-.41,-.53,.230),lantai=b),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=HZ,r=.0098,bawah=-.50))
