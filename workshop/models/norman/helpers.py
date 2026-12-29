"""alat paket norman (salinan helpers.py paket panah)"""
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel'); from modelkit import *
import modelkit as bengkel
SIM='/home/claude/zirah/bengkel/norman/'
J={n:[float(q) for q in p] for n,p in J.items()}; fdir=[float(q) for q in fdir]; yF,yH,yK,yA,yW,yC=map(float,(yF,yH,yK,yA,yW,yC)); eyL=[float(q) for q in eyL]; import gc
def medan(): 
    f='/tmp/medan_pn.npy'; N_=('d0','dA','dT','eA','no','ang'); lo=(-.47,yF-.04,-.40); g=Grid(lo,(.47,.16,.40),.004); m=Medan(); m.g=g; m.X,m.Y,m.Z=g.X,g.Y,g.Z
    if os.path.exists(f):
        A=np.load(f,mmap_mode='r'); [setattr(m,n,A[i]) for i,n in enumerate(N_)]; return m
    m=medan_badan(.004); np.save(f,np.stack([getattr(m,n).astype(np.float32) for n in N_])); return m
def ambil(A,g,p): return N.map_coordinates(A,((np.asarray(p,float)-g.lo)/g.h).T,order=1,mode='nearest')
def grad_(F,g,p): G=np.stack([ambil(F,g,p+d)-ambil(F,g,p-d) for d in np.eye(3)*g.h],1); return G/(np.linalg.norm(G,axis=1)[:,None]+1e-9)
def pisah(nm,F,gap,own,g,it=3,maks=.006):      # dorong lapisan luar sampai berjarak minimum dari lapisan di bawahnya (F: medan lapisan dalam)
    m=list(lapis[nm]); V=m[0].copy(); T=m[2]; V0=V.copy(); luar=ambil(own,g,V)>-.0035
    for _ in range(it):
        def kur(p): b=np.clip(gap-ambil(F,g,p),0,maks); return grad_(F,g,p)*b[:,None],b
        D_,b=kur(V); D_[~luar]=0; c=V[T].mean(1); Dc,bc=kur(c)
        for j in range(3): k=(bc>b[T[:,j]])&luar[T].all(1); o=np.argsort(bc[k]); D_[T[k,j][o]]=Dc[k][o]
        V+=D_
    print('  pisah',nm,'maks mm',round(np.linalg.norm(V-V0,axis=1).max()*1000,1),'titik',int((np.linalg.norm(V-V0,axis=1)>1e-4).sum())); m[0]=V; lapis[nm]=tuple(m)
def tekan(nm,F,gap,pilih,g,it=8):                # tarik lapisan dalam ke dalam lapisan luar F pada titik yang dipilih
    m=list(lapis[nm]); V=m[0].copy(); n=0; k=pilih(V)
    for _ in range(it): b=np.where(k,np.clip(ambil(F,g,V)+gap,0,.006),0); n=max(n,int((b>0).sum())); V-=grad_(F,g,V)*b[:,None]
    print('  tekan',nm,n); m[0]=V; lapis[nm]=tuple(m)
def jatuh(g,f,y0): i=int((y0-g.lo[1])/g.h)+1; f[:,:i]=np.minimum.accumulate(f[:,:i][:,::-1],axis=1)[:,::-1]; return f
rok=lambda Y,y1:ss((yW-Y)/(yW-y1))
def slit(X,Y,y0,lb,a=.004): return np.where(Y<y0,(a+lb*(y0-Y))-np.abs(X),-1.)
bump=lambda y,a,b,h1=.05,h2=.05:ss((y-a)/h1)*ss((b-y)/h2)
def kel(m,off): X,Y,Z=m.X,m.Y,m.Z; return np.maximum(*[(sg*X-J['hand'][0])*fdir[0]+(Y-J['hand'][1])*fdir[1]+(Z-J['hand'][2])*fdir[2]-off for sg in(1,-1)])
SH,EL_,HA=[np.array(J[n]) for n in('shoulder','elbow','hand')]; L1_,L2_=np.linalg.norm(EL_-SH),np.linalg.norm(HA-EL_); F1,F2=(EL_-SH)/L1_,(HA-EL_)/L2_
def lengan_koor(m):           # s: jarak menyusuri lengan dari sendi bahu (m), a: sudut keliling lengan
    X,Y,Z=np.abs(m.X),m.Y,m.Z; SH,EL_,F1,F2=[[float(q) for q in a] for a in(globals()['SH'],globals()['EL_'],globals()['F1'],globals()['F2'])]; L1_=float(globals()['L1_']); s1=(X-SH[0])*F1[0]+(Y-SH[1])*F1[1]+(Z-SH[2])*F1[2]; s2=(X-EL_[0])*F2[0]+(Y-EL_[1])*F2[1]+(Z-EL_[2])*F2[2]; at_=s1<L1_
    def sud(C,F):
        F=np.array(F); q=u_(np.array([0,0,1.])-F*F[2]); o=np.cross(q,F); q=[float(x) for x in q]; o=[float(x) for x in o]; return np.arctan2((X-C[0])*q[0]+(Y-C[1])*q[1]+(Z-C[2])*q[2],(X-C[0])*o[0]+(Y-C[1])*o[1]+(Z-C[2])*o[2])
    return np.where(at_,s1,L1_+np.maximum(s2,0)).astype(np.float32),np.where(at_,sud(SH,F1),sud(EL_,F2)).astype(np.float32)
