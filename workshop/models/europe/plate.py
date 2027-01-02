# Alat bersama zirah pelat penuh 1480-1590: tekstur alur dan etsa, helm tertutup, pelindung bahu, siku, sarung tangan, rok bilah, kaki, dan sepatu besi.
# Dipakai dari workshop/models/<id>/build.py; baris pertama menjalankan greek/kit.py (yang memuat eastern/kit.py). Semua ukuran dalam meter.
# Semua lembar di sini membawa koordinat gambar (uv) dalam satuan ubin, jadi alur dan pita emas bisa mengikuti bentuk pelat.
exec(compile(open('/home/claude/zirah/bengkel/greek/kit.py').read(),'greek/kit.py','exec'))
from scipy.interpolate import RegularGridInterpolator as RGI
[v.setdefault('dua',True) for k,v in BAHAN.items() if k in('kuningan','emas','perak')]; BAHAN.update(lubang=_p('#0b0a0a',0,.95),sarung_kulit=POLA['kulit']('#7d5c3c'))
halus1=lambda x,a,b:ss((np.asarray(x,float)-a)/(b-a))
# ---------------- tekstur: kolom = u, baris = v (ubin berulang) ----------------
def _as(Z): d=os.path.join(os.getcwd(),'assets/site/armours',Z.id)+'/'; os.makedirs(d,exist_ok=True); return d
def simpan_ubin(Z,nm,c,h=None,kasar=.3,logam=1.,tinggi=1.,**k):
    """tulis warna c (H,W,3; 0..255), tinggi h (piksel), kasar, dan logam menjadi ubin; hasilnya isi bahan"""
    D=_as(Z); H_,W_=c.shape[:2]; Image.fromarray(np.clip(c,0,255).astype('uint8')).save(D+nm+'_c.jpg',quality=90); o=np.zeros((H_,W_,3)); o[...,0]=1; o[...,1]=kasar; o[...,2]=logam; Image.fromarray(np.clip(o*255,0,255).astype('uint8')).save(D+nm+'_r.jpg',quality=88); b=dict(jenis='ubin',peta=nm+'_c.jpg',orm=nm+'_r.jpg',logam=1,kasar=1,dua=True,**k)
    if h is not None: gx=(np.roll(h,-1,1)-np.roll(h,1,1))/2*tinggi; gy=(np.roll(h,-1,0)-np.roll(h,1,0))/2*tinggi; n=u_(np.stack([-gx,-gy,1+0*gx],-1)); Image.fromarray(np.round(n*127.5+127.5).astype('uint8')).save(D+nm+'_n.webp',quality=92,method=6); b['normal']=nm+'_n.webp'; b.setdefault('kuat',1)
    return b
def derau(H_,W_,s=6.,seed=1): a=N.gaussian_filter(np.random.default_rng(seed).normal(size=(H_,W_)),s,mode='wrap'); return a/a.std()
def hex_(c): c=c.lstrip('#'); return np.array([int(c[i:i+2],16) for i in(0,2,4)],float)
def tekstur_alur(Z,nm='alur',n=4,warna='#c3c6cb',gelap=.16,lebar=.13,tinggi=1.5,kasar=.27,px=256,ganda=False):
    """alur sejajar v: lekuk dangkal dipisahkan rusuk tajam. satu ubin berisi n alur"""
    x=(np.arange(px)+.5)/px*n%1; d=np.minimum(x,1-x); h=np.exp(-(d/lebar)**1.5)*1.-.35*np.sin(np.pi*x)**1.2; p=px/n; h=h*p*.16
    if ganda: h=h-.05*p*np.exp(-((d-lebar*1.9)/.030)**2)
    nz=derau(px,px,(9,1.2),3)*.012+derau(px,px,22,4)*.018; sh=1-gelap*np.clip(np.sin(np.pi*x)**1.5*.7+.9*np.exp(-((d-lebar*1.5)/.06)**2),0,1); c=hex_(warna)[None,None]*(sh[None,:,None])*(1+nz[...,None]); return simpan_ubin(Z,nm,c,np.repeat(h[None],px,0),kasar=kasar+.05*derau(px,px,12,5)*.5,tinggi=tinggi)
def tekstur_tali(Z,nm='tali_rim',warna='#b9bcc1',kasar=.32):      # rol tepi yang dipilin seperti tambang: u = panjang pilin, v = keliling
    px=64; u,v=np.meshgrid((np.arange(px)+.5)/px,(np.arange(px)+.5)/px); x=(u+v)%1; h=np.sqrt(np.clip(1-(2*x-1)**2,0,1)); c=hex_(warna)*(.50+.50*h[...,None]**.7); return simpan_ubin(Z,nm,c,h*9,kasar=kasar,tinggi=1.)
# ---------------- lembar dan rol tepi dengan uv ----------------
def pipa_uv(K,nm,p,r,tutup=False,ns=7,pilin=.0085):
    p=np.asarray(p,float); m=pipa(p,r,tutup,ns)[0]; q=np.concatenate([p,p[:1]]) if tutup else p; L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]; k=max(1,round(L[-1]/pilin))/max(L[-1],1e-9) if tutup else 1/pilin; rg=len(m[0])//len(q); uv=np.stack([np.repeat(L*k,rg),np.tile(np.arange(rg)/ns,len(q))],1); K.tambah(nm,tuple(m[:3])+(uv,))
def rapat(a,b,n,k=.35): e=np.linspace(-1,1,n); e=np.sin(e*np.pi/2)*k+e*(1-k); return a+(b-a)*(e+1)/2
def pelat(K,nm,bahan,F,us,vs,teb=.0015,luar=None,uv=(1.,1.),off=0.,rim=None,rr=.0018,sisi='abcd',tutup=False,ns=6,pilin=.0085):
    """lembar F(u,v) dengan rol tepi. uv = (ubin sepanjang u, ubin sepanjang v) berpusat di tengah u, atau fungsi; sisi: a=v awal b=u akhir c=v akhir d=u awal; tutup: u melingkar penuh"""
    us,vs=np.asarray(us,float),np.asarray(vs,float); un=lambda U:(U-us[0])/(us[-1]-us[0]); vn=lambda V:(V-vs[0])/(vs[-1]-vs[0]); g=uv if callable(uv) else (lambda U,V:np.stack([.5+(un(U)-.5)*uv[0],vn(V)*uv[1]],-1)); K.isi(f'{nm}__{bahan}',[m for i,m in enumerate(lembar(F,us,vs,off,teb,luar,uv=g)) if i!=1 or teb>=.0024])      # pelat tipis: sisi dalam memakai muka luar (bahan dua sisi), supaya hemat segitiga
    if not rim: return F
    n_=lambda U,V:(lambda n,Q:n*np.sign((n*luar(Q)).sum())) (normal(F,U,V),F(U,V)) if luar else normal(F,U,V); E={'a':(us,0*us+vs[0]),'b':(0*vs+us[-1],vs),'c':(us,0*us+vs[-1]),'d':(0*vs+us[0],vs)}; tr=lambda e:(lambda U,V:F(U,V)+n_(np.clip(U,us.min()+1e-3,us.max()-1e-3),np.clip(V,vs.min()+1e-3,vs.max()-1e-3))*(off+teb*.5))(*E[e]); pp=(lambda p,t:pipa_uv(K,f'{nm}__{rim}',p,rr,t,ns,pilin))
    def pend(p): d=np.r_[True,np.linalg.norm(np.diff(p,axis=0),axis=1)>4e-4]; return p[d]
    if tutup: [pp(pend(tr(e)[:-1]),True) for e in sisi if e in 'ac']
    elif set(sisi)=={*'abcd'}: p=pend(np.concatenate([tr('a')[:-1],tr('b')[:-1],tr('c')[::-1][:-1],tr('d')[::-1][:-1]])); pp(p[:-1] if np.linalg.norm(p[0]-p[-1])<4e-4 else p,True)
    else: [pp(pend(tr(e)),False) for e in sisi]
    return F
def deret_paku(K,nm,F,A,B_,jarak,r=.0032,h=.0019,o=.0015,luar=None):      # paku berjarak tetap di sepanjang garis (A,B_) pada permukaan F
    p=F(A,B_); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; n=max(2,int(round(L[-1]/jarak))); x=np.linspace(0,L[-1],n+1)[:-1]+L[-1]/n/2; a,b=np.interp(x,L,A),np.interp(x,L,B_); q=F(a,b); m=normal(F,a,b); m=m*np.sign((m*luar(q)).sum(-1,keepdims=True)) if luar else m; paku(K,nm,q+m*o,m,r,h)
def berat(**k):      # baris bobot tulang: berat(lengan_=.5,badan=.5); nama berakhir _ memakai sisi yang sedang dibuat
    def f(sd): w=np.zeros(nb); [w.__setitem__(ix[n+sd] if n.endswith('_') else ix[n],v) for n,v in k.items()]; return w/w.sum()
    return f
