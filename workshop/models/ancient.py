# Bagian yang dipakai bersama zirah Timur Tengah: badan bersisik, lengan bersisik, sabuk dan selempang yang kencang, rok lilit, rumbai, perisai bundar, tombak, busur, tabung panah, dan penyusunan akhir.
# Dijalankan dari toolkit.py tiap paket dengan exec sesudah assemble.py, lamellar.py, dan garments.py.
from scipy.spatial import ConvexHull
pi=np.pi
def halus01(x): x=np.clip(x,0,1); return x*x*(3-2*x)
def sq_(v,p): return np.sign(v)*np.abs(v)**p
# ---------------- zirah bersisik ----------------
def sisik_badan(K,R,nm,SB,kolom,baris_bawah,baris_atas,tumpang=.45,dasar=.0010,leher_turun=.004,XD=None,bb=1,sela=0.,bahan=None,**kw):
    """sisik mengelilingi badan. SB: s tepi bawah (negatif), baris_bawah: jumlah baris di bawah ketiak, baris_atas: di atasnya. kolom: jumlah sisik keliling badan. tumpang: bagian sisik yang tertutup baris di atasnya. sela: lebar belahan depan (kolom). bahan(k,i,c): akhiran nama bahan tiap sisik"""
    XD=R.XT-.05 if XD is None else XD; lw=14/kolom; atr=dict(bawah_luar=True,A=.0012,V=.0022,teb=.0011,cembung=.0008,ol=.10,nu=3,nv=4,rusuk=(0,1,0,1))|kw; hb=-SB/baris_bawah; ht=max(float(R.BA[0].max()),float(R.BA[1].max()))/baris_atas; n_=0
    for k in(0,1):
        L=[(SB+hb*i,hb,None) for i in range(baris_bawah)]+[(ht*i,ht,XD) for i in range(baris_atas+1)]
        for i,(s1,h_,bt) in enumerate(L):
            C=-3.5+lw*(np.arange(kolom//2)+.5+(.5*(i%2) if sela==0 else 0)); C=np.where(C>3.5,C-7,C); at=np.full(len(C),s1+h_*(1+tumpang)); m=np.ones(len(C),bool)
            if bt is not None: at=np.minimum(at,R.ba(k,C)-(leher_turun if k==0 else .002)); m=(np.abs(C)<bt)&(at-s1>h_*.30)
            elif s1+h_*(1+tumpang)>.0: at=np.where(np.abs(C)>XD-lw*.5,np.minimum(at,.003),at)
            if sela and k==0: m&=np.abs(C)>sela/2+lw*.4
            n_+=int(m.sum()); g=np.array([(bahan(k,i,c) if bahan else '') for c in C])
            for b in np.unique(g): q=m&(g==b); q.any() and lamela(K,nm+b,lambda c,s,k=k:R.F(k,c,s),lambda c,s,k=k:R.N(k,c,s),C[q],lw,at[q],np.full(q.sum(),s1),dasar=dasar,bb=bb,**atr)
    return n_
def sisik_lengan(K,B,nm,panjang,baris,kolom,mulai=.004,dasar=.0046,tumpang=.45,alas='zirah__kulit_dalam',tepi=None,r_tepi=.0032,bahan=None,**kw):
    """lengan pendek bersisik pada permukaan Bahu B"""
    cs=np.linspace(-.99,.99,41); e=np.linspace(mulai,panjang,baris+1); C,lw=deret(-.985,.985,0,kolom); atr=dict(bawah_luar=True,A=.0012,V=.0022,teb=.0011,cembung=.0008,ol=.10,nu=3,nv=4,rusuk=(0,1,0,1))|kw
    if alas: relief_(K,alas,B.F,B.N,cs,np.linspace(0,panjang+.003,18),dasar-.0024,.0020)
    for i in range(baris): lamela(K,nm+(bahan(i) if bahan else ''),B.F,B.N,C,lw,0*C+max(e[i]-(e[1]-e[0])*tumpang,.001),0*C+e[i+1],dasar=dasar,bb=1,**atr)
    if tepi: q=np.concatenate([di_permukaan(B.F,B.N,cs,0*cs+.001,dasar),di_permukaan(B.F,B.N,0*e+.99,e,dasar)[1:],di_permukaan(B.F,B.N,cs[::-1],0*cs+panjang+.003,dasar)[1:],di_permukaan(B.F,B.N,0*e-.99,e[::-1],dasar)[1:-1]]); tepi_pipa(K,tepi,q,r_tepi,halus=.8)
    return baris*kolom
def sisik_rok(K,RK,nm,y0,y1,baris,kolom,dasar=.0012,naik=.0008,tumpang=.40,t0=-pi/2,bahan=None,**kw):
    """baris sisik pada permukaan Rok RK; baris atas menindih baris bawah"""
    e=np.linspace(y0,y1,baris+1); lw=2*pi/kolom; h=(y0-y1)/baris; atr=dict(bawah_luar=True,A=.0012,V=.0022,teb=.0011,cembung=.0008,ol=.10,nu=3,nv=4,rusuk=(0,1,0,1))|kw
    for i in range(baris): C=t0+lw*(np.arange(kolom)+.5+.5*(i%2)); lamela(K,nm+(bahan(i) if bahan else ''),RK.F,RK.N,C,lw,0*C+e[i]+(h*tumpang if i else 0),0*C+e[i+1],dasar=dasar,bb=1,**atr)
    return baris*kolom
def medan_rok(R,YB,kaki='luar_bawah.npz',bawah=-1.25):
    """medan gabungan badan zirah, jubah, dan kaki untuk kelas Rok: hasil (F,lo,h)"""
    q=np.load(SINI+'luar_atas.npz'); lo,h=q['lo'],float(q['h']); n=q['bdn'].shape; loB=np.array([lo[0],lo[1]-np.ceil(max(lo[1]-(bawah-.03),0)/h)*h,lo[2]]); FB=np.full((n[0],int(round((YB+.10-loB[1])/h)),n[2]),.2,F4)
    def campur(A_,l_):
        i=np.rint((l_-loB)/h).astype(int); j=np.maximum(-i,0); i=np.maximum(i,0); m=[min(A_.shape[k]-j[k],FB.shape[k]-i[k]) for k in range(3)]
        if min(m)>0: w=tuple(slice(i[k],i[k]+m[k]) for k in range(3)); FB[w]=np.minimum(FB[w],A_[tuple(slice(j[k],j[k]+m[k]) for k in range(3))])
    yy=lo[1]+h*np.arange(n[1])
    if R is not None: campur(np.where(yy[None,:,None]>YB-.006,R.bz,.2).astype(F4),lo)
    campur(q['bdn'],lo)
    if kaki and os.path.exists(SINI+kaki): b=np.load(SINI+kaki); campur(b['kaki'] if 'kaki' in b else b['sp'],b['lo'])
    return FB,loB,h
def tepi_badan(K,R,nm,YB,r=.0042,off=.0026,leher=True,lengan=True):      # kelim kulit di leher, lubang lengan, dan tepi bawah badan zirah
    KZ=Kulit(np.minimum(R.zr,.2),R.lo,R.h); KB=Kulit(R.bz,R.lo,R.h)
    if leher: tepi_pipa(K,nm,KZ.tempel(R.garis_leher(),off,2),r,halus=1.2)
    if lengan:
        for sg in(1,-1): tepi_pipa(K,nm,KZ.tempel(R.garis_lengan(sg),off,2),r*.94,tutup=False,halus=1.2); tepi_pipa(K,nm,KB.tempel(R.garis_ketiak(sg,-.002),off,2),r*.92,tutup=False,halus=1.)
    a=np.linspace(0,2*pi,97)[:-1]; tepi_pipa(K,nm,R.cincin(0*a+YB-.002,a)+np.stack([np.sin(a),0*a,np.cos(a)],-1)*off,r,halus=1.5)
# ---------------- sabuk, selempang, rumbai ----------------
def lingkar(titik,p0,n,lebar,off=.0026,m=180,halus=2.,ikut=0.):
    """garis tertutup yang ditarik kencang mengelilingi titik-titik pada bidang lewat p0 berarah tegak lurus n. Hasil (garis, arah luar, panjang). ikut 0..1: seberapa jauh garis mengikuti cekungan"""
    n=u_(n); e1=u_(np.cross(n,[0,0,1.])); e2=np.cross(n,e1); q=np.asarray(titik)-p0; q=q[np.abs(q@n)<lebar/2+.0015]; Q=np.stack([q@e1,q@e2],1); g=Q[ConvexHull(Q).vertices]; c=g.mean(0)
    def rata(g): w=np.vstack([g,g[:1]]); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(w,axis=0),axis=1))]; t=np.linspace(0,s[-1],m+1)[:-1]; return np.stack([np.interp(t,s,w[:,i]) for i in(0,1)],1),s[-1]
    g,_=rata(g)
    if ikut: a=np.arctan2(*(Q-c).T); r=np.hypot(*(Q-c).T); ag=np.arctan2(*(g-c).T); rg=np.hypot(*(g-c).T); r1=np.array([(r[np.abs(np.angle(np.exp(1j*(a-t))))<.06]).max(initial=0) for t in ag]); r1=N.gaussian_filter1d(N.maximum_filter1d(np.where(r1>0,r1,rg),5,mode='wrap'),2,mode='wrap'); g=c+(g-c)*((rg*(1-ikut)+np.maximum(r1,rg*.8)*ikut)/rg)[:,None]
    g=N.gaussian_filter1d(g,halus,axis=0,mode='wrap'); g,_=rata(g); t=u_(np.roll(g,-1,0)-np.roll(g,1,0)); nn=np.stack([t[:,1],-t[:,0]],1); nn=nn*np.sign((nn*(g-c)).sum()); g=g+nn*off; L=np.linalg.norm(np.roll(g,-1,0)-g,axis=1).sum()
    return p0+g[:,:1]*e1+g[:,1:]*e2,nn[:,:1]*e1+nn[:,1:]*e2,L
