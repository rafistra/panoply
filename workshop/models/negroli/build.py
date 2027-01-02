# Zirah "alla romana" karya Filippo Negroli, Milan 1532 (KHM A 498 dan A 498a): helm berambut ikal dan baju pita sisik berselang rantai, semua baja cokelat tua
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/europe/plate.py').read(),'europe/plate.py','exec'))
Z=Zirah('negroli'); K=Z.K; COK='#6a5649'
def tinggi_ikal(px=1024,nx=5,ny=6,seed=3):
    """ubin rambut keriting: ikal spiral bersusun selang-seling, dengan helai halus"""
    rng=np.random.default_rng(seed); Y,X=np.mgrid[0:px,0:px]/px; B_=np.full((px,px),9.); H_=np.zeros((px,px))
    for j in range(ny):
        for i in range(nx):
            cx,cy=(i+.5*(j%2)+.5+rng.uniform(-.10,.10))/nx,(j+.5+rng.uniform(-.10,.10))/ny; dx,dy=(X-cx+.5)%1-.5,(Y-cy+.5)%1-.5; r=np.hypot(dx*nx,dy*ny*.96); th=np.arctan2(dy*ny,dx*nx); ch=1 if rng.random()<.6 else -1; ph=rng.uniform(0,6.28); lk=r*(1+.06*np.sin(3*th+ph)); k=lk<B_; s=(lk/.205-ch*(th+ph)/(2*np.pi))%1; gl=np.sqrt(np.clip(1-(2*s-1)**2,0,1)); hl=.10*np.sin(2*np.pi*s*4)
            h=.62*np.sqrt(np.clip(1-(lk/.74)**2,0,1))+.34*gl*(1+hl)*np.clip(1-lk*.55,.3,1)-.22*np.exp(-(lk/.10)**2); H_=np.where(k,h,H_); B_=np.minimum(B_,lk)
    return H_
HI=tinggi_ikal(); HG=N.gaussian_filter(HI,10,mode='wrap')
def warna_cokelat(h,seed=6): nz=derau(*h.shape,(18,18),seed)[...,None]; q=np.clip((h-h.min())/(np.ptp(h)),0,1)[...,None]; return hex_(COK)*(.38+.86*q)*(1+.05*nz)
def tekstur_sisik(px=512,ns=5,nr=9):
    """satu ubin = pita sisik kecil (55%) dan pita rantai (45%)"""
    Y,X=np.mgrid[0:px,0:px]/px; lebar=.56; H_=np.zeros((px,px)); u=(X-.5+lebar/2)/lebar; dalam=(u>0)&(u<1)
    for j in range(-1,nr+1):
        for i in range(-1,ns+1):
            cx=(i+.5+.5*(j%2))/ns; cy=(j+.20)/nr; dx=(u-cx)*ns; dy=(Y-cy)*nr; r=np.hypot(dx*1.05,np.maximum(dy,0)*.98); m=(np.abs(dx)<.50)&(dy<1.)&(r<.95)&(dy>-.9); h=.95-.055*j*0+.35*dy-.25*dx**2+(.15*np.exp(-((r-.88)/.05)**2)); H_=np.where(m&dalam&(h>H_)&(dy>-.05),h,H_)
    H_=np.where(dalam,np.maximum(H_,.45),H_); R_=np.zeros((px,px)); nc=14; nrw=18
    for j in range(nrw):
        for i in range(nc): cx,cy=(i+.5*(j%2))/nc,(j+.5)/nrw; dx,dy=((X-cx+.5)%1-.5)*nc,((Y-cy+.5)%1-.5)*nrw; r=np.hypot(dx,dy*.72); R_=np.maximum(R_,np.exp(-((r-.50)/.15)**2)*(.55+.45*np.sin(np.arctan2(dy,dx)+.6)))
    H_=np.where(dalam,H_,R_*.85); tepi_=np.exp(-((np.abs(u-.5)-.5)/.02)**2); return H_*(1-.5*tepi_)
