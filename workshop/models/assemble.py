# Fungsi penyusunan yang dipakai bersama oleh paket zirah baru: bobot kulit, badan yang disembunyikan, sikap siaga, kain dari kisi, dan pencarian letak perisai.
# Dijalankan dari toolkit.py tiap paket dengan exec, jadi memakai nama dari modelkit.py dan toolkit lama (SINI, sampel, ix, P, J, ...).
import scipy.sparse as sp_, contextlib, gc
import modelkit as _bk
F4=np.float32; W=np.radians; I3=np.eye(3); _LO=np.array([-.47,yF-.04,-.40]); _MD={}
def _medan():
    if not _MD: q=np.load(SINI+'medan.npz'); _MD.update({n:q[n] for n in('dT','dA')})
    return _MD
def seperti_kulit(m,ulang=2):      # bobot diambil dari titik kulit manekin yang tepat di bawahnya, supaya semua lapisan bergerak sama
    a,_,f=MANEKIN['manekin'][:3]; f=np.asarray(f); L=np.linalg.norm(np.cross(a[f[:,1]]-a[f[:,0]],a[f[:,2]]-a[f[:,0]]),axis=1)/2; i=np.repeat(np.arange(len(f)),np.maximum(3,(L/.0015**2).astype(int))); w=np.random.default_rng(0).dirichlet([1,1,1],len(i)); d,k=cKDTree(np.einsum('kj,kjd->kd',w,a[f[i]])).query(np.asarray(m[0]),k=24); h=1/(d+.004)**2; h/=h.sum(1,keepdims=True); B=np.einsum('nk,nkj,nkjb->nb',h,w[k],BOBOT_M['manekin'][f[i[k]]])
    _,g=np.unique(np.round(m[0],5),axis=0,return_inverse=True); g=g.ravel(); F=g[np.asarray(m[2])]; k=g.max()+1; G=np.zeros((k,nb)); np.add.at(G,g,B); G/=np.bincount(g)[:,None]; e=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]); A=sp_.coo_matrix((np.ones(len(e)),e.T),(k,k)).tocsr(); A=((A+A.T)>0).astype(float); D=sp_.diags(1/np.maximum(np.asarray(A.sum(1)).ravel(),1))
    for _ in range(ulang): G=.5*G+.5*(D@A@G)
    return G[g]
def bagi_badan(m,B):      # bagian badan di bawah ketiak tidak ikut lengan yang tergantung di sampingnya
    q=_medan(); v=np.asarray(m[0]); k=(v[:,1]<-.392)&(sampel(q['dT'],_LO,.004,v)<sampel(q['dA'],_LO,.004,v)-.002); B=B.copy(); B[k]=0; B[k,0]=1; return B
def ke_badan(m,B,y0=-.43,l=.05):      # di bawah y0 kain yang melebar hanya ikut badan, tidak tertarik tangan
    w=ss((y0-np.asarray(m[0])[:,1])/l)[:,None]; B=B*(1-w); B[:,0]+=w[:,0]; return B
def kaku(m,**w):      # bobot tetap untuk satu jala kaku, misalnya kaku(m,lengan_ki=.4): sisanya ikut badan
    B=np.zeros((len(m[0]),nb)); B[:,0]=1-sum(w.values())
    for n,x in w.items(): B[:,ix[n]]=x
    return B
def potong_(m,k): f=np.asarray(m[2])[k]; u,f2=np.unique(f,return_inverse=True); return (np.asarray(m[0])[u],np.asarray(m[1])[u],f2.reshape(-1,3))+tuple(None if q is None else np.asarray(q)[u] for q in m[3:]),u
def badan_terpisah(tutup=None):      # badan di bawah baju dipisah menjadi 'tubuh' supaya bisa disembunyikan; tutup(c,lengan) memilih segitiganya
    mm,bm=MANEKIN['manekin'],BOBOT_M['manekin']; c=np.asarray(mm[0])[np.asarray(mm[2])].mean(1); lgn=bm[np.asarray(mm[2])].mean(1)[:,1:].sum(1)>.5; k=tutup(c,lgn) if tutup else (c[:,1]<-.17)&(c[:,1]>yC-.02)&((np.abs(c[:,0])<.21)|lgn)&~(lgn&(c[:,1]<-.715)); a,u1=potong_(mm,~k); b,u2=potong_(mm,k); return dict(manekin=a[:3],tubuh=b[:3]),dict(manekin=bm[u1],tubuh=bm[u2])