def sabuk(K,nm,c,nn,lebar,teb=.0026,dalam=0.):      # pita tertutup; hasil f(i,b), fn(i,b) dengan i 0..m
    return pita_di(K,nm,np.vstack([c,c[:2]]),np.vstack([nn,nn[:2]]),lebar/2,teb,dalam)
def awan_titik(*L,h=.004,buang=None): P_=np.concatenate([titik_permukaan(m[0],m[2],h) for m in L]); return P_ if buang is None else P_[~buang(P_)]
def rumbai(K,nm,P_,N_,panjang,r=.0017,ns=4,acak=.12,turun=(0,-1.,0),seed=3,ikat=True):      # rumbai pendek di sepanjang garis P_ dengan arah luar N_
    g=np.random.default_rng(seed); d=np.asarray(turun,float)
    for p,n in zip(P_,N_): L=panjang*(1+g.uniform(-acak,acak)); s=g.normal(0,.0016,2); K.pipa(nm,np.array([p+d*-.002+n*.0008,p+d*L*.45+n*.0022+[s[0]*.5,0,s[1]*.5],p+d*L+n*.0016+[s[0],0,s[1]]]),np.array([r*(.75 if ikat else 1),r,r*.8]),ns=ns)
def garis_kelim(y,n=120,f='luar_atas.npz',k='jk',CZ=-.015,rmaks=.45):      # garis keliling kain pada tinggi y dan arah luarnya
    q=np.load(SINI+f); a=np.linspace(0,2*pi,n+1)[:-1]; d=np.stack([np.sin(a),0*a,np.cos(a)],1); r=radius(q[k],q['lo'],float(q['h']),np.stack([0*a,0*a+y,0*a+CZ],1),d,rmaks); c=np.stack([0*a,0*a+y,0*a+CZ],1)+d*r[:,None]; t=u_(np.roll(c,-1,0)-np.roll(c,1,0)); nn=np.cross(t,[0,1.,0]); return c,nn*np.sign((nn*d).sum(1,keepdims=True)),a
# ---------------- rok lilit tanpa baju ----------------
def rok_lilit(nm,bahan,atas,bawah,mekar=.020,gelombang=.006,kali=9,rapat=.0070,tebal=.0070,segitiga=8000,tepi_bawah=None,lipit=0,belah=None,simpan_ke='luar_atas.npz',bahan_kelim=None,kelim=.02):
    """rok pendek dari pinggang ke paha atau lutut, kulit di atasnya terbuka. tepi_bawah(ang): perubahan tinggi kelim. lipit: jumlah lipit tegak. belah(ang,Y,X,Z): >0 dibuang"""
    with antre():
        m=irisan(bawah-.10,.02); g=m.g; X,Y,Z,dT,dA,no=m.X,m.Y,m.Z,m.dT,m.dA,m.no; del m; ang=np.arctan2(X,Z+.01); rk=g.S(g.tutup(np.maximum(dT,Y+.30),.150,.010,2,True),.010); w=halus01((-.60-Y)/.12); bas=g.S(dT,.006); bw=np.clip((-.66-Y)/max(-.66-bawah,.05),0,1.2)
        if lipit: lp=np.abs((((ang+.02*no)*lipit/(2*pi))%1)-.5)*2
        else: lp=np.sin(ang*kali+.9*no+.6*np.sin(ang*3))*.5+.5
        rk=jatuh_kain(g,rk.copy(),-.70)-mekar*bw-(gelombang*lp)*np.clip((-.62-Y)/.10,0,1); f=(bas*(1-w)+rk*w-rapat).astype(F4); f=g.S(f,.004); kb=bawah+(tepi_bawah(ang) if tepi_bawah else 0); bts=mx(Y-atas-.012*np.cos(ang),kb-Y)
        if belah: bts=np.maximum(bts,belah(ang,Y,X,Z))
        kain_(g,f'{nm}__{bahan}',mx(f,-(f+tebal),bts),segitiga)
        if bahan_kelim: kain_(g,f'{nm}__{bahan_kelim}',mx(f-.0018,-(f+tebal+.0004),bts-.0010,np.minimum(np.abs(kb+kelim/2-Y)-kelim/2,.2)),2600)
        np.savez(SINI+simpan_ke,jk=np.where(Y<atas+.01,f,.2).astype(F4),bdn=np.minimum(np.where(Y<atas,f,.2),dT-.002).astype(F4),lg=np.where(np.abs(X)>.12,dA-.002,.2).astype(F4),lo=g.lo,h=g.h)
# ---------------- perisai bundar ----------------
def cangkang(K,nm,RP,zf,off,sg,n=97,nr=32):      # muka (+z) atau belakang perisai bundar; uv lingkaran
    t=np.linspace(0,2*pi,n); r=np.r_[0,.012,np.linspace(.03,RP,nr)]; Z=zf(r); dz=np.gradient(Z,r); nn=np.stack([-dz,1+0*dz],1); nn/=np.linalg.norm(nn,axis=1)[:,None]; q=np.stack([r,Z],1)+nn*off; q[0,0]=0; S=np.stack([q[:,0][:,None]*np.sin(t),q[:,0][:,None]*np.cos(t),np.repeat(q[:,1][:,None],n,1)],-1); m=kisi(S); k=(m[1].reshape(S.shape)[...,2]).sum()*sg>0; m=m if k else (m[0],-m[1],m[2][:,::-1]); v=m[0]; K.tambah(nm,(v,m[1],m[2],np.stack([.5+v[:,0]/RP*.485,.5-v[:,1]/RP*.485],1)))
def gelang_perisai(K,nm,RP,r,z,tebal=1.,ns=9,n=96,pipih=1.): t=np.linspace(0,2*pi,n+1)[:-1]; K.pipa(nm,np.stack([RP*np.sin(t),RP*np.cos(t),0*t+z],1),r,True,ns=ns)
def pegangan_perisai(K,nm,RP,zk,zf,panjang=.60,r=.0115,lengkung=.018,ikat=None,y_ikat=.20,tebal=.012):      # palang tegak di belakang perisai dengan genggaman yang melengkung ke dalam tangan
    yb=np.linspace(-panjang/2,panjang/2,31); K.pipa(nm,np.stack([0*yb,yb,zk-lengkung*np.exp(-(yb/.16)**4)],1),r,ns=10)
    if ikat:
        for y0 in(-y_ikat,y_ikat):
            zb=float(zf(abs(y0)))-tebal
            for dy in(-.012,-.004,.004,.012): w=np.linspace(0,2*pi,17)[:-1]; K.pipa(ikat,np.stack([(r+.0030)*np.cos(w),y0+dy+0*w,(zk+zb)/2-.002+((zb-zk)/2+r+.003)*np.sin(w)],1),.0024,True,ns=5)
def masuk_bundar(RP,zf,tebal=.012,lebih=.012,palang=.014):      # fungsi masuk() untuk cari_pegangan: perisai bundar dengan palang tegak
    def masuk(L): x,y,z=L[:,0],L[:,1],L[:,2]; r=np.hypot(x,y); k=(r<RP+lebih)&(z<.45); return np.where(k,z-zf(np.minimum(r,RP))+tebal+.003,-1)
    return masuk
# ---------------- senjata ----------------
def mata_daun(K,nm,y0,L,w,t,rusuk=None,bentuk=None,nn=26):      # mata tombak berbentuk daun berpenampang belah ketupat, mulai y0 ke atas
    s=np.linspace(0,1,nn); b=bentuk or (lambda s:np.sin(pi*np.clip(s,0,1)**.62)**.85*(1-.12*s)); wb=np.maximum(w*b(.06+.94*s)*np.clip((1-s)/.06,0,1)**.5,.0005); tb=np.maximum(t*(1-.75*s),.0005); S=np.stack([np.stack([wb*np.cos(x),y0+L*s,tb*np.sin(x)],1) for x in np.arange(4)*pi/2],1)
    for i in range(4): g=np.stack([S[:,i],S[:,(i+1)%4]],1); m=kisi(g); c0=g.mean(1)*[0,1,0]; ok=(m[1]*((m[0]-np.repeat(c0,2,0)))).sum()>0; K.tambah(nm,m[:3] if ok else (m[0],-m[1],m[2][:,::-1]))
    if rusuk: K.pipa(nm,np.stack([0*s,y0-.01+(L*.86)*s,0*s],1),rusuk*(1-.6*s),ns=8)
