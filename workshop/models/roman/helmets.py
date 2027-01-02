# Helm Italia, legiun, kavaleri, gladiator, dan Romawi akhir. Dijalankan dari roman/kit.py. Helm = kelas di eastern/helmets.py; t sudut dari depan, f 0 tepi bawah sampai 1 puncak.
PROFIL_BULAT=[(0,1),(.20,.985),(.42,.905),(.62,.77),(.80,.56),(.92,.34),(1,.03)]
PROFIL_KERUCUT=[(0,1),(.14,.975),(.32,.885),(.52,.72),(.70,.52),(.85,.31),(.95,.15),(1,.03)]
def pipi_garis(depan,belakang,n=41):      # dari dua garis tepi (v,z) menjadi profil dan garis tengah untuk Helm.pipi
    v=np.linspace(0,1,n); zf=np.interp(v,*zip(*depan)); zb=np.interp(v,*zip(*belakang)); return dict(profil=tuple(zip(v,np.maximum((zf-zb)/2,.002))),tengah=tuple(zip(v,(zf+zb)/2)))
PIPI_LEGIUN=pipi_garis([(0,.018),(.08,.030),(.18,.050),(.26,.049),(.34,.039),(.44,.041),(.54,.064),(.62,.070),(.70,.061),(.80,.066),(.92,.072),(1,.060)],[(0,-.038),(.12,-.041),(.35,-.040),(.55,-.032),(.72,-.016),(.88,.010),(1,.034)])      # lekuk mata dan mulut
PIPI_DAUN=pipi_garis([(0,.014),(.15,.034),(.40,.046),(.65,.052),(.85,.054),(1,.044)],[(0,-.032),(.25,-.034),(.55,-.022),(.80,.004),(1,.028)])
PIPI_LEBAR=pipi_garis([(0,.018),(.10,.040),(.25,.056),(.38,.050),(.50,.060),(.62,.080),(.75,.084),(.90,.078),(1,.064)],[(0,-.050),(.30,-.056),(.60,-.052),(.80,-.036),(.92,-.008),(1,.022)])      # menutup telinga (kavaleri, abad ke-3)
_pipi_lama=Helm.pipi
def _pipi(s,bahan,panjang=.118,profil=((0,.030),(.12,.040),(.40,.043),(.70,.034),(.88,.021),(1,.007)),tengah=((0,-.006),(.5,.004),(1,.026)),teb=.0015,tepi=None,engsel='kulit',paku_=None,y0=None,nm='pipi',dekor=None,mutiara=None,jarak=.0075,halus=2.2,gulung=.0016,relief=None,nu=25,nv=41,ikat=None,condong=0.,**_):
    """pelindung pipi yang melengkung mengikuti wajah; profil dan tengah seperti pada eastern/helmets.py. relief(z,v) tinggi timbul; ikat = bahan tali di bawah dagu"""
    q=s.tahap(nm,25,[0,-.14,.02]); rim=float(s(np.pi/2,0.)[1]); y0=rim-.004 if y0 is None else y0; KP=s.K; Kc=Kaku(); pv,pw=zip(*profil); tv,tz=zip(*tengah); Z=s.Z; U=np.minimum(Z.B,.2)
    Y=np.linspace(y0-panjang-.02,y0+.02,45); Zz=np.linspace(-.075,.115,45); C=np.stack(np.meshgrid(Y,Zz,indexing='ij'),-1).reshape(-1,2); c=np.stack([0*C[:,0],C[:,0],C[:,1]],-1); d=np.tile([[1.,0,0]],(len(c),1)); X=radius(U,Z.lo,Z.h,c,d,.16).reshape(45,45); X=np.where(np.isfinite(X),X,0); xe=.098*np.sqrt(np.clip(1-((Zz-s.CZ)/.122)**2,.03,1)); X=np.maximum(np.minimum(X,.105),xe[None]*np.interp(Y,[-.15,-.09,-.02,.05],[.45,.60,.82,.96])[:,None]); X=N.gaussian_filter(N.grey_closing(X,size=(9,9)),halus); dalam_=X
    g=RG((Y,Zz),dalam_,bounds_error=False,fill_value=None); rf=lambda z:s.AX*np.sqrt(np.clip(1-np.abs((z-s.CZ)/np.where(z>s.CZ,s.AF,s.AB))**s.pang,.02,1))**(2/s.pang)
    def F(a,b): a,b=KET(a,b); v=(1-b)/2; z=np.interp(v,tv,tz)-a*np.interp(v,pv,pw); y=y0-panjang*v+condong*z; x=g(np.stack([y,z],-1).reshape(-1,2)).reshape(y.shape)+jarak; k=np.exp(-(v/.16)**2); x=x*(1-k)+np.maximum(rf(z)-.001,x*0)*k+(relief(z,v) if relief else 0.); return np.stack([x,y,z],-1)
    lu=lambda Q:Q*[1,0,0]+[0,0,.3]*np.asarray(1.)+np.stack([0*Q[...,0],0*Q[...,0],np.clip(Q[...,2],0,1)*2],-1); G=pelat_tepi(Kc,q,F,0.,lu,bahan,nu=nu,nv=nv,sudut=(.0,.0),teb=teb,gulung=gulung,jns_gulung=tepi)
    for z in(.012,-.020):
        a=np.array((tz[0]-z)/max(pw[0],.004)).clip(-.9,.9); p=F(a,np.array(.94)); z=float(p[2]); k=s(np.arctan2(1.,(z-s.CZ)/.10),.055,.0028); Kc.isi(f'{q}__{engsel}',[Sj.pita(np.array([k,[max(p[0],k[0])+.0024,(k[1]+p[1])/2,z],p+[.0028,-.004,0]]),np.repeat([[0,0,1.]],3,0),.0018,.0070)])
        if paku_: paku(Kc,f'{q}__{paku_}',np.array([k+[.0012,-.001,0],p+[.0040,-.003,0]]),[[1.,0,0]],.0026,.0018)
    if dekor: dekor(Kc,G,q)
    if mutiara: A,B_=garis_tepi(G,40); p=G(A*.90,B_*.93); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; x=np.linspace(0,L[-1],int(L[-1]/.0078)); p=np.stack([np.interp(x,L,p[:,i]) for i in range(3)],1); paku(Kc,f'{q}__{mutiara}',p+[teb+.0004,0,0],[[1.,0,0]],.0019,.0016)
    for n,m in Kc.hasil().items(): KP.tambah(n,m); KP.tambah(n,cermin([m])[0])
    s.Fpipi=F
    if ikat:
        p=F(np.array(.0),np.array(-.90)); e=np.linspace(-1,1,25); U2=np.minimum(Z.B,.2); dg=float(N.minimum(0,0) if False else p[1]-.016); K2=Kaku(); q0=np.stack([p[0]*e,p[1]-.022*np.sqrt(np.clip(1-e**2,0,1)),p[2]+.004*np.sqrt(np.clip(1-e**2,0,1))],1); KP.pipa(f'{q}__{ikat}',q0,.0022,ns=6)
    return s
