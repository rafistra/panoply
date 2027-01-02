# Tentara Herculaneum tahun 79: dua sabuk berpelat perak, juntai, pedang Pompeii, belati, tas perkakas
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/roman/kit.py').read(),'roman/kit.py','exec'))
Z=Zirah('herculaneum'); K=Z.K
Z.bahan('besi','besi_tempa','besi_gelap','besi_terang','perunggu','perunggu_terang','linen','linen_cawat','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','kayu_gagang','kayu','kayu_perisai','tali_pegangan','tepi_perisai','kulit','tepi_sepatu','kuningan','tulang_gagang','gelap','perak','rambut_kepala','emas_sepuh',wol_tunik='wol_halus #a5503f',perak_kusam='perak #b4b0a6',gading_gelap='tulang_gagang #b99f72',gading_muda='tulang_gagang #d9c9a0',kulit_tas='kulit #7b5636',kantong_kulit='kulit #6a4629')
Z.caligae(naik=.085,silang=6)
Z.tunika(hem=-1.060,lengan=.24,ikat=-.600)
def sabuk_perak(nm,y,miring_,n=20,w=.0190):      # kulit tertutup pelat persegi dan bundar berengsel
    T_=TabungBadan(np.minimum(Z.B,.2),Z.lo,Z.h,Z.CZ,y-.20,y+.16,.0,None,None); ya=lambda a:y+miring_*np.sin(a)
    def G(a,v,o=0.): a,v,o=KET(a,v,o); Y=ya(a)+v; r=T_.r(a,Y)+.0030+o; return np.stack([r*np.sin(a),Y,T_.CZ+r*np.cos(a)],-1)
    a=np.linspace(-np.pi,np.pi,145); K.lembar(f'{nm}__kulit_sabuk',G,a,np.linspace(-w,w,5),-.0016,.0016,lambda Q:Q-np.array([0,1,0])*Q-np.array([0,0,Z.CZ])); ak=np.linspace(-np.pi,np.pi,1441); P=G(ak,0*ak); sj=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]); L=sj[-1]
    for i in range(n):
        a0=float(np.interp(L*(i+.5)/n,sj,ak)); hw=L/n*.44; c=G(a0,0.,.0018); q=G(a0+.02,0.,.0018)-G(a0-.02,0.,.0018); u=u_(q); n_=u_(np.cross(u,[0,1.,0])); n_=n_ if n_@(c-[0,c[1],T_.CZ])>0 else -n_; v=u_(np.cross(n_,u)); v=v if v[1]>0 else -v; ke=lambda Q,c=c,u=u,v=v,n_=n_:c+np.asarray(Q)[...,0:1]*u+np.asarray(Q)[...,1:2]*v+np.asarray(Q)[...,2:3]*n_; R=np.stack([u,n_,np.cross(u,n_)],1); pr=f'{nm}__perak_kusam'
        if i%3==1:
            bubut(K,pr,[-.001,-.0008,.0014,.0026,.0014,.0026,.0014,.0026,.0016],np.array([.0002,1,1.02,.93,.82,.70,.58,.45,.0002])*.0225,32,R=R,T=c); K.bola(f'{nm}__emas_sepuh',c+n_*.0026,.0040,(1,1,1),2)
        else:
            s_=min(hw,.0200); _keping_ms(K,pr,bulatkan(s_*2,.0390,.002,2),-.0006,.0014,ke,.0005); K.pipa(pr,ke(np.hstack([bulatkan(s_*1.88,.0365,.002,2),0*bulatkan(s_*1.88,.0365,.002,2)[:,:1]+.0016])),.0011,True,ns=5); [K.pipa(pr,ke(np.stack([r*np.cos(t),r*np.sin(t),0*t+.0016],1)),.0010,True,ns=5) for r in(.0125,.0085,.0045) for t in[np.linspace(0,2*np.pi,25)[:-1]]]; K.bola(pr,c+n_*.0018,.0026,(1,1,1),1); [K.bola(pr,ke(np.array([sx*s_*.78,sy*.0155,.0016])),.0019,(1,1,1),1) for sx in(1,-1) for sy in(1,-1)]
            for sx in(1,-1): K.pipa(pr,ke(np.array([[sx*(s_+.0016),y_,.0012] for y_ in(-.0205,.0205)])),.0019,ns=7); [K.bola(pr,ke(np.array([sx*(s_+.0016),sy*.0215,.0012])),.0030,(1,1,1),1) for sy in(1,-1)]
    return G
