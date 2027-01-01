# Prajurit Basotho sekitar 1840 menurut gambar "A Mosuto Warrior" (Casalis 1861) dan uraian Arbousset
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/africa/kit.py').read(),'africa/kit.py','exec'))
Z=Zirah('basotho'); K=Z.K
Z.bahan('tali_kulit','besi','kuningan','kulit_sabuk','gading',kulit_lunak='kulit #a9814f',kulit_bulu='bulu_pendek #80603c',kulit_pucat='bulu_pendek #c9b48a',anak_sapi='bulu_pendek #cbb182',macan=dict(jenis='ubin',peta='leopard.jpg',kasar=.95,dua=True),tembaga_kilap='tembaga #8a4a2c',sarung_kayu='kayu #6d4a2a',manik_pucat='polos #e2d8bf',manik_hitam='polos #27201b',rambut_kepala='polos #19130f',bulu_halus='rambut #241d18',bulu_unta='polos #161413',bulu_unta2='polos #262120',bambu='kayu #a3834c',kayu_tombak='kayu #7d5b38',kayu_gelap='kayu #43291a',kulit_perisai='bulu_pendek #d8bf92',tepi_perisai='kulit #9a7c52',tali_pegangan='kulit #7a5836')
Z.kain_lilit('tseha','kulit_lunak',atas=-.605,hem=-.860,kibar=.006,lipat=.003,tebal=.0060,longgar=.0022)
Z.celemek('kulit_pinggul','kulit_bulu',y0=-.612,y1=-.955,t0=0,lebar=lambda v:.205+.020*v,tebal=.0046,ruang=.0026,lipat=.007,nl=4,bawah=lambda a:.018*np.sin(a*7)+.010*np.sin(a*15+1)); Z.celemek('kulit_pinggul','kulit_bulu',y0=-.612,y1=-.945,t0=180,lebar=lambda v:.190+.020*v,tebal=.0046,ruang=.0040,lipat=.007,nl=4,bawah=lambda a:.016*np.sin(a*8+2)+.010*np.sin(a*17))
Z.celemek('kulit_pinggul','kulit_pucat',y0=-.618,y1=-1.045,t0=34,lebar=lambda v:.055-.022*v,tebal=.0036,ruang=.0036,lipat=.004,bawah=lambda a:-.030*(1-a**2)); Z.sabuk('kulit_pinggul','kulit_lunak',y=-.612,w=.0120,tebal=.0036,ujung=0)
Z.selubung_kaki('betis','anak_sapi',atas=-1.375,tebal=.0060); 
for i,y in enumerate((-1.395,-1.430,-1.465,-1.500)): Z.gelang('betis','tali_kulit','betis',y+.004,n=1,r=.0024,lebih=.0028)
T_,ke_,_=Z.di_anggota('betis',-1.380,-1.520,.0042); K2=Kaku()
for y in(-1.395,-1.430,-1.465,-1.500):
    q=T_(np.array([np.pi/2]),np.array([-1.380-y]),.0035)[0]; K2.bola('betis__tali_kulit',q,.0052,(1,.8,1),1); [K2.pipa('betis__tali_kulit',np.array([q,q+[.010,-.010,s*.008],q+[.012,-.028,s*.013]]),.0016,ns=5) for s in(1,-1)]
