# Provocator sekitar tahun 50: pelindung dada bersisik, helm berelief elang (MANN 5657), perisai lengkung berpetir
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/roman/kit.py').read(),'roman/kit.py','exec'))
Z=Zirah('provocator'); K=Z.K
Z.bahan('besi','besi_tempa','besi_gelap','besi_terang','perunggu','perunggu_terang','linen','linen_cawat','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','kayu_gagang','kayu','kayu_perisai','tali_pegangan','tepi_perisai','kulit','tepi_sepatu','kuningan','tulang_gagang','gelap',kain_bantal='linen #d2c7ad',tali_gelap='kulit #4a3324',muka=dict(jenis='ubin',peta='shield.jpg',kasar=.55),bulu_putih='polos #e6e1d4')
Z.cawat('cawat','linen_cawat',sabuk='kulit_sabuk',logam='perunggu',y=-.590,turun=-.965,w=.044,sisi=.19)
Z.bantalan_kaki('bantalan','kain_bantal',y0=-1.030,y1=-1.505,tebal=.014,gel=.040,tali='tali_gelap',sisi=1)
Z.pelindung_kaki('betis','perunggu_terang',y0=-1.085,y1=-1.500,sudut=108,lebih=.0060,relief=lambda a,x:.0030*np.exp(-((a*.065)/.005)**2)*ss((x-.09)/.03)+.005*np.exp(-(((x-.045)/.035)**2+((a*.065)/.045)**2))+.0015*np.exp(-((x-.014)/.003)**2),tali='tali_gelap',n_tali=3,nu=45,nv=61); Z.satu_kaki(('betis__',),1)
Z.manica_kain('lengan','kain_bantal',n=14,tebal=.0070,sisi=-1,tali='tali_gelap',tangan=False)
[Z.pita_badan('zirah','tali_kulit',y+.009,y-.009,off=.0010,teb=.0024) for y in(-.300,-.345,-.390)]
Z.tali_silang('zirah','tali_kulit',[[.110,-.190,.10],[.105,-.105,0.],[.060,-.190,-.10],[0,-.270,-.13],[-.110,-.350,-.10],[-.150,-.390,0.]],w=.0100); Z.tali_silang('zirah','tali_kulit',[[-.110,-.190,.10],[-.105,-.105,0.],[-.060,-.190,-.10],[0,-.270,-.13],[.110,-.350,-.10],[.150,-.390,0.]],w=.0100)
F0=Z.muka_badan(1); x=np.linspace(-.17,.17,69); y=np.linspace(-.46,-.16,61); X,Y=np.meshgrid(x,y,indexing='ij'); Zm=F0(X,Y,0.)[...,2]; Zm=N.gaussian_filter(N.grey_closing(N.median_filter(Zm,5),(9,9)),2.6); Zm=np.maximum(Zm,N.gaussian_filter(F0(X,Y,0.)[...,2],1.)+.002); G_=RG((x,y),Zm,bounds_error=False,fill_value=None); F=lambda a,b,o=0.:(lambda a,b,o:np.stack([a,b,G_(np.stack([a,b],-1))+.0035+o],-1))(*np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float),np.asarray(o,float)))
gr=[(0,-.243),(.040,-.236),(.070,-.205),(.088,-.186),(.088,-.186),(.118,-.190),(.118,-.190),(.126,-.240),(.146,-.290),(.152,-.330),(.140,-.372),(.105,-.408),(.055,-.430),(0,-.438)]; kn=halus_garis(np.array(gr,float),6); gp=np.vstack([kn,(kn*[-1,1])[::-1][1:-1]]); lembar_garis(K,'zirah__perunggu_terang',F,gp,.0016,lambda Q:0*Q+[0,0,1.],rim='perunggu_terang',rr=.0032,h=.007)
def dl(Q,G=gp):
    Q=np.asarray(Q); A=G; B_=np.roll(G,-1,0); c=(A[None,:,1]>Q[:,None,1])!=(B_[None,:,1]>Q[:,None,1]); x=A[None,:,0]+(Q[:,None,1]-A[None,:,1])*(B_-A)[None,:,0]/np.where(np.abs((B_-A)[:,1])<1e-12,1e-12,(B_-A)[:,1])[None]; return (c&(Q[:,None,0]<x)).sum(1)%2==1
dt=lambda Q:np.min(np.linalg.norm(Q[:,None]-gp[None],axis=2),1)
for j in range(20):
    for i in range(-10,11): c_=np.array([(i+.5*(j%2))*.0165,-.200-.0125*j]); (dl(c_[None])[0] and dt(c_[None])[0]>.011 and np.hypot(c_[0],c_[1]+.402)>.024) and K.pipa('zirah__perunggu_terang',F(c_[0]+.0078*np.cos(np.linspace(np.pi,2*np.pi,7)),c_[1]+.0085*np.sin(np.linspace(np.pi,2*np.pi,7)),.0019),.0012,ns=4)
