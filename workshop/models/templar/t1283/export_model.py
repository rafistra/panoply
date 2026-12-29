import sys; sys.path.insert(0,'/home/claude/zirah/bengkel/templar'); from common import *
from scipy.spatial import cKDTree; import scipy.sparse as sp, modelkit as bengkel; from scipy.sparse.csgraph import dijkstra
J,_=np.load(D0+'t1283/kaku.npy',allow_pickle=True)
# lengan kemeja dan jubah mengikuti lengan manekin; rok tidak boleh terbawa tangan
P=np.concatenate([MANEKIN[n][0] for n in('manekin','tangan')]); BM=np.concatenate([bengkel.BOBOT_M[n] for n in('manekin','tangan')]); nl=[i for n,i in bengkel.ix.items() if any(s in n for s in('lengan','siku','hasta','tangan','jari','jempol','ibu'))]; print(list(bengkel.ix)[:14]); la=BM[:,nl].sum(1)
KA,KB,KL=cKDTree(P),cKDTree(P[la<.02]),cKDTree(P[la>.6]); BB={}; IB=np.where(la<.02)[0]; IL=np.where(la>.6)[0]
for n in('jubah__wolgelap','jubah__pinggir','kemeja__linen'):
    X,_n,F=J[n][:3]; u4,i4=np.unique(np.round(X,4),axis=0,return_inverse=True); i4=i4.ravel(); f4=i4[F]; E4=np.r_[f4[:,:2],f4[:,1:],f4[:,[2,0]]]; E4=E4[E4[:,0]!=E4[:,1]]; w4=np.linalg.norm(u4[E4[:,0]]-u4[E4[:,1]],axis=1)
    A4=sp.coo_matrix((w4,(E4[:,0],E4[:,1])),shape=(len(u4),)*2).tocsr(); m4=np.where((np.abs(u4[:,0])>.27)&(u4[:,1]<-.60)&(u4[:,1]>-.80))[0]; dg=np.full(len(X),9.)
    if len(m4)>4: dg=dijkstra(A4.maximum(A4.T),indices=m4,min_only=True)[i4]   # jarak sepanjang kain dari manset
    badan=(dg>.30)&(X[:,1]<-.27)&((np.abs(X[:,0])<.178)|(X[:,1]<-.42)); lengan=dg<.25
    def ambil(K,idx,x): d,i=K.query(x,k=10); w=1/(d+.004)**2; w/=w.sum(1,keepdims=True); return (BM[idx[i]]*w[...,None]).sum(1)
    B=ambil(KA,np.arange(len(P)),X); B[badan]=ambil(KB,IB,X[badan])
    if lengan.any(): B[lengan]=ambil(KL,IL,X[lengan])
    u,inv=np.unique(np.round(X,5),axis=0,return_inverse=True); inv=inv.ravel(); f=inv[F]; m=len(u)
    A=sp.coo_matrix((np.ones(f.size),(f.ravel(),np.roll(f,-1,1).ravel())),shape=(m,m)).tocsr(); A=((A+A.T)>0).astype(float); g=np.maximum(np.asarray(A.sum(1)).ravel(),1)[:,None]; c=np.bincount(inv,minlength=m)[:,None]
    U=np.zeros((m,B.shape[1])); np.add.at(U,inv,B); U/=c
    for _ in range(6): U=.5*U+.5*(A@U)/g
    BB[n]=U[inv]; Q4=np.c_[X,np.minimum(dg,.6)*.5]
    if n=='jubah__wolgelap': KJ=cKDTree(Q4)
    if n=='kemeja__linen':   # kemeja ikut bobot jubah di atasnya supaya tidak menembus bahu
        d,i=KJ.query(Q4,k=8); w=1/(d+.004)**2; w/=w.sum(1,keepdims=True); BB[n]=(BB['jubah__wolgelap'][i]*w[...,None]).sum(1)
# ruang gerak di pundak: jubah sedikit lebih longgar, kemeja sedikit lebih rapat
for n,h in(('jubah__wolgelap',.003),('kemeja__linen',-.0015)):
    m=list(J[n]); X=m[0]; w=np.exp(-((np.abs(X[:,0])-.215)/.055)**2-((X[:,1]+.27)/.10)**2); u,inv=np.unique(np.round(X,5),axis=0,return_inverse=True); inv=inv.ravel(); nn=np.zeros((len(u),3)); np.add.at(nn,inv,m[1]); nn/=np.maximum(np.linalg.norm(nn,axis=1,keepdims=True),1e-9); m[0]=X+nn[inv]*(h*w)[:,None]; J[n]=tuple(m)
ekspor('templar1283',J,BB,{},[],{})