Helm.pipi=_pipi
def _garis_kubah(s,bahan,t,f,r=.0016,o=.0006,nm='kubah',ns=6,tutup=False): s.K.pipa(f'kabuto_{nm}__{bahan}',s(np.asarray(t,float),np.asarray(f,float),getattr(s,'teb',.0014)+o),r,tutup,ns=ns); return s
def _tengkuk_pelat(s,bahan,lebar=.045,w=72.,miring=.22,rusuk=2,nm='tengkuk',tepi=None,teb=.0015,gulung=.0022,sudut_=2.2,pegangan=None,urut=28,turun0=0.):
    """pelindung leher belakang yang menyatu dengan kubah. lebar di tengah (m); miring: turun per lebar; rusuk: garis timbul"""
    lb=lambda t:lebar*np.clip(1-(np.abs(180-q_(t))/w)**sudut_,0,1)**.55+.0008; s.pinggiran(bahan,lebar=lb,turun=lambda t,v:miring*v+(turun0*np.sin(np.pi*v)),t0=180-w,t1=180+w,nm=nm,nu=61,nv=11,gulung=gulung,teb=teb,jns_gulung=tepi,urut=urut,geser=(0,-.04,-.13)); q='kabuto_'+nm
    for i in range(rusuk): a=np.linspace(W(180-w*(.84-.06*i)),W(180+w*(.84-.06*i)),41); s.K.pipa(f'{q}__{bahan}',s.Fp(a,0*a+(.34+.26*i),teb+.0004),.0016,ns=6)
    if pegangan: p=s.Fp(np.array([np.pi-.16,np.pi-.10,np.pi+.10,np.pi+.16]),np.array([.62]*4),teb); e=Cs(range(4),p+np.array([[0,0,0],[0,.014,0],[0,.014,0],[0,0,0]]))(np.linspace(0,3,17)); s.K.pipa(f'{q}__{pegangan}',e,.0018,ns=6)
    return s
def _dahi_penahan(s,bahan,f=.17,lebar=.020,sudut=84.,tebal=.0030,naik=-.10,nm='dahi',tepi=None,tinggi=.010):
    """pelat penahan pukulan di atas dahi: bilah melengkung yang menonjol ke depan"""
    lb=lambda t:lebar*np.clip(np.cos(W(q_(t)*90/sudut*.86)),0,1)**.55+.0015; s.pinggiran(bahan,lebar=lb,turun=lambda t,v:naik*v,t0=-sudut,t1=sudut,f0=f,nm=nm,nu=61,nv=7,gulung=tebal,jns_gulung=tepi,teb=.0016,urut=20,geser=(0,.03,.10)); a=np.linspace(W(-sudut),W(sudut),61); q='kabuto_'+nm
    s.K.lembar(f'{q}__{bahan}',lambda t,v:(lambda t,v:s(t,f+v*tinggi/s.LP,.0))(*KET(t,v)),a,np.linspace(-1,1,5),getattr(s,'teb',.0014),.0013,s.luar)
    for sg in(1,-1): p=s(np.array([W(sg*(sudut-3))]),np.array([f]),.0030); paku(s.K,f'{q}__{tepi or bahan}',p,s.n(np.array([W(sg*(sudut-3))]),np.array([f])),.0058,.0036)
    return s
def _telinga_pelat(s,bahan,t0=72,t1=112,lebar=.011,nm='telinga',tepi=None):      # bibir kecil di atas telinga
    for sg in(1,-1):
        a,b=(t0,t1) if sg>0 else (-t1,-t0); lb=lambda t:lebar*np.sin(np.clip((q_(t)-t0)/(t1-t0),0,1)*np.pi)**.6+.0006; s.pinggiran(bahan,lebar=lb,turun=lambda t,v:.25*v,t0=a,t1=b,nm=nm,nu=19,nv=5,gulung=.0013,jns_gulung=tepi,urut=27,geser=(0,-.02,0))
    return s
def _alis_timbul(s,bahan,n=3,r=.0013,f0=.20,nm='kubah'):      # alis bergaya di dahi helm Galia
    e=np.linspace(0,1,26)
    for sg in(1,-1):
        for i in range(n): a=W(8+44*e-3*i); f=f0+.030*i+.17*np.sin(np.pi*np.clip(e*.92+.04,0,1))*(1-.08*i)-.05*e; s.garis_kubah(bahan,sg*a,f,r*np.interp(e,[0,.15,.85,1],[.5,1,1,.4]),nm=nm)
    return s
def _rusuk_tengkuk(s,bahan,n=2,w=58,f0=.05,df=.055,r=.0016,nm='kubah'):      # garis timbul di belakang kepala
    for i in range(n): a=np.linspace(W(180-w),W(180+w),41); s.garis_kubah(bahan,a,0*a+f0+df*i,r,nm=nm)
    return s
def _bos(s,bahan,daftar,r=.0078,h=.0034,nm='hias',urut=17,cincin=True):      # paku hias berbentuk mawar: daftar (t derajat, f)
    q=s.tahap(nm,urut,(0,.02,.12)); o=getattr(s,'teb',.0014)
    for t,f in daftar:
        p=s(W(t),f,o); n_=s.n(W(t),f); paku(s.K,f'{q}__{bahan}',p[None],n_[None],r,h); u=u_(np.cross([0,1.,0],n_)); v=np.cross(n_,u); a=np.linspace(0,2*np.pi,19)[:-1]; cincin and s.K.pipa(f'{q}__{bahan}',p+n_*.0006+r*1.05*(np.cos(a)[:,None]*u+np.sin(a)[:,None]*v),.0009,True,ns=5)
        if cincin: [paku(s.K,f'{q}__{bahan}',(p+n_*h*.55+r*.62*(np.cos(b)*u+np.sin(b)*v))[None],n_[None],r*.20,r*.16) for b in np.arange(6)*np.pi/3]
    return s
def _palang_silang(s,bahan,w=.0070,f0=.06,teb=.0022,nm='rusuk',puncak_=True):      # dua bilah besi bersilang di atas kubah (sesudah perang Dacia)
    s.pita_tegak(bahan,sudut=(0,90,180,270),w0=w,w1=w,f0=f0,f1=.985,teb=teb,nm=nm,cembung=.0008,o=.0); puncak_ and paku(s.K,f'kabuto_{nm}__{bahan}',s.pusat(.0040)[None],[[0,1.,0]],.0085,.0040); return s
