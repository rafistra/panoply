# Bagian tambahan: jubah, kalung, lempeng yang mengikuti badan, hiasan sabuk, jambul, pita sebagian, dan batu hias. Dijalankan dari kit.py dengan exec.
def _luar_badan(CZ): return lambda Q:np.stack([Q[...,0],.25*np.clip(Q[...,1]+.35,0,1),Q[...,2]-CZ],-1)
def _jubah(s,nm,bahan,y1=-1.20,y0=-.142,lebar=74.,depan=172.,tebal=.0030,ruang=.014,lipat=.013,nl=8,kembang=.05,geser=0.,tepi=None,tepi_w=.018,bros=None,bros_jenis='bundar',rumbai=None,batas=.236,medan=True,uv=None,naik=0.,tepi_teb=0.,profil=None,tepi_rapat=False,halangan=(),tepi_j=None):
    """jubah di punggung, dikancing di depan leher (geser=0) atau di bahu kanan (geser sekitar -70, derajat). lebar = setengah sudut yang tertutup di bawah ketiak; profil = ([-y], [setengah sudut]) pengganti lebar dan depan"""
    U=np.minimum(s.B,s.L); CZ=s.CZ; na,nb_=73,51; a=np.linspace(-1,1,na); b=np.linspace(0,1,nb_); y=y0+(y1-y0)*b**1.25; w=W(1)*(np.interp(-y,*profil) if profil else np.interp(-y,[-y0,.165,.20,.25,.32,.45],[depan,depan-12,depan-44,100,lebar+6,lebar])); gs=W(geser)*np.interp(-y,[-y0,.20,.30,.60],[1,.75,.35,.15]); t=np.pi+gs[:,None]+w[:,None]*a[None]; Y=np.repeat(y[:,None],na,1); d=np.stack([np.sin(t),0*t,np.cos(t)],-1); c=np.stack([0*t,Y,0*t+CZ],-1)
    r1=radius(U,s.lo,s.h,c,d,.40); r2=radius(s.B,s.lo,s.h,c,d,.40); k=ss((-.29-Y)/.05); r=np.minimum(r1*(1-k)+r2*k,batas+.030*ss((Y+.34)/.06)); m=r[0].copy()
    if halangan:      # benda kaku yang sudah terpasang (misalnya sarung pedang) mendorong kain ke luar, lalu kainnya jatuh dari sana
        P=np.concatenate([np.asarray(v[0]).reshape(-1,3) for n,v in s.K.hasil().items() if n.startswith(tuple(halangan))]); P=P[P[:,1]>y1-.05]; ap=np.arctan2(P[:,0],P[:,2]-CZ)%(2*np.pi); rp_=np.hypot(P[:,0],P[:,2]-CZ); q=np.round(np.stack([ap/W(1.5),P[:,1]/.012]),0); _,iv=np.unique(q,axis=1,return_inverse=True); iv=iv.ravel(); R_=np.zeros(iv.max()+1); np.maximum.at(R_,iv,rp_); I=np.zeros(len(R_),int); I[iv]=np.arange(len(iv)); ap,yp_=ap[I],P[I,1]
        da=np.abs((t[...,None]-ap+np.pi)%(2*np.pi)-np.pi)*.25; dy=np.abs(Y[...,None]-yp_); D=np.hypot(da,dy); r=np.maximum(r,(R_+.006-np.maximum(D-.022,0)*.75).max(-1)); m=r[0].copy()
    for i in range(1,nb_): m=np.maximum(m-.0016,r[i]); r[i]=m
    r=np.maximum(N.gaussian_filter(r,(1.6,2.2),mode='nearest'),r-.0010); rp=ss((-.19-Y)/.16); r=r+.0070+ruang*ss((-.15-Y)/.05)+kembang*ss((-.50-Y)/.6)+lipat*(.6+.6*ss((-.4-Y)/.5))*rp*(np.sin(a*nl*np.pi*.5+.6*np.sin(a*3))+.25*np.sin(a*nl*1.3*np.pi+1))*np.clip((1-np.abs(a))/.06,.3,1)
    S=c+d*r[...,None]+np.array([0,1.,0])*(naik*(1-ss((-.16-Y)/.16)))[...,None]; from scipy.interpolate import RegularGridInterpolator as RG; I_=RG((b,a),S); F=lambda p,q:(lambda p,q:I_(np.stack([q,p],-1).reshape(-1,2)).reshape(p.shape+(3,)))(*np.broadcast_arrays(np.clip(np.asarray(p,float),-1,1),np.clip(np.asarray(q,float),0,1))); lu=_luar_badan(CZ)
    s.K.lembar(f'{nm}__{bahan}',F,a,b,0.,tebal,lu,uv=uv); s.FJ=F
    if tepi:
        q=np.linspace(-1,1,73); H=y0-y1; v=tepi_w/H; s.K.lembar(f'{nm}__{tepi}',lambda p,z:F(p,1-v*(1-z)/2),q,np.linspace(-1,1,3),-.0010-tepi_teb/2,tebal+.0020+tepi_teb,lu)
        if tepi_rapat: j=tepi_j or max(1,int(round(tepi_w/.011))); [s.K.lembar(f'{nm}__{tepi}',lambda z,e:F(z,e),a[:j+1] if sg<0 else a[-j-1:],b,-.0008,tebal+.0016,lu) for sg in(1,-1)]      # di titik jala kain yang sama, supaya tidak saling tembus
        for sg in(() if tepi_rapat else (1,-1)): s.K.lembar(f'{nm}__{tepi}',lambda z,e,sg=sg:F(sg*(1-.045*(1-z)/2*np.interp(e,[0,.15,1],[.45,1,1])),e),np.linspace(-1,1,3),np.linspace(.02,1,45),-.0010-tepi_teb/2,tebal+.0020+tepi_teb,lu)
    if rumbai: [s.K.pipa(f'{nm}__{rumbai}',np.array([p,p+[0,-.016,0],p+[.002*np.sin(i*2.1),-.034,.002*np.cos(i)]]),.0017,ns=4) for i,p in enumerate(F(np.linspace(-.995,.995,120),1.))]
    if bros:
        p=(F(1.,.035)+F(-1.,.035))/2; n=u_(np.array([np.sin(W(geser)),.25,np.cos(W(geser))])); p=p+n*.004
        if bros_jenis=='bundar': paku(s.K,f'{nm}__{bros}',p[None],n[None],.016,.006); s.K.pipa(f'{nm}__{bros}',p+.017*(np.cos(np.linspace(0,2*np.pi,25)[:-1])[:,None]*u_(np.cross(n,[0,1,0]))+np.sin(np.linspace(0,2*np.pi,25)[:-1])[:,None]*u_(np.cross(n,np.cross(n,[0,1,0])))),.0022,True,ns=6)
        else:      # bros busur berkepala bawang
            x=u_(np.cross([0,1.,0],n)); u=u_(np.array([0,1.,0])-n*n[1]); q=np.linspace(0,1,13); s.K.pipa(f'{nm}__{bros}',p-u*.036+u*(q[:,None]*.072)+n*(.004+.014*np.sin(np.pi*np.clip((q-.45)/.55,0,1)))[:,None],.0034,ns=8); s.K.pipa(f'{nm}__{bros}',np.array([p+u*.034-x*.022,p+u*.034+x*.022])+n*.006,.0026,ns=7); [s.K.bola(f'{nm}__{bros}',v,.0052,(1,1,1),2) for v in(p+u*.034-x*.024+n*.006,p+u*.034+x*.024+n*.006,p+u*.041+n*.006)]
    if medan: s.BT=np.array(s.B); s.tambah_medan((nm,))
    return s
