import ctypes,numpy as np,cv2; from pindah import SIM,PS,IX,NM
L=ctypes.CDLL('/home/claude/zirah/gerak/gb.so'); LAPS=sorted({s[0] for s in SIM}|{'pedang','perisai'}); Wn={'lambang':(200,60,60),'sepatu':(90,60,40),'topi_besi':(150,150,155),'mantel':(225,225,220),'perisai':(215,120,60),'pedang':(70,75,90),'jubah':(235,232,225),'baju_rantai':(120,125,135),'gambeson':(200,170,120),'celana_rantai':(95,105,125),'tudung_rantai':(130,130,140),'sarung':(130,70,40),'sabuk':(120,60,30),'sabuk_pedang':(150,75,35),'helm':(150,150,155),'lutut':(200,190,90),'sarung_tangan':(90,120,150),'telapak':(170,110,70)}
C=np.array([Wn.get(l,(190,120,110)) for l in LAPS],np.uint8)
import tutup as TU
TTP=TU.tutup(SIM)
import pickle; ST,PDG=pickle.load(open('/home/claude/zirah/gerak/pedang.pkl','rb'))
def siap(lk=1):
    P=[];W=[];T=[];I=[];o=0
    for l,_,p,w,t in SIM: t=np.asarray(t).reshape(-1,3); t=t[TTP[_]] if _ in TTP else t; P.append(p);W.append(w);T.append(t+o);I.append(np.full(len(t),LAPS.index(l),np.uint8)); o+=len(p)
    global NP0; NP0=o; import pickle as pk
    for _,p,t in PDG: t=np.asarray(t).reshape(-1,3); P.append(p);W.append(np.zeros((len(p),len(NM))));W[-1][:,0]=1;T.append(t+o);I.append(np.full(len(t),LAPS.index('pedang'),np.uint8)); o+=len(p)
    W=np.vstack(W); i=np.argsort(-W,1)[:,:4]; w=np.take_along_axis(W,i,1); w/=w.sum(1,keepdims=True); return np.vstack(P),i,w,np.vstack(T).astype(np.int32),np.concatenate(I)
PP,WI,WW,TT,II=siap()
def pose(D,X,di='sarung'):
    M=np.zeros((len(D),3,4)); M[:,:,:3]=D; M[:,:,3]=X-np.einsum('bij,bj->bi',D,PS); A=np.einsum('vk,vkij->vij',WW,M[WI]); v=np.einsum('vij,vj->vi',A[:,:,:3],PP)+A[:,:,3]; b,R,p=ST[di]; b=IX[b]; v[NP0:]=(PP[NP0:]@R.T+p)@D[b].T+X[b]; return v
def gambar(v,yaw=0,W=260,H=430,sk=205,cy=-.76,cx=0,tambahan=None):
    t=np.radians(yaw); c,s=np.cos(t),np.sin(t); q=np.stack([(v[:,0]-cx)*c-v[:,2]*s,v[:,1],(v[:,0]-cx)*s+v[:,2]*c],1); P=np.stack([W/2+q[:,0]*sk,H/2-(q[:,1]-cy)*sk,q[:,2]*sk],1).astype(np.float32); Z=np.full(W*H,-1e9,np.float32); O=np.full((H,W,3),225,np.uint8); D=np.zeros(W*H,np.uint8); f=ctypes.c_void_p
    a=lambda x:x.ctypes.data_as(f); L.gb(a(P),a(TT),len(TT),a(C),a(II),W,H,a(Z),a(O),a(D)); yl=int(H/2-(-1.644-cy)*sk); 
    if 0<yl<H: O[yl,:]=O[yl,:]//2
    return O[:,:,::-1].copy()

def tambahP(v,D,X):      # titik perisai untuk satu bingkai, lalu gambar bersama badan
    from perisai import PRM,RP,TP
    b=IX['siku_ki']; return [(p@RP.T+TP)@D[b].T+X[b] for _,p,_ in PRM]
def gambarP(v,D,X,yaw,*a,**k):
    global TT,II
    from perisai import PRM
    P=tambahP(v,D,X); t0,i0=TT,II; o=len(v); T=[t0]; I=[i0]
    for (_,p,t),_q in zip(PRM,P): T.append((t+o).astype(np.int32)); I.append(np.full(len(t),LAPS.index('perisai'),np.uint8)); o+=len(p)
    TT=np.vstack(T).astype(np.int32); II=np.concatenate(I); r=gambar(np.vstack([v]+P),yaw,*a,**k); TT,II=t0,i0; return r
