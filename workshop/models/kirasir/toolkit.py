"""alat bersama paket Milan: permukaan yang diukur dari medan lapisan di bawahnya, pelat bertepi gulung, tali, gesper, paku"""
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel'); from modelkit import *
from scipy.interpolate import RectBivariateSpline as Rb, PchipInterpolator as Pc
D='/home/claude/zirah/bengkel/kirasir/'
_a=np.load('/home/claude/zirah/bengkel/kirasir/tmp/hit_a.npz'); _b=np.load('/home/claude/zirah/bengkel/kirasir/tmp/hit_b.npz')
class Hit:
    def __init__(s,f,lo,h=.004): s.f,s.lo,s.h=f,lo,h
    def __call__(s,p): p=np.asarray(p,float); return N.map_coordinates(s.f,((p-s.lo)/s.h).reshape(-1,3).T,order=1,mode='constant',cval=.2).reshape(p.shape[:-1])
hH=Hit(_a['H'],_a['lo']); hS=Hit(_a['S'],_a['lo']); hD=Hit(_b['D'],_b['lo']); hC=Hit(_b['C'],_b['lo'])
gabung=lambda *F:(lambda p:np.minimum.reduce([f(p) for f in F]))
class Bn(Benda):   # Benda dengan kotak kecil supaya cepat
    __call__=lambda s,p:s.at(p)
def benda(js,lo,hi,h=.004): return Bn([m if len(m)==3 else m[:3] for m in js],h,lo,hi)
def grad(at,p,e=.004): p=np.asarray(p,float); return u_(np.stack([at(p+np.eye(3)[i]*e)-at(p-np.eye(3)[i]*e) for i in range(3)],-1)+1e-9)
g1=lambda a,s=2,ax=-1,m='nearest':N.gaussian_filter1d(a,s,axis=ax,mode=m)
sm=lambda x:np.clip(x,0,1)**2*(3-2*np.clip(x,0,1))
gau=lambda x,w:np.exp(-(np.asarray(x)/w)**2)
def pch(xs,ys): f=Pc(xs,ys,extrapolate=False); a,b=xs[0],xs[-1]; return lambda x:f(np.clip(x,a,b))
class Ukur:
    """permukaan r(a,v) mengelilingi garis pusat: C(v) titik, O(v) arah a=0, Q(v) arah a=+90 derajat. Diukur dari luar ke dalam, dirapatkan (closing), dihaluskan."""
    def __init__(s,at,C,O,Q,aa,vv,rmax=.2,rmin=.01,dr=.001,tutup=(5,5),hal=(1.5,1.5),keliling=False,jarak=.003,dasar=None,maks=None):
        s.C,s.O,s.Q=C,O,Q; aa,vv=np.asarray(aa,float),np.asarray(vv,float); A,V_=np.meshgrid(aa,vv,indexing='ij'); d=O(V_)*np.cos(A)[...,None]+Q(V_)*np.sin(A)[...,None]; rr=np.arange(rmax,rmin,-dr); c=C(V_); R=np.full(A.shape,rmin); ada=np.zeros(A.shape,bool)
        for r in rr:
            f=at(c+d*r); k=~ada&(f<=0); R[k]=r+np.clip(f[k],-dr,0); ada|=k
        s.R0=R.copy(); p=(max(tutup[0],4)*2,max(tutup[1],4)*2); md=('wrap' if keliling else 'edge','edge')
        G=np.pad(R,((p[0],p[0]),(0,0)),mode=md[0]); G=np.pad(G,((0,0),(p[1],p[1])),mode='edge')
        G=N.grey_closing(G,tutup) if max(tutup)>1 else G; H=N.gaussian_filter(G,hal,mode='nearest'); lebih=np.maximum(G-H,0); H=H+N.gaussian_filter(N.maximum_filter(lebih,3),np.maximum(np.array(hal)*.8,.6)); R=H[p[0]:-p[0],p[1]:-p[1]]
        R=R+jarak; s.aa,s.vv=aa,vv
        if dasar is not None: b=dasar(A,V_); w=.004; R=b+.5*((R-b)+np.sqrt((R-b)**2+w*w))   # maks halus
        s.R=R; s.per=keliling
        if keliling: a3=np.concatenate([aa-2*np.pi,aa,aa+2*np.pi]); s.sp=Rb(a3,vv,np.concatenate([R]*3),s=0)
        else: s.sp=Rb(aa,vv,R,s=0)
    def r(s,a,v): a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); a=(a-s.aa[0])%(2*np.pi)+s.aa[0] if s.per else np.clip(a,s.aa[0],s.aa[-1]); return s.sp.ev(a,np.clip(v,s.vv[0],s.vv[-1]))
    def __call__(s,a,v,t=0.): a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); r=s.r(a,v)+t; return s.C(v)+(s.O(v)*np.cos(a)[...,None]+s.Q(v)*np.sin(a)[...,None])*np.asarray(r)[...,None]
    def luar(s,p): return None
