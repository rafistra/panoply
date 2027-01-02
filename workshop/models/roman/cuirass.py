# Zirah badan, sabuk, pakaian, dan pelapis anggota badan Romawi. Dijalankan dari roman/kit.py.
from scipy.interpolate import RegularGridInterpolator as RG
def _pasang_lentur(s,K2,B_=None,cerminkan=True,tengah=None):      # bagian kaku sisi kiri (dan kembarannya) yang mengikuti tulang terdekat; B_ = bobot bersama atau None (dihitung dari titik tengah)
    for n,m in K2.hasil().items():
        for sg in((1,-1) if cerminkan else (1,)):
            q=tuple(m[:3])+(np.zeros((len(m[0]),2)),); q=q if sg>0 else cermin([q])[0]
            if B_ is None: w_=np.repeat(bobot_titik((np.asarray(m[0]).mean(0) if tengah is None else np.asarray(tengah))[None]*[sg,1,1]),len(m[0]),0)
            else: b=np.zeros(nb); [b.__setitem__(ix[t+('ki' if sg>0 else 'ka')] if t else 0,v) for t,v in B_.items()]; b[0]+=max(1-b.sum(),0); w_=np.repeat(b[None],len(m[0]),0)
            if n in s.J and not isinstance(s.W.get(n),np.ndarray): s.W[n]=bobot_titik(np.asarray(s.J[n][0]))
            if n in s.J: s.J[n]=sambung([s.J[n][:4] if len(s.J[n])>3 else tuple(s.J[n][:3])+(np.zeros((len(s.J[n][0]),2)),),q]); s.W[n]=np.concatenate([s.W[n],w_])
            else: s.J[n]=q; s.W[n]=w_
    return s
Zirah.pasang_lentur=_pasang_lentur
def _batas_leher(RB,TH,D,Q):      # pelat bahu tidak ikut naik di sisi leher: ke arah leher tingginya hanya bertambah landai
    i0=int(np.argmin(np.abs(TH-W(4)))); P0=Q+RB[i0][:,None]*D[i0]; R=RB.copy()
    for i in range(i0):
        r=R[i].copy()
        for _ in range(6): x=Q[0]+r*D[i,:,0]; r=np.minimum(RB[i],(P0[:,1]+.42*np.clip(P0[:,0]-x,0,None)-Q[1])/np.maximum(D[i,:,1],.05))
        R[i]=r
    return N.gaussian_filter(R,(1.5,1.5),mode='nearest')