HS=tekstur_sisik()
Z.bahan('sol','emas','linen','tali_kulit','kulit_sabuk','kulit_sarung','gagang','kuningan','lubang',cokelat=dict(POLA['logam'](COK),kasar=.33),cokelat_gelap='logam #33271f',pilin=tekstur_tali(Z,warna='#66523f'),ikal=simpan_ubin(Z,'ikal',warna_cokelat(HI),HI*16,kasar=.36,tinggi=1.),sisik=simpan_ubin(Z,'sisik',warna_cokelat(HS),HS*7,kasar=.38,tinggi=1.),hose='wol_halus #1f1b1c',wams='sutra #1f1b1d',kuning='sutra #a97f2c',sepatu='kulit #1f1815',tongkat='polos #7a5a34',tali_kuning='kulit #8a4f2a')
AL='sisik'; CK='cokelat'; PL='pilin'
Z.celana('celana','hose',bawah=-1.580,prof=((-.72,.004),(-.95,.003),(-1.10,.0025),(-1.20,.0015),(-1.56,.0010)),lipat=.0012)
Z.sepatu('sepatu','sepatu',tinggi=.050,lancip=.0)
Z.baju('wams','wams',hem=-.800,lengan=ALL-.012,lengan_prof=[(0,.012),(.16,.014),(.25,.006),(.36,.006),(ALL,.000)],tebal=.0054,longgar=.003,kibar=.016,lipat=.006,leher=-.120,ikat=-.580)
for s0 in np.arange(.150,.50,.056): gelang(Z,'wams','kuning',s0,s0+.011,1,sudut=180.,naik=.0050 if .24<s0<.34 else .0022,cembung=.0008,teb=.0010,uv=(1,1),rim=None,nu=33,nv=5)      # pita kuning di lengan hitam: warna keluarga Montefeltro
# kerah pelat polos, badan pita sisik dan rantai, lalu rok dengan bukaan lengkung di depan
Z.gorget('dada',CK,y0=-.146,y1=-.236,sisi=178,ruang=.004,kerah=.008,tepi=PL,runcing=.30)
with ukuran_uv(Z,8.,-7.4): Z.zirah_dada('dada',AL,y0=-.572,y_leher=-.190,y_leher_b=-.198,y_ketiak=-.372,ruang=.007,teb=.0026,relief=lambda t,y:.014*np.clip(np.cos(t),0,1)*np.exp(-((y+.36)/.10)**2),kembang=.004,tepi=.0045,jns_tepi=CK,nu=61,nv=37,sisi=89.)
Z.tambah_medan(('dada__',))
F=tabung_rok(Z,-.560,-.830,ruang=.005,kembang=.17); celah_rok=lambda y:.25+13*np.sqrt(np.clip((-.672-y)/.055,0,1))*(1+.25*np.clip((-.73-y)/.08,0,1))
for a_,b_,n_ in((celah_rok,lambda y:0*y+89,61),(lambda y:0*y+91,lambda y:0*y+180,45)): bilah_rok(Z,'rok',AL,F,-.566,-.815,1,a_,b_,teb=.0026,uv=(1,5.),uv_t=1/20.,rim=CK,rr=.0028,rim_tepi=CK,rr_tepi=.0030,nu=n_,nv=41,cembung=0.,bawah=lambda u:-.012*np.cos(u*np.pi/2)+.0)
e=np.linspace(0,2*np.pi,97)[:-1]; pipa_uv(K,'rok__'+PL,F(e,0*e-.569,.0062),.0040,True)
Z.tambah_medan(('rok__',))
# tali kulit dan gesper di sisi kanan
for y in(-.440,-.490,-.540): tt=W(np.linspace(-106,-66,11)); q=Z.keliling_badan(-.57,-.30)(tt,0*tt+y,.0006); K.isi('dada__tali_kuning',[Sj.pita(q,np.repeat([[0,1.,0]],11,0),.0024,.0075)]); gs=Z.keliling_badan(-.57,-.30)(W(np.array([-84.,-76.,-76.,-84.])),np.array([y-.010,y-.010,y+.010,y+.010]),.0042); K.pipa('dada__cokelat_gelap',gs,.0015,True,ns=5)
# tutup bahu: cangkang berukir wajah daun, dengan lidah rantai di bawahnya
def topeng_(P_,Q_):      # dua mata, hidung, dan daun di sekelilingnya
    x,y=P_*1.,(Q_-.52)/.30; g=lambda a,b,sx,sy:np.exp(-((x-a)/sx)**2-((y-b)/sy)**2); d=.0050*g(0,-.05,.07,.42)+.0038*(g(-.17,-.28,.11,.13)+g(.17,-.28,.11,.13))+.0036*(g(-.20,.20,.13,.18)+g(.20,.20,.13,.18))+.0030*g(0,.50,.16,.10)-.0026*g(0,.36,.12,.05); r=np.hypot(x/.52,y/1.0); th=np.arctan2(y,x/.52); return d+.0030*np.exp(-((r-.92-.16*np.cos(9*th))/.20)**2)*(r>.55)
