# Mars dari Todi: zirah lamelar dengan lidah bahu, helm Attika dari makam San Raffaele, tombak di tangan kiri, mangkuk persembahan di tangan kanan
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/roman/kit.py').read(),'roman/kit.py','exec'))
Z=Zirah('todi'); K=Z.K
Z.bahan('besi','besi_tempa','besi_gelap','besi_terang','perunggu','perunggu_terang','linen','linen_cawat','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','kayu_gagang','kayu','kayu_perisai','tali_pegangan','tepi_perisai','kulit','tepi_sepatu','kuningan','tulang_gagang','gelap','perak',wol_tunik='wol_halus #9a3c2e',kulit_zirah='kulit #7b5434',lidah='kulit #ded0b0',garis_merah='pita #8f2d24',tali_merah='polos #7d2a20',lamel='perunggu_terang #b08c4e')
Z.tunika(hem=-.925,lengan=.13,lipat=.024,nl=14) if False else Z.tunika(hem=-.925,lengan=.13)
Z.pteruges('zirah','lidah',y0=-.590,panjang=.125,n=16,lapis=2,kembang=.010,tepi='garis_merah'); b='lamel'
Z.zirah_dada('zirah','kulit_zirah',y0=-.612,y_leher=-.215,y_ketiak=-.385,ruang=.006,teb=.0040,tepi=.0026,jns_tepi='tali_merah',kembang=.006); Z.tambah_medan(('zirah__',))
def lamel(F,us,y0,y1,dw,lu=None,o=.0006):      # sederet lempeng tegak sempit; F(u,y,o)
    for u in us:
        g_=np.array([-1,-.86,0,.86,1])*dw; v=np.array([y0,y0+(y1-y0)*.12,y1-(y1-y0)*.12,y1]); U,V=np.meshgrid(u+g_,v,indexing='ij'); O=o+np.array([0,.0013,.0022,.0013,0])[:,None]*np.array([.25,1,1,.25]); m=kisi(F(U,V,O)); n_=F(np.array([u]),np.array([(y0+y1)/2]),.01)[0]-F(np.array([u]),np.array([(y0+y1)/2]),0.)[0]; K.tambah('zirah__lamel',m[:3] if (m[1]@n_).sum()>0 else (m[0],-m[1],m[2][:,::-1]))
F=Z.keliling_badan(-.640,-.330); n=78; h=.0430; ys=[-.606+h*i for i in range(6)]; a=np.linspace(-np.pi,np.pi,181)[:-1]
for y in ys: lamel(F,[2*np.pi*(i+.5)/n for i in range(n)],y+.0045,y+h-.0045,np.pi/n*.92) if y+h<-.355 else None
for y in ys: y<-.36 and K.pipa('zirah__tali_merah',F(a,0*a+y,.0016),.0030,True,ns=6)
def muka_rata(Z,s_,w,y0,y1):      # permukaan dada atau punggung yang dihaluskan, supaya lempeng berbaris rapi
    F0=Z.muka_badan(s_); xs=np.linspace(-w,w,33); ys=np.linspace(y0,y1,33); X,Y=np.meshgrid(xs,ys,indexing='ij'); q=F0(X,Y,0.)[...,2]*s_; q=N.maximum_filter(N.median_filter(q,5,mode='nearest'),3,mode='nearest'); q=N.gaussian_filter(q,2.2,mode='nearest')+.0006
    def F(x,y,o=0.): x,y,o=np.broadcast_arrays(np.asarray(x,float),np.asarray(y,float),np.asarray(o,float)); i=np.stack([(x+w)/(2*w)*32,(y-y0)/(y1-y0)*32]); return np.stack([x,y,s_*(N.map_coordinates(q,i.reshape(2,-1),order=1,mode='nearest').reshape(x.shape)+o)],-1)
    return F
