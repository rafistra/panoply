"""penutup kuda (kain wol dan rantai): bentuk awal dari bayangan jatuh badan, lalu dijatuhkan sebagai kain, digerakkan dari diam ke berderap.
   python3 cover.py kain|rantai  ->  tutup_<jenis>.npz"""
import sys,os,time,ctypes; sys.path.insert(0,'/home/claude/zirah/bengkel/horses')
from saddle import *; from pose import *; import gpytoolbox as gt
from scipy.ndimage import gaussian_filter,distance_transform_edt as edt; from skimage.measure import marching_cubes
C_=ctypes.CDLL('/home/claude/zirah/bengkel/horses/libtutup.so'); AF=np.float32; P_=lambda a:a.ctypes.data_as(ctypes.c_void_p)
def norm(v,f):
    n=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]); N=np.zeros_like(v,float); [np.add.at(N,f[:,k],n) for k in range(3)]; return u_(N)
def awan(v,f,j=.006):              # titik+normal jarang
    N=norm(v,f); _,i=np.unique(np.floor(v/j).astype(int),axis=0,return_index=True); return v[i],N[i]
class Grid:
    def __init__(s,a,b,h): s.o=np.array(a,float); s.h=h; s.N=np.ceil((np.array(b)-s.o)/h).astype(int)+1; s.ax=[s.o[k]+h*np.arange(s.N[k]) for k in range(3)]
    def titik(s): return np.stack(np.meshgrid(*s.ax,indexing='ij'),-1)
    def medan(s,V,N):              # jarak bertanda dari awan titik
        T=cKDTree(V); X=s.titik().reshape(-1,3).astype(np.float32); d,i=T.query(X,k=3,workers=2,distance_upper_bound=.07); ok=np.isfinite(d[:,2]); r=np.full(len(X),.08); d,i=d[ok],i[ok]; q=((X[ok][:,None]-V[i])*N[i]).sum(-1); tn=np.where(np.median(q,1)<0,-1,1); r[ok]=np.where(d[:,0]<.03,np.sign(np.where(q[:,0]==0,1,q[:,0]))*np.minimum(d[:,0],np.abs(q).mean(1)*.5+d[:,0]*.5),tn*d[:,0]); r=r.reshape(s.N)
        from scipy.ndimage import binary_fill_holes; dl=binary_fill_holes(r<0); r[dl&(r>.079)]=-.08; return r.astype(AF)
def potong(v,f,s):                 # sisakan s>0, tepi dipotong tepat di garis
    s=np.where(np.abs(s)<1e-7,1e-7,s); v=list(map(tuple,v)); E={}; o=[]; val=list(s)
    def tt(a,b):
        k=(min(a,b),max(a,b))
        if k not in E: t=s[a]/(s[a]-s[b]); E[k]=len(v); v.append(tuple(np.array(v[a])*(1-t)+np.array(v[b])*t))
        return E[k]
    for a,b,c in f:
        q=[x for x in (a,b,c)]; p=[s[x]>0 for x in q]; k=sum(p)
        if k==3: o.append(q)
        elif k==1: i=p.index(True); a,b,c=q[i],q[(i+1)%3],q[(i+2)%3]; o.append([a,tt(a,b),tt(a,c)])
        elif k==2: i=p.index(False); a,b,c=q[i],q[(i+1)%3],q[(i+2)%3]; x,y=tt(a,b),tt(a,c); o+= [[x,b,c],[x,c,y]]
    v=np.array(v); f=np.array(o); i,g=np.unique(f,return_inverse=True); return v[i],g.reshape(-1,3).astype(np.int32)