def _dudukan_jambul(s,bahan,jenis='celah',nm='puncak'):
    """dudukan jambul di puncak: 'celah' (pelat bundar dengan kotak berlubang), 'kenop' (Montefortino), 'garpu' """
    if jenis=='kenop': s.puncak(bahan,profil=((0,.0125),(.002,.0135),(.006,.0120),(.010,.0085),(.014,.0100),(.021,.0110),(.027,.0080),(.030,.0006)),nm=nm)
    elif jenis=='celah': s.puncak(bahan,profil=((0,.0155),(.0012,.0160),(.0026,.0150),(.0030,.0060),(.012,.0058),(.0135,.0050),(.0138,.0006)),nm=nm)
    else: s.puncak(bahan,profil=((0,.010),(.002,.011),(.004,.006),(.020,.0045),(.0205,.0006)),nm=nm); [s.K.pipa(f'kabuto_{nm}__{bahan}',np.array([[0,s.ya-.002,s.za],[sg*.010,s.ya+.008,s.za],[sg*.010,s.ya+.030,s.za]]),.0028,ns=7) for sg in(1,-1)]
    return s
def _jambul_melintang(s,bahan,tinggi=.080,lebar=.012,f0=.34,alas='kulit_sabuk',tiang=.020,n=1300,warna2=None,nm='jambul',seed=4,r=.0019,maju=.0,condong=0.,bulu_=False):
    """jambul centurion dari telinga ke telinga, berdiri di atas kotak kecil"""
    q=s.tahap(nm,8,[0,.22,0]); k=50; e=np.linspace(0,1,k+1); f=f0+(1-3e-3-f0)*e; A=s(np.full(k+1,np.pi/2),f,.0016); B=s(np.full(k+1,-np.pi/2),f,.0016); nA=s.n(np.full(k+1,np.pi/2),f); nB=s.n(np.full(k+1,-np.pi/2),f); P0=np.vstack([A,B[::-1][1:]]); nn=np.vstack([nA,nB[::-1][1:]]); nn[k]=[0,1.,0]; nn=N.gaussian_filter1d(nn,4,axis=0,mode='nearest'); nn[:,2]=0; nn=u_(nn); P0[:,2]=N.gaussian_filter1d(P0[:,2],3,mode='nearest')+maju; L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P0,axis=0),axis=1))]; L/=L[-1]; P_=P0+nn*tiang; z=np.array([0,0,1.]); m=len(P_)
    for x in(-lebar,lebar): s.K.isi(f'{q}__{alas}',[Sj.pita(P_+z*x-nn*.006,nn,.0022,.0075)])
    s.K.isi(f'{q}__{alas}',[Sj.pita(P_-nn*.0005,np.repeat([z],m,0),.0018,lebar)]); s.K.isi(f'{q}__{alas}',[Sj.pita(P_-nn*.013,np.repeat([z],m,0),.0018,lebar)])
    for u in(.03,.5,.97): i=int(u*(m-1)); s.K.pipa(f'{q}__{alas}',np.array([P0[i]-nn[i]*.002,P_[i]-nn[i]*.010]),.0038,ns=8)
    rng=np.random.default_rng(seed)
    for i in range(n):
        u=i/(n-1); x=rng.uniform(-.85,.85)*lebar; j=np.interp(u,L,np.arange(m)); g=lambda A_:np.array([np.interp(u,L,A_[:,c]) for c in range(3)]); p=g(P_)+z*x; d=u_(g(nn)+z*(x*2.2/lebar*.10+condong)+rng.normal(0,.022,3)); h=tinggi*rng.uniform(.95,1.02); w=bahan if not warna2 or int(u*15)%2==0 else warna2; s.K.pipa(f'{q}__{w}',np.array([p,p+d*h*.5,p+d*h]),r*np.array([1.,1.2,.75]),ns=3)
    return s
def _jambul_sisir(s,bahan,tinggi=.055,tebal=.0035,f0=.04,f1=1.,profil=None,nm='jambul',tepi=None,isi=True,belakang=1.,nn_=121,urut=8,o=0.):
    """sirip logam di garis tengah kubah (helm gladiator, helm berbubungan). profil(u): tinggi dari dahi (0) ke tengkuk (1)"""
    q=s.tahap(nm,urut,[0,.20,0]); t,f=s.garis_puncak(0.,f0,nn_); k=int(belakang*(nn_-1))+1; t,f=t[:k],f[:k]; P0=s(t,f,.0008+o); nn=N.gaussian_filter1d(s.n(t,f),5,axis=0,mode='nearest'); nn[:,0]=0; nn=u_(nn); u=np.linspace(0,1,k); h=tinggi*(profil(u) if profil else np.ones(k)); T_=P0+nn*h[:,None]; x=np.array([1.,0,0])
    for sg in(1,-1):
        v=np.linspace(0,1,9); S=P0[:,None]+nn[:,None]*(h[:,None]*v)[...,None]+x*sg*tebal*(1.15-.35*v)[None,:,None]; m=kisi(S); ok=m[1][:,0].sum()*sg>0; s.K.tambah(f'{q}__{bahan}',m[:3] if ok else (m[0],-m[1],m[2][:,::-1]))
    s.K.pipa(f'{q}__{tepi or bahan}',T_,tebal*.95,ns=8); s.K.isi(f'{q}__{bahan}',[Sj.pita(P0+nn*.0010,np.repeat([x],k,0),.0016,tebal*2.2)])
    for i in(0,-1): s.K.pipa(f'{q}__{bahan}',np.array([P0[i],T_[i]]),tebal*.9,ns=7)
    s.JP=(P0,nn,h,u); return s
def _bulu_sisir(s,bahan,tinggi=.060,n=700,lebar=.0045,r=.0020,warna2=None,nm='jambul',seed=6,dari=.0,sampai=1.,jatuh=0.):      # bulu di atas sirip jambul_sisir
    P0,nn,h,u=s.JP; rng=np.random.default_rng(seed); q=s.tahap(nm,8,[0,.20,0])
    for i in range(n): a=dari+(sampai-dari)*rng.uniform(0,1); g=lambda A:np.array([np.interp(a,u,A[:,c]) for c in range(3)]); d=g(nn); p=g(P0)+d*(np.interp(a,u,h)-.002)+[rng.uniform(-1,1)*lebar,0,0]; d=u_(d+rng.normal(0,.035,3)+[0,-jatuh*.0,-jatuh]); l=tinggi*rng.uniform(.9,1.04); s.K.pipa(f'{q}__{bahan if not warna2 or int(a*13)%2==0 else warna2}',np.array([p,p+d*l*.5,p+d*l]),r*np.array([1,1.2,.6]),ns=3)
    return s
