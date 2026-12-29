# zirah dada berlempeng, perhiasan, jamang, keris, tombak, perisai -> /tmp/maja_k1.npy
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel'); from modelkit import *
from shapes import *
k=Kaku(); JK=Jaket(); C0=np.array([0,0,-.03]); sm=lambda a,s=2,m='nearest':N.gaussian_filter1d(np.asarray(a,float),s,axis=0,mode=m)
# ================= zirah dada =================
def titik(th,y): d=np.stack([np.sin(th),0*th,np.cos(th)],-1); return JK.tembak(np.stack([0*th,np.asarray(y)+0*th,0*th],-1)+C0+d*.16,d,0.,.10,-.15,160)
def pelat(nm,c,atas,w,hh,off0=.0012,naik=.0034,teb=.0016,rusuk=.0022,sudut=.40,nu=7,nv=9,lengkung=0.,keping=None):
    """lempeng yang rebah di dasar kulit: c pusat tepi atas, atas = arah ke atas; tepi bawah membulat dan terangkat menindih baris di bawahnya"""
    n=JK.grad(c); up=u_(atas-n*(atas@n)); ka=np.cross(up,n); us=np.linspace(-1,1,nu); vs=np.concatenate([np.linspace(0,1-sudut,3)[:-1],1-sudut*np.cos(np.linspace(0,np.pi/2,nv-2))**1.0*1.0])
    vs=np.unique(np.clip(vs,0,1)); W_=lambda v:w/2*np.sqrt(np.clip(1-np.clip((v-(1-sudut))/sudut,0,.985)**2.6,0,1))
    def S(U,V): p=c+ka*(U*W_(V))[...,None]-up*(V*hh)[...,None]; return p
    U,V=np.meshgrid(us,vs,indexing='ij'); P0=S(U,V); q=JK.tembak(P0,n,off0+naik*V+rusuk*(1-np.abs(U)**1.3)*np.clip(V*4,.3,1)*np.clip((1-V)*5,0,1),.04,-.04,90)
    from scipy.interpolate import RectBivariateSpline as Rb; f=[Rb(us,vs,q[...,i],kx=2,ky=2) for i in range(3)]; Sf=lambda a,b:np.stack([g_.ev(a,b) for g_ in f],-1)
    k.lembar(nm,Sf,us,vs,0.,teb,lambda Q,n=n:n+0*Q)
    if keping is not None:      # keping kerang bundar yang dijahit di tengah bagian lempeng yang terlihat
        r=.0104 if w>.026 else 0
        if r:
            e=np.linspace(0,2*np.pi,17)[:-1]; o=np.array(0.); cc=Sf(o,np.array(keping)); a1=u_(Sf(np.array(.3),np.array(keping))-Sf(np.array(-.3),np.array(keping))); a2=u_(Sf(o,np.array(keping+.12))-Sf(o,np.array(keping-.12))); nn=np.cross(a1,a2); nn=nn*np.sign(nn@n); a2=np.cross(nn,a1); cc=cc+nn*(teb+.0004)
            R_=np.array([1.0,1.02,.95,.62,.10]); Z_=np.array([-.0008,.0006,.0014,.0022,.0026]); S_=cc+(R_[:,None]*r*np.cos(e))[...,None]*a1+(R_[:,None]*r*np.sin(e))[...,None]*a2+np.repeat((Z_[:,None])[...,None]*nn,16,1); m=kisi(S_,True); m=m if (m[1]@nn).sum()>0 else (m[0],-m[1],m[2][:,::-1]); k.tambah('zirah__kerang',m); k.bola('zirah__tali',cc+nn*.0024,.0023,(1,1,1),0)
    return n