def siaga(buka_=16,tekuk=8): s={}; [s.update({f'lengan_{d}':sumbu([0,0,1],g*buka_),f'siku_{d}':sumbu([0,0,1],-g*tekuk)}) for d,g in(('ki',1),('ka',-1))]; return {n:R for n,R in s.items() if n.endswith('ki')},{n:R for n,R in s.items() if n.endswith('ka')}
buka=lambda T,f:{n:Ro.from_rotvec(Ro.from_matrix(R).as_rotvec()*f).as_matrix() for n,R in T.items()}      # genggaman yang baru sebagian menutup
KUTUB=[[-.35,-1,-.35],[-.55,-1,-.30],[-1,-.4,-.4],[-.8,-1,-.4],[-1,0,-.6],[-.5,-1,-.8],[-1,-.8,0]]      # arah siku kanan yang dicoba ik()
def pegang_kanan(titik,poros,G,NZ,NL,sa,geser=(.045,-.01,-.075),kutub=KUTUB,**k):      # jalur lengan kanan: siaga pada langkah NZ, menggenggam pada langkah NL. Hasil (jalur, pose akhir)
    setg(G); AK,El,_=ik('ka',list(titik),list(poros),kutub,**k); DK,_,_=ik('ka',(np.array(titik)+geser).tolist(),list(poros),[(El-P['shoulder']*mir).tolist()]+kutub); nol={n:I3 for n in G['ka']}|{'hasta_ka':I3,'tangan_ka':I3}
    return [{'t':NZ+.1,'pose':{n:I3 for n in sa}|nol},{'t':NZ+.7,'pose':sa|nol},{'t':NL,'pose':sa|nol},{'t':NL+.45,'pose':DK|buka(G['ka'],.25)},{'t':NL+.72,'pose':AK|buka(G['ka'],.45)},{'t':NL+.9,'pose':AK|G['ka']}],AK|G['ka']
class Kain:      # penampung jala kain dari kisi: ambil() memindahkan jala terakhir, menggabung nama yang sama, dan membuat uv tanpa segitiga terpuntir di sambungan
    def __init__(s): s.o={}
    def ambil(s,nm,n2,fu=None,putar_=None,bagi=None):
        o=s.o; v,n,f=[np.asarray(a) for a in (lapis[n2] if bagi else lapis.pop(n2))[:3]]; uv=None
        if bagi: f=f[bagi(v[f].mean(1))]; u_i,f=np.unique(f,return_inverse=True); f=f.reshape(-1,3); v,n=v[u_i],n[u_i]
        if fu is not None:
            uv=fu(v); f=f.copy()
            if putar_: u=uv[f][...,0]; bd=(u.max(1)-u.min(1))>putar_/2; k=np.unique(f[bd][u[bd]<u[bd].max(1,keepdims=True)-putar_/2]); pt=np.arange(len(v)); pt[k]=len(v)+np.arange(len(k)); g=f[bd]; f[bd]=np.where(u[bd]<u[bd].max(1,keepdims=True)-putar_/2,pt[g],g); v=np.concatenate([v,v[k]]); n=np.concatenate([n,n[k]]); uv=np.concatenate([uv,uv[k]+[putar_,0]])
        if nm in o: a=o[nm]; o[nm]=(np.concatenate([a[0],v]),np.concatenate([a[1],n]),np.concatenate([a[2],f+len(a[0])]))+((np.concatenate([a[3],uv]),) if uv is not None else ())
        else: o[nm]=(v,n,f)+((uv,) if uv is not None else ())
    def buat(s,g,nm,f,n,fu=None,putar_=None): jala(g,'_k',f.astype(F4),n); s.ambil(nm,'_k',fu,putar_)