def kisi_kepala(lo=(-.33,-.53,-.24),hi=(.33,None,.26),h=.003):
    hi=(hi[0],top+.13,hi[2]) if hi[1] is None else hi; g2=Grid(lo,hi,h); e0=bertanda(g2,body)
    for sg in(1,-1): e0=np.minimum(e0,np.sqrt((g2.X-sg*eyL[0])**2+(g2.Y-eyL[1])**2+(g2.Z-eyL[2])**2).astype(np.float32)-.0150)
    r=np.random.default_rng(3); n2=g2.S(r.standard_normal(g2.n).astype(np.float32),.022); return g2,e0,n2/n2.std()
def potong(m,k):              # segitiga terpilih menjadi jala sendiri
    f=np.asarray(m[2])[k]; ui,f2=np.unique(f,return_inverse=True); return (m[0][ui],m[1][ui],f2.reshape(-1,3))+tuple(None if q is None else q[ui] for q in m[3:])
def simpan_lapis(f): np.save(f,np.array(dict(lapis),dtype=object),allow_pickle=True)
def muat_lapis(f): return np.load(f,allow_pickle=True).item()
def ujung_sepatu(m,f,maju_=.022,naik=.0):   # moncong sepatu meruncing sedikit di depan jari kaki
    a=np.array([.203,yF+.030,.070]); b=np.array([.186,yF+.016+naik,.160+maju_]); ab=[float(q) for q in b-a]; X=np.abs(m.X)-float(a[0]); Y=(m.Y-float(a[1])); Z=m.Z-float(a[2]); t=np.clip((X*ab[0]+Y*ab[1]+Z*ab[2])/float(sum(q*q for q in ab)),0,1)
    r=.0400-.0290*t**1.5; d=np.sqrt((X-t*ab[0])**2+((Y-t*ab[1])*1.35)**2+(Z-t*ab[2])**2)-r; d=np.where(m.Y<yF+.12,d,.2); k=.020; h=np.clip(.5+.5*(f-d)/k,0,1); return (f*(1-h)+d*h-k*h*(1-h)).astype(np.float32)
# ---------------- menempelkan benda kaku pada kain ----------------
def jari2(B,th,y,pusat=(0,-.01),r0=.40,ambang=.002):  # jari-jari luar permukaan pada arah th dan tinggi y (dicari dari luar)
    r=np.arange(r0,.06,-.001); th,y=np.broadcast_arrays(np.asarray(th,float),np.asarray(y,float)); P_=np.stack([pusat[0]+r[:,None]*np.sin(th.ravel()),np.broadcast_to(y.ravel(),(len(r),th.size)),pusat[1]+r[:,None]*np.cos(th.ravel())],-1); f=B.at(P_)<ambang; i=np.argmax(f,0); return np.where(f.any(0),r[i],.06).reshape(th.shape)
