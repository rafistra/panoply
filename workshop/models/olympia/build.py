# Hoplites berzirah lengkap sekitar 530 SM dari persembahan Olympia: pelindung lengan, paha, dan pergelangan kaki, perisai Gorgon bersayap tiga
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/greek/kit.py').read(),'greek/kit.py','exec'))
Z=Zirah('olympia'); K=Z.K
Z.bahan('besi','besi_tempa','perunggu','perunggu_terang','linen','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','gading','kulit_perisai','tali_pegangan','tepi_sepatu','bulu_kuda','gagang',wol_tunik='wol_halus #8c2f28',bulu_merah='polos #7a2620',kulit_bot='kulit #7a5230',batu='polos #b98a3a')
Z.sandal(naik=.034,silang=1)
# pelindung paha: satu lembar di muka paha
for sg in(1,-1):
    T_,L_=Z.tungkai(-.800,-1.005,.0068); u=np.linspace(-1,1,35); v=np.linspace(0,1,21); F=lambda p,z,T_=T_,L_=L_:(lambda p,z:T_(W(4)+W(72)*p,L_*(z*(1-.16*(1-p**2)*(z))+.05*p**2*(1-z))))(*np.broadcast_arrays(np.asarray(p,float),np.asarray(z,float))); R_=lambda p,z:.0030*np.exp(-((p-.15)/.20)**2)*np.sin(np.pi*np.clip(z,0,1))+.0026*(np.exp(-((np.abs(p-.1)-.46+.20*z)/.050)**2)); q=Kaku()
    q.lembar('paha__perunggu_terang',lambda p,z,F=F,T_=T_:(lambda p,z:F(p,z)+u_(T_.luar(F(p,z)))*R_(p,z)[...,None])(*np.broadcast_arrays(np.asarray(p,float),np.asarray(z,float))),u,v,0.,.0013,T_.luar); bd=np.concatenate([F(u,0*u),F(0*v+1,v),F(u[::-1],0*u+1),F(0*v-1,1-v)]); q.pipa('paha__perunggu_terang',bd,.0018,True,ns=6)
    for x in(.22,.78): a=np.linspace(W(74),W(290),25); q.isi('paha__tali_kulit',[Sj.pita(T_(a,0*a+L_*x)-u_(T_.luar(T_(a,0*a+L_*x)))*.0042,np.repeat([[0,1.,0]],25,0),.0022,.0060)])
    for n_,m in q.hasil().items(): K.tambah(n_,m if sg>0 else cermin([m])[0])
Z.tambah_medan(('paha__',))      # tunik jatuh di atas pelindung paha
Z.baju('tunik','wol_tunik',hem=-.885,leher=-.135,lengan=.10,longgar=.004,kibar=.040,lipat=.024,ikat=-.60)
K2=Kaku()      # pelindung pergelangan: tumit dan mata kaki, terbuka di depan
for sg in(1,-1):
    T_,L_=Z.tungkai(-1.462,-1.606,.0062); a=np.linspace(W(48),W(312),49); m_=np.exp(-((np.degrees(a)-102)/17)**2)+np.exp(-((np.degrees(a)-258)/17)**2); v=np.linspace(0,1,17)
    F=lambda p,q,T_=T_,L_=L_:T_(p,np.asarray(q)*L_*(1-.10*np.abs(np.cos(np.asarray(p)/1.))**2)); q=Kaku(); q.lembar('kaki__perunggu_terang',lambda p,z,F=F,T_=T_:(lambda p,z:F(p,z)+u_(T_.luar(F(p,z)))*(.0062*(np.exp(-((np.degrees(p)-100)/15)**2)+np.exp(-((np.degrees(p)-260)/15)**2))*np.exp(-((z-.62)/.17)**2))[...,None])(*np.broadcast_arrays(np.asarray(p,float),np.asarray(z,float))),a,v,0.,.0013,T_.luar)
    bd=np.concatenate([F(a,0*a),F(a[-1]+0*v,v),F(a[::-1],0*a+1),F(a[0]+0*v,1-v)]); q.pipa('kaki__perunggu_terang',bd,.0017,True,ns=6); q.pipa('kaki__tali_kulit',T_(np.linspace(W(-50),W(50),13),0*np.arange(13)+L_*.30),.0020,ns=5); q.pipa('kaki__tali_kulit',T_(np.linspace(W(-50),W(50),13),0*np.arange(13)+L_*.14),.0020,ns=5)
    for n_,m in q.hasil().items(): K.tambah(n_,m if sg>0 else cermin([m])[0])