Z.tambah_medan(('tunik__',)) if False else None
_K0=Z.K; Z.K=Kaku(); Z.sabuk('x','kulit_sabuk',y=-.590,w=.0190,ujung=0); Z.K=_K0; G1=sabuk_perak('sabuk',-.590,0.); B0=Z.B; Z.sabuk_teb=.0034; G2=sabuk_perak('sabuk',-.640,.030)
for i in range(5):      # lima juntai dengan lempeng bundar lebar
    x0=(i-2)*.0560; t0=np.degrees(np.arcsin(x0/.15)); Z.celemek('celemek','kulit_sabuk',y0=-.660,y1=-.810,t0=t0,lebar=lambda v:.0095+0*v,tebal=.0026,ruang=.011,lipat=0.,nu=7,nv=15,medan=False)
    m=K.hasil()['celemek__kulit_sabuk'] if 'celemek__kulit_sabuk' in K.hasil() else None; U=np.asarray(m[0])[-2*7*15:]; 
    for j,yy in enumerate((-.690,-.730,-.770)):
        k=U[np.abs(U[:,1]-yy)<.009]; c=np.array([k[:,0].mean(),yy,k[:,2].max()+.0006]); pr='celemek__perak_kusam'; ke=lambda Q,c=c:np.asarray(Q)+c; _keping_ms(K,pr,bulatkan(.0200,.0340,.0015,2),-.0010,.0010,ke,.0004); [K.pipa(pr,c+np.stack([r*np.cos(a),r*np.sin(a),0*a+.0012],1),.0009,True,ns=5) for r in(.0075,.0040) for a in[np.linspace(0,2*np.pi,21)[:-1]]]
    k=U[U[:,1]<-.80]; c=np.array([k[:,0].mean(),-.846-.004*(i%2),k[:,2].max()+.0010+.0035*(i%2)]); R=np.array([[1.,0,0],[0,0,1.],[0,1.,0]]); R=np.stack([[1.,0,0],[0,0,1.],np.cross([1.,0,0],[0,0,1.])],1); bubut(K,'celemek__perak_kusam',[-.0012,-.0010,.0014,.0024,.0010,.0018,.0010,.0016],np.array([.0002,1,1.01,.93,.86,.50,.42,.0002])*.0310,36,R=R,T=c); K.pipa('celemek__perak_kusam',np.array([c+[-.010,.030,0],c+[.010,.030,0]]),.0024,ns=7); K.pipa('celemek__perak_kusam',c+np.array([[0,-.030,.0006],[0,-.040,.0010],[.004,-.043,.0016],[.006,-.039,.0020]]),.0013,ns=5)
