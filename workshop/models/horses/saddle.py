"""alas, pelana kayu berlapis kulit, tali perut ganda, tali dada, sanggurdi, kekang. Badan kuda diam (tubuh tidak berubah antarpose, kecuali dada dan kepala)."""
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel/horses')
import numpy as np, trimesh
from parts import *; from scipy.spatial import ConvexHull
from scipy.interpolate import CubicSpline
def lur(P,n,tutup=False):         # sampel ulang rata
    P=np.asarray(P,float); P=np.vstack([P,P[:1]]) if tutup else P; s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; u=np.linspace(0,s[-1],n+1)[:-1] if tutup else np.linspace(0,s[-1],n); return np.stack([np.interp(u,s,P[:,k]) for k in range(P.shape[1])],1)
def mulus(P,n,tutup=False):
    P=np.asarray(P,float); Q=np.vstack([P,P[:1]]) if tutup else P; s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))**1.]; c=CubicSpline(s,Q,bc_type='periodic' if tutup else 'natural'); return c(np.linspace(0,s[-1],n+1)[:-1] if tutup else np.linspace(0,s[-1],n))
def pita(P,N_,l,t,tutup=False):   # tali pipih: lebar l, tebal t, menghadap N
    n=len(P); T=np.roll(P,-1,0)-np.roll(P,1,0) if tutup else np.gradient(P,axis=0); T=u_(T); N_=u_(N_-T*(N_*T).sum(1,keepdims=True)); B=np.cross(N_,T); l=np.broadcast_to(l,n)[:,None]/2; b=np.minimum(.0012,t*.3)
    K=[(-1,0),(-1,t-b),(-1+.04,t),(1-.04,t),(1,t-b),(1,0)]; G=np.stack([P+B*l*a+N_*h for a,h in K],1); v,f=kisi(np.vstack([G,G[:1]]) if tutup else G,True)
    if not tutup: k=len(K); m=len(G)*k-k; f=np.vstack([f]+[[[0,i+1,i],[m,m+i,m+i+1]] for i in range(1,k-1)])
    return v,f
def betul(v,f,rujuk=None):         # arah muka keluar
    m=trimesh.Trimesh(v,f,process=False); return (v,f if m.volume>0 else f[:,::-1])
def utuh():                        # badan + kepala rapat, dipotong di leher dengan sedikit tumpang tindih
    A=np.load('/home/claude/zirah/bengkel/horses/badan.npz'); B=np.load('/home/claude/zirah/bengkel/horses/kepala.npz'); va,fa,vb,fb=A['v'].astype(float),A['f'],B['v'].astype(float),B['f']; fa=fa[va[fa][:,:,2].min(1)<.535]; fb=fb[vb[fb][:,:,2].max(1)>.520]
    ia,ga=np.unique(fa,return_inverse=True); ib,gb=np.unique(fb,return_inverse=True); return np.vstack([va[ia],vb[ib]]),np.vstack([ga.reshape(-1,3),gb.reshape(-1,3)+len(ia)]).astype(np.int32),len(ia)
class Tubuh:
    def __init__(s,v,f): s.m=trimesh.Trimesh(v,f,process=False); s.k=Kulit(v,f)
    def irisan(s,o,n,batas=None):  # titik potong bidang -> koordinat 3D
        L=trimesh.intersections.mesh_plane(s.m,n,o).reshape(-1,3); return L if batas is None else L[batas(L)]
    def cincin(s,o,n,j,batas=None,jml=120):
        L=s.irisan(o,n,batas); n=u_(np.array(n,float)); a=u_(np.cross(n,[0,1,0] if abs(n[1])<.9 else [1,0,0])); b=np.cross(n,a); q=np.c_[(L-o)@a,(L-o)@b]; h=q[ConvexHull(q).vertices]; h=lur(h,jml*4,True)
        for _ in range(6): h=(np.roll(h,1,0)+2*h+np.roll(h,-1,0))/4
        h=lur(h,jml,True); c=h.mean(0); T=np.roll(h,-1,0)-np.roll(h,1,0); N2=u_(np.c_[T[:,1],-T[:,0]]); N2*=np.sign(((h-c)*N2).sum(1).mean()); h=h+N2*j; return o+h[:,:1]*a+h[:,1:]*b, N2[:,:1]*a+N2[:,1:]*b