def _segmentata(s,nm='zirah',besi='besi_terang',logam='kuningan',tali='tali_kulit',n=7,ya=-.352,yb=-.638,jenis='corbridge',mawar_=True,ruang=.0022,kait_n=5,bahu_n=4,gelung=False):
    """lorica segmentata. jenis: 'corbridge' (engsel berlobus, kait dan mata), 'kalkriese' (lebih polos, tepi dan gesper perunggu), 'newstead' (pelat dada besar, pasak berputar, satu pelat punggung). Dibuat di atas lapisan yang sudah ada"""
    K=Kaku(); CZ=s.CZ; TB=.0011; T=TabungBadan(np.minimum(s.B,.2),s.lo,s.h,CZ,yb-.05,-.130,ruang,None,None,halus=(2.5,2.5),tegak=.65); luar=T.luar; rr=T.r; S=lambda t,y:T(t,y); LP=.0145; Hh=(ya-yb-LP)/n+LP; ST=.0025; GAP=.0035
    def oh(i,V): y0=ya-i*(Hh-LP); return ST*1.25*np.clip((y0-V)/Hh,0,1)+.0004
    for i in range(n):
        y0=ya-i*(Hh-LP); y1=y0-Hh
        for sg in(1,-1):
            def bentuk(a,b,y0=y0,y1=y1,sg=sg): rd=.011; d=np.minimum(np.abs(b-y0),np.abs(b-y1)); mundur=np.where(d<rd,rd-np.sqrt(np.clip(rd**2-(rd-d)**2,0,None)),0.); r=rr(a*np.pi*sg,b); e0=(GAP+mundur)/r; return sg*(e0+a*(np.pi-2*e0)),b
            us=np.r_[0,.006,np.linspace(.02,.98,33),.994,1.]; vs=np.r_[y1,y1+.0012,y1+.0035,y1+.0075,(y0+y1)/2,y0-.006,y0]; bilah_tepi(K,f'{nm}__{besi}',S,us,vs,lambda V,i=i:oh(i,V),TB,luar,bentuk)
            if i<kait_n:
                for t0 in(0,np.pi):
                    c=y0-Hh*.70; r=float(rr(t0,c)); s2=sg if t0==0 else -sg; ke=di_atas(S,t0+s2*.036/r,c,lambda a,b,i=i:oh(i,b)+TB,luar); _keping_ms(K,f'{nm}__{logam}',bulatkan(.028,.0135,.005,4)+[s2*.004,0],0.,.0011,ke,.0004); K.pipa(f'{nm}__{logam}',ke(np.array([[-s2*.007,.0045,.0008],[-s2*.0125,.0040,.0040],[-s2*.0155,.0,.0052],[-s2*.0125,-.0040,.0040],[-s2*.007,-.0045,.0008]])),.0013,ns=6); P_=ke(np.array([[s2*.0135,0,.0011],[s2*.0035,.0,.0011]])); paku(K,f'{nm}__{logam}',P_,luar(P_),.0024,.0014)
            if i>0:
                for t in(.62,1.62,2.58): P_=S(sg*(t+.008*((i*7)%3-1)),y0-LP-.0065-.0012*((i*5)%3-1))[None]; n_=u_(luar(P_)); paku(K,f'{nm}__{logam}',P_+n_*(float(oh(i,P_[0,1]))+TB),n_,.0030,.0013)
    for t0 in(0,np.pi):
        for i in range(kait_n):
            c=ya-i*(Hh-LP)-Hh*.70; r=float(rr(t0,c)); of=float(oh(i,c))+TB; n0=u_(luar(S(t0,c))); T_=lambda x,y,z:S(t0+x/r,c+y)+n0*(of+z); q_=np.array([T_(-.0215,.001,.0052),T_(-.012,.0024,.0066),T_(0,.0026,.0064),T_(.012,.0024,.0066),T_(.0215,.001,.0052),T_(.0205,-.0012,.0020),T_(.012,-.0020,.0050),T_(0,-.0020,.0050),T_(-.012,-.0020,.0050),T_(-.0205,-.0012,.0020)]); K.pipa(f'{nm}__{tali}',Cs(np.arange(11),np.vstack([q_,q_[:1]]),bc_type='periodic')(np.linspace(0,10,37)[:-1]),.0013,True,ns=6)
            simpul(K,f'{nm}__{tali}',T_(.0015*(-1)**i,.0004,.0070),n0,[0,1,0],.012,.0012,ekor=.9)
    def pelat(t0,t1,y0,y1,off,sg,rd=.004,nu=17,nv=9,naik=lambda a:0*a):
        def bentuk(a,b): yt=y1+naik(a); y=y0+(yt-y0)*b; r=rr(t0+(t1-t0)*a,y); L=r*abs(t1-t0); Hx=yt-y0; dy_=np.minimum(b,1-b)*Hx; m=np.where(dy_<rd,rd-np.sqrt(np.clip(rd**2-(rd-dy_)**2,0,None)),0)/np.maximum(L,1e-6); return sg*(t0+(t1-t0)*(m+a*(1-2*m))),y
        K.lembar(f'{nm}__{besi}',lambda a,b:S(*bentuk(a,b)),np.r_[0,.03,np.linspace(.08,.92,nu),.97,1],np.r_[0,.02,.05,np.linspace(.12,.88,nv),.95,.98,1],off,TB,luar); return bentuk
    OD=ST*1.25+TB+.0016; new=jenis=='newstead'; yd=ya-.022 if not new else ya-.034
    for sg in(1,-1):
        f=pelat(.030,.86 if not new else .98,yd,-.198 if not new else -.186,OD,sg,nu=19,naik=lambda a:-.013*(1+np.cos(np.pi*np.clip(a/.70,0,1)))); L=S(*f(np.linspace(0,1,25),np.ones(25))); K.pipa(f'{nm}__{besi}',L+u_(luar(L))*(OD+TB*.5),.0019,ns=6)
        if new: pelat(np.pi-.030,np.pi-.90,yd,-.158,OD,sg,naik=lambda a:.018*a)
        else: [pelat(np.pi-.030,np.pi-.80,y0,y1,OD+.0018*j,sg,naik=(lambda a:.020*a**2) if j==2 else (lambda a:0*a)) for j,(y0,y1) in enumerate(((-.374,-.302),(-.314,-.240),(-.252,-.178)))]
        if jenis=='kalkriese': e=np.linspace(0,1,25); [K.pipa(f'{nm}__{logam}',(lambda Q:Q+u_(luar(Q))*(OD+TB))(S(*f(a,b))),.0017,ns=6) for a,b in((0*e+.02,e),(e,0*e+.03))]
        for t in(.53,np.pi-.47,np.pi-.68):
            ke=di_atas(S,sg*t,yd,OD+TB,luar)
            if new: a=np.linspace(0,2*np.pi,17)[:-1]; _keping_ms(K,f'{nm}__{logam}',bulatkan(.020,.030,.004,4)+[0,.019],0.,.0012,ke,.0004); K.pipa(f'{nm}__{logam}',ke(np.array([[0,.014,.001],[0,.014,.010]])),.0024,ns=7); K.pipa(f'{nm}__{logam}',ke(np.array([[-.007,.014,.0105],[.007,.014,.0105]])),.0020,ns=6)
            else: _keping_ms(K,f'{nm}__{logam}',bulatkan(.0135,.026,.005,4)+[0,.016],0.,.0012,ke,.0004); K.pipa(f'{nm}__{logam}',ke(np.array([[0,.004,.0014],[0,-.004,.0022],[0,-.0095,.0044],[0,-.0125,.0070],[0,-.0100,.0092],[0,-.0060,.0084]])),.0016,ns=7); P_=ke(np.array([[0,.0105,.0012],[0,.0225,.0012]])); paku(K,f'{nm}__{logam}',P_,luar(P_),.0022,.0014)
        if mawar_ and not new: _mawar(K,f'{nm}__{logam}',di_atas(S,sg*.50,-.318,OD+TB,luar),luar)
    def gesper(ke,s_=1):
        _keping_ms(K,f'{nm}__{logam}',bulatkan(.022,.017,.004,4)+[s_*.027,0],0.,.0012,ke,.0004); K.pipa(f'{nm}__{logam}',ke(np.array([[s_*.0155,y,.0018] for y in np.linspace(-.0095,.0095,5)])),.0019,ns=7); b=np.linspace(-1.9,1.9,17); K.pipa(f'{nm}__{logam}',ke(np.stack([s_*(.0135-.0165*np.cos(b)*np.where(np.cos(b)>0,1,.25)),.0098*np.sin(b),0*b+.0024],1)),.0016,ns=7); K.pipa(f'{nm}__{logam}',ke(np.array([[s_*.0150,0,.0030],[s_*.006,0,.0040],[-s_*.0025,0,.0036]])),.0011,ns=6)
        _keping_ms(K,f'{nm}__{tali}',bulatkan(.046,.0125,.003,3)+[-s_*.008,0],.0008,.0026,ke,.0003); _keping_ms(K,f'{nm}__{logam}',bulatkan(.022,.017,.004,4)+[-s_*.036,0],0.,.0012,ke,.0004); P_=ke(np.array([[s_*x,y,.0012] for x in(.021,.034,-.030,-.043) for y in(-.0055,.0055)])); paku(K,f'{nm}__{logam}',P_,luar(P_),.0020,.0013)
    gesper(di_atas(S,0,-.252,OD+TB,luar)); gesper(di_atas(S,np.pi,-.188,OD+(.0036 if not new else 0)+TB,luar))
    # bahu: kipas bidang yang berputar pada sumbu depan-belakang
    Q=np.array([.112,-.395,-.022]); J_=np.minimum(np.minimum(s.B,s.L),.2); TH=np.radians(np.linspace(-32,116,75)); PH=np.radians(np.linspace(-86,86,87)); T2,F2=np.meshgrid(TH,PH,indexing='ij'); D=np.stack([np.sin(T2)*np.cos(F2),np.cos(T2)*np.cos(F2),np.sin(F2)],-1); R0=radius(J_,s.lo,s.h,np.broadcast_to(Q,D.shape),D,.34)
    RB=N.gaussian_filter(N.maximum_filter(R0,(5,5)),(4,4),mode='nearest'); RB=np.maximum(RB,N.gaussian_filter(R0,(2,2),mode='nearest')+.001); RB=_batas_leher(RB,TH,D,Q); g=RG((TH,PH),RB,bounds_error=False,fill_value=None); rb=lambda t,p:(lambda t,p:g(np.stack([np.clip(t,TH[0],TH[-1]),np.clip(p,PH[0],PH[-1])],-1)).reshape(t.shape))(*KET(t,p))
    def Sb(t,p): t,p=KET(t,p); r=rb(t,p); return Q+np.stack([r*np.sin(t)*np.cos(p),r*np.cos(t)*np.cos(p),r*np.sin(p)],-1)
    rjk=lambda P_:P_-Q; bagian=[]
    def bilah(K2,tc,w,p0,p1,atas,bawah,rd=.012,nu=9,nv=31,lancip=0.,warna=besi):
        def bentuk(a,b): p=p0+(p1-p0)*b; r=rb(np.full(np.shape(p),tc),p); L=.23*(p1-p0); d=np.minimum(b,1-b)*L; m=np.where(d<rd,rd-np.sqrt(np.clip(rd**2-(rd-d)**2,0,None)),0); return tc+(a*(w/2-m)-lancip*np.clip(-a,0,1)*(1-np.abs(2*b-1)))/(r*np.maximum(np.cos(p),.55)),p
        us=np.linspace(-1,1,nu); vs=np.r_[0,.008,.02,.04,np.linspace(.07,.93,nv),.96,.98,.992,1]; U,V=np.meshgrid(us,vs,indexing='ij'); K2.isi(f'{nm}__{warna}',lembar(lambda a,b:Sb(*bentuk(a,b)),us,vs,atas+(bawah-atas)*(U+1)/2,TB,rjk)); return bentuk
    _t=np.radians(np.linspace(-30,115,400)); _s=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(Sb(_t,0*_t),axis=0),axis=1))]); th_=lambda x:float(np.interp(x,_s,_t)); s0=float(np.interp(np.radians(1),_t,_s)); H0=.0118; wd,wk,lp=.078,.064,.013
    K0=Kaku(); bilah(K0,th_(s0+.016),.042,W(-47),W(47),.0036,.0052); [K.tambah(n_,m) for n_,mm in K0.hasil().items() for m in(mm,cermin([mm])[0])]
    for j,p in enumerate((60,56,52,48)[:bahu_n]):
        K2=Kaku(); c=s0+wd-lp+(wk-lp)*j+wk/2; b_=bilah(K2,th_(c),wk,-W(p),W(p),.0034+.0012*(3-j)*.6,.0072+.0012*(3-j)*.6)
        if jenis=='kalkriese': e=np.linspace(0,1,41); Qb=Sb(*b_(0*e+1,e)); K2.pipa(f'{nm}__{logam}',Qb+u_(rjk(Qb))*(.0085+.0012*(3-j)*.6),.0016,ns=6)
        s.pasang_lentur(K2,{'lengan_':(.22,.45,.68,.88)[j]})
    K2=Kaku(); tc=th_(s0+wd/2)
    if jenis=='corbridge':
        for a,b_ in((-74,-31),(-33,33),(31,74)): k=.0014 if a==-33 else 0; bilah(K2,tc,wd,W(a),W(b_),H0+k,H0+.001+k,nv=13,lancip=.011 if a==-33 else 0.)
        for ph in(-32,32):
            ke=di_atas(Sb,tc,W(ph),lambda a,b:H0+.0024+TB,rjk)
            for s_ in(1,-1):
                q=np.linspace(0,np.pi,9); lob=lambda cx,cy,r:np.stack([cx+r*np.cos(q),cy+r*np.sin(q)],1); o=np.concatenate([[[.0145,.0022]],[[.0145,.012]],lob(.0085,.0165,.0066)[1:-1],lob(0,.0215,.0066)[1:-1],lob(-.0085,.0165,.0066)[1:-1],[[-.0145,.012],[-.0145,.0022]]]); _keping_ms(K2,f'{nm}__{logam}',o*[1,s_],0.,.0012,ke,.0004); P_=ke(np.array([[-.0100,s_*.0065,.0012],[.0100,s_*.0065,.0012],[-.0085,s_*.0175,.0012],[0,s_*.0225,.0012],[.0085,s_*.0175,.0012]])); paku(K2,f'{nm}__{logam}',P_,rjk(P_),.0021,.0014)
            K2.pipa(f'{nm}__{logam}',ke(np.array([[x,0,.0012] for x in np.linspace(-.0150,.0150,7)])),.0021,ns=7)
        if mawar_: [_mawar(K2,f'{nm}__{logam}',di_atas(Sb,tc,W(ph),of+TB,rjk),rjk) for ph,of in((-60,H0+.0005),(0,H0+.0022),(60,H0+.0005))]
    else:
        b_=bilah(K2,tc,wd,W(-74),W(74),H0,H0+.001,nv=39,lancip=.008)
        if jenis=='kalkriese': e=np.linspace(0,1,41); [K2.pipa(f'{nm}__{logam}',(lambda Q_:Q_+u_(rjk(Q_))*(H0+TB))(Sb(*b_(0*e+z,e))),.0017,ns=6) for z in(1,-1)]
        for ph in(-48,48): ke=di_atas(Sb,tc,W(ph),lambda a,b:H0+.001+TB,rjk); paku(K2,f'{nm}__{logam}',ke(np.array([[x,0,0.] for x in(-.020,0,.020)])),u_(rjk(ke(np.array([[0,0,0.]])))),.0036,.0022)
    s.pasang_lentur(K2,{'lengan_':.0})
    [s.K.tambah(n_,m) for n_,m in K.hasil().items()]; s.Ts=T; s._tambah_lapis([m for n_,m in {**s.K.hasil(),**s.J}.items() if n_.startswith(nm+'__')]); return s