def sambung(L):      # beberapa jala menjadi satu
    k=0; F=[]
    for m in L: F.append(np.asarray(m[2])+k); k+=len(m[0])
    n=min(len(m) for m in L); return tuple(np.concatenate([np.asarray(m[i]) for m in L]) for i in(0,1))+(np.concatenate(F),)+tuple(np.concatenate([np.asarray(m[i]) for m in L]) for i in range(3,n))
def di_atas(S,a0,b0,off=0.,rujuk=lambda q:q*[1,0,1],putar_=0.,e=1e-3):      # ke(q): titik datar (x,y,z) dalam meter menjadi titik di permukaan S(a,b) sekitar (a0,b0); z = tinggi dari permukaan
    da=np.linalg.norm(S(np.array(a0+e),np.array(b0))-S(np.array(a0-e),np.array(b0)))/(2*e); db=np.linalg.norm(S(np.array(a0),np.array(b0+e))-S(np.array(a0),np.array(b0-e)))/(2*e); c,s=np.cos(putar_),np.sin(putar_)
    def ke(q):
        q=np.asarray(q,float); x,y=q[...,0]*c-q[...,1]*s,q[...,0]*s+q[...,1]*c; a,b=a0+x/da,b0+y/db; n=normal(S,a,b); p=S(a,b); n=n*np.sign((n*rujuk(p)).sum(-1,keepdims=True)); return p+n*(q[...,2:]+(np.broadcast_to(off(a,b),np.shape(a))[...,None] if callable(off) else off))
    return ke
def bulatkan(w,h,r,n=5):      # garis tepi persegi w x h bersudut bulat, berlawanan arah jarum jam
    o=[]
    for (sx,sy),a0 in zip(((1,-1),(1,1),(-1,1),(-1,-1)),(-90,0,90,180)):
        for a in np.radians(np.linspace(a0,a0+90,n)): o.append([sx*(w/2-r)+r*np.cos(a),sy*(h/2-r)+r*np.sin(a)])
    return np.array(o)
def bilah_tepi(k,nm,S,us,vs,off,teb,rujuk,bentuk=None,tepi=None,uv=None):      # lembar satu lapis bertebal; bentuk(U,V) menggeser titik parameter (sudut bulat, tepi lengkung). tepi = jari-jari gulungan tepi
    S2=(lambda a,b:S(*bentuk(a,b))) if bentuk else S; k.lembar(nm,S2,us,vs,off,teb,rujuk,uv=uv)