for s_ in(1,-1):      # bidang dada dan punggung di antara lidah bahu
    w=.060 if s_>0 else .105; top=-.232 if s_>0 else -.215; Fm=muka_rata(Z,s_,w+.012,-.365,top+.01); yy=np.linspace(-.352,top,4)
    for y0,y1 in zip(yy[:-1],yy[1:]): k=int(2*w/.0125); lamel(Fm,[-w+2*w*(i+.5)/k for i in range(k)],y0+.0040,y1-.0040,w/k*.92); x=np.linspace(-w,w,25); K.pipa('zirah__tali_merah',Fm(x,0*x+y1,.0014),.0026,ns=6)
def hias(s,HB):      # lima ban lamel di tiap lidah bahu, ujungnya kulit polos dengan satu kancing
    for sg,G in HB.items():
        for e0 in np.linspace(.16,.80,5): lamel(lambda u,e,o:G(u,e,.0042+o),[-.80+.16*(i+.5)*1. for i in range(10)],e0+.010,e0+.118,.072); u=np.linspace(-.92,.92,13); K.pipa('zirah__tali_merah',G(u,0*u+e0,.0050),.0022,ns=6)
        u=np.linspace(-.92,.92,13); K.pipa('zirah__tali_merah',G(u,0*u+.935,.0050),.0022,ns=6); p=G(0.,.070,.0046); paku(K,'zirah__perunggu_terang',p[None],(G(0.,.070,.02)-p)[None],.0085,.0050)
Z.epomis('zirah','kulit_zirah',x=.088,lebar=.052,tepi='tali_merah',ikat='tali_kulit',pusat=(0.,-.415),hias=hias,teb=.0042)
Fp=Z.keliling_badan(-.560,-.400)
for y in(-.545,-.500): [paku(K,'zirah__perunggu_terang',Fp(np.array([1.62+d]),np.array([y]),.0030),[[1.,0,0]],.0070,.0044) for d in(-.06,.06)]
zb=float(Z.muka_badan(-1)(np.array([0.]),np.array([-.222]),.002)[0,2]); x=np.linspace(-1,1,21); G=lambda u,v,o=0.:(lambda u,v,o:np.stack([.058*u,-.222+.060*v*(1-.25*u**2),zb+.016*u**2-.006*v-o],-1))(*KET(u,v,o)); K.lembar('zirah__kulit_zirah',G,x,np.linspace(0,1,9),0.,.0036,lambda Q:0*Q+[0,0,-1.]); K.pipa('zirah__tali_merah',np.concatenate([G(x,0*x+1,.0018)]),.0026,ns=6)
b='perunggu_terang'; H=Helm(Z,AX=.1020,AF=.1215,AB=.1250,Yb=.034,Yt=.172,pang=2.1,profil=[(0,1),(.05,.99),(.235,.975),(.262,1.012),(.40,.975),(.58,.850),(.75,.650),(.89,.390),(1,.03)],rim=lambda t:.030*np.exp(-((q_(t)-90)/15)**4)-.058*ss((q_(t)-106)/16)); H.kubah(b,gulung=.0018,nu=145,nv=37); H.tengkuk_pelat(b,lebar=.019,w=62,miring=.12,rusuk=0)
a=np.linspace(-np.pi,np.pi,181)[:-1]; H.garis_kubah(b,a,0*a+.248,.0017,tutup=True,nm='kubah'); [H.garis_kubah(b,np.full(6,t),np.linspace(.27,.33,6),np.array([.0010,.0026,.0032,.0026,.0016,.0006]),nm='kubah') for t in np.linspace(-np.pi,np.pi,57)[:-1]]
q=H.tahap('dahi',20,(0,.03,.12)); Gd=lambda a,v,o=0.:(lambda a,v,o:H(a*W(66),.022+v*(.16+.20*(1-np.abs(a))),.0016+o))(*KET(a,v,o)); e=np.linspace(-1,1,61); K.lembar(f'{q}__{b}',Gd,e,np.linspace(0,1,11),0.,.0014,H.luar); K.pipa(f'{q}__{b}',Gd(e,0*e+1,.0012),.0024,ns=7); K.pipa(f'{q}__{b}',Gd(e,0*e+.86,.0014),.0011,ns=5)
for sg in(1,-1):
    u=np.linspace(0,1,21); K.pipa(f'{q}__perak',Gd(sg*(.09+.56*u),.22+.34*np.sin(np.pi*np.clip(u*.9+.05,0,1)),.0020),.0032*np.interp(u,[0,.2,.8,1],[.5,1,.8,.2]),ns=6)
    for i in range(6): u=np.linspace(0,1,12); an=u*2.6*np.pi; rr=.0055*(1-.8*u); K.pipa(f'{q}__{b}',Gd(sg*(.16+.125*i)+rr*np.sin(an)/.125,.73-.02*i+rr*np.cos(an)/(.16+.20*(1-.16-.125*i))/H.LP,.0016),.0010,ns=4)