def _mawar(K,nm,ke,ruj,r=.0145,n=6):      # cakram berkelopak timbul
    a=np.linspace(0,2*np.pi,49); q=np.array([1.,.97,.74,.66,.50,.34,.26,.12,0]); g=np.abs(np.cos(a*n/2)); Z_=np.stack([0*a,0*a+.0011,0*a+.0011]+[.0010+.0014*g**.5*x for x in(.55,1.,.45)]+[0*a+.0016,0*a+.0030,0*a+.0032]); S_=np.stack([r*q[:,None]*np.cos(a),r*q[:,None]*np.sin(a),Z_],-1); m=kisi(ke(S_)); c=ke(np.zeros((1,3)))[0]; n_=ruj(c); K.tambah(nm,m if (m[1]@n_).sum()>0 else (m[0],-m[1],m[2][:,::-1]))
Zirah.segmentata=_segmentata
# ---------------- baju rantai dan pelapis bahunya ----------------
def _hamata(s,nm='rantai',bahan='rantai',hem=-.860,lengan=.10,leher=-.145,ikat=-.600,n=25000,**k):
    """baju rantai berlengan pendek, rok sedikit melebar"""
    return s.baju(nm,bahan,hem=hem,leher=leher,lengan=lengan,**{**dict(tebal=.0050,jarak=.0012,longgar=.003,lengan_prof=[(0,.004),(max(lengan,.05),.007)],kibar=.030,lipat=.011,nl=7,ikat=ikat,cekik=.004),**k,'n':n})
Zirah.hamata=_hamata
def _bahu_ganda(s,nm='rantai',bahan='rantai',tepi=None,bentuk='lidah',y0=-.345,x0=.040,x1=.118,yb=-.300,kait=None,ky=-.318,tebal=.0052,tepi_w=.0050,n=9000):
    """lapisan kedua di bahu baju rantai. bentuk 'lidah' (Yunani: dua lidah dari punggung ke dada) atau 'mantel' (Kelt: selendang rantai menutup bahu). kait = bahan kait ular di dada"""
    if bentuk=='mantel': s.baju(nm+'2',bahan,hem=y0,leher=-.145,lengan=x1,tebal=tebal,jarak=.0010,longgar=.002,lengan_prof=[(0,.003),(x1,.006)],kibar=0.,lipat=0.,kerut=0.,n=n*2,tepi=tepi,tepi_w=tepi_w,tepi_di=('hem','lengan'))
    else:
        def sisa(X,Y,Z,m=0.):
            if bentuk=='tangga': a=np.abs(X); return np.where(Z>-.015,mx(a-x1+m,np.where(Y<-.215,x0+m-a,-9.),y0+m-Y,np.where(a>(x0+x1)*.5+m*0,np.minimum((y0+.095)+m-Y,a-(x0+x1)*.5+m),-9.)),mx(a-x1+m,yb+m-Y)).astype(F4)
            a=np.abs(X); d=np.where(Z>-.015,mx(a-x1+m,np.where(Y<-.215,x0+m-a,-9.),y0+m-Y+.030*np.clip((a-(x0+x1)/2)/.03,-1,1)**2*.35),mx(a-x1+m,yb+m-Y)); return d.astype(F4)
        s.baju(nm+'2',bahan,hem=y0-.02,leher=-.145,lengan=0,tebal=tebal,jarak=.0010,longgar=0.,kibar=0.,lipat=0.,kerut=0.,n=n,potong=sisa)
        if tepi: s.baju(nm+'3',tepi,hem=y0-.02,leher=-.143,lengan=0,tebal=.0030,jarak=-.0008,longgar=0.,kibar=0.,lipat=0.,kerut=0.,n=int(n*.6),potong=lambda X,Y,Z:np.maximum(sisa(X,Y,Z,-.0012),-sisa(X,Y,Z,tepi_w)).astype(F4))
    if kait: _kait_ular(s,nm+'2',kait,ky,(x0+.016) if bentuk=='lidah' else .030)
    return s
def _kait_ular(s,nm,logam,y,x,r=.0026):      # kait ganda berbentuk S yang menghubungkan kedua lidah bahu
    F=s.muka_badan(1); e=np.linspace(0,1,40)
    for sg in(1,-1):
        X=.006+(x-.006)*e+.0; Y=y+.011*np.sin(e*2*np.pi)*(1-.25*e); g=np.concatenate([np.stack([X,Y],1),np.stack([x+.0075*np.sin(np.linspace(.2,4.2,12)),y+.0075*(1-np.cos(np.linspace(.2,4.2,12)))],1)]); p=F(g[:,0]*sg,g[:,1],.0038); p[:,2]=np.maximum(p[:,2],N.gaussian_filter1d(p[:,2],6,mode='nearest')); s.K.pipa(f'{nm}__{logam}',p,r*np.interp(np.arange(len(p)),[0,len(p)*.6,len(p)-1],[1.15,1.,.55]),ns=7)
    p=F(np.array([0.,x+.004,-x-.004]),np.array([y,y,y]),.0016); paku(s.K,f'{nm}__{logam}',p,[[0,.1,1.]],.0085,.0055)
