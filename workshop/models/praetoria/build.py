# Prajurit Praetoria menurut relief Louvre: zirah berotot dengan Medusa, helm Attika berjambul bulu, perisai kilat bersayap
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/roman/kit.py').read(),'roman/kit.py','exec'))
Z=Zirah('praetoria'); K=Z.K
Z.bahan('besi','besi_tempa','besi_gelap','besi_terang','perunggu','perunggu_terang','linen','linen_cawat','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','kayu_gagang','kayu','kayu_perisai','tali_pegangan','tepi_perisai','kulit','tepi_sepatu','kuningan','tulang_gagang','gelap','perak','emas_sepuh',wol_tunik='wol_halus #ece6d6',wol_leher='wol_halus #a5342a',kulit_sepatu='kulit #4a2f20',lidah='kulit #d9caa4',rumbai='linen #cdbb8c',bulu_merah='bulu_kuda #a32820' if False else 'rambut #9c2a20',muka=dict(jenis='ubin',peta='shield.jpg',kasar=.5),sarung_perak='perak #bcb8ac')
Z.cawat('cawat','linen_cawat',sabuk=None,turun=-.80)
Z.sepatu_tali('sepatu','kulit_sepatu',tinggi=.095)
Z.tunika(hem=-1.030,lengan=.17)
Z.focale('tunik','wol_leher')
b='perunggu_terang'; Z.pteruges('zirah','lidah',y0=-.625,panjang=.340,n=22,lapis=1,kembang=.045,rumbai='rumbai'); Z.pteruges('zirah','lidah',y0=-.612,panjang=.135,n=24,lapis=1,kembang=.016,rumbai='rumbai',ruang=.010)
Z.otot_nu=69; Z.otot_nv=57; otot_perunggu(Z,'zirah',b,y0=-.605,ptera=None,bahu=False,turun=.012,y_leher=-.215,k=1.)
for s0 in(.070,.025): Z.pteruges_bahu('zirah','lidah',s0=s0,s1=s0+.055,n=11,sudut=125)
Z._lidah_bahu('zirah',b,x=.092,lebar=.035,y0=-.300,a0=16,a1=152,teb=.0018,kaku=.6,gulung=b)
F=muka_jala(Z,f'zirah__{b}'); Fd=lambda x,y,o=0.:F(x,np.asarray(y)-.318,o); w=wajah_bulat(0,0,.030,.014); timbul(K,f'zirah__{b}',Fd,w,1.,(-.036,.036),(-.036,.036),49,49,.0002,topeng_=lambda x,y:np.hypot(x,y)>.0325)      # Medusa di dada
for i in range(18): a=-2.45+4.9*i/17; e=np.linspace(0,1,10); rr=.031+.020*e*(1+.35*np.abs(np.sin(a))); aa=a+.26*np.sin(e*5+i*1.3); K.pipa(f'zirah__{b}',Fd(rr*np.sin(aa),rr*np.cos(aa),.0075-.006*e),.0042*(1-.75*e),ns=6)
[K.pipa(f'zirah__{b}',Fd(sg*np.array([.024,.020,.008,-.004]),np.array([-.018,-.034,-.040,-.034]),.004+0*np.arange(4)),.0026,ns=6) for sg in(1,-1)]
Z.tambah_medan(('zirah__',)); Z.sabuk('sabuk','kulit_sabuk',y=-.452,w=.0200,ujung=0); p=np.array([Z.Sb(a,0.,Z.sabuk_teb+.0004) for a in np.linspace(-np.pi,np.pi,27)[:-1]]).reshape(-1,3); paku(K,'sabuk__kuningan',p,u_(p*[1,0,1]-[0,0,Z.CZ]),.0068,.0036)
for sg in(1,-1):
    for k in(0,1): t=W(sg*(20+6*k)); q=np.asarray(Z.Sb(t,-1.,Z.sabuk_teb+.002)).reshape(3); a=np.linspace(0,np.pi,15); w0=.012; K.isi('sabuk__kulit_sabuk',[Sj.pita(np.stack([q[0]+w0*np.cos(a)*(1 if k else -1),q[1]+.006-.058*np.sin(a)**.8,q[2]+.0035+.003*k+0*a],1),np.repeat([[0,0,1.]],15,0),.0070,.0011)]) if False else K.pipa('sabuk__kulit_sabuk',F(q[0]+w0*np.cos(a),q[1]+.006-.055*np.sin(a)**.8,.0035+.0015*k),.0030,ns=6)