def tombak(K,L,kayu,logam,mata=.24,w=.022,t=.0055,r=.0130,selongsong=.09,kaki=None,ikat=None,rusuk=.0042,bentuk=None):      # tombak tegak, ujung bawah di titik nol
    LT=L-mata-selongsong*.55; y=np.r_[0,.003,np.linspace(.01,LT,32)]; rr=r-.0022*y/LT; rr[0]=r*.6; balok(K,f'tombak__{kayu}',y,rr,rr,2.,nn=14); y=LT+np.array([-selongsong*.45,-selongsong*.44,0,selongsong*.35,selongsong*.58]); balok(K,f'tombak__{logam}',y,np.array([r-.0018,r+.0002,r-.0010,r*.66,r*.45]),np.array([r-.0018,r+.0002,r-.0010,r*.62,r*.40]),2.,nn=14); mata_daun(K,f'tombak__{logam}',LT+selongsong*.50,mata,w,t,rusuk,bentuk)
    if kaki: balok(K,f'tombak__{kaki}',np.array([0,.004,.03,.075,.078]),np.array([.0015,.0050,.0105,r+.0016,r+.0006]),np.array([.0015,.0050,.0105,r+.0016,r+.0006]),2.,nn=14)
    if ikat:
        for k in range(7): w_=np.linspace(0,2*pi,15)[:-1]; K.pipa(f'tombak__{ikat}',np.stack([(r-.0005)*np.cos(w_),LT-selongsong*.45-.006-.0040*k+.0006*np.sin(w_),(r-.0005)*np.sin(w_)],1),.0019,True,ns=5)
def anak_panah(K,nm,p,d,L,r=.0032,bulu=None,panjang_bulu=.11,lebar=.011,sisi=None):      # batang dari p ke arah d, bulu tiga helai dekat ujung
    d=u_(d); K.pipa(nm,np.stack([p+d*t for t in np.linspace(0,L,6)]),r,ns=6)
    if bulu:
        a=u_(np.cross(d,[.3,.2,1.])); b=np.cross(d,a); t=np.linspace(0,1,7)
        for i in range(3): e=np.cos(i*2.094)*a+np.sin(i*2.094)*b; h=lebar*np.sin(pi*np.clip(t*.86+.12,0,1))**.6; A=p+np.outer(L-.014-panjang_bulu*(1-t),d); G=np.stack([A+e*r*.5,A+e*(r*.5+h)[:,None]],1); q=np.cross(d,e); m=kisi(G); nq=m[:3] if (m[1]@q).sum()>0 else (m[0],-m[1],m[2][:,::-1]); K.tambah(bulu,(nq[0]+q*.0004,nq[1],nq[2])); K.tambah(bulu,(nq[0]-q*.0004,-nq[1],nq[2][:,::-1]))
def busur(K,nm,bentuk,r=(.0125,.0090),pipih=.75,tali=None,genggam=None,nock=None,n=61):      # busur di bidang yz dari titik kurva bentuk [(y,z)] dari bawah ke atas; z ke arah sasaran
    P_=np.asarray(bentuk,float); c=Cs(np.linspace(0,1,len(P_)),P_)(np.linspace(0,1,n)); t=np.linspace(-1,1,n); w=r[0]+(r[1]-r[0])*np.abs(t)**1.4; w=w*np.clip((1-np.abs(t))/.03,.35,1); T=u_(np.gradient(np.stack([0*t,c[:,0],c[:,1]],1),axis=0)); Nz=np.stack([0*t,-T[:,2],T[:,1]],1); a=np.linspace(0,2*pi,13); S=np.stack([0*t,c[:,0],c[:,1]],1)[:,None]+w[:,None,None]*(np.cos(a)[None,:,None]*np.array([1.,0,0])+pipih*np.sin(a)[None,:,None]*Nz[:,None]); m=kisi(S); ct=np.repeat(S.mean(1),13,0); K.tambah(nm,m[:3] if (m[1]*(m[0]-ct)).sum()>0 else (m[0],-m[1],m[2][:,::-1]))
    if tali: K.pipa(tali,np.array([[0,c[1,0],c[1,1]],[0,(c[1,0]+c[-2,0])/2,(c[1,1]+c[-2,1])/2],[0,c[-2,0],c[-2,1]]]),.0016,ns=5)
    if genggam:
        for y0 in np.arange(-.050,.0501,.0052): i=int(np.argmin(np.abs(c[:,0]-y0))); q=np.linspace(0,2*pi,15)[:-1]; K.pipa(genggam,np.array([0,c[i,0],c[i,1]])+(w[i]+.0010)*(np.outer(np.cos(q),[1.,0,0])+pipih*np.outer(np.sin(q),Nz[i])),.0027,True,ns=5)
    return c
def sandang(K,G,sg,arah,nol,y,zs,kt,lg,xs=(.150,.400),jarak=.0042,ideal=32,bobot=.0006,nama='benda',lantai=.12,dekat=None):
    """taruh benda G di sisi sg (1 kiri, -1 kanan) sedekat mungkin ke badan tanpa menyentuh pohon titik kt dan lengan lg. arah: [((miring,hadap),R)]; nol: titik G yang ditaruh pada tinggi y. Hasil (R,T)"""
    A=np.concatenate([titik_permukaan(m[0],m[2],.007) for m in G.values()]); ka=cKDTree(lg) if lg is not None else None; best=None
    for ket,R in arah:
        for zz in zs:
            for x in np.arange(xs[0],xs[1],.004):
                T_=np.array([sg*x,y,zz])-R@np.asarray(nol,float); Q=A@R.T+T_; d,_=kt.query(Q,distance_upper_bound=.05)
                if d.min()>jarak: break
            else: continue
            dl=np.minimum(ka.query(Q,distance_upper_bound=.2)[0],.2).min() if ka is not None else .2; low=Q[:,1].min(); n_=x+max(0,.016-dl)*25+max(0,yF+lantai-low)*5+abs(ket[0]-ideal)*bobot+(dekat(R,T_) if dekat else 0)
            if best is None or n_<best[0]: best=(n_,ket,zz,x,R,T_,dl,low)
    _,ket,zz,x,R,T_,dl,low=best; print(nama,'miring,hadap',ket,'z',zz,'x',round(x,3),'ke lengan mm',round(dl*1000,1),'terendah',round(low,3))
    for n,m in G.items(): K.tambah(n,putar(m,R,T_))
    return R,T_
def tali_antara(K,nm,p0,p1,kt,r=.0028,keluar=.008,CZ=-.015,n=22,jarak=.0042):      # tali dari p0 ke p1 yang didorong keluar dari titik kt
    mid=(p0+p1)/2; ar0=u_((mid-[0,0,CZ])*[1,0,1]); g=Cs(np.arange(3),np.array([p0,mid+ar0*keluar,p1]))(np.linspace(0,2,n)); i=np.arange(n)
    for _ in range(25): d=kt.query(g)[0]; g=g+u_((g-[0,0,CZ])*[1,0,1])*(N.gaussian_filter1d(np.maximum(jarak-d,0)*(i>2)*(i<n-3),1.2)*.9)[:,None]
    K.pipa(nm,g,r,ns=6); return g
def gelung(K,nm,c,n,t,rt,rn,r=.0024,ns=6): w=np.linspace(0,2*pi,17)[:-1]; K.pipa(nm,c+np.outer(np.cos(w)*rt,t)+np.outer(np.sin(w)*rn,n),r,True,ns=ns)
# ---------------- menyusun ----------------
def pisah_grup(JL,BB,n,baru,pilih):      # bagian kain yang tertutup zirah menjadi grup sendiri supaya bisa disembunyikan; pilih(c,jarak dari sumbu lengan)
    m,b=JL.pop(n),BB.pop(n,None); f=np.asarray(m[2]); c=np.asarray(m[0])[f].mean(1); f1=u_(P['elbow']-P['shoulder']); u=c*np.stack([np.sign(c[:,0]),1+0*c[:,0],1+0*c[:,0]],1)-P['shoulder']; s1=np.linalg.norm(u-np.outer(np.maximum(u@f1,0),f1),axis=1); k=pilih(c,s1)
    for nm,kk in((baru,k),(n,~k)):
        if not kk.any(): continue
        u,g=np.unique(f[kk],return_inverse=True); JL[nm]=(np.asarray(m[0])[u],np.asarray(m[1])[u],g.reshape(-1,3))+tuple(None if q is None else np.asarray(q)[u] for q in m[3:])
        if b is not None: BB[nm]=b[u]
