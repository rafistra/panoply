# Prajurit Palmyra sekitar tahun 40 menurut relief tiga dewa di Louvre: zirah bilah, dua lapis rumbai, selempang bersimpul, pita rambut
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/roman/kit.py').read(),'roman/kit.py','exec'))
Z=Zirah('palmyra'); K=Z.K
Z.bahan('besi','besi_tempa','besi_gelap','besi_terang','perunggu','perunggu_terang','linen','linen_cawat','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','kayu_gagang','kayu','kayu_perisai','tali_pegangan','tepi_perisai','kulit','tepi_sepatu','kuningan','tulang_gagang','gelap','rambut_kepala',bilah_perunggu='perunggu #b08a4c',gulung_kulit='kulit #7c5234',linen_tunik='linen #ddd3ba',wol_celana='wol_halus #9c452f',wol_jubah='wol_halus #6c2a44',lidah='linen #ece5d2',tepi_merah='pita #96302a',rumbai='pita #e3d9bf',selendang='wol_halus #7c2320',pita_ikat='pita #e4dabf',kulit_sepatu='kulit #6a452c',sarung_merah='kulit #6e2620')
Z.sepatu_tali('sepatu','kulit_sepatu',tinggi=.110)
Z.celana('celana','wol_celana',gombrong=.024,bawah=-1.47)
Z.tunika('tunik','linen_tunik',hem=-1.120,lengan=.515,lengan_prof=[(0,.006),(.16,.008),(.34,.006),(.515,.003)])
f,_=Z.jalan_lengan(); U=np.minimum(Z.L,.2); K2=Kaku(); rg=np.random.default_rng(4); a=np.linspace(0,2*np.pi,33)[:-1]      # kerut melingkar di lengan
for i in range(19):
    s0=.175+.0165*i; c=f(s0); t=u_(f(s0,1)); u=u_(np.array([.2,1.,0])-t*(t@np.array([.2,1.,0]))); v=np.cross(t,u); d=np.cos(a)[:,None]*u+np.sin(a)[:,None]*v; R=radius(U,Z.lo,Z.h,np.broadcast_to(c,d.shape).copy(),d,.09); R=N.gaussian_filter1d(R,1.5,mode='wrap'); K2.pipa('tunik__linen_tunik',c+d*(R+.0002)[:,None]+t*(.0050*np.sin(a+i*2.1)+.0022*np.sin(2*a+i))[:,None],.0036+.0008*np.sin(a*3+i),True,ns=6)
Z.pasang_lentur(K2)
Z.pteruges('zirah','lidah',y0=-.735,panjang=.235,n=17,lapis=1,isi=.93,kembang=.012,tepi='tepi_merah',tepi_h=.006); Z.pteruges('zirah','lidah',y0=-.735,panjang=.140,n=17,lapis=1,isi=.93,kembang=.018,tepi='tepi_merah',tepi_h=.006)
for s0 in(.085,.030): Z.pteruges_bahu('zirah','lidah',s0=s0,s1=s0+.075,n=9,sudut=140,tepi='tepi_merah',tepi_h=.005)
T_=TabungBadan(np.minimum(Z.B,.2),Z.lo,Z.h,Z.CZ,-1.02,-.60,.004,None,None,halus=(3.,4.)); rg=np.random.default_rng(6)
for y0,n,o in((-.872,150,.012),(-.966,170,.004)):
    for i in range(n): t=2*np.pi*(i+rg.uniform(-.2,.2))/n; y=np.linspace(0,-.050,7)+y0; r=T_.r(0*y+t,y)+o+.0030*np.sin((y-y0)*150+i*1.3)*np.linspace(0,1,7); K.pipa('zirah__rumbai',np.stack([r*np.sin(t),y,T_.CZ+r*np.cos(t)],1),.0019,ns=3)