kubah_bahu(Z,'bahu',CK,C=(.168,-.292,-.032),gd=60.,gb=60.,leher=-28.,sayap_d=-40.,sayap_b=-40.,luar_=92.,luar_d=78.,luar_b=78.,rim=PL,rr=.0026,nu=61,nv=41,bentuk=topeng_,pangkat=1.5)
Z.pteruges_bahu('bahu',AL,s0=.012,s1=.122,n=10,sudut=98.,isi=.90,naik=.0036,teb=.0026,tepi=CK,tepi_h=.008,kembang=.012)
# helm
rg=[(-.118,.078,-.162,-.140,.100,.10,0),(-.098,.088,-.134,-.116,.088,.10,0),(-.050,.100,-.090,-.109,.089,.10,0),(.010,.110,-.040,-.112,.098,.10,0),(.040,.124,.000,-.119,.1055,.08,0),(.062,.121,.045,-.123,.1065,.06,0)]
H=HelmPelat(Z,rg+ring_tempurung(.062,.121,.045,-.123,.1065,.160,.000,m0=.05)); H.lapisan(H.fy(.050),o=-.0034)
uvi=lambda p:np.stack([.5+np.arcsin(np.clip(p[...,0]/.109,-1,1))*.109/.128,(np.arctan2(-p[...,2],np.maximum(p[...,1],0)+.02)*.13-np.minimum(p[...,1],0))/.150],-1)
def rel_ikal(t,f,p): uv=uvi(p); return .0062*(N.map_coordinates(HG,np.stack([uv[...,1]%1*1024,uv[...,0]%1*1024]),order=1,mode='grid-wrap')-.30)*ss((f-fa)/.05)
fa=H.fy(-.060,True); fb=H.fy(.054)
for tg,T_,f0,nu_ in((180,93.,fa,111),(0,87.6,fb,105)): H.lempeng('ikal','ikal',T_,f0,1.,o=.0012,urut=20,nu=nu_,nv=61,tengah=tg,uv=(lambda U,V,tg=tg,T_=T_,f0=f0:uvi(H.dasar(W(tg)+W(T_)*U,f0+(1-f0)*V))),relief=rel_ikal,geser=(0,.10,0))
H.lempeng('tengkuk',CK,93,0.,lambda u:0*u+fa+.03,o=.0006,urut=10,nu=49,nv=15,tengah=180,rim=PL,rr=.0026,sisi='a',geser=(0,.0,-.12))
# gulungan rambut terpilin yang menjadi pinggiran dahi
q=H.tahap('gulungan',30,(0,.04,.10)); TD=88; a=np.linspace(-1,1,97); tj=.030*np.clip(1-np.abs(a)**2.2,0,1)**.8
for k in range(3):
    ph=k*2*np.pi/3+a*np.pi*2.2; p=H(W(TD)*a,0*a+H.fy(.050),.0060+tj*.55)+np.stack([0*a,-.006+.010*np.sin(ph),0*a],1)+H.n(W(TD)*a,0*a+H.fy(.050))*[1,0,1]*(.0095*np.cos(ph))[:,None]; K.pipa(f'{q}__{CK}',p,.0098*np.clip(1.15-np.abs(a)**6,.5,1),ns=10)
    for j in range(3): w_=ph*1.+j*2.1; K.pipa(f'{q}__cokelat_gelap',p+np.stack([0*a,.0098*np.sin(w_),.0098*np.cos(w_)],1),.0012,ns=4)
pelat(K,q,CK,lambda u,v:(lambda u,v:H(W(TD)*u,0*u+H.fy(.050),.0014+v*(.030*np.clip(1-np.abs(u)**2.2,0,1)**.8+.006))-np.stack([0*v,.006*v,0*v],-1))(*np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float))),a[::2],np.linspace(0,1,4),.0016,lambda Q:0*Q-[0,1.,0])
# pelindung pipi dengan telinga timbul
def rel_pipi(sg):
    def f_(t,f,p): return .0022*np.exp(-((np.degrees(t)*sg-52)/5)**2)
    return f_
