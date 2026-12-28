# pedang tipe XIV, sarung, perisai heater; ruang lokal masing-masing
import numpy as np, trimesh, cv2
def gab(L):
    A=[];B=[];C=[];o=0
    for a,n,f in L: A.append(a);B.append(n);C.append(f+o);o+=len(a)
    return np.concatenate(A),np.concatenate(B),np.concatenate(C)
def nor(a,f):
    fn=np.cross(a[f[:,1]]-a[f[:,0]],a[f[:,2]]-a[f[:,0]]); n=np.zeros_like(a)
    for k in range(3): np.add.at(n,f[:,k],fn)
    return n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-12)
def kisi(S,tutup=False,balik=False):   # S [i,j,3] -> jala; j tertutup bila tutup
    ni,nj=S.shape[:2]; i,j=np.mgrid[0:ni-1,0:nj if tutup else nj-1]; a=i*nj+j; b=(i+1)*nj+j; c=i*nj+(j+1)%nj; d=(i+1)*nj+(j+1)%nj
    f=np.concatenate([np.stack([a,b,c],-1).reshape(-1,3),np.stack([b,d,c],-1).reshape(-1,3)]); v=S.reshape(-1,3).astype(float); f=f[:,::-1] if balik else f; return v,nor(v,f),f
def luarkan(m,c=None):
    a,n,f=m; c=a.mean(0) if c is None else c
    return m if (n*(a-c)).sum()>0 else (a,-n,f[:,::-1])
def tabung(L,rx,rz,y,nj=20,pang=2.):   # penampang superelips sepanjang y, dengan tutup ujung
    t=np.arange(nj)*2*np.pi/nj; c,s=np.cos(t),np.sin(t); c=np.sign(c)*abs(c)**(2/pang); s=np.sign(s)*abs(s)**(2/pang); rx,rz,y,L=[np.broadcast_to(np.asarray(q,float),np.shape(y)) for q in(rx,rz,y,L)]
    S=np.stack([rx[:,None]*c,np.repeat(y[:,None],nj,1)+L[:,None]*0,rz[:,None]*s],-1); m=luarkan(kisi(S,True)); out=[m]
    for e,sg in((0,-1),(-1,1)):
        if rx[e]<1e-4: continue
        a=np.vstack([S[e],[[0,y[e],0]]]); k=np.arange(nj); f=np.stack([k,(k+1)%nj,np.full(nj,nj)],1); n=np.tile([0,sg,0.],(nj+1,1)); fn=np.cross(a[f[0,1]]-a[f[0,0]],a[f[0,2]]-a[f[0,0]]); out.append((a,n,f if fn[1]*sg>0 else f[:,::-1]))
    return gab(out)
GP=.054                       # setengah panjang gagang
YB=GP+.011; LB=.735           # pangkal bilah, panjang bilah 73,5 cm
def lebar(y): t=np.clip((y-YB)/LB,0,1); return .0275*(1-.42*t)*np.where(t>.80,np.sqrt(np.clip((1-t)/.20,0,1))*.55+.45*np.clip((1-t)/.20,0,1),1)
def pedang():
    y=np.concatenate([np.linspace(YB-.006,YB+LB*.8,34),YB+LB*(1-.2*np.linspace(1,0,16)[1:]**1.3)]); q=np.sign(np.linspace(-1,1,21))*abs(np.linspace(-1,1,21))**.9; w=np.maximum(lebar(y),.0003)
    t=np.clip((y-YB)/LB,0,1); tb=.0028*(1-.45*t); prof=(1-abs(q)**2.4); ful=np.exp(-(q/.30)**4)*.42; z=tb[:,None]*(prof[None]-ful[None]*np.clip((.60-t)/.10,0,1)[:,None])*np.clip(w/.008,0,1)[:,None]
    S=np.stack([w[:,None]*q[None],np.repeat(y[:,None],len(q),1),z],-1); A=kisi(S); A=A if A[1][:,2].sum()>0 else (A[0],-A[1],A[2][:,::-1]); Bk=(A[0]*[1,1,-1],A[1]*[1,1,-1],A[2][:,::-1]); bilah=gab([A,Bk])
    # palang melengkung ke arah bilah
    x=np.linspace(-.098,.098,33); k=abs(x)/.098; ph=np.arange(14)*2*np.pi/14; hy=.0052+.0030*k**2; hz=.0062-.0014*k; yc=GP+.0060+.013*k**2.2; sq=lambda c:np.sign(c)*abs(c)**.62
    S=np.stack([np.repeat(x[:,None],14,1),yc[:,None]+hy[:,None]*sq(np.cos(ph)),hz[:,None]*sq(np.sin(ph))],-1); pal=[luarkan(kisi(S,True))]
    for e in(0,-1): a=np.vstack([S[e],S[e].mean(0)]); i=np.arange(14); f=np.stack([i,(i+1)%14,np.full(14,14)],1); sg=np.sign(x[e]); fn=np.cross(a[f[0,1]]-a[f[0,0]],a[f[0,2]]-a[f[0,0]]); pal.append((a,np.tile([sg,0,0.],(15,1)),f if fn[0]*sg>0 else f[:,::-1]))
    # hulu roda tipe J: cakram dengan tengah menonjol
    r=np.array([0,.0125,.0145,.0165,.0245,.0268,.0268,.0245,.0165,.0145,.0125,0]); zz=np.array([.0128,.0128,.0112,.0080,.0066,.0044,-.0044,-.0066,-.0080,-.0112,-.0128,-.0128]); a=np.arange(40)*2*np.pi/40; yp=-GP-.0235
    pr=[];
    for i in range(len(r)-1):
        S=np.stack([r[i:i+2,None]*np.cos(a),yp+r[i:i+2,None]*np.sin(a),np.repeat(zz[i:i+2,None],40,1)],-1); pr.append(luarkan(kisi(S,True),np.array([0,yp,0])))
    logam=gab(pal+pr+[tabung(0,[.0045,.0040],[.0045,.0040],np.array([yp-.0262,yp-.0300]),14)])
    y=np.linspace(-GP,GP,90); lil=.00055*abs(np.sin((y+GP)*np.pi/.0062)); rx=.0150-.0022*((y+GP)/(2*GP)-.45)**2*4+lil; gag=tabung(0,rx,rx*.80,y,22)
    return bilah,logam,gag