def cari_pegangan(PRS,masuk,G,titik,gps,pos,kutub,HZ,poros=(0,1,0),hadap=45,putar_=range(-180,180,10),nilai=lambda *a:0.,tegak=6.):
    """letak perisai yang digenggam tangan kiri. masuk(L): seberapa dalam (m) titik L (ruang perisai) menembus papan. poros: arah pegangan di ruang perisai. HZ: [x,y,z] titik genggam di ruang perisai. titik(KI): titik badan pada pose itu. Hasil (KI,Rm,Tm,siku,gp,po)"""
    setg(G); best=None; a3=np.asarray(poros,float); i=ix['tangan_ki']
    for gp in gps:
        for po in pos:
            with contextlib.redirect_stdout(io.StringIO()): r_=ik('ki',list(gp),list(po),kutub)
            KI={**r_[0],**G['ki']}; R,T=dunia(KI); Rh=R[i]; gw=Rh@(G['CG']-pos_(i))+T[i]; ax=u_(Rh@G['PX']); ax=ax*np.sign(ax@np.asarray(po,float)); m0=Rh@G['PM']; m0=u_(m0-ax*(m0@ax)); pts=None
            for ro in putar_:
                z=sumbu(ax,ro)@m0
                if a3[1]>.5: Rm=np.stack([np.cross(ax,z),ax,z],1)
                else: x=ax*np.sign(a3[0]); Rm=np.stack([x,np.cross(z,x),z],1)
                hd=np.degrees(np.arctan2(z[0],z[2])); b0=abs((hd-hadap+180)%360-180)*.03+abs(Rm[1,2])*tegak+max(0,1-Rm[1,1])*tegak*3
                if best is not None and b0>best[0]: continue
                if pts is None: pts=titik(KI)
                Tm=gw-Rm@np.asarray(HZ,float); L=(pts-Tm)@Rm; d=masuk(L); b_=b0+np.maximum(d,0).max()*400+(d>0).sum()*.02+nilai(gp,Rm,Tm,KI)
                if best is None or b_<best[0]: best=(b_,KI,Rm,Tm,r_[1],gp,po,ro,float(np.maximum(d,0).max()),int((d>0).sum()),float(hd))
    b_,KI,Rm,Tm,El,gp,po,ro,dm,nt,hd=best; print('perisai nilai %.2f'%b_,'genggam',gp,'poros',po,'putar',ro,'tembus mm',round(dm*1000,1),'titik',nt,'hadap',round(hd),'normal',Rm[:,2].round(2),'pusat',Tm.round(3)); return KI,Rm,Tm,El,gp,po
pos_=lambda i:pos[i]
def pegang_kiri(KI,El,gp,po,Z,G,NZ,NS,sk,mundur=.07):      # jalur lengan kiri: siaga pada langkah NZ, menggenggam pada langkah NS
    setg(G); KD=ik('ki',(np.array(gp)-np.asarray(Z)*mundur).tolist(),list(po),[(El-P['shoulder']).tolist()])[0]; nk={n:I3 for n in G['ki']}|{'hasta_ki':I3,'tangan_ki':I3}
    return [{'t':NZ+.1,'pose':{n:I3 for n in sk}|nk},{'t':NZ+.7,'pose':sk|nk},{'t':NS,'pose':sk|nk},{'t':NS+.45,'pose':KD|buka(G['ki'],.35)},{'t':NS+.70,'pose':KI|buka(G['ki'],.55)},{'t':NS+.9,'pose':KI}]
class TabungBadan:      # permukaan zirah kaku di sekeliling badan: S(t,y), t = sudut dari depan (kiri pemakai positif). Selalu di luar kain bd, dan paling sedikit selonjong ax x az (fungsi y)
    def __init__(s,bd,lo,h,CZ,y0,y1,ruang=.004,ax=None,az=None,pang=2.5,atas=-.25,halus=(3.,2.5),tegak=0.):
        from scipy.interpolate import RegularGridInterpolator as RG; s.CZ=CZ; r_=tabel_(bd,lo,h,CZ,y0,y1,3.,3.); s.Y=np.linspace(y0,y1,int((y1-y0)/.006)); s.A=np.linspace(0,2*np.pi,145); R=r_(s.A[None],s.Y[:,None])+ruang; s.ax,s.az,s.pang=ax,az,pang
        if ax: R=np.maximum(R,s.lonjong(s.A[None],ax(s.Y)[:,None],az(s.Y)[:,None])*np.where(s.Y>atas,0.,1.)[:,None])
        if tegak: C=N.minimum_filter1d(N.maximum_filter1d(np.concatenate([R[:1]]*30+[R]),45,axis=0),45,axis=0)[30:]; R=np.where(s.Y[:,None]<-.34,np.maximum(R,(1-tegak)*R+tegak*C),R)
        s.R=N.gaussian_filter(np.concatenate([R[:,:-1]]*3,1),halus,mode='nearest')[:,144:289]; s.f=RG((s.Y,s.A),s.R,bounds_error=False,fill_value=None)
    def lonjong(s,t,a,b): return (np.abs(np.sin(t)/a)**s.pang+np.abs(np.cos(t)/b)**s.pang)**(-1/s.pang)
    def r(s,t,y):
        t,y=np.broadcast_arrays(np.asarray(t,float),np.asarray(y,float)); r=s.f(np.stack([np.clip(y,s.Y[0],s.Y[-1]),np.mod(t,2*np.pi)],-1)).reshape(t.shape); return np.where(y<s.Y[0]+.02,np.maximum(r,s.lonjong(t,s.ax(y),s.az(y))),r) if s.ax else r
    def __call__(s,t,y,o=0.): t,y=np.broadcast_arrays(np.asarray(t,float),np.asarray(y,float)); r=s.r(t,y)+o; return np.stack([r*np.sin(t),y,s.CZ+r*np.cos(t)],-1)
    def luar(s,Q): return (Q-[0,0,s.CZ])*[1,0,1]