Zirah.bahu_ganda=_bahu_ganda; Zirah.kait_ular=_kait_ular
# ---------------- sabuk militer ----------------
def _cingulum(s,nm='sabuk',kulit='kulit_sabuk',logam='kuningan',y=-.605,w=.0190,n=18,tali=0,panjang=.26,lebar=.0078,jarak=.026,bandul='bulan',pelat=.80,ring=False,t0=0.,tebal=.0034):
    """sabuk berpelat logam dan (bila tali > 0) tali-tali berpaku yang menggantung di depan"""
    s.sabuk(nm,kulit,y=y,w=w,tebal=tebal,ujung=0,logam=None); SK=lambda a,b:s.Sb(a,b/w); kel=2*np.pi*.145; ta=np.linspace(0,2*np.pi,max(n,1)+1)[:-1]+np.pi/max(n,1)
    for t in ta if n else ():
        if min(t,2*np.pi-t)<.17: continue
        ke=di_atas(SK,t,0.,tebal,s.luar); wd=kel/n*pelat; _keping_ms(s.K,f'{nm}__{logam}',bulatkan(wd,w*1.80,.002,2),0.,.0013,ke,.0006); c=np.column_stack([bulatkan(wd*.78,w*1.26,.002,2),np.full(8,.0014)]); s.K.pipa(f'{nm}__{logam}',ke(np.vstack([c,c[:1]])),.0007,ns=4); a=np.linspace(0,2*np.pi,15); [s.K.pipa(f'{nm}__{logam}',ke(np.stack([q*w*np.cos(a),q*w*np.sin(a),0*a+.0014],1)),.0008,ns=4) for q in(.30,.16)]; P_=ke(np.array([[x*wd*.44,y_*w*.74,.0013] for x in(-1,1) for y_ in(-1,1)])); paku(s.K,f'{nm}__{logam}',P_,s.luar(P_),.0018,.0012)
    ke=di_atas(SK,t0,0.,tebal,s.luar); k=w/.0215
    if ring: a=np.linspace(0,2*np.pi,33)[:-1]; s.K.pipa(f'{nm}__{logam}',ke(np.stack([w*1.15*np.cos(a),w*1.15*np.sin(a),0*a+.0040],1)),.0026,True,ns=8); [paku(s.K,f'{nm}__{logam}',ke(np.array([[x*w*1.55,0,.0006]])),s.luar(ke(np.array([[0,0,0.]]))),.0055,.0036) for x in(1,-1)]
    else: _keping_ms(s.K,f'{nm}__{logam}',bulatkan(.026*k,.040*k,.002,2)+[.022*k,0],0.,.0013,ke,.0006); b=np.linspace(-np.pi/2,np.pi/2,15); s.K.pipa(f'{nm}__{logam}',ke(np.concatenate([[[.009,-.017,.002]],np.stack([.004-.021*np.cos(b),.0185*np.sin(b),0*b+.0032],1),[[.009,.017,.002]]])*[k,k,1]),.0022,ns=7); s.K.pipa(f'{nm}__{logam}',ke(np.array([[.009,0,.0035],[-.004,0,.0050],[-.0175,0,.0048]])*[k,k,1]),.0014,ns=6)
    if tali: s.tali_gantung(nm,kulit,logam,tali,y-w*.6,panjang,lebar,jarak,bandul)
    return s
def _tali_gantung(s,nm,kulit,logam,n,y0,panjang,lebar=.0078,jarak=.026,bandul='bulan',x0=0.,paku_=9):      # tali berpaku di depan paha, jatuh lurus
    BD=np.minimum(s.B,.2); ys=np.linspace(y0,y0-panjang,26)
    for i in range(n):
        x=x0+(i-(n-1)/2)*jarak; P_=np.stack([x+0*ys,ys,0*ys],1); r=np.max([radius(BD,s.lo,s.h,P_*[1,1,0]+[q,0,.02],np.broadcast_to([0,0,1.],P_.shape),.30) for q in(-lebar,0,lebar)],0); zb=float(s.Sb(np.arctan2(x,.13),-.6,s.sabuk_teb)[2]) if hasattr(s,'Sb') else .02+r[0]; z=.02+r+getattr(s,'angkat_tali',.0030); z=np.maximum(z,zb-.05*np.clip((y0-ys)/.03,0,1)); z=N.gaussian_filter1d(np.maximum.accumulate(z-.0006*np.arange(26))+.0006*np.arange(26)*.3,1.4,mode='nearest'); P_[:,2]=np.where(ys>y0-.012,np.minimum(z,zb),z); P_[:,0]+=(x-x0)*.20*np.clip((y0-ys)/panjang,0,1); s.K.isi(f'{nm}__{kulit}',[Sj.pita(P_,np.repeat([[1.,0,0]],26,0),.0022,lebar)]); nn=u_(np.stack([0*ys,np.gradient(P_[:,2])/np.maximum(-np.gradient(ys),1e-6),1+0*ys],1))
        for k_ in np.unique(np.linspace(3,23,paku_).astype(int)): paku(s.K,f'{nm}__{logam}',P_[k_]+nn[k_]*.0011,nn[k_],lebar*.70,.0022)
        e=P_[-1]; fr=lambda Q,e=e,nn=nn:e+np.asarray(Q)[:,:1]*[1.,0,0]+np.asarray(Q)[:,1:2]*np.cross(nn[-1],[1.,0,0])+np.asarray(Q)[:,2:]*nn[-1]; _keping_ms(s.K,f'{nm}__{logam}',bulatkan(lebar*2.35,.020,.002,2)+[0,.006],-.0022,.0024,fr,.0004); a=np.linspace(0,2*np.pi,21)[:-1]
        if bandul=='bulan': t=np.linspace(-2.35,2.35,15); _keping_ms(s.K,f'{nm}__{logam}',np.r_[np.stack([.0115*np.sin(t),-.0165-.0115*np.cos(t)],1),np.stack([.0085*np.sin(t[::-1]),-.0135-.0078*np.cos(t[::-1])],1)],-.0012,.0010,fr,.0004)
        elif bandul: _keping_ms(s.K,f'{nm}__{logam}',np.stack([.0105*np.sin(a)*(1-.35*np.cos(a)),-.0185-.0150*np.cos(a)],1),-.0012,.0010,fr,.0004)
        if bandul: s.K.pipa(f'{nm}__{logam}',fr(np.array([[.0,-.0025,.0005],[0,-.0060,.0012]])),.0016,ns=6)
    return s
