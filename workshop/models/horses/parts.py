"""kuku, tapal, telinga, mata, surai, ekor (posisi diam). Keluaran: daftar bagian {nama:(v,f,warna|None,tulang)}"""
import sys,numpy as np; sys.path.insert(0,'/home/claude/zirah/bengkel/horses')
from scipy.spatial import cKDTree
S=1.5/224; pz=lambda x:(650-np.asarray(x,float))*S; py=lambda y:(603-np.asarray(y,float))*S
K=1.367e-3; Zp,Yp=float(pz(556)),float(py(321)); hz=lambda x:Zp+(np.asarray(x,float)-425)*K; hy=lambda y:Yp-(np.asarray(y,float)-212)*K
def kisi(G,tutup=False):       # G (n,m,3) -> v,f ; tutup = arah m melingkar
    n,m=G.shape[:2]; i,j=np.meshgrid(np.arange(n-1),np.arange(m if tutup else m-1),indexing='ij'); i,j=i.ravel(),j.ravel(); k=(j+1)%m; a,b,c,d=i*m+j,i*m+k,(i+1)*m+k,(i+1)*m+j
    return G.reshape(-1,3),np.vstack([np.c_[a,b,c],np.c_[a,c,d]]).astype(np.int32)
def gab(L):
    v=[];f=[];o=0
    for a,b in L: v.append(a);f.append(b+o);o+=len(a)
    return np.vstack(v),np.vstack(f)
def u_(a): return a/(np.linalg.norm(a,axis=-1,keepdims=True)+1e-12)
def kuku(z0,x0,sisi,depan):    # z0 = tengah telapak
    t=np.linspace(0,2*np.pi,49)[:-1]; L=.143 if depan else .138; Wd=.066 if depan else .061
    def cin(p,top): # p 0 atas 1 bawah
        zt=(.034 if depan else .031)*(1-p); hd=(.057+(L/2-.057)*p); w=.047+(Wd-.047)*p; c=np.cos(t); s=np.sin(t)
        r=np.where(c>0,1.,1-.10*c**2*p); zz=c*hd*r-zt*.9; xx=np.sign(s)*np.abs(s)**.92*w; yy=np.full_like(t,.078*(1-p)+.008)-np.where(c<0,c**2,0)*.018*(1-p)
        return np.c_[xx,yy,zz]
    R=[cin(p,0) for p in np.linspace(0,1,9)]; a=R[0].copy(); a[:,[0,2]]=(a[:,[0,2]]-a[:,[0,2]].mean(0))*.75+a[:,[0,2]].mean(0); a[:,1]+=.010; G=np.stack([a]+R)
    v,f=kisi(G,True); f=f[:,::-1]; b=R[-1]; o=np.vstack([b,b.mean(0,keepdims=True)]); k=len(t); fb=np.c_[np.arange(k),np.roll(np.arange(k),-1),np.full(k,k)]
    tp=G[0]; o2=np.vstack([tp,tp.mean(0,keepdims=True)]); K_=gab([(v,f),(o,fb),(o2,fb[:,::-1])])
    m=(np.cos(t)>-.80); q=b[m]; i=np.argsort(np.arctan2(q[:,0],q[:,2])); q=q[i]; c=b.mean(0); d=u_((q-c)*[1,0,1]); q1=q+d*.0025; q2=q-d*.022        # tapal besi
    y0,y1=.0,.0085; T=np.stack([np.c_[q1[:,0],np.full(len(q),y1),q1[:,2]],np.c_[q1[:,0],np.full(len(q),y0),q1[:,2]],np.c_[q2[:,0],np.full(len(q),y0),q2[:,2]],np.c_[q2[:,0],np.full(len(q),y1),q2[:,2]]],1)
    tv,tf=kisi(T,True); n=len(q)*4; tf=np.vstack([tf,[[0,1,2],[0,2,3],[n-4,n-2,n-3],[n-4,n-1,n-2]]])
    g=np.array([sisi*x0,0,z0]); s=np.array([sisi,1,1]); fl=lambda f:f[:,::-1] if sisi<0 else f
    return (K_[0]*s+g,fl(K_[1])),(tv*s+g,fl(tf))