def ikut(Z,K2,w,sisi=(1,-1)):
    """benda sisi kiri di K2 dipasang pada tulang menurut w (fungsi dari berat(), atau {nama: matriks untuk sisi kiri}); sisi kanan dicerminkan"""
    for sg in sisi:
        sd='ki' if sg>0 else 'ka'
        for n,m in K2.hasil().items():
            q=tuple(m[:4]); q=q if sg>0 else cermin([q])[0]; W_=w[n] if isinstance(w,dict) else np.repeat(w(sd)[None],len(q[0]),0)
            if isinstance(w,dict) and sg<0: a=np.zeros_like(W_); [a.__setitem__((slice(None),ix[c[:-2]+'ka' if c.endswith('_ki') else c]),W_[:,i]) for c,i in ix.items() if W_[:,i].any()]; W_=a
            if n in Z.J: Z.J[n]=sambung([Z.J[n][:4] if len(Z.J[n])>3 else tuple(Z.J[n][:3])+(np.zeros((len(Z.J[n][0]),2)),),q]); Z.W[n]=np.concatenate([Z.W[n],W_])
            else: Z.J[n]=q; Z.W[n]=W_
    return Z
@contextlib.contextmanager
def ukuran_uv(Z,su=1.,sv=1.,tukar=False):      # alat lama memberi uv 0..1; di dalam blok ini uv dikalikan dan dipusatkan
    K0=Z.K; J0=dict(Z.J); Z.K=Kaku(); yield; baru=Z.K.hasil(); Z.K=K0
    def g(q): q=np.asarray(q,float); q=q[:,::-1] if tukar else q; return np.stack([.5+(q[:,0]-.5)*su,q[:,1]*sv],1)
    for n,m in baru.items(): K0.tambah(n,(m[0],m[1],m[2],g(m[3]))+tuple(m[4:]))
    for n,m in list(Z.J.items()):
        if J0.get(n) is not m and len(m)>3: o=len(J0[n][0]) if n in J0 else 0; q=np.array(m[3],float); q[o:]=g(q[o:]); Z.J[n]=tuple(m[:3])+(q,)+tuple(m[4:])
# ---------------- helm tertutup dari garis samping ----------------
class HelmPelat(Helm):
    """ring: daftar (y depan, z depan, y belakang, z belakang, setengah lebar, lancip depan 0..1, naik di sisi) dari leher ke ubun-ubun; baris terakhir = ubun-ubun"""
    def __init__(s,Z,ring,tengah=.47,halus_=.035):
        s.Z=Z; s.K=Z.K; a=np.array(ring,float); d=(np.linalg.norm(np.diff(a[:,:2],axis=0),axis=1)+np.linalg.norm(np.diff(a[:,2:4],axis=0),axis=1))/2; L=np.r_[0,np.cumsum(np.maximum(d,1e-5))]; s.LP=float(L[-1]); s.kol=Pc(L/L[-1],a); s.k=tengah; s.e=halus_; s.teb=.0016; s.relief=lambda t,f:0*t; Z.helm=s; g=np.linspace(0,1,400); k=s.kol(g); s._g,s._yF,s._yB=g,k[:,0],k[:,1]*0+k[:,2]; s.CZ=float((a[-1,1]+a[-1,3])/2); s.Yb=float(a[:,0].min()); s.Yt=float(a[-1,0]); s.condong=0.; s.AX=float(a[:,4].max())
    def dasar(s,t,f):
        t,f=np.broadcast_arrays(np.asarray(t,float),np.asarray(f,float)); k=s.kol(np.clip(f,0,1)); yF,zF,yB,zB,w,m,ls=[k[...,i] for i in range(7)]; c,sn=np.cos(t),np.sin(t); a=(np.sqrt(sn**2+s.e**2)-s.e)/(np.sqrt(1+s.e**2)-s.e); C=np.where(c>0,(1-m)*np.abs(c)+m*(1-a),np.abs(c)); My,Mz=yB+(yF-yB)*s.k,zB+(zF-zB)*s.k; return np.stack([w*sn,My+(np.where(c>0,yF,yB)-My)*C+ls*sn**2,Mz+(np.where(c>0,zF,zB)-Mz)*C],-1)
    def n(s,t,f):
        e=3e-3; t,f=np.broadcast_arrays(np.asarray(t,float),np.asarray(f,float)); f=np.clip(f,e,1-4e-3); return u_(np.cross(s.dasar(t+e,f)-s.dasar(t-e,f),s.dasar(t,f+e)-s.dasar(t,f-e)))
    def luar(s,Q): return s._lu(Q)
    def _lu(s,Q): return (Q-[0,.02,s.CZ])*[1,.35,1]
    def fy(s,y,belakang=False): q=s._yB if belakang else s._yF; return float(np.interp(y,np.maximum.accumulate(q),s._g))      # letak f garis tengah pada ketinggian y
    def lempeng(s,nm,bahan,T,lo,hi,o=0.,teb=.0016,nu=61,nv=25,urut=30,geser=(0,0,.1),rim=None,rr=.0018,sisi='abcd',uv=(1,1),relief=None,tengah=0.,tutup=False,pilin=.0085):
        """pelat dengan t = tengah ± T (derajat), f dari lo(u) ke hi(u), u -1..1. relief(t,f,p): tonjolan. Hasil: permukaan luar G(t,f,o)"""
        q=s.tahap(nm,urut,geser); c_=lambda v:v if callable(v) else (lambda u,v=v:0*u+v); T_=c_(T); lo_,hi_=c_(lo),c_(hi); rl=relief or (lambda t,f,p:0*t); G=lambda t,f,e=0.:(lambda t,f,e:(lambda p:p+s.n(t,f)*(o+rl(t,f,p)+e)[...,None])(s.dasar(t,f)))(*np.broadcast_arrays(np.asarray(t,float),np.asarray(f,float),np.asarray(e,float)))
        F=lambda u,v:(lambda u,v:G(W(tengah)+W(T_(v))*u,lo_(u)+(hi_(u)-lo_(u))*v))(*np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float))); pelat(s.K,q,bahan,F,np.linspace(-1,1,nu),np.linspace(0,1,nv),teb,s._lu,uv=uv,rim=rim,rr=rr,sisi=sisi,tutup=tutup,pilin=pilin); s.Fp=F; return lambda t,f,e=0.:G(t,f,np.asarray(e,float)+teb)
    def tempurung(s,bahan,f_dahi,f_bawah,o=0.,teb=.0016,urut=10,geser=(0,.02,-.16),uv=None,nm='tempurung',relief=None,sisi_=91.,nv=27):
        """tempurung dari dua lembar yang menyambung: belakang (dari f_bawah) dan depan (dari dahi). uv(p): koordinat gambar dari letak titik"""
        for tg,T,f0 in((180.,sisi_,f_bawah),(0.,180.-sisi_+.6,f_dahi)):
            g=(1,1) if uv is None else (lambda U,V,tg=tg,T=T,f0=f0:uv(s.dasar(W(tg)+W(T)*U,f0+(1-f0)*V))); s.lempeng(nm,bahan,T,f0,1.,o=o,teb=teb,urut=urut,geser=geser,nu=57,nv=nv,tengah=tg,uv=g,relief=relief)
        return s
    def lapisan(s,f0=.02,bahan='linen',o=-.0045): q=s.tahap('dalam',90,(0,0,0)); s.putar(f'{q}__{bahan}',lambda a,b,e:s.dasar(a,b)+s.n(a,b)*np.asarray(e,float)[...,None] if np.ndim(e) else s.dasar(a,b)+s.n(a,b)*e,np.linspace(-np.pi,np.pi,49),np.linspace(f0,1-4e-3,19),.0014,o); return s
    def garis_sirip(s,f0,f1,n=61,o=0.):      # garis tengah dari depan (f0) lewat ubun-ubun ke belakang (f1)
        a=np.linspace(0,1,n); L1,L2=1-f0,1-f1; x=a*(L1+L2); d=x<=L1; t=np.where(d,0.,np.pi); f=np.where(d,f0+x,1-(x-L1)); p=s.dasar(t,f); nn=s.n(t,f); p[:,0]=0; nn[:,0]=0; nn=u_(nn); k=np.abs(f-1)<.06; nn[k]=np.stack([0*nn[k][:,0],np.interp(x[k],x[~k],nn[~k][:,1]),np.interp(x[k],x[~k],nn[~k][:,2])],1); nn=u_(N.gaussian_filter1d(nn,2.,axis=0,mode='nearest')); p=N.gaussian_filter1d(p,.8,axis=0,mode='nearest'); return p+nn*o,nn
    def sirip(s,bahan,tinggi,f0,f1,w=(.0075,.0038,.0030),urut=20,geser=(0,.10,0),nm='sirip',n=81,uv=(8,1),melintang=None,rim=None,rr=.0026,o=.0012,bahu=None):
        """jambul logam: bilah tegak di garis tengah; tinggi(a) untuk a 0 (depan) .. 1 (belakang)"""
        q=s.tahap(nm,urut,geser); p,nn=s.garis_sirip(f0,f1,n,o-.0026); a=np.linspace(0,1,n); h=np.maximum(tinggi(a),.0008)+.0026; prof=np.array([(w[0],0),(w[1]*1.15,.22),(w[1],.60),(w[2],.90),(w[2]*.6,1.),(-w[2]*.6,1.),(-w[2],.90),(-w[1],.60),(-w[1]*1.15,.22),(-w[0],0)]); S=p[:,None]+nn[:,None]*(h[:,None]*prof[None,:,1])[...,None]+np.array([1.,0,0])*prof[None,:,0][...,None]; m=kisi(S); ref=(S-(p+nn*h[:,None]*.5)[:,None]).reshape(-1,3); ok=(m[1]*ref).sum()>0; uvq=np.stack(np.broadcast_arrays(a[:,None]*uv[0],np.linspace(0,uv[1],len(prof))[None]),-1).reshape(-1,2); uvq=uvq if melintang is None else np.stack([melintang[0]+(uvq[:,1]/uv[1]-.5)*melintang[1],uvq[:,0]],1); s.K.tambah(f'{q}__{bahan}',(m[0],m[1] if ok else -m[1],m[2] if ok else m[2][:,::-1],uvq))
        if rim: pipa_uv(s.K,f'{q}__{rim}',p+nn*h[:,None],rr,False,7)
        return s
    def celah(s,nm,G,t0,t1,f,w=.0022,bahan='lubang',cermin_=True,n=13,e=.0003):      # celah pandang: pita hitam sempit di permukaan pelat
        q='kabuto_'+nm
        for a,b in(((t0,t1),(-t1,-t0)) if cermin_ else ((t0,t1),)): ff=f if callable(f) else (lambda t:0*t+f); H_=w/s.LP; s.K.lembar(f'{q}__{bahan}',lambda u,v:G(u,ff(u)+H_*v*np.sqrt(np.clip(1-np.abs((u-W((a+b)/2))/W((b-a)/2))**8,.02,1)),e),np.linspace(W(a),W(b),n),np.linspace(-1,1,3),0.,.0002,s._lu,tepi=False)
        return s
    def titik(s,nm,G,T_,F_,r=.0019,bahan='lubang',h=.0002,e=.0004,cermin_=True):      # lubang napas atau paku di permukaan pelat; T_ derajat
        T_,F_=np.broadcast_arrays(np.atleast_1d(np.asarray(T_,float)),np.atleast_1d(np.asarray(F_,float))); t=W(T_); t,f=(np.r_[t,-t],np.r_[F_,F_]) if cermin_ else (t,F_); p=G(t,f,e); paku(s.K,f'kabuto_{nm}__{bahan}',p,s.n(t,f),r,h); return s
