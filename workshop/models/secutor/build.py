# Secutor sekitar tahun 200: helm licin berlubang mata kecil (MANN 5642), perisai besar kuning menurut mosaik Nennig
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/roman/kit.py').read(),'roman/kit.py','exec'))
Z=Zirah('secutor'); K=Z.K
Z.bahan('besi','besi_tempa','besi_gelap','besi_terang','perunggu','perunggu_terang','linen','linen_cawat','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','kayu_gagang','kayu','kayu_perisai','tali_pegangan','tepi_perisai','kulit','tepi_sepatu','kuningan','tulang_gagang','gelap',kain_bantal='linen #d9caa4',kain_cawat='linen #dcc88e',tali_gelap='kulit #4a3324',sabuk_kuning='kulit #a9772f',cokelat_tua='linen #4a2e1e',pita_biru='pita #34465c',kain_biru='linen #8d99a4',muka=dict(jenis='ubin',peta='shield.jpg',kasar=.6))
Z.cawat('cawat','kain_cawat',sabuk='sabuk_kuning',logam=None,y=-.590,turun=-.960,w=.058,sisi=.19); [K.pipa('cawat__tali_gelap',Z.Sb(np.linspace(0,2*np.pi,121)[:-1],v,.0036),.0014,True,ns=5) for v in(-.55,0,.55)]
for a0 in(0,90,180,270): an=W(a0); Z.hias_kain('cawat__kain_cawat','cokelat_tua',lambda P,an=an:.0175-np.hypot(P[:,2]-Z.CZ-.006-.022*np.cos(an),P[:,1]+.720-.022*np.sin(an)),lambda P:np.abs(P[:,0])-.07)
Z.bantalan_kaki('bantalan','kain_bantal',y0=-1.040,y1=-1.540,tebal=.014,gel=.040,tali='tali_gelap',sisi=1)
T_,L=Z.tungkai(-1.175,-1.215,.0006); a=np.linspace(0,2*np.pi,49); K2=Kaku(); K2.lembar('bantalan__pita_biru',lambda a,x:T_(a,x*.022+.004,.0020),a,np.linspace(0,1,4),0.,.0016,lambda Q:(Q-T_(0*Q[...,0],0*Q[...,0]))*[1,0,1]*0+(Q-np.array([J['knee'][0],0,J['knee'][2]]))*[1,0,1]); p=T_(np.array([.9]),np.array([.015]))[0]; [K2.pipa('bantalan__pita_biru',np.array([p,p+[.006,-.016,.004],p+[.004+k*.008,-.045,.004]]),np.array([.0030,.0026,.0022]),ns=5) for k in(0,1)]; [K.tambah(n_,cermin([m])[0]) for n_,m in K2.hasil().items()]
Z.pelindung_kaki('betis','perunggu_terang',y0=-1.170,y1=-1.492,sudut=104,lebih=.0060,relief=lambda a,x:.0035*np.exp(-((a*.065)/.006)**2)+.008*ss((.030-x)/.03),tali='tali_gelap',n_tali=3,nu=45,nv=61); Z.satu_kaki(('betis__',),1)
Z.manica_kain('lengan','kain_biru',n=10,tebal=.0085,sisi=-1,tali='tali_gelap',tangan=False)
H=Helm(Z,AX=.1030,AF=.1220,AB=.1240,Yb=.050,Yt=.182,pang=2.1,profil=PROFIL_BULAT); H.kubah('perunggu_terang',gulung=.0020); H.leher_gladiator('perunggu_terang',panjang=.100,t0=86,keluar=.012,nm='tengkuk')
q=H.tahap('tengkuk',28,(0,-.05,-.10))
def tg(u,v,o=0.): u,v,o=KET(u,v,o); t=W(180)+W(86)*u; p=H.dasar(t,0*t); d=np.stack([np.sin(t),0*t,np.cos(t)],-1); p=p+d*(.012+.050*np.cos(u*1.3)**.6*v)[...,None]; p[...,1]+=-.098-.022*v+o; return p
for o_,s_ in((.0015,1),(0,-1)): S_=tg(np.linspace(-1,1,61)[:,None],np.linspace(0,1,9)[None],o_); m=kisi(S_); K.tambah(f'{q}__perunggu_terang',m if m[1][:,1].sum()*s_>0 else (m[0],-m[1],m[2][:,::-1]))
e=np.linspace(-1,1,61); K.pipa(f'{q}__perunggu_terang',tg(e,0*e+1,.0007),.0026,ns=7)
H.muka_helm('perunggu_terang',y1=-.158,sudut=100,jenis='bulat',lubang=[(25,.002,.0150)],dagu=.74,hidung_=.016,belah=False); kerah_muka(H,'perunggu_terang',.022,.014)
q=H.tahap('topeng',12,[0,-.02,.17])      # dua daun penutup muka menindih bagian depan kubah, lancip di tengah dahi
def daun_(a,b,o=0.): a,b,o=KET(a,b,o); t=W(100)*a; f=(.36*np.clip(1-np.abs(a),0,1)**1.15+.02)*b; return H(t,f,.0030+o)
K.lembar(f'{q}__perunggu_terang',daun_,np.linspace(-1,1,81),np.linspace(0,1,13),0.,.0016,H.luar); e=np.linspace(-1,1,81); K.pipa(f'{q}__perunggu_terang',daun_(e,0*e+1,.0008),.0024,ns=7); K.pipa(f'{q}__perunggu_terang',daun_(e,0*e,.0006),.0024,ns=7)
ev=np.linspace(-.158,.048,17); K.isi(f'{q}__perunggu_terang',[Sj.pita(H.Fm(0*ev,ev,.0028),np.repeat([[1.,0,0]],17,0),.0030,.0110)]); b_=np.linspace(0,1,9); K.isi(f'{q}__perunggu_terang',[Sj.pita(daun_(0*b_,b_,.0022),np.repeat([[1.,0,0]],9,0),.0028,.0110)])
H.jambul_sisir('perunggu_terang',tinggi=.066,tebal=.0042,f0=.34,profil=lambda u:np.clip(np.sin(np.pi*np.clip(u*.94+.03,0,1)),0,1)**.62*(1+.10*np.sin(np.pi*u)))
T=Kaku(); gladius_terhunus(T,jenis='pompeii',LB=.45)
c=Cat(.60,1.00,'#c69a3a',px=900); [c.garis([(x,-.5),(x,.5)],'#a87f2c',.0045) for x in np.linspace(-.25,.25,8)]; c.bingkai(.012,.010,'#33231a'); [c.poli([(sx*.262,sy*.462),(sx*.130,sy*.462),(sx*.130,sy*.430),(sx*.230,sy*.430),(sx*.230,sy*.325),(sx*.262,sy*.325)],'#2a201a') for sx in(1,-1) for sy in(1,-1)]; c.poli([(-.05,-.05),(.05,-.05),(.05,.05),(-.05,.05)],'#7a231e'); c.simpan(AS(Z)+'shield.jpg')
S=Kaku(); SP=scutum(.50,1.00,.19,'persegi'); qp=perisai_siap(S,SP,muka='muka',dalam='kayu_perisai',genggam=.046)
Z.selesai(['cawat','bantalan','betis','lengan','helm','pedang','perisai'],'helm',kanan=dict(K=T,grup='pedang',nama='pedang',r=.0135,titik=(-.36,-.60,.22)),perisai=qp)
