"""kerah, tirai, dan ekor helm direbahkan di bahu tiap badan lewat kisi 72 x 9; hasil: drape.json {helm:{yh,rh,tm,n,z,d:{badan:b64 int8 (0,5 mm)}}}"""
import re; import catalog as katalog; from catalog import *; import base as dasar
_b=dasar.baca
import functools
@functools.lru_cache(None)
def tenang(k):
    j=json.load(open(D+f'tenang/{k}.json'))
    for m in j['L']: m['W']=f32(m['W']).reshape(-1,3).astype(float); m['I']=np.frombuffer(base64.b64decode(m['I']),np.uint32).astype(int).reshape(-1,3) if m['I'] else np.arange(len(m['W'])).reshape(-1,3); m['A']=None
    return j
from scipy.spatial import cKDTree; import multiprocessing as mp
EN=dict(mamluk=('tirai',None),mongol=('tirai',None),samurai=('shikoro',None),masamune=('shikoro',None),kirasir=('dagu|muka',-.098),richard=('.',-.075),milan=('.',-.100)); EN['kirasir:tutup']=('dagu|muka|visor',-.098); EN['kirasir:lobster']=('ekor|telinga',None)
NT,NV,ZC=72,9,-.02
LEPAS={'kirasir':['bayang'],'turkopol':['perisai'],'samurai':['ebira'],'mamluk':['busur']}
def lentur(h): return EN.get(h,('.',-.115))
def tubuh(k,kerah=True):
    L=[]
    for m in tenang(k)['L']:
        l=m['lap']; kp=l in KPL[k]
        if l in('helm','topi_besi') or l in PGG[k] or l in LEPAS.get(k,[]): continue
        if not m['vis'] and not kp: continue
        if kp and not(l in('tudung','tudung_rantai','tudungb')): continue
        if l.startswith('tangan') or l in('mitten','sarung_tangan','telapak','gauntlet'): continue
        L.append((l,m['nama'],m['W'],m['I']))
    return L
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
TERBUKA={'sersan','norman','templar1170','turkopol','mamluk','mongol','panah','kirasir:lobster','samurai','masamune'}
def muka(k,tutup=False):
    P=[];N=[];K=[]
    for l,n,v,t in tubuh(k):
        if tutup and k=='samurai' and l in('do','sode_ki','sode_ka'): v=v.copy(); v[:,1]-=.032*ss(-.205,-.155,v[:,1])*(1-ss(.125,.170,np.hypot(v[:,0],v[:,2]+.02)))
        s=t[(v[t][:,:,1].max(1)>-.42)&(v[t][:,:,1].min(1)<-.02)&(np.abs(v[t][:,:,0]).max(1)<.36)]
        if k=='samurai' and l=='do': s=s[v[s][:,:,1].max(1)<(-.150 if tutup else -.16)]
        if l.startswith('tudung'): s=s[v[s][:,:,1].max(1)<-.10]
        if not len(s): continue
        p,m,_=sampel(v,s); q=(m*(p-np.c_[0*p[:,0],np.full(len(p),-.30),np.full(len(p),-.03)])).sum(1)>0; P.append(p[q]);N.append(m[q]);K+=[l]*int(q.sum())
    P=np.vstack(P); return P,np.vstack(N),np.array(K),cKDTree(P)
def jarak(M,p,k=6):
    P,N,K,T=M; d,i=T.query(p,k=k); w=1/(d+1e-3); w/=w.sum(1,keepdims=True); n=u_((N[i]*w[...,None]).sum(1)); return ((p-(P[i]*w[...,None]).sum(1))*n).sum(1),d[:,0],n,K[i[:,0]]
def param(p,yh,rh,tm): r=np.hypot(p[:,0],p[:,2]-ZC); return (np.arctan2(p[:,0],p[:,2]-ZC)/(2*np.pi)*NT)%NT,np.clip(((yh-p[:,1])+np.maximum(r-rh,0))/tm,0,1)*(NV-1)
def bil(G,a,b): i=np.floor(a).astype(int)%NT; j=np.minimum(np.floor(b).astype(int),NV-2); u=(a-np.floor(a))[:,None]; v=(b-j)[:,None]; i2=(i+1)%NT; return (G[i,j]*(1-u)+G[i2,j]*u)*(1-v)+(G[i,j+1]*(1-u)+G[i2,j+1]*u)*v
def kisi(h):
    rx,yh=lentur(h); P=[]
    for n,v,t in helm(h):
        if not re.search(rx,n.split('__')[0]) or re.search('sabuk_depan|bantalan|lapik|_dalam|dagu__(kulit|tali)|^kabuto_dagu$|_tali$',n): continue
        if h in('norman','panah','turkopol') and 'dagu' in n: continue
        s=t
        if yh is not None: s=t[v[t][:,:,1].min(1)<yh]
        if len(s): P.append(sampel(v,s,.003)[0])
    if not P: return None
    P=np.vstack(P); 
    if yh is None: yh=float(np.percentile(P[:,1],97))
    P=P[P[:,1]<=yh]; 
    if len(P)<200: return None
    r=np.hypot(P[:,0],P[:,2]-ZC); rh=float(np.percentile(r[P[:,1]>yh-.012],10)); tm=float(((yh-P[:,1])+np.maximum(r-rh,0)).max())
    a,b=param(P,yh,rh,tm); i=np.round(a).astype(int)%NT; j=np.round(b).astype(int); G=np.full((NT,NV,3),np.nan); 
    C=np.zeros((NT,NV)); S=np.zeros((NT,NV,3)); np.add.at(C,(i,j),1); np.add.at(S,(i,j),P); G[C>3]=(S[C>3]/C[C>3][:,None]); return dict(yh=yh,rh=rh,tm=tm,G=G,ada=C>3,P=P)