betis_hoplit(Z,y0=-1.050,y1=-1.470,lutut=.042,nu=35,nv=45)
Z.zirah_dada('zirah','perunggu_terang',y0=-.625,y_leher=-.225,y_ketiak=-.395,ruang=.007,teb=.0014,relief=lonceng(1.15),kembang=.034,tepi=.0032,nu=65,nv=55); Z.tambah_medan(('zirah__',))
im=kanvas_abu(384,384); hewan(im,(.5,.5),.85,jenis='singa'); hs=peta_tinggi(im); im=kanvas_abu(384,384); hewan(im,(.5,.5),.85,jenis='anjing',balik=-1); hb=peta_tinggi(im); Fb=Z.muka_badan(-1)
relief_di(K,'zirah__perunggu_terang',Fb,hs,.082,-.345,.080,.080,.0022,n=34); relief_di(K,'zirah__perunggu_terang',Fb,hb,-.082,-.345,.080,.080,.0022,n=34)
# pelindung lengan kanan: piringan Gorgon di bahu, tabung lengan atas, pelindung lengan bawah
Z.gelang_lengan('lengan','perunggu_terang',.055,.232,1,sudut=128.,teb=.0014,naik=.0036,tumpang=1.,cembung=.0020,kembang=.004,nu=33,nv=9)
Z.pelindung_lengan('lengan','perunggu_terang',x0=.030,sudut=118,tali='tali_kulit',tepi=.0016)
im=gorgon(kanvas_abu(512,512),ular=0,s=1.25,lidah=False); hg=peta_tinggi(im,1.8)
n_=u_(np.array([.80,.34,.50])); L_=np.minimum(Z.L,.2); rr=float(radius(L_,Z.lo,Z.h,SH[None],n_[None],.16)[0]); e1=u_(np.cross([0,1.,0],n_)); e2=np.cross(n_,e1); C_=SH+n_*(rr+.0045); K2=Kaku()
Fd_=lambda a,r,o:(lambda a,r,o:C_+(r*np.sin(a))[...,None]*e1+(r*np.cos(a))[...,None]*e2+(o-.024*(r/.070)**2)[...,None]*n_)(*np.broadcast_arrays(np.asarray(a,float),np.asarray(r,float),np.asarray(o,float)))
timbul(K2,'lengan__perunggu_terang',Fd_,lambda a,r:np.where(r<.062,hg(r*np.sin(a)/.062,r*np.cos(a)/.062),0),.0100,(0,2*np.pi),(.0005,.070),72,34); e=np.linspace(0,2*np.pi,49)[:-1]; K2.pipa('lengan__perunggu_terang',Fd_(e,0*e+.070,.0006),.0020,True,ns=6); m=kisi(Fd_(*np.meshgrid(np.linspace(0,2*np.pi,37),np.linspace(.0005,.070,6),indexing='ij'),-.0006)); s_=np.sign((m[1]@n_).sum()); K2.tambah('lengan__perunggu_terang',(m[0],-m[1]*s_,m[2][:,::-1] if s_>0 else m[2])); [K2.bola('lengan__batu',Fd_(np.array([sg*np.arctan2(.215,.115)]),np.array([.062*1.25*.5*2*.244]),.0085)[0],.0038,(1,1,.6),1) for sg in(1,-1)]
Z.tempel_tulang(K2,SH+AF1*.05,sisi=(1,-1)); Z.satu_sisi('lengan',-1)
H=helm_korintus(Z,helai=680,warna2='bulu_merah',tinggi=.055,ekor=.26,tepi='titik',celah=5.5,hidung=.066,mata=(.022,.048),sudut_mata=43.,pipi=.172)
KP=Kaku(); g=sarung_xiphos(KP,LB=.50,gagang='gagang'); Z.telamon(KP,g)
S=Kaku(); dl,bl,HZ=aspis(S,R=.44,bibir=.050,muka='perunggu',bibir_b='perunggu',porpax='perunggu_terang'); R1=.39; zf=lambda r:-.100*np.clip(np.asarray(r)/R1,0,1)**3.2
im=kanvas_abu(1024,1024); gorgon(im,s=.36,ular=16); hg=peta_tinggi(im,1.2); cakram_timbul(S,'perisai__perunggu_terang',.385,zf,hg,.0200,nr=46,na=130,topeng_=lambda x,y:hg(x,y)<.02) if False else None
Fp=lambda a,r,o:np.stack([r*np.sin(a),r*np.cos(a),zf(r)+o],-1); hq=peta_tinggi(gorgon(kanvas_abu(640,640),ular=16),1.6); timbul(S,'perisai__perunggu_terang',Fp,lambda a,r:hq(r*np.sin(a)/.155,r*np.cos(a)/.155),.0200,(0,2*np.pi),(.0005,.152),110,42); e=np.linspace(0,2*np.pi,73)[:-1]; S.pipa('perisai__perunggu_terang',Fp(e,0*e+.155,.0012),.0030,True,ns=6)
im=kanvas_abu(1024,1024)      # tiga sayap berputar searah
for k in range(3):
    o=lukis(im,rot=120*k); P_=lambda q,w:(lambda a,r:(r*np.cos(a),r*np.sin(a)))(W(20+95*q),.44+.46*q**.8*0+.0+w)
    lu_=[((.42+.50*q**.55)*np.cos(W(-8+66*q)),(.42+.50*q**.55)*np.sin(W(-8+66*q))) for q in np.linspace(0,1,24)]; dl_=[((.42+.40*q)*np.cos(W(30+58*q)),(.42+.40*q)*np.sin(W(30+58*q))) for q in np.linspace(0,1,24)]; o.poli(lu_+dl_[::-1],150)
    for j in range(8): q=np.linspace(.10+.0*j,1,16); f_=(j+.5)/8; o.garis([((1-f_)*(.42+.50*t**.55)*np.cos(W(-8+66*t))+f_*(.42+.40*t)*np.cos(W(30+58*t)),(1-f_)*(.42+.50*t**.55)*np.sin(W(-8+66*t))+f_*(.42+.40*t)*np.sin(W(30+58*t))) for t in q],.014,235)
    o.garis([((.43+.02*np.sin(t*6))*np.cos(W(-12+46*t)),(.43+.02*np.sin(t*6))*np.sin(W(-12+46*t))) for t in np.linspace(0,1,12)],.030,240)