def _helai(K,q,qt,C0,d0,d1,L,lb,a,fase=0.):      # sehelai bulu: lembar bergerigi di kedua sisi tulang tengah
    e=np.linspace(0,1,41); d=u_(np.outer(1-e,d0)+np.outer(e,d1)); C=C0+np.cumsum(np.r_[[0*d0],.5*(d[1:]+d[:-1])],0)*L/40; sd=u_(a-d*(d@a)[:,None]); nn=u_(np.cross(sd,d)); w=lb*np.interp(e,[0,.06,.11,.30,.65,.88,.97,1],[.06,.08,.55,.92,1.,.82,.42,.05]); ser=1-.20*((e*23+fase)%1)*(e>.1)
    S_=np.stack([C+sd*(w*u*(ser if abs(u)>.9 else 1))[:,None]-nn*(abs(u)**1.5*w*.30)[:,None]-d*(abs(u)*w*.55)[:,None] for u in np.linspace(-1,1,7)],1)
    for o_,s_ in((.0004,1),(-.0004,-1)): m=kisi(S_+nn[:,None]*o_); ok=(m[1].reshape(S_.shape)*nn[:,None]).sum()*s_>0; K.tambah(q,(m[0],m[1] if ok else -m[1],m[2] if ok else m[2][:,::-1]))
    K.pipa(qt,C[::4]+nn[::4]*.0006,np.interp(e[::4],[0,1],[.0023,.0005]),ns=5)
def _bulu_samping(s,bahan,tinggi=.17,t=80.,f=.42,lb=.016,condong=.12,logam=None,nm='bulu',n=1,sebar=.14,sisi=(1,-1),lengkung=.28):
    """bulu panjang di tabung kecil di kedua sisi helm"""
    q=s.tahap(nm,6,(0,.20,.02))
    for sg in sisi:
        p=s(W(sg*t),f,.0030); ke=u_(np.array([np.sin(W(sg*t)),0,np.cos(W(sg*t))*.4])); up=np.array([0,1.,0])
        if logam: d=u_(up+ke*condong); s.K.pipa(f'{q}__{logam}',np.array([p-d*.010+ke*.002,p+d*.022+ke*.002]),np.array([.0036,.0046]),ns=9)
        for i in range(n): k=(i-(n-1)/2)*sebar; d0=u_(up*(1-condong)+ke*condong+np.array([0,0,k])); d1=u_(up*(1-lengkung)+ke*lengkung+np.array([0,0,k*1.6])); _helai(s.K,f'{q}__{bahan}',f'{q}__{logam or bahan}',p+ke*.002+u_(up)*.010,d0,d1,tinggi*(1-.10*abs(k)/max(sebar,.01)),lb,np.array([0,0,1.]),.3*i)
    return s
for _n,_f in dict(garis_kubah=_garis_kubah,tengkuk_pelat=_tengkuk_pelat,dahi_penahan=_dahi_penahan,telinga_pelat=_telinga_pelat,alis_timbul=_alis_timbul,rusuk_tengkuk=_rusuk_tengkuk,bos=_bos,palang_silang=_palang_silang,dudukan_jambul=_dudukan_jambul,jambul_melintang=_jambul_melintang,jambul_sisir=_jambul_sisir,bulu_sisir=_bulu_sisir,bulu_samping=_bulu_samping).items(): setattr(Helm,_n,_f)
# ---------------- helm legiun ----------------
def helm_montefortino(Z,bahan='perunggu_terang',Yt=.212,Yb=.038,AX=.1010,AF=.1210,AB=.1230,pipi=PIPI_LEGIUN,panjang=.118,leher=.022,tali=True,kenop=True,engsel='perunggu',puncak_h=1.):
    """kubah meninggi berkenop, pelindung leher kecil, tepi bergaris tali"""
    H=Helm(Z,AX=AX,AF=AF,AB=AB,Yb=Yb,Yt=Yt,pang=2.1,profil=[(0,1),(.16,.975),(.36,.885),(.56,.735),(.74,.535),(.88,.325),(.96,.17),(1,.05)],rim=lambda t:-.016*ss((q_(t)-120)/50)); H.kubah(bahan,gulung=.0020); H.tengkuk_pelat(bahan,lebar=leher,w=58,miring=.55,rusuk=0)
    if tali: a=np.linspace(-np.pi,np.pi,241); [H.garis_kubah(bahan,a[:-1],0*a[:-1]+f,.0013*(1+.35*np.sin(a[:-1]*70)),tutup=True) for f in(.022,)]; H.garis_kubah(bahan,a[:-1],0*a[:-1]+.055,.0010,tutup=True)
    if kenop: H.dudukan_jambul(bahan,'kenop')
    if pipi: H.pipi(bahan,panjang=panjang,engsel=engsel,**pipi)
    return H
def helm_coolus(Z,bahan='perunggu_terang',Yt=.158,leher=.055,pipi=PIPI_LEGIUN,dahi=True,kenop=True,engsel='perunggu'):
    """kubah setengah bola polos dengan pelindung leher datar dan penahan dahi"""
    H=Helm(Z,AX=.1010,AF=.1210,AB=.1240,Yb=.038,Yt=Yt,pang=2.1,profil=PROFIL_BULAT,rim=lambda t:-.014*ss((q_(t)-115)/45)); H.kubah(bahan,gulung=.0018); H.tengkuk_pelat(bahan,lebar=leher,w=74,miring=.16,rusuk=2)
    dahi and H.dahi_penahan(bahan); kenop and H.dudukan_jambul(bahan,'kenop'); pipi and H.pipi(bahan,panjang=.116,engsel=engsel,**pipi); return H