def _kalung(s,nm,bahan,y=-.150,r=.0040,miring=.030,ruang=.002,celah=0.,ujung=None,ujung_r=.008,besar=0.,lilit=0):
    """gelang leher: cincin mengikuti lapisan terluar di pangkal leher. celah = setengah bukaan depan (derajat); ujung = bahan bola di kedua ujung"""
    U=np.minimum(s.B,s.L); t=np.linspace(W(celah),2*np.pi-W(celah),61); yy=y-miring*np.cos(t)*1.-besar*np.clip(np.cos(t),0,1)**2; d=np.stack([np.sin(t),0*t,np.cos(t)],-1); c=np.stack([0*t,yy,0*t+s.CZ+.012],-1); R=np.max([radius(U,s.lo,s.h,c+[0,q,0],d,.26) for q in(-r,0,r)],0); R=np.maximum(N.gaussian_filter1d(R,7,mode='nearest' if celah else 'wrap'),R-.006); p=c+d*(R+r+ruang)[:,None]
    if celah: s.K.pipa(f'{nm}__{bahan}',p,r,ns=10)
    else: s.K.pipa(f'{nm}__{bahan}',p[:-1],r,True,ns=10)
    if ujung: [s.K.bola(f'{nm}__{ujung}',q,ujung_r,(1,1,1),2) for q in(p[0],p[-1])]
    s.tambah_medan((nm,)); return s
def _lempeng_badan(s,nm,bahan,lebar,y0,y1,t0=0.,ruang=.003,teb=.0014,tepi=.0016,jns_tepi=None,relief=None,nu=25,nv=25,bd=None,hias=None,halus=(3.,3.),cermin_=False,atas=None):
    """lempeng kaku yang mengikuti badan. lebar(v): setengah lebar (m) dari atas v=0 ke bawah v=1; t0 = sudut pusat (derajat)"""
    T=TabungBadan(np.minimum(s.B,.2) if bd is None else bd,s.lo,s.h,s.CZ,min(y0,y1)-.02,max(y0,y1)+.02,ruang,None,None,halus=halus); rel=relief or (lambda x,v:0*x)
    def F(a,b): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); v=(1-b)/2; y=y0+(y1-y0)*v+(atas(a)*(1-v) if atas else 0); R0=float(np.mean(T.r(np.array([W(t0)]),np.array([(y0+y1)/2])))); x=a*lebar(v); t=W(t0)+x/max(R0,.08); r=T.r(t,y)+rel(x,v); return np.stack([r*np.sin(t),y,T.CZ+r*np.cos(t)],-1)
    K2=Kaku(); G=pelat_tepi(K2,nm,F,0.,T.luar,bahan,nu=nu,nv=nv,sudut=(.0,.0),teb=teb,gulung=tepi,jns_gulung=jns_tepi); hias and hias(K2,G,T)
    for n,m in K2.hasil().items(): s.K.tambah(n,m); cermin_ and s.K.tambah(n,cermin([m])[0])
    s.GP=G; return s
def _bilah_sabuk(s,nm,bahan,n=34,isi=.86,tinggi=.86,teb=.0016,cembung=.0012,t0=.16):      # lempeng tegak berderet di sabuk perang
    q=np.linspace(-1,1,5)
    for i in range(n):
        t=t0+(2*np.pi-2*t0)*(i+.5)/n; dt=(2*np.pi-2*t0)/n/2*isi; s.K.lembar(f'{nm}__{bahan}',lambda a,b,t=t,dt=dt:s.Sb(t+np.asarray(a)*dt,np.asarray(b)*tinggi,s.sabuk_teb+cembung*(1-np.asarray(a)**2)),q,q,0.,teb,s.luar)
    return s