Zirah.cingulum=_cingulum; Zirah.tali_gantung=_tali_gantung
# ---------------- pakaian ----------------
def _cawat(s,nm='cawat',bahan='linen_cawat',sabuk='kulit_sabuk',logam='perunggu',y=-.585,turun=-.845,w=.038,hias=None,sisi=.145,n=13000,lipat=.010,gesper=None):
    """cawat segitiga gladiator: kain dililit, ujungnya jatuh di depan dan belakang, sisi pahanya terbuka, ditahan sabuk lebar"""
    n=6500 if sabuk is None and n==13000 else n      # cawat polos hampir selalu tertutup tunik
    s.kain_lilit(nm,bahan,atas=y+w*.55,hem=turun,hem_prof=lambda a:sisi*np.abs(np.sin(a))**1.35,kibar=.018,lipat=lipat,nl=7,tebal=.0052,n=n)
    if sabuk:
        s.sabuk(nm,sabuk,y=y,w=w,tebal=.0036,ujung=0)
        if logam: [s.K.pipa(f'{nm}__{logam}',s.Sb(np.linspace(0,2*np.pi,121)[:-1],v,.0040),.0019,True,ns=6) for v in(.93,-.93)]
        if gesper:      # gesper kait lebar di depan
            for sg in(1,-1): ke=di_atas(lambda a,b:s.Sb(a,b/w),sg*.16,0.,.0040,s.luar); _keping_ms(s.K,f'{nm}__{gesper}',bulatkan(.030,w*1.5,.006,4),0.,.0016,ke,.0005); [s.K.pipa(f'{nm}__{gesper}',ke(np.array([[-sg*.012,v*w,.0018],[-sg*.030,v*w,.0040],[-sg*.040,v*w,.0024]])),.0018,ns=6) for v in(-.45,0,.45)]
        hias and hias(s)
    return s
Zirah.cawat=_cawat; BAHAN.update(alas_sisik=POLA['kulit']('#6b5233'),linen_cawat=_w('#ddd3bb',.040,.45))
def _focale(s,nm='leher',bahan='wol_leher',y=-.140,r=.0105,ujung=.085,warna2=None):
    """syal wol di leher: dua gulungan kain dan simpul di depan"""
    U=np.minimum(s.B,s.L); t=np.linspace(0,2*np.pi,97); e=np.linspace(0,1,14)
    for j,(dy,rr) in enumerate(((.000,1.),(-.013,.95))):
        yy=y+dy-.026*np.cos(t)-.006*np.clip(np.cos(t),0,1)**2; d=np.stack([np.sin(t),0*t,np.cos(t)],-1); c=np.stack([0*t,yy,0*t+s.CZ+.010],-1); R=np.max([radius(U,s.lo,s.h,c+[0,q,0],d,.24) for q in(-r,0,r)],0); R=np.maximum(N.gaussian_filter1d(R[:-1],5,mode='wrap'),R[:-1]-.004); p=c[:-1]+d[:-1]*(np.minimum(R,.070+.065*np.cos(t[:-1])**2)+r*rr*.62+.001*j)[:,None]; s.K.pipa(f'{nm}__{bahan}',p,r*rr*(1+.10*np.sin(t[:-1]*9+j*2)+.06*np.sin(t[:-1]*23+j)),True,ns=10)
    F=s.muka_badan(1); p0=F(np.array([0.]),np.array([y-.050]),.010)[0]; s.K.bola(f'{nm}__{bahan}',p0,.0135,(1.15,.95,.8),2)
    for sg in(1,-1): x=sg*(.004+.020*e); yy=p0[1]-ujung*(1-.18*(sg>0))*e; q=F(x,yy,.0048+.006*np.sin(np.pi*e*.5)*(1-e)); q[0]=p0; q=N.gaussian_filter1d(q,.9,axis=0,mode='nearest'); s.K.isi(f'{nm}__{bahan}',[Sj.pita(q,np.repeat([[1.,0,0]],14,0),.0042,.0150)])
    s._tambah_lapis([m for n,m in s.K.hasil().items() if n.startswith(nm+'__')]); return s
Zirah.focale=_focale
def _caligae(s,nm='sepatu',tali='tali_kulit',sol='sol',naik=.052,silang=4,lebar=.0042):      # sandal tentara: banyak tali, terbuka di jari, bersol tebal
    s.sandal(nm=nm,tali=tali,sol=sol,naik=naik,silang=silang,lebar=lebar,tebal=.0026,n=7000); T,L=s.tungkai(yA+naik+.006,yA-.006,.0032)
    def f(K2):
        for x in(.006,.026): a=np.linspace(0,2*np.pi,49)[:-1]; p=T(a,0*a+x); K2.pipa(f'{nm}__{tali}',p,.0028,True,ns=6)
        for a0 in(0.,): x=np.linspace(.002,min(L-.004,.050),9); K2.pipa(f'{nm}__{tali}',T(0*x+a0,x,.0014),.0026,ns=6)
    s.tiap_kaki(f); return s
Zirah.caligae=_caligae
# ---------------- pelapis tebal, manica, dan galerus ----------------
def _bantalan_kaki(s,nm='bantalan',bahan='linen',y0=-.80,y1=-1.49,tebal=.010,gel=.034,tali=None,n=14000,sisi=0,nt=9):
    """kain tebal berlapis yang membungkus tungkai, diikat tali mendatar. sisi: 0 dua kaki, 1 kiri, -1 kanan"""
    s.selubung_kaki(nm,bahan,atas=y0,bawah=y1,tebal=tebal,naik=tebal*.35,gel=gel,n=n)
    if tali:
        T,L=s.tungkai(y0-.010,y1+.010,.0024); a=np.linspace(0,2*np.pi,49)[:-1]; K2=Kaku(); [K2.pipa(f'{nm}__{tali}',T(a,0*a+x),.0026,True,ns=5) for x in np.linspace(.01,L-.01,nt)]
        for n_,m in K2.hasil().items(): (sisi>=0) and s.K.tambah(n_,m); (sisi<=0) and s.K.tambah(n_,cermin([m])[0])
    if sisi: s.satu_sisi((nm+'__',),sisi)
    return s
def _manica_kain(s,nm='lengan',bahan='linen',s0=.050,s1=None,n=13,tebal=.0050,sisi=-1,tali='tali_kulit',naik=.0015,tangan=False):
    """pelindung lengan dari kain berlapis dengan jahitan melingkar; sisi -1 kanan, 1 kiri, 0 dua-duanya"""
    s1=ALL-.018 if s1 is None else s1; s.gelang_lengan(nm,bahan,s0,s1,n,sudut=179.5,teb=tebal,naik=naik,tumpang=1.02,cembung=.0042,kembang=.0,nu=37,nv=7)
    if tali: s.gelang_lengan(nm,tali,s0+(s1-s0)/n*.90,s1+(s1-s0)/n*.90,n,sudut=179.5,teb=.0022,naik=naik+tebal*.78,tumpang=.16,cembung=.0006,kembang=0.,nu=33,nv=3)
    if tangan: s.lembar_tangan(nm+'2',bahan,sisi=sisi or -1,L=.050,w=.034,angkat=tebal*.5)
    if sisi: s.satu_sisi((nm+'__',),sisi)
    return s
def _manica_logam(s,nm='lengan',bahan='perunggu',s0=.040,s1=None,n=22,sisi=-1,teb=.0012,naik=.0045,tali='tali_kulit',kembang=.006,sudut=150):
    """manica dari bilah logam melengkung bertumpuk, terbuka di sisi dalam lengan"""
    s1=ALL-.020 if s1 is None else s1; s.gelang_lengan(nm,bahan,s0,s1,n,sudut=sudut,teb=teb,naik=naik,tumpang=1.38,kembang=kembang,balik=True)
    if sisi: s.satu_sisi((nm+'__',),sisi)
    return s
