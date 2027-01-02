# Kaisar tetrarki sekitar tahun 300 menurut patung porfiri San Marco: topi Pannonia, zirah berotot, sabuk berbatu, pedang berkepala elang
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/roman/kit.py').read(),'roman/kit.py','exec'))
Z=Zirah('tetrarki'); K=Z.K
Z.bahan('besi','besi_tempa','besi_gelap','besi_terang','perunggu','perunggu_terang','linen','linen_cawat','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','kayu_gagang','kayu','kayu_perisai','tali_pegangan','tepi_perisai','kulit','tepi_sepatu','kuningan','tulang_gagang','gelap','emas_sepuh','rambut_kepala',batu_merah='email #8e1f24',batu_hijau='email #1f6b4a',wol_tunik='linen #e2dac6',lidah='kulit #e0d6bf',wol_jubah='wol_halus #5b2456',kulit_kaisar='kulit #7a2536',bulu_cokelat='bulu #47321f',emas_zirah='perunggu_terang #c99b45')
Z.sepatu_tali('sepatu','kulit_kaisar',tinggi=.060)
m=Z.J['sepatu__kulit_kaisar']; V=np.asarray(m[0]); Vn=np.asarray(m[1]); K2=Kaku(); z0,Lk=_ujung_kaki(Z); xs=float(V[V[:,0]>0][:,0].mean())
for i,(dx,t) in enumerate([(0,.80),(-.020,.66),(.020,.66),(0,.55),(-.024,.44),(.026,.44)]): k=V[:,0]>0; q=V-[xs+dx,0,z0+Lk*t]; j=np.flatnonzero(k&(np.hypot(q[:,0],q[:,2])<.012)); j=j[np.argmax(V[j,1])] if len(j) else None; j is not None and permata(K2,'sepatu__emas_sepuh',f"sepatu__{('batu_hijau','batu_merah')[i%2]}",V[j],Vn[j],r=.0058,kotak_=i%3==0,atas=(0,0,1.))
Z.pasang_lentur(K2)
Z.tunika(hem=-1.155,lengan=.50,lengan_prof=[(0,.006),(.20,.009),(.36,.006),(.50,.003)])
Z.pteruges('zirah','lidah',y0=-.720,panjang=.400,n=34,lapis=1,kembang=.012); otot_perunggu(Z,'zirah','emas_zirah',y0=-.700,ptera=None,bahu=False,turun=.018,y_leher=-.205,k=.45)
Z.pteruges('zirah','lidah',y0=-.715,panjang=.205,n=34,lapis=1,kembang=.016)
for s0 in(.110,.065,.020): Z.pteruges_bahu('zirah','lidah',s0=s0,s1=s0+.085,n=11,sudut=150)
T_=TabungBadan(np.minimum(Z.B,.2),Z.lo,Z.h,Z.CZ,-.80,-.58,.003,None,None,halus=(3.,4.)); a=np.linspace(0,2*np.pi,145); Fj=lambda t,y,o=0.:(lambda t,y,o:(lambda r:np.stack([r*np.sin(t),y,T_.CZ+r*np.cos(t)],-1))(T_.r(t,y)+o))(*KET(t,y,o)); K.lembar('zirah__emas_zirah',lambda t,v:Fj(t,-.725+.092*v),a,np.linspace(0,1,7),0.,.0020,T_.luar); [K.pipa('zirah__emas_zirah',Fj(a[:-1],0*a[:-1]+y,.0022),.0034,True,ns=7) for y in(-.723,-.635)]
for i in range(24): t=2*np.pi*i/24; p=Fj(t,-.679,.0020); n_=u_(T_.luar(p)); permata(K,'zirah__emas_zirah','zirah__emas_sepuh',p,n_,r=(.0165,.0270),h=.008)
Z.sabuk_permata('sabuk','emas_sepuh',('batu_hijau','batu_merah','batu_merah','batu_hijau'),y=-.490,w=.0290,n=22)
mantel(Z,y1=-1.470,geser=-70,lebar=60,bros='emas_sepuh',jenis='bundar',ruang=.022,lipat=.020)
Z.rambut(janggut=True,nm='rambut',tebal=.0045)
H=Helm(Z,AX=.1040,AF=.1180,AB=.1200,Yb=.050,Yt=.148,pang=2.1,profil=[(0,1),(.45,1.025),(.85,1.055),(.955,1.05),(.992,.98),(1,.03)]); H.kubah('bulu_cokelat',gulung=.0030); H.pita_datar('bulu_cokelat',f0=.0,f1=.070,teb=.0042,nm='tepi',o=.0006)
LB=.62; KP=Kaku(); g=sarung_pedang(KP,LB,[(0,.0330),(.5,.0315),(.95,.0330),(1,.0325)],kulit='emas_sepuh',logam='emas_sepuh',gelang=(.05,.20),ujung=.050,mulut=.045,nm='pedang',pang=4.,gelang_h=.012)
for i in range(10):
    y=.075+.0520*i; [permata(KP,'pedang__emas_sepuh',f"pedang__{('batu_merah','batu_hijau')[(i+k)%2]}",[x,y,z*.0118],[0,0,z],r=(.0095,.0200),kotak_=True,h=.0030) for z in(1,-1) for k,x in enumerate((-.0135,.0135))]
palang_pedang(KP,'pedang__emas_sepuh',.012,L=.042,h=.0080,t=.0120); KP.pipa('pedang__emas_sepuh',np.array([[0,y,0] for y in np.linspace(.010,-.088,21)]),.0125+.0012*np.cos(np.arange(21)*np.pi),ns=14); kepala_griffin(KP,'pedang__emas_sepuh',[.002,-.084,0],[1.,0,0],[0,-1.,0],sk=1.75,mata='pedang__batu_merah',jenis='elang')
Z.telamon(KP,g,w=.0130) if False else Z.gantung(KP,g,sisi=1,pit=(68,76),yaw=(-10,0),zz=(.0,.04,.08))
Z.ikut=dict(rambut='helm',janggut='helm')
Z.selesai(['sepatu','tunik','zirah','sabuk','jubah','helm','pedang'],'helm')
