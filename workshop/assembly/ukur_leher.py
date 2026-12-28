from katalog import *
import re
from scipy.spatial import cKDTree
from joblib import Parallel,delayed
LENTUR={'mamluk':'tirai','mongol':'tirai','samurai':'shikoro','masamune':'shikoro','kirasir:lobster':'ekor'}
def muka(k,ekstra=()):
    P=[];N=[];K=[]
    for l,n,v,t in badan(k)+([x for x in badan(k,True) if x[0] in('tudung','tudung_rantai','tudungb')] if 'kepala' in ekstra else []):
        if l in('manekin','tubuh') and k!='majapahit': pass
        s=t[(v[t][:,:,1].max(1)>-.42)&(v[t][:,:,1].min(1)<.0)&(np.abs(v[t][:,:,0]).max(1)<.36)]
        if not len(s): continue
        p,m,_=sampel(v,s); q=(m*(p-np.c_[0*p[:,0],np.full(len(p),-.30),np.full(len(p),-.03)])).sum(1)>0; P.append(p[q]);N.append(m[q]);K+=[l]*q.sum()
    return np.vstack(P),np.vstack(N),np.array(K)
def titik(h):
    P=[];K=[]
    for n,v,t in helm(h):
        if re.search('dagu__(kulit|tali)|_tali$|dagu$|sabuk_depan',n) and h not in('kirasir','kirasir:tutup'): continue
        s=t[v[t][:,:,1].min(1)<.0]
        if len(s): p,_,_=sampel(v,s); P.append(p); K+=[n.split('__')[0]]*len(p)
    return (np.vstack(P),np.array(K)) if P else (np.zeros((0,3)),np.array([]))
def jarak(M,p,k=6):
    P,N,K,T=M; d,i=T.query(p,k=k); w=1/(d+1e-3); w/=w.sum(1,keepdims=True); n=u_((N[i]*w[...,None]).sum(1)); return ((p-(P[i]*w[...,None]).sum(1))*n).sum(1),d[:,0],K[i[:,0]],n
if __name__=='__main__':
    import re
    HP={h:titik(h) for h in HL}
    def satu(k):
        P,N,K=muka(k); M=(P,N,K,cKDTree(P)); R={}
        for h in HL:
            p,kk=HP[h]
            if not len(p): R[h]=(0,0,'',''); continue
            s,d,l,_=jarak(M,p); b=(s<-.002)&(d<.05); R[h]=(round(-1000*s[b].min()) if b.any() else 0,int(b.sum()*.016),max(set(l[b]),key=list(l[b]).count) if b.any() else '',max(set(kk[b]),key=list(kk[b]).count).replace('kabuto_','') if b.any() else '')
        return R
    H=Parallel(2)(delayed(satu)(k) for k in ZL); 
    json.dump({k:r for k,r in zip(ZL,H)},open('leher.json','w'))
    print('dalam mm / luas cm2'); print('%-18s'%''+' '.join('%-9s'%k[:9] for k in ZL))
    for h in HL: print('%-18s'%h+' '.join('%-9s'%(f"{r[h][0]}/{r[h][1]}" if r[h][0] else '.') for r in H))
    import collections; C=collections.Counter()
    for r,k in zip(H,ZL):
        for h,x in r.items():
            if x[0]>8: C[k+':'+x[2]]+=1
    print(C)