def ring_tempurung(yf,zf,yb,zb,w,puncak,zc,m0=0.,ls0=0.,n=9,p1=1.,pw=1.):      # baris ring untuk kubah: dari garis dahi sampai ubun-ubun
    a=np.linspace(0,np.pi/2,n)[1:]; c,sn=np.cos(a),np.sin(a); return [(yf+(puncak-yf)*q,zc+(zf-zc)*b**p1,yb+(puncak-yb)*q,zc+(zb-zc)*b**p1,w*b**pw,m0*b,ls0*b) for q,b in zip(sn,np.maximum(c,0))]
# ---------------- bahu ----------------
def kubah_bahu(Z,nm,bahan,C=(.160,-.292,-.030),gd=66.,gb=66.,leher=-36.,sayap_d=-78.,sayap_b=-74.,luar_=118.,luar_d=88.,luar_b=88.,ruang=.0075,teb=.0016,nu=41,nv=31,uv=(6,6),rim=None,rr=.0022,sisi=(1,-1),w=None,bentuk=None,rmaks=.215,halus=(1.6,1.6),tegak=None,lame=0,rim_lame=None,paku_=None,pilin=.0085,pangkat=1.7):
    """pelat bahu besar: tempurung di atas sendi bahu dengan sayap ke dada (depan) dan punggung (belakang).
    p -1 (belakang) .. 1 (depan), q 0 (leher) .. 1 (lengan). tegak=dict(q,tinggi,p0,p1): pelat tegak penjaga leher. Hasil F(p,q)"""
    C=np.asarray(C,float); U=np.minimum(Z.B,Z.L); m_=np.array([sisi[0],1,1.]); ps=np.linspace(-1,1,nu); qs=np.linspace(0,1,nv); P_,Q_=np.meshgrid(ps,qs,indexing='ij'); ap=np.abs(P_); ga=np.where(P_>0,W(gd),W(gb))*P_; sy=np.where(P_>0,sayap_d,sayap_b); lt=np.where(P_>0,luar_d,luar_b); b0=leher+(sy-leher)*ap**pangkat; b1=luar_+(lt-luar_)*ap**2.; be=W(b0+(b1-b0)*Q_); d=np.stack([np.cos(ga)*np.sin(be),np.cos(ga)*np.cos(be),np.sin(ga)],-1); R=radius(U,Z.lo,Z.h,np.broadcast_to(C*m_,d.shape).reshape(-1,3),(d*m_).reshape(-1,3),rmaks).reshape(P_.shape); R=np.maximum(R,.045); R=np.maximum(N.gaussian_filter(N.maximum_filter(R,3),halus,mode='nearest'),R-.001)+ruang; R=R+(bentuk(P_,Q_) if bentuk else 0); g=RGI((ps,qs),C+d*R[...,None],bounds_error=False,fill_value=None); F=lambda p,q:(lambda p,q:g(np.stack([np.clip(p,-1,1),np.clip(q,0,1)],-1)))(*np.broadcast_arrays(np.asarray(p,float),np.asarray(q,float))); lu=lambda Q:Q-C; K2=Kaku(); pu=rapat(-1,1,nu)
    if lame:      # sepertiga luar dibuat dari bilah bertumpuk yang bisa bergeser
        q0=1-.115*lame; pelat(K2,nm,bahan,F,pu,np.linspace(0,q0+.03,nv-8),teb,lu,uv=(uv[0],uv[1]*q0),rim=rim,rr=rr,sisi='abcd',pilin=pilin)
        for k in range(lame):
            a=q0+k*.115; G=lambda p,v,a=a,k=k:F(p,a+.145*np.asarray(v))-u_(lu(F(p,a+.145*np.asarray(v))))*(.0024*(k+1)-.0016*np.asarray(v))[...,None]; pelat(K2,nm,bahan,lambda p,v:G(*np.broadcast_arrays(np.asarray(p,float),np.asarray(v,float))),pu,np.linspace(0,1,5),teb,lu,uv=(uv[0],uv[1]*.13),rim=rim_lame or rim,rr=.0013,sisi='c',pilin=pilin); paku_ and paku(K2,f'{nm}__{paku_}',(lambda q:q+u_(lu(q))*teb)(G(np.array([-.86,-.3,.3,.86]),0*np.ones(4)+.55)),lu(G(np.array([-.86,-.3,.3,.86]),0*np.ones(4)+.55)),.0032,.0019)
    else: pelat(K2,nm,bahan,F,pu,qs,teb,lu,uv=uv,rim=rim,rr=rr,pilin=pilin)
    if tegak:
        t=dict(q=.16,tinggi=.062,p0=-.75,p1=.75,condong=.25,bahan=bahan); t.update(tegak); e=np.linspace(0,1,37); pe=t['p0']+(t['p1']-t['p0'])*e
        def H(a,v): a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); pp=t['p0']+(t['p1']-t['p0'])*a; qq=t['q']+.10*(2*a-1)**2; c=F(pp,qq); n_=u_(lu(c)); dq=u_(F(pp,np.minimum(qq+.03,1))-F(pp,qq-.03)); up=u_(n_*.90+dq*t['condong']); h=t['tinggi']*np.maximum(np.sin(np.pi*np.clip(a,.02,.98)),.04)**.62; return c+n_*(teb*.6)+(up*(h*v)[...,None])+dq*(.014*v**2*(h/t['tinggi']))[...,None]
        pelat(K2,nm,t['bahan'],H,e,np.linspace(0,1,9),teb,lambda Q:-lu(Q)*0+(C-Q)*[1,.0,1]*-1+[.02,0,0],uv=t.get('uv',(4,1)),rim=rim,rr=rr,sisi='bcd',pilin=pilin); deret_paku(K2,f'{nm}__{paku_ or bahan}',F,t['p0']+(t['p1']-t['p0'])*np.linspace(.10,.90,20),t['q']+.055+.10*(2*np.linspace(.10,.90,20)-1)**2,.022,.0026,.0016,teb,lu)
    ikut(Z,K2,w or berat(lengan_=.55,badan=.45),sisi); return F
# ---------------- lengan ----------------
def _lingkar_lengan(Z,xs,us,sudut,naik,rmaks=.085,pusat=(.25,1.,0)):
    KL=Z._licin(Z.L,naik); f,_=Z.jalan_lengan(); C_=[];D=[];R=[]
    for x in xs: c=f(x); t=u_(f(x,1)); u=u_(np.array(pusat)-t*(t@np.array(pusat))); w=np.cross(t,u); d=np.cos(us*W(sudut))[:,None]*u+np.sin(us*W(sudut))[:,None]*w; r=radius(KL.F,Z.lo,Z.h,np.broadcast_to(c,d.shape),d,rmaks); R.append(np.where(r<.015,np.nan,r)); C_.append(c); D.append(d)
    R=np.array(R); R=np.where(np.isnan(R),np.nanmedian(R,1,keepdims=True),R); R=np.minimum(R,np.median(R,1,keepdims=True)*1.32); return np.array(C_),np.array(D),R