KP=Kaku(); g=gladius(KP,'pompeii',sarung='perak_kusam',logam='perak',kayu='gading_gelap',tulang='gading_gelap'); Z.gantung(KP,g,sisi=-1,pit=(72,80),yaw=(-10,-2),zz=(-.02,.02,.05),tali='kulit_sabuk')
KD=Kaku(); g=sarung_pedang(KD,.285,[(0,.0270),(.25,.0300),(.55,.0265),(.85,.0120),(1,.0030)],kulit='kulit_sarung',logam='perak_kusam',gelang=(.05,),ujung=.022,nm='belati',gelang_h=.007); KD.pipa('belati__gading_muda',np.array([[x,-.004,0] for x in(-.044,-.036,0,.036,.044)]),np.array([.004,.0095,.0120,.0095,.004]),ns=12); KD.pipa('belati__gading_muda',np.array([[x,-.112,0] for x in(-.037,-.030,0,.030,.037)]),np.array([.004,.0090,.0115,.0090,.004]),ns=12); KD.pipa('belati__gading_muda',np.array([[0,-.010,0],[0,-.035,0],[0,-.058,0],[0,-.082,0],[0,-.108,0]]),np.array([.0100,.0092,.0118,.0092,.0100]),ns=12); KD.pipa('belati__perunggu',np.array([[.028+.008*np.cos(a),.050+.008*np.sin(a),0] for a in np.linspace(0,2*np.pi,15)[:-1]]),.0016,True,ns=5); Z.gantung(KD,g,sisi=1,pit=(70,78),yaw=(-6,2),zz=(-.01,.03,.06),tali='kulit_sabuk')
U=np.minimum(Z.B,.2); W_,H_,D_=.30,.25,.075; A=Kaku()      # tas perkakas di punggung
def kan(u,v,sd): x=u*W_/2; y=v*H_/2; b=(1-np.abs(u)**5)*(1-np.abs(v)**5); return np.stack([x*(1-.03*v),y-.006*np.cos(u*3),sd*D_/2*np.clip(b,0,1)**.35+.004*np.sin(u*6+v*4)*b],-1)
for sd in(1,-1): A.lembar('kantong__kulit_tas',lambda a,b,sd=sd:kan(*KET(a,b),sd),np.linspace(-1,1,33),np.linspace(-1,1,29),-.0020,.0020,lambda Q:0*Q+[0,0,1.*sd])
def tutup(a,b): a,b=KET(a,b); x=a*W_/2*1.01; s_=b; y=np.where(s_<.35,H_/2+.004,H_/2+.004-(s_-.35)/.65*.125-.010*np.cos(a*2)*(s_>.35)); z=np.where(s_<.35,D_/2*(-1+2*s_/.35)*.9,D_/2+.007); return np.stack([x,y,-z],-1)
A.lembar('kantong__kulit_tas',tutup,np.linspace(-1,1,25),np.linspace(0,1,25),-.0015,.0016,lambda Q:0*Q+[0,.3,-1.]); [A.pipa('kantong__besi_tempa',np.array([[x,.05,z],[x*1.03,H_/2+h,z]]),np.array([.0060,.0070]),ns=9) for x,z,h in((-.070,.010,.060),(-.050,-.008,.050))]; A.pipa('kantong__kayu_gagang',np.array([[.060,.04,0],[.066,H_/2+.085,0]]),.0115,ns=12)
for x in(-.06,.06): A.pipa('kantong__perunggu',np.array([[x-.012,-.015,-D_/2-.004],[x+.012,-.015,-D_/2-.004],[x+.012,-.036,-D_/2-.004],[x-.012,-.036,-D_/2-.004]]),.0022,True,ns=6)
Q=np.concatenate([titik_permukaan(m[0],m[2],.010) for m in A.hasil().values()]); Rr=sumbu([1.,0,0],-4.)
for z in np.arange(-.08,-.40,-.003):
    Tt=np.array([.010,-.400,z]); 
    if sampel(U,Z.lo,Z.h,Q@Rr.T+Tt).min()>.006: break
for n,m in A.hasil().items(): K.tambah(n,putar(m,Rr,Tt))
Z.tali_penuh('kantong','kulit_tas',[-.100,-.18,-.01],*[Z.Sb(a,0.,.0) for a in(W(95),W(110))],w=.0160) if False else Z.tali_penuh('kantong','kulit_tas',[-.100,-.180,-.015],*[np.asarray(Z.Sb(a,4.0,.0)).reshape(3) for a in(W(93),W(102))],w=.0160)
p=np.asarray(Z.Sb(W(62),0.,.016)).reshape(3); K.bola('kantong__kantong_kulit',p+[.014,-.060,.010],.030,(1,1.15,.75),3); K.pipa('kantong__kantong_kulit',p+np.array([[.010,-.012,.006],[.013,-.024,.009],[.013,-.034,.010]]),np.array([.013,.007,.014]),ns=12); K.pipa('kantong__tali_kulit',p+np.array([[.013+.0085*np.cos(a),-.026,.009+.0085*np.sin(a)] for a in np.linspace(0,2*np.pi,13)[:-1]]),.0018,True,ns=5); K.pipa('kantong__tali_kulit',p+np.array([[.004,.010,-.004],[.009,-.002,.004],[.012,-.022,.009]]),.0024,ns=5)
Z.rambut(janggut=False,nm='rambut',tebal=.0065)
Z.ikut=dict(rambut='tunik')
Z.selesai(['tunik','sepatu','sabuk','celemek','belati','pedang','kantong'],'kantong')