Z.badan_lempeng('zirah','bilah_perunggu',-.742,-.190,w=.0150,h=.052,step=.058,jenis='lamelar',teb=.0012,cembung=.0030,lengan_batas=.165,nt=4,na=4)
Z.tambah_medan(('zirah__',))
T2=TabungBadan(np.minimum(Z.B,.2),Z.lo,Z.h,Z.CZ,-.80,-.34,.0006,None,None,halus=(2.5,3.)); a=np.linspace(0,2*np.pi,129)[:-1]; Fj=lambda t,y,o=0.:(lambda t,y,o:(lambda r:np.stack([r*np.sin(t),y,T2.CZ+r*np.cos(t)],-1))(T2.r(t,y)+o))(*KET(t,y,o))
for i in range(7): y=-.690+.0580*i; y<-.365 and K.pipa('zirah__gulung_kulit',Fj(a,0*a+y,.0020),.0042,True,ns=7)
at=np.linspace(0,2*np.pi,161); K.lembar('zirah__bilah_perunggu',lambda t,v:Fj(t,-.772+.050*v,.0015),at,np.linspace(0,1,5),0.,.0016,T2.luar); [K.pipa('zirah__bilah_perunggu',Fj(a,0*a+y,.0026),.0026,True,ns=6) for y in(-.773,-.722)]
[K.bola('zirah__bilah_perunggu',Fj(2*np.pi*i/90,-.713,.0040),.0052,(1,1,1),1) for i in range(90)]
for i in range(22): e=np.linspace(0,1,17); th=e*3.3*np.pi; rr=.0150*(1-.80*e); tc=2*np.pi*(i+.5)/22; K.pipa('zirah__bilah_perunggu',Fj(tc+rr*np.cos(th)/.165,-.747+rr*np.sin(th),.0032),.0017,ns=5); K.pipa('zirah__bilah_perunggu',Fj(tc+np.linspace(.015,.050,6)/.165,-.747-.0150*np.sin(np.linspace(0,1,6)*2.6+.3),.0032),.0016,ns=5)
for sg in(1,-1): Z.epomis('zirah','gulung_kulit',x=.084,y0=-.345,lebar=.040,teb=.0040,tepi='bilah_perunggu',cincin='perunggu_terang',ikat='tali_kulit',pusat=(0.,-.440)) if sg>0 else None
kalung_batang(Z,'zirah','bilah_perunggu',y=-.158,r=.0030,condong=.030,celah=2.,pilin=.0014,kenop=.0030)
Z.sabuk('sabuk','selendang',y=-.566,w=.0190,tebal=.0060,ujung=0,lilit=3); Z.sabuk('sabuk','selendang',y=-.598,w=.0175,tebal=.0075,ujung=0,lilit=3)
p=np.asarray(Z.Sb(0.,0.,.012)).reshape(3); e=np.linspace(0,1,33); th=e*2*np.pi; K.pipa('sabuk__selendang',p+np.stack([.030*np.sin(th),.013+.018*np.sin(2*th)*.8,.010+.007*np.cos(2*th+.6)],1),.0115,True,ns=10); K.bola('sabuk__selendang',p+[0,.012,.012],.0160,(1.1,1.,.7),3)
for sg in(1,-1):
    e=np.linspace(0,1,15); yy=p[1]-.17*e; xx=sg*(.012+.030*np.sin(e*1.9)); zz=np.array([float(Fj(np.arctan2(x,.16),max(y,-.79),.0)[2]) for x,y in zip(xx,yy)])+.016; C=np.stack([xx,yy,np.maximum.accumulate(zz)],1); K.isi('sabuk__selendang',[Sj.pita(C+[0,0,.0],np.repeat([[1.,0,.12*sg]],15,0),.0050,.0130)]); [K.pipa('sabuk__selendang',C[-1]+np.stack([x+0*np.linspace(0,1,4),-.040*np.linspace(0,1,4),.002*np.sin(np.linspace(0,1,4)*3+x*300)],1),.0016,ns=4) for x in np.linspace(-.012,.012,8)]
KP=Kaku(); LB=.55; g=sarung_pedang(KP,LB,[(0,.0400),(1,.0200)],kulit='sarung_merah',logam='perunggu_terang',gelang=(.06,.18),ujung=.040,nm='pedang',pang=3.,gelang_h=.008); [KP.pipa('pedang__perunggu_terang',np.array([[0,y,z*.0125] for y in np.linspace(.05,LB-.03,9)]),.0026,ns=6) for z in(1,-1)]
gagang_sarung(KP,'pedang__kayu_gagang',GP=0.092); palang_pedang(KP,'pedang__perunggu_terang',.010,L=.040,h=.0040,t=.0110); [KP.bola('pedang__tulang_gagang',c,r,(1,1,1),3) for c,r in(((0,-.108,0),.0200),((.021,-.090,0),.0125),((-.021,-.090,0),.0125),((0,-.090,.019),.0125),((0,-.090,-.019),.0125))]
Z.telamon(KP,g,w=.0070,pit=(66,74),yaw=(-8,0))
Z.tambah_medan(('pedang__tali_kulit',))
mantel(Z,y1=-1.38,geser=-70,lebar=58,bros=None,ruang=.022,lipat=.020)
F=Z.muka_badan(1); p=F(np.array([-.112]),np.array([-.160]),.004)[0]; n_=u_(np.array([-.25,.45,1.])); u=u_(np.cross([0,1.,0],n_)); bubut(K,'jubah__perunggu_terang',[-.001,0,.004,.0055,.0035,.0035,.0062,.0074],[.0002,.0325,.0325,.0285,.0255,.0085,.0070,.0003],36,R=np.stack([u,n_,np.cross(u,n_)],1),T=p)
Z.rambut(janggut=True,nm='rambut',tebal=.0100,garis=((0,.060),(.55,.054),(.95,.030),(1.25,-.030),(1.50,-.060),(1.75,-.090),(2.10,-.112),(3.15,-.120)))
rambut_panjang(Z,y0=-.060,y1=-.215,n=26,sisi=100,nm='rambut',r=.0072,hulu=.078,awal=.2,naik=.002)
Z._ikat_kepala('pita_ikat',y=.040,w=.0125,condong=.010,nm='kubah',simpul=.22) if hasattr(Z,'_ikat_kepala') else Z.ikat_kepala('pita_ikat',y=.040,w=.0125,condong=.010,nm='kubah',simpul=.22)
T=Kaku(); b_=hasta(T,L=2.20,mata=.22)
Z.ikut=dict(rambut='helm')
Z.selesai(['celana','sepatu','tunik','zirah','sabuk','jubah','helm','pedang','tombak'],'pedang',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0125,titik=(-.40,-.52,.215),lantai=b_))