def lilit(B,yf,lebar_,teb=.0035,jeda=.0008,n=160,th=None,hal=1.6,pusat=(0,-.01),puncak=5,tutup=True,r0=.27):
    """sabuk pipih yang melilit badan pada tinggi yf(th). Hasil (jala, jalur tengah, arah luar)"""
    th=np.linspace(0,2*np.pi,n,endpoint=False) if th is None else th; y=np.array([yf(t) for t in th]); mode='wrap' if tutup else 'nearest'; R=[]
    for dy in np.linspace(-.42,.42,5)*lebar_: r=jari2(B,th,y+dy,pusat,r0); r=N.maximum_filter1d(r,puncak,mode=mode); R.append(np.maximum(N.gaussian_filter1d(r,hal,mode=mode),r-.0006))
    R=np.array(R); a=np.polyfit(np.linspace(-.42,.42,5)*lebar_,R,1); mi=N.gaussian_filter1d(np.clip(a[0],-.8,.8),2,mode=mode); c=(R-np.linspace(-.42,.42,5)[:,None]*lebar_*mi).max(0); c=N.gaussian_filter1d(c,1.,mode=mode)+jeda+teb/2
    d=np.stack([np.sin(th),0*th,np.cos(th)],1); p=d*c[:,None]+np.stack([0*y+pusat[0],y,0*y+pusat[1]],1); lb=np.stack([mi*d[:,0],1+0*y,mi*d[:,2]],1)
    q=np.concatenate([p,p[:1]]) if tutup else p; l=np.concatenate([lb,lb[:1]]) if tutup else lb; return pita_(q,l,teb,lebar_/2,tutup),p,d
def pita_(p,lb,teb,h,tutup=False):   # seperti Sj.pita, tetapi mulus di sambungan bila melingkar
    p=np.asarray(p,float); t=np.gradient(p,axis=0)
    if tutup: t[0]=t[-1]=p[1]-p[-2]
    t=u_(t); l=np.broadcast_to(np.asarray(lb,float),p.shape); l=u_(l-t*(l*t).sum(1,keepdims=True)); n=np.cross(t,l); h=np.broadcast_to(np.asarray(h,float),(len(p),))[:,None]; S=np.stack([p+l*h+n*teb/2,p-l*h+n*teb/2,p-l*h-n*teb/2,p+l*h-n*teb/2],1); o=[]
    for i in range(4): m_=kisi(S[:,[i,(i+1)%4]]); d_=(S[:,i]+S[:,(i+1)%4])/2-p; o.append(m_ if (m_[1].reshape(-1,2,3)*d_[:,None]).sum()>0 else (m_[0],-m_[1],m_[2][:,::-1]))
    if not tutup:
        for e,s in((0,-1),(-1,1)): q=S[e]; f=np.array([[0,1,2],[0,2,3]]); fn=np.cross(q[1]-q[0],q[2]-q[0]); o.append((q,np.tile(t[e]*s,(4,1)),f if fn@t[e]*s>0 else f[:,::-1]))
    return gab(o)
def tempel(B,pts,ths,y0,rakes,condongs,arah=1,jarak=.002,acuan=None,bobot_=None):
    """letakkan benda (titik lokal pts: X lebar, Y panjang, Z keluar) rapat di permukaan. arah=1: Y ke atas, -1: Y ke bawah. Titik asal lokal berada di tinggi y0. Hasil (R,T)"""
    best=None; pts=np.asarray(pts,float)
    for t in ths:
        er=np.array([np.sin(t),0,np.cos(t)]); et=np.array([np.cos(t),0,-np.sin(t)])
        for rk in rakes:
            for co in condongs:
                for pu in W(np.array([-16,-8,0,8,16])):
                    n_=er*np.cos(pu)+et*np.sin(pu); h_=np.array([n_[2],0,-n_[0]]); Yv=u_(np.array([0,arah*np.cos(rk),0])+h_*np.sin(rk)+n_*co); Xv=u_(np.cross(Yv,n_)); Zv=np.cross(Xv,Yv); R=np.stack([Xv,Yv,Zv],1); T=np.array([0,y0,-.01])+er*.42
                    q=pts@R.T+T
                    for _ in range(40):
                        s=B.at(q).min()-jarak
                        if s<.0006: break
                        q=q-er*max(s,.0005); T=T-er*max(s,.0005)
                    gp=B.at(q); w=(np.ones(len(q)) if bobot_ is None else bobot_); dl=(gp*w)[pts[:,2]<=np.median(pts[:,2])].mean(); b=dl+abs(co)*.004
                    if best is None or b<best[0]: best=(b,R,T,np.degrees(t),np.degrees(rk),co,np.degrees(pu),gp.min())
    print('  tempel',[round(float(x),4) for x in best[3:]],'celah rata mm',round(best[0]*1000,1),'T',best[2].round(3)); return best[1],best[2]