def gesper(p,n,t,s=.030):          # gesper besi kecil
    n=u_(n);t=u_(t-n*(t@n));b=np.cross(n,t); a=np.linspace(0,2*np.pi,25)[:-1]; q=np.stack([p+n*.006+t*np.sign(np.cos(x))*abs(np.cos(x))**.5*s*.55+b*np.sign(np.sin(x))*abs(np.sin(x))**.5*s for x in a]); T=np.roll(q,-1,0)-np.roll(q,1,0); return tabung(q,.0026,True),tabung(np.array([p+n*.0065-t*s*.5,p+n*.0085+t*s*.62]),.0021)
def tabung(P,r,tutup=False,ns=8):
    P=np.asarray(P,float); n=len(P); r=np.broadcast_to(r,n); T=u_(np.roll(P,-1,0)-np.roll(P,1,0)) if tutup else u_(np.gradient(P,axis=0)); a=np.array([1.,0,0]) if abs(T[0][0])<.8 else np.array([0,1.,0]); U=[]
    for i in range(n): a=u_(a-T[i]*(a@T[i])); U.append(a)
    U=np.array(U); B=np.cross(T,U); w=np.linspace(0,2*np.pi,ns+1)[:-1]; G=P[:,None]+(U[:,None]*np.cos(w)[None,:,None]+B[:,None]*np.sin(w)[None,:,None])*r[:,None,None]
    if tutup: return betul(*kisi(np.vstack([G,G[:1]]),True))
    v,f=kisi(G,True); m=len(v); v=np.vstack([v,P[0],P[-1]]); i=np.arange(ns); f=np.vstack([f,np.c_[np.full(ns,m),np.roll(i,-1),i],np.c_[np.full(ns,m+1),m-ns+i,m-ns+np.roll(i,-1)]]); return betul(v,f)
Z0,Z1=.015,-.515                   # ujung depan dan belakang pelana
def penampang(tb):                 # permukaan badan kuda: y,x per z dan sudut -> peta (z,v) ; v = panjang busur dari garis punggung (meter)
    zz=np.linspace(.08,-.66,75); vv=np.linspace(0,.62,90); G=np.zeros((75,90,3)); Nn=np.zeros_like(G)
    for i,z in enumerate(zz):
        P,N_=tb.cincin(np.array([0,1.1,z]),[0,0,1],0.,lambda L:L[:,1]>.55,jml=600); i0=np.argmax(P[:,1]-np.abs(P[:,0])*.2); P=np.roll(P,-i0,0); N_=np.roll(N_,-i0,0)
        if P[20,0]<0: P=np.roll(P[::-1],1,0); N_=np.roll(N_[::-1],1,0)
        s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]
        for k in range(3): G[i,:,k]=np.interp(vv,s,P[:,k]); Nn[i,:,k]=np.interp(vv,s,N_[:,k])
    from scipy.ndimage import gaussian_filter1d as g1; G=g1(G,2,axis=0); G[:,0,0]=0; Nn=u_(g1(Nn,2,axis=0)); Nn[:,0,0]=0; return zz,vv,G,u_(Nn)
def permukaan(pp,z,v,j):           # titik pada badan + jarak j; v bertanda (kiri +)
    from scipy.ndimage import map_coordinates as mc
    zz,vv,G,Nn=pp; a=(zz[0]-np.asarray(z))/(zz[0]-zz[1]); b=np.abs(v)/vv[1]; c=np.broadcast_arrays(a,b); g=np.stack([mc(G[...,k],c,order=1) for k in range(3)],-1); n=u_(np.stack([mc(Nn[...,k],c,order=1) for k in range(3)],-1)); s=np.where(np.asarray(v)<0,-1,1)[...,None]*np.array([1,0,0])+np.array([0,1,1]); s=np.broadcast_to(s,g.shape); return (g+n*np.asarray(j)[...,None])*s, n*s