luas=0
TB=[-.189,-.232,-.275,-.318,-.361,-.404]; HH=.056; lb=.0335
for i,y in enumerate(TB):
    for sisi in(0,np.pi):
        if i==0 and sisi==0: continue
        yc=y-.022; a=np.linspace(-1.2,1.2,481); p=titik(sisi+a,np.full(481,yc)); s=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]); s-=np.interp(0,a,s); thm=(AD if sisi==0 else np.pi-AB)-np.radians(9.5)
        ok=(np.abs(a)<thm)&(np.abs(p[:,0])<(float(xlengan(yc))-.0085 if yc>-.392 else 9)); smax=s[ok].max()
        nb_=int(round(2*smax/lb)); lr=2*smax/nb_; e_=np.arange(nb_+1)*lr-smax
        if i%2: e_=np.concatenate([[-smax],e_[:-1]+lr/2,[smax]])
        for s0,s1 in zip(e_[:-1],e_[1:]):
            sm_=(s0+s1)/2; sx=np.linspace(s0+.002,s1-.002,5); q=np.array([[np.interp(t,s,p[:,m]) for m in range(3)] for t in sx]); yt=min(y+(.018 if i==1 and sisi==0 else .002),float(yleher(q[:,0],q[:,2]).min())-.0065); bw=y-HH
            if yt-bw<.020: continue
            c=titik(sisi+np.array(np.interp(sm_,s,a)),np.array(yt)); pelat('zirah__lempeng',c,np.array([0,1.,0]),(s1-s0)*1.02,yt-bw,sudut=min(.40,.0224/(yt-bw)),keping=1-.0215/(yt-bw) if smax-abs(sm_)>(.0165 if yc>-.36 else .030) else None); luas+=1
# baris atas pendek di kiri kanan leher (depan dan belakang) sampai tali bahu
def bahu_(x,ps): x,ps=np.broadcast_arrays(np.asarray(x,float),np.asarray(ps,float)); d=np.stack([0*ps,np.sin(ps),np.cos(ps)],-1); return JK.tembak(np.stack([x,0*x-.26,0*x-.045],-1)+d*.13,d,0.,.09,-.11,160)
for sg in(1,-1):
    for x_,ps in((.0965,28),(.0965,46),(.098,64),(.098,82),(.098,108),(.098,126),(.098,142)):
        ps=np.radians(ps); c=bahu_(sg*x_,ps); up=u_(bahu_(sg*x_,ps+.05)-c)*(1 if ps<np.radians(92) else -1); print(c.round(3),end=' ')
        if ps>np.radians(92) and c[1]<-.178: continue
        pelat('zirah__lempeng',c+up*.020,up,.036,.043,sudut=.45); luas+=1
print('lempeng',luas)
# lidah tebal di sepanjang lubang lengan, dari kelim depan lewat bahu ke kelim belakang
for sg in(1,-1):
    P_=[]
    for y in np.linspace(-.466,-.392,8): P_.append(titik(np.array(sg*(AD-.10)),np.array(y)))
    for ps in np.radians(np.linspace(-34,214,60)):
        x=.12
        for _ in range(6): q=bahu_(sg*x,ps); x=min(float(xlengan(q[1])),.142)
        P_.append(q)
    for y in np.linspace(-.392,-.466,8): P_.append(titik(np.array(sg*(AB+.10)),np.array(y)))
    P_=np.array(P_); P_=np.concatenate([P_[:1],sm(P_,2.2)[1:-1],P_[-1:]]); s=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P_,axis=0),axis=1))]); nn=int(round(s[-1]/.0265)); si=(np.arange(nn)+.5)*s[-1]/nn; Pj=np.stack([np.interp(si,s,P_[:,i]) for i in range(3)],1); T=u_(np.gradient(Pj,axis=0)); it=np.argmax(Pj[:,1])
    if sg==1: print('lidah',nn,'puncak',Pj[it].round(3))
    for i in range(nn):
        n=JK.grad(Pj[i]); kl=u_(np.cross(T[i],n)); kl=kl*np.sign(kl[0]*sg) if abs(kl[0])>.2 else kl*np.sign(kl@(Pj[i]-[0,-.33,-.03])); tr=T[i]*(-1 if i<=it else 1)   # tr: arah turun sepanjang tepi
        q=np.clip(abs(i-it)/3,0,1); ar=u_(kl+tr*.75*q); c=Pj[i]-kl*.017-tr*.004; up=-ar; ka=np.cross(up,n); us=np.linspace(-1,1,9); vs=np.unique(np.concatenate([np.linspace(0,.5,3),1-.5*np.cos(np.linspace(0,np.pi/2,6))])); L_,w=.044,.0315
        Wf=lambda v:w/2*np.sqrt(np.clip(1-np.clip((v-.5)/.5,0,.988)**2.2,0,1))*(.82+.18*np.clip(v/.4,0,1)); U,V=np.meshgrid(us,vs,indexing='ij'); p=c+ka*(U*Wf(V))[...,None]+ar*(V*L_)[...,None]; tu=(ka@tr)*U*.5+.5; bg=.0070*np.sqrt(np.clip(1-U**2,0,1))*np.clip(V/.12,.35,1)*np.sqrt(np.clip(1-((V-.35)/.66).clip(0,1)**3,0,1)); q_=JK.tembak(p,n,.0012+.0030*tu+bg+.0050*np.clip(1-V/.42,0,1),.05,-.05,110)
        from scipy.interpolate import RectBivariateSpline as Rb; f=[Rb(us,vs,q_[...,j],kx=2,ky=2) for j in range(3)]; k.lembar('zirah__lidah',lambda a,b,f=f:np.stack([g_.ev(a,b) for g_ in f],-1),us,vs,0.,.0020,lambda Q,n=n:n+0*Q)
        k.bola('zirah__tali',JK.tembak(c+ar*.011,n,.0012+.0015+.0070+.0036),.0030,(1,1,1))