hw=peta_tinggi(im,1.0); timbul(S,'perisai__perunggu_terang',Fp,lambda a,r:hw(r*np.sin(a)/.385,r*np.cos(a)/.385),.0050,(0,2*np.pi),(.158,.384),160,36,topeng_=lambda a,r:hw(r*np.sin(a)/.385,r*np.cos(a)/.385)<.05)
S.lembar('perisai__perunggu_terang',lambda u,v:(lambda u,v:np.stack([.034*u,.36*v,zf(np.hypot(.034*u,.36*v))-.011-.0012],-1))(*np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float))),np.linspace(-1,1,3),np.linspace(-1,1,33),0.,.0010,lambda Q:0*Q-[0,0,1.])
for y in np.linspace(-.33,.33,11): S.pipa('perisai__perunggu_terang',np.array([[x,y,float(zf(np.hypot(x,y)))-.0140] for x in np.linspace(-.033,.033,5)]),.0016,ns=5)
T=Kaku(); b=dory(T,L_atas=1.12,bawah=-1.10,mata=.28,r=.0125)
Z.selesai(['sepatu','tunik','kaki','betis','paha','zirah','lengan','helm','pedang','tombak','perisai'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0125,titik=(-.40,-.52,.225),lantai=b),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=HZ,r=.0082,hadap=65))