def lembar(F,U,V,t):               # lembaran tertutup setebal t
    a,na=F(U,V,0.); b,_=F(U,V,t); n,m=U.shape; va,fa=kisi(b); vb,fb=kisi(a); o=len(va); e=np.r_[np.arange(m),np.arange(1,n)*m+m-1,(n-1)*m+np.arange(m-1)[::-1],np.arange(1,n-1)[::-1]*m]; k=np.roll(e,-1); return betul(np.vstack([va,vb]),np.vstack([fa,fb[:,::-1]+o,np.c_[e,e+o,k+o],np.c_[e,k+o,k]]))
angkat=lambda z:np.interp(z,[-.515,-.44,-.30,-.18,-.08,.015],[.085,.066,.050,.050,.062,.080])   # tinggi dudukan di atas punggung
def dudukan(pp):
    def j(z,v): a=np.abs(v); w=np.exp(-(a/.115)**4); return .016+angkat(z)*w+.012*np.exp(-((a-.17)/.05)**2)
    return j
def buat_pelana(tb,pp):
    O={}; U,V=np.meshgrid(np.linspace(0,1,46),np.linspace(-1,1,81),indexing='ij')
    # alas kain wol tebal
    sudut=lambda a,m,k: 1-k*(1-np.sqrt(1-((a-m)/(1.0001-m)).clip(0,1)**2))
    def F(u,v,t): a=np.abs(v); return permukaan(pp,-.265+(.5-u)*.62*sudut(a,.80,.16),v*.405,.004+t)
    O['alas']=[lembar(F,U,V,.010)]
    jd=dudukan(pp)
    def F(u,v,t):                   # kulit penutup dudukan dan sayap di bawah paha
        a=np.abs(v); z=-.243+(.5-u)*.485*(1-.20*((a-.5).clip(0)/.5)**1.5)*sudut(a,.84,.18); return permukaan(pp,z,v*.445,jd(z,v*.445)+t)
    O['dudukan']=[lembar(F,U,V,.005)]
    return O,jd
def busur(pp,jd,z0,maju,tinggi,lengkung,t=.017,lebar=.150,bawah=.030,n=71,m=21,rebah=0.):
    """papan depan/belakang: tepi luar busur setengah lingkaran (lebar = setengah lebar), kakinya berhenti di atas paha; lengkung = melingkari penunggang"""
    P0,N0=permukaan(pp,np.array([z0]),np.array([0.]),np.array([0.])); y0=P0[0,1]+jd(np.array([z0]),np.array([0.]))[0]     # muka dudukan di garis tengah
    a=np.linspace(-1,1,n); s=np.linspace(0,1,m); A,S_=np.meshgrid(a,s,indexing='ij'); th=A*np.radians(96)
    lx=np.sin(th)*lebar; ly=y0-bawah+np.cos(th)*0+np.where(np.cos(th)>0,np.cos(th)*(tinggi+bawah),np.cos(th)*.05)
    v=np.clip(np.abs(lx)*1.02,0,.30)*np.sign(A); D_,_=permukaan(pp,np.full_like(v,z0),v,jd(np.full_like(v,z0),v)-.006)      # tepi dalam menempel dudukan
    dx,dy=D_[...,0],np.minimum(D_[...,1],ly); X=dx*(1-S_)+lx*S_; Y=dy*(1-S_)+ly*S_; tg=np.clip((Y-y0+.02)/tinggi,0,1.2)
    Zz=z0+maju*(Y-y0).clip(-.05)+np.sign(maju)*.028*tg**3+lengkung*(X/.15)**2; G=np.stack([X,Y,Zz],-1)
    d=np.zeros_like(G); d[...,2]=1.; k=t*(1-.30*S_)[...,None]; a_,b_=G-d*k/2,G+d*k/2; va,fa=kisi(b_);vb,fb=kisi(a_);o=len(va);n_,m_=A.shape;e=np.r_[np.arange(m_),np.arange(1,n_)*m_+m_-1,(n_-1)*m_+np.arange(m_-1)[::-1],np.arange(1,n_-1)[::-1]*m_];q=np.roll(e,-1); w=betul(np.vstack([va,vb]),np.vstack([fa,fb[:,::-1]+o,np.c_[e,e+o,q+o],np.c_[e,q+o,q]]))
    return w,tabung((a_[:,-1]+b_[:,-1])/2,.0095,ns=8)