def rakit(id_,berkas,HT,NZ,ikut=(),bahu=(),lengan=(),kaku_lengan={},kanan=None,kiri=None,tutup=None,pisah=(),batas=290000,cepat=False,sikap=(16,8),atas_bahu=.45):
    """ikut: awalan kain yang mengikuti kulit; bahu/lengan: awalan sisik yang bergerak dengan lengan; kaku_lengan: {awalan: tulang}. kanan: dict(f,XT,ZT,y,r,NL[,miring]) benda tegak di tangan kanan; kiri: dict(f,masuk,zg,r,NS,gps,pos,kutub,hadap,tegak,nilai) perisai, atau dict(...,tegak_lurus) lihat kode"""
    JL={}; BB={}
    for f in berkas: JL|=muat(f)
    for n in JL:
        if n.startswith(tuple(ikut)) and ikut: BB[n]=bagi_badan(JL[n],seperti_kulit(JL[n]))
        elif bahu and n.startswith(tuple(bahu)): BB[n]=per_potong(JL[n],bobot_bahu(JL[n][0],atas_bahu))
        elif lengan and n.startswith(tuple(lengan)): BB[n]=per_potong(JL[n],bobot_lengan(JL[n][0]))
        for a,t in kaku_lengan.items():
            if n.startswith(a): v=np.asarray(JL[n][0]); B=np.zeros((len(v),nb)); B[v[:,0]>0,ix[t+'_ki']]=1; B[v[:,0]<=0,ix[t+'_ka']]=1; BB[n]=B
    sk,sa=siaga(*sikap); JX,BX=badan_terpisah(tutup) if tutup else ({},{})
    for a in pisah: pisah_grup(JL,BB,*a)
    gr=[]; PKA,KI=sa,sk; NKA=[]
    if kanan:
        TB=muat(kanan['f']); G_=rancang(kanan['r'],'kanan'); ax=u_(np.asarray(kanan.get('poros',[0,1,0]),float)); pg=np.array(kanan['titik'],float)
        if 'mata' in kanan: MT=np.asarray(kanan['mata'],float); MT=u_(MT-ax*(MT@ax)); JKA,PKA=pegang_kanan(pg,ax,G_,NZ,kanan['NL'],sa,mata=MT); R_=np.stack([MT,ax,np.cross(MT,ax)],1)
        else: JKA,PKA=pegang_kanan(pg,ax,G_,NZ,kanan['NL'],sa,**kanan.get('ik',{})); x=u_(np.cross(ax,[0,0,1.])); R_=np.stack([x,ax,np.cross(x,ax)],1)@sumbu([0,1,0],kanan.get('putar',0))
        T_=pg-R_@np.array([0,kanan.get('genggam',0.),0])
        if kanan.get('lantai'): T_=np.array([pg[0],info['lantai']+.0005,pg[2]])
        for n,m in TB.items(): JL[n]=(np.asarray(m[0])@R_.T+T_,np.asarray(m[1])@R_.T)+tuple(m[2:])
        NKA=list(TB); gr.append(JKA)
    else: gr.append([{'t':NZ+.1,'pose':{n:I3 for n in sa}},{'t':NZ+.7,'pose':sa}])
    if kiri:
        PRS=muat(kiri['f']); GS=rancang(kiri['r'],'kiri'); brg=np.concatenate([titik_permukaan(m[0],m[2],.012) for n,m in JL.items() if n not in BB and n not in NKA]+[titik_permukaan((JX or MANEKIN)['manekin'][0],(JX or MANEKIN)['manekin'][2],.02)]+[titik_permukaan(JL[n][0],JL[n][2],.012) for n in BB if n.startswith(tuple(ikut or ('~',)))]); brg=brg[((np.abs(brg[:,0])<.19)|(brg[:,1]<-.70)|(brg[:,1]>-.2))&(brg[:,1]>-1.6)]
        lgn=[n for n in BB if n in JL]
        def titik(KI_): return np.concatenate([(lambda p:p[p[:,0]>.12][::4])(posekan(n,JL[n],KI_,BB[n])[0]) for n in lgn]+[(lambda p:p[(p[:,0]>.12)&(p[:,1]>-.95)][::3])(posekan('manekin',MANEKIN['manekin'],KI_,BOBOT_M['manekin'])[0]),brg])
        def nilai(g_,Rp,Tp,K_):
            R,T=dunia(K_); i=ix['siku_ki']; e=(R[i]@(P['elbow']-pos[i])+T[i]-Tp)@Rp; return kiri.get('siku',30)*max(0,-.10-e[2])+kiri.get('luar',9)*max(0,kiri.get('xmin',.30)-Tp[0])+40*max(0,Tp[1]-kiri.get('ymaks',-.56))
        KI,Rm,Tm,El,gp,po=cari_pegangan(PRS,kiri['masuk'],GS,titik,kiri['gps'],kiri.get('pos',[[0,1,0],[.12,1,0],[-.12,1,0],[0,1,.15]]),kiri.get('kutub',[[.6,-1,-.6],[.4,-1,-.9],[1,-1,-.5],[1.,-.7,.1]]),kiri.get('di',[0,0,kiri['zg']]),kiri.get('poros',(0,1,0)),hadap=kiri.get('hadap',40),tegak=kiri.get('tegak',2.),nilai=nilai)
        for n,m in PRS.items(): JL[n]=(np.asarray(m[0])@Rm.T+Tm,np.asarray(m[1])@Rm.T)+tuple(m[2:])
        gr.append(pegang_kiri(KI,El,gp,po,Rm[:,2],GS,NZ,kiri['NS'],sk)); al=np.concatenate([JL[n][0] for n in PRS]); print('perisai y',al[:,1].min().round(3),al[:,1].max().round(3)); NKA_=NKA+list(PRS)
    else: gr.append([{'t':NZ+.1,'pose':{n:I3 for n in sk}},{'t':NZ+.7,'pose':sk}]); NKA_=NKA
    PS={**KI,**PKA}
    for L,nm in((NKA,'kanan'),([n for n in NKA_ if n not in NKA],'kiri')):
        if not L: continue
        t=cKDTree(np.concatenate([titik_permukaan(JL[n][0],JL[n][2],.004) for n in L]))
        for n in JL:
            if n in L: continue
            q=posekan(n,JL[n],PS,BB[n])[0] if n in BB else JL[n][0]; e=t.query(q)[0].min(); e<.014 and print('  benda',nm,'dekat',n,round(e*1000,1))
    bd=[n for n in JL if n not in BB and n not in NKA_ and not n.startswith('kabuto')]
    if bd:
        z=cKDTree(np.concatenate([titik_permukaan(JL[n][0],JL[n][2],.005) for n in bd]))
        for s_,Ps,nm in((-1,PKA,'kanan'),(1,KI,'kiri')):
            p=posekan('tangan',MANEKIN['tangan'],Ps,BOBOT_M['tangan'])[0]; p=p[p[:,0]*s_>.1]; d,i=z.query(p); print('  tangan',nm,'ke badan mm',round(d.min()*1000,1))
    print({g_:sum(len(m[2]) for n,m in JL.items() if n.startswith(g_+'_')) for g_ in sorted({n.split('__')[0].split('_')[0] for n in JL})},sum(len(m[2]) for m in JL.values()))
    if cepat or 'cepat' in sys.argv: return JL,BB
    ekspor(id_,JL|JX,BB|BX,HT,gr,{},batas=batas); return JL,BB
# ---------------- rambut ----------------
def rambut(K,nm,garis,tebal=.0140,baris=.0125,tinggi=.0034,lebar=.0120,segitiga=14000,halus=.0050,h=.0026,bawah=-.160,lancip=True,puncak=.160):
    """rambut atau wig pendek di kepala manekin. garis = [(|sudut dari depan|, tinggi tepi bawah)]; baris, lebar = ukuran tiap helai; tinggi = tonjolannya. Hasil fungsi medan (Kulit)"""
    g=Grid(np.array([-.150,bawah,-.155]),[.150,puncak+.055,.150],h); q=np.load(SINI+'medan.npz')['dT']; p_=np.stack([g.X,np.minimum(g.Y,.150),g.Z],-1); d=sampel(q,np.array([-.47,yF-.04,-.40]),.004,p_).astype(F4); d=np.where(g.Y>.150,np.maximum(d,g.Y-.150),d).astype(F4); X,Y,Z=g.X,g.Y,g.Z
    th=np.arctan2(X,Z+.012); y0=Y-.020; la=np.arccos(np.clip(y0/np.sqrt(X**2+y0**2+(Z+.012)**2+1e-9),-1,1)); dl=baris/.105; r=np.floor(la/dl); b=la/dl-r; nk=np.maximum(np.round(2*pi*np.sin(np.clip((r+.5)*dl,0,pi/2+.35))*.105/lebar),3); a=(th/(2*pi)*nk+.5*(r%2))%1; bj=(1-(2*a-1)**2)**.7*((.25+.75*b) if lancip else np.clip(1-(2*b-1)**2,0,1)**.7)
    f=g.S(g.S(d,halus)-tebal,.003)-tinggi*bj; f=g.S(f.astype(F4),.0011); gr=np.interp(np.abs(th),*np.array(garis,float).T); sel=np.where(Y>.110,-1.,(gr-Y)*.9); jala(g,nm,mx(f,np.where(Y>.112,-1.,-(f+tebal*.9)).astype(F4),sel.astype(F4)),segitiga); m=lapis.pop(nm); K.tambah(nm,m[:3]); return Kulit(f.astype(F4),g.lo,g.h)
