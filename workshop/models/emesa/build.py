# Bangsawan Emesa sekitar tahun 30: helm besi bertopeng perak dari Homs, pakaian gaya Palmyra, belati, tombak berhias emas
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/roman/kit.py').read(),'roman/kit.py','exec'))
Z=Zirah('emesa'); K=Z.K
Z.bahan('besi','besi_tempa','besi_gelap','besi_terang','perunggu','perunggu_terang','linen','linen_cawat','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','kayu_gagang','kayu','kayu_perisai','tali_pegangan','tepi_perisai','kulit','tepi_sepatu','kuningan','tulang_gagang','gelap','emas_sepuh','perak',wol_celana='wol_halus #7d2c28',wol_tunik='wol_halus #6a2743',wol_jubah='wol_halus #ddd2b8',pita_krem='pita #ddc88f',pita_emas='pita #cf9f45',kulit_bot='kulit #7a4a30',kain_kubah='wol_halus #57201f',batu_pirus='email #3c9c97',sarung_merah='kulit #6e2620',topeng_perak='perak #c9cbca')
xk=lambda y:np.interp(y,[yA,yK,yH],[J['ankle'][0],J['knee'][0],J['upper-leg'][0]]); zk=lambda y:np.interp(y,[yA,yK,yH],[J['ankle'][2],J['knee'][2],J['upper-leg'][2]])
Z.celana('celana','wol_celana',gombrong=.026,bawah=-1.47)
Z.hias_kain('celana__wol_celana','pita_krem',lambda P:.020-np.abs(np.abs(P[:,0])-xk(P[:,1])),lambda P:P[:,2]-zk(P[:,1]),bagi=1)
Z.hias_kain('celana__wol_celana','pita_emas',lambda P:.020-np.abs(np.abs(P[:,0])-xk(P[:,1])),lambda P:P[:,2]-zk(P[:,1]),lambda P:.0095-np.abs((P[:,1]+2.)%.036-.018)-np.abs(np.abs(P[:,0])-xk(P[:,1])),o=.0016,bagi=2)
Z.sepatu('bot','kulit_bot',tinggi=.270)
Z.tunika('tunik','wol_tunik',hem=-1.110,lengan=.50,lengan_prof=[(0,.006),(.20,.010),(.38,.007),(.50,.003)],tepi='pita_emas',tepi_w=.040,tepi_di=('hem','lengan'))
Z.hias_kain('tunik__wol_tunik','pita_krem',lambda P:.030-np.abs(P[:,0]),lambda P:P[:,2]-.02,bagi=1)
Z.hias_kain('tunik__wol_tunik','pita_emas',lambda P:.030-np.abs(P[:,0]),lambda P:np.abs(P[:,0])-.0235,lambda P:P[:,2]-.02,o=.0016,bagi=1)
Z.hias_kain('tunik__wol_tunik','pita_emas',lambda P:.0145-np.hypot(P[:,0],(P[:,1]+2.)%.048-.024)*(1+.28*np.cos(4*np.arctan2(P[:,0],(P[:,1]+2.)%.048-.024))),lambda P:P[:,2]-.02,o=.0016,bagi=2)
Z.sabuk('sabuk','kulit_sabuk',y=-.605,w=.0175,logam='emas_sepuh',ujung=.14,keping=12,jns_keping='bulat',besar=1.5)
gelang_tangan(Z,'lengan','emas_sepuh',sisi=-1,batu='batu_pirus',lebar=.006); cincin_jari(Z,'lengan','emas_sepuh',ke=2,sisi=1)
mantel(Z,y1=-1.36,geser=-70,lebar=60,bros=None,ruang=.020,lipat=.018)
F=Z.muka_badan(1); p=F(np.array([-.112]),np.array([-.160]),.004)[0]; n_=u_(np.array([-.25,.45,1.])); u=u_(np.cross([0,1.,0],n_)); v=np.cross(n_,u); a=np.pi/2+np.arange(12)*np.pi/6; rr=np.where(np.arange(12)%2,.0105,.0205); st=p+(rr*np.cos(a))[:,None]*u+(rr*np.sin(a))[:,None]*v
K.pipa('jubah__emas_sepuh',st+n_*.002,.0017,True,ns=6); [K.pipa('jubah__emas_sepuh',np.array([p+n_*.006,st[i]+n_*.002]),np.array([.0060,.0012]) if i%2==0 else np.array([.0050,.0016]),ns=7) for i in range(12)]; permata(K,'jubah__emas_sepuh','jubah__batu_pirus',p+n_*.007,n_,r=.0050,h=.003)
H=Helm(Z,AX=.1030,AF=.1200,AB=.1240,Yb=.040,Yt=.166,pang=2.15,profil=PROFIL_BULAT,rim=lambda t:-.066*ss((q_(t)-94)/28)); H.kubah('kain_kubah',gulung=.0012)
H.pita_tegak('perak',sudut=(0,180),w0=.0055,w1=.0050,f0=.02,f1=.99,teb=.0016,nm='hias',cembung=.0010)
t=np.linspace(W(-84),W(84),61); H.pita_busur('emas_sepuh',-84,84,.02,.185,teb=.0011,nm='hias',urut=17)
q=H.tahap('hias',17,(0,.02,.12))
for sg in(1,-1):
    for i in range(13):
        t0=W(sg*(80-5.6*i)); c=H(t0,.100,.0016); n_=H.n(t0,.10); u=u_(np.cross([0,1.,0],n_))*-sg; v=np.cross(n_,u); v=v if v[1]>0 else -v
        for k,(vv,b) in enumerate(((.0085,.5),(0.,.0),(-.0085,-.5))): e=np.linspace(0,1,7); K.pipa(f'{q}__emas_sepuh',c+np.outer(e*.0155,u)+np.outer(vv*e**.7+.0,v)+n_*.0012,np.array([.0008,.0022,.0031,.0033,.0027,.0016,.0003]),ns=6)