LIL=(.034,.122)   # letak dua lilitan sabuk dari mulut sarung
def sarung():
    y=np.linspace(YB+.004,YB+LB+.022,44); w=np.maximum(lebar(np.minimum(y,YB+LB*.93)),.010)+.0042; w=np.where(y>YB+LB*.90,w*np.clip((y[-1]-y)/.075,.16,1)**.5,w); tz=.0080-.0025*(y-y[0])/(y[-1]-y[0])
    kulit=tabung(0,w,tz,y,26,2.3); f=lambda yy:np.interp(yy,y,w); g=lambda yy:np.interp(yy,y,tz)
    ym=np.array([y[0]-.002,y[0]+.001,y[0]+.013,y[0]+.015]); mul=tabung(0,f(ym)+[.0012,.0022,.0022,.0010],g(ym)+[.0012,.0022,.0022,.0010],ym,26,2.3)
    yu=np.linspace(y[-1]-.085,y[-1]+.003,14); uj=tabung(0,np.append(f(yu[:-1])+.0018,.004),np.append(g(yu[:-1])+.0018,.004),yu,26,2.3)
    lil=[]
    for y0 in LIL: yl=y[0]+y0+np.array([-.0140,-.0135,.0135,.0140]); b=np.array([.0004,.0024,.0024,.0004]); lil.append(tabung(0,f(yl)+b,g(yl)+b,yl,26,2.3))
    q=np.linspace(0,1,14); a_,b_=y[0]+LIL[0]+.010,y[0]+LIL[1]-.010; yy=a_+(b_-a_)*q
    for sg in(1,-1): xx=(.62-1.24*q)*.030*sg; lil.append(pita(np.stack([xx,yy,(g(yy)*(1-abs(xx/f(yy))**2.3)**(1/2.3)+.0016)],1),[1,0,0],.0026,.0050))
    return kulit,gab([mul,uj]),gab(lil)
H_,W_,YT,RC=.72,.29,.235,.60
def lebP(y): s_=np.clip((YT-y)/H_,0,1); return W_*(1-np.clip((s_-.20)/.80,0,1)**2.05)
def lengP(x): return -(RC-np.sqrt(np.maximum(RC**2-x**2,0)))
def pita(p,lb,tb=.0032,h=.0135):   # pita berpenampang persegi menyusuri p
    t=np.gradient(p,axis=0); t/=np.linalg.norm(t,axis=1,keepdims=True); lbv=np.broadcast_to(np.array(lb,float),p.shape); lbv=lbv-t*(lbv*t).sum(1,keepdims=True); lbv/=np.linalg.norm(lbv,axis=1,keepdims=True); n=np.cross(t,lbv)
    S=np.stack([p+lbv*h+n*tb/2,p-lbv*h+n*tb/2,p-lbv*h-n*tb/2,p+lbv*h-n*tb/2],1); o=[]
    for i in range(4): m=kisi(S[:,[i,(i+1)%4]]); d_=(S[:,i]+S[:,(i+1)%4])/2-p; o.append(m if (m[1].reshape(-1,2,3)*d_[:,None]).sum()>0 else (m[0],-m[1],m[2][:,::-1]))
    return gab(o)