# ---------------- perisai bergaris tepi bebas ----------------
class Papan:
    """perisai datar atau melengkung dengan garis tepi bebas (bentuk bintang dari titik nol). tepi: titik (x,y) keliling; zf(x,y): tinggi muka"""
    def __init__(s,tepi,zf,tebal=.010): s.P=np.asarray(tepi,float); s.zf=zf; s.teb=tebal; a=np.arctan2(s.P[:,0],s.P[:,1]); i=np.argsort(a); s.a=np.r_[a[i]-2*pi,a[i],a[i]+2*pi]; s.r=np.tile(np.hypot(*s.P.T)[i],3); s.B=np.abs(s.P).max(0)
    def rr(s,t): return np.interp((t+pi)%(2*pi)-pi,s.a,s.r)
    def titik(s,t,k,off=0.): t,k=np.broadcast_arrays(np.asarray(t,float),np.asarray(k,float)); r=s.rr(t)*k; x,y=r*np.sin(t),r*np.cos(t); return np.stack([x,y,s.zf(x,y)+off],-1)
    def muka(s,K,nm,off,sg,n=145,nr=18):
        t=np.linspace(-pi,pi,n); k=np.r_[0,.04,np.linspace(.10,1,nr)]; S=s.titik(t[None],k[:,None],off); m=kisi(S); ok=m[1][:,2].sum()*sg>0; m=m if ok else (m[0],-m[1],m[2][:,::-1]); v=m[0]; K.tambah(nm,(v,m[1],m[2],np.stack([.5+v[:,0]/s.B[0]*.492,.5-v[:,1]/s.B[1]*.492],1)))
    def garis(s,k=1.,off=0.,n=150): t=np.linspace(-pi,pi,n+1)[:-1]; p=s.titik(t,0*t+k,off); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.vstack([p,p[:1]]),axis=0),axis=1))]; q=np.vstack([p,p[:1]]); u=np.linspace(0,d[-1],n+1)[:-1]; return np.stack([np.interp(u,d,q[:,i]) for i in range(3)],1)
    def masuk(s,lebih=.012):
        def f(L): r=np.hypot(L[:,0],L[:,1]); k=(r<s.rr(np.arctan2(L[:,0],L[:,1]))+lebih)&(L[:,2]<.45); return np.where(k,L[:,2]-s.zf(L[:,0],L[:,1])+s.teb+.003,-1)
        return f
# ---------------- sandal ----------------
def sandal(K,nm,sol,tali,tebal=.0080,silang=1,tumit=False,r=.0036):
    """sol mengikuti telapak (disimpan lewat kain_), dua tali dari sela jari ke sisi kaki, lalu tali melintang di punggung kaki. K diisi satu sisi kiri saja; cerminkan sesudahnya. Hasil Kulit kaki"""
    with antre(): m=irisan(yF-.04,yA+.09,('dT',)); g=m.g; fk=g.S(g.tutup(m.dT,.066,.006,2,True),.011); _sol(g,nm,sol,fk,fk,g.Y,tebal,.0045)
    KT=Kulit(np.minimum(g.S(m.dT,.003),.2).astype(F4),g.lo,g.h); ax=J['ankle']; ft=MANEKIN['manekin'][0]; ft=ft[(ft[:,0]>0)&(ft[:,1]<yF+.03)]; u=ft[np.argmax(ft[:,2])]; zt,x0=u[2],u[0]
    def t_(P0,r=r,off=.0030): P0=np.asarray(P0,float); c=Cs(np.arange(len(P0)),P0)(np.linspace(0,len(P0)-1,40)); c=KT.tempel(c,off,6); c=N.gaussian_filter1d(c,1.2,axis=0,mode='nearest'); K.pipa(f'{nm}__{tali}',c,r,ns=6)
    t_([[x0-.002,yF+.030,zt-.045],[x0-.012,yF+.060,zt-.090],[ax[0]-.040,yF+.050,ax[2]+.045],[ax[0]-.045,yF+.012,ax[2]+.020]]); t_([[x0-.002,yF+.030,zt-.045],[x0+.008,yF+.055,zt-.090],[ax[0]+.035,yF+.045,ax[2]+.045],[ax[0]+.042,yF+.012,ax[2]+.020]])
    for y0,z0 in((.040,.085),(.052,.060),(.046,.072))[:silang]: t_([[ax[0]-.045,yF+.012,ax[2]+z0],[ax[0]-.015,yF+y0+.02,ax[2]+z0],[ax[0]+.020,yF+y0+.02,ax[2]+z0],[ax[0]+.046,yF+.012,ax[2]+z0]])
    if tumit: t_([[ax[0]-.045,yF+.020,ax[2]+.030],[ax[0]-.040,yF+.055,ax[2]-.020],[ax[0],yF+.070,ax[2]-.062],[ax[0]+.040,yF+.055,ax[2]-.020],[ax[0]+.045,yF+.020,ax[2]+.030]])
    return KT
# ---------------- leher dan gelang lengan ----------------
def kerah_tegak(K,nm,R,tinggi=.055,tebal=.0036,longgar=.010,tepi=None,depan=.050,r_tepi=.0034):
    """kerah kulit tegak di sekeliling leher, mulai dari garis leher zirah R"""
    q=np.load(SINI+'medan.npz'); G0=R.garis_leher(); c0=G0.mean(0); a=np.arctan2(G0[:,0]-c0[0],G0[:,2]-c0[2]); i=np.argsort(a); a,G0=a[i],G0[i]; t=np.linspace(-pi,pi,97); ip=lambda y:np.interp(t,np.r_[a-2*pi,a,a+2*pi],np.tile(y,3)); B_=np.stack([ip(G0[:,0]),ip(G0[:,1]),ip(G0[:,2])],1); B_=N.gaussian_filter1d(B_[:-1],3,axis=0,mode='wrap'); B_=np.vstack([B_,B_[:1]]); ya=B_[:,1].max()-.006+tinggi
    yt=ya-depan*(.5+.5*np.cos(t))**1.3; d=np.stack([np.sin(t),0*t,np.cos(t)],1); Pq=np.array([0,0,c0[2]+.004])+np.linspace(.02,.16,160)[:,None,None]*d+np.stack([0*t,yt,0*t],1); qa=np.load(SINI+'luar_atas.npz'); hd=np.minimum(sampel(q['dT'],np.array([-.47,yF-.04,-.40]),.004,Pq),sampel(qa['jk'],qa['lo'],float(qa['h']),Pq-[0,.012,0])+longgar*.5); hd=np.minimum.accumulate(np.where(Pq[...,1]<9,hd,hd)[::-1],0)[::-1]; r=np.linspace(.02,.16,160)[np.argmax(hd>longgar,0)]; r=N.gaussian_filter1d(r[:-1],6,mode='wrap'); r=np.r_[r,r[:1]]; A_=np.array([0,0,c0[2]+.004])+d*r[:,None]; A_[:,1]=yt; v=np.linspace(0,1,7); G=B_[None]*(1-v[:,None,None])+A_[None]*v[:,None,None]; G[...,[0,2]]+=-(d[None]*(.004*np.sin(v*pi))[:,None,None])[...,[0,2]]
    f=dari_tabel(t,v,np.transpose(G,(1,0,2))); K.lembar(nm,lambda U,V:f(U,V),t,v,0.,tebal,lambda Q:(Q-[0,0,c0[2]])*[1,0,1])
    if tepi: P_=f(t[:-1],0*t[:-1]+1)+d[:-1]*tebal*.5; K.pipa(tepi,P_,r_tepi,True,ns=7); K.pipa(tepi,f(t[:-1],0*t[:-1]+.5)+d[:-1]*tebal,r_tepi*.7,True,ns=6)
    return f
def helm_sisik(K,nm,M,s0,s1,baris,lebar,dasar=.0010,tumpang=.45,bahan=None,t0=0.,**kw):
    """sisik pada mangkuk helm M dari s0 (tepi) sampai s1; lebar: lebar sisik yang terlihat (meter). Hasil jumlah sisik"""
    Nn=lambda t,v:u_(M(t,v,.001)-M(t,v,0.)); F=lambda t,v:M(t,np.clip(v,0,1)); atr=dict(bawah_luar=True,A=.0010,V=.0020,teb=.0011,cembung=.0008,ol=.12,nu=3,nv=4,rusuk=(0,1,0,1))|kw; n_=0
    u=np.linspace(s0,s1,400); q=M(0*u+1.2,u); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]; S_=lambda x:np.interp(x,d,u); hb=d[-1]/baris
    for i in range(baris):
        a=S_(hb*i); b=S_(hb*(i+1+tumpang)); g=M(np.linspace(0,2*pi,121),a); L=np.linalg.norm(np.diff(g,axis=0),axis=1).sum(); n=max(6,int(round(L/lebar))); n-=n%2; lw=2*pi/n; C=t0+lw*(np.arange(n)+.5*(i%2)); n_+=n; lamela(K,nm+(bahan(i) if bahan else ''),F,Nn,C,lw,np.full(n,b),np.full(n,a),dasar,**atr)
    return n_