def _cakram_sabuk(s,nm,bahan,t=0.,v=0.,r=.041,tebal=.0022,cincin_=2,bonggol_=.010,o=.0050):      # cakram bundar di atas sabuk
    p=s.Sb(t,v,s.sabuk_teb+o); n=u_(s.luar(p)); u=u_(np.cross([0,1.,0],n)); e=np.linspace(0,2*np.pi,37)[:-1]; R=np.stack([u,n,np.cross(u,n)],1); bubut(s.K,f'{nm}__{bahan}',[-.0035,-.003,tebal,tebal+.0006,tebal+.0006+bonggol_*.6,tebal+.0006+bonggol_],[.0003,r*.985,r,r*.34,r*.26,.0003],40,R=R.T if False else R,T=p)
    for i in range(cincin_): q=r*(1-.22*i)-.002; s.K.pipa(f'{nm}__{bahan}',p+n*(tebal+.0006)+q*(np.cos(e)[:,None]*u+np.sin(e)[:,None]*np.cross(u,n)),.0016,True,ns=6)
    return s
Zirah.jubah=_jubah; Zirah.kalung=_kalung; Zirah.lempeng_badan=_lempeng_badan; Zirah.bilah_sabuk=_bilah_sabuk; Zirah.cakram_sabuk=_cakram_sabuk
# ---------------- helm ----------------
def _di(s,x,z):      # sudut dan ketinggian (t,f) titik kubah di atas denah (x,z)
    x,z=np.broadcast_arrays(np.asarray(x,float),np.asarray(z,float)); g=np.linspace(0,1,201); r=s.r_(g); t=np.arctan2(x,z-s.CZ); q=np.hypot(x,z-s.CZ)/s.Re(t); return t,np.interp(-q,-np.maximum.accumulate(r[::-1])[::-1],g)
def _garis_puncak(s,x=0.,f0=.02,n=61):      # garis dari dahi lewat puncak ke tengkuk pada jarak x dari tengah; hasil (t,f)
    zf=float(s.dasar(0.,f0)[2]); zb=float(s.dasar(np.pi,f0)[2]); z=s.CZ+np.interp(np.linspace(0,1,n),[0,1],[1,-1]); z=np.where(z>s.CZ,s.CZ+(z-s.CZ)*(zf-s.CZ),s.CZ+(z-s.CZ)*(s.CZ-zb)); z=s.CZ+np.where(z>s.CZ,np.sin(np.linspace(np.pi/2,-np.pi/2,n))*(zf-s.CZ),np.sin(np.linspace(np.pi/2,-np.pi/2,n))*(s.CZ-zb)); k=abs(x); z=np.where(np.abs(z-s.CZ)<1e-5,s.CZ+1e-5,z); return s.di(np.full(n,x)*1.,z)
def _rusuk_puncak(s,bahan,x=.031,r=.0022,f0=.02,nm='rusuk'):
    q=s.tahap(nm,22,[0,.06,0])
    for sg in((1,-1) if x else (1,)): t,f=s.garis_puncak(sg*x,f0); p=s(t,f,getattr(s,'teb',.0014)+r*.3); s.K.pipa(f'{q}__{bahan}',N.gaussian_filter1d(p,1.,axis=0,mode='nearest'),r,ns=8)
    return s
def _jambul_kuda(s,bahan,tinggi=.075,lebar=.010,f0=.06,ekor=.18,alas=None,n=420,r=.0016,dudukan=.006,nm='jambul',seed=2,dari=0.,sampai=1.,uban=None):
    """jambul bulu kuda berdiri dari dahi lewat puncak ke tengkuk, dengan ekor yang jatuh di belakang"""
    q=s.tahap(nm,8,[0,.22,0]); t,f=s.garis_puncak(0.,f0,81); i0,i1=int(dari*80),int(sampai*80); t,f=t[i0:i1+1],f[i0:i1+1]; P_=s(t,f,dudukan); n0=N.gaussian_filter1d(s.n(t,f),3,axis=0,mode='nearest'); n0[:,0]=0; n0=u_(n0); L=np.linspace(0,1,len(P_)); rng=np.random.default_rng(seed)
    if alas:
        for x in(-lebar*.8,lebar*.8): s.K.isi(f'{q}__{alas}',[Sj.pita(P_+[x,0,0]-n0*dudukan*.5,n0,.0022,dudukan*.7)])
        s.K.isi(f'{q}__{alas}',[Sj.pita(P_+n0*.0005,np.repeat([[1.,0,0]],len(P_),0),.0016,lebar*.9)])
    for i in range(n):
        u=rng.uniform(0,1); x=rng.normal(0,lebar*.42); p=np.array([np.interp(u,L,P_[:,k]) for k in range(3)]); d=u_(np.array([np.interp(u,L,n0[:,k]) for k in range(3)])+[rng.normal(0,.05)+x*3,0,rng.normal(0,.05)]); h=tinggi*rng.uniform(.88,1.04)*np.interp(u,[0,.10,.85,1],[.72,1,1,.9]); s.K.pipa(f'{q}__{bahan}',np.array([p+[x,0,0],p+[x,0,0]+d*h*.5,p+[x*1.3,0,0]+d*h]),r*np.array([1.,1.15,.45]),ns=3)
    for i in range(int(n*.45) if ekor else 0):
        u=rng.uniform(.86,1.); x=rng.normal(0,lebar*.55); p=np.array([np.interp(u,L,P_[:,k]) for k in range(3)])+[x,0,0]; l=ekor*rng.uniform(.75,1.05); e=np.linspace(0,1,7)[:,None]; th=np.pi*.5+e*1.25; c=p+np.cumsum(np.r_[[[0,0,0.]],np.c_[0*th[1:]+x*.2,np.cos(th[1:])*l/6,-np.sin(th[1:]-.35)*l/6*np.linspace(1,.15,6)[:,None]]],0); s.K.pipa(f'{q}__{bahan}',c,r*np.linspace(1.1,.5,7),ns=3)
    return s