KP=Kaku(); g=gladius(KP,'pompeii',sarung='sarung_perak',logam='kuningan'); Z.gantung(KP,g,sisi=-1,pit=(72,80),yaw=(-8,0),zz=(-.01,.03,.06),tali='kulit_sabuk')
e_='emas_sepuh'; H=Helm(Z,AX=.1010,AF=.1200,AB=.1240,Yb=.042,Yt=.168,pang=2.15,profil=PROFIL_BULAT,rim=lambda t:-.055*ss((q_(t)-108)/34)+.014*np.exp(-((q_(t)-92)/16)**2)); H.kubah(e_,gulung=.0016); H.tengkuk_pelat(e_,lebar=.036,w=58,miring=.45,rusuk=0)
q=H.tahap('dahi',20,(0,.03,.12)); hd=lambda a:.018+.052*np.clip(1-np.abs(a),0,1)**1.25; Gd=lambda a,v,o=0.:(lambda a,v,o:(lambda t,y:H(t,.040+y*.35/H.LP,.0030+o)+np.stack([np.sin(t)*y*.16,y*.72,np.cos(t)*y*.26],-1))(a*W(82),v*hd(a)))(*KET(a,v,o))
K.lembar(f'{q}__{e_}',Gd,np.linspace(-1,1,69),np.linspace(0,1,13),0.,.0016,H.luar); a=np.linspace(-1,1,69); K.pipa(f'{q}__{e_}',np.concatenate([Gd(a,0*a+1.,.0008),Gd(a[::-1],0*a,.0008)]),.0017,True,ns=6); [[K.bola(f'{q}__{e_}',p_,.0021,(1,1,1),1) for p_ in Gd(np.linspace(-.96,.96,66),0*np.linspace(0,1,66)+v,.0024)] for v in(.13,.87)]; [K.pipa(f'{q}__{e_}',Gd(np.array([x-.014*np.sign(x),x+.014*np.sign(x)]),np.array([.26,.74]),.0020),.0010,ns=4) for x in np.linspace(-.9,.9,36)]
q=H.tahap('hias',17,(0,.02,.12)); KV=Kanvas(.16,.11,px=2400); sulur(KV,(-.060,-.030),.120,arah=1,v=130,t=.0040,n=3,naik=.020)
for sg in(1,-1):
    Hs=lambda x,y,o=0.,sg=sg:H(sg*(W(98)+np.asarray(x)/.112),np.clip(.50+np.asarray(y)/H.LP,.02,.97),o); relief_warna(K,'kabuto_hias',Hs,KV,e_,tinggi=.0034,n=(120,80)); x0=.072      # kalajengking kecil
    K.bola(f'{q}__{e_}',Hs(x0,-.004,.0018),.0060,(.8,1.25,.6),2); K.pipa(f'{q}__{e_}',Hs(x0+np.array([0,.002,.008,.013,.011]),np.array([.002,.012,.020,.014,.006]),.0022),np.array([.0036,.0030,.0026,.0022,.0006]),ns=6)
    for s_ in(1,-1): K.pipa(f'{q}__{e_}',Hs(x0+s_*np.array([.003,.009,.008]),np.array([-.009,-.015,-.022]),.0018),np.array([.0016,.0022,.0006]),ns=5); [K.pipa(f'{q}__{e_}',Hs(x0+s_*np.array([.004,.011]),np.array([-.004+.004*k,-.006+.005*k]),.0014),.0008,ns=4) for k in range(3)]