TG=.080
def perisai():
    vj=YT-H_*np.concatenate([np.linspace(0,.9,40),.9+.1*np.linspace(0,1,14)[1:]**.7]); q=np.linspace(-1,1,45); w=np.maximum(lebP(vj),.0006); X=w[:,None]*q; Y=np.repeat(vj[:,None],45,1)
    muka=kisi(np.stack([X,Y,lengP(X)],-1)); muka=muka if muka[1][:,2].sum()>0 else (muka[0],-muka[1],muka[2][:,::-1]); uv=np.stack([X/(2*W_)+.5,(YT-Y)/H_],-1).reshape(-1,2)
    bel=kisi(np.stack([X,Y,lengP(X)-.011],-1)); bel=bel if bel[1][:,2].sum()<0 else (bel[0],-bel[1],bel[2][:,::-1])
    # tepi berlapis kulit mentah
    L=np.concatenate([np.stack([X[0],Y[0]],1),np.stack([X[1:,-1],Y[1:,-1]],1),np.stack([X[1:-1,0],Y[1:-1,0]],1)[::-1]]); c=np.array([0,0.]); ph=np.arange(8)*2*np.pi/8
    tn=np.roll(L,-1,0)-np.roll(L,1,0); tn/=np.linalg.norm(tn,axis=1,keepdims=True); no=np.stack([-tn[:,1],tn[:,0]],1); no*=np.sign((no*(L-c)).sum(1))[:,None]
    S=np.stack([L[:,None,0]+no[:,None,0]*.0035*np.cos(ph),L[:,None,1]+no[:,None,1]*.0035*np.cos(ph),lengP(L[:,0])[:,None]-.0055+.0082*np.sin(ph)],-1); S=np.concatenate([S,S[:1]]); tepi=kisi(S,True); 
    if (tepi[1].reshape(S.shape)[...,:2]*no[np.r_[0:len(L),0]][:,None]*np.cos(ph)[None,:,None]).sum()<0: tepi=(tepi[0],-tepi[1],tepi[2][:,::-1])
    # tali pegangan (enarmes): lengkung tegak di sekitar lengan bawah, dan tali leher (guige)
    tali=lambda p,lb,tb=.0032: pita(p,lb,tb)
    a=np.linspace(0,np.pi,26); L_=[]
    for x,ry,dz in((.045,.080,.172),(-.165,.062,TG)):   # lengan bawah, genggaman
        L_.append(tali(np.stack([np.full(26,x),ry*np.cos(a)*(1+.15*np.sin(a)),lengP(x)-.012-dz*np.sin(a)**.8],1),[1,0,0]))
    s_=np.linspace(-1,1,40); L_.append(tali(np.stack([.20*s_,.165-.085*(1-s_**2),lengP(.20*s_)-.013-.010*(1-s_**4)],1),[0,1,0]))
    pk=[]
    for x,y in((.045,.083),(.045,-.083),(-.165,.064),(-.165,-.064),(-.2,.165),(.2,.165)):
        sp=trimesh.creation.icosphere(subdivisions=2,radius=.0055)
        for z,sg in((lengP(x)+.0002,1),(lengP(x)-.0165,-1)): q_=np.array(sp.vertices)*[1,1,.45]; pk.append((q_+[x,y,z],np.array(sp.vertex_normals),np.array(sp.faces)))
    return muka,uv,bel,tepi,gab(L_),gab(pk)
def lukis(f='page/tekstur/perisai.jpg'):   # lambang rekaan: biru dengan chevron emas
    W,H=900,1117; rng=np.random.default_rng(2); im=np.zeros((H,W,3),np.uint8); im[:]=(112,54,30); em=(70,170,222)
    p=np.array([[-20,820],[450,400],[920,820],[920,600],[450,180],[-20,600]],np.int32); cv2.fillPoly(im,[p],em,cv2.LINE_AA); cv2.polylines(im,[p],True,(28,24,22),7,cv2.LINE_AA)
    def d(s,a=1): x=cv2.GaussianBlur(rng.standard_normal((H,W)).astype(np.float32),(0,0),s); return x/x.std()*a
    k=1+d(60,.045)+d(6,.02)+d(1.2,.018); x=im.astype(np.float32)*k[...,None]
    g=np.zeros((H,W),np.uint8)
    for _ in range(34): a=rng.uniform(0,W),rng.uniform(0,H*.8); an=rng.normal(.9,.5); l=rng.uniform(20,130); cv2.line(g,(int(a[0]),int(a[1])),(int(a[0]+l*np.cos(an)),int(a[1]+l*np.sin(an))),int(rng.uniform(70,190)),1,cv2.LINE_AA)
    m=(g/255.)[...,None]; x=x*(1-m)+np.array([150,180,196])*m; cv2.imwrite(f,np.clip(x,0,255).astype(np.uint8),[1,92])