Z.pasang_anggota(K2,None)
im=cat_kulit(1200,1000,(186,142,84),(40,29,20),n=520,besar=(13,22),seed=5,bulu_=60000,perut=(214,188,144)); simpan_cat(im,AS(Z)+'leopard.jpg',aus=.12,seed=3); uv_=lambda a,v:np.stack([np.asarray(a)*.5+.5,np.asarray(v)],-1)
Z.jubah('mantel','macan',y1=-1.235,y0=-.136,lebar=70.,depan=152.,tebal=.0052,ruang=.012,lipat=.014,nl=7,kembang=.05,uv=uv_); FJ=Z.FJ
for i,a in enumerate((-.93,-.62,-.28,.06,.36,.68,.94)): p=FJ(a,.985); L=(.20,.11,.24,.13,.10,.22,.12)[i]; e=np.linspace(0,1,14); K.pipa('mantel__kulit_bulu',p+np.stack([.012*np.sin(e*4+i),.012-L*e,-.006*np.sin(e*3)],1),np.interp(e,[0,.15,.8,1],[.0120,.0130,.0105,.0020]),ns=8)
# khau: lembaran tembaga berbentuk V di atas bulu mantel
del Z.BT; Z.BT=N.gaussian_filter(np.minimum(Z.B,Z.L),.020/float(np.ravel(Z.h)[0])).astype(F4)      # permukaan yang dihaluskan: lembar logam tidak ikut tepi mantel
for sg in(1,-1):
    c,N_=Z.tali_badan('khau','tembaga_kilap',[(sg*.020,-.362,.120),(sg*.062,-.285,.125),(sg*.092,-.212,.092),(sg*.108,-.160,.046)],w=.070,teb=.0026,off=.0070); sb=u_(np.cross(np.gradient(c,axis=0),N_)); [K.pipa('khau__tembaga_kilap',c+sb*.035*q+N_*.0016,.0026,ns=7) for q in(1,-1)]; [K.pipa('khau__tembaga_kilap',np.stack([c[j]+sb[j]*.035*q+N_[j]*.0016 for q in np.linspace(-1,1,5)]),.0026,ns=7) for j in(0,-1)]
