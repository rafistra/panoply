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