for sg in(1,-1):
    G=H.lempeng('pipi',CK,lambda v:29-7*v**3*0,lambda u,sg=sg:H.fy(-.112)+.050*np.clip(-u*sg,0,1)**2*0,H.fy(.046),o=.0032,urut=40,nu=27,nv=21,tengah=sg*76,rim=PL,rr=.0022,geser=(0,-.06,.08),relief=rel_pipi(sg))
    ct,cf=W(sg*84.),H.fy(-.014); o_=G(np.array(ct),np.array(cf)); n=H.n(np.array(ct),np.array(cf)); up=u_(np.array([0,1.,0])-n*n[1]); bk=np.cross(up,n); bk=bk*np.sign(-bk[2]); E3=lambda x,y,z:o_+np.multiply.outer(x,bk)+np.multiply.outer(y,up)+np.multiply.outer(z,n); a=np.linspace(0,1,41); th=np.interp(a,[0,1],[np.pi*1.10,-np.pi*.62]); rx=.0165*(1-.25*a); K.pipa(f'kabuto_pipi__{CK}',E3(rx*np.cos(th)+.002,.0275*np.sin(th)*(1-.05*a)+.004,.0055+.0035*np.sin(a*np.pi)),.0048*(1-.25*a),ns=8); th=np.linspace(np.pi*.95,-np.pi*.45,25); K.pipa(f'kabuto_pipi__{CK}',E3(.0085*np.cos(th)+.001,.0150*np.sin(th)+.004,0*th+.0045),.0036,ns=7); K.bola(f'kabuto_pipi__{CK}',E3(np.array(-.004),np.array(-.0245),np.array(.0045)),.0062,(1,1.1,.8),2); K.bola(f'kabuto_pipi__{CK}',E3(np.array(-.0135),np.array(-.004),np.array(.0035)),.0048,(1,1.3,.8),1); K.pipa('kabuto_pipi__lubang',E3(np.array([0,.0001]),np.array([-.0255,-.0255]),np.array([.0085,.0092])),.0011,ns=6)
Gm=lambda t,f,e=0.:H(t,f,.0075+e); H.titik('ikal',Gm,[62,66,70],[H.fy(.074)]*3,r=.0018)
# tongkat komando, pedang samping bersarung
T=Kaku(); yy=np.linspace(-.20,.36,40); T.loft('tongkat__tongkat',yy,0.,0*yy+.0140,0*yy+.0140,nj=18)
for y0 in(-.205,.335,.06): y1=np.linspace(y0,y0+.030 if y0!=.06 else y0+.012,5); T.loft('tongkat__emas',y1,0.,0*y1+.0158,0*y1+.0158,nj=18)
for y in(-.207,.367): T.bola('tongkat__emas',np.array([0,y,0]),.0155,(1,.45,1),2)
LB=.86; lb=[(0,.0200),(.4,.0170),(.8,.0120),(.95,.0075),(1,.0004)]; KP=Kaku(); g=sarung_pedang(KP,LB,lb,logam='cokelat_gelap',gelang=(.05,.18),nm='pedang'); y=np.linspace(.012,-.085,14); KP.loft('pedang__gagang',y[::-1],0.,.0115+.0015*np.sin(np.linspace(0,np.pi,14)),.0105+.001*np.sin(np.linspace(0,np.pi,14)),nj=14); x=np.linspace(-.088,.088,17); KP.pipa('pedang__cokelat_gelap',np.stack([x,.016-.010*np.abs(x/.088)**3*-1,0*x],1),.0052+.0018*np.abs(x/.088)**4,ns=9); KP.bola('pedang__cokelat_gelap',np.array([0,-.104,0]),.0215,(1,1,.62),2); a=np.linspace(0,np.pi,15); KP.pipa('pedang__cokelat_gelap',np.stack([.030*np.cos(a),.020+.0*a,.026*np.sin(a)+.004],1),.0034,ns=7)
Z.sabuk('pedang','kulit_sabuk',y=-.580,w=.0100,logam='cokelat_gelap',ujung=.10); Z.gantung(KP,g,sisi=1,zz=(-.02,.01,.04))
Z.selesai(['celana','sepatu','wams','dada','rok','bahu','helm','pedang','tongkat'],'helm',kanan=dict(K=T,grup='tongkat',nama='tongkat',r=.0140,titik=(-.36,-.60,.27),poros=(.15,1.,.55)))