def gelang(Z,nm,bahan,s0,s1,n=1,sudut=172.,teb=.0014,naik=.0034,tumpang=1.3,cembung=.0015,uv=(6,2),rim=None,rr=.0013,balik=False,kembang=0.,nu=33,nv=7,w=None,sisi=(1,-1),pusat=(.25,1.,0),paku_=None,relief=None,sis=None,pilin=.0085):
    """gelang pelat di sepanjang lengan, s = jarak dari sendi bahu menyusuri lengan (siku .252, pergelangan .519). balik: gelang bawah menutup yang atas"""
    h=(s1-s0)/n; us=np.linspace(-1,1,nu); xs=np.linspace(s0,s1+h*(tumpang-1)*(n>1),max(n*3+1,9)); C_,D,R=_lingkar_lengan(Z,xs,us,sudut,naik,pusat=pusat); R=np.maximum(N.gaussian_filter(R,(1.2,2.5),mode='nearest'),R-.0012)
    if sudut>176: R[:,0]=R[:,-1]=(R[:,0]+R[:,-1])/2
    gR,gC,gD=RGI((xs,us),R,bounds_error=False,fill_value=None),Cs(xs,C_),RGI((xs,us),D,bounds_error=False,fill_value=None)
    for k in range(n):
        def S(a,b,k=k): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); x=np.clip(s0+k*h+b*h*(tumpang if n>1 else 1.),xs[0],xs[-1]); q=np.stack([x,np.clip(a,-1,1)],-1); qq=(1-b) if balik else b; r=gR(q)+teb*2.1*(qq if n>1 else 0)+cembung*np.sin(np.pi*b)+kembang*np.clip(1-(x-s0)/.05,0,1)**2+(relief(a,(k+b)/n) if relief else 0); return gC(x)+u_(gD(q))*r[...,None]
        ct=Z.jalan_lengan()[0](s0+(k+.5)*h); K2=Kaku(); lu=lambda Q,ct=ct:Q-ct; pelat(K2,nm,bahan,S,us,np.linspace(0,1,nv),teb,lu,uv=uv,rim=rim,rr=rr,sisi=sis or ('ac' if n==1 else 'a' if balik else 'c'),tutup=sudut>178,pilin=pilin)
        if paku_: a=np.array([-.80,-.27,.27,.80]); q=S(a,0*a+(.25 if balik else .5)); paku(K2,f'{nm}__{paku_}',q+u_(lu(q))*teb,lu(q),.0029,.0018)
        if w: ikut(Z,K2,w,sisi)
        else: mid=S(np.array([0.]),np.array([.5])); B_=bobot_titik(mid); ikut(Z,K2,{n_:np.repeat(B_,len(m[0]),0) for n_,m in K2.hasil().items()},sisi)
    return Z
def siku(Z,nm,bahan,lebar=27.,sayap=46.,belakang=-72.,depan=126.,mulai=18.,ruang=.0060,naik_sayap=.016,kubah=.010,teb=.0015,uv=(10,3),rim=None,rr=.0019,nu=45,nv=21,sisi=(1,-1),paku_=None,lekuk=.10,rusuk=.0,arah=.45,kipas=True,pilin=.0085):
    """pelindung siku satu lembar dengan sayap yang menutup lipatan siku. sudut g dari belakang ke depan; setengah lebar tumbuh dari lebar ke sayap (derajat)"""
    ue=u_(AF1-AF2); ax_=u_(AF1+AF2); ue=u_(ue-ax_*(ue@ax_)); su=np.array([1.,0,0]); su=u_(su-ax_*(su@ax_)); o=u_(ue*arah+su*np.sqrt(1-arah**2)); fr=np.cross(ax_,o); fr=fr*np.sign(fr[2]); gs=np.linspace(belakang,depan,nu); vs=np.linspace(-1,1,nv); Gm,V=np.meshgrid(gs,vs,indexing='ij'); tp=np.clip(1-((Gm-mulai)/(depan-mulai)).clip(0,1)**5,.02,1)**.55*np.clip(1-((mulai-Gm)/(mulai-belakang)).clip(0,1)**4,.05,1)**.5; bh=(lebar+(sayap-lebar)*halus1(Gm,mulai,mulai+50))*tp; be=bh*V; bk=np.clip(be,-26,26)
    d=lambda b:np.cos(W(b))[...,None]*(np.cos(W(Gm))[...,None]*o+np.sin(W(Gm))[...,None]*fr)+np.sin(W(b))[...,None]*ax_; dk=d(bk); F_=Z._licin(Z.L,0.).F; R=radius(F_,Z.lo,Z.h,np.broadcast_to(EL,dk.shape).reshape(-1,3),dk.reshape(-1,3),.085).reshape(Gm.shape); R=np.maximum(R,.030); R=np.maximum(N.gaussian_filter(N.maximum_filter(R,3),(2.,2.),mode='nearest'),R-.001); R=R*np.cos(W(bk))/np.cos(W(be)); s_=halus1(Gm,mulai,mulai+60); R=R+ruang+kubah*np.exp(-(Gm/34)**2-(V/.75)**2)+naik_sayap*s_*(.55+.45*V**2)+rusuk*np.exp(-(V/.10)**2)*(1-s_)-lekuk*.03*s_*np.exp(-(V/.16)**2); P_=EL+d(be)*R[...,None]; g=RGI((np.linspace(-1,1,nu),vs),P_,bounds_error=False,fill_value=None); F=lambda a,b:(lambda a,b:g(np.stack([np.clip(a,-1,1),np.clip(b,-1,1)],-1)))(*np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float))); K2=Kaku(); lu=lambda Q:Q-EL
    def uv_(U,V):      # alur menyebar seperti kipas di sayap, sejajar di tempurung
        return np.stack([V*uv[1]+.5,U*uv[0]*.5],-1) if kipas else np.stack([.5+U*uv[0]/2,.5+V*uv[1]/2],-1)
    pelat(K2,nm,bahan,F,np.linspace(-1,1,nu),vs,teb,lu,uv=uv_,rim=rim,rr=rr,pilin=pilin)
    if paku_: q=F(np.array([-.55,.10]),np.array([0.,0.])); paku(K2,f'{nm}__{paku_}',q+u_(lu(q))*teb,lu(q),.0036,.0020)
    ikut(Z,K2,berat(siku_=1.),sisi); return F
