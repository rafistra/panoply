import numpy as np
from scipy.spatial.transform import Rotation as Ro
def baca(f,fps=30):
    T=open(f).read().split('MOTION'); N=[];P=[];O=[];C=[];tum=[]; ujung=False; ch=[]
    for l in T[0].splitlines():
        a=l.split()
        if not a: continue
        if a[0] in('ROOT','JOINT'): N.append(a[1]);P.append(tum[-1] if tum else -1);O.append(None);C.append([]);pend=len(N)-1;ujung=False
        elif a[0]=='End': ujung=True
        elif a[0]=='{': tum.append(-9 if ujung else pend)
        elif a[0]=='}': 
            if tum.pop()==-9: ujung=False
        elif a[0]=='OFFSET' and not ujung: O[tum[-1]]=[float(x) for x in a[1:]]
        elif a[0]=='CHANNELS': C[tum[-1]]=a[2:]; ch.append((tum[-1],a[2:]))
    L=T[1].strip().splitlines(); n=int(L[0].split()[1]); dt=float(L[1].split()[2]); D=np.array([[float(x) for x in l.split()] for l in L[2:2+n]]); st=max(1,round(1/(fps*dt))); D=D[::st]; nf=len(D); O=np.array(O,float); R=np.zeros((nf,len(N),3,3)); k=0; root=np.zeros((nf,3))
    for j,c in ch:
        A=D[:,k:k+len(c)]; k+=len(c); r=[i for i,x in enumerate(c) if 'rot' in x]; t=[i for i,x in enumerate(c) if 'pos' in x]
        if t: root=np.stack([A[:,c.index(x+'position')] for x in 'XYZ'],1)
        R[:,j]=Ro.from_euler(''.join(c[i][0] for i in r),A[:,r],degrees=True).as_matrix()
    W=np.zeros_like(R);X=np.zeros((nf,len(N),3))
    for j in range(len(N)):
        if P[j]<0: W[:,j]=R[:,j];X[:,j]=root
        else: W[:,j]=W[:,P[j]]@R[:,j]; X[:,j]=X[:,P[j]]+np.einsum('fij,j->fi',W[:,P[j]],O[j])
    return dict(N=N,P=P,O=O,W=W,X=X,n=nf)