def rapikan_tepi(v,f,j=.004):      # satukan titik yang terlalu rapat setelah pemotongan
    m=trimesh.Trimesh(v,f,process=False); L=np.linalg.norm(v[m.edges_unique[:,0]]-v[m.edges_unique[:,1]],axis=1); p=np.arange(len(v)); b=np.zeros(len(v),bool); b[tepi(f).ravel()]=True; pk=np.zeros(len(v),bool)
    for (a,c),l in sorted(zip(map(tuple,m.edges_unique),L),key=lambda x:x[1]):
        if l>j: break
        if pk[a] or pk[c]: continue
        if b[a] and not b[c]: a,c=c,a
        p[a]=c; pk[a]=pk[c]=True
    f=p[f]; f=f[(f[:,0]!=f[:,1])&(f[:,1]!=f[:,2])&(f[:,0]!=f[:,2])]; i,g=np.unique(f,return_inverse=True); return v[i],g.reshape(-1,3).astype(np.int32)
def tepi(f):
    e=np.vstack([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]); s=np.sort(e,1); _,i,c=np.unique(s,axis=0,return_index=True,return_counts=True); return e[i[c==1]]
def terbesar(v,f,n=1):
    import scipy.sparse as sp; e=np.vstack([f[:,[0,1]],f[:,[1,2]]]); k,l=sp.csgraph.connected_components(sp.coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),(len(v),)*2)); c=np.bincount(l[f[:,0]],minlength=k); f=f[np.isin(l[f[:,0]],np.argsort(-c)[:n])]; i,g=np.unique(f,return_inverse=True); return v[i],g.reshape(-1,3).astype(np.int32)
# ---------- badan pada tiap bingkai ----------
v0,f0,_=utuh(); W0=bobot_halus(v0,f0); CF=serbu()
def lerp(t): 
    c={}
    for k in ('DK','DN','BK','BN'): c[k]=tuple(np.array(DIAM[k])*(1-t)+np.array(CF[k])*t)
    c['leher']=tuple(np.array(CF['leher'])*t); c['miring']=CF['miring']*t; c['naik']=CF['naik']*t; return c
def badan(t):
    if t==0: return v0,Rangka(DIAM)
    R=Rangka(CF if t==1 else lerp(t)); return rapikan(R(v0,W0),f0,W0,n=90 if t==1 else 30),R
def pelengkap(nm,kecuali=()):      # alas, tali dada, dst. sebagai penghalang
    d=np.load(f'/home/claude/zirah/bengkel/horses/hasil_{nm}.npz'); o=[]
    for k in ('alas','dada','dudukan','busur','perut','besi'):
        if k in kecuali: continue
        o.append((d[k+'|v'].astype(float),d[k+'|f']))
    return o