def tabung_panah(K,nm,bahan,pita,L,r0,r1,pipih=.78,y_pita=(.05,.5,.94),panah=None,seed=5,dalam=None):
    """tabung panah terbuka di atas: mulut di y=0, alas di y=-L. r0 mulut, r1 alas. panah=dict(n,batang,bulu,tinggi) memasang pangkal anak panah"""
    t=np.linspace(0,2*pi,41); v=np.linspace(0,1,16); R_=lambda v:r0+(r1-r0)*v; F=lambda t,v,o=0.:np.stack(np.broadcast_arrays((R_(v)+o)*np.cos(t),-L*v,(R_(v)+o)*pipih*np.sin(t)),-1); ar=lambda Q:Q*[1,0,1/pipih**2]
    K.lembar(f'{nm}__{bahan}',lambda a,b:F(a,b),t,v,-.0012,.0026,ar); K.pipa(f'{nm}__{pita}',F(t[:-1],0*t[:-1],.0006),.0032,True,ns=7)
    a=np.linspace(0,2*pi,41)[:-1]; e=np.linspace(.0,1,7); K.lembar(f'{nm}__{bahan}',lambda x,y:np.stack(np.broadcast_arrays(r1*y*np.cos(x),0*x-L-.010*(1-y**2),r1*pipih*y*np.sin(x)),-1),t,np.linspace(.001,1,7),0.,.0012,lambda Q:0*Q+[0,-1.,0]); K.lembar(f'{nm}__{dalam or bahan}',lambda x,y:np.stack(np.broadcast_arrays(r0*y*.97*np.cos(x),0*x-.030,r0*.97*pipih*y*np.sin(x)),-1),t,np.linspace(.001,1,5),0.,.0010,lambda Q:0*Q+[0,1.,0])
    for y in y_pita: K.lembar(f'{nm}__{pita}',lambda x,w,y=y:F(x,y+w/L),t,np.linspace(-.009,.009,3),.0014,.0012,ar)
    if panah:
        rg=np.random.default_rng(seed); n=panah['n']
        for i in range(n): th=i*2.39996; rr=r0*.70*np.sqrt((i+.5)/n); x,z=rr*np.cos(th),rr*pipih*np.sin(th); d=u_(np.array([x*.35,1.,z*.35])); p=np.array([x,-.034,z]); anak_panah(K,panah['batang'],p,d,panah.get('tinggi',.17)*(1+.06*rg.uniform(-1,1)),r=.0034,bulu=panah.get('bulu'),panjang_bulu=.085,lebar=.0085)
# ---------------- mantel ----------------
def mantel(nm,bahan,bawah=-1.33,tepi=None,mekar=.050,lipat=.010,kali=16,tebal=.0060,segitiga=15000,longgar=.016,kancing=-.185,atas=None,dada=None,lipat_dada=.0065,simpan_ke='mantel.npz'):
    """mantel yang tersampir di kedua bahu dan jatuh di belakang lengan, bertemu di pangkal leher. Hasilnya dua medan (permukaan luar, batas) di mantel.npz. atas(X,Y,Z): jarak ke pakaian yang harus ditutup. dada(X,Y) -> (jarak bertanda ke kain yang melintang di dada, nomor lipatan)"""
    with antre():
        m=irisan(bawah-.08,-.06); g=m.g; X,Y,Z,dT,dA,no=m.X,m.Y,m.Z,m.dT,m.dA,m.no; del m
        d=np.minimum(dT,dA+np.maximum(-.25-Y,0)*1.3); d=d if atas is None else np.minimum(d,atas(X,Y,Z)).astype(F4); f=g.S(g.tutup(d,.130,.010,2,True),.014); f=jatuh_kain(g,f.copy(),-.30)-longgar
        bw=np.clip((-.34-Y)/(-.34-bawah),0,1); f=(f-mekar*bw-lipat*bw**.6*(.5+.5*np.sin(X*kali*2.6+1.2*no))).astype(F4); f=g.S(f,.004)
        if dada is not None: dd,nl=dada(X,Y); dd=np.where(Z>-.03,dd,.2).astype(F4); w=np.clip(-dd/.012,0,1); f=(f-lipat_dada*w*(.5+.5*np.sin(2*pi*nl))**.8).astype(F4)
        yk=np.array([-2,bawah,-.60,-.44,-.34,-.25,kancing-.012,-.12,.1]); zk=np.array([-.085,-.085,-.085,-.080,-.030,.030,.070,.30,.30]); bts=mx((Z-np.interp(Y,yk,zk)-np.clip(bw*1.5,0,1)*.02)*.75,Y-(-.118-.34*Z),bawah-Y,np.minimum((kancing-.014-.75*np.maximum(np.abs(X)-.012,0)-Y)*.8,Z+.02) if dada is None else np.full(X.shape,-.2,F4)).astype(F4); bts=bts if dada is None else np.minimum(bts,dd); bts=g.S(bts,.005)
        kain_(g,f'{nm}__{bahan}',mx(f,-(f+tebal),bts),segitiga)
        if tepi: kain_(g,f'{nm}__{tepi}',mx(f-.0020,-(f+tebal+.0006),bts-.0008,-(bts+.013)),5200)
        np.savez(SINI+simpan_ke,f=f,b=bts,lo=g.lo,h=g.h)
def lipatan_dada(p0,x1,y1,turun,lipat=5.5,puncak=.45):
    """kain yang tergantung dari bros p0 ke bahu kiri. x1, y1, turun: fungsi s (0 = tepi leher, 1 = tepi bawah) untuk ujung kiri dan kedalaman lengkungnya. Hasil dada(X,Y) untuk mantel"""
    from scipy.interpolate import LinearNDInterpolator as Li,NearestNDInterpolator as Ne
    S,U=np.meshgrid(np.linspace(0,1,41),np.linspace(0,1,61),indexing='ij'); b=U**np.log(.5)*0+1; X=p0[0]+(x1(S)-p0[0])*U; Y=p0[1]+(y1(S)-p0[1])*U-turun(S)*np.sin(pi*U**(np.log(.5)/np.log(puncak)))**.85; q=np.stack([X.ravel(),Y.ravel()],1)
    h=.0015; gx=np.arange(-.30,.30,h); gy=np.arange(-.50,.02,h); A=np.stack(np.meshgrid(gx,gy,indexing='ij'),-1); tr=Li(q,S.ravel())(A); i,j=[np.clip(((w-o)/h).round().astype(int),0,n-1) for w,o,n in((X,-.30,len(gx)),(Y,-.50,len(gy)))]; m=np.zeros(A.shape[:2],bool); m[i,j]=True; m=N.binary_closing(m,iterations=5)&np.isfinite(tr); D=(N.distance_transform_edt(~m)-N.distance_transform_edt(m))*h; L=np.where(np.isfinite(tr),tr,Ne(q,S.ravel())(A))*lipat
    def dada(X,Y): k=[(np.asarray(X)+.30)/h,(np.asarray(Y)+.50)/h]; return N.map_coordinates(D,k,order=1,mode='nearest'),N.map_coordinates(L,k,order=1,mode='nearest')
    return dada
def titik_mantel(jarak,y0,y1,turun=None,tepi=.030,CZ=-.02):
    """titik-titik berjarak sama di muka luar mantel: baris mendatar dari y0 turun ke y1. Hasil (titik, arah luar)"""
    q=np.load(SINI+'mantel.npz'); lo,h=q['lo'],float(q['h']); KL=Kulit(q['f'],lo,h); a=np.linspace(-pi,pi,721); r=np.linspace(.03,.52,330); H=[]; baris=np.arange(y0,y1,-(turun or jarak*.866))
    for i,y in enumerate(baris):
        P_=np.stack([r[None]*np.sin(a)[:,None],0*r[None]+y+0*a[:,None],CZ-r[None]*np.cos(a)[:,None]],-1); v=sampel(q['f'],lo,h,P_); k=(v<0); i_=r.size-1-np.argmax(k[:,::-1],1); ada=k.any(1); p=P_[np.arange(len(a)),i_]; b=sampel(q['b'],lo,h,p); ok=ada&(b<-tepi); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; s-=np.interp(0,a,s)
        n=int(s[-1]/jarak)+2; t=(np.arange(-n,n+1)+(.5*(i%2)))*jarak; t=t[(t>s[0])&(t<s[-1])]; j=np.searchsorted(s,t).clip(0,len(a)-1); j=j[ok[j]]; H.append(p[j])
    p=np.concatenate(H); p=KL.tempel(p,.0006,4); return p,KL.n(p)
# ---------------- kapak berlubang gagang ----------------
def kapak_soket(K,nm,logam,kayu,lilit,bawah=-.36,atas=.060,panjang=.092,turun=.014,lebar=(.0155,.0085),r=.0112,pasak=(-.31,-.24)):
    """gagang sepanjang y (y=0 di bawah mata), mata kapak ke +x"""
    k=r/.0112; y=np.linspace(bawah,atas,9); K.pipa(f'{nm}__{kayu}',np.stack([0*y,y,0*y],1),k*np.interp(y,[bawah,bawah+.05,.02,atas],[.0120,.0105,.0105,.0098]),ns=10); K.bola(f'{nm}__{kayu}',[0,bawah-.002,0],.0125*k,(1,.7,1),2)
    u=np.linspace(0,1,20); mid=np.stack([.008*k+panjang*u,.018-turun*u**1.5],1); hw=lebar[0]+lebar[1]*u**1.8; tb=np.interp(u,[0,.15,1.],[.0120*k,.0090*k,.0010]); pr=[(-1,0.),(-.9,.7),(0,1.),(.9,.7),(1,0.),(.9,-.7),(0,-1.),(-.9,-.7),(-1,0.)]; S=np.stack([np.stack([mid[:,0]+.006*u*(1-a_*a_),mid[:,1]+hw*a_,tb*b_],1) for a_,b_ in pr],1); m=kisi(S); ct=np.repeat(S[:,:-1].mean(1),9,0); K.tambah(f'{nm}__{logam}',m[:3] if (m[1]*(m[0]-ct)).sum()>0 else (m[0],-m[1],m[2][:,::-1]))
    balok(K,f'{nm}__{logam}',np.array([-.002,-.001,.037,.038]),k*np.array([.0150,.0162,.0162,.0150]),k*np.array([.0140,.0152,.0152,.0140]),2.1,nn=20)
    for y_ in np.arange(*pasak,.0056): w=np.linspace(0,2*pi,13)[:-1]; K.pipa(f'{nm}__{lilit}',np.stack([.0118*k*np.cos(w),y_+.001*np.cos(w),.0118*k*np.sin(w)],1),.0025,True,ns=5)