c=H(0.,.110,.0020); n_=H.n(0.,.11); u=u_(np.cross([0,1.,0],n_)); v=np.cross(n_,u); K.bola(f'{q}__emas_sepuh',c+n_*.003,.0042,(1,1,.9),2); ab=np.linspace(0,2*np.pi,29)[:-1]; K.pipa(f'{q}__emas_sepuh',c+.0170*(np.cos(ab)[:,None]*u+np.sin(ab)[:,None]*v),.0014,True,ns=6)
for k in range(6): a0=k*np.pi/3+np.pi/6; d=u*np.cos(a0)+v*np.sin(a0); K.pipa(f'{q}__emas_sepuh',np.array([c+d*.0035+n_*.001,c+d*.0095+n_*.0022,c+d*.0155+n_*.0006]),np.array([.0016,.0046,.0012]),ns=7)
M=topeng_wajah(H,'topeng_perak',y0=-.132,y1=.044,sudut=90,k=1.15,alis=.75,mata=((.0325,-.002),(.0150,.0030)),engsel='perak',telinga=84)
q=H.tahap('topeng',12,[0,0,.16]); [K.bola(f'{q}__gelap',M(sg*(x/.098),y,.0002),.0017,(1,1,.4),1) for sg in(1,-1) for x,y in((.0255,-.0135),(.0325,-.0150),(.0395,-.0135))]
H.tengkuk_pelat('perak',lebar=.040,w=72,miring=.30,rusuk=0,tepi='emas_sepuh'); [H.garis_kubah('emas_sepuh',np.linspace(W(112),W(248),45),f+0*np.linspace(0,1,45),.0013,o=.0018,nm='tengkuk') for f in(.02,.10,.18)]
tk=np.linspace(W(114),W(246),181); [H.garis_kubah('emas_sepuh',tk,f+.022*np.sin(np.linspace(0,1,181)*2*np.pi*9+ph),.0011,o=.0018,nm='tengkuk',ns=4) for f,ph in((.060,0.),(.140,1.5),(.060,np.pi))]
KD=Kaku(); g=sarung_pedang(KD,.22,[(0,.0190),(.6,.0170),(.92,.0110),(1,.0015)],kulit='sarung_merah',logam='emas_sepuh',gelang=(.030,.100),ujung=.030,nm='belati',gelang_h=.006); gagang_sarung(KD,'belati__tulang_gagang',GP=0.083); palang_pedang(KD,'belati__emas_sepuh',.010,L=.024,h=.0040,t=.0085); bonggol(KD,'belati__tulang_gagang',-.080,'cakram',r=.0170,t=.0090); Z.gantung(KD,g,sisi=-1,pit=(76,82),zz=(-.01,.03,.06))
T=Kaku(); b_=hasta(T,L=2.20,mata=.22); ys=-1.08+2.20-.22
for k in range(2): e=np.linspace(0,1,49); ph=e*4*np.pi+k*np.pi; T.pipa('tombak__emas_sepuh',np.stack([.0112*np.cos(ph),ys-.018+.040*e,.0112*np.sin(ph)],1),.0009,ns=5)
[T.pipa('tombak__emas_sepuh',np.stack([.0114*np.cos(ab),0*ab+ys+y,.0114*np.sin(ab)],1),.0015,True,ns=6) for y in(-.022,.026)]
Z.selesai(['celana','bot','tunik','sabuk','lengan','jubah','helm','belati','tombak'],'belati',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0125,titik=(-.40,-.52,.215),lantai=b_))