def garis(P_,T=None):   # garis pusat halus lewat titik-titik: C(t), arah(t); t = 0..1 menurut panjang
    P_=np.asarray(P_,float); t=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P_,axis=0),axis=1))]); t=t/t[-1] if T is None else np.asarray(T,float); c=Cs(t,P_); f=lambda v:c(np.clip(v,t[0],t[-1]))+c(np.clip(v,t[0],t[-1]),1)*(np.asarray(v)-np.clip(v,t[0],t[-1]))[...,None]; return f,lambda v:u_(c(np.clip(v,t[0],t[-1]),1)),t
# ---- pelat: lembar tebal + rol tepi ----
def jarang(x):
    x=np.asarray(x,float); n=len(x)
    if n<6: return x
    i=np.unique(np.r_[0,np.arange(2,n-2,2),n-1]); return x[i]
def lembar2(S,us,vs,off,teb,luar,strip='abcd'):   # sisi luar saja (bahan dua sisi) + tebal di tepi yang tidak bergulung
    U,V_=np.meshgrid(us,vs,indexing='ij'); o=np.asarray(off(V_) if callable(off) else off,float); Q=S(U,V_); n=normal(S,U,V_); sg=1 if (n*luar(Q)).sum()>0 else -1; n=n*sg; o_=o[...,None] if o.ndim else o; A=Q+n*(o_+teb); B=Q+n*o_
    def pas(G,nr,hal=None): m=kisi(G); ok=(m[1].reshape(G.shape)*nr).sum()>0; m=m if ok else (m[0],-m[1],m[2][:,::-1]); return m if hal is None else (m[0],hal.reshape(-1,3),m[2])
    yield pas(A,n,n); dv=u_(np.gradient(A,axis=1)+1e-12); du=u_(np.gradient(A,axis=0)+1e-12)
    for c,G,nr in(('c',np.stack([A[:,0],B[:,0]],1),-np.stack([dv[:,0]]*2,1)),('d',np.stack([A[:,-1],B[:,-1]],1),np.stack([dv[:,-1]]*2,1)),('a',np.stack([A[0],B[0]],1),-np.stack([du[0]]*2,1)),('b',np.stack([A[-1],B[-1]],1),np.stack([du[-1]]*2,1))):
        if c in strip: yield pas(G,nr)
def renggang(p,d=.0034,tutup=False,tol=.00026,maks=.030):   # sederhanakan garis: rapat di lengkung, jarang di bagian lurus
    p=np.asarray(p,float); j=np.r_[True,np.linalg.norm(np.diff(p,axis=0),axis=1)>1e-5]; p=p[j]
    if tutup and np.linalg.norm(p[0]-p[-1])<1e-4: p=p[:-1]
    q=np.concatenate([p,p[:1]]) if tutup else p; n=len(q); s=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]); ambil=[0]; i=0
    while i<n-1:
        j=i+1
        while j+1<n and s[j+1]-s[i]<maks:
            w=q[j+1]-q[i]; L_=np.linalg.norm(w); w=w/max(L_,1e-9); e=q[i+1:j+1]-q[i]; 
            if L_>1e-4 and np.linalg.norm(e-(e@w)[:,None]*w,axis=1).max()<tol: j+=1
            else: break
        if s[j]-s[i]<.0016 and j<n-1:
            while j<n-1 and s[j]-s[i]<.0016: j+=1
        ambil.append(j); i=j
    return q[ambil[:-1]] if tutup else q[ambil]