# ---------------- sarung tangan ----------------
def kerangka_tangan(): f=u_(P['finger-3-1']-HD); ac=np.asarray(P['finger-2-1'])-np.asarray(P['finger-5-1']); n_=u_(np.cross(f,ac)); n_=n_*np.sign(n_[0]); s_=np.cross(n_,f); return f,n_,s_*np.sign(s_[2])
def sarung_pelat(Z,nm,bahan,gaya='jari',manset=.085,kembang=.016,teb=.0014,uv=(5,2),uv_manset=(8,2),rim=None,rr=.0016,kulit='sarung_kulit',paku_='besi_tempa',sisi=(1,-1),bahan_jari=None,uv_jari=(1,1),runcing=.0,pilin=.0085,ruang=.0030,kulit_teb=.0017):
    """sarung tangan pelat di atas sarung kulit. gaya 'mitten' = empat jari tertutup bilah lebar; 'jari' = bilah kecil per jari. manset = panjang corong di pergelangan"""
    if kulit and f'{nm}__{kulit}' not in Z.J: Z.sarung_tangan(nm,kulit,tebal=kulit_teb,lengan=.055)
    bj=bahan_jari or bahan; f,nb_,sd_=kerangka_tangan(); KL=Z._licin(Z.L,0.); K2=Kaku(); xs=np.linspace(-.012,.108,13); us=np.linspace(-1,1,27); R=[];C_=[]; sud=104.
    for x in xs: c=HD+f*x+nb_*(-.004); a=us*W(sud); d=np.cos(a)[:,None]*nb_+np.sin(a)[:,None]*sd_; r=radius(KL.F,Z.lo,Z.h,np.broadcast_to(c,d.shape),d,.058); R.append(r); C_.append(c)
    R=np.array(R); R=np.where(np.isfinite(R)&(R>.006),R,np.nan); R=np.where(np.isnan(R),np.nanmedian(R,1,keepdims=True),R); R=np.minimum(R,np.median(R,1,keepdims=True)*1.45); R=np.maximum(R,.016); R=np.maximum(N.gaussian_filter(N.maximum_filter(R,(3,3)),(1.,1.6),mode='nearest'),R-.0008)+ruang; gR=RGI((xs,us),R,bounds_error=False,fill_value=None); S0=lambda a,x,o=0.:(lambda a,x,o:HD+f*x[...,None]-nb_*.004+(gR(np.stack([np.clip(x,xs[0],xs[-1]),a],-1))+o)[...,None]*(np.cos(a*W(sud))[...,None]*nb_+np.sin(a*W(sud))[...,None]*sd_))(*np.broadcast_arrays(np.asarray(a,float),np.asarray(x,float),np.asarray(o,float))); lu=lambda Q:Q-(HD+((Q-HD)@f)[...,None]*f)+nb_*.006
    m=4; h=.118/m; uj=lambda a:1-.10*np.abs(a)**3
    for k in range(m): pelat(K2,nm,bahan,lambda a,v,k=k:S0(a,-.010+h*k+h*1.28*np.asarray(v),.0024*(1-np.asarray(v))+.0008*np.sin(np.pi*np.asarray(v))+.0006*k*0),us,np.linspace(0,1,4),teb,lu,uv=(uv[0],uv[1]/m),rim=rim if k==m-1 else None,rr=rr*.8,sisi='c',pilin=pilin); a=np.array([-.90,.90]); q=S0(a,0*a-.010+h*(k+.55),.0016+teb); paku_ and paku(K2,f'{nm}__{paku_}',q,lu(q),.0027,.0017)
    ikut(Z,K2,berat(tangan_=1.),sisi)
    # corong pergelangan
    K2=Kaku(); T=Z.lengan_tabung(AL2-manset-.01,AL2+.012,.0040); a=np.linspace(-np.pi,np.pi,45); G=lambda t,v:(lambda t,v:T(t,AL2-manset*(1+runcing*np.maximum(np.cos(t),0)**3*(1-0*v))*(1-v)+.008*v,kembang*np.maximum(1-v,0)**1.35))(*np.broadcast_arrays(np.asarray(t,float),np.asarray(v,float))); pelat(K2,nm,bahan,G,a,np.linspace(0,1,12),teb,T.luar,uv=uv_manset,rim=rim,rr=rr,sisi='ac',tutup=True,pilin=pilin); ikut(Z,K2,berat(hasta_=1.),sisi)
    # jari
    K2=Kaku(); W_={}; BX=lambda i,j:ix[f'jari{i}{j}_ki']; J_=lambda i,j:np.asarray(P[f'finger-{i}-{j}'],float)
    def tambah_bobot(nm_,K3,bb):
        for n_,m in K3.hasil().items(): K2.tambah(n_,m); W_.setdefault(n_,[]).append(bb(m[0]) if callable(bb) else np.repeat(bb[None],len(m[0]),0))
    ac=u_(J_(2,1)-J_(5,1)); rj={2:.0098,3:.0100,4:.0094,5:.0084,1:.0112}; satu=lambda *k:sum(np.eye(nb)[i]*w for i,w in k)
    nrm=lambda i,j:(lambda d:(lambda n_:n_*np.sign(n_@nb_+.3*n_[0]))(u_(np.cross(d,ac))))(u_(J_(i,j+1)-J_(i,j)))
    if gaya=='mitten':
        for j in(1,2,3):
            for s_ in((0,1) if j<3 else (0,)):
                K3=Kaku(); ii=np.array([5,4,3,2]); A0=np.array([J_(i,j)+(J_(i,j+1)-J_(i,j))*(.5*s_ if j<3 else 0) for i in ii]); A1=np.array([J_(i,j)+(J_(i,j+1)-J_(i,j))*((.5*s_+.68) if j<3 else 1.12) for i in ii]); Nn=np.array([nrm(i,j) for i in ii]); rr_=np.array([rj[i] for i in ii])+.0036
                x=np.array([0,1,2,3.]); kx=lambda u:np.clip((u+1)/2*3.,0,3)
                def F(u,v,A0=A0,A1=A1,Nn=Nn): u,v=np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float)); e=u*1.34; k=np.clip((e+1)/2*3,0,3); I=lambda M:np.stack([np.interp(k,x,M[:,c]) for c in range(3)],-1); lw=np.clip(np.abs(e)-1,0,1)/.34; n_=u_(I(Nn)); r=np.interp(k,x,rr_); th=lw*W(88); return I(A0)+(I(A1)-I(A0))*v[...,None]+n_*((r+.0022*(1-v)+.0010*j*0)*np.cos(th)**1.)[...,None]+ac*(np.sign(e)*r*np.sin(th))[...,None]
                lw=lambda Q:Q-(A0.mean(0)+A1.mean(0))/2+Nn.mean(0)*.01; pelat(K3,nm,bj,F,np.linspace(-1,1,25),np.linspace(0,1,4),teb,lw,uv=(uv_jari[0]*4,uv_jari[1]),rim=rim if j==3 else None,rr=rr*.7,sisi='c',pilin=pilin)
                def bb(V,j=j,A0=A0): q=(V-A0[0])@ac; xq=(A0-A0[0])@ac; k=np.interp(q,xq,x); o=np.zeros((len(V),nb)); lo=np.floor(k).astype(int).clip(0,2); fr_=k-lo; o[np.arange(len(V)),[BX(ii[l],j) for l in lo]]+=1-fr_; o[np.arange(len(V)),[BX(ii[l+1],j) for l in lo]]+=fr_; return o
                tambah_bobot(nm,K3,bb)
    else:
        for i in(2,3,4,5):
            for j in(1,2,3):
                a0,a1=J_(i,j),J_(i,j+1); n_=nrm(i,j); d=u_(a1-a0); q_=np.cross(d,n_); b=2 if j==1 else 1; Lg=np.linalg.norm(a1-a0)*(1. if j<3 else 1.25); r=rj[i]*(1.06-.06*j)+.0016
                for s_ in range(b):
                    K3=Kaku(); F=lambda a,v:(lambda a,v:a0+d*(Lg*(s_+v*1.22-.06)/b)[...,None]+((r+.0015*(1-v)-(.004*v**3 if j==3 else 0))[...,None])*(np.cos(a*W(97))[...,None]*n_+np.sin(a*W(97))[...,None]*q_))(*np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float))); pelat(K3,nm,bj,F,np.linspace(-1,1,10),np.linspace(0,1,4),.0010,lambda Q:Q-(a0+a1)/2+n_*.003,uv=uv_jari); tambah_bobot(nm,K3,satu((BX(i,j),1.)))
    for j in(1,2,3):      # ibu jari
        a0,a1=J_(1,j),J_(1,j+1); d=u_(a1-a0); n_=u_(nb_*.55+sd_*.80); n_=u_(n_-d*(n_@d)); q_=np.cross(d,n_); Lg=np.linalg.norm(a1-a0)*(1.0 if j<3 else 1.15); r=rj[1]*(1.10-.07*j)+.0022; K3=Kaku(); F=lambda a,v:(lambda a,v:a0+d*(Lg*(v*1.20-.08))[...,None]+((r+.0016*(1-v)-(.004*v**3 if j==3 else 0))[...,None])*(np.cos(a*W(95))[...,None]*n_+np.sin(a*W(95))[...,None]*q_))(*np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float))); pelat(K3,nm,bj,F,np.linspace(-1,1,10),np.linspace(0,1,4),.0011,lambda Q:Q-(a0+a1)/2+n_*.003,uv=uv_jari); tambah_bobot(nm,K3,satu((BX(1,j),1.)))
    ikut(Z,K2,{n_:np.concatenate(v) for n_,v in W_.items()},sisi); return Z
# ---------------- rok bilah dan kantung paha ----------------
def tabung_rok(Z,y0,y1,ruang=.004,kembang=.05,halus=(2.,4.),U=None):
    """permukaan rok yang tidak pernah menyempit ke bawah: r(t,y); kembang = pelebaran (m per m)"""
    T=TabungBadan(np.minimum(Z.B if U is None else U,.2),Z.lo,Z.h,Z.CZ,y1-.02,y0+.02,ruang,None,None,halus=(3.,4.)); ys=np.linspace(y0+.01,y1-.01,46); ts=np.linspace(0,2*np.pi,145); R=np.array([T.r(ts,0*ts+y) for y in ys]); R=np.maximum.accumulate(R,0); R=R+kembang*(y0-ys)[:,None]; R[:,-1]=R[:,0]; R=N.gaussian_filter(np.concatenate([R[:,:-1]]*3,1),halus,mode='nearest')[:,144:289]; g=RGI((ys[::-1],ts),R[::-1],bounds_error=False,fill_value=None); F=lambda t,y,o=0.:(lambda t,y,o:(lambda r:np.stack([r*np.sin(t),y,Z.CZ+r*np.cos(t)],-1))(g(np.stack([np.clip(y,ys[-1],ys[0]),np.mod(t,2*np.pi)],-1))+o))(*np.broadcast_arrays(np.asarray(t,float),np.asarray(y,float),np.asarray(o,float))); F.luar=lambda Q:(Q-[0,0,Z.CZ])*[1,0,1]; return F
def bilah_rok(Z,nm,bahan,F,y0,y1,n,ta,tb,teb=.0015,uv=(8,4),rim=None,rr=.0015,tumpang=1.25,rim_tepi=None,rr_tepi=.0024,paku_=None,nu=49,nv=5,ke_bawah=False,sisi=(1,-1),bawah=None,lebih=0.,jarak_paku=.0,pilin=.0085,cembung=.0012,uv_t=None,atas=None):
    """n bilah bertumpuk di permukaan rok F antara sudut ta(y)..tb(y) (derajat, sisi kiri). ke_bawah: bilah atas menutup bilah bawah. bawah(u): tepi bawah bilah terakhir (m, tambahan). uv_t: u gambar menurut sudut (ubin per derajat)"""
    h=(y0-y1)/n; c_=lambda v:v if callable(v) else (lambda y,v=v:0*y+v); ta,tb=c_(ta),c_(tb); us=np.linspace(-1,1,nu); vs=np.linspace(0,1,nv); ao=lambda e:atas(e) if atas else 0*e
    for sg in sisi:
        for k in range(n):
            ak=k==n-1
            def S(u,v,o=0.,k=k,ak=ak): u,v,o=np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float),np.asarray(o,float)); hh=h*(1. if ak else tumpang); y=y0-h*k-hh*v+ao(u)*(1-(k+v*(1 if ak else tumpang))/n).clip(0,1)+((bawah(u)*v) if ak and bawah else 0); t0,t1=ta(y),tb(y); t=W(t0+(t1-t0)*(u+1)/2); return F(t,y,lebih+teb*2.2*((1-v) if not ke_bawah else v)+cembung*np.sin(np.pi*v)+o)*[sg,1,1]
            def uv_(U,V,k=k): y=y0-h*(k+V); t0,t1=ta(y),tb(y); t=t0+(t1-t0)*(U+1)/2; return np.stack([.5+(U/2*uv[0] if uv_t is None else t*uv_t),(k+V)/n*uv[1]],-1)
            pelat(Z.K,nm,bahan,S,us,vs,teb,F.luar,uv=uv_,rim=rim,rr=rr,sisi='c' if not ke_bawah or ak else 'c',pilin=pilin); 
            if rim_tepi:
                for e in(-1,1): pipa_uv(Z.K,f'{nm}__{rim_tepi}',S(0*vs+e,vs,teb*.5),rr_tepi,False,6,pilin)
                if ak: pipa_uv(Z.K,f'{nm}__{rim_tepi}',S(us,0*us+1,teb*.5),rr_tepi,False,6,pilin)
            if paku_: a=np.array([-.93,.93]) if not jarak_paku else np.linspace(-.93,.93,max(2,int(np.linalg.norm(S(1.,.5)-S(-1.,.5))/jarak_paku))); q=S(a,0*a+.45,teb); paku(Z.K,f'{nm}__{paku_}',q,F.luar(q),.0031,.0019)
    return Z
