# sambungan kain kote ke bahu dan ketiak: kain hitam berpinggir tali jingga, menutup celah lengan -> bahu.npy
from toolkit import *
Q=np.load(SINI+'luar_atas.npz'); jk,lo=Q['jb'],Q['lo']; h=.004; q=np.load(SINI+'kote_medan.npz'); ar,lr=q['ar'],q['lo']
i0=int((.085-lo[0])/h); j0,j1=int((-.47-lo[1])/h),int((-.13-lo[1])/h); jk=jk[i0:,j0:j1]; jp=Q['jk'][i0:,j0:j1]; lo=lo+[i0*h,j0*h,0]; g=Grid(lo,lo+(np.array(jk.shape)-.5)*h,h); X,Y,Z=g.X,g.Y,g.Z
kt=sampel(ar,lr,.003,np.stack(np.broadcast_arrays(X,Y,Z),-1),.2)-.0162
jj=jk-.0044; k_=.026; t=np.clip(.5+.5*(jj-kt)/k_,0,1); yk=(jj*(1-t)+kt*t-k_*t*(1-t)); yk=np.minimum(g.S(yk.astype(np.float32),.004),np.maximum(jp-.0034,jk-.0100))
S0,E0=P['shoulder'],P['elbow']; f1=u_(E0-S0); L1=np.linalg.norm(E0-S0); s=((X-S0[0])*f1[0]+(Y-S0[1])*f1[1]+(Z-S0[2])*f1[2])
o1=u(np.array([1,0,0.])-f1*f1[0]); q1=np.cross(f1,o1); pr=lambda n:(X-S0[0])*n[0]+(Y-S0[1])*n[1]+(Z-S0[2])*n[2]; pU=np.arctan2(pr(q1),pr(o1))
dalam=np.where(Z>-.02,.131+.014*ss((-.235-Y)/.06),.118+.014*ss((-.225-Y)/.02))-X; bawah=-.432-Y; lengan=np.minimum(kt*0+(jj-kt),np.where(s>-.10,-((-.17+.50*ss((1-np.cos(pU))/2))*L1-s)-.040-.055*ss(((1-np.cos(pU))/2-.35)/.4),-1.))       # batas ke leher, ke pinggang, ke lengan
jala(g,'kote__kain_hitam',mx(yk,-(yk+.0056),dalam,bawah,lengan),2600)
F=N.gaussian_filter(yk,1.); at_=lambda p:sampel(F,lo,h,p)
class B_(Benda):
    def __init__(s,f): s.at=f
b=B_(at_); K=Kaku()
def lintas(P_,n=44): return b.rebah(P_,.0010,n,False)
for sg in(1,): 
    K.pipa('kote__tali_jingga',lintas([[.140,-.206,-.030],[.140,-.214,.010],[.143,-.236,.050],[.168,-.262,.078],[.192,-.296,.070]]),.0022,ns=5)
    K.pipa('kote__tali_jingga',lintas([[.140,-.206,-.030],[.140,-.216,-.070],[.150,-.250,-.105],[.176,-.296,-.112]]),.0022,ns=5)
L={n:m[:3] for n,m in lapis.items()}|{n:m[:3] for n,m in K.hasil().items()}
for n in list(L): a,nn,f=L[n]; L[n]=(np.concatenate([a,a*mir]),np.concatenate([nn,nn*mir]),np.concatenate([np.asarray(f),np.asarray(f)[:,::-1]+len(a)]))
L={n.replace('kote__','bahukain__'):m for n,m in L.items()}; simpan('bahu.npy',L); jumlah(L)