def telinga(sisi):
    P=np.array([hz(406),hy(247)]); U=np.linspace(0,1,34); A=np.linspace(-1,1,29); o=[]
    ax=u_(np.array([.13,.96,.22])); depan=u_(np.array([.62,-.1,.72])); depan=u_(depan-ax*(depan@ax)); sm=np.cross(ax,depan)
    w=np.interp(U,[0,.10,.22,.42,.62,.80,.92,1],[.026,.0265,.0280,.0320,.0300,.0205,.0095,.0010]); from scipy.ndimage import gaussian_filter1d as g1; w=g1(w,1.2,mode='nearest'); buka=g1(np.interp(U,[0,.12,.24,.45,.7,1],[180,178,158,122,104,92]),1.5,mode='nearest')
    def muka(off):
        G=[]
        for u,r,b in zip(U,w,buka):
            a=np.radians(A*b); c=np.array([.031,P[1],P[0]])+ax*.198*u+depan*(.020*np.sin(u*np.pi*.9)-.016*u*u)+sm*(-.012*np.sin(u*np.pi))+np.array([-.016*max(u-.6,0)**1.5*2.5,0,0]); rr=np.maximum(r-off,.0004); G.append(c+(-np.cos(a)[:,None]*depan*.86+np.sin(a)[:,None]*sm)*rr)
        return np.array(G)
    a,b=muka(0),muka(.0032); va,fa=kisi(a); vb,fb=kisi(b); n=len(va); t=len(A); s1=[]
    for j in (0,t-1):
        i=np.arange(len(U)-1)*t+j; q=np.vstack([np.c_[i,i+t,i+t+n],np.c_[i,i+t+n,i+n]]); s1.append(q if j else q[:,::-1])
    v=np.vstack([va,vb]); f=np.vstack([fa,fb[:,::-1]+n]+s1); dalam=np.r_[np.zeros(n),np.ones(n)]; return v*[sisi,1,1],(f if sisi>0 else f[:,::-1]),dalam
def bola(c,r,sk=(1,1,1),n=3):
    import trimesh; t=trimesh.creation.icosphere(subdivisions=n); return np.array(t.vertices)*r*np.array(sk)+c,np.array(t.faces,np.int32)
def helai(P,w,tb,rujuk,ns=4):      # satu ikal: P (n,3), lebar, tebal, arah "muka"
    T=u_(np.gradient(P,axis=0)); N_=u_(rujuk-T*(rujuk*T).sum(1,keepdims=True)); B=np.cross(T,N_); a=np.linspace(0,2*np.pi,ns+1)[:-1]
    return kisi(P[:,None]+B[:,None]*(np.cos(a)[None,:,None]*w[:,None,None])+N_[:,None]*(np.sin(a)[None,:,None]*tb[:,None,None]),True)
class Kulit:                       # jarak kira-kira ke permukaan badan
    def __init__(s,v,f):
        n=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]); N=np.zeros_like(v,float); [np.add.at(N,f[:,k],n) for k in range(3)]; s.n=u_(N); s.v=v; s.t=cKDTree(v)
    def dorong(s,p,j):
        d,i=s.t.query(p,k=6); w=1/(d+1e-4)[...,None]; w/=w.sum(-2,keepdims=True); n=u_((s.n[i]*w).sum(-2)); q=(s.v[i]*w).sum(-2); h=((p-q)*n).sum(-1); return p+n*np.maximum(j-h,0)[...,None],n
def alir(kulit,p,arah,L,n,j,acak,rng,berat=(0,-1,0),kaku=.72):
    P=[p];d=u_(np.array(arah,float));dl=L/n;ns=[]
    for i in range(n):
        d=u_(d*kaku+np.array(berat,float)*(1-kaku)+acak*(i/n)); q,nn=kulit.dorong(P[-1]+d*dl,j); d=u_(q-P[-1]); P.append(P[-1]+d*dl); ns.append(nn)
    return np.array(P),np.vstack([ns[:1],ns])
