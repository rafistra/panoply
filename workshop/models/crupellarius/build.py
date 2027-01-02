# Crupellarius tahun 21: gladiator Galia berzirah besi penuh, menurut patung perunggu kecil dari Versigny dan Tacitus
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/roman/kit.py').read(),'roman/kit.py','exec'))
Z=Zirah('crupellarius'); K=Z.K
Z.bahan('besi','besi_tempa','besi_gelap','besi_terang','perunggu','perunggu_terang','linen','linen_cawat','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','kayu_gagang','kayu','kayu_perisai','tali_pegangan','tepi_perisai','kulit','tepi_sepatu','kuningan','tulang_gagang','gelap',wol_celana='wol #6f675c',kain_jaket='linen #cdbf9f',kulit_sepatu='kulit #5c3c26',besi_pelat='besi_tempa #8b9096')
Z.celana('celana','wol_celana',gombrong=.004)
Z.baju('jaket','kain_jaket',hem=-.860,lengan=.46,tebal=.0095,jarak=.002,longgar=.002,kibar=.010,lipat=.006,lengan_prof=[(0,.004),(.24,.004),(.46,.001)])
Z.sepatu_tali('sepatu','kulit_sepatu',tinggi=.075)
Z.bilah_kaki('kaki','besi_pelat',-.800,-1.120,7,sudut=168,lebih=.0060,tali='tali_kulit')
Z.pelindung_kaki('kaki','besi_pelat',y0=-1.150,y1=-1.520,sudut=158,lebih=.0055,relief=lambda a,x:.0030*np.exp(-((x-.345)/.0035)**2)+.0045*np.exp(-(((x-.04)/.04)**2+((a*.065)/.05)**2)),tali='tali_kulit',n_tali=3)
otot_perunggu(Z,'zirah','besi_pelat',y0=-.625,ptera=None,bahu=False,turun=.020,y_leher=-.215,k=0.)
Z.pita_badan('zirah','besi_pelat',-.570,-.590,off=.0010,teb=.0020); Z.pita_badan('zirah','besi_pelat',-.618,-.640,off=.0010,teb=.0020)
Z.bilah_pinggul=None; T_=TabungBadan(np.minimum(Z.B,.2),Z.lo,Z.h,Z.CZ,-.86,-.58,.006,None,None,halus=(3.,4.)); a=np.linspace(0,2*np.pi,97)
for i in range(2): y0=-.632-.062*i; Fk=lambda a,v,o=0.,y0=y0,i=i:(lambda a,v,o:(lambda y:np.stack([(T_.r(a,y)+.004+.0035*i+.012*v+o)*np.sin(a),y,T_.CZ+(T_.r(a,y)+.004+.0035*i+.012*v+o)*np.cos(a)],-1))(y0-.074*v))(*KET(a,v,o)); K.lembar('zirah__besi_pelat',Fk,a,np.linspace(0,1,7),0.,.0014,T_.luar); K.pipa('zirah__besi_pelat',Fk(a[:-1],0*a[:-1]+1,.0007),.0019,True,ns=6)
Z.manica_logam('lengan','besi_pelat',s0=.070,n=11,sisi=0,naik=.0050)
# kerah pelat bertumpuk yang berpusat di leher, turun ke lengan atas
U=np.minimum(np.minimum(Z.B,Z.L),.2); pc=np.array([0,-.100,-.012]); ph=np.linspace(W(4),W(72),35); aa=np.linspace(-np.pi,np.pi,181); PH,AA=np.meshgrid(ph,aa,indexing='ij'); d=np.stack([np.sin(AA)*np.cos(PH),-np.sin(PH),np.cos(AA)*np.cos(PH)],-1); R0=radius(U,Z.lo,Z.h,np.broadcast_to(pc,d.shape).copy(),d,.40); R0=np.where(R0>.395,np.nan,R0); 
idx=N.distance_transform_edt(np.isnan(R0),return_distances=False,return_indices=True); R0=R0[tuple(idx)]; R1=N.gaussian_filter(N.maximum_filter(R0,(3,3)),(1.4,2.2),mode=('nearest','wrap')); gR=RG((ph,aa),np.maximum(R1,R0)+.006,bounds_error=False,fill_value=None)
def batas(i,a): s_=np.abs(np.sin(a))**1.5; return W(8)+(W(30)*s_+W(50)*(1-s_))*i/6.      # di samping turun sepanjang lengan atas
K2=Kaku()
for i in range(6):
    def Fp(a,v,o=0.,i=i): a,v,o=KET(a,v,o); p0,p1=batas(i-.06,a),batas(i+1.10,a); p=p0+(p1-p0)*v; r=gR(np.stack([p,a],-1))+.0050+.0014*(5-i)*0+.0042*v+o; return pc+np.stack([np.sin(a)*np.cos(p)*r,-np.sin(p)*r,np.cos(a)*np.cos(p)*r],-1)
    for s0,s1 in((.006,np.pi-.006),(-np.pi+.006,-.006)): a=np.linspace(s0,s1,57); K2.lembar('zirah__besi_pelat',Fp,a,np.linspace(0,1,6),0.,.0014,lambda Q:Q-(pc+[0,-.10,0])); e=np.linspace(0,1,6); K2.pipa('zirah__besi_pelat',np.concatenate([Fp(a,0*a+1,.0008),Fp(0*e+s1,e[::-1],.0008)[1:]]),.0017,ns=6)
    if i in(1,2,4,5):      # gesper kecil di sambungan depan
        p=Fp(np.array([0.]),np.array([.55]),.0024)[0]; K2.isi('zirah__tali_kulit',[Sj.pita(p+np.array([[x,0,-abs(x)*.05] for x in np.linspace(-.022,.022,5)]),np.repeat([[0,1.,.15]],5,0),.0020,.0075)]); K2.pipa('zirah__perunggu',p+np.array([[x,y,.0026] for x,y in((-.006,-.007),(.006,-.007),(.006,.007),(-.006,.007))]),.0014,True,ns=5)