def semua(vb,fb,kepala=lambda P:P,dada=None,ujung_kendali=None,tapak=None):
    """vb,fb: badan pada pose; dada: fungsi titik diam->pose; tapak: {sisi:(pusat telapak 3D, arah kaki 3D)}"""
    v0,f0,_=utuh(); t0=Tubuh(v0,f0); tb=Tubuh(vb,fb); pp=penampang(t0); O,jd=buat_pelana(t0,pp)
    O['busur']=[*busur(pp,jd,.004,.14,.150,.0,lebar=.128),*busur(pp,jd,-.474,-.13,.200,.050,lebar=.172)]
    O['perut']=[];O['besi']=[]
    for z in (-.075,-.315):
        P,N_=t0.cincin(np.array([0,1.1,z]),[0,0,1],.007,lambda L:L[:,1]>.55,jml=200); m=P[:,1]<1.24; i=np.nonzero(m)[0]; r=np.nonzero(~m)[0]; k=np.nonzero(m&~np.roll(m,1))[0][0]; idx=[(k+j)%len(P) for j in range(len(i))]; Q,Nq=P[idx],N_[idx]; lap=(np.clip((Q[:,1]-1.02)/.05,0,1)*.016)[:,None]; O['perut'].append(betul(*pita(Q+Nq*lap*0,Nq,.046,.0045)))
        for sd in (1,-1): q=np.argmin(np.abs(Q[:,1]-.985)+10*(Q[:,0]*sd<0)); g=gesper(Q[q]+Nq[q]*.004,Nq[q],np.array([0,1.,0]),.029); O['besi']+=list(g)
    # tali dada: dari pinggir pelana depan, memutar di atas ujung bahu
    a=np.array([0,1.175,-.03]); b=np.array([0,1.035,.44]); n=u_(np.cross(b-a,[1,0,0])); P,N_=tb.cincin(a,n,.004,lambda L:(L[:,2]>-.12)&(np.abs(L[:,0])<.34),jml=260); m=(P[:,2]>-.045); i=np.nonzero(m)[0]; r=np.nonzero(~m)[0]; k=np.nonzero(m&~np.roll(m,1))[0][0]
    idx=[(k+j)%len(P) for j in range(len(i))]; O['dada']=[betul(*pita(P[idx],N_[idx],.042,.0045))]
    # tali sanggurdi dan sanggurdi
    O['tali_kaki']=[];O['sanggurdi']=[]
    for nm,sd in (('ki',1),('ka',-1)):
        if tapak and nm in tapak: c,ar=[np.asarray(x,float) for x in tapak[nm]]
        else: c,ar=np.array([.335*sd,.80,-.12]),np.array([0,0,1.])
        ar=u_(ar); sm=u_(np.cross([0,1,0],ar)); up=np.cross(ar,sm); hs=.156                                        # rangka segitiga membulat
        w=.068; K=[(-w,0),(-w-.003,.04),(-w*.86,.092),(-w*.40,.140),(0,hs),(w*.40,.140),(w*.86,.092),(w+.003,.04),(w,0)]; q=mulus(np.array([c+sm*a_+up*b_ for a_,b_ in K]),44); O['sanggurdi'].append(tabung(q,.0052)); v=np.linspace(-w,w,12)
        L=np.array([c+sm*x for x in v]); O['sanggurdi'].append(betul(*pita(L-up*.004,np.tile(up,(12,1)),.036,.008)))
        top=c+up*(hs+.004); O['sanggurdi'].append(tabung(np.array([top-sm*.022,top+sm*.022]),.005)); sd_=permukaan(pp,np.array([-.115]),np.array([sd*.12]),np.array([.040]))[0][0]
        jl=[sd_]; 
        for vv_ in (.18,.25,.32,.38,.43): jl.append(permukaan(pp,np.array([-.115]),np.array([sd*vv_]),np.array([.026+.012*np.exp(-((vv_-.17)/.05)**2)+.004]))[0][0])
        e=jl[-1]; jl=[p+ (np.array([0,0,(c[2]+.115)*max(0,(sd_[1]-p[1])/(sd_[1]-top[1]))])) for p in jl]; e=jl[-1]; jl=[p for p in jl if p[1]>top[1]+.06]+[top]; q=mulus(np.array(jl),40); nn=np.tile(np.array([sd*1.,.05,0]),(40,1)); nn[:8]+=np.linspace(1,0,8)[:,None]*np.array([0,1.2,0]); O['tali_kaki'].append(betul(*pita(q,nn,.030,.005)))
    # kekang: dibuat pada kepala diam lalu ikut kepala
    kk=t0.k; hP=lambda L,sd,x:np.array([[x*sd,float(hy(b_)),float(hz(a_))] for a_,b_ in L])
    def tempel(P,j=.002):
        d,i=kk.t.query(P,k=8); w=1/(d+2e-3)[...,None]; w/=w.sum(1,keepdims=True); n=u_((kk.n[i]*w).sum(1)); q=(kk.v[i]*w).sum(1); return q+n*j,n
    def tali(P,l,n=60,j=.0018,tt=.0032):
        q=mulus(np.asarray(P),n); q,N_=tempel(q,j)
        for _ in range(3): q[1:-1]=(q[:-2]+2*q[1:-1]+q[2:])/4; N_[1:-1]=(N_[:-2]+2*N_[1:-1]+N_[2:])/4
        N_=u_(N_); q2,_=kk.dorong(q,j); r=kepala(q2); N2=u_(kepala(q2+N_*.01)-r); r,_=tb.k.dorong(r,j); return betul(*pita(r,N2,l,tt))
    K=O['kekang']=[]; ks=lambda L,x:hP(L,1,x); kn=lambda L,x:hP(L,-1,x)
    pipi=[(588,533),(556,486),(516,430),(474,372),(440,312),(420,262),(412,236)]; P=np.vstack([ks(pipi,.10),[[0,float(hy(200)),float(hz(396))]],kn(pipi,.10)[::-1]]); K.append(tali(P,.020,120))
    dahi=[(424,262),(447,240)]; P=np.vstack([ks(dahi,.09),[[0,float(hy(232)),float(hz(474))]],kn(dahi,.09)[::-1]]); K.append(tali(P,.018,60,.004))
    lh=[(408,236),(392,285),(380,345),(376,400),(384,446),(402,474)]; P=np.vstack([[[0,float(hy(490)),float(hz(428))]],ks(lh[::-1],.095)]); P2=P*[-1,1,1]; K+= [tali(P,.013,60),tali(P2,.013,60)]
    B=[]; ujung={}
    for nm,sd in (('ki',1),('ka',-1)):   # besi kekang bertangkai melengkung
        m=kk.dorong(np.array([[.05*sd,float(hy(545)),float(hz(603))]]),.007)[0][0]; m[0]=sd*max(abs(m[0]),.047); q=mulus(np.array([m+[0,.050,-.020],m,m+[0,-.045,-.004],m+[.004*sd,-.090,-.022],m+[.008*sd,-.125,-.018]]),26); B.append(tabung(q,.0046)); r=.013; a_=np.linspace(0,2*np.pi,19)[:-1]
        for c in (q[0]+[0,.012,0],q[-1]+[0,-.012,0]): B.append(tabung(np.array([c+[0,np.cos(x)*r,np.sin(x)*r] for x in a_]),.0027,True))
        ujung[nm]=q[-1]+np.array([0,-.022,0]); B.append(tabung(np.array([m+[.004*sd,0,0],m*[0,1,1]+[0,-.002,.0]]),.0055))
    rt=mulus(np.array([[.048,float(hy(545))-.02,float(hz(603))-.012],[.030,float(hy(588)),float(hz(585))],[0,float(hy(592)),float(hz(580))],[-.030,float(hy(588)),float(hz(585))],[-.048,float(hy(545))-.02,float(hz(603))-.012]]),40); rt,_=kk.dorong(rt,.004); B.append(tabung(rt,.0032)); O['besi_kekang']=[(kepala(v),f) for v,f in B]
    uj={k:kepala(p[None])[0] for k,p in ujung.items()}; O['kendali']=[]; tg=np.asarray(ujung_kendali if ujung_kendali is not None else [0,1.56,.055],float)
    for nm,sd in (('ki',1),('ka',-1)):
        a_=uj[nm]
        if ujung_kendali is None: b_=tg+np.array([sd*.012,0,0]); t=np.linspace(0,1,9)[:,None]; q=a_+(b_-a_)*t; q[:,1]-=.085*np.sin(np.pi*t[:,0]); q[:,0]+=sd*.075*np.sin(np.pi*t[:,0]**.8); q=mulus(q,70)
        else: w1=np.array([sd*.105,1.43,.42]); w2=np.array([sd*.030-.02,1.665,.17]); q=mulus(np.array([a_,a_*.5+w1*.5+[sd*.045,-.03,0],w1,w2,tg*.6+w2*.4+[-.02,.01,0],tg+[-.01,sd*.006,0]]),70)
        q,_=tb.k.dorong(q,.010)
        for _ in range(6): q[1:-1]=(q[:-2]+2*q[1:-1]+q[2:])/4
        nn=np.tile([sd*1.,.2,0],(70,1)); O['kendali'].append(betul(*pita(q,nn,.015,.003)))
    for k,j in (('alas',.0015),('perut',.0015),('dada',.0015),('kekang',.0012)): O[k]=[(tb.k.dorong(v,j)[0],f) for v,f in O[k]]
    return O,(t0,pp,jd)
