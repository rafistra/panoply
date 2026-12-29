# check_floating.py: jarak tiap potongan terpisah (komponen) ke benda lain, sesudah diposekan
import sys,io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open('mam_export.py').read())
import scipy.sparse as sp; from scipy.sparse.csgraph import connected_components as cc
from scipy.spatial import cKDTree as KT_
def komp(V,F):
    _,g=np.unique(np.round(V,5),axis=0,return_inverse=True); g=g.ravel(); n=g.max()+1; f=g[F]; i=np.concatenate([f[:,[0,1]],f[:,[1,2]]]); _,l=cc(sp.coo_matrix((np.ones(len(i)),i.T),(n,n)),False); return l[f[:,0]]
def titik(V,F,h=.004):  # sampel permukaan
    P=V[F]; A=np.linalg.norm(np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]),axis=1)/2; n=np.maximum(1,(A/h**2).astype(int)); i=np.repeat(np.arange(len(F)),n); r=np.random.default_rng(0).random((len(i),2)); k=r.sum(1)>1; r[k]=1-r[k]; return P[i,0]+r[:,:1]*(P[i,1]-P[i,0])+r[:,1:]*(P[i,2]-P[i,0])
def cek(nama,pose,buang=()):
    S={}
    for n,m in out.items():
        if n.startswith(buang): continue
        V=m[0] if n.startswith(('pedang','sarung','perisai')) else kulitkan(n,pose)[0]
        if n.startswith(('pedang','sarung')) : V=V@RS.T+TS
        if n.startswith('perisai'): V=V@RSh.T+TSh
        S[n]=(V,m[2])
    C=[]
    for n,(V,F) in S.items():
        l=komp(V,F)
        for c in np.unique(l): C.append((n,titik(V,F[l==c])))
    al=[c[1] for c in C]; idx=np.concatenate([np.full(len(a),i) for i,a in enumerate(al)]); P=np.concatenate(al); T=KT_(P); R=[]
    for i,(n,p) in enumerate(C):
        q=p[::max(1,len(p)//400)]; o=KT_(np.concatenate([a for j,a in enumerate(al) if j!=i])) if len(C)<90 else None
        if o is not None: d=o.query(q)[0]
        else:
            d,j=T.query(q,k=60); d=np.where(idx[j]!=i,d,9).min(1)
        R.append((d.min(),n,p.mean(0).round(2),len(p)))
    R.sort(key=lambda x:-x[0]); print('==',nama,'potongan',len(C)); 
    for d,n,c,k in R[:14]: print('  %5.1f mm'%(d*1000),n,c,k)
cek('diam',samping,('perisai',)); 