del Z.BT
c,_=Z.tali_sudut('khau','tali_kulit',[(66,-.158),(92,-.146),(118,-.140),(150,-.136),(180,-.134),(210,-.136),(242,-.140),(268,-.146),(294,-.158)],w=.010,teb=.0026,off=.0040)
Z.kalung_manik('pisau','manik_pucat',y=-.132,r=.0036,turun=.060,jns=['manik_pucat','manik_pucat','manik_hitam'],n=2); Z.kalung_manik('pisau','tali_kulit',y=-.126,r=.0016,turun=.160); Z.jimat('pisau','sarung_kayu',[(0,-.390,.0165,.0720)],tb=.0110); q=K.hasil()['pisau__sarung_kayu'][0]; zp=q[:,2].max(); yq=q[:,1].max(); K.loft('pisau__kayu_gelap',[yq-.004,yq,yq+.040,yq+.052,yq+.058],0.,[.0085,.0090,.0070,.0110,.0090],[.0060,.0066,.0060,.0080,.0060],nj=12,z=zp-.007)
Z.gelang('gelang','kuningan','lengan',.150,n=1,r=.0034,pang=(.7,3.)); Z.gelang('gelang','kuningan','hasta',.195,n=4,r=.0027,sisi='kiri')
Z.rambut_keriting(tebal=.0090,tinggi=.002,ikal=.0018,n=9000); Z.rambut(janggut=True,garis=((0,.064),(3.15,.05)),tebal=.0030)
Z.HT['kabuto_jambul']=(4,[0,.12,-.08],0,1); jambul_bulat(K,'kabuto_jambul','bulu_halus',[0,.118,-.070],[0,.75,-.65],.142,n=1500,r=.0011,sebar_=1.55,jatuh=.12); K.bola('kabuto_jambul__tali_kulit',[0,.116,-.068],.016,(1,.8,1),2)
# dua tombak dan perisai bersayap dengan mokhele di tangan kiri
pr=[(0,.172),(.10,.190),(.20,.196),(.275,.168),(.318,.118),(.326,.082),(.312,.078),(.262,.104),(.200,.112),(.150,.082),(.132,.020),(.144,-.060),(.182,-.150),(.196,-.222),(.150,-.196),(.080,-.166),(0,-.156)]; kr=Cs(np.arange(17),np.array(pr)); pr=[tuple(v) for v in kr(np.linspace(0,16,65))]; pr=pr+[(-x,y) for x,y in pr[::-1][1:-1]]; lk=lambda x,y:-.45*x**2-.10*(y/.2)**2*.05
S=Kaku(); ke=lambda q:np.stack([q[:,0],q[:,1],q[:,2]+lk(q[:,0],q[:,1])],1); keping(S,'perisai__kulit_perisai',pr,-.0045,.0,ke,.0012); P3=np.array([[x,y,lk(x,y)-.0022] for x,y in pr]); S.pipa('perisai__tepi_perisai',P3,.0036,True,ns=6); e=np.linspace(0,1,23); b_=ss(np.clip(np.sin(np.pi*e)*2.2,0,1)); S.pipa('perisai__tali_pegangan',np.stack([0*e,.080*np.cos(np.pi*e),-.006*(1-b_)-.046*b_],1),.0092,ns=10)
rg=np.random.default_rng(6)
for _ in range(22): x,y=rg.uniform(-.17,.17),rg.uniform(-.13,.17); (abs(x)<.12 or y>.11) and paku(S,'perisai__tepi_perisai',np.array([[x,y,lk(x,y)+.0002]]),[[0,0,1.]],rg.uniform(.004,.008),.0006)
S.pipa('mokhele__bambu',np.array([[-.020,-.300,-.030],[-.020,.2,-.026],[-.020,1.020,-.026]]),.0085,ns=9)
for i in range(2300): q=rg.uniform(0,1); a=rg.uniform(0,6.283); p=np.array([-.020,.185+.845*q,-.026]); k=np.array([np.cos(a),0,np.sin(a)]); R=np.interp(q,[0,.12,1],[.050,.078,.040])*rg.uniform(.7,1.1); up=rg.uniform(.1,.7) if q<.97 else 1.6; S.pipa(f'mokhele__{"bulu_unta" if i%3 else "bulu_unta2"}',np.array([p+k*.006,p+k*R*.5+[0,up*R*.5,0],p+k*R*.92+[0,up*R*.45,0],p+k*R+[0,up*R*.12,0]]),np.array([.0016,.0026,.0030,.0006]),ns=3)
for dx,L in((.040,.0),(.056,.03)):
    S.pipa('tombak__kayu_tombak',np.array([[dx+.02,-.720+L,-.046],[dx,0,-.044],[dx-.012,.420+L,-.042]]),.0076,ns=8); u=u_(np.array([-.012,.420,0])); v=np.array([dx-.012,.420+L,-.042]); S.pipa('tombak__tali_kulit',np.stack([v-u*.05,v+u*.01]),.0092,ns=8); S.pipa('tombak__besi',np.stack([v,v+u*.12]),.0038,ns=7); e=np.linspace(0,1,14); w=np.interp(e,[0,.2,.5,1],[.0035,.0150,.0140,.0005]); v2=v+u*.112; keping(S,'tombak__besi',[(a,b*.22) for a,b in zip(w,e)]+[(-a,b*.22) for a,b in zip(w[::-1],e[::-1])],-.0015,.0015,lambda q,v2=v2,u=u:v2+q[:,:1]*np.array([u[1],-u[0],0])+q[:,1:2]*u+q[:,2:]*[0,0,1.],.0010)
SD=lambda u,v:(lambda u,v:np.stack([.17*u,.19*v,lk(.17*u,.19*v)],-1))(*np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float))); dl,bk=dalam_dari(SD)
T=Kaku(); tongkat(T,'pentung',-.120,.420,.0095,.0115,bahan='kayu_gelap'); T.bola('pentung__kayu_gelap',[0,.450,0],.0385,(1,.95,1),3); T.loft('pentung__kayu_gelap',[-.130,-.126,-.118,-.112],0.,[.0090,.0125,.0125,.0095],[.0090,.0125,.0125,.0095],nj=14)
Z.ikut=dict(rambut='helm',janggut='helm',mokhele='perisai',tombak='perisai')
Z.selesai(['tseha','kulit_pinggul','betis','mantel','khau','pisau','gelang','helm','pentung','perisai'],'helm',kanan=dict(K=T,grup='pentung',nama='pentung',r=.0120,titik=(-.37,-.55,.24),poros=(-.10,1,.50)),perisai=dict(K=S,dalam=dl,belakang=bk(.0045),HZ=[0,0,-.046],r=.0094,bawah=-.35))