def helm_galea(Z,bahan='besi_terang',logam='kuningan',jenis='galia',leher=.052,turun=.060,alis=True,bos=True,silang=False,jambul_duduk='celah',Yt=.160,pipi=PIPI_LEGIUN,panjang=.122,dahi=True,dahi_b=None,tepi=None,miring=.30,rusuk=3):
    """helm legiun 'Galia' atau 'Italia' Kekaisaran: belakangnya turun sampai tengkuk, bibir telinga, penahan dahi, pelindung leher lebar"""
    H=Helm(Z,AX=.1015,AF=.1215,AB=.1265,Yb=.036,Yt=Yt,pang=2.15,profil=PROFIL_BULAT,rim=lambda t:-turun*ss((q_(t)-112)/40)+.010*np.exp(-((q_(t)-92)/15)**2)); H.kubah(bahan,gulung=.0014,nu=97,nv=25); H.tengkuk_pelat(bahan,lebar=leher,w=66,miring=miring,rusuk=2,tepi=tepi,pegangan=logam); H.telinga_pelat(bahan,tepi=tepi)
    H.rusuk_tengkuk(bahan,n=rusuk)
    if jenis=='galia' and alis: H.alis_timbul(bahan)
    if dahi: H.dahi_penahan(dahi_b or bahan,tepi=tepi or logam)
    if bos: H.bos(logam,[(s_*x,f) for s_ in(1,-1) for x,f in((62,.075),(128,.24),(154,.075))])
    if silang: H.palang_silang(silang if isinstance(silang,str) else bahan)
    if jambul_duduk: H.dudukan_jambul(logam if not silang else bahan,jambul_duduk)
    if pipi:
        def dek(Kc,G,q):
            for a_,b_ in((.05,.62),(-.10,-.42)): p=G(np.array(a_),np.array(b_)); paku(Kc,f'{q}__{logam}',(p+[.0016,0,0])[None],[[1.,0,0]],.0062,.0030)
            if tepi: e=np.linspace(-.96,.96,30)
        H.pipi(bahan,panjang=panjang,engsel=logam,tepi=tepi or logam,dekor=dek if bos else None,**pipi)
    return H
# ---------------- helm Romawi akhir ----------------
def helm_bubungan(Z,bahan='besi_terang',pita=None,logam='kuningan',Yt=.158,pipi=None,leher=True,hidung=False,bubung=.007,sirip=0.,pipi_p=.120,w=.0115,paku_='kuningan',sepuh=None,tali='kulit_sabuk',AF=.1215,AB=.1245,AX=.1015,Yb=.034):
    """helm berbubungan: dua paruh kubah disatukan bilah di garis tengah. sirip > 0: bubungan tinggi (tipe Intercisa)"""
    b=pita or bahan; H=Helm(Z,AX=AX,AF=AF,AB=AB,Yb=Yb,Yt=Yt,pang=2.15,profil=PROFIL_BULAT); H.kubah(bahan,gulung=.0014)
    if sirip: H.jambul_sisir(b,tinggi=sirip,tebal=.0022,f0=.05,profil=lambda u:np.interp(u,[0,.10,.30,.70,.90,1],[.15,.75,1,1,.75,.15]),nm='rusuk',urut=12)
    H.pita_tegak(b,sudut=(0,180),w0=w,w1=w,f0=.02,f1=.99,teb=.0016,nm='rusuk',cembung=bubung*(not sirip)+.0008,paku_=paku_,jarak=.030)
    if pipi: H.pipi(b,panjang=pipi_p,engsel=tali,tepi=b,paku_=None,**pipi)
    if leher: H.tengkuk(b,n=1,w=42,h=.078,luar_=.020,y0=.043,tepi=b)
    if leher:
        for a in(-.62,.62): t=np.pi+W(42)*a; n_=np.array([np.sin(t),0,np.cos(t)]); p=[H(t,f,.0030) for f in(.26,.16)]; p0=H(t,.06,.0095); p+=[p0,p0+[0,-.014,0]+n_*.001,p0+[0,-.026,0]+n_*.003]; p=Cs(range(5),np.array(p))(np.linspace(0,4,17)); q=H.tahap('tengkuk',28,[0,-.06,-.12]); H.K.isi(f'{q}__{tali}',[Sj.pita(p,np.repeat([np.cross([0,1.,0],n_)],17,0),.0120,.0022)]); paku(H.K,f'{q}__{paku_ or b}',np.array([p[1],p[-2]]),[n_,n_],.0034,.0022)
    if hidung: H.hidung(b,w=.0080,panjang=.056,f0=.07,ujung=1.9,alis=b)
    return H