def _pita_busur(s,bahan,t0,t1,f0,f1,teb=.0010,o=.0002,nm='lembar',urut=19,geser=(0,.03,.10),tepi=None,bentuk=None,nu=41,cermin_=False,mutiara=None):
    """pita yang hanya menutup sudut t0..t1 (derajat); bentuk(t): tambahan tinggi tepi atas dalam satuan f"""
    q=s.tahap(nm,urut,geser); ob=getattr(s,'teb',.0014)+o
    for a0,a1 in(((t0,t1),(-t1,-t0)) if cermin_ else ((t0,t1),)):
        F=lambda a,b,x=0.,a0=a0,a1=a1:(lambda t,v:s(t,f0+(f1-f0+(bentuk(t) if bentuk else 0))*v,x))(W(a0)+(W(a1)-W(a0))*(np.asarray(a)+1)/2,(np.asarray(b)+1)/2); s.K.lembar(f'{q}__{bahan}',F,np.linspace(-1,1,nu),np.linspace(-1,1,7),ob,teb,s.luar); e=np.linspace(-1,1,nu); kl=np.concatenate([F(e,0*e-1,ob+teb*.6),F(0*e[1:-1]+1,e[1:-1],ob+teb*.6),F(e[::-1],0*e+1,ob+teb*.6),F(0*e[1:-1]-1,e[1:-1][::-1],ob+teb*.6)])
        if tepi: s.K.pipa(f'{q}__{tepi}',kl,.0010,True,ns=5)
        if mutiara: L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(kl,axis=0),axis=1))]; x=np.arange(0,L[-1],.0062); p=np.stack([np.interp(x,L,kl[:,i]) for i in range(3)],1); paku(s.K,f'{q}__{mutiara}',p,s.luar(p),.0017,.0015)
    return s
def _batu(s,bahan,t,f,a=.005,b=.005,h=.0032,dudukan='emas',nm='batu',urut=14,geser=(0,.02,.14),kotak=False,o=.0010):
    """batu hias cembung di kubah; a, b setengah lebar dan setengah tinggi"""
    q=s.tahap(nm,urut,geser); ob=getattr(s,'teb',.0014)+o; th=np.linspace(0,2*np.pi,17); rr=np.linspace(1,0,5); sq=(lambda v:np.sign(v)*np.abs(v)**.45) if kotak else (lambda v:v); R=max(float(s.Re(t)*s.r_(np.clip(f,0,1))),.02)
    A,Rr=np.meshgrid(th,rr,indexing='ij'); x,y=a*Rr*sq(np.sin(A)),b*Rr*sq(np.cos(A)); S=s(t+x/R,f+y/s.LP,ob+h*np.sqrt(np.clip(1-Rr**2,0,1))); m=kisi(S); s.K.tambah(f'{q}__{bahan}',m[:3] if (m[1]*s.luar(m[0])).sum()>0 else (m[0],-m[1],m[2][:,::-1])); e=th[:-1]; s.K.pipa(f'{q}__{dudukan}',s(t+a*1.08*sq(np.sin(e))/R,f+b*1.08*sq(np.cos(e))/s.LP,ob+.0004),.0009,True,ns=5); return s
for _n,_f in dict(di=_di,garis_puncak=_garis_puncak,rusuk_puncak=_rusuk_puncak,jambul_kuda=_jambul_kuda,pita_busur=_pita_busur,batu=_batu).items(): setattr(Helm,_n,_f)

# ---------------- cakram di badan, pedang terhunus, bentuk perisai ----------------
def _cakram_badan(s,nm,bahan,t,y,r=.075,cembung=.014,tepi=.010,bahan_tepi=None,o=.0015,paku_=None):
    """cakram cembung menempel di dada atau punggung; t sudut (derajat), y tinggi pusat. Hasil (pusat, arah luar)"""
    U=np.minimum(s.B,.2); d=np.array([np.sin(W(t)),0,np.cos(W(t))]); c=np.array([0,y,s.CZ]); p=c+d*float(radius(U,s.lo,s.h,c[None],d[None],.36)[0]); e=np.linspace(0,2*np.pi,25)[:-1]; n=d
    for _ in range(3): u=u_(np.cross([0,1.,0],n)); v=np.cross(n,u); q=p+n*.06+r*.8*(np.cos(e)[:,None]*u+np.sin(e)[:,None]*v); h=radius(U,s.lo,s.h,q,np.repeat(-n[None],24,0)*-1,.08,-.12); A=np.c_[np.cos(e),np.sin(e),np.ones(24)]; k=np.linalg.lstsq(A,h,rcond=None)[0]; n=u_(n-(k[0]*u+k[1]*v)/(r*.8)*.8)
    u=u_(np.cross([0,1.,0],n)); v=np.cross(n,u); q=p+n*.06+(np.linspace(0,1,7)[:,None,None]*r*(np.cos(e)[:,None]*u+np.sin(e)[:,None]*v)).reshape(-1,3); h=radius(U,s.lo,s.h,q,np.repeat(n[None],len(q),0),.10,-.14); p=p+n*(.06+h.max()-.002+o); R=np.stack([u,n,np.cross(u,n)],1); a=np.linspace(0,1,9); rr=(r-tepi)*a
    bubut(s.K,f'{nm}__{bahan}',np.r_[0,.0012,.0016,.0016+cembung*(1-a[::-1]**2)][:],np.r_[r*.995,r,r-tepi,np.maximum(rr[::-1],.0003)],44,R=R,T=p); bubut(s.K,f'{nm}__{bahan}',[-.0012,-.0010],[.0003,r*.995],44,R=R,T=p); s.K.pipa(f'{nm}__{bahan_tepi or bahan}',p+n*.0008+r*(np.cos(e)[:,None]*u+np.sin(e)[:,None]*v),.0017,True,ns=6)
    if paku_: paku(s.K,f'{nm}__{paku_}',p+n*.0018+(r-tepi*.5)*(np.cos(e[::3])[:,None]*u+np.sin(e[::3])[:,None]*v),n,.0026,.0018)
    return p,n
