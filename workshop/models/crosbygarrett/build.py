# Penunggang latihan kavaleri sekitar tahun 200: helm Crosby Garrett bertopeng dengan griffin, tunik dua warna, lembing kayu
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/roman/kit.py').read(),'roman/kit.py','exec'))
Z=Zirah('crosbygarrett'); K=Z.K
Z.bahan('besi','besi_tempa','besi_gelap','besi_terang','perunggu','perunggu_terang','linen','linen_cawat','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','kayu_gagang','kayu','kayu_perisai','tali_pegangan','tepi_perisai','kulit','tepi_sepatu','kuningan','tulang_gagang','gelap',topeng_timah=dict(BAHAN['perunggu_timah']),wol_celana='wol_halus #2f3e5c',merah_nyala='wol_halus #b3352a',ungu='wol_halus #5e2f5a',pita_kuning='pita #d8ae45',kulit_sepatu='kulit #5c3c26',perunggu_kuning='perunggu_terang #cda04c',perunggu_kelabu='perunggu #8d8468',muka=dict(jenis='ubin',peta='shield.jpg',kasar=.6))
Z.sepatu_tali('sepatu','kulit_sepatu',tinggi=.085)
Z.celana('celana','wol_celana',gombrong=.0)
Z.tunika('tunik','merah_nyala',hem=-1.020,lengan=.50,lengan_prof=[(0,.005),(.20,.008),(.38,.006),(.50,.003)],kibar=.022,lipat=.012,tepi='pita_kuning',tepi_w=.018,tepi_di=('hem','lengan','leher'))
Z.hias_kain('tunik__merah_nyala','ungu',lambda Pq:-Pq[:,0],o=.0007)
Z.sabuk('sabuk','kulit_sabuk',y=-.600,w=.0175,logam='perunggu_terang',ujung=.12)
b='perunggu_kuning'; H=HelmFrigia(Z,yp=.150,kap=7.2,AX=.1060,AF=.1230,AB=.1290,Yb=.058,Yt=.292,pang=2.1,profil=[(0,1),(.14,1.0),(.30,.93),(.46,.80),(.62,.62),(.78,.45),(.90,.31),(.97,.17),(1,.03)],rim=lambda t:-.062*ss((q_(t)-92)/30)); H.kubah(b,gulung=.0016)
M=topeng_wajah(H,'topeng_timah',y0=-.136,y1=.064,sudut=92,k=1.05,alis=1.3,iris=True,engsel='besi'); ikal_bingkai(H,b,kolom=(58,69.5,81),n=10,r=.0078,tebal=.0027,dahi=True,dahi_y=(.045,.058),t_dahi=54)
q=H.tahap('hias',17,(0,.02,.12))
for t0,f0 in((180,.46),(140,.24),(-140,.24),(105,.40),(-105,.40)):      # roset berkelopak dengan titik di ujungnya
    c=H(W(t0),f0,.0006); n_=H.n(W(t0),f0); u=u_(np.cross([0,1.,0],n_)); v=np.cross(n_,u); K.bola(f'{q}__{b}',c+n_*.001,.0055,(1,1,.9),2)
    for k in range(6): a=k*np.pi/3; d=u*np.cos(a)+v*np.sin(a); K.pipa(f'{q}__{b}',np.array([c+d*.004+n_*.001,c+d*.010+n_*.0018,c+d*.0165+n_*.0006]),np.array([.0016,.0042,.0012]),ns=6); [K.bola(f'{q}__{b}',c+d*.0200+(-u*np.sin(a)+v*np.cos(a))*x+n_*.0006,.0016,(1,1,1),1) for x in(-.0042,0,.0042)]