# ---------------- helm gladiator ----------------
def _sela(f,a,b,w): return ss((f-a)/w)*ss((b-f)/w)
def _muka_helm(s,bahan,y1=-.150,sudut=92.,mata=(6.,60.,-.028,.026),jenis='teralis',jarak=.013,tepi=None,dagu=.84,hidung_=.012,nm='topeng',nu=121,nv=61,nk=7,belah=True,relief=None,lubang=None,atas=-.002,rk=.0013,teb=.0015,maju=.006):
    """pelindung muka helm gladiator di bawah pinggiran: dua daun yang bertemu di tengah. mata=(t0,t1,y0,y1) bukaan; jenis 'teralis' (kisi), 'bulat' (lubang bundar; lubang=(t,y,r)), 'titik' (pelat berlubang-lubang kecil)"""
    q=s.tahap(nm,12,[0,-.02,.17]); K=s.K; ya=s.Yb+atas; Z=s.Z; o=Z.iris(-.22); g=o.g; F0=np.minimum(g.S(g.tutup(o.dT,.030,.004,2,True),.006),o.dT+.001); a=np.linspace(-W(sudut),W(sudut),nu); y=np.linspace(y1,ya,nv); A,Y=np.meshgrid(a,y,indexing='ij'); d=np.stack([np.sin(A),0*A,np.cos(A)],-1); R0=radius(F0,g.lo,g.h,np.stack([0*A,Y,0*A-.010],-1),d,.20)+jarak
    rb=np.hypot(s.dasar(a,0*a)[:,0],s.dasar(a,0*a)[:,2]+.010)+.0012; v=(ya-y)/(ya-y1); k=np.interp(v,[0,.45,.80,1],[1.,1.02,.97,dagu]); R=rb[:,None]*k[None]+maju*np.sin(np.pi*np.clip(v,0,1))[None]; R=np.maximum(R,np.where(R0<.16,R0,0)); R=N.gaussian_filter(R,(3,3),mode='nearest'); R=R+hidung_*np.exp(-(np.degrees(A)/5.5)**2)*.55; by=.018*(np.abs(A)/W(sudut))**2; gR=RG((a,y),R,bounds_error=False,fill_value=None)
    def F(t,y_,o_=0.): t,y_,o_=KET(t,y_,o_); r=gR(np.stack([t,y_],-1)).reshape(t.shape)+o_+(relief(t,y_) if relief else 0); yy=y_+by_(t)*(ya-y_)/(ya-y1); return np.stack([r*np.sin(t),yy,-.010+r*np.cos(t)],-1)
    by_=lambda t:.022*(np.abs(t)/W(sudut))**2.2
    t0,t1,y0_,y1_=mata if mata else (0,0,0,0); D=lambda t:np.degrees(np.abs(t))
    def buka(t,yy):
        if jenis=='bulat': return np.min([np.hypot((D(t)-tt)/57.3*.115,yy-yy0)-rr for tt,yy0,rr in lubang],0)<0
        if not mata: return 0*t>1
        return (D(t)>t0)&(D(t)<t1)&(yy>y0_)&(yy<y1_)
    U,V=np.meshgrid(a,y,indexing='ij')
    if jenis=='bulat':      # kisi dirapatkan ke tepi lubang
        nu2,nv2=145,73; a2=np.linspace(-W(sudut),W(sudut),nu2); y2=np.linspace(y1,ya,nv2); U,V=np.meshgrid(a2,y2,indexing='ij')
    elif mata: a2=np.unique(np.r_[a,W(t0),W(t1),-W(t0),-W(t1)]); y2=np.unique(np.r_[y,y0_,y1_]); U,V=np.meshgrid(a2,y2,indexing='ij')
    for o_,sg in((teb,1),(0.,-1)): S=F(U,V,o_); m=kisi(S); f=np.asarray(m[2]); f=f[~buka(U.ravel()[f].mean(1),V.ravel()[f].mean(1))]; kb=(m[1].reshape(S.shape)*((S-[0,0,-.01])*[1,0,1])).sum()*sg>0; K.tambah(f'{q}__{bahan}',(m[0],m[1] if kb else -m[1],f if kb else f[:,::-1]))
    e=np.linspace(-W(sudut),W(sudut),81); ev=np.linspace(y1,ya,21); K.pipa(f'{q}__{tepi or bahan}',np.concatenate([F(0*ev+e[0],ev[::-1],teb*.5),F(e,0*e+y1,teb*.5)[1:],F(0*ev+e[-1],ev,teb*.5)[1:]]),.0024,ns=7)
    if belah: [K.pipa(f'{q}__{tepi or bahan}',F(0*ev+sg*.018,ev,teb+.0004),.0015,ns=5) for sg in(1,-1)]
    if jenis=='bulat':
        th=np.linspace(0,2*np.pi,33)[:-1]; [K.pipa(f'{q}__{tepi or bahan}',F(sg*(W(tt)+rr/.115*np.cos(th)),yy0+rr*np.sin(th),teb*.6),.0021,True,ns=7) for sg in(1,-1) for tt,yy0,rr in lubang]
    elif mata:
        for sg in(1,-1):
            T=lambda u:sg*W(t0+(t1-t0)*u); Yv=lambda v_:y0_+(y1_-y0_)*v_; e=np.linspace(0,1,17); K.pipa(f'{q}__{tepi or bahan}',np.concatenate([F(T(e),0*e+y0_,teb*.5),F(T(0*e+1),Yv(e),teb*.5)[1:],F(T(e[::-1]),0*e+y1_,teb*.5)[1:],F(T(0*e),Yv(e[::-1]),teb*.5)[1:-1]]),.0024,True,ns=7)
            if jenis=='teralis':      # kisi miring
                L=(t1-t0)/57.3*.118; Ht=y1_-y0_; st=L/nk
                for kd in(1,-1):
                    for i in range(-int(Ht/st)-1,nk+int(Ht/st)+2):
                        x0=i*st; z=np.linspace(0,Ht,13); x=x0+kd*z if kd>0 else x0+Ht-z; ok=(x>=-.0001)&(x<=L+.0001)
                        if ok.sum()<2: continue
                        K.pipa(f'{q}__{tepi or bahan}',F(T(x[ok]/L),y0_+z[ok],teb*.5+.0008*kd),rk,ns=5)
            elif jenis=='titik':
                P=[((i+.5*(j%2)+.3)/nk,(j+.5)/4) for j in range(4) for i in range(nk) if (i+.5*(j%2)+.3)/nk<.98]
                S_=lambda a_,b_:F(T(a_),Yv(b_)); K.lembar(f'{q}__{bahan}',S_,np.linspace(0,1,nk*2+1),np.linspace(0,1,7),0.,teb,lambda Q:(Q-[0,0,-.01])*[1,0,1]); [paku(K,f'{q}__gelap',F(np.array([T(x)]),np.array([Yv(y_)]),teb-.0002),((F(np.array([T(x)]),np.array([0.]))-[0,0,-.01])*[1,0,1]),.0040,.0003) for x,y_ in P]
    s.Fm=F; s.batas_m=(sudut,y1,ya); return s
def _leher_gladiator(s,bahan,panjang=.085,t0=92,nm='dinding',keluar=.020,tepi=None):      # dinding belakang dari telinga ke telinga, melebar di tengkuk
    s.dinding(bahan,lambda t:np.interp(q_(t),[t0,120,180],[panjang*.80,panjang,panjang]),lambda t,v:keluar*np.clip((v-.45)/.55,0,1)**1.8,t0=t0,nu=71,nv=15,nm=nm,jns_gulung=tepi,gulung=.0024); return s
def _pinggiran_gladiator(s,bahan,depan=.052,samping=.040,belakang=.050,naik=.0,nm='pinggiran',tepi=None,lengkung=.25,turun_b=.35):
    """pinggiran lebar; di atas dahi melengkung naik seperti busur bila naik > 0"""
    lb=halus_sudut([0,35,80,120,180],[depan,depan*.95,samping,samping,belakang]); s.pinggiran(bahan,lebar=lb,turun=lambda t,v:np.interp(q_(t),[0,45,80,120,180],[-naik/.05*.5,-naik/.05*.25,lengkung,lengkung,turun_b])*v,nu=121,nv=11,gulung=.0026,jns_gulung=tepi,nm=nm,urut=22,geser=(0,-.03,.02)); return s
def kepala_griffin(K,nm,p,maju,atas,sk=1.,mata=None,jenis='grifin'):
    """kepala grifin atau burung kecil di ujung depan jambul: leher, paruh, telinga"""
    f,u=u_(np.asarray(maju,float)),u_(np.asarray(atas,float)); x=np.cross(u,f); G=lambda a,b,c=0.:np.asarray(p,float)+(a*f+b*u+c*x)*sk
    K.pipa(nm,np.array([G(-.016,-.012),G(-.010,.004),G(-.002,.016),G(.008,.022)]),sk*np.array([.0095,.0088,.0082,.0085]),ns=10); K.pipa(nm,np.array([G(.004,.022),G(.014,.022),G(.022,.017),G(.026,.008),G(.0245,.001)]),sk*np.array([.0085,.0068,.0052,.0034,.0008]),ns=10); K.pipa(nm,np.array([G(.010,.012),G(.018,.008),G(.021,.003)]),sk*np.array([.0040,.0032,.0008]),ns=8)
    for c in(1,-1): K.pipa(nm,np.array([G(.000,.026,.005*c),G(-.004,.037,.007*c),G(-.005,.046,.0075*c)]),sk*np.array([.0032,.0028,.0006]),ns=6); K.bola(mata or nm,G(.010,.0255,.0072*c),.0022*sk,(1,1,1),1)
    if jenis=='grifin': [K.pipa(nm,np.array([G(-.010-.004*i,.006+.009*i,0),G(-.017-.004*i,.012+.011*i,0)]),sk*np.array([.0030,.0007]),ns=5) for i in range(4)]
