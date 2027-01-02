# Legiuner penyerbuan Britania tahun 43: zirah lempeng Corbridge A, helm besi Valkenburg, pedang Fulham terhunus, perisai bersayap
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/roman/kit.py').read(),'roman/kit.py','exec'))
Z=Zirah('legiunerclaudius'); K=Z.K
Z.bahan('besi','besi_tempa','besi_gelap','besi_terang','perunggu','perunggu_terang','linen','linen_cawat','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','kayu_gagang','kayu','kayu_perisai','tali_pegangan','tepi_perisai','kulit','tepi_sepatu','kuningan','tulang_gagang','gelap','emas_sepuh',wol_tunik='wol_halus #a04c3a',wol_leher='wol_halus #d8caa8',sarung_merah='kulit #6a3424',muka=dict(jenis='ubin',peta='shield.jpg',kasar=.55))
Z.cawat('cawat','linen_cawat',sabuk=None,turun=-.80)
Z.caligae(naik=.090,silang=6)
Z.tunika(hem=-1.060,lengan=.24)
Z.focale('tunik','wol_leher')
Z.segmentata('zirah','besi_terang','kuningan','tali_kulit',n=8,jenis='corbridge')
Z.cingulum('sabuk','kulit_sabuk','perunggu_timah',y=-.655,w=.0215,n=18,tali=6,panjang=.28,bandul='bulan')
KD=Kaku(); pugio(KD,rangka=True); Z.pasang_pugio(KD,t=62)
KP=Kaku(); LB=.52; lb=[(0,.0340),(.25,.0305),(.55,.0298),(.76,.0300),(.86,.0215),(1,.0008)]; g=sarung_pedang(KP,LB,[(x,w+.001) for x,w in lb[:-1]]+[(1,.0030)],YB=.0,kulit='sarung_merah',logam='kuningan',gelang=(.070,.145),ujung=.070,nm='pedang2',gelang_h=.007); Z.gantung(KP,g,sisi=-1,pit=(74,82),yaw=(-8,0),zz=(-.01,.03,.06),tali='kulit_sabuk')
H=helm_galea(Z,'besi_terang','kuningan',jenis='galia',leher=.078,turun=.060,alis=False,bos=False,jambul_duduk=None,Yt=.158,pipi=PIPI_LEGIUN,rusuk=3); pr='kabuto_hias'
q=H.tahap('hias',17,(0,.02,.12))
for sg in(1,-1):      # sepasang alis timbul bergelombang
    for d in(0,.0085): t=np.linspace(6,70,37); u=(t-6)/64; f=.235+d/H.LP*1.+.090*np.sin(np.pi*np.clip(u*1.55,0,1))+.028*np.sin(np.pi*np.clip((u-.60)/.4,0,1))-.055*u; K.pipa(f'{q}__besi_terang',H(W(sg*t),f,.0008),.0020*np.interp(u,[0,.1,.85,1],[.7,1,1,.25]),ns=6)
H.pita_busur('emas_sepuh',-72,72,.040,.120,teb=.0006,o=.0006,nm='hias',urut=17)
c=H(W(180),.80,.0012); n_=H.n(W(180),.80); [balok(K,f'{q}__kuningan',np.array([-.010,-.009,.009,.010]),np.array([.0075,.0085,.0085,.0075]),np.array([.0012,.0022,.0022,.0012]),5.,nn=14,ke=lambda Q:c+Q[...,0:1]*np.array([1.,0,0])+Q[...,1:2]*u_(np.cross(n_,[1.,0,0]))+Q[...,2:3]*n_)]; K.pipa(f'{q}__kuningan',np.array([c+n_*.002+[.0025,0,0],c+n_*.009+[.0025,0,0]]),.0016,ns=5); K.pipa(f'{q}__kuningan',np.array([c+n_*.002-[.0025,0,0],c+n_*.009-[.0025,0,0]]),.0016,ns=5); paku(K,f'{q}__kuningan',H(0.,.66,.001)[None],H.n(0.,.66)[None],.0045,.0060)
T=Kaku(); gladius_terhunus(T,jenis='mainz',LB=.52) if False else None
GLADIUS['fulham']=(.520,lb); gladius_terhunus(T,jenis='fulham')
c=Cat(.71,1.00,'#8a2a22'); w_='#d8b24a'; c.bingkai(.012,.016,w_)
for sx in(1,-1):
    for sy in(1,-1):
        for i in range(7): a=W(sy*(14+10*i)); r0,r1=.105,.30+.030*np.sin(i*1.1)+.012*i; p=lambda r,da=0.:(sx*(np.cos(a+da)*r*.88),np.sin(a+da)*r*1.18); c.poli([p(r0,-.045),p((r0+r1)/2,-.055),p(r1-.02,-.035),p(r1,.0),p(r1-.03,.030),p(r0,.035)],w_)
z=[(0,.11),(.018,.17),(-.018,.22),(.018,.28),(-.018,.34),(.006,.41),(0,.455)]; [c.garis([(x,sg*y) for x,y in z],w_,.014) for sg in(1,-1)]
c.simpan(AS(Z)+'shield.jpg')
S=Kaku(); SP=scutum(.62,1.00,.18,'persegi'); qp=perisai_siap(S,SP,muka='muka',dalam='kayu_perisai',tepi='kuningan'); umbo(S,SP,'besi_tempa',r=.062,h=.060,kotak=(.092,.092))
Z.selesai(['cawat','sepatu','tunik','zirah','sabuk','belati','pedang2','helm','pedang','perisai'] if False else ['cawat','sepatu','tunik','zirah','sabuk','belati','helm','pedang','perisai'],'helm',kanan=dict(K=T,grup='pedang',nama='pedang',r=.0135,titik=(-.36,-.60,.22)),perisai=qp)
