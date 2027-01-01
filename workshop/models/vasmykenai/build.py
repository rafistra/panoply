# Prajurit Vas Prajurit Mykenai sekitar 1150 SM: helm bertanduk, korselet pendek, perisai bertakik, kantong bekal di tombak
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/greek/kit.py').read(),'greek/kit.py','exec'))
Z=Zirah('vasmykenai'); K=Z.K
AS='assets/site/armours/vasmykenai/'
im=kanvas(256,256,'#4a2a20'); r0=np.random.default_rng(3); [bulat(im,((i+.5*(j%2)+.25)/8,(j+.5)/8),.011,'#e2d5b8') for i in range(8) for j in range(8)]; simpan_cat(im,AS+'dots.jpg',aus=.1)
im=kanvas(512,64,'#dccdab'); [garis(im,[(i/8,0),(i/8,1)],'#4a2a20',4) for i in range(9)]; garis(im,[(0,.06),(1,.06)],'#4a2a20',4); garis(im,[(0,.94),(1,.94)],'#4a2a20',4); simpan_cat(im,AS+'band.jpg',aus=.1)
Z.bahan('besi','besi_gelap','perunggu','perunggu_terang','linen','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','gading','tepi_sepatu','bulu_kuda','papan','tali_pegangan','rambut_kepala','emas',coklat='wol_halus #4a2a20',krem='pita #dccdab',rumbai='wol #5a3426',korselet='kulit #40291e',betis_kulit='kulit #4a3022',bintik=dict(jenis='ubin',peta='dots.jpg'),pita_kotak=dict(jenis='ubin',peta='band.jpg'),topi='kulit #3c271d',tanduk_='polos #ddd0ae',jambul_tepi='polos #3a2620',jambul_isi='polos #d8c9a6',kantong_='kulit #5a3d28',muka='kulit #a87b50',tepi_gelap='kulit #4a2f20')
Z.sandal(naik=.060,silang=4)
Z.baju('tunik','coklat',hem=-.845,leher=-.135,lengan=ALL-.010,longgar=.003,lengan_prof=[(0,.004),(.25,.004),(ALL,.002)],kibar=.032,lipat=.012,nl=10,ikat=-.60,tepi='krem',tepi_w=.016,tepi_di=('lengan',))
Z.pita_badan('tunik','bintik',-.815,-.630,off=.0014,teb=.0010,uv=12.,nv=17); F=Z.pita_badan('tunik','pita_kotak',-.843,-.807,off=.0048,teb=.0014,uv=5.)
r1=np.random.default_rng(2)
for i in range(250): u=-1+2*(i+.5)/250; p=F(np.array([u]),np.array([.12]))[0]; n_=u_((p-[0,0,Z.CZ])*[1,0,1]); q=np.linspace(0,1,5)[:,None]; K.pipa('tunik__rumbai',p+[0,-.082,0]*q+n_*(.0005+.003*q)+np.array([r1.normal(0,.0025),0,r1.normal(0,.0025)])*q**1.5,np.array([.0019,.0021,.0021,.0019,.0013]),ns=4)
Z.zirah_dada('zirah','korselet',y0=-.615,y_leher=-.190,y_ketiak=-.360,ruang=.004,teb=.0060,tepi=.0030,kembang=.004); Z.tambah_medan(('zirah__',))
for y in(-.598,-.577): Z.pita_badan('zirah','krem',y-.005,y+.005,off=.0008,teb=.0014)
for sg in(1,-1): Fv=Z.muka_badan(1); y=np.linspace(-.255,-.570,25); K.isi('zirah__krem',[Sj.pita(Fv(0*y+sg*.088,y,0.)+np.c_[0*y,0*y,.0032+N.gaussian_filter1d(Fv(0*y+sg*.088,y,0.)[:,2],2.2,mode='nearest')-Fv(0*y+sg*.088,y,0.)[:,2]],np.repeat([[1.,0,0]],25,0),.0014,.0090)]); [K.pipa('zirah__coklat',Fv(sg*.088+np.linspace(-.009,.009,3),0*np.arange(3)+v,.0052),.0011,ns=4) for v in np.linspace(-.262,-.562,17)]
pembalut(Z,'betis','betis_kulit',-1.165,-1.445,lebih=.0035,tebal=.0036,relief=lambda p,x:.0022*np.exp(-(p/.12)**2),gelang=((.975,'krem',.0060),))
def lutut_(K2):
    T,L=Z.tungkai(-1.040,-1.190,.0030); a=np.linspace(-np.pi,np.pi,49)
    for x in(.012,.030,.048,.118,.136): K2.isi('betis__krem',[Sj.pita(T(a,0*a+x)+u_(T.luar(T(a,0*a+x)))*(.0040 if x>.10 else 0),np.repeat([[0,1.,0]],49,0),.0024,.0064)])