def tali_di(B,a,b,lebar_=.012,teb=.0028,jeda=.0010,n=26,ikut=()):   # tali pipih dari a ke b, berbaring di permukaan
    a,b=np.array(a,float),np.array(b,float); k=np.linspace(0,1,n)[:,None]; p=a+(b-a)*k; w=np.clip(np.minimum(k,1-k)*8,0,1)
    for _ in range(30):
        d=B.at(p); G_=B.grad(p); p=p+G_*np.clip(jeda+teb/2-d,-.006,.006)[:,None]*np.where(d[:,None]<jeda+teb/2,1,w*.5)*(w>0); p[1:-1]=.5*p[1:-1]+.25*(p[2:]+p[:-2])
    d=B.at(p); p=p+B.grad(p)*np.clip(jeda+teb/2-d,0,.01)[:,None]*(w>0); n_=u_(N.gaussian_filter1d(B.grad(p),3,0,mode='nearest')); return pita_(p,np.cross(np.gradient(p,axis=0),n_),teb,lebar_/2),p,n_
def gesper(k,nm,c,n_,t_,lb,lt,r=.0019,lidah=True):   # gesper D: pusat c, arah luar n_, arah tali t_, setengah lebar lb (melintang), setengah panjang lt
    n_,t_=u_(np.array(n_,float)),np.array(t_,float); t_=u_(t_-n_*(t_@n_)); l=np.cross(n_,t_); a=np.linspace(0,2*np.pi,28,endpoint=False); X_=np.sign(np.cos(a))*abs(np.cos(a))**.7*lt; Y_=np.sign(np.sin(a))*abs(np.sin(a))**.7*lb; k.pipa(nm,c+X_[:,None]*t_+Y_[:,None]*l,r,True,8)
    if lidah: k.pipa(nm,np.stack([c-t_*lt,c+n_*r*1.2,c+t_*lt+n_*r*1.6]),r*.75,False,6)

def bobot_dari(m,ms,Bs,pilih,k=5):      # bobot titik m diambil dari titik terdekat jala ms (lapisan di bawahnya) supaya bergerak serempak
    d,i=cKDTree(ms[0]).query(m[0],k=k); w=1/(d+.002)**2; w/=w.sum(1,keepdims=True); return (Bs[i]*w[...,None]).sum(1)*pilih[:,None]

_rk=open('/home/claude/zirah/skeleton.py').read(); _i=_rk.index("def bobotkan(n,mode):"); _j=_rk.index("for n in('gambeson','baju_rantai'): bobot[n]"); exec(_rk[_i:_j].replace("def bobotkan(n,mode)","def bobotkan_y(n,mode,yb)").replace("yb=-.450; ","").replace("ax.min()>.15","ax.min()>.13"))
def bobot_lengan(nm,m,yb,xl=.075):
    """bobot baju berlengan lebar: di bawah yb, titik di sekitar poros lengan ikut lengan, sisanya ikut badan"""
    lapis_[nm]=(np.asarray(m[0]),np.asarray(m[1]),np.asarray(m[2])); a,_,f=lapis_[nm]
    if yb==-.45: return bobotkan_y(nm,'lengan',yb)
    A=sp.coo_matrix((np.ones(len(f)*3),(f.ravel(),np.roll(f,-1,1).ravel())),shape=(len(a),)*2).tocsr(); A=((A+A.T)>0).astype(float)
    def dari(mask,p,kn=6): id=np.where(mask)[0]; dd,ii=cKDTree(v[id]).query(p,k=kn,workers=-1); w=1/(dd+.003)**2; w/=w.sum(1,keepdims=True); return (BW[id[ii]]*w[...,None]).sum(1)
    R=dari(armb,a); y=a[:,1]; xc=np.where(y>EL_[1],SH[0]+(SH[1]-y)/(SH[1]-EL_[1])*(EL_[0]-SH[0]),EL_[0]+(EL_[1]-y)/(EL_[1]-HA[1])*(HA[0]-EL_[0])); low=y<yb; sl=low&(np.abs(a[:,0])>xc-xl)&(y>-.665)
    for sg in(1,-1): k=sl&(a[:,0]*sg>0); R[k]=dari(al&(v[:,0]*sg>0),a[k])
    k=low&~sl; R[k]=0; R[k,0]=1; D=sp.diags(1/np.maximum(np.asarray(A.sum(1)).ravel(),1))
    for _ in range(16): R=.5*R+.5*(D@A@R)
    return R