def nrm(S,u,v_,luar): n=normal(S,np.asarray(u,float),np.asarray(v_,float)); return n*np.sign((n*luar(S(u,v_))).sum(-1,keepdims=True)+1e-12)
SISI={'u0':lambda us,vs:(us*0+0,None)}
def pelat(k_,nm,S,us,vs,off,teb,luar,rol='',r=.0021,rmat=None,paku=None,uv=None,grs='',rg=.0009):
    """rol: gabungan 'a' (u awal) 'b' (u akhir) 'c' (v awal) 'd' (v akhir) atau 'abcd' = keliling"""
    us,vs=np.asarray(us,float),np.asarray(vs,float); k_.isi(nm,lembar2(S,us,vs,off,teb,luar,''.join(c for c in 'abcd' if c not in rol and rol!='semua'))); 
    def tepi(c):
        U,V_={'a':(vs*0+us[0],vs),'b':(vs*0+us[-1],vs),'c':(us,us*0+vs[0]),'d':(us,us*0+vs[-1])}[c]; return U,V_
    def kurva(U,V_,dy): o=np.asarray(off(V_) if callable(off) else off,float)+0*U; return S(U,V_)+nrm(S,U,V_,luar)*(o+dy)[:,None]
    if rol=='abcd' or rol=='semua':
        L=[tepi('c'),tepi('b'),tuple(q[::-1] for q in tepi('d')),tuple(q[::-1] for q in tepi('a'))]; U=np.concatenate([q[0][:-1] for q in L]); V_=np.concatenate([q[1][:-1] for q in L]); p=kurva(U,V_,teb*.5); jr=np.linalg.norm(p-np.roll(p,1,0),axis=1); p=renggang(p,.0034,True); k_.pipa(rmat or nm,p,r,True,6)
    else:
        for c in rol: U,V_=tepi(c); p=kurva(U,V_,teb*.5); jr=np.concatenate([[1],np.linalg.norm(np.diff(p,axis=0),axis=1)]); p=renggang(p); k_.pipa(rmat or nm,p,r,False,6); [k_.bola(rmat or nm,p[i],r*.99,sub=0) for i in(0,-1)]
    return S
def paku(k_,nm,S,U,V_,off,luar,r=.0034,t=.55,sub=1):   # paku keling berkepala bulat di permukaan
    for u__,v__ in zip(np.atleast_1d(U),np.atleast_1d(V_)):
        u__,v__=np.array(float(u__)),np.array(float(v__)); n=nrm(S,u__[None],v__[None],luar)[0]; kepala(k_,nm,S(u__,v__)+n*off,n,r,t)
def kepala(k_,nm,c,n,r=.0034,t=.55,seg=None):
    seg=seg or (7 if r<.0033 else 8)
    n=u_(n); a=u_(np.cross(n,[.3,.9,.2])); b=np.cross(n,a); ph=np.arange(seg)*2*np.pi/seg; q=np.array([-.25,.35,1.0]) if seg<9 else np.array([-.25,0,.35,.7,1.0]); L=[]
    for e in q: L.append(c+n*(t*r*np.sin(max(e,0)*np.pi/2)+min(e,0)*r)+(a*np.cos(ph)[:,None]+b*np.sin(ph)[:,None])*r*(np.cos(max(e,0)*np.pi/2)+(1e-3 if e==1 else 0)))
    m=kisi(np.array(L),True); k_.tambah(nm,m if (m[1]*(m[0]-c+n*r)).sum()>0 else (m[0],-m[1],m[2][:,::-1]))