w_=wajah_bulat(0,-.402,.019,.008); timbul(K,'zirah__perunggu_terang',F,w_,1.,(-.022,.022),(-.424,-.380),45,45,.0016,topeng_=lambda x,y:np.hypot(x,y+.402)>.0218)
[paku(K,'zirah__perunggu',F(np.array([sg*.103]),np.array([-.204]),.0018),[[0,0,1.]],.0050,.0030) for sg in(1,-1)]
H=Helm(Z,AX=.1020,AF=.1200,AB=.1230,Yb=.050,Yt=.184,pang=2.1,profil=PROFIL_BULAT); H.kubah('perunggu_terang',gulung=.0020); H.dahi_penahan('perunggu_terang',f=.045,lebar=.034,sudut=88,naik=.04,nm='dahi')
H.leher_gladiator('perunggu_terang',panjang=.095,t0=88,keluar=.014,nm='tengkuk'); q=H.tahap('tengkuk',28,(0,-.05,-.10))
def tg(u,v,o=0.): u,v,o=KET(u,v,o); t=W(180)+W(80)*u; p=H.dasar(t,0*t); l=.088*np.cos(u*1.25)**.8; d=np.stack([np.sin(t),0*t,np.cos(t)],-1); p=p+d*(.014+l*v)[...,None]; p[...,1]+=-.093-.040*v*np.cos(u*1.2)+o; return p
for o_,s_ in((.0015,1),(0,-1)): S_=tg(np.linspace(-1,1,61)[:,None],np.linspace(0,1,13)[None],o_); m=kisi(S_); K.tambah(f'{q}__perunggu_terang',m if m[1][:,1].sum()*s_>0 else (m[0],-m[1],m[2][:,::-1]))
e=np.linspace(-1,1,61); K.pipa(f'{q}__perunggu_terang',tg(e,0*e+1,.0007),.0026,ns=7)
for u in(-.55,0,.55): K.pipa(f'{q}__perunggu_terang',np.array([tg(u-.10,.25,.002),tg(u+.10,.80,.002)]),.0024,ns=6); K.pipa(f'{q}__perunggu_terang',np.array([tg(u+.10,.25,.002),tg(u-.10,.80,.002)]),.0024,ns=6)
H.muka_helm('perunggu_terang',y1=-.150,sudut=94,jenis='bulat',lubang=[(32,.004,.0390)],dagu=.80,hidung_=.014); kisi_mata(H,'perunggu_terang',32,.004,.0390); kerah_muka(H,'perunggu_terang',.030,.018); ev=np.linspace(-.150,.046,15); K.isi('kabuto_topeng__perunggu_terang',[Sj.pita(H.Fm(0*ev,ev,.0024),np.repeat([[1.,0,0]],15,0),.0026,.0110)])
volut_dahi(H,'perunggu_terang',f=.19,naik=.20,t=70); KV=Kanvas(.24,.11,px=2600); elang_(KV,(0,-.040),.085,v=185); [KV.garis(np.stack([sg*(.012+.075*x),-.010+.045*np.sin(x*2.6)],1),[.016,.020,.016,.006],160) for sg in(1,-1) for x in[np.linspace(0,1,9)]]; [KV.bulat((sg*.100,-.020),.014,175,.018) for sg in(1,-1)]; [KV.poli([(sg*.086,-.045),(sg*.114,-.045),(sg*.108,-.030),(sg*.092,-.030)],150) for sg in(1,-1)]; relief_helm(H,KV,'perunggu_terang',tinggi=.0070,f=.52,n=(130,70)); H.bulu_samping('bulu_putih',tinggi=.24,t=84,f=.46,logam='perunggu_terang',nm='hias',lb=.020)
T=Kaku(); gladius_terhunus(T,jenis='pompeii',LB=.45)
c=Cat(.56,.80,'#802a22',px=900); c.bingkai(.030,.008,'#c8983c'); c.petir((0,0),90,.56,'#c8983c',lebar=.036); [c.sayap((sx*.02,0),'#c8983c',L=.17,arah=sx,atas=1,n=4) for sx in(1,-1)]; [c.daun((sx*.185,sy*.300),.018,'#c8983c',n=6,pj=.022,lb=.013,buka=0) for sx in(1,-1) for sy in(1,-1)]; c.simpan(AS(Z)+'shield.jpg')
S=Kaku(); SP=scutum(.45,.80,.14,'persegi'); qp=perisai_siap(S,SP,muka='muka',dalam='kayu_perisai',genggam=.046); umbo(S,SP,'perunggu_terang',r=.040,h=.036,flens=.014)
Z.selesai(['cawat','bantalan','betis','lengan','zirah','helm','pedang','perisai'],'helm',kanan=dict(K=T,grup='pedang',nama='pedang',r=.0135,titik=(-.36,-.60,.22)),perisai=qp)