def _galerus(s,nm='bahu',bahan='perunggu',tinggi=.125,lebar=.115,turun=.105,mekar=.045,tepi=None,tali='tali_kulit',relief=None,sisi=1):
    """pelindung bahu gladiator berjaring: lembar melengkung di bahu kiri yang menjulang di samping leher"""
    U=np.minimum(s.B,s.L); f,_=s.jalan_lengan(); a=np.linspace(-1,1,33); b=np.linspace(0,1,37); hh=np.linspace(0,turun,15); R=[]
    for x in hh: c=f(x+.004); t=u_(f(x+.004,1)); u=u_(np.array([1.,.25,0])-t*(t@np.array([1.,.25,0]))); w=np.cross(t,u); d=np.cos(a*W(78))[:,None]*u+np.sin(a*W(78))[:,None]*w; r=radius(U,s.lo,s.h,np.broadcast_to(c,d.shape),d,.16); R.append(c+d*(N.gaussian_filter1d(np.maximum(r,np.median(r)*.9),2.,mode='nearest')+.0065)[:,None])
    R=np.array(R); g=RG((hh,a),R,bounds_error=False,fill_value=None); up=R[0]; cu=up.mean(0); ke=u_(np.array([.55,.83,0])); n_=u_(np.array([1.,.20,0]))
    def F(p,q):      # q 0 = tepi bawah di lengan, 1 = tepi atas yang mekar
        p,q=KET(p,q); y=q*(turun+tinggi)-turun; bw=g(np.stack([np.clip(-y,0,turun),p],-1)); e=np.clip(y/tinggi,0,1); k=1-.30*e*np.abs(p)**2; at=g(np.stack([0*y,p],-1)); at=at+np.array([0,1.,0])*(e*tinggi*k)[...,None]+n_*(mekar*e**1.5+.012*np.sin(np.pi*e))[...,None]; at[...,2]=at[...,2]*(1+.18*e); return np.where((y>0)[...,None],at,bw)+(u_(n_)*(relief(p,q) if relief else 0*p)[...,None])
    K2=Kaku(); lu=lambda Q:(Q-[.03,-.22,-.03]); G=pelat_tepi(K2,nm,F_kotak(F),0.,lu,bahan,nu=41,nv=47,sudut=(.06,.05),teb=.0016,gulung=.0026,jns_gulung=tepi)
    if sisi<0: K2_=Kaku(); [K2_.tambah(nj,cermin([m])[0]) for nj,m in K2.hasil().items()]; K2=K2_
    B_=bobot_titik(np.atleast_2d((SH+AF1*.05)*[sisi,1,1]))
    for nj,m in K2.hasil().items(): s.J[nj]=tuple(m[:3])+(np.zeros((len(m[0]),2)),); s.W[nj]=np.repeat(B_[None] if B_.ndim==1 else B_,len(m[0]),0)
    s.Fg=G
    ed=sorted([np.asarray(F(np.array([p_]),np.array([turun*q_/(turun+tinggi)]))).reshape(3)*[sisi,1,1] for p_ in(-.97,.97) for q_ in(.80,)],key=lambda r:r[2])
    if tali: s.tali_silang(nm,tali,[ed[1].tolist(),(ed[1]*.55+np.array([.060*sisi,-.285,.135])*.45+[0,0,.012]).tolist(),[.060*sisi,-.285,.13],[-.060*sisi,-.345,.13],[-.155*sisi,-.400,.03],[-.150*sisi,-.400,-.06],[-.02*sisi,-.330,-.14],[.085*sisi,-.285,-.135],(ed[0]*.6+np.array([.085*sisi,-.285,-.135])*.4-[0,0,.010]).tolist(),ed[0].tolist()],w=.0090)
    if tali:      # sambungan dari ujung tali di dada dan punggung ke tepi pelindung, tetap di luar bahu
        V=np.asarray(s.K.hasil()[f'{nm}__{tali}'][0],float); gr=np.gradient(U,s.h); sm=lambda A_,P:sampel(np.asarray(A_,np.float32),s.lo,s.h,P)
        for q_ in(ed[0],ed[1]):
            v=V[np.argmin(np.linalg.norm(V-q_,axis=1))]; D=V[np.linalg.norm(V-v,axis=1)<.034]; ar=np.linalg.svd(D-D.mean(0))[2][0]; ar=ar*np.sign(ar@(q_-D.mean(0))); ws=np.linalg.svd(D-D.mean(0))[2][1]; D=D[np.linalg.norm(D-v,axis=1)<.0215]; m_=D@ar; lb_=D@ws; pa,pb=[D[k_][np.argmax(m_[k_])] for k_ in(lb_>lb_.max()-.002,lb_<lb_.min()+.002)]; c0=(pa+pb)/2; w0=u_(pa-pb); e_=np.linspace(0,1,25)[:,None]; l_=np.linalg.norm(q_-c0)
            P=(1-e_)**3*(c0-ar*.004)+3*(1-e_)**2*e_*(c0+ar*l_*.35)+3*(1-e_)*e_**2*(c0*.35+q_*.65)+e_**3*q_
            for _ in range(12):
                d=sm(U,P); ng_=u_(np.stack([sm(a,P) for a in gr],1)); P=P+ng_*np.maximum(.0025-d,0)[:,None]*np.clip(e_*6,0,1); P[1:-1]=N.gaussian_filter1d(P,1.2,axis=0,mode='nearest')[1:-1]
            tg=u_(np.gradient(P,axis=0)); ng_=u_(N.gaussian_filter1d(np.stack([sm(a,P) for a in gr],1),3.,axis=0,mode='nearest')); wn=u_(np.cross(tg,ng_)); wn=wn*np.sign((wn@w0).sum()); b_=np.clip(e_/.6,0,1)**2; wv=w0*(1-b_)+wn*b_; wv=u_(wv-tg*(wv*tg).sum(1,keepdims=True)); s.K.isi(f'{nm}__{tali}',[Sj.pita(P,wv,.0026,.0089)])
    return s
def F_kotak(F): return lambda a,b:F(a,(np.asarray(b,float)+1)/2)
Zirah.bantalan_kaki=_bantalan_kaki; Zirah.manica_kain=_manica_kain; Zirah.manica_logam=_manica_logam; Zirah.galerus=_galerus
# ---------------- tanda jasa ----------------
def _medali(s,nm='medali',tali='tali_kulit',logam='perunggu_timah',kol=(-.062,0,.062),baris=(-.285,-.345,-.405),r=.0235,w=.0052,gambar=('cakram',),y0=-.215,y1=-.470,torques=True,bahu=True,logam2='kuningan',sisi=82):
    """jalinan tali kulit di dada dengan cakram perak atau perunggu, dan sepasang torques di bahu"""
    F=s.muka_badan(1); G=lambda x,y,o=0.:(lambda P:P)(F(x,y,o)); K=s.K; U=np.linspace(0,1,41)
    def jalur(P,ax):
        P=np.array(P); z=N.gaussian_filter1d(np.maximum(P[:,2],N.maximum_filter1d(N.gaussian_filter1d(P[:,2],3,mode='nearest'),3)),1.5,mode='nearest'); P[:,2]=z; K.isi(f'{nm}__{tali}',[Sj.pita(P,np.repeat([ax],len(P),0),.0024,w)])
    for x in kol: y=y0+(y1-y0)*U; jalur(G(x*(1+.25*np.clip((y+.30)/.085,0,1)),y,.0022),[1.,0,0])
    for y in baris: x=np.linspace(min(kol)*1.35,max(kol)*1.35,41); jalur(G(x,0*x+y,.0026),[0,1.,0])
    T=TabungBadan(np.minimum(s.B,.2),s.lo,s.h,s.CZ,y1-.03,-.14,.0024,None,None,halus=(2.,2.))
    for y in(baris[0],baris[-1]): t=np.linspace(W(35),W(325),61); P=T(t,0*t+y); K.isi(f'{nm}__{tali}',[Sj.pita(P,np.repeat([[0,1.,0]],61,0),.0024,w)])
    k=0
    for y in baris:
        for x in kol: p=G(np.array([x]),np.array([y]),0.)[0]; q=[G(np.array([x+dx]),np.array([y+dy]),0.)[0] for dx,dy in((.016,0),(-.016,0),(0,.016),(0,-.016))]; n_=u_(np.cross(q[0]-q[1],q[2]-q[3])); n_=n_*np.sign(n_[2]); z=max(((a-p)@n_) for a in q); _phalera(K,f'{nm}__{logam}',p+n_*(z+.0036),n_,r,gambar[k%len(gambar)],f'{nm}__{logam2}'); k+=1
    if bahu:
        for sg in(1,-1): s.tali_silang(nm,tali,[[sg*kol[-1]*1.25,y0-.005,.12],[sg*.090,-.165,.045],[sg*.098,-.135,-.03],[sg*.085,-.190,-.10],[sg*.070,baris[0]-.01,-.13]],w=w*1.1)
    if torques:
        for sg in(1,-1): t=np.linspace(.45,2*np.pi-.45,33); c=G(np.array([sg*.088]),np.array([-.262]),0.)[0]; R=.032; q=np.stack([c[0]+R*np.sin(t+np.pi)*-1,c[1]+R*np.cos(t+np.pi)*-1.],1); P=F(q[:,0],q[:,1],.0085); P[:,2]=np.maximum(N.gaussian_filter1d(P[:,2],5,mode='nearest'),P[:,2]-.002); K.pipa(f'{nm}__{logam2}',P,.0048*(1+.10*np.sin(t*22)),ns=8); [K.bola(f'{nm}__{logam2}',z,.0075,(1,1,1),2) for z in(P[0],P[-1])]
    return s