Helm.muka_helm=_muka_helm; Helm.leher_gladiator=_leher_gladiator; Helm.pinggiran_gladiator=_pinggiran_gladiator; BAHAN.update(gelap=_p('#17130f',0,.95))
# ---------------- rambut timbul, wajah topeng ----------------
def muka_topeng(x,y,k=1.,alis=1.,kumis=False,cambang=False):      # relief wajah Romawi pada topeng: hidung, alis, kelopak mata, bibir, dagu
    a=np.abs(x); hid=.0125*np.exp(-(a/(.0062+.05*np.clip(.012-y,0,.06)*.9))**2)*ss((y+.046)/.008)*ss((.032-y)/.02); cup=.0040*np.exp(-((a-.0105)/.0050)**2-((y+.038)/.0055)**2); al=alis*.0036*np.exp(-((y-.0185+a*.06-.0045*np.cos(a*55))/.0042)**2)*ss((.056-a)/.01)*ss((a-.006)/.006); kel=.0026*(np.exp(-((y-.0075+((a-.032)*6)**2*.03)/.0020)**2)+np.exp(-((y+.0120-((a-.032)*6)**2*.03)/.0020)**2))*np.clip(1-((a-.032)/.021)**2,0,1); bb=(.0048*g_(y+.0640-.0015*np.cos(a*160),.0034)+.0056*g_(y+.0735,.0042)-.0030*g_(y+.0685,.0013))*ss((.0235-a)/.006); dg=.0060*np.exp(-(a/.017)**2-((y+.098)/.013)**2); pp=.0030*np.exp(-((a-.036)/.016)**2-((y+.035)/.018)**2); h=hid+cup+al+kel+bb+dg+pp
    if kumis: h=h+.0040*np.exp(-((y+.0565+a*.25)/.0050)**2)*ss((.034-a)/.008)
    if cambang: h=h+(.0060+.0016*np.sin(x*430)*np.sin(y*410))*ss((-.052-y)/.012)*ss((a*1.1-.050-(y+.085)*.2)/.010+.4)
    return k*h
def ikal_rambut(s,bahan,f0=.02,f1=.95,baris=7,n=22,r=.0030,nm='hias',t0=None,besar=.0115,putar_=1.35,urut=17,o=.0016,seed=3,tipis=1.):
    """rambut ikal timbul di kubah helm kavaleri: deretan pilin kecil"""
    q=s.tahap(nm,urut,(0,.02,.10)); rg=np.random.default_rng(seed); e=np.linspace(0,1,13)
    for j in range(baris):
        f=f0+(f1-f0)*(j+.5)/baris; R=float(s.Re(0.)*s.r_(f)); m=max(5,int(n*R/.118)); 
        for i in range(m):
            t=2*np.pi*(i+.5*(j%2))/m+rg.normal(0,.02)
            if t0 is not None and q_(t)<t0: continue
            sg=1 if (i+j)%2 else -1; rr=besar*(1-.80*e); a=sg*e*2*np.pi*putar_+rg.uniform(0,6.28); s.K.pipa(f'{q}__{bahan}',s(t+rr*np.cos(a)/max(R,.02),np.clip(f+rr*np.sin(a)/s.LP,0,.995),o),r*np.interp(e,[0,.15,.8,1],[.35,1,.8,.4])*tipis,ns=5)
    return s
Helm.ikal_rambut=ikal_rambut
def karangan_daun(Z,bahan='daun_salam',y=.052,n=17,pj=.046,lb=.0125,naik=.012,batang='batang_daun',nm='kubah',lapis=2,logam=None,belakang=True,pita=None,z0=-.010,r0=None):
    """mahkota daun salam: dua ranting bertemu di dahi, diikat di belakang"""
    U=np.minimum(Z.B,.2); q='kabuto_'+nm; Z.HT.setdefault(q,(50,[0,.13,0],0,1)); K=Z.K; A=np.linspace(0,2*np.pi,97); yk=lambda a:y+naik*np.cos(a); d=np.stack([np.sin(A),0*A,np.cos(A)],-1); R=np.max([radius(U,Z.lo,Z.h,np.stack([0*A,yk(A)+dy,0*A+z0],-1),d,.2) for dy in(-.008,0,.008)],0); R=np.maximum(N.gaussian_filter1d(R[:-1],3,mode='wrap'),R[:-1]); R=np.r_[R,R[0]]; P=lambda a,o=0.,dy=0.:(lambda a:np.stack([(np.interp(np.mod(a,2*np.pi),A,R)+o)*np.sin(a),yk(a)+dy,z0+(np.interp(np.mod(a,2*np.pi),A,R)+o)*np.cos(a)],-1))(np.asarray(a,float))
    K.pipa(f'{q}__{batang}',P(A[:-1],.0030),.0028,True,ns=7); rg=np.random.default_rng(2)
    for sg in(1,-1):
        for i in range(n):
            a=sg*(np.pi-.10-(np.pi-.22)*i/(n-1))
            for k in range(lapis):
                z=(1 if k%2 else -1); p=P(a,.0042+.0012*k); tg=u_(P(a-sg*.02)-P(a+sg*.02)); up=np.array([0,1.,0]); out=u_((p-[0,p[1],z0])); d0=u_(tg+up*z*.42+out*(.16+.10*rg.random())); l=pj*rg.uniform(.88,1.06); e=np.linspace(0,1,9); w=lb*np.sin(np.pi*np.clip(e**.75*.96+.03,0,1)); c=p+d0*(l*e)[:,None]+out*(.0075*np.sin(np.pi*e*.8))[:,None]; sd=u_(np.cross(out,d0)); S=np.stack([c-sd*w[:,None]/2,c+out*(.0016*np.sin(np.pi*e))[:,None],c+sd*w[:,None]/2],1); S2=S+out*.0008
                for T_,s_ in((S2,1),(S,-1)): m=kisi(T_); K.tambah(f'{q}__{logam or bahan}',(m[0],m[1],m[2]) if (m[1]@out).sum()*s_>0 else (m[0],-m[1],m[2][:,::-1]))
    if pita:
        p=P(np.pi,.004); K.bola(f'{q}__{pita}',p,.011,(1.3,.9,.7),2)
        for sg in(1,-1): e=np.linspace(0,1,12); c=np.stack([sg*(.005+.024*e),p[1]-.150*e,p[2]-.004-.010*np.sin(e*2.2)],1); K.isi(f'{q}__{pita}',[Sj.pita(c,np.repeat([[1.,0,0]],12,0),.0016,.0110)])
    return P