Z.pasang_lentur(K2,B_={},cerminkan=False)
H=Helm(Z,AX=.1120,AF=.1330,AB=.1270,Yb=.085,Yt=.158,pang=2.3,profil=[(0,1),(.25,.985),(.55,.86),(.78,.62),(.92,.35),(1,.06)]); H.kubah('besi_pelat',gulung=.0030); t=lambda t_:.235+.012*np.cos(t_)**2
q=H.tahap('dinding',40,(0,-.05,0)); Fd=lambda a,v,o=0.:(lambda a,v,o:(lambda p:p+np.stack([np.sin(a),0*a,np.cos(a)],-1)*(o+.002+.004*np.sin(np.pi*v))[...,None]+np.stack([0*a,-t(a)*v+.003,0*a],-1))(H.dasar(a,0*a)))(*KET(a,v,o)); a=np.linspace(0,2*np.pi,145); K.lembar(f'{q}__besi_pelat',Fd,a,np.linspace(0,1,17),0.,.0016,H.luar); K.pipa(f'{q}__besi_pelat',Fd(a[:-1],0*a[:-1]+1,.0008),.0030,True,ns=8)
q=H.tahap('topeng',12,[0,-.02,.17])
for sg in(1,-1):
    for j in range(6):
        for i in range(5): tt=sg*W(17+i*13.5); v=.30+.105*j; p=Fd(tt,v,.0017); n_=u_(Fd(tt,v,.01)-Fd(tt,v,0.)); paku(K,f'{q}__gelap',p[None],n_[None],.0042,.0003); u=u_(np.cross([0,1.,0],n_)); an=np.linspace(0,2*np.pi,15)[:-1]; K.pipa(f'{q}__besi_pelat',p+(.0045*np.cos(an))[:,None]*u+(.0045*np.sin(an))[:,None]*np.cross(n_,u),.0009,True,ns=4)
q=H.tahap('hidung',14,[0,-.02,.19]); v=np.linspace(.03,.93,21); c_=Fd(0*v,v,.0015); K.pipa(f'{q}__besi_pelat',c_+[0,0,-.003],.0095*np.interp(v,[.03,.12,.85,.93],[.5,1,1,.6]),ns=12)
T=Kaku(); gladius_terhunus(T,jenis='pompeii',LB=.45,tulang='kayu_gagang',logam='besi_tempa')
Z.selesai(['celana','jaket','sepatu','kaki','zirah','lengan','helm','pedang'],'helm',kanan=dict(K=T,grup='pedang',nama='pedang',r=.0135,titik=(-.36,-.60,.22)))