H.pipi(e_,panjang=.118,engsel='perunggu',tepi=e_,mutiara=e_,profil=((0,.022),(.15,.026),(.40,.024),(.65,.020),(.85,.014),(1,.004)),tengah=((0,-.006),(.4,.000),(.7,.018),(1,.040)))
for sg in(1,-1): p=H(W(sg*84),.115,.004); n_=H.n(W(sg*84),.115); u=u_(np.cross([0,1.,0],n_)); v=np.cross(n_,u); K.bola(f'{q}__{e_}',p+n_*.002,.0046,(1,1,.9),2); [K.pipa(f'{q}__{e_}',np.array([p+(u*np.cos(k)+v*np.sin(k))*.004,p+(u*np.cos(k)+v*np.sin(k))*.0095+n_*.002,p+(u*np.cos(k)+v*np.sin(k))*.0145]),np.array([.0016,.0040,.0012]),ns=6) for k in np.arange(7)*2*np.pi/7]
q=H.tahap('jambul',8,[0,.22,0]); f=np.linspace(.20,1.,31); rel=np.concatenate([H(0*f,np.minimum(f,.999),.010),H(0*f+np.pi,np.minimum(f[::-1],.999),.010)[1:-6]]); rel[:,0]=0; rel=N.gaussian_filter1d(rel,1.5,axis=0,mode='nearest'); nr=u_(np.stack([0*rel[:,0],np.gradient(rel[:,2])*-1,np.gradient(rel[:,1])],1)); nr*=np.sign((nr*(rel-[0,.06,H.CZ])).sum(1))[:,None]
K.isi(f'{q}__{e_}',[Sj.pita(rel,np.repeat([[1.,0,0]],len(rel),0),.0160,.0055)]); [[K.bola(f'{q}__{e_}',rel[i]+nr[i]*.0060+[s_*.0052,0,0],.0021,(1,1,1),1) for i in range(0,len(rel))] for s_ in(1,-1)]; rg=np.random.default_rng(3); m=len(rel)
for j in range(10):
    i0=int((m-1)*(j+.5)/10); hh=np.interp(j/9,[0,.35,1],[.130,.125,.070]); tg=u_(np.gradient(rel,axis=0)[i0])
    for k in range(64): d=u_(nr[i0]+tg*rg.normal(0,.17)+np.array([rg.normal(0,.10),0,0])); e=np.linspace(0,1,5); L=hh*rg.uniform(.82,1.05); K.pipa(f'{q}__bulu_merah',rel[i0]+nr[i0]*.005+tg*rg.normal(0,.0045)+[rg.normal(0,.0022),0,0]+d*(L*e)[:,None]-np.array([0,.018,0])*(e**2)[:,None],np.array([.0014,.0029,.0033,.0026,.0005]),ns=4)
T=Kaku(); b_=hasta(T,L=2.20,mata=.18)
c=Cat(.57,.98,'#a8281f'); w_='#dcb04a'; bt=lambda v:np.clip(1-np.abs(v)**1.75,0,1)**.5; c.bingkai(.018,.020,w_,bt)
for sy in(1,-1):
    for sx in(1,-1):
        for i in range(6): x0=sx*(.030+.020*i); y0=sy*(.090+.006*i); L=.235-.032*i; c.poli([(x0-sx*.008,y0),(x0+sx*.008,y0),(x0+sx*(.018+.010*i),y0+sy*L*.72),(x0+sx*(.014+.012*i),y0+sy*L),(x0+sx*.004*i,y0+sy*L*.80)],w_)
    c.garis([(0,sy*.095),(.011,sy*.15),(-.011,sy*.21),(.011,sy*.27),(-.008,sy*.33),(0,sy*.385)],w_,.013); c.poli([(-.016,sy*.375),(.016,sy*.375),(0,sy*.425)],w_)
for sx in(1,-1): c.petir((sx*.165,0),90,.20,w_,lebar=.016); [c.garis([(sx*.215,y),(sx*.215,y+.030),(sx*.195,y+.030)],w_,.007) for y in(-.13,-.06,.03,.10)]
c.simpan(AS(Z)+'shield.jpg')
S=Kaku(); SP=scutum(.57,.98,.070,'lonjong',p=1.85); qp=perisai_siap(S,SP,muka='muka',dalam='kayu_perisai',tepi='emas_sepuh',rt=.0068); umbo(S,SP,'perunggu_terang',r=.066,h=.080,flens=.016)
Z.selesai(['cawat','sepatu','tunik','zirah','sabuk','pedang','helm','tombak','perisai'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0125,titik=(-.40,-.52,.215),lantai=b_),perisai=qp)