def _phalera(K,nm,p,n_,r,gambar='cakram',nm2=None):      # cakram bercincin dengan kepala, singa, atau mawar timbul di tengah
    n_=u_(n_); u=u_(np.cross([0,1.,0],n_)); v=np.cross(n_,u); R=np.stack([u,n_,np.cross(u,n_)],1); bubut(K,nm,[-.0016,-.0014,.0014,.0026,.0018,.0016,.0036,.0040],[.0003,r*.99,r,r*.93,r*.84,r*.66,r*.30,.0003],36,R=R,T=p); a=np.linspace(0,2*np.pi,25)[:-1]; K.pipa(nm,p+n_*.0022+r*.72*(np.cos(a)[:,None]*u+np.sin(a)[:,None]*v),.0011,True,ns=5); q=lambda x,y,z:p+u*x*r+v*y*r+n_*z
    if gambar in('kepala','singa','medusa'):
        K.bola(nm,q(0,.02,.0042),r*.34,(1,1.25,.55),2); K.bola(nm,q(0,-.04,.0042+r*.16),r*.07,(1,1.9,1),1); [K.bola(nm,q(sx*.13,.10,.0042+r*.135),r*.045,(1.3,.8,.7),1) for sx in(1,-1)]
        for i in range(13 if gambar!='kepala' else 9): t=-2.1+4.2*i/(12 if gambar!='kepala' else 8); K.pipa(nm,np.array([q(.30*np.sin(t),.04+.38*np.cos(t),.0045),q(.46*np.sin(t),.04+.54*np.cos(t),.0045),q(.56*np.sin(t+.15),.04+.62*np.cos(t+.15),.0036)]),[r*.075,r*.085,r*.03],ns=6)
    elif gambar=='mawar':
        for i in range(8): t=i*np.pi/4; K.bola(nm,q(.30*np.cos(t),.30*np.sin(t),.0040),r*.15,(1,1,.5),1)
        K.bola(nm,q(0,0,.0046),r*.13,(1,1,.9),2)
    else: K.bola(nm,q(0,0,.0040),r*.20,(1,1,.8),2)
Zirah.medali=_medali
# ---------------- tunik dan jubah ----------------
def _tunika(s,nm='tunik',bahan='wol_tunik',hem=-.99,lengan=.20,ikat=-.605,**k):
    """tunik wol lebar setinggi lutut, lengannya jatuh sampai dekat siku"""
    return s.baju(nm,bahan,hem=hem,leher=-.130,lengan=lengan,**{**dict(longgar=.005,lengan_prof=[(0,.006),(max(lengan,.05),.020)],kibar=.050,lipat=.027,ikat=ikat,leher_lebar=.0),**k})
Zirah.tunika=_tunika
def _brakae(s,nm='celana',bahan='wol_celana',bawah=-1.20,**k): return s.celana(nm,bahan,bawah=bawah,**{**dict(prof=((-.72,.005),(-.95,.006),(-1.10,.004),(-1.20,.0015),(-1.55,.0012)),n=11000),**k})      # celana sebetis
Zirah.brakae=_brakae
def _sagum(s,nm='jubah',bahan='wol_jubah',y1=-1.12,geser=-66,bros='perunggu_terang',jenis='bundar',lebar=70.,lipat=.016,halus=True,**k):
    """mantel persegi yang dikancing di bahu kanan"""
    f=s.jubah_mulus if halus else s.jubah; return f(nm,bahan,y1=y1,geser=geser,bros=bros,bros_jenis=jenis,lebar=lebar,lipat=lipat,**k)
Zirah.sagum=_sagum
# ---------------- sisik dan bingkai ----------------
def _squamata(s,nm='zirah',bahan='sisik',y0=-.800,w=.026,h=.036,lengan=.12,alas='alas_sisik',hem=None,tepi=None,**k):
    """baju sisik berlengan pendek di atas alas kain"""
    if alas: s.baju(nm,alas,hem=(hem or y0-.006),leher=-.142,lengan=lengan+.012,tebal=.0042,jarak=.0010,longgar=.002,lengan_prof=[(0,.003),(lengan+.012,.005)],kibar=.024,lipat=.006,nl=6,ikat=-.60,cekik=.002,n=13000,tepi=tepi,tepi_w=.007,tepi_di=('hem','lengan'))
    s.badan_lempeng(nm,bahan,y0,-.146,w=w,h=h,**{**dict(nt=3,step=h*.56,lengan_batas=.196,min_=3,leher=lambda p:p[:,1]<-.140-.28*np.clip(p[:,2],-.05,1)),**k}); s.lengan_lempeng(nm,bahan,s0=-.100,s1=lengan+.010,w=w*.95,h=h*.92,step=h*.50,nt=3); s.tambah_medan((f'{nm}__{bahan}',)); return s
Zirah.squamata=_squamata
def _pelat_dada_sisik(s,nm,logam,x=.030,y0=-.190,y1=-.300,hias=None):      # dua pelat kecil bergambar yang mengancing bukaan dada baju sisik
    F=s.muka_badan(1); a=np.linspace(-1,1,13); b=np.linspace(0,1,17)
    for sg in(1,-1):
        G=lambda u,v,o=0.:(lambda u,v,o:(lambda P:P)(F(sg*(.0015+(u+1)/2*x*(1+.25*v)),y0+(y1-y0)*v-.012*((u+1)/2)**2*v,.0024+o)))(*KET(u,v,o)); s.K.lembar(f'{nm}__{logam}',G,a,b,0.,.0014,lambda Q:0*Q+[0,0,1.]); e=np.linspace(0,1,15); q=np.linspace(-1,1,9); s.K.pipa(f'{nm}__{logam}',np.concatenate([G(q,0*q),G(0*e+1,e)[1:],G(q[::-1],0*q+1)[1:],G(0*e-1,1-e)[1:-1]])+[0,0,.0012],.0014,True,ns=6); hias and hias(s.K,f'{nm}__{logam}',G,sg)
        paku(s.K,f'{nm}__{logam}',G(np.array([-.6,-.6]),np.array([.25,.75]),.0014),[[0,0,1.]],.0034,.0026)
    return s