def _tali_badan(s,nm,bahan,titik_,w=.008,teb=.0024,off=.0012,n=50):      # tali kulit yang menempel di permukaan, lewat titik-titik
    p=np.array(titik_,float); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; c=Cs(L,p)(np.linspace(0,L[-1],n)) if len(p)>2 else p[0]+(p[1]-p[0])*np.linspace(0,1,n)[:,None]; U=np.minimum(getattr(s,'BT',s.B),s.L); g=lambda q:u_(np.stack([sampel(U,s.lo,s.h,q+e)-sampel(U,s.lo,s.h,q-e) for e in np.eye(3)*.006],-1)+1e-9)
    for _ in range(25): c=c-g(c)*(np.clip(sampel(U,s.lo,s.h,c)-off-teb/2,-.03,.03))[:,None]*.8; c=N.gaussian_filter1d(c,1.,axis=0,mode='nearest')
    N_=N.gaussian_filter1d(g(c),2,axis=0,mode='nearest'); s.K.isi(f'{nm}__{bahan}',[Sj.pita(c,u_(np.cross(np.gradient(c,axis=0),N_)),teb,w)]); return c,N_
Zirah.cakram_badan=_cakram_badan; Zirah.tali_badan=_tali_badan
def pedang_tangan(T,nm,LB,lb,logam='besi',hias='besi',gagang_='gagang',RC=None,jenis='alur',palang=.085,GP=.050,bong='cakram',br=.023,bt=.011,turun=0.,L2=None,tb=.0028,ht=.0055,bonggol_bahan=None):
    """pedang terhunus: genggaman di 0, bilah ke +y"""
    bilah_pedang(T,f'{nm}__{logam}',LB,lb,YB=GP+.006,RC=RC,jenis=jenis,tb=tb); gagang_pedang(T,f'{nm}__{gagang_}',GP=GP); palang_pedang(T,f'{nm}__{hias}',GP+.004,L=palang,h=ht,t=.0078,turun=turun,L2=L2)
    if bong: bonggol(T,f'{nm}__{bonggol_bahan or hias}',-GP,bong,r=br,t=bt)
def bentuk_perisai(jenis,W_,H_,cekung=.05,atas=0.,cekung_atas=.0,tegak=0.):
    """permukaan depan perisai: 'tetes' (ujung atas bulat), 'segitiga' (atas datar), 'persegi'; atas = geser pusat genggaman; cekung = lengkung ke samping"""
    def S(u,v):
        u,v=np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float))
        if jenis=='tetes': k=np.where(v>.30,np.sqrt(np.clip(1-((v-.30)/.70)**2,.0008,1)),np.clip(1-np.clip((.30-v)/1.30,0,1)**1.9,.012,1))
        elif jenis=='segitiga': k=np.where(v>.25,1.-.02*np.clip((v-.25)/.75,0,1),np.clip(1-np.clip((.25-v)/1.25,0,1)**2.1,.014,1))
        else: k=1-.05*np.abs(v)**3
        x=u*k*W_/2; return np.stack([x,H_/2*v-atas-cekung_atas*(1-u**2)*np.clip(v,0,1)**5,-cekung*(2*x/W_)**2-tegak*v**2],-1)
    return S
def perisai_lengkap(K,jenis,W_,H_,cekung=.05,atas=0.,cekung_atas=0.,tegak=0.,**k):
    S=bentuk_perisai(jenis,W_,H_,cekung,atas,cekung_atas,tegak); perisai_papan(K,S,**k); D,B_=dalam_dari(S); return D,B_(k.get('TK',.008)),S