# ---------- bentuk awal ----------
MT=np.array([float(hy(309)),float(hz(503))]); AX=np.array([float(hz(690))-float(hz(396)),float(hy(530))-float(hy(200))]); AX/=np.linalg.norm(AX); PK=np.array([float(hz(396)),float(hy(200))])
def bentuk(J):
    h=.010; g=Grid((-.42,.36,-1.42),(.42,2.02,1.10),h); V,N=awan(v0,f0); O=[(V,N)]
    for a,b in pelengkap('diam',('dudukan','busur','dada')): O.append(awan(a,b))
    d=g.medan(np.vstack([a for a,_ in O]),np.vstack([b for _,b in O])); X=g.titik(); y,z=X[...,1],X[...,2]; isi=d<J['longgar']
    s=isi&(y<1.38); s=np.maximum.accumulate(s[:,::-1],axis=1)[:,::-1]        # bayangan jatuh ke bawah
    s&=(z<.52); q=isi|s
    r=J['tutup']; pad=8; q=np.pad(q,pad); dl=edt(~q)*h; q=(edt(dl<r)*h>r)[pad:-pad,pad:-pad,pad:-pad]|isi          # menutup cekungan
    f=edt(~q)*h-edt(q)*h; f=gaussian_filter(f.astype(AF),1.6); v,t,_,_=marching_cubes(f,0.004,spacing=(h,)*3); v=v+g.o; t=t[:,::-1]; m=trimesh.Trimesh(v,t,process=True); v,t=np.array(m.vertices),np.array(m.faces)
    if m.volume<0: t=t[:,::-1]
    print('awal',len(v)); out=[]
    te=np.vstack([telinga(s_)[0] for s_ in (1,-1)]); Te=cKDTree(te[te[:,1]<1.955])
    for bag in ('depan','belakang'):
        x,y,z=v.T
        if bag=='depan': k=(z>-.02)&(y>J['kelim'][0]-.06)
        else: k=(z<-.48)&(y>J['kelim'][1]-.06)
        a,b=terbesar(v,t[k[t].all(1)]); print(bag,len(a)); L=J['sisi']
        a,b=gt.remesh_botsch(a.astype(float),b.astype(np.int32),8,L,True); a,b=terbesar(a,b)
        for _ in range(1):
            x,y,z=a.T
            if bag=='depan':
                a,b=potong(a,b,z-(.062+.035*ss(1.45,1.0,y) if False else .062+.03*(1-ss(1.0,1.5,y)))); a,b=potong(a,b,a[:,1]-J['kelim'][0]-.02*np.sin(a[:,2]*0))
                u=(a[:,2]-PK[0])*AX[0]+(a[:,1]-PK[1])*AX[1]; a,b=potong(a,b,np.where((a[:,2]>.60)&((a[:,2]>.70)|((a[:,2]-PK[0])*-AX[1]+(a[:,1]-PK[1])*AX[0]>-.285)),J['moncong']-u,1.))
                e=np.hypot((a[:,2]-MT[1])*.92,(a[:,1]-MT[0])*1.12)-.034; e=np.where(a[:,2]>.55,e,1); a,b=potong(a,b,e)
                dt,_=Te.query(a); a,b=potong(a,b,dt-.013)
            else:
                a,b=potong(a,b,-.535-.02*(1-ss(1.0,1.45,y))-z); a,b=potong(a,b,a[:,1]-J['kelim'][1]); a,b=potong(a,b,np.where((a[:,2]<-.95),np.hypot(np.abs(a[:,0]),0*a[:,0])-(.060+.02*(1-ss(.7,1.2,a[:,1]))) if False else np.where((a[:,2]<-1.0)&(a[:,1]<1.42),np.maximum(np.abs(a[:,0])-.072,a[:,1]-1.362),1.),1.))
        a,b=rapikan_tepi(*terbesar(a,b),L*.45); print(bag,'jala',len(a),len(b)); out.append((a,b))
    return out
JN=dict(kain=dict(longgar=.009,tutup=.055,kelim=(.60,.62),moncong=.40,sisi=.0145,lipat=.30,ck=.22,bk=.02,tebal=.008,gr=9.8),
        rantai=dict(longgar=.010,tutup=.050,kelim=(.70,.70),moncong=.40,sisi=.0145,lipat=.16,ck=.10,bk=.004,tebal=.009,gr=14.))
def rakit(L):
    o=np.cumsum([0]+[len(a) for a,_ in L]); return np.vstack([a for a,_ in L]),np.vstack([b+o[i] for i,(_,b) in enumerate(L)]).astype(np.int32),np.concatenate([np.full(len(a),i) for i,(a,_) in enumerate(L)])
