# Penunggang Batavi di Nijmegen sekitar tahun 50: helm bertopeng perak berbulu, baju rantai, spatha di kanan, perisai berkarangan daun
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/roman/kit.py').read(),'roman/kit.py','exec'))
Z=Zirah('nijmegen'); K=Z.K
Z.bahan('besi','besi_tempa','besi_gelap','besi_terang','perunggu','perunggu_terang','linen','linen_cawat','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','kayu_gagang','kayu','kayu_perisai','tali_pegangan','tepi_perisai','kulit','tepi_sepatu','kuningan','tulang_gagang','gelap','perak','rantai','rambut_kepala',topeng_perak='perak #c9c8c4',bulu_jingga='rambut #8f5228',anyaman='rambut #4a2a1c',wol_tunik='wol_halus #2f6a70',wol_celana='wol_halus #d8c9a5',wol_leher='wol_halus #34528a',muka=dict(jenis='ubin',peta='shield.jpg',kasar=.5),kayu_merah='kayu #6a2c20',sarung_hitam='kulit #2b211c',tepi_rantai='kulit #6a4a30')
Z.cawat('cawat','linen_cawat',sabuk=None,turun=-.80)
Z.caligae(naik=.095,silang=6)
Z.brakae('celana','wol_celana',bawah=-1.17)
Z.tunika(hem=-.935,lengan=.50,lengan_prof=[(0,.005),(.20,.008),(.38,.006),(.50,.003)])
Z.focale('leher','wol_leher')
Z.hamata('rantai',hem=-.865,lengan=.125,n=17000); Z.bahu_ganda('rantai',bentuk='mantel',tepi='tepi_rantai',y0=-.300,x1=.050,n=4700); _kait_ular(Z,'rantai2','perunggu_terang',-.262,.045)
Z.cingulum('sabuk','kulit_sabuk','perunggu',y=-.615,w=.0175,n=0)
KP=Kaku(); g=gladius(KP,'spatha',sarung='sarung_hitam',logam='perunggu_terang',kayu='kayu_merah',LB=.65,hias=False); Z.telamon(KP,g,w=.0110,sisi=-1)
H=Helm(Z,AX=.1030,AF=.1190,AB=.1240,Yb=.042,Yt=.168,pang=2.15,profil=PROFIL_BULAT,rim=lambda t:-.062*ss((q_(t)-96)/30)); H.kubah('besi_tempa',gulung=.0016)
H.tengkuk_pelat('besi_tempa',lebar=.030,w=66,miring=.25,rusuk=0); H.pita_datar('perunggu_terang',f0=.0,f1=.085,teb=.0016,nm='dahi',sudut=78) if False else H.pita_busur('perunggu_terang',-80,80,.0,.095,teb=.0016,nm='dahi',urut=20); [H.garis_kubah('perunggu_terang',np.linspace(W(-80),W(80),41),f+0*np.linspace(0,1,41),.0011,o=.0020,nm='dahi') for f in(.018,.045,.072)]
M=topeng_wajah(H,'topeng_perak',y0=-.130,y1=.052,sudut=88,k=1.,alis=1.,mata=((.0325,-.002),(.0165,.0038)),engsel='perunggu',telinga=82)
q=H.tahap('topeng',12,[0,0,.16]); [K.bola(f'{q}__gelap',M(sg*(x/.098),y,.0002),.0017,(1,1,.4),1) for sg in(1,-1) for x,y in((.0270,-.0155),(.0340,-.0155),(.0305,-.0215))]; [K.bola(f'{q}__perunggu_terang',M(sg*W(76),-.088,.0010),.0052,(1,1,.8),2) for sg in(1,-1)]
q=H.tahap('hias',17,(0,.02,.12)); n=34; rg=np.random.default_rng(3)      # kopiah anyaman rambut dengan poni bulu di dahi
for j in range(13):
    f=.165+.80*(j+.5)/13; t=np.linspace(0,2*np.pi,133)[:-1]; m_=max(8,int(30*np.hypot(*H(0.,f)[[0,2]]-np.array([0,H.CZ]))/.12)) if True else n; K.pipa(f'{q}__anyaman',H(t,f+.014*np.sin(t*m_)*(1 if j%2 else -1),.0032+.0010*np.cos(t*m_)),.0048,True,ns=5)
for i in range(440):
    t=rg.uniform(-W(104),W(104)); f=.155+rg.uniform(-.02,.03); e=np.linspace(0,1,6); L=rg.uniform(.034,.050)*(1 if abs(t)<1.3 else .9); p=H(t,f,.003); n_=H.n(t,f); d=np.stack([n_*.55*(1-k)+np.array([0,-1.,0])*k*1.0+np.array([np.cos(t),0,-np.sin(t)])*rg.normal(0,.18) for k in e]); Pq=p+np.cumsum(u_(d),0)*L/6; out=np.stack([np.sin(t)+0*e,0*e,np.cos(t)+0*e],1); K.pipa(f'{q}__bulu_jingga',Pq+out*.003,np.array([.0018,.0021,.0021,.0018,.0012,.0004]),ns=4)
Z.rambut(janggut=False,nm='rambut',tebal=.0050)
T=Kaku(); b_=hasta(T,L=2.40,mata=.22,r=.0140)
c=Cat(.60,1.04,'#2c4a86',px=900); w_='#d5d3c4'; bt=lambda t:np.stack([.230*np.sin(t),.445*np.cos(t)],-1); [c.daun((0,0),.10,w_,n=13,lb=.014,pj=.030,buka=20)]
for sg in(1,-1):
    t=np.linspace(W(180),W(14),25)
    for i in range(24): p,q_0=bt(sg*t[i]),bt(sg*t[i+1]); d=u_(q_0-p); n_=np.array([-d[1],d[0]]); [c.poli([p,p+d*.018+n_*k*.017,p+d*.040+n_*k*.020,p+d*.026+n_*k*.004],w_) for k in(1,-1)]; i%3==0 and c.bulat(p+n_*.020,.0055,'#c8a24a')
    c.garis([bt(sg*x) for x in t],w_,.004); c.garis([(sg*.010,-.110),(sg*.028,-.150),(sg*.022,-.195),(sg*.040,-.235)],'#c8a24a',.010)
c.simpan(AS(Z)+'shield.jpg')
S=Kaku(); SP=scutum(.60,1.04,0.,'lonjong',p=2.1); qp=perisai_siap(S,SP,muka='muka',dalam='kayu_perisai',tepi='topeng_perak',TK=.0090); umbo(S,SP,'topeng_perak',r=.062,h=.052,flens=.034)
Z.ikut=dict(rambut='helm')
Z.selesai(['cawat','sepatu','celana','tunik','leher','rantai','sabuk','pedang','helm','tombak','perisai'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0140,titik=(-.40,-.52,.215),lantai=b_),perisai=qp)