class TabungAnggota:      # permukaan halus di sekeliling lengan atau tungkai: S(t,x), x = jarak dari pus sepanjang arah, t = sudut dari uu ke vv
    def __init__(s,F_,lo,h,pus,arah,uu,vv,x0,x1,lebih,n=41,halus=(4,3),rmaks=.12):
        from scipy.interpolate import RegularGridInterpolator as RG; s.p,s.d,s.u,s.v,s.x0,s.x1=np.asarray(pus,float),arah,uu,vv,x0,x1; x=np.linspace(x0,x1,n); a=np.linspace(0,2*np.pi,73); A,X=np.meshgrid(a,x); D=np.cos(A)[...,None]*uu+np.sin(A)[...,None]*vv; R=radius(F_,lo,h,s.p+X[...,None]*arah,D,rmaks); s.R=N.gaussian_filter(np.concatenate([N.maximum_filter(R,(3,3))[:,:-1]]*3,1),halus,mode='nearest')[:,72:145]+lebih; s.g=RG((x,a),s.R,bounds_error=False,fill_value=None)
    def r(s,t,x): t,x=np.broadcast_arrays(np.asarray(t,float),np.asarray(x,float)); return s.g(np.stack([np.clip(x,s.x0,s.x1),np.mod(t,2*np.pi)],-1)).reshape(t.shape)
    def __call__(s,t,x,o=0.): t,x=np.broadcast_arrays(np.asarray(t,float),np.asarray(x,float)); r=s.r(t,x)+o; return s.p+x[...,None]*s.d+r[...,None]*(np.cos(t)[...,None]*s.u+np.sin(t)[...,None]*s.v)
    def luar(s,Q): return Q-(s.p+((Q-s.p)@s.d)[...,None]*s.d)
def sumbu_anggota(a,b,acuan):      # arah a ke b, lalu dua sumbu tegak lurus; yang pertama paling dekat dengan acuan
    f=u_(np.asarray(b)-a); u=u_(np.asarray(acuan,float)-f*(np.asarray(acuan,float)@f)); return f,u,np.cross(f,u)
def garis_tepi(G,n=60):      # titik parameter keliling bujur sangkar -1..1
    e=np.linspace(-1,1,n); return np.concatenate([e,0*e[1:]+1,e[::-1][1:],0*e[1:-1]-1]),np.concatenate([0*e-1,e[1:],0*e[1:]+1,e[::-1][1:-1]])