if __name__=='__main__':
    nm=sys.argv[1]; J=JN[nm]; t0=time.time(); L=bentuk(J); X0,T,G_=rakit(L); print('bentuk',round(time.time()-t0))
    # bawa titik jala mengikuti kulit terdekat (untuk bagian yang diikat)
    KV=cKDTree(v0); dd,ii=KV.query(X0,k=8); ww=1/(dd+.004); ww/=ww.sum(1,keepdims=True); Wx={k:(w[ii]*ww).sum(1) for k,w in W0.items()}
    nb=int(os.environ.get('NB',22)); g=Grid((-.44,.0,-1.86),(.44,2.06,1.08),.014); PIN=[];GR=[]
    st=[awan(a,b) for a,b in pelengkap('diam',('dudukan','busur','dada'))]+[awan(a,b) for a,b in pelengkap('serbu',('dudukan','busur','alas','perut','besi','dada'))]; dp=[awan(a,b) for a,b in pelengkap('diam')if False]
    sim=f'/home/claude/zirah/bengkel/horses/medan_{nb}.npz'; ada=os.path.exists(sim)
    if ada: GR=list(np.load(sim)['G'])
    for i in range(nb):
        t=i/(nb-1); t=t*t*(3-2*t); R=Rangka(DIAM if t==0 else CF if t==1 else lerp(t))
        if not ada: p,_=badan(t); V,N=awan(p,f0,.008); GR.append(g.medan(np.vstack([V]+[a for a,_ in st]),np.vstack([N]+[b for _,b in st])))
        PIN.append(R(X0,Wx).astype(AF) if t>0 else X0.astype(AF))
    if not ada: np.savez(sim,G=np.stack(GR))
    print('medan',round(time.time()-t0)); GR=np.stack(GR); PIN=np.stack(PIN)
    x,y,z=X0.T; pk=np.zeros(len(X0)); dep=G_==0
    u=(z-PK[0])*AX[0]+(y-PK[1])*AX[1]; pk[dep&(z>.60)&(y>1.40+ (z-.6)*0)&(u>-.12)]=1.                # kepala ikut penuh
    pk[dep&(np.abs(x)<.022)&(y>1.45)&(z<.62)]=1.                                                    # garis surai
    pk[dep&(y>1.30)&(z<.085)]=1.; pk[~dep&(z>-.575)&(y>1.25)]=1.; pk[~dep&(np.abs(x)<.03)&(y>1.40)]=1.   # diikat ke pelana, garis punggung
    e=trimesh.Trimesh(X0,T,process=False).edges_unique; D={}
    for q in T:
        for k in range(3): D.setdefault((min(q[k],q[(k+1)%3]),max(q[k],q[(k+1)%3])),[]).append(q[(k+2)%3])
    bb=np.array([a for a in D.values() if len(a)==2 and a[0]!=a[1]])
    def l0(E):
        a,b=X0[E[:,0]],X0[E[:,1]]; d=b-a; m=(a+b)/2; lp=J['lipat']*np.clip((1.30-m[:,1])/.62,0,1)**1.1*(1+.35*np.sin(m[:,2]*23+m[:,0]*19)); lp=np.where((m[:,2]>.35)&(m[:,1]>1.25),.03,lp); hz2=(d[:,0]**2+d[:,2]**2)*(1+lp)**2; return np.sqrt(hz2+d[:,1]**2)
    E=np.vstack([e,bb]).astype(np.int32); L0=l0(E); ck=np.r_[np.full(len(e),J['ck']),np.full(len(bb),J['bk'])]; tk=np.r_[np.full(len(e),.95),np.full(len(bb),J['bk'])]; o=np.random.default_rng(1).permutation(len(E)); E,L0,ck,tk=np.ascontiguousarray(E[o]),L0[o].astype(AF),ck[o].astype(AF),tk[o].astype(AF)
    def jalan(x,GR,PIN,sB,tn):
        x=np.ascontiguousarray(x,AF).copy(); G=np.ascontiguousarray(GR); Q=np.ascontiguousarray(PIN); pk_=pk.astype(AF); N=np.array(g.N,np.int32); og=g.o.astype(AF); xr=X0.astype(AF); f=ctypes.c_float
        C_.tutup(P_(x),len(x),P_(E),P_(L0),P_(ck),P_(tk),len(E),P_(G),P_(N),P_(og),f(g.h),len(G),P_(Q),P_(pk_),P_(xr),f(J['tebal']),f(.0105),sB,tn,f(J['gr']),f(.25),f(.006)); return x
    rg=np.random.default_rng(2).normal(size=X0.shape)*.0008; a=jalan(X0+rg*(1-pk)[:,None],GR[:1],PIN[:1],1,2600); print('diam',round(time.time()-t0),np.isfinite(a).all())
    b=jalan(a,GR,PIN,110,1500); print('serbu',round(time.time()-t0),np.isfinite(b).all())
    np.savez(f'/home/claude/zirah/bengkel/horses/tutup_{nm}.npz',r=X0,f=T,bag=G_,diam=a,serbu=b,pk=pk)