_pita0=Sj.pita; Sj.pita=lambda c,n,tb,h,*a,**k:_pita0(c,n,tb,np.asarray(h,float)[:,None] if np.ndim(h)==1 else h,*a,**k)      # lebar pita boleh berubah di sepanjang garis
# ---------------- zirah pelat: bilah bahu dan lengan, rok bilah, kancing ----------------
def _bilah_bahu(s,nm,bahan,s0,s1,n,sudut=100,teb=.0014,naik=.0036,tumpang=1.28,cembung=.0018,jns_tepi=None,balik=False,paku_=None,bentuk=None,nu=33,nv=6):
    """n bilah melengkung bertumpuk di bahu dan lengan atas, dari s0 sampai s1 menyusuri lengan. balik: bilah bawah menutup bilah atas. bentuk(a,v): tambahan jarak"""
    from scipy.interpolate import RegularGridInterpolator as RG
    U=np.minimum(s.B,s.L); KL=s._licin(U,naik); f,_=s.jalan_lengan(); h=(s1-s0)/n; us=np.linspace(-1,1,nu); vs=np.linspace(0,1,nv)
    for k in range(n):
        P_=[]
        for v in vs:
            x=s0+k*h+v*h*tumpang; c=f(x); t=u_(f(x,1)); u=u_(np.array([.25,1.,0])-t*(t@np.array([.25,1.,0]))); w=np.cross(t,u); m_=W(sudut)*min(1.,np.interp(x,[s0,.02,.10],[.90,1.,1.])); d=np.cos(us*m_)[:,None]*u+np.sin(us*m_)[:,None]*w; r=N.gaussian_filter1d(radius(KL.F,s.lo,s.h,np.broadcast_to(c,d.shape),d,.20),2.5,mode='nearest'); q=(1-v) if balik else v; P_.append(c+d*(r+teb*2.0*q+cembung*np.sin(np.pi*v)+(bentuk(us,(k+v)/n) if bentuk else 0))[:,None])
        P_=np.stack(P_,1); g=RG((us,vs),P_,bounds_error=False,fill_value=None); S=lambda a,b:g(np.stack(np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)),-1)); ct=f(s0+k*h+.5*h); K2=Kaku(); K2.lembar(f'{nm}__{bahan}',S,us,vs,0.,teb,lambda Q,ct=ct:Q-ct); K2.pipa(f'{nm}__{jns_tepi or bahan}',S(us,0*us+(0. if balik else 1.)),.0014,ns=5)
        if paku_: q=S(np.array([-.88,.88]),np.array([.5,.5])); paku(K2,f'{nm}__{paku_}',q+u_(q-ct)*teb,u_(q-ct),.0030,.0018)
        mid=S(np.array([0.]),np.array([.5])); 
        for sg in(1,-1):
            B_=bobot_titik(mid*[sg,1,1])
            for n_,m in K2.hasil().items():
                q=(tuple(m[:3])+(np.zeros((len(m[0]),2)),)); q=q if sg>0 else cermin([q])[0]; w_=np.repeat(B_,len(m[0]),0)
                if n_ in s.J: s.J[n_]=sambung([s.J[n_][:4],q]); s.W[n_]=np.concatenate([s.W[n_],w_])
                else: s.J[n_]=q; s.W[n_]=w_
    return s
def _rok_bilah(s,nm,bahan,y0,n,h=.036,ruang=.004,kembang=.0045,teb=.0014,jns_tepi=None,sisi=180.,lekuk=0.,ke_bawah=False,paku_=None):
    """n bilah mendatar mengelilingi pinggul mulai y0 ke bawah; tiap bilah sedikit lebih lebar. ke_bawah: bilah atas menutup bilah bawah"""
    T=TabungBadan(np.minimum(s.B,.2),s.lo,s.h,s.CZ,y0-h*n-.05,y0+.03,ruang,None,None,halus=(4.,4.)); us=np.linspace(-1,1,73); vs=np.linspace(0,1,6)
    for k in range(n):
        def S(a,b,k=k): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); t=a*W(min(sisi,179.9)); y=y0-h*k-h*1.25*b-lekuk*np.clip(np.cos(t),0,1)**3*(k+b)/n; r=T.r(t,np.maximum(y,y0-h*n-.02))+kembang*(k+b)+teb*2.2*(b if ke_bawah else 1-b); return np.stack([r*np.sin(t),y,T.CZ+r*np.cos(t)],-1)
        s.K.lembar(f'{nm}__{bahan}',S,us,vs,0.,teb,T.luar); s.K.pipa(f'{nm}__{jns_tepi or bahan}',S(us,0*us+(1. if ke_bawah else 0.)),.0015,ns=5); ke_bawah or s.K.pipa(f'{nm}__{jns_tepi or bahan}',S(us,0*us+1.),.0013,ns=5)
        if paku_: t=np.array([-.72,-.28,.28,.72]); q=S(t,0*t+.5); paku(s.K,f'{nm}__{paku_}',q+u_(T.luar(q))*teb,u_(T.luar(q)),.0030,.0018)
    return s
def _kancing(s,nm,bahan,y0,y1,n,t=0.,r=.0048,dx=0.,o=.0006,ganda=0.,rentang=None,jenis_tali=None):
    """sebaris kancing tegak di dada; ganda = setengah jarak dua baris; rentang(y) = setengah panjang tali kancing mendatar"""
    U=np.minimum(getattr(s,'BT',s.B),s.L); ys=np.linspace(y0,y1,n)
    for x in((ganda,-ganda) if ganda else (0.,)):
        d=np.repeat([[np.sin(W(t)),0,np.cos(W(t))]],n,0); c=np.stack([0*ys+x+dx,ys,0*ys+s.CZ],1); R=N.gaussian_filter1d(radius(U,s.lo,s.h,c,d,.30),.8,mode='nearest'); p=c+d*(R+o)[:,None]
        for q in p: s.K.bola(f'{nm}__{bahan}',q+d[0]*r*.35,r,(1,1,.72) if abs(t)<20 else (1,1,1),1)
    if rentang:
        for y in ys: x=np.linspace(-rentang(y),rentang(y),13); c=np.stack([x,0*x+y,0*x+s.CZ],1); d=np.repeat([[0,0,1.]],13,0); R=radius(U,s.lo,s.h,c,d,.30); s.K.pipa(f'{nm}__{jenis_tali or bahan}',c+d*(R+.0010)[:,None],.0017,ns=5)
    return s