def pelat_tepi(kk,nm,F,off,rujuk,jns,nu=25,nv=21,sudut=(.05,.05),pk=10,teb=.0012,gulung=0.,jns_gulung=None,kelim=None,rk=.0016,paku_=None):
    """satu pelat: F(a,b) memetakan bujur sangkar -1..1 ke permukaan; sudutnya dibulatkan. gulung = jari-jari tepi yang digulung; kelim = nama bahan kelim di sisi dalam; paku_ = (bahan, jarak, masuk, r, h). Hasil G(a,b) sesudah pembulatan"""
    G=lambda a,b:F(a*(1-sudut[0]*np.abs(b)**pk),b*(1-sudut[1]*np.abs(a)**pk)); c_=lambda n:np.sin(np.linspace(-np.pi/2,np.pi/2,n))*.35+np.linspace(-1,1,n)*.65; kk.lembar(f'{nm}__{jns}',G,c_(nu),c_(nv),off,teb,rujuk)
    A,B=garis_tepi(G); P_=G(A,B); arah=lambda a,b,Q:(lambda n:n*np.sign((n*rujuk(Q)).sum(-1,keepdims=True)))(normal(G,np.clip(a,-.998,.998),np.clip(b,-.998,.998))); nn=arah(A,B,P_); L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(np.vstack([P_,P_[:1]]),axis=0),axis=1))]); s_=np.linspace(0,L[-1],max(int(L[-1]/.0085),12)+1)[:-1]; cl=lambda V:np.stack([np.interp(s_,L,np.append(V[...,i],V[0,i])) for i in range(3)],1); pe,pn=cl(P_+nn*off),cl(nn)
    if kelim: kk.pipa(f'{nm}__{kelim}',pe-pn*.0004,rk,True,ns=6)
    if gulung: kk.pipa(f'{nm}__{jns_gulung or jns}',pe+pn*teb*.5,gulung,True,ns=6)
    if paku_:
        bh,jarak,masuk,r,h=paku_; La=np.linalg.norm(G(np.array(1.),B)-G(np.array(-1.),B),axis=1)/2; Lb=np.linalg.norm(G(A,np.array(1.))-G(A,np.array(-1.)),axis=1)/2; a2,b2=np.clip(A,-(1-masuk/La),1-masuk/La),np.clip(B,-(1-masuk/Lb),1-masuk/Lb); Q=G(a2,b2); l2=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(np.vstack([Q,Q[:1]]),axis=0),axis=1))]); j=np.clip(np.searchsorted(l2,np.linspace(0,l2[-1],int(l2[-1]/jarak)+1)[:-1]),0,len(Q)-1); n2=arah(a2,b2,Q); paku(kk,f'{nm}__{bh}',(Q+n2*(off+teb))[j],n2[j],r,h)
    return G
def sarung_kulit(tebal=.0014,bagi=None,lengan=0.):      # sarung tangan kulit tipis: kulit tangan manekin yang digembungkan, dengan bobot yang sama. bagi(v) memilih titik yang dipakai; lengan = panjang sambungan ke atas pergelangan (m)
    m,B=MANEKIN['tangan'],BOBOT_M['tangan']; v,n,f=[np.asarray(a) for a in m[:3]]
    if lengan: a,an,af=[np.asarray(q) for q in MANEKIN['manekin'][:3]]; w=np.where(a[:,:1]>0,1.,-1.)*[1.,0,0]+[0,1.,1.]; s=(a*w-P['elbow'])@u_(P['hand']-P['elbow'])-np.linalg.norm(P['hand']-P['elbow']); k=(s>-lengan)&(np.abs(a[:,0])>.24)&(a[:,1]<-.55)&(a[:,1]>-.80); af=af[k[af].all(1)]; f=np.concatenate([f,af+len(v)]); v=np.concatenate([v,a]); n=np.concatenate([n,an]); B=np.concatenate([B,BOBOT_M['manekin']]); u,f=np.unique(f,return_inverse=True); f=f.reshape(-1,3); v,n,B=v[u],n[u],B[u]
    _,g=np.unique(np.round(v,5),axis=0,return_inverse=True); g=g.ravel(); s=np.zeros((g.max()+1,3)); np.add.at(s,g,n); n2=u_(s)[g]
    if bagi is not None: f=f[bagi(v)[f].all(1)]; u,f=np.unique(f,return_inverse=True); f=f.reshape(-1,3); v,n2,B=v[u],n2[u],B[u]
    return (v+n2*tebal,n2,f),B