# ---------------- selempang kain ----------------
def selempang(nm,bahan,bahu,pinggul,lebar=.15,tebal=.0055,longgar=.006,lipat=.0030,kali=5,segitiga=9000,potong=None):
    """kain selebar lebar dari satu bahu ke pinggul seberang, menempel di badan. bahu, pinggul: (x,y) garis tengahnya. Medan disimpan di selempang.npz"""
    with antre():
        m=irisan(pinggul[1]-.20,-.06); g=m.g; X,Y,Z,dT,dA=m.X,m.Y,m.Z,m.dT,m.dA; del m; a=np.array(bahu,float); b=np.array(pinggul,float); t=(b-a)/np.linalg.norm(b-a); n=np.array([t[1],-t[0]]); n=n*np.sign(-n[1]); w=(X-a[0])*n[0]+(Y-a[1])*n[1]
        d=np.minimum(dT,dA+np.maximum(-.19-Y,0)*3); f=g.S(g.tutup(d,.060,.010,2,True),.006)-longgar-lipat*(.5+.5*np.sin(w/lebar*2*pi*kali)); f=g.S(f.astype(F4),.002); bts=np.abs(w)-lebar/2; bts=np.maximum(bts,np.sign(a[0])*X-.152-np.maximum(Y+.215,0)*1.6); bts=np.maximum(bts,potong-Y) if potong else bts
        kain_(g,f'{nm}__{bahan}',mx(f,-(f+tebal),bts.astype(F4)),segitiga); np.savez(SINI+'selempang.npz',f=f,w=w.astype(F4),lo=g.lo,h=g.h)
    return n
def rumbai_selempang(K,nm,lebar,n2,panjang=.045,jarak=.0052,r=.0016,tepi=1,CZ=-.01,seed=5,bawah=-.575,luar=.150):
    """rumbai di tepi bawah (tepi=1) selempang, mengikuti kulit"""
    q=np.load(SINI+'selempang.npz'); lo,h=q['lo'],float(q['h']); KL=Kulit(q['f'],lo,h); g=np.random.default_rng(seed); n=np.array([n2[0],n2[1],0.]); t=np.cross(n,[0,0,1.]); a=np.linspace(0,2*pi,721); rr=np.linspace(.02,.45,400)
    ty=np.array(q['w'].shape); W0=tepi*(lebar/2-.004); o=np.array([0,-.40,CZ]); w0=float(sampel(q['w'],lo,h,o[None])[0]); o=o+n*(W0-w0); P_=o+rr[None,:,None]*(np.sin(a)[:,None,None]*t+np.cos(a)[:,None,None]*np.array([0,0,1.])); v=sampel(q['f'],lo,h,P_); k=v<0; i=rr.size-1-np.argmax(k[:,::-1],1); p=P_[np.arange(len(a)),i][k.any(1)]; p=p[:-1]; s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.vstack([p,p[:1]]),axis=0),axis=1))]; m=int(s[-1]/jarak); u=np.linspace(0,s[-1],m+1)[:-1]; c=np.stack([np.interp(u,s,np.r_[p[:,j],p[0,j]]) for j in range(3)],1)
    if not panjang:
        i=int(np.argmin(c[:,1])); c=np.roll(c,-i,0); c=c[c[:,1]>bawah]; c=np.stack([N.gaussian_filter1d(c[:,j],2,mode='nearest') for j in range(3)],1); K.pipa(nm,c,r,ns=6); return c
    for x in c[(c[:,1]>bawah)&(np.abs(c[:,0])<luar)]:
        d=n*.75+np.array([0,-.35,0]); d/=np.linalg.norm(d); L=panjang*(1+g.uniform(-.1,.1)); z=np.linspace(0,1,5)[:,None]; l=x+d*L*z+t*g.normal(0,.0012)*z; l=KL.tempel(l,r+.0006,4); K.pipa(nm,l,np.array([r*.8,r,r,r*1.1,r*.9]),ns=4)
    return c
# ---------------- korslet ----------------
def korslet(nm,bahan,bawah=-.605,rusuk=.030,tinggi=.0050,miring=.30,longgar=.009,tebal=.0050,segitiga=16000,lebar=.158,leher=.088,simpan_ke='luar_zirah.npz'):
    """pelindung badan tanpa lengan dengan rusuk timbul yang turun dari tulang dada ke samping (miring>0)"""
    with antre():
        m=irisan(bawah-.06,-.05); g=m.g; X,Y,Z,dT=m.X,m.Y,m.Z,m.dT; del m; f=g.S(g.tutup(dT,.100,.010,2,True),.008)-longgar; u=(Y+miring*np.sqrt(X**2+.0004))/rusuk; rb=np.abs(np.sin(u*pi))**.7; f0=f.astype(F4); f=(f-tinggi*rb).astype(F4); f=g.S(f,.0016)
        lh=leher-np.hypot(X,(Z+.012)*.95)-np.clip(-.135-Y,0,.2)*(.9+1.2*(Z>0)); ln=np.abs(X)-lebar-np.clip(-.235-Y,0,1)*1.1-np.clip(Y+.17,0,1)*.5; bts=mx(lh,ln,bawah-Y,Y-(-.136-.50*Z)).astype(F4); bts=g.S(bts,.003); kain_(g,f'{nm}__{bahan}',mx(f,-(f0+tebal),bts),segitiga)
        np.savez(SINI+simpan_ke,jk=f.astype(F4),b=bts,lo=g.lo,h=g.h); return g.lo,g.h
def tepi_medan(K,nm,r,f='luar_zirah.npz',k='jk',bawah=None,halus=3,naik=.0):
    """pipa di sepanjang semua tepi sebuah kain: garis potong permukaan luar (k=0) dan batas (b=0)"""
    from skimage import measure; q=np.load(SINI+f); F,B,lo,h=q[k],q['b'],q['lo'],float(q['h']); v,t,_,_=measure.marching_cubes(F,0.); v=v*h+lo; b=sampel(B,lo,h,v); s=b>0; E={}; S=[]
    for a in t[(s[t].any(1))&(~s[t].all(1))]:
        p=[]
        for i,j in((0,1),(1,2),(2,0)):
            if s[a[i]]!=s[a[j]]: e=(min(a[i],a[j]),max(a[i],a[j])); w=b[e[0]]/(b[e[0]]-b[e[1]]); E.setdefault(e,v[e[0]]+w*(v[e[1]]-v[e[0]])); p.append(e)
        S.append(p)
    T={}
    for x,y in S: T.setdefault(x,[]).append(y); T.setdefault(y,[]).append(x)
    H=[]; sisa=set(T)
    while sisa:
        x=sisa.pop(); L=[x]
        for arah in(0,1):
            while True:
                n=[y for y in T[L[-1]] if y in sisa]
                if not n: break
                sisa.discard(n[0]); L.append(n[0])
            L.reverse()
        c=np.array([E[e] for e in L]); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))]
        if d[-1]<.05: continue
        tt=np.linalg.norm(c[0]-c[-1])<.012; m=max(int(d[-1]/.007),8); u=np.linspace(0,d[-1],m+1)[:-1 if tt else None]; c=np.stack([np.interp(u,d,c[:,j]) for j in range(3)],1); c=N.gaussian_filter1d(c,halus,axis=0,mode='wrap' if tt else 'nearest')
        if bawah is not None and c[:,1].mean()<bawah: continue
        K.pipa(nm,c,r,tt,ns=7); H.append(c)
    return H
# ---------------- baju rantai, pelindung beruas, cadar ----------------
def baju_rantai(nm='rantai',bahan='rantai',kelim=-.90,pendek=None,ujung=None,longgar=.0150,mekar=.014,gelombang=.0085,lengan=.0060,segitiga=16000,**k):
    """baju rantai di luar tunik: memakai jubah() dengan jarak lebih besar dan tanpa lis. pendek/ujung: panjang lengan seperti di jubah()"""
    jubah(nm,bahan,kelim=kelim,kerah=None,pita=0,rapat=longgar,mekar=mekar,gelombang=gelombang,tebal=.0062,pendek=pendek,ujung=ujung,lengan=lambda s,a,no:lengan+.0012*(1+np.sin(s*46+a*2+1.4*no)),segitiga=segitiga,**k)