# ---------------- kaki ----------------
def kaki(Z,bahan='baja',paha='paha',betis='betis',y0=-.800,y_kaki=-1.560,uv_paha=(6,5),uv_lutut=(6,2),uv_betis=(8,6),bahan_lutut=None,bahan_betis=None,rim=None,rr=.0022,rim_lutut=None,logam='besi_tempa',tali='tali_kulit',sayap=.050,sayap_bentuk='ginjal',bahan_sayap=None,sudut=100.,lutut=.017,rusuk=.0025,lame_atas=1,rim_sayap=None,engsel=True,pilin=.0085,miring=.018,betis_rusuk=.0026,uv_sayap=(10,1),lebih=.0085):
    """pelindung paha, lutut bersayap, dan betis dua belahan, semuanya dengan uv. miring = tepi atas paha naik ke luar"""
    bl,bb_,bs=bahan_lutut or bahan,bahan_betis or bahan,bahan_sayap or bahan; r_=rim or bahan; rl_=rim_lutut or r_
    def f(K2):
        T,L=Z.tungkai(y0,-1.050,lebih); u=rapat(-1,1,31); v=np.linspace(0,1,17); ang=W(sudut); F=lambda p,q,o=0.:(lambda p,q,o:(lambda S:S+u_(T.luar(S))*(rusuk*np.exp(-(p/.07)**2)+o)[...,None])(T(ang*p,L*q)-T.d*(miring*np.sin(ang*p)*(1-q)**2)[...,None]))(*np.broadcast_arrays(np.asarray(p,float),np.asarray(q,float),np.asarray(o,float)))
        pelat(K2,paha,bahan,F,u,v,.0015,T.luar,uv=uv_paha,rim=r_,rr=rr,pilin=pilin)
        for k in range(lame_atas): pelat(K2,paha,bahan,lambda p,q,k=k:F(p,-.0+.10*k+.145*np.asarray(q),.0022+.0016*(lame_atas-1-k)),u,np.linspace(0,1,4),.0014,T.luar,uv=(uv_paha[0],uv_paha[1]*.14),rim=r_,rr=rr*.7,sisi='c',pilin=pilin); a=np.array([.93,-.93]); q=F(a,0*a+.05+.10*k,.0040); logam and paku(K2,f'{paha}__{logam}',q,T.luar(q),.0032,.0020)
        for x in(.30,.80): a=np.linspace(ang-.04,2*np.pi-ang+.04,21); p=T(a,0*a+L*x); K2.isi(f'{paha}__{tali}',[Sj.pita(p-u_(T.luar(p))*(lebih-.0025),np.repeat([[0,1.,0]],21,0),.0024,.0090)]); e=np.array([.93,-.93]); q=F(e,0*e+x,.0016); logam and paku(K2,f'{paha}__{logam}',q,T.luar(q),.0040,.0022)
        T2,L2=Z.tungkai(-1.015,-1.195,.0110); xl=L2*.5; dm=lambda p,x:lutut*np.exp(-((x-xl)/.042)**2)*np.clip(1-np.abs(p)**2.4,0,1)+.0030*np.exp(-(p/.06)**2)*np.exp(-((x-xl)/.05)**2); G=lambda p,q,o=0.:(lambda p,q,o:(lambda S:S+u_(T2.luar(S))*(dm(p,q*L2)+o)[...,None])(T2(W(98)*p,L2*q)))(*np.broadcast_arrays(np.asarray(p,float),np.asarray(q,float),np.asarray(o,float)))
        for a0,a1,o in((0.,.20,0.),(.11,.30,.0018),(.70,.89,.0018),(.80,1.,0.)): pelat(K2,paha,bahan,lambda p,q:G(p,a0+(a1-a0)*np.asarray(q),o),u,np.linspace(0,1,5),.0014,T2.luar,uv=(uv_lutut[0],uv_lutut[1]*(a1-a0)),rim=r_,rr=.0014,sisi='ac',pilin=pilin); a=np.array([.86,-.86]); q=G(a,0*a+(a0+a1)/2,o+.0014); logam and paku(K2,f'{paha}__{logam}',q,T2.luar(q),.0033,.0019)
        pelat(K2,paha,bl,lambda p,q:G(p,.25+.50*np.asarray(q),.0036),u,np.linspace(0,1,17),.0015,T2.luar,uv=uv_lutut,rim=rl_,rr=rr*.85,pilin=pilin)
        if sayap:
            c=max((T2(np.array([W(t)]),np.array([xl]))[0] for t in(90,-90)),key=lambda p:p[0]); n_=u_(T2.luar(c[None])[0]*[1,0,1]); c=c+n_*.0052; d=np.array([0,-1.,0]); t_=np.cross(d,n_); t_=t_*np.sign(t_[2])
            def Sy(r,a,o=0.): r,a=np.broadcast_arrays(np.asarray(r,float),np.asarray(a,float)); k=1-.30*np.exp(-((np.cos(a)+1)/.16)**2)*(sayap_bentuk=='ginjal'); R_=sayap*k*(1+.10*np.cos(a)); return c+(r*R_*np.cos(a)-.010*(sayap_bentuk=='ginjal'))[...,None]*t_+(r*R_*1.14*np.sin(a))[...,None]*d+(.0010+.0130*r**2+o)[...,None]*n_
            an=np.linspace(0,2*np.pi,41); pelat(K2,paha,bs,lambda a,r:Sy(r,a),an,np.linspace(.03,1,10),.0014,lambda Q:0*Q+n_,uv=uv_sayap,rim=rim_sayap or rl_,rr=rr*.85,sisi='c',tutup=True,pilin=pilin); logam and K2.bola(f'{paha}__{logam}',Sy(np.array(0.),np.array(0.)),.0075,(1,1,.9),2)
        T3,L3=Z.tungkai(-1.188,y_kaki,.0080); a=np.linspace(-np.pi,np.pi,61); v3=np.linspace(0,1,27); B_=lambda p,q,o=0.:(lambda p,q,o:(lambda S:S+u_(T3.luar(S))*(betis_rusuk*np.exp(-(p/.10)**2)+.0045*np.clip((q-.92)/.08,0,1)**2+o)[...,None])(T3(p,L3*(q*(1-.045*np.cos(p)*q)))))(*np.broadcast_arrays(np.asarray(p,float),np.asarray(q,float),np.asarray(o,float)))
        pelat(K2,betis,bb_,B_,a,v3,.0015,T3.luar,uv=uv_betis,rim=r_,rr=rr*.9,sisi='ac',tutup=True,pilin=pilin)
        for t in(W(92),W(-92)): K2.pipa(f'{betis}__{logam}',B_(0*v3+t,v3,.0012),.0013,ns=5)
        for q in(.18,.80): e=np.linspace(W(-112),W(-62),9); p=B_(e,0*e+q,.0024); K2.isi(f'{betis}__{tali}',[Sj.pita(p,np.repeat([[0,1.,0]],9,0),.0020,.0070)]); gs=B_(np.array([W(-80)]),np.array([q]),.0044)[0]; K2.pipa(f'{betis}__{logam}',gs+np.array([[0,y,z] for y,z in((-.009,-.006),(.009,-.006),(.009,.006),(-.009,.006))]),.0014,True,ns=5); paku(K2,f'{betis}__{logam}',B_(e[[0,-1]],0*e[[0,-1]]+q,.0036),T3.luar(B_(e[[0,-1]],0*e[[0,-1]]+q)),.0040,.0020)
        if engsel: [K2.pipa(f'{betis}__{logam}',B_(np.array([W(84)]*2),np.array([q-.025,q+.025]),.0030),.0026,ns=7) for q in(.20,.78)]
    Z.tiap_kaki(f); Z.tambah_medan((f'{paha}__',f'{betis}__')); return Z