Zirah.bilah_bahu=_bilah_bahu; Zirah.rok_bilah=_rok_bilah; Zirah.kancing=_kancing
def kalkan(S,R_=.31,cb=.060,pola=lambda i:'anyam_a',bahan=('anyam_a','anyam_b'),dalam='papan',umbo='besi',ur=.074,uh=.030,langkah=.0082,hias=None):
    """perisai anyaman: batang sepusat dililit benang. pola(i) memberi bahan lingkaran ke-i. Hasil (dalam, belakang, zf)"""
    dl,bl=perisai_lingkar(S,R_,cb,TK=.010,muka=bahan[0],dalam=dalam,umbo=None,tepi=bahan[1],rt=.0070); zf=lambda r:-cb*(np.asarray(r)/R_)**2
    for i,r in enumerate(np.arange(ur+.004,R_-.006,langkah)): a=np.linspace(0,2*np.pi,49); q=np.array([-.12,.5,1.12])*np.pi; rd=np.stack([np.sin(a),np.cos(a),0*a],1); no=np.cos(q)[None,:,None]*rd[:,None]+np.sin(q)[None,:,None]*np.array([0,0,1.]); V=rd[:,None]*r+np.array([0,0,zf(r)+.0008])+no*langkah*.55; m=kisi(V); g=(m[1]*no.reshape(-1,3)).sum()>0; S.tambah(f'perisai__{pola(i)}',(V.reshape(-1,3),u_(no).reshape(-1,3),m[2] if g else m[2][:,::-1]))
    bubut(S,f'perisai__{umbo}',np.array([.0004,.0030,.22*uh,.60*uh,.90*uh,uh])[::-1],[.0004,ur*.20,ur*.56,ur*.84,ur*.99,ur],44,R=np.array([[1.,0,0],[0,0,-1.],[0,1.,0]])); th=np.arange(8)*np.pi/4; paku(S,f'perisai__{umbo}',np.stack([ur*.90*np.sin(th),ur*.90*np.cos(th),0*th+.0045],1),[[0,0,1.]],.0036,.0026)
    return dl,bl,zf
def di_lantai(S,pusat,hadap,miring=0.,bawah=0.):
    """letakkan benda (ruang perisai) berdiri di lantai. pusat (x,z); hadap derajat dari depan ke kiri pemakai; miring = rebah ke belakang (derajat); bawah = y terendah benda. Hasil Kaku baru"""
    a,b=W(hadap),W(miring); Ry=np.array([[np.cos(a),0,np.sin(a)],[0,1,0],[-np.sin(a),0,np.cos(a)]]); Rx=np.array([[1,0,0],[0,np.cos(b),-np.sin(-b)],[0,np.sin(-b),np.cos(b)]]); R=Ry@Rx; T=np.array([pusat[0],0,pusat[1]],float); H_={n:(m[0]@R.T+T,m[1]@R.T)+tuple(m[2:]) for n,m in S.hasil().items()}; lo=min(m[0][:,1].min() for m in H_.values()); return {n:(m[0]+[0,yF+.0015-lo,0],)+tuple(m[1:]) for n,m in H_.items()}

# ---------------- hiasan timbul, sisik helm, senapan ----------------
def lidah(K,nm,p,n,u,pj,lb,tg=.0016):
    """lidah timbul berbentuk atap (6 sisi) di titik p, normal n, arah panjang u; pj, lb, tg setengah ukuran (boleh larik)"""
    p,n,u=[np.atleast_2d(np.asarray(q,float)) for q in(p,n,u)]; n=u_(np.broadcast_to(n,p.shape)); u=np.broadcast_to(u,p.shape); u=u_(u-n*(u*n).sum(-1,keepdims=True)); w=np.cross(n,u); pj,lb,tg=[np.broadcast_to(np.asarray(q,float),(len(p),))[:,None] for q in(pj,lb,tg)]
    A=[p-u*pj,p-u*pj*.55+w*lb,p+u*pj*.55+w*lb*.8,p+u*pj,p+u*pj*.55-w*lb*.8,p-u*pj*.55-w*lb,p+n*tg]; V=[];Nn=[]
    for i in range(6):
        T_=np.stack([A[i],A[(i+1)%6],A[6]],1); m=u_(np.cross(T_[:,1]-T_[:,0],T_[:,2]-T_[:,0])); b=(m*n).sum(-1)<0; T_[b]=T_[b][:,::-1]; m[b]*=-1; V.append(T_.reshape(-1,3)); Nn.append(np.repeat(u_(m*.6+n*.4),3,0))
    V=np.concatenate(V); K.tambah(nm,(V,np.concatenate(Nn),np.arange(len(V)).reshape(-1,3)))
def _sisik_helm(s,bahan,f0=.02,f1=.92,w=.020,h=.026,step=.016,teb=.0009,nm='sisik',urut=18,tali=None):
    q=s.tahap(nm,urut,[0,.03,.08]); us=np.linspace(-1,1,5); vs=np.linspace(0,1,5); n=int((f1-f0)*s.LP/step)
    for k in range(n,-1,-1):
        f=f0+k*step/s.LP; R=float(s.Re(1.)*s.r_(min(f+.5*h/s.LP,.985))); m=max(5,int(round(2*np.pi*R/w)))
        for i in range(m):
            t0=(i+.5*(k%2))*2*np.pi/m
            def S(a,b,t0=t0,f=f,R=R,m=m): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); x=a*(np.pi/m)*.98*np.sqrt(np.clip(1-np.clip((b-.45)/.55,0,1)**2,.04,1)); return s(t0+x,np.clip(f+(1-b)*h/s.LP,0,.995),.0008+.0026*b+.0008*(1-a**2))
            s.K.lembar(f'{q}__{bahan}',S,us,vs,0.,teb,s.luar)
    return s