Helm.ya=property(lambda s:s.__dict__.get('_ya',float(s.pusat()[1])),lambda s,v:s.__dict__.__setitem__('_ya',v)); Helm.za=property(lambda s:s.__dict__.get('_za',float(s.pusat()[2])),lambda s,v:s.__dict__.__setitem__('_za',v))
BAHAN.update(daun_salam=_p('#4c6b35',0,.55),batang_daun=_p('#5a4a2a',0,.8))
def _gabung_tahap(s,**k):      # tahap helm yang tidak punya keterangan sendiri dilebur: gabung_tahap(telinga='tengkuk',hias='kubah')
    for a,b in k.items():
        for D in(s.K.Z,s.J,s.W):
            for n in [n for n in D if n.startswith(f'kabuto_{a}__')]:
                m=n.replace(f'kabuto_{a}__',f'kabuto_{b}__'); v=D.pop(n)
                if D is s.K.Z: D.setdefault(m,[]).extend(v)
                else: D[m]=v
        s.HT.pop('kabuto_'+a,None)
    return s
Zirah.gabung_tahap=_gabung_tahap
def _jambul_pelat(s,bahan,garis,teb=.0011,nm='jambul',rusuk=(.006,.012),titik=.0165,r=.0009,isi=.006,h=.006):
    """jambul dari dua pelat tegak di bidang depan-belakang; garis = tepi luar (z,y) dari dahi lewat puncak ke tengkuk; tepi bawahnya mengikuti kubah. rusuk: garis timbul sejajar tepi, titik: deret bintil"""
    q=s.tahap(nm,8,[0,.22,0]); G=halus_garis(np.array(garis,float),8); t,f=s.garis_puncak(0.,.02,61); D=s(t,f,.0004)[:,[2,1]]; D=D[::-1]; P=np.vstack([G,D]); lebar=lambda z,y:isi
    for sg in(1,-1):
        F=lambda a,y,o=0.,sg=sg:np.stack(np.broadcast_arrays(sg*(.0010+np.asarray(o)+isi*.5*np.clip(1-(np.asarray(y)-float(s.pusat()[1]))/.10,.1,1)),np.asarray(y),np.asarray(a)),-1); lembar_garis(s.K,f'{q}__{bahan}',F,P,teb,lambda Q,sg=sg:0*Q+[sg*1.,0,0],h=h)
        for d in list(rusuk)+([titik] if titik else []):
            m=len(G); T=np.gradient(G,axis=0); n_=u_(np.stack([T[:,1],-T[:,0]],1)); c=G.mean(0); n_=n_*np.sign(((c-G)*n_).sum(1).mean()); Q=G+n_*d; Q=N.gaussian_filter1d(Q,2,axis=0,mode='nearest'); dz=np.interp(Q[:,0],np.sort(D[:,0]),D[np.argsort(D[:,0]),1]); k=(Q[:,1]>dz+.002)&(np.min(np.linalg.norm(Q[:,None]-G[None],axis=2),1)>d*.9)
            if k.sum()<4: continue
            Q=Q[k]; p=F(Q[:,0],Q[:,1],teb)
            if d==titik: L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; x=np.arange(.003,L[-1],.0075); p=np.stack([np.interp(x,L,p[:,i]) for i in range(3)],1); paku(s.K,f'{q}__{bahan}',p,[[sg*1.,0,0]],.0016,.0011)
            else: s.K.pipa(f'{q}__{bahan}',p,r,ns=5)
    g=G[1:-1]; s.K.pipa(f'{q}__{bahan}',np.stack([0*g[:,0],g[:,1],g[:,0]],1),.0017,ns=6); return s
Helm.jambul_pelat=_jambul_pelat
def _baris_bintil(s,bahan,f,t0=-180.,t1=180.,jarak=.009,r=.0018,nm='hias',urut=17,o=None):
    q=s.tahap(nm,urut,(0,.02,.12)); o=getattr(s,'teb',.0014) if o is None else o; a=np.linspace(W(t0),W(t1),400); p=s(a,0*a+f,o); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; n=int(L[-1]/jarak); x=np.interp((np.arange(n)+.5)*L[-1]/n,L,a); paku(s.K,f'{q}__{bahan}',s(x,0*x+f,o),s.n(x,0*x+f),r,r*.75); return s
Helm.baris_bintil=_baris_bintil
def _bulu_tegak(s,bahan,n=3,tinggi=.46,lb=.020,jarak=.016,dudukan='perunggu',nm='jambul',sebar=.10,lengkung=.10,sumbu_='x'):      # bulu panjang berjajar dari kenop
    q=s.tahap(nm,6,(0,.24,0)); c=s.pusat(.026); dudukan and balok(s.K,f'{q}__{dudukan}',c[1]+np.array([-.002,0,.016,.018]),np.array([.5,1,1.1,.9])*(jarak*(n-1)/2+.008),np.array([.5,1,1.1,.9])*.0075,2.4,nn=18,z=c[2])
    for i in range(n):
        k=i-(n-1)/2; a=np.array([1.,0,0]) if sumbu_=='x' else np.array([0,0,1.]); d0=u_(np.array([0,1.,0])+a*k*sebar*.5); d1=u_(np.array([0,1.,-lengkung*1.6])+a*k*sebar*1.6)
        _helai(s.K,f'{q}__{bahan}',f'{q}__gading',c+a*k*jarak+np.array([0,.004,.0035*(abs(k)>0)]),d0,d1,tinggi*(1-.05*abs(k)),lb,a,.3*i)
    return s
def _dahi_volut(s,bahan,f=.11,r=.0024,t=78.,volut=.0135,nm='dahi',urut=20,naik=.10,lebar=.0):      # busur dahi timbul yang berakhir pada gulungan di pelipis
    q=s.tahap(nm,urut,(0,.03,.10)); o=getattr(s,'teb',.0014); a=np.linspace(-t,t,61); ff=f+naik*np.cos(W(a)*90/t)**2; [s.K.pipa(f'{q}__{bahan}',s(W(a),ff+d/s.LP,o+.0004),r*k,ns=7) for d,k in((0,1.),(-.0055,.6),(.0055,.6))]
    for sg in(1,-1): e=np.linspace(0,1,44); an=e*4.4*np.pi; rr=volut*(1-e*.88); p=s(W(sg*t)+sg*rr*np.sin(an)/.10,f-volut*.9/s.LP+rr*np.cos(an)/s.LP,o+.0008); s.K.pipa(f'{q}__{bahan}',p,r*np.interp(e,[0,1],[1.,.6]),ns=6)
    return s
Helm.bulu_tegak=_bulu_tegak; Helm.dahi_volut=_dahi_volut
def tali_dagu_kulit(H,bahan='tali_kulit',nm='tengkuk'): H.tali_dagu(bahan,nm=nm)