def rambut(kulit,F=lambda p:p,angin=0.,seed=3):   # F memetakan titik diam ke pose
    r=np.random.default_rng(seed); O=[];W=[];kel=[]
    def tambah(P,N_,w,tb,c,k): v,f=helai(P,w,tb,N_); O.append((v,f)); W.append(np.full(len(v),c)); kel.append(np.full(len(v),k))
    crest=np.array([(550,320.0),(556,318.5),(565,319),(580,324.5),(600,335.5),(620,353),(640,370.5),(651,378)]); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(crest,axis=0),axis=1))]
    gb=np.array([0,-1,-angin*1.1])
    for lap,(n_,j,L0) in enumerate([(80,.004,.20),(95,.009,.24),(90,.014,.25),(60,.019,.20)]):
        for i in range(n_):
            t=(i+r.random()*.9)/n_; q=np.array([np.interp(t*s[-1],s,crest[:,k]) for k in (0,1)]); p=F(np.array([[(-.004+.010*lap)*1.,py(q[1])-.004,pz(q[0])]]))[0]
            L=L0*(.80+.4*r.random())*np.interp(t,[0,.12,.75,1],[.72,1,.95,.42]); a=np.array([r.normal(0,.06),0,r.normal(0,.16)]); P,N_=alir(kulit,p,(1,.50,-.10-angin*.5),L,11,j+r.random()*.004,a,rng=r,berat=gb,kaku=.60)
            u=np.linspace(0,1,12); ww=(.0050+.0032*r.random())*np.interp(u,[0,.15,.6,1],[.85,1,.8,.10]); tambah(P,N_,ww,ww*.42,.75+.5*r.random(),0)
    for i in range(46):            # jambul
        p=F(np.array([[r.normal(0,.017),float(hy(212)),float(hz(424))+r.normal(0,.012)]]))[0]; P,N_=alir(kulit,p,(r.normal(0,.16),.10,.8),.175*(.6+.55*r.random()),11,.004+r.random()*.014,np.array([r.normal(0,.10),0,0]),r,kaku=.55); u=np.linspace(0,1,12); ww=.0048*np.interp(u,[0,.2,.6,1],[.8,1,.8,.1]); tambah(P,N_,ww,ww*.42,.75+.5*r.random(),0)
    e=np.array([(812,394.5),(822,400),(829,412),(831.5,428),(832,446)]); se=np.r_[0,np.cumsum(np.linalg.norm(np.diff(e,axis=0),axis=1))]
    for i in range(210):           # ekor
        t=r.random()**.9 if i>44 else r.random()*.10; q=np.array([np.interp(t*se[-1],se,e[:,k]) for k in (0,1)]); th=r.uniform(-np.pi*.62,np.pi*.62) if i>44 else r.uniform(-2.0,2.0); rr=np.interp(t,[0,1],[.024,.012]); p0=np.array([np.sin(th)*rr,py(q[1])+rr*(.9 if i<=44 else .4*(1-t)*np.cos(th)),pz(q[0])-np.cos(th)*rr*.9]); p=F(p0[None])[0]
        L=(.80-.22*t)*(.86+.22*r.random()); a=np.array([np.sin(th)*.10+r.normal(0,.035),0,-.05*np.cos(th)+r.normal(0,.02)]); P=[p]; d=u_(np.array([np.sin(th)*.35,(-.05 if i<=44 else -.35),-.8-angin])); n=15
        for k in range(n):
            d=u_(d*.70+np.array([0,-1,-angin*1.5*(1-.55*k/n)])*.30+a*np.interp(k/n,[0,.4,1],[.5,.3,-.55])); P.append(P[-1]+d*L/n)
        P=np.array(P); u=np.linspace(0,1,n+1); ww=(.0066+.0042*r.random())*np.interp(u,[0,.12,.6,1],[.6,1,.95,.08]); N_=np.broadcast_to(u_(np.array([np.sin(th),0,-np.cos(th)-.01])),P.shape); tambah(P,N_,ww,ww*.5,.70+.55*r.random(),1)
    v,f=gab(O); return v,f,np.concatenate(W),np.concatenate(kel)
def mata(sisi):                   # bola mata dengan iris cokelat dan pupil mendatar
    c=np.array([.0700,float(hy(309)),float(hz(501))]); v,f=bola(c*[sisi,1,1],.0222,n=4); d=(v-c*[sisi,1,1])/.0222; pd=u_(np.array([.93*sisi,.10,.34])); e=u_(np.array([0,-.48,.88])); e=u_(e-pd*(e@pd)); g=np.cross(pd,e); a,b,k=d@e,d@g,d@pd; r=np.hypot(a,b)
    iris=np.array([52,30,17.])*(.75+.5*np.clip(1-r/.62,0,1))[:,None]; w=np.where((r<.62)[:,None],iris,np.array([44,30,24.])); p=((a/.36)**2+(b/.17)**2)<1; w=np.where(p[:,None],np.array([6,6,9.]),w); w=np.where(((r>.55)&(r<.66))[:,None],np.array([22,14,10.]),w); return v,f,w
if __name__=='__main__':
    from view import *
    B=np.load('/home/claude/zirah/bengkel/horses/badan.npz'); v,f=B['v'].astype(float),B['f']; ku=Kulit(v,f); L=[(v,f,(70,95,140))]
    for s in (1,-1):
        for z,x,d in ((float(pz(624.5)),.122,1),(float(pz(817)),.120,0)):
            a,b=kuku(z,x,s,d); L+=[(a[0],a[1],(60,65,70)),(b[0],b[1],(170,170,175))]
        t=telinga(s); L.append((t[0],t[1],(75,95,135))); L.append((*bola((s*.0655,float(hy(309)),float(hz(503))),.0212),(20,20,25)))
    h=rambut(ku); L.append((h[0],h[1],np.outer(h[2],(45,45,50)))); print(len(h[1]))
    a=[lukis2(L,np.pi/2),lukis2(L,.8),lukis2(L,0,c=(0,.95,0)),lukis2(L,3.7),lukis2(L,np.pi/2,c=(0,1.6,.75),t=.95),lukis2(L,.6,c=(0,1.65,.75),t=.8),lukis2(L,-1.2),lukis2(L,.9,c=(0,.2,-.2),t=.9),lukis2(L,2.6,c=(0,.8,-1.1),t=1.2)]
    jejer(a,3,'/tmp/k.png')