Helm.sisik=_sisik_helm
def tali_pola(s,nm,bahan,c,w,jarak=.014,pj=.006,lb=.0035,tg=.0018):      # lempeng kecil sepanjang tali badan; c, N_ dari tali_badan
    c,N_=c; L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))]; x=np.arange(jarak/2,L[-1],jarak); p=np.stack([np.interp(x,L,c[:,i]) for i in range(3)],1); n=u_(np.stack([np.interp(x,L,N_[:,i]) for i in range(3)],1)); d=u_(np.stack([np.interp(x,L,np.gradient(c[:,i])) for i in range(3)],1)); lidah(s.K,f'{nm}__{bahan}',p+n*.0013,n,np.cross(n,d),w,lb,tg)
Zirah.tali_pola=tali_pola
def _gorget(s,nm,bahan,lebar=.085,tegak=.030,yk=-.128,miring=.020,ruang=.004,sisik=None,sw=.026,baris=(.42,.68,.94),paku_=None,tepi=None,teb=.0015):
    """pelindung leher: kerah tegak lalu melebar di atas bahu. sisik = bahan sisik yang menutup bagian yang melebar"""
    from scipy.interpolate import RegularGridInterpolator as RG
    U=np.minimum(s.B,s.L); t=np.linspace(-np.pi,np.pi,73); d=np.stack([np.sin(t),0*t,np.cos(t)],-1); yy=yk-miring*np.cos(t); hal=lambda q,g=3.: np.r_[(z:=N.gaussian_filter1d(q[:-1],g,mode='wrap')),z[0]]
    jari=lambda y: radius(U,s.lo,s.h,np.stack([0*t,y,0*t-.004],-1),d,.24); R=hal(jari(yy))+ruang+.002; Ra=np.clip(hal(np.maximum(jari(yy+tegak),jari(yy+tegak*.5)))+ruang+.002,R-.006,R+.022); sv=np.linspace(0,1,11); G=np.zeros((73,13,3))
    # bagian yang melebar: menyusuri permukaan badan sejauh lebar, diukur menurut panjang lengkungnya
    rr=R[:,None]+np.linspace(0,.13,66)[None]; ys=yy[:,None,None]+.004-np.linspace(0,.26,131)[None,None]; x,z=rr*np.sin(t)[:,None],-.004+rr*np.cos(t)[:,None]; B3=lambda q:np.broadcast_to(q,(73,66,131))
    D=sampel(U,s.lo,s.h,np.stack([B3(x[...,None]),B3(ys),B3(z[...,None])],-1).reshape(-1,3)).reshape(73,66,131)<0; h=np.where(D.any(2),yy[:,None]+.004-D.argmax(2)*.002,yy[:,None]-.26)
    h=np.minimum.accumulate(h,1); h=N.gaussian_filter(np.r_[h[:-1],h[:-1],h[:-1]],(2.2,1.6),mode='nearest')[72:145]; h[:,0]=np.minimum(h[:,0],yy+.004); w=np.c_[0*t,np.cumsum(np.hypot(np.diff(rr,axis=1),np.diff(h,axis=1)),1)]
    for k in range(73): lb=lebar*(1+.20*np.clip(np.cos(t[k]),0,1)); r_=np.interp(sv*lb,w[k],rr[k])+ruang*.6; G[k,2:]=np.stack([r_*np.sin(t[k]),np.interp(sv*lb,w[k],h[k])+ruang+.0015,-.004+r_*np.cos(t[k])],1)
    for c_,f_ in((1,.5),(0,1.)): r_=R+(Ra-R)*f_; G[:,c_]=np.stack([r_*np.sin(t),hal(G[:,2,1])+tegak*f_,-.004+r_*np.cos(t)],1)
    G[-1]=G[0]; v=np.r_[-.30,-.15,sv]; f=RG((t,v),G,bounds_error=False,fill_value=None); F=lambda a,b:f(np.stack(np.broadcast_arrays((np.asarray(a,float)+np.pi)%(2*np.pi)-np.pi,np.asarray(b,float)),-1)); up=lambda Q:np.stack([Q[...,0]*.6,0*Q[...,1]+.06,Q[...,2]*.6],-1)
    s.K.lembar(f'{nm}__{bahan}',lambda a,b:F(np.clip(a,-np.pi+1e-4,np.pi-1e-4),b),np.linspace(-np.pi,np.pi,73),v,0.,teb,up); e=np.linspace(-np.pi,np.pi,73)[:-1]; s.K.pipa(f'{nm}__{tepi or bahan}',F(e,0*e-.30),.0026,True,ns=6); s.K.pipa(f'{nm}__{tepi or bahan}',F(e,0*e+1.),.0020,True,ns=6)
    if sisik:
        for k,b0 in enumerate(baris[::-1]):
            r=float(np.linalg.norm(F(np.array([1.5]),np.array([b0]))[0]*[1,0,1])); m=int(2*np.pi*r/sw)
            for i in range(m):
                t0=(i+.5*(k%2))*2*np.pi/m
                def S(a,b,t0=t0,m=m,b0=b0): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); x=a*(np.pi/m)*.98*np.sqrt(np.clip(1-np.clip((b-.45)/.55,0,1)**2,.04,1)); return F(t0+x,np.clip(b0-.36+.40*b,-.02,1.12))+np.array([0,1.,0])*(.0016+.0026*b)[...,None]
                s.K.lembar(f'{nm}__{sisik}',S,np.linspace(-1,1,5),np.linspace(0,1,5),0.,.0010,up)
    if paku_: a=np.arange(22)*2*np.pi/22; p=F(a,0*a+.02); paku(s.K,f'{nm}__{paku_}',p+[0,.0026,0],u_(up(p)),.0042,.0028)
    s.tambah_medan((nm,)); return s
Zirah.gorget=_gorget