def jatuh(K,M,diri=False):
    G,ada=K['G'],K['ada']; X0=np.where(ada[...,None],G,0); X=X0.copy(); beku=np.zeros_like(ada); beku[:,0]=True; lam=lambda:X-X0
    s0,_,_,_=jarak(M,X0[ada]); 
    if s0.min()>.004: return None
    L=np.linalg.norm(X0[:,1:]-X0[:,:-1],axis=2); pa=ada[:,1:]&ada[:,:-1]; W=ada*~beku
    for it in range(160):
        d=X-X0; w=W.astype(float); nb=np.zeros_like(d); c=np.zeros(ada.shape)          # haluskan geseran
        for ax,sh in((0,1),(0,-1),(1,1),(1,-1)):
            q=np.roll(d,sh,ax); m=np.roll(ada,sh,ax).copy()
            if ax==1: m[:,0 if sh==1 else -1]=False
            nb+=q*m[...,None]; c+=m
        d=np.where(W[...,None],d+.35*(nb/np.maximum(c,1)[...,None]-d),d); d*=.995; X=X0+d
        for j in range(NV-1):      # panjang tetap ke bawah
            e=X[:,j+1]-X[:,j]; n=np.linalg.norm(e,axis=1,keepdims=True)+1e-9; m=(pa[:,j])[:,None]; X[:,j+1]=np.where(m,X[:,j]+e/n*(L[:,j:j+1]*.75+n*.25),X[:,j+1])
        p=X[W]; s,dd,n,_=jarak(M,p); k=np.where(dd<.08,np.maximum(.0055-s,0),0); X[W]=p+n*k[:,None]*.8
    d=X-X0; d[~ada]=0
    for _ in range(40):            # isi simpul kosong
        nb=(np.roll(d,1,0)+np.roll(d,-1,0))/2; d=np.where(ada[...,None],d,nb)
    return d
def panggil(k): return SATU(k)
if __name__=='__main__':
    KS={h:kisi(h) for h in HL}; print({h:(round(K['yh'],3),round(K['rh'],3),round(K['tm'],3),int(K['ada'].sum())) if K else None for h,K in KS.items()})
    def satu(k):
        M0=muka(k); M1=muka(k,True) if k=='samurai' else M0; R={}
        for h,K in KS.items():
            if not K: R[h]=None; continue
            M=M0 if h in TERBUKA else M1
            s,dd,_,l=jarak(M,K['P']); a=s[dd<.06].min() if (dd<.06).any() else 1
            d=None
            if a<-.003 and h!=k: d=jatuh(K,M)
            if d is None: R[h]=(a,a,0,None,''); continue
            p=K['P']+bil(d,*param(K['P'],K['yh'],K['rh'],K['tm'])); s,dd,_,l=jarak(M,p); q=dd<.06; b=s[q].min(); c=np.percentile(s[q],1); R[h]=(a,c,np.linalg.norm(d,axis=2).max(),d,l[q][s[q].argmin()])
        return R
    SATU=satu; H=dict(zip(ZL,mp.get_context('fork').Pool(2).map(panggil,ZL))); O={}
    print('%-18s'%'awal>akhir(geser)'+' '.join('%-10s'%k[:10] for k in ZL))
    for h in HL:
        if not KS[h]: continue
        print('%-18s'%h+' '.join('%-10s'%('.' if H[k][h][3] is None and H[k][h][0]>-.003 else f"{-1000*H[k][h][0]:.0f}>{max(0,-1000*H[k][h][1]):.0f}({1000*H[k][h][2]:.0f})") for k in ZL))
        o={k:b64(np.clip(np.round(H[k][h][3]*2000),-127,127).astype(np.int8)) for k in ZL if H[k][h][3] is not None} if (b64:=lambda a:base64.b64encode(a.tobytes()).decode()) else 0
        if o: O[h]=dict(yh=round(KS[h]['yh'],4),rh=round(KS[h]['rh'],4),tm=round(KS[h]['tm'],4),r=lentur(h)[0],d=o)
    json.dump(O,open('drape.json','w'),separators=(',',':')); import os; print(os.path.getsize('drape.json')//1000,'KB')