def sepatu_besi(Z,nm,bahan,lebar=.0,ujung='beruang',n=9,uv=(8,.8),rim=None,rr=.0022,sepatu=None,teb=.0014,ruang=.0042,tambah=.018,tumit=True,sol='sol',paku_='besi_tempa',mulai=.30,pilin=.0085,y_atas=-1.545,bahan_ujung=None,uv_ujung=None):
    """sepatu besi dari bilah melintang. ujung 'beruang' = lebar dan tumpul (sekitar 1500-1530), 'bulat' = ujung wajar. lebar = setengah lebar di ujung (m)"""
    V=np.concatenate([np.asarray(m[0]) for k,m in Z.J.items() if k.split('__')[0]==(sepatu or nm)]); V=V[V[:,0]>0]; p=V[V[:,1]<yF+.050][:,[0,2]]; c0=p.mean(0); w_,e_=np.linalg.eigh(np.cov(p.T)); d=e_[:,1]*np.sign(e_[1,1]); E_=np.array([d[1],-d[0]]); q=(p-c0)@d; a0,a1=q.min(),q.max()+tambah; L=a1-a0; sv=np.linspace(0,1,41); al=(V[:,[0,2]]-c0)@d; la=(V[:,[0,2]]-c0)@E_; HW=[];TP=[];CL=[]
    for s in sv:
        k=(np.abs(al-(a0+L*s))<.008); kb=k&(V[:,1]<yF+.055)
        if kb.sum()<6: HW.append(np.nan);TP.append(np.nan);CL.append(np.nan); continue
        HW.append((la[kb].max()-la[kb].min())/2); CL.append((la[kb].max()+la[kb].min())/2); TP.append(V[k][:,1].max()-yF)
    isi=lambda a:(lambda a,ok:np.interp(sv,sv[ok],a[ok]))(np.array(a),~np.isnan(a)); HW,CL,TP=isi(HW),isi(CL),isi(TP); G1=lambda a:N.gaussian_filter1d(a,1.6,mode='nearest'); HW=np.maximum(G1(HW),HW)+ruang; CL=G1(CL); TP=np.maximum(G1(TP),TP)+ruang; TP=np.minimum(TP,np.interp(sv,[mulai,.42,.60,.80,1.],[.108,.088,.066,.052,.046])+ruang)
    if ujung=='beruang': HW=np.maximum(HW,lebar*halus1(sv,.45,.80)); tp_u=np.interp(sv,[0,.80,.93,1],[1,1,.96,.74]); hw_u=np.where(sv>.90,np.clip(1-(np.maximum(sv-.90,0)/.10)**3.2*.62,.05,1)**.5,1); CL=CL*(1-.5*halus1(sv,.5,.9))
    else: HW=np.maximum(HW,lebar*halus1(sv,.45,.75)) if lebar else HW; tp_u=np.interp(sv,[0,.80,.93,1],[1,1,.94,.60]); hw_u=np.where(sv>.80,np.sqrt(np.clip(1-(np.maximum(sv-.80,0)/.204)**2.6,.03,1)),1)
    HW=HW*hw_u; TP=TP*tp_u; HWn=HW.copy(); I=lambda a,s:np.interp(s,sv,a)
    def F(a,s,o=0.):      # a -1..1 dari sisi dalam ke luar lewat atas
        a,s,o=np.broadcast_arrays(np.asarray(a,float),np.asarray(s,float),np.asarray(o,float)); th=a*np.pi/2; pg=2/2.7; y=np.sign(np.cos(th))*np.abs(np.cos(th))**pg; x=np.sign(np.sin(th))*np.abs(np.sin(th))**pg; hw,tp,cl=I(HW,s)+o,I(TP,s)+o,I(CL,s); k=a0+L*s; lt=cl+x*hw; return np.stack([c0[0]+d[0]*k+E_[0]*lt,yF+.0045+(tp-.0045)*y,c0[1]+d[1]*k+E_[1]*lt],-1)
    lu=lambda Q:(lambda k:np.stack([Q[...,0]-(c0[0]+d[0]*k),Q[...,1]-yF+.01,Q[...,2]-(c0[1]+d[1]*k)],-1))((Q[...,0]-c0[0])*d[0]+(Q[...,2]-c0[1])*d[1])
    def f(K2):
        us=rapat(-1,1,31); se=np.linspace(mulai,.90,n)
        for i in range(n-1): s0,s1=se[i],se[i+1]+.35*(se[1]-se[0]); pelat(K2,nm,bahan,lambda a,v,s0=s0,s1=s1:F(a,s0+(s1-s0)*np.asarray(v),.0024*(1-np.asarray(v))+.0008*np.sin(np.pi*np.asarray(v))),us,np.linspace(0,1,4),teb,lu,uv=(uv[0],uv[1]/n),rim=rim if i==0 else None,rr=rr*.8,sisi='a',pilin=pilin); a=np.array([-.86,.86]); q=F(a,0*a+s0+.5*(se[1]-se[0]),.0034); paku_ and paku(K2,f'{nm}__{paku_}',q,lu(q),.0026,.0016)
        s0=se[-1]-.10; pelat(K2,nm,bahan_ujung or bahan,lambda a,v:F(a,s0+(1-s0)*np.asarray(v),.0028),us,rapat(0,1,15),teb,lu,uv=uv_ujung or (uv[0],uv[1]*.3),rim=rim or bahan,rr=rr,sisi='ac',pilin=pilin); K2.lembar(f'{nm}__{bahan}',lambda a,v:F(a,1.,.0028)*np.stack([1+0*v]*3,-1)*(1-v)[...,None]+(lambda e:F(-a,1.,.0028)*[1,0,1]+np.stack([0*a,0*a+yF+.006,0*a],-1))(0)*v[...,None] if np.ndim(a) else F(a,1.),np.linspace(-1,1,31),np.array([0.,.5]),-.0004,.0008,lambda Q:0*Q+[d[0],0,d[1]],tepi=False)
        so=np.linspace(.0,1.,37); K2.lembar(f'{nm}__{sol}',lambda a,v:(lambda Q:np.stack([Q[...,0],yF+.0012+0*Q[...,1],Q[...,2]],-1))(F(np.sign(a)*1.,np.clip(v,0,1),.0012)*np.abs(a)[...,None]+F(-np.sign(a)*1.,np.clip(v,0,1),.0012)*(1-np.abs(a))[...,None] if False else (F(0*a+1.,v,.0012)*(1+a)[...,None]+F(0*a-1.,v,.0012)*(1-a)[...,None])/2),np.linspace(-1,1,5),so,0.,.0042,lambda Q:0*Q+[0,1.,0])
        if tumit:
            c=np.array([c0[0]+d[0]*(a0+L*.22),0,c0[1]+d[1]*(a0+L*.22)]); U=np.minimum(Z.B,.2); t=np.linspace(-1,1,29); ys=np.linspace(yF+.007,y_atas,11); al_=np.arctan2(-d[0],-d[1]); A,Y=np.meshgrid(al_+t*W(106),ys,indexing='ij'); D=np.stack([np.sin(A),0*A,np.cos(A)],-1); R=radius(U,Z.lo,Z.h,(c*[1,0,1]+np.stack([0*Y,Y,0*Y],-1)).reshape(-1,3),D.reshape(-1,3),.13).reshape(A.shape); R=np.maximum(N.gaussian_filter(N.maximum_filter(R,3),(1.6,1.2),mode='nearest'),R-.001)+.0022; g=RGI((t,ys),c*[1,0,1]+np.stack([0*Y,Y,0*Y],-1)+D*R[...,None],bounds_error=False,fill_value=None); pelat(K2,nm,bahan,lambda a,y:g(np.stack(np.broadcast_arrays(np.clip(a,-1,1),np.clip(y,ys[0],ys[-1])),-1)),t,ys,teb,lambda Q:(Q-c)*[1,0,1],uv=(uv[0],1),rim=rim or bahan,rr=rr*.7,sisi='abd',pilin=pilin)
    Z.tiap_kaki(f); return F
# ---------------- alat turnamen ----------------
def jarak_luar(Z,P_,n_,mulai=.0,maks=.30):      # geser papan P_ sepanjang n_ sampai tidak ada titiknya yang masuk ke badan atau lengan; hasil: geseran (m)
    U=np.minimum(Z.B,Z.L); P_=np.asarray(P_,float).reshape(-1,3); n_=u_(np.asarray(n_,float))
    for d in np.arange(mulai,maks,.002):
        if sampel(U,Z.lo,Z.h,P_+n_*d).min()>.0025: return d
    return maks
def besagew(Z,nm,bahan,c,n_,r=.085,tinggi=.014,bahan_tepi=None,logam='kuningan',tali='tali_kulit',gantung_=None,takik=0.,teb=.0018,pusat=None):
    """cakram pelindung ketiak. c titik kira-kira, n_ arah hadap; digeser keluar sampai tidak menembus. gantung_ = titik atas tali"""
    c=np.asarray(c,float); n_=u_(np.asarray(n_,float)); a=u_(np.cross([0,1.,0],n_)); b=np.cross(n_,a); th=np.linspace(0,2*np.pi,61); rs=np.linspace(0.02,1,14)
    def F0(t,q,o=0.): t,q,o=np.broadcast_arrays(np.asarray(t,float),np.asarray(q,float),np.asarray(o,float)); R_=r*(1-takik*np.exp(-((np.mod(t+np.pi/2+np.pi,2*np.pi)-np.pi)/.36)**2)); return c+(q*R_*np.cos(t))[...,None]*a+(q*R_*np.sin(t))[...,None]*b+(tinggi*(1-q**2)+.010*np.exp(-(q/.22)**2)+o)[...,None]*n_
    g=jarak_luar(Z,F0(th[:,None],rs[None]),n_); F=lambda t,q,o=0.:F0(t,q,o)+n_*g; K2=Kaku(); pelat(K2,nm,bahan,F,th,rs,teb,lambda Q:0*Q+n_,uv=(1,1),rim=bahan_tepi or bahan,rr=.0026,sisi='c',tutup=True); K2.bola(f'{nm}__{logam}',F(np.array(0.),np.array(0.),teb),.011,(1,1,1),2); deret_paku(K2,f'{nm}__{logam}',F,th,0*th+.84,.032,.0028,.0018,teb,lambda Q:0*Q+n_)
    if gantung_ is not None: p0=F(np.array(np.pi/2),np.array(.55),-.001); p1=np.asarray(gantung_,float); q=np.linspace(0,1,15)[:,None]; K2.isi(f'{nm}__{tali}',[Sj.pita(p0+(p1-p0)*q-n_*(.004*np.sin(np.pi*q)),np.repeat(a[None],15,0),.0022,.0080)]); K2.bola(f'{nm}__{logam}',p1,.0060,(1,1,1),1)
    for n,m in K2.hasil().items(): Z.K.tambah(n,m)
    return F