Zirah.pelat_dada_sisik=_pelat_dada_sisik
# ---------------- bagian kecil yang sering dipakai ----------------
def _sepatu_tali(s,nm='sepatu',bahan='kulit_sepatu',tinggi=.085,tali='tali_kulit',n=4,tepi='tepi_sepatu',**k):      # sepatu kulit bertali silang di punggung kaki
    s.sepatu(nm,bahan,tinggi=tinggi,tepi=tepi,**k); y1=max(yA+.004,yF+.085); y0=yF+max(tinggi,.10)-.010
    for sg in(1,-1):
        T_,L_=s.tungkai(y0,y1-.012,.0014)
        for i in range(n if tinggi>.095 else 2): x=.006+i*.015; a=np.linspace(-.44,.44,9); s.K.pipa(f'{nm}__{tali}',T_(a,np.clip(x+.016*a*(1 if i%2 else -1),.0,L_))*[sg,1,1],.0017,ns=5)
    return s
Zirah.sepatu_tali=_sepatu_tali
def kotak_kain(Z,f,dasar,garis,n=6,w=768,jenis='kotak',seed=2):      # gambar kain bermotif petak; garis = daftar (letak 0..1, lebar 0..1, warna)
    im=Image.new('RGB',(w,w),dasar); px=np.asarray(im).astype(float); u=(np.arange(w)+.5)/w*n%1; H_=px.copy()
    for a,b,c in garis:
        c=np.array([int(c[i:i+2],16) for i in(1,3,5)],float); k=(u>=a)&(u<a+b); px[:,k]=px[:,k]*.45+c*.55; H_[k,:]=H_[k,:]*.45+c*.55
    q=(px+H_)/2; g=np.random.default_rng(seed).normal(0,4,(w,w,1)); yy,xx=np.mgrid[:w,:w]; q=q+g+4*(((xx//3+yy//3)%2)*2-1)[...,None]; Image.fromarray(np.clip(q,0,255).astype('u1')).save(AS(Z)+f,quality=88); return f
def mantel(Z,nm='jubah',bahan='wol_jubah',y1=-1.14,geser=-72,bros=None,jenis='busur',**k): return Z.jubah_mulus(nm,bahan,y1=y1,geser=geser,bros=bros,bros_jenis=jenis,**{**dict(ruang=.016,lipat=.016),**k})
def _bot_jari(s,nm='bot',bahan='kulit_bot',tinggi=.26,buka=.66,tali='tali_kulit',tepi='tepi_sepatu',sol='sol',jari_jadi=True,**k):
    """sepatu bot perwira yang ujungnya terbuka: jari kaki terlihat di atas sol"""
    s.sepatu(nm,bahan,tinggi=tinggi,tepi=tepi,**k); z0,L=_ujung_kaki(s); zb=z0+L*buka; q=f'{nm}__{bahan}'; m=s.J[q]; V=np.asarray(m[0],float); U=np.asarray(m[3],float) if len(m)>3 else np.zeros((len(V),2)); W0=s.W.get(q); g=lambda P:np.maximum(zb-.010*np.cos((np.abs(P[:,0])-.11)*40)-P[:,2],(yF+.004)-P[:,1]); V,N_,B,U,F=_iris_medan(V,np.asarray(m[1],float),np.asarray(W0,float) if isinstance(W0,np.ndarray) else np.zeros((len(V),2)),U,np.asarray(m[2]).reshape(-1,3),g); s.J[q]=(V,u_(N_),F,U); isinstance(W0,np.ndarray) and s.W.__setitem__(q,B); s.W.pop('_kaki',None); return zb
def _ujung_kaki(s): V=np.asarray(MANEKIN['manekin'][0]); q=V[V[:,1]<yF+.03][:,2]; return float(q.min()),float(q.max()-q.min())
Zirah.bot_jari=_bot_jari
def _pektoral(s,nm='zirah',logam='perunggu_terang',alas='kulit',w=.115,y0=-.222,y1=-.450,bahu=.030,x=.066,rusuk=True,tebal=.0015):
    """pelindung dada persegi: pelat depan dan belakang di atas alas kulit, dua pita bahu dan satu pita keliling di bawah ketiak"""
    s.pita_badan(nm,logam,-.325,-.385,off=.0015,teb=.0012); s._tambah_lapis([m for n,m in s.K.hasil().items() if n.startswith(nm+'__')]); s._lidah_bahu(nm,logam,x=x,lebar=bahu,y0=-.300,a0=12,a1=166,teb=.0014,naik=.0030,kaku=.6,bentuk=lambda e:1-.12*np.sin(e*np.pi),gulung=logam)
    for t0,a,b in((0.,y0,y1),(180.,y0+.020,y1+.020)):
        s.lempeng_badan(nm,alas,lambda v:w+.010+0*v,a+.010,b-.010,t0=t0,ruang=.0072,teb=.0022,tepi=.0016,halus=(8.,9.)); s.lempeng_badan(nm,logam,lambda v:w+0*v,a,b,t0=t0,ruang=.0098,halus=(8.,9.),teb=tebal,tepi=.0020,relief=(lambda x,v:.0014*np.exp(-((np.maximum(np.abs(x)/w,np.abs(2*v-1))-.86)/.025)**2)) if rusuk else None)
    F=s.muka_badan(1); [paku(s.K,f'{nm}__{logam}',p[None],[[0,.1,1.]],.0042,.0026) for sg in(1,-1) for p in[F(np.array([sg*x]),np.array([y0-.014]),.0105)[0]]]; s.tambah_medan((nm+'__',)); return s
Zirah.pektoral=_pektoral
def _selempang(s,nm='selempang',bahan='kain_selempang',y=-.490,w=.018,lengkung=.050,ujung=.11,tebal=.0040):
    """pita kain perwira di bawah dada: dua lengkung yang diselipkan dan simpul di tengah"""
    s.sabuk(nm,bahan,y=y,w=w,tebal=tebal,ujung=0); F=s.muka_badan(1); ax=np.array([1.,0,0])
    for sg in(1,-1):
        e=np.linspace(0,1,24); x=sg*(.004+.088*e); yy=y-lengkung*np.sin(np.pi*e)**.9-.004; Q=F(x,yy,tebal+.0030); Q[:,2]=np.maximum(N.gaussian_filter1d(Q[:,2],3,mode='nearest'),Q[:,2]-.001); t=u_(np.gradient(Q,axis=0)); s.K.isi(f'{nm}__{bahan}',[Sj.pita(Q,u_(np.cross(t,np.array([0,0,1.]))),.0030,w*.62)])
        e=np.linspace(0,1,12); x=sg*(.096+.010*e); yy=y-.006-ujung*e; Q=F(x,yy,tebal+.0022+.004*np.sin(e*4)); s.K.isi(f'{nm}__{bahan}',[Sj.pita(Q,np.repeat([ax],12,0),.0024,w*.60)])
    p=F(np.zeros(1),np.array([y]),tebal+.006)[0]; s.K.bola(f'{nm}__{bahan}',p,w*.85,(1.1,.95,.55),2); [s.K.pipa(f'{nm}__{bahan}',p+np.array([[sg*.002,0,.004],[sg*.022,.012,.007],[sg*.034,.0,.005],[sg*.020,-.008,.006],[sg*.002,-.001,.004]]),.0050,ns=7) for sg in(1,-1)]; return s
Zirah.selempang_kain=_selempang
def pendek_sarung(KP,nm='pedang',LB=.50,lb=None,sarung='kulit_sarung',besi='besi_tempa',kayu='kayu_gagang',gelang=(.075,.165)):      # gladius hispaniensis dalam sarung berbingkai besi dengan empat gelang
    return gladius(KP,'hispaniensis',nm,sarung=sarung,logam=besi,kayu=kayu,tulang=kayu,hias=False,LB=LB,rangka=True)