# rol tepi: leher, kelim, dan tepi sisi
ph=np.linspace(0,2*np.pi,90,endpoint=False); L=[]
for f in ph:
    d=np.array([np.sin(f),0,np.cos(f)]); r=np.linspace(.02,.14,121); p=np.array([0,0,-.045])+r[:,None]*d; y=yleher(p[:,0],p[:,2]); p[:,1]=y; a=JK.at(p); i=np.where(a<0)[0]; i=i[i>3]; j=np.argmax(np.abs(np.diff(np.sign(a)))>0); L.append(p[j])
L=sm(np.array(L),1.3,'wrap'); k.pipa('zirah__tepi',L+JK.grad(L)*.0015,.0044,True)
for a,b in((-(AD-.02),AD-.02),(AB+.02,2*np.pi-AB-.02)): t=np.linspace(a,b,50); p=titik(t,np.full(50,-.4775)); k.pipa('zirah__tepi',p+JK.grad(p)*.0008,.0046)
for sg in(1,-1):
    e=[]
    for a in(AD,AB): y=np.linspace(-.4775,-.385,14); p=titik(np.full(14,sg*a),y); k.pipa('zirah__tepi',p-JK.grad(p)*.0010,.0036); e.append((y,p))
    # tali silang di sisi badan
    yk=np.array([-.468,-.450,-.432,-.414,-.397]); a_=np.array([titik(np.array(sg*(AD-.03)),np.array(y)) for y in yk]); b_=np.array([titik(np.array(sg*(AB+.03)),np.array(y)) for y in yk])
    for A_,B_ in((a_,b_),(b_,a_)):
        for i in range(4):
            t=np.linspace(0,1,14); th0,th1=[np.arctan2(q[0],q[2]+.03) for q in(A_[i],B_[i+1])]; q=titik(th0+(th1-th0)*t,yk[i]+(yk[i+1]-yk[i])*t); g_=JK.grad(q); of=np.interp(t,[0,.12,.3,.7,.88,1],[.0052,.0052,.0006,.0006,.0052,.0052]); of=sm(of,1.); k.pipa('zirah__tali',q+g_*of[:,None],.0019,ns=6)
    for q in(*a_,*b_): k.bola('zirah__tali',q+JK.grad(q)*.0045,.0034)
np.save('/tmp/maja_k1.npy',np.array(k.hasil(),dtype=object),allow_pickle=True); print({n:len(m[2]) for n,m in k.hasil().items()})