# ---------------- etsa emas ----------------
from PIL import ImageDraw as _ID, ImageChops as _IC
class Etsa:
    """kanvas satu ubin (lebar x tinggi piksel). lapis emas = topeng hitam putih; semua gambar berulang di tepi kiri-kanan dan atas-bawah"""
    S=3
    def __init__(s,w,h): s.w,s.h=w,h; s.im=Image.new('L',(w*s.S,h*s.S),0); s.d=_ID.Draw(s.im)
    def _ul(s,p): p=np.asarray(p,float)*s.S; return [p+[a*s.w*s.S,b*s.h*s.S] for a in(-1,0,1) for b in(-1,0,1) if (p+[a*s.w*s.S,b*s.h*s.S]).max(0)[0]>-40 and (p+[a*s.w*s.S,b*s.h*s.S]).min(0)[0]<s.w*s.S+40 and (p+[a*s.w*s.S,b*s.h*s.S]).max(0)[1]>-40 and (p+[a*s.w*s.S,b*s.h*s.S]).min(0)[1]<s.h*s.S+40]
    def poli(s,p,v=255): [s.d.polygon([tuple(q) for q in Q],fill=v) for Q in s._ul(p)]; return s
    def garis(s,p,w=2.,v=255):
        for Q in s._ul(p): s.d.line([tuple(q) for q in Q],fill=v,width=max(1,int(round(w*s.S))),joint='curve'); [s.d.ellipse([*(q-w*s.S/2),*(q+w*s.S/2)],fill=v) for q in Q[::2]] if w*s.S>5 else None
        return s
    def bulat(s,x,y,r,v=255): a=np.linspace(0,2*np.pi,40)[:-1]; return s.poli(np.stack([x+r*np.cos(a),y+r*np.sin(a)],1),v)
    def hasil(s): return np.asarray(s.im.resize((s.w,s.h),Image.LANCZOS),float)/255
def _kurva(P_,n=40): P_=np.asarray(P_,float); t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P_,axis=0),axis=1))]; c=Cs(t,P_); return c(np.linspace(0,t[-1],n))
def fleur(E_,x,y,h,v=255,isi=0):      # bunga lili tinggi h, tegak (v ke bawah = y kanvas naik; arah dibalik lewat h negatif)
    q=lambda P_:np.asarray(P_)*[abs(h),h]+[x,y]; a=_kurva([(0,-.52),(.085,-.36),(.125,-.20),(.07,-.02),(.045,.08)]); E_.poli(q(np.concatenate([a,a[::-1]*[-1,1]])),v)
    for sg in(1,-1): b=_kurva([(.045,.08),(.08,-.06),(.17,-.20),(.30,-.22),(.38,-.10),(.33,.02),(.25,.01)],60); c=_kurva([(.25,.01),(.28,-.05),(.24,-.09),(.18,-.02),(.13,.08)],30); E_.poli(q(np.concatenate([b,c])*[sg,1]),v); d=_kurva([(.03,.13),(.08,.22),(.20,.30),(.23,.24)],30); e=_kurva([(.23,.24),(.22,.34),(.10,.34),(0.,.46)],30); E_.poli(q(np.concatenate([d,e,[(0,.13)]])*[sg,1]),v)
    E_.poli(q([(-.17,.07),(.17,.07),(.17,.14),(-.17,.14)]),v)
    if isi is not None: E_.garis(q([(0,-.36),(0,.03)]),abs(h)*.018,isi); E_.garis(q([(-.15,.105),(.15,.105)]),abs(h)*.014,isi)
def mawar(E_,x,y,r,v=255,isi=0):
    for k in range(5): a=2*np.pi*k/5-np.pi/2; E_.bulat(x+r*.60*np.cos(a),y+r*.60*np.sin(a),r*.42,v)
    for k in range(5): a=2*np.pi*k/5+np.pi/2; E_.poli([(x+r*np.cos(a)*1.10,y+r*np.sin(a)*1.10),(x+r*.55*np.cos(a+.25),y+r*.55*np.sin(a+.25)),(x+r*.55*np.cos(a-.25),y+r*.55*np.sin(a-.25))],v)
    t=np.linspace(0,2*np.pi,50); E_.garis(np.stack([x+r*.50*(1+.10*np.cos(5*t))*np.cos(t),y+r*.50*(1+.10*np.cos(5*t))*np.sin(t)],1),r*.07,isi); E_.bulat(x,y,r*.16,isi); E_.bulat(x,y,r*.09,v)
def huruf_E2(E_,x,y,h,w=2.2,v=255):      # dua E saling membelakangi, batangnya bertaut
    for sg in(1,-1): E_.garis([(x+sg*h*.02,y-h/2),(x+sg*h*.02,y+h/2)],w,v); [E_.garis([(x+sg*h*.02,y+k*h/2),(x+sg*h*.34,y+k*h/2)],w,v) for k in(-1,0,1)]; [E_.garis([(x+sg*h*.34,y+k*h/2-h*.05),(x+sg*h*.34,y+k*h/2+h*.05)],w*.8,v) for k in(-1,0,1)]
def jadi_etsa(Z,nm,emas_,dasar='#2c2529',emas_w='#c79c43',kasar=(.34,.34),timbul_=.8,bintik=.10,garis_gelap=None,seed=4):
    """topeng emas (0..1) menjadi ubin logam berwarna dengan normal halus"""
    g=emas_[...,None]; H_,W_=emas_.shape; nz=derau(H_,W_,1.1,seed)[...,None]; nl=derau(H_,W_,26,seed+1)[...,None]; c=hex_(dasar)*(1+.05*nl)*(1-g)+hex_(emas_w)*(1+bintik*nz*.5+.05*nl)*g
    if garis_gelap is not None: c=c*(1-garis_gelap[...,None]*.72)
    h=N.gaussian_filter(emas_,.8,mode='wrap')*timbul_+nz[...,0]*.10*emas_; return simpan_ubin(Z,nm,c,h,kasar=kasar[0]*(1-emas_)+kasar[1]*emas_+.02*nz[...,0]*emas_,tinggi=.55)
# ---------------- jambul bulu, selempang, helm terbuka ----------------
def bulu_jambul(K,nm,akar,arah,panjang,n=16,sebar=.55,lengkung=1.2,lebar=.030,jatuh=(0,-1.,0),seed=2,ns=12):
    """berkas bulu burung unta: tiap bulu lembar melengkung yang keluar dari satu akar lalu jatuh. arah utama; panjang m"""
    rng=np.random.default_rng(seed); akar=np.asarray(akar,float); a0=u_(np.asarray(arah,float)); j=np.asarray(jatuh,float); b0=u_(np.cross(a0,[0,0,1.] if abs(a0[2])<.9 else [1.,0,0])); c0=np.cross(a0,b0); gl=np.pi*(3-np.sqrt(5))
    for i in range(n):
        r=np.sqrt((i+.5)/n)*sebar; th=i*gl+rng.uniform(-.2,.2); d=u_(a0+b0*np.cos(th)*r+c0*np.sin(th)*r); L_=panjang*rng.uniform(.78,1.05); s=np.linspace(0,1,ns); p=[akar+(b0*np.cos(th)+c0*np.sin(th))*r*.006]; dd=d.copy()
        for k in range(ns-1): dd=u_(dd+j*lengkung*rng.uniform(.9,1.1)/ns*(.3+1.4*s[k])); p.append(p[-1]+dd*L_/(ns-1))
        p=np.array(p); tg=u_(np.gradient(p,axis=0)); sd_=u_(np.cross(tg,np.repeat(u_(d+.3*b0+.2*c0+.01)[None],ns,0)+j*.5)); nn=np.cross(sd_,tg); w=lebar*np.sin(np.pi*np.clip(.06+.90*s,0,1))**.55*rng.uniform(.85,1.1); v=np.linspace(-1,1,5); S_=p[:,None]+sd_[:,None]*(w[:,None]*v)[...,None]/2*1.+nn[:,None]*(-(w[:,None]*v**2)*.28+.0022*np.sin(s*22+i)[:,None]*np.abs(v))[...,None]; m=kisi(S_); K.tambah(nm,m[:3]); K.tambah(nm,(m[0]-m[1]*.0009,-m[1],m[2][:,::-1]))