def ruas_kaki(K,nm,titik,y0,y1,n,tumpang=.30,off=.0035,mekar=.0045,teb=.0016,lis=None,r=.0016,nt=49,dalam=.004,atas_luar=True):
    """gelang-gelang lempeng yang bertumpuk mengelilingi kaki kiri (x>0) dari y0 turun ke y1. titik: titik permukaan celana. Hasil S(t,y) permukaan yang diikuti"""
    q=titik[titik[:,0]>dalam]; ys=np.arange(y0+.012,y1-.020,-.006); t=np.linspace(0,2*pi,97)[:-1]; d=np.stack([np.sin(t),np.cos(t)],1); CT=[]; RR=[]
    for y in ys:
        g=q[np.abs(q[:,1]-y)<.007][:,[0,2]]
        if len(g)<12: CT.append(CT[-1]); RR.append(RR[-1]); continue
        c=(g.min(0)+g.max(0))/2; h=g[ConvexHull(g).vertices]-c; e=np.roll(h,-1,0)-h; nn=np.stack([e[:,1],-e[:,0]],1); nn*=np.sign((nn*h).sum(1))[:,None]; CT.append(c); RR.append((((nn*h).sum(1)[None])/np.maximum(d@nn.T,1e-6)).min(1))
    CT=N.gaussian_filter1d(np.array(CT),3,axis=0,mode='nearest'); RR=N.gaussian_filter(np.array(RR),(2,1.5),mode=('nearest','wrap')); iC=[lambda y,j=j:np.interp(-y,-ys,CT[:,j]) for j in(0,1)]; f=RG((-ys,np.r_[t,2*pi]),np.hstack([RR,RR[:,:1]]),bounds_error=False,fill_value=None)
    def S(a,y): a,y=np.broadcast_arrays(np.asarray(a,float),np.asarray(y,float)); rr=f(np.stack([-np.clip(y,ys[-1],ys[0]),np.mod(a,2*pi)],-1)); return np.stack([iC[0](y)+rr*np.sin(a),y,iC[1](y)+rr*np.cos(a)],-1)
    Nn=lambda a,y:np.stack(np.broadcast_arrays(np.sin(np.asarray(a,float)),0*np.asarray(y,float),np.cos(np.asarray(a,float))),-1); e=np.linspace(y0,y1,n+1); h=(y0-y1)/n; a=np.linspace(0,2*pi,nt)
    for i in range(n):
        ya,yb=(e[i]+(h*tumpang if i else 0),e[i+1]) if atas_luar else (e[i],e[i+1]-(h*tumpang if i<n-1 else 0)); o=(lambda A,B:off+mekar*np.clip((ya-B)/(ya-yb),0,1)) if atas_luar else (lambda A,B:off+mekar*np.clip((B-yb)/(ya-yb),0,1)); relief_(K,nm,S,Nn,a,np.linspace(ya,yb,4),o,teb,uv=False,tepi=(0,1,0,0) if atas_luar else (1,0,0,0))
        if lis: yy=yb if atas_luar else ya; K.pipa(lis,S(a[:-1],0*a[:-1]+yy)+Nn(a[:-1],0*a[:-1]+yy)*(off+mekar+teb*.6),r,True,ns=5)
    return S
def ruas_lengan(K,B,nm,panjang,n,mulai=0.,tumpang=.30,off=.0035,mekar=.0045,teb=.0016,lis=None,r=.0016,nc=25,paku_=None,atas_luar=True):
    """bilah-bilah melengkung yang bertumpuk dari bahu ke pergelangan pada permukaan Lengan B (terbuka di sisi dalam)"""
    e=np.linspace(mulai,panjang,n+1); h=e[1]-e[0]; c=np.linspace(-1,1,nc)
    for i in range(n):
        sa,sb=(e[i]-(h*tumpang if i else 0),e[i+1]) if atas_luar else (e[i],e[i+1]+(h*tumpang if i<n-1 else 0)); sa=max(sa,.0); o=(lambda A,S:off+mekar*np.clip((S-sa)/(sb-sa),0,1)) if atas_luar else (lambda A,S:off+mekar*np.clip((sb-S)/(sb-sa),0,1)); relief_(K,nm,B.F,B.N,c,np.linspace(sa,sb,4),o,teb,uv=False,tepi=(0,1,1,1) if atas_luar else (1,0,1,1)); ss_=sb if atas_luar else sa
        if lis: K.pipa(lis,B.F(c,0*c+ss_)+B.N(c,0*c+ss_)*(off+mekar+teb*.6),r,ns=5)
        if paku_: x=np.array([-.86,-.30,.30,.86]); s_=0*x+sa+(sb-sa)*.72; paku(K,paku_,B.F(x,s_)+B.N(x,s_)*(off+mekar*.72+teb),B.N(x,s_),.0036,.0020)
def cadar(K,nm,M,KZ,LT,mata=(W(50),.058),lis=None,r=.0022,jarak=.0080,teb=.0034,nt=121,nv=24,**k):
    """tirai rantai yang menutup seluruh muka dan leher dengan celah mata. mata: (setengah sudut celah, kedalaman celah dari tepi mangkuk)"""
    F,Nq=tirai_bahu(M,0.,LT,KZ,jarak=jarak,nt=nt,nv=nv+6,geser=0.,**k); vt=lambda t:mata[1]/LT*halus01((mata[0]+W(9)-np.abs(np.angle(np.exp(1j*np.asarray(t,float)))))/W(18)) if mata else 0*np.asarray(t,float); G=lambda t,w:F(t,vt(t)+(1-vt(t))*np.asarray(w)); H=lambda t,w:Nq(t,vt(t)+(1-vt(t))*np.asarray(w)); t=np.linspace(0,2*pi,nt); relief_(K,nm,G,H,t,np.linspace(0,1,nv),0.,teb,uv=False,tepi=(1,1,0,0))
    if lis: u=t[np.abs(np.angle(np.exp(1j*t)))<mata[0]+W(14)]; u=np.sort(np.angle(np.exp(1j*u))); u=u[np.r_[True,np.diff(u)>1e-6]]; K.pipa(lis,G(np.mod(u,2*pi),0*u)+H(np.mod(u,2*pi),0*u)*teb*.5,r,ns=6)
    return G,H
def uv_kain(m,ubin=.20,keliling=6,lengan=2):
    """koordinat gambar untuk kain bermotif: melingkari badan `keliling` kali dan lengan `lengan` kali; segitiga di garis sambungan punya titik sendiri supaya motif tidak tertarik"""
    V,Nq,F=np.asarray(m[0],float),np.asarray(m[1]),np.asarray(m[2]); c=V[F].mean(1); ar=(np.abs(c[:,0])>.19)&(c[:,1]>-.80); f2=u_(P['hand']-P['elbow']); e2=u_(np.cross(f2,[0,0,1.])); e3=np.cross(f2,e2); uv=np.zeros((len(F),3,2)); T=V[F]
    a=np.arctan2(T[...,0],T[...,2]+.01); uv[...,0]=a/(2*pi)*keliling; uv[...,1]=-T[...,1]/ubin; w=T*np.where(T[...,:1]<0,[-1.,1,1],[1.,1,1])-P['elbow']; b=np.arctan2(w@e3,w@e2); uv[ar,:,0]=b[ar]/(2*pi)*lengan; uv[ar,:,1]=-(w@f2)[ar]/ubin
    k=np.where(ar,lengan,keliling)[:,None]; uv[...,0]+=k*((uv[:,:1,0]-uv[...,0])/k).round(); uv[...,0]-=k*np.floor(uv[...,0].min(1,keepdims=True)/k); K_=np.concatenate([F.reshape(-1,1).astype(float),uv.reshape(-1,2).round(5)],1); q,i=np.unique(K_,axis=0,return_inverse=True); j=q[:,0].astype(int); return V[j].astype(np.float32),Nq[j],i.reshape(-1,3),q[:,1:].astype(np.float32)
def sarung_dua_p(KH,nm,LS,w,t,kulit,logam,y_p=(-.060,-.300),sisi=1):
    """sarung lurus dengan dua dudukan berbentuk P di satu tepi. Mengembalikan titik gantung (koordinat benda)"""
    B=lambda b,y,ww,tt,pang=3.,nn=20:balok(KH,f'{nm}__{b}',np.asarray(y,float),ww,tt,pang,nn=nn); W_=lambda y:np.interp(y,[-LS,-LS+.08,-.10,0],[w*.78,w*.86,w*.98,w]); y=np.array([-LS,-LS+.002,-LS+.08,-.10,-.004,0]); B(kulit,y,W_(y),t); y=np.array([-LS-.006,-LS-.004,-LS+.05,-LS+.085,-LS+.086]); B(logam,y,W_(y)*[.7,1.,1.03,1.04,1.]+[0,.0006,.001,.001,0],[t*.8,t+.0012,t+.0016,t+.0014,t]); B(logam,[-.040,-.0392,-.0008,0],w+.0018,t+.0016); G=[]
    for y0 in y_p:
        ww=float(W_(y0)); 
        for d in(.030,-.030): B(logam,[y0+d-.0065,y0+d-.006,y0+d+.006,y0+d+.0065],ww+.0020,t+.0018)
        a=np.linspace(-pi/2,pi/2,15); D=np.r_[[[0,-.036]],np.stack([.030*np.cos(a)**.8,.036*np.sin(a)],1)[1:-1],[[0,.036]]]; A=np.stack([sisi*(ww-.003+D[:,0]),y0+D[:,1],0*a],1); c=A.mean(0); H=[np.stack([c+(A-c)*s_+[0,0,z] for s_ in(.02,.5,1.)]) for z in(t*.55,-t*.55)]
        for h,sg in zip(H,(1,-1)): m=kisi(h); KH.tambah(f'{nm}__{logam}',m[:3] if m[1][:,2].sum()*sg>0 else (m[0],-m[1],m[2][:,::-1]))
        KH.pipa(f'{nm}__{logam}',A,t*.62,ns=8); G.append(np.array([sisi*(ww+.022),y0,0]))
    return G