WRN=dict(alas=(196,205,215),dudukan=(52,80,122),busur=(38,60,96),perut=(60,92,138),dada=(48,76,118),besi=(165,165,165),tali_kaki=(56,86,130),sanggurdi=(140,142,145),kekang=(42,66,104),besi_kekang=(165,167,170),kendali=(46,72,112))
if __name__=='__main__':
    from pose import *; from view import *; A=np.load('/home/claude/zirah/bengkel/horses/badan.npz'); v,f=A['v'].astype(float),A['f']; W=bobot_halus(v,f); G=[]
    for nm,c in (('diam',DIAM),('serbu',serbu())):
        R=Rangka(c); p=rapikan(R(v,W),f,W) if nm=='serbu' else v; L=[(p,f,(70,95,140))]
        for k,(z,x,d) in dict(DK=(float(pz(624.5)),.122,1),DN=(float(pz(624.5)),.122,1),BK=(float(pz(817)),.12,0),BN=(float(pz(817)),.12,0)).items():
            a,b=kuku(z,x,1 if k[1]=='K' else -1,d); L+=[(R.kaku(a[0],k+'4'),a[1],(60,65,70)),(R.kaku(b[0],k+'4'),b[1],(170,170,175))]
        for s in (1,-1): t=telinga(s); L+=[(R.kaku(t[0],'kepala'),t[1],(75,95,135)),((lambda e:(R.kaku(e[0],'kepala'),e[1],(20,20,25)))(bola((s*.0655,float(hy(309)),float(hz(503))),.0212)))]
        O,_=semua(p,f,lambda P:R.kaku(P,'kepala')); L+=[(a,b,WRN[k]) for k,x in O.items() for a,b in x]; h=rambut(Kulit(p,f),lambda q:R(q),angin=.55 if nm=='serbu' else 0); L.append((h[0],h[1],np.outer(h[2],(45,45,50))))
        G+=[lukis2(L,np.pi/2),lukis2(L,.7),lukis2(L,-1.0,.25),lukis2(L,.9,c=(0,1.65,.8),t=.75),lukis2(L,2.3,.3,c=(0,1.4,-.25),t=1.1),lukis2(L,np.pi/2,c=(0,1.3,-.2),t=1.1)]
    jejer(G,3,'/tmp/k.png')