for k in range(-3,4): u=np.linspace(0,1,7); K.pipa(f'{q}__{b}',Gd(k*.040*u**1.3,.36+.36*u*(1-.10*abs(k)),.0018),.0016*np.sin(np.pi*np.clip(u*.8+.15,0,1)),ns=5)
H.hidung(b,w=.0078,panjang=.058,f0=.10,ujung=1.25)
def dek(Kc,G,q):      # dua hoplit kecil berhadapan
    for zc,s_ in((-.34,1),(.34,-1)):
        g=lambda a,v:G(np.asarray(zc+s_*np.asarray(a,float)),np.asarray(v,float))+np.array([.0018,0,0]); k=f'{q}__{b}'; Kc.pipa(k,g([0,.02,.0],[.30,.16,.02]),np.array([.0036,.0046,.0036]),ns=6); Kc.bola(k,g(0,.44),.0040,(.6,1,1),1); Kc.pipa(k,g([0,.16,.10],[.0,-.20,-.42]),np.array([.0030,.0024,.0014]),ns=5); Kc.pipa(k,g([0,-.14,-.22],[.0,-.20,-.42]),np.array([.0030,.0024,.0014]),ns=5); Kc.bola(k,g(.18,.16),.0078,(.35,1,1),2); Kc.pipa(k,g([-.22,.30],[.52,.36]),.0009,ns=4)
H.pipi(b,panjang=.140,engsel='perunggu',tepi=b,mutiara=b,profil=((0,.024),(.10,.029),(.40,.030),(.68,.028),(.86,.016),(1,.003)),tengah=((0,-.004),(.5,.002),(.8,.010),(1,.022)),dekor=dek)
T=Kaku(); b_=hasta(T,L=2.20,mata=.24)
P2=Kaku(); r=np.array([.0006,.014,.016,.0165,.030,.055,.080,.0895,.0905]); y=.052+np.array([.0090,.0075,.0040,.0006,.0010,.0070,.0190,.0290,.0300]); bubut(P2,'kantong__perunggu_terang',np.r_[y[::-1]-.0016,y][:0].tolist() or y.tolist(),r.tolist(),56); bubut(P2,'kantong__perunggu_terang',(y-.0018)[::-1].tolist(),r[::-1].tolist(),56); aa=np.linspace(0,2*np.pi,57)[:-1]; P2.pipa('kantong__perunggu_terang',np.stack([.0905*np.cos(aa),0*aa+y[-1]-.0008,.0905*np.sin(aa)],1),.0022,True,ns=7); bubut(P2,'kantong__perunggu',[-.036,-.034,-.010,.030,.044,.0525],[.0006,.0095,.0085,.0090,.0150,.0260],22)
Z.selesai(['tunik','zirah','helm','tombak','kantong'],'helm',kanan=dict(K=P2,grup='kantong',nama='patera',r=.0092,titik=(-.300,-.440,.330),poros=(0.,1.,.0)),kiri=dict(K=T,grup='tombak',nama='tombak',r=.0125,titik=(.40,-.46,.215),lantai=b_))