def tali(k_,nm,p,n,lebar=.0085,tebal=.0026): p=np.asarray(p,float); n=np.broadcast_to(np.asarray(n,float),p.shape); k_.tambah(nm,Sj.pita(p,np.cross(np.gradient(p,axis=0),n),tebal,lebar))
def gesper(k_,nm,c,n,d,w=.0105,h=.0085,r=.0013,lidah=True):   # bingkai gesper persegi membulat; d arah tali
    n=u_(n); d=u_(np.asarray(d,float)-n*(np.asarray(d,float)@n)); s=np.cross(n,d); t=(np.arange(12)+.5)*2*np.pi/12; f=lambda x:np.sign(x)*np.abs(x)**.5
    k_.pipa(nm,c+s*(f(np.cos(t))*w)[:,None]+d*(f(np.sin(t))*h)[:,None],r,True,5)
    if lidah: q=np.linspace(-1,1,5)[:,None]; k_.pipa(nm,c+d*q*h*1.05+n*(.0013+.0008*(1-q**2)),r*.75,False,5)
def rebah(at,Pt,jarak=.0022,n=40,it=14):   # kurva yang berbaring di atas benda
    p=Cs(np.arange(len(Pt)),np.array(Pt,float))(np.linspace(0,len(Pt)-1,n))
    for _ in range(it): p=p+grad(at,p)*(jarak-at(p))[:,None]*.8; p[1:-1]=(p[1:-1]*2+p[:-2]+p[2:])/4
    p=p+grad(at,p)*np.maximum(jarak-at(p),0)[:,None]; return p
def simpan(nm,k_,**l):
    Z={n:m for n,m in k_.hasil().items()}; np.save(f'/home/claude/zirah/bengkel/kirasir/tmp/{nm}.npy',np.array([Z,l],dtype=object),allow_pickle=True); print(nm,{n:len(m[2]) for n,m in Z.items()},'total',sum(len(m[2]) for m in Z.values())); return Z
def muat(nm): a=np.load(f'/home/claude/zirah/bengkel/kirasir/tmp/{nm}.npy',allow_pickle=True); return a[0],a[1]
def jl(*nm): return [m for q in nm for m in muat(q)[0].values()]
R_=np.radians

def rata(p,d,tutup=False):   # sebar titik sama rapat
    p=np.asarray(p,float); p=np.concatenate([p,p[:1]]) if tutup else p; s=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]); j=np.r_[True,np.diff(s)>1e-7]; n=max(int(round(s[-1]/d)),4); t=np.linspace(0,s[-1],n+1); q=np.stack([np.interp(t,s[j],p[j,i]) for i in range(3)],1); return q[:-1] if tutup else q
def pilin(k_,nm,p,r,tutup=False,jarak=.0011,langkah=.0062,ns=6,dal=.20):   # tepi gulung berpilin seperti tambang
    q=rata(p,jarak,tutup); n=len(q); t=u_(np.roll(q,-1,0)-np.roll(q,1,0) if tutup else np.gradient(q,axis=0)); a=np.cross(t[0],[.31,.87,.38]); a/=np.linalg.norm(a); fr=[]
    for i in range(n): a=a-t[i]*(a@t[i]); a/=np.linalg.norm(a); fr.append((a,np.cross(t[i],a)))
    ph=np.arange(ns)*2*np.pi/ns; L=n*jarak; m=max(round(L/langkah),1); S=np.stack([q[i]+(r*(1+dal*np.cos(2*ph-2*np.pi*m*i/n)))[:,None]*(np.cos(ph)[:,None]*fr[i][0]+np.sin(ph)[:,None]*fr[i][1]) for i in range(n)])
    if tutup: S=np.concatenate([S,S[:1]])
    a_,nn,f=kisi(S,True); c=np.repeat(np.concatenate([q,q[:1]]) if tutup else q,ns,0); k_.tambah(nm,(a_,nn,f) if ((a_-c)*nn).sum()>0 else (a_,-nn,f[:,::-1]))
    if not tutup: [k_.bola(nm,q[i],r*.99,sub=0) for i in(0,-1)]
rapat=lambda us,c,w=.05,n=9:np.unique(np.round(np.concatenate([us,c+w*np.linspace(-1,1,n)]),6))