t=np.linspace(W(96),W(264),61); H.garis_kubah(b,t,0*t+.030,.0032,nm='hias'); H.garis_kubah(b,t,0*t+.075,.0020,nm='hias'); [K.bola(f'{q}__{b}',H(W(sg*96),.030,.003),.0062,(1,1,1),2) for sg in(1,-1)]; [K.pipa(f'{q}__{b}',np.array([H(W(x+d),.038,.0008),H(W(x+d),.066,.0008)]),.0010,ns=4) for x in np.linspace(102,258,20) for d in(-1,1)]
tt=np.linspace(98,262,22)      # satu baris ikal rambut di bawah tepi belakang
for i,x in enumerate(tt): p=H.dasar(W(x),0.)+[0,-.010,0]; n_=u_(np.array([np.sin(W(x)),0,np.cos(W(x))])); u=u_(np.cross([0,1.,0],n_)); e=np.linspace(0,1,20); a=e*3.6*np.pi; rr=.0078*(1-.85*e); K.pipa(f'kabuto_tengkuk__{b}',p+(rr*np.cos(a))[:,None]*u+(rr*np.sin(a))[:,None]*np.array([0,1.,0])+(.0015+.004*e)[:,None]*n_,.0025,ns=6)
q2=H.tahap('tengkuk',28,(0,-.05,-.10)); Ft=lambda u,v,o=0.:(lambda u,v,o:(lambda t:H.dasar(t,0*t)+np.stack([np.sin(t)*(.004+.034*v*np.cos(u*1.35)**.5+o*0),-.022-.014*v+o,np.cos(t)*(.004+.034*v*np.cos(u*1.35)**.5)],-1))(W(180)+W(80)*u))(*KET(u,v,o))
for o_,s_ in((.0015,1),(0,-1)): S_=Ft(np.linspace(-1,1,61)[:,None],np.linspace(0,1,9)[None],o_); m=kisi(S_); K.tambah(f'{q2}__{b}',m if m[1][:,1].sum()*s_>0 else (m[0],-m[1],m[2][:,::-1]))
e=np.linspace(-1,1,61); K.pipa(f'{q2}__{b}',Ft(e,0*e+1,.0007),.0024,ns=7); dd=lambda t,v:H.dasar(t,0*t)+np.stack([np.sin(t)*.004,-.022*v,np.cos(t)*.004],-1); K.lembar(f'{q2}__{b}',lambda a,v:dd(*KET(W(180)+W(82)*a,v)),np.linspace(-1,1,61),np.linspace(0,1,5),0.,.0014,H.luar)
[K.pipa(f'{q2}__{b}',np.array([Ft(u-.02,.25,.0018),Ft(u+.02,.80,.0018)]),.0013,ns=4) for u in np.linspace(-.9,.9,24)]
H.tahap('puncak',8,[0,.22,0]); c=H(0.,.999,0.)*.5+H(np.pi,.999,0.)*.5; th=c+np.array([0,.0,0]); bubut(K,'kabuto_puncak__perunggu_kelabu',np.array([-.006,-.005,.001,.002]),np.array([.002,.021,.021,.0005]),24,T=th+[0,.004,-.004]); griffin_duduk(K,'kabuto_puncak__perunggu_kelabu',th+[0,.005,-.006],sk=1.0)
for sg in(1,-1):      # empat pita kuning dari cincin belakang
    for k in(0,1): p=H(W(180+sg*(5+9*k)),.050,.006); e=np.linspace(0,1,24); Pq=np.stack([p[0]+sg*(.012+.018*k)*e+.004*np.sin(e*6+k),p[1]-.33*e,p[2]-.030*np.sin(e*1.3)-.018*np.sin(e*5+k*1.5)*e-.012],1); K.isi(f'{q}__pita_kuning',[Sj.pita(Pq,np.repeat([[1.,0,0]],24,0),.0014,.0095)])
K.pipa(f'{q}__{b}',H(W(180),.050,.007)+np.stack([.008*np.cos(t2:=np.linspace(0,2*np.pi,17)[:-1]),.008*np.sin(t2),0*t2],1),.0014,True,ns=5)
Z.rambut(janggut=False,nm='rambut',tebal=.0045,garis=((0,.064),(.55,.060),(.95,.045),(1.25,.030),(1.50,.030),(1.75,.000),(2.10,-.060),(3.15,-.070)))
def lembing(T,nm,x=0.,z=0.,y0=-.62,L=1.40): q=Kaku(); bubut(q,f'{nm}__kayu_tombak',np.r_[y0,y0+.002,np.linspace(y0+.02,y0+L-.02,16),y0+L-.004,y0+L],np.r_[.0006,.006,np.interp(np.linspace(0,1,16),[0,.5,1],[.0085,.0092,.0088]),.0060,.0006],12); [T.tambah(n_,(np.asarray(m[0])+[x,0,z],)+tuple(m[1:])) for n_,m in q.hasil().items()]
T=Kaku(); lembing(T,'tombak')
c=Cat(.58,1.00,'#6f9cc0',px=900); bt=lambda v:np.clip(1-np.abs(v)**2.,0,1)**.5; c.bingkai(.018,.030,'#d8ae45',bt); [c.bintang((0,y),.050,'#ece6d6',n=8) for y in(.315,-.315)]
me='#a8322a'; c.poli([(-.11,.035),(-.04,.050),(.05,.055),(.10,.075),(.125,.130),(.160,.128),(.175,.108),(.150,.095),(.135,.045),(.115,.005),(.110,-.03),(-.10,-.030),(-.135,.0)],me); [c.poli([(x,0),(x+.030,0),(x+.026+d,-.085),(x+.040+d,-.105),(x+.010+d,-.105)],me) for x,d in((-.125,-.012),(-.085,.014),(.070,-.004),(.100,.050))]; [c.poli([(-.03+.022*i,.050),(-.005+.022*i,.052),(-.070+.030*i,.190-.016*i),(-.085+.028*i,.175-.016*i)],me) for i in range(5)]; a=np.linspace(0,1,12); c.garis([(-.13-.05*np.sin(x*3),.01+.10*x) for x in a],me,.010); c.poli([(.128,.130),(.136,.158),(.146,.131)],me)
c.simpan(AS(Z)+'shield.jpg')
S=Kaku(); SP=scutum(.58,1.00,0.,'lonjong',p=2.); qp=perisai_siap(S,SP,muka='muka',dalam='kayu_perisai',TK=.0060); umbo(S,SP,'kulit',r=.052,h=.046,flens=.018)
for i in range(3): lembing(S,'lembing',x=-.030+.026*i,z=float(zmuka(SP)(0.,0.))-.060,y0=-.60-.03*i)
Z.ikut=dict(rambut='helm')
Z.selesai(['sepatu','celana','tunik','sabuk','helm','tombak','lembing','perisai'],'helm',kanan=dict(K=T,grup='tombak',nama='lembing',r=.0092,titik=(-.36,-.56,.22),poros=(-.05,.95,.30)),perisai=qp)