Z.tiap_kaki(lutut_)
H=Helm(Z,AX=.1010,AF=.1230,AB=.1260,Yb=.044,Yt=.186,pang=2.,profil=[(0,1),(.18,.97),(.42,.84),(.64,.63),(.82,.38),(.93,.24),(1,.19)],rim=lambda t:.016*np.exp(-((q_(t)-92)/30)**2)-.006*np.exp(-(q_(t)/30)**2)-.018*np.exp(-((180-q_(t))/35)**2)); H.kubah('topi',gulung=.0020)
H.pinggiran('topi',lebar=lambda t:.006+.030*np.exp(-(q_(t)/26)**2)+.024*np.exp(-((180-q_(t))/30)**2),turun=lambda t,v:(.25+.35*(q_(t)>90))*v)
q=H.tahap('paku',30,[0,.08,.02]); P_=[];N_=[]
for j,f in enumerate((.08,.20,.32,.44,.56,.68)): m=int(30*float(H.r_(f)))+2; a=(np.arange(m)+.5*(j%2))*2*np.pi/m; P_.append(H(a,0*a+f,.0014)); N_.append(H.n(a,0*a+f))
paku(K,f'{q}__perunggu',np.vstack(P_),np.vstack(N_),.0034,.0018)
nk=H.tahap('puncak',10,[0,.16,0]); top=H.pusat(); bubut(K,f'{nk}__topi',np.array([0,.004,.020,.045,.070,.086,.090,.088]),np.array([.0200,.0175,.0120,.0110,.0165,.0245,.0240,.0040]),28,R=np.eye(3),T=top-[0,.006,0])
q=H.tahap('tanduk',9,[0,.10,.10]); e=np.linspace(0,1,19)
for sg in(1,-1): p0=H(W(sg*16),.60,-.002); th=W(20)+e*W(92); d=np.stack([sg*(.16+.10*e),np.sin(th),np.cos(th)],1); c=p0+np.cumsum(u_(d),0)*.150/19; K.pipa(f'{q}__tanduk_',np.vstack([p0,c]),np.interp(np.linspace(0,1,20),[0,.25,1],[.0072,.0062,.0012]),ns=9)
nj=H.tahap('jambul',8,[0,.18,-.02]); e=np.linspace(0,1,23); th=W(70)-e*W(165); c=top+[0,.070,-.002]+np.cumsum(np.stack([0*e,np.sin(th),-np.cos(th)-.30],1),0)*.27/23; c[:,2]=np.minimum(c[:,2],H.CZ-.1255-.012*(c[:,1]<.10)) if False else c[:,2]; w=.016*np.interp(e,[0,.15,.8,1],[.6,1,1,.4]); K.isi(f'{nj}__jambul_isi',[Sj.pita(c,np.repeat([[1.,0,0]],23,0),.0034,.0150)]); [K.pipa(f'{nj}__jambul_tepi',c+np.array([[sg*1.,0,0]])*w[:,None],.0036,ns=6) for sg in(1,-1)]
for sg in(1,-1): p=Cs(range(4),np.array([H(W(88),.05,.003),[.0885,-.055,.030],[.050,-.110,.058],[0,-.124,.066]]))(np.linspace(0,3,24))*[sg,1,1]; K.pipa(H.tahap('tali',45,[0,-.03,.05])+'__tali_kulit',p,.0018,ns=5)
Z.rambut(janggut=True)
T=Kaku(); tombak_lengkap(T,-1.02,.84,.20,.0110,'tombak',besi='perunggu_terang',kayu='kayu_tombak'); ya=np.linspace(-1.10,-.84,12); T.pipa('tombak__kayu_tombak',np.stack([0*ya,ya,0*ya],1),np.interp(ya,[-1.10,-1.02,-.93,-.84],[.0030,.0130,.0160,.0108]),ns=10)
yy=np.linspace(.0,1,15); rr=.072*np.sin(np.pi*np.clip(yy*.93+.04,0,1)**.62)**.9; T.loft('kantong__kantong_',.60-.235*yy,.0,np.maximum(rr*.92,.012),np.maximum(rr*.62,.012),nj=22,cx=0*yy,cz=-.0120-np.maximum(rr*.62,.012)) if False else bubut(T,'kantong__kantong_',-.235*yy[::-1],np.maximum(rr,.010)[::-1],24,R=np.diag([1.,1.,.72]),T=np.array([0,.60,-.0620])); tq=np.linspace(0,2*np.pi,25)[:-1]
for y in(.604,.596,.588): T.pipa('kantong__tali_kulit',np.stack([.0135*np.cos(tq),0*tq+y,.0135*np.sin(tq)],1),.0024,True,ns=5)
T.pipa('kantong__tali_kulit',np.array([[0,.600,-.012],[0,.606,-.040],[0,.598,-.062]]),.0045,ns=6); T.pipa('kantong__tali_kulit',np.stack([.0125*np.cos(tq),0*tq+.592,-.062+.0105*np.sin(tq)],1),.0030,True,ns=5)
def takik(W_=.70,H_=.66,g=.20,bulge=.055):
    def S(u,v): u,v=np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float)); x=u*W_/2; a=np.sqrt(np.clip(1-u**2,.0002,1)); at=a*H_/2; bw=np.minimum(-a*H_/2+g*np.clip(1-(u/.80)**2,0,1)**.75,at-.002); y=bw+(at-bw)*(v+1)/2; return np.stack([x,y,-bulge*((x/(W_/2))**2+(y/(H_/2))**2)],-1)
    return S
S=Kaku(); SP=takik(); dl,bl,HZ=perisai_bentuk(S,SP,tepi='tepi_gelap',rt=.0080,TK=.010); HZ=[0,0,HZ[2]]
th=np.linspace(W(-38),W(218),70); zf=lambda x,y:-.055*((x/.35)**2+(y/.33)**2)
for k in(.90,.80): S.pipa('perisai__tepi_gelap',np.stack([.35*k*np.cos(th),.33*k*np.sin(th),zf(.35*k*np.cos(th),.33*k*np.sin(th))+.0014],1),.0018,ns=5)
t2=np.linspace(W(-36),W(216),58); paku(S,'perisai__tepi_gelap',np.stack([.2975*np.cos(t2),.2805*np.sin(t2),zf(.2975*np.cos(t2),.2805*np.sin(t2))+.0008],1),[[0,0,1.]],.0040,.0014)
Z.ikut=dict(janggut='tunik')
Z.selesai(['sepatu','tunik','zirah','betis','helm','tombak','kantong','perisai'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0110,titik=(-.40,-.52,.225),lantai=-1.10),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=HZ,r=.0098,bawah=-.33))
