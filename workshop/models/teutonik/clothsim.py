"""clothsim.py: jahitan kain dari pola datar, dijatuhkan ke badan (XPBD, numba). Dipakai paket teutonik dan hospitaller."""
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
from modelkit import *
from numba import njit
from shapely.geometry import Polygon,Point,LineString
import shapely
from shapely.prepared import prep
# ---------- pola -> jala datar ----------
def rapat(c,a,tutup=True):
    c=np.asarray(c,float); o=[]; n=len(c) if tutup else len(c)-1
    for i in range(n):
        p,q=c[i],c[(i+1)%len(c)]; k=max(1,int(round(np.linalg.norm(q-p)/a))); o+=[p+(q-p)*j/k for j in range(k)]
    if not tutup: o.append(c[-1])
    return np.array(o)
def halusk(P,n):   # kurva halus lewat titik-titik
    P=np.asarray(P,float); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; return Cs(s,P)(np.linspace(0,s[-1],n))
def jala_pola(tepi,a,garis=()):
    """tepi: titik tepi yang SUDAH dirapatkan (dipertahankan urut di awal); garis: daftar poligon (lambang) yang tepinya harus menjadi rusuk"""
    import bpy; from mathutils.geometry import delaunay_2d_cdt
    pg=Polygon(tepi); P=[np.asarray(tepi)]; E=[(i,(i+1)%len(tepi)) for i in range(len(tepi))]; o=len(tepi); batas=[LineString(np.vstack([tepi,tepi[:1]]))]
    for g in garis:
        q=rapat(g,a*.8); P.append(q); E+=[(o+i,o+(i+1)%len(q)) for i in range(len(q))]; o+=len(q); batas.append(LineString(np.vstack([q,q[:1]])))
    x0,y0,x1,y1=pg.bounds; h=a*np.sqrt(3)/2; ys=np.arange(y0,y1,h); G=np.concatenate([np.stack([np.arange(x0+(i%2)*a/2,x1,a),np.full(len(np.arange(x0+(i%2)*a/2,x1,a)),y)],1) for i,y in enumerate(ys)])
    ok=shapely.contains_xy(pg,G[:,0],G[:,1]); G=G[ok]; b=shapely.unary_union(batas); d=shapely.distance(shapely.points(G),b); G=G[d>a*.55]
    V=np.concatenate(P+[G]); s=50.; vo,_,fo,*_=delaunay_2d_cdt([tuple(p*s) for p in V],E,[],0,1e-7); vo=np.array([tuple(q) for q in vo])/s; fo=np.array(list(fo)); assert len(vo)==len(V) and np.abs(vo-V).max()<1e-4,(len(vo),len(V))
    c=vo[fo].mean(1); fo=fo[shapely.contains_xy(pg,c[:,0],c[:,1])]; q=V[fo]; e1,e2=q[:,1]-q[:,0],q[:,2]-q[:,0]; ar=e1[:,0]*e2[:,1]-e1[:,1]*e2[:,0]; fo=np.where(ar[:,None]<0,fo[:,::-1],fo)[np.abs(ar)>a*a*1e-3]; return V,fo
def rusuk(F):
    e=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]); lawan=np.concatenate([F[:,2],F[:,0],F[:,1]]); k=np.sort(e,1); u,inv,ct=np.unique(k,axis=0,return_inverse=True,return_counts=True); inv=inv.ravel(); o=np.argsort(inv,kind='stable'); st=np.r_[0,np.cumsum(ct)]; two=np.where(ct==2)[0]
    bend=np.stack([lawan[o[st[two]]],lawan[o[st[two]+1]]],1); satu=np.where(ct==1)[0]; bt=e[o[st[satu]]]; return u,bend,u[two],bt
# ---------- simulasi ----------
@njit(cache=True)
def _amb(D,lo,h,p):
    x=(p[0]-lo[0])/h; y=(p[1]-lo[1])/h; z=(p[2]-lo[2])/h; i=int(np.floor(x)); j=int(np.floor(y)); k=int(np.floor(z))
    if i<0 or j<0 or k<0 or i>=D.shape[0]-1 or j>=D.shape[1]-1 or k>=D.shape[2]-1: return .2
    a=x-i;b=y-j;c=z-k
    return ((D[i,j,k]*(1-a)+D[i+1,j,k]*a)*(1-b)+(D[i,j+1,k]*(1-a)+D[i+1,j+1,k]*a)*b)*(1-c)+((D[i,j,k+1]*(1-a)+D[i+1,j,k+1]*a)*(1-b)+(D[i,j+1,k+1]*(1-a)+D[i+1,j+1,k+1]*a)*b)*c
@njit(cache=True)
def _langkah(X,V,w,E,L,B,Lb,cb,D,lo,h,gap,mu,n,dt,g,redam,sabuk,sar,S,exi,exj,td,angin,vmax,tiap):
    N=len(X); P=X.copy(); e=np.eye(3)*.003; ncell=1<<16; head=np.empty(ncell,np.int64); nxt=np.empty(N,np.int64);  gr=np.zeros(3); q=np.zeros(3)
    for it in range(n):
        for i in range(N):
            P[i]=X[i]
            if w[i]>0:
                for c in range(3): V[i,c]*=redam
                V[i,1]-=g*dt
                for c in range(3): V[i,c]+=angin[i,c]*dt
                s=np.sqrt(V[i,0]**2+V[i,1]**2+V[i,2]**2)
                if s>vmax:
                    for c in range(3): V[i,c]*=vmax/s
                for c in range(3): X[i,c]+=V[i,c]*dt
        for k in range(len(E)):
            a,b=E[k,0],E[k,1]; W=w[a]+w[b]
            if W==0: continue
            dx=X[a,0]-X[b,0];dy=X[a,1]-X[b,1];dz=X[a,2]-X[b,2]; l=np.sqrt(dx*dx+dy*dy+dz*dz)+1e-12; s=(l-L[k])/l/(W+1e-9)
            X[a,0]-=w[a]*s*dx;X[a,1]-=w[a]*s*dy;X[a,2]-=w[a]*s*dz;X[b,0]+=w[b]*s*dx;X[b,1]+=w[b]*s*dy;X[b,2]+=w[b]*s*dz
        for k in range(len(B)):
            a,b=B[k,0],B[k,1]; W=w[a]+w[b]
            if W==0: continue
            dx=X[a,0]-X[b,0];dy=X[a,1]-X[b,1];dz=X[a,2]-X[b,2]; l=np.sqrt(dx*dx+dy*dy+dz*dz)+1e-12; s=(l-Lb[k])/l/(W+cb[k]/dt**2)
            X[a,0]-=w[a]*s*dx;X[a,1]-=w[a]*s*dy;X[a,2]-=w[a]*s*dz;X[b,0]+=w[b]*s*dx;X[b,1]+=w[b]*s*dy;X[b,2]+=w[b]*s*dz
        if td>0 and it%tiap==0:
            head[:]=-1; cs=td
            for i in range(N):
                a=int(np.floor(X[i,0]/cs));b=int(np.floor(X[i,1]/cs));c=int(np.floor(X[i,2]/cs)); H=((a*73856093)^(b*19349663)^(c*83492791))&(ncell-1); nxt[i]=head[H]; head[H]=i
            for i in range(N):
                a=int(np.floor(X[i,0]/cs));b=int(np.floor(X[i,1]/cs));c=int(np.floor(X[i,2]/cs))
                for da in(-1,0,1):
                    for db in(-1,0,1):
                        for dc in(-1,0,1):
                            H=(((a+da)*73856093)^((b+db)*19349663)^((c+dc)*83492791))&(ncell-1); j=head[H]
                            while j>=0:
                                if j>i:
                                    dx=X[i,0]-X[j,0];dy=X[i,1]-X[j,1];dz=X[i,2]-X[j,2]; r2=dx*dx+dy*dy+dz*dz
                                    if r2<td*td and r2>1e-14 and w[i]+w[j]>0:
                                        ada=False
                                        for m in range(exi[i],exi[i+1]):
                                            if exj[m]==j: ada=True;break
                                        if not ada:
                                            r=np.sqrt(r2); s=.5*(td-r)/r/(w[i]+w[j]); X[i,0]+=w[i]*s*dx;X[i,1]+=w[i]*s*dy;X[i,2]+=w[i]*s*dz;X[j,0]-=w[j]*s*dx;X[j,1]-=w[j]*s*dy;X[j,2]-=w[j]*s*dz
                                j=nxt[j]
        for i in range(N):
            if w[i]==0: continue
            # di dalam sabuk
            for m in range(sabuk.shape[0]):
                th=np.arctan2(X[i,0],X[i,2]+.01); u=(th+np.pi)/(2*np.pi)*sabuk.shape[1]; a=int(u)%sabuk.shape[1]; b=(a+1)%sabuk.shape[1]; f=u-np.floor(u); yb=sabuk[m,a,0]*(1-f)+sabuk[m,b,0]*f; R=sabuk[m,a,1]*(1-f)+sabuk[m,b,1]*f; hw=sabuk[m,a,2]
                dy=abs(X[i,1]-yb)
                if dy<hw+.012:
                    R+=.10*max(0.,dy-hw)/.1*1.; r=np.sqrt(X[i,0]**2+(X[i,2]+.01)**2)
                    if r>R: k=1-(r-R)/r; X[i,0]*=k; X[i,2]=(X[i,2]+.01)*k-.01
            # di dalam sarung pedang
            if sar.shape[0]==4:
                d0=X[i,0]-sar[0,0];d1=X[i,1]-sar[0,1];d2=X[i,2]-sar[0,2]; a=d0*sar[1,0]+d1*sar[1,1]+d2*sar[1,2]; b=d0*sar[2,0]+d1*sar[2,1]+d2*sar[2,2]; c=abs(d0*sar[3,0]+d1*sar[3,1]+d2*sar[3,2])
                if a>-.05 and a<.80 and c<.150 and b<.12 and b>-.2:
                    bt=-.0125+max(0.,c-.032)*1.1+max(0.,-.01-a)*1.5+max(0.,a-.76)*1.5
                    if b>bt: s=bt-b; X[i,0]+=s*sar[2,0];X[i,1]+=s*sar[2,1];X[i,2]+=s*sar[2,2]
            q[0]=X[i,0];q[1]=X[i,1];q[2]=X[i,2]; f=_amb(D,lo,h,q)
            if f<gap[i]:
                for c in range(3):
                    q[c]+=.003; f1=_amb(D,lo,h,q); q[c]-=.006; f0=_amb(D,lo,h,q); q[c]+=.003; gr[c]=f1-f0
                l=np.sqrt(gr[0]**2+gr[1]**2+gr[2]**2)+1e-9; pen=min(gap[i]-f,.02)
                for c in range(3): gr[c]/=l; X[i,c]+=gr[c]*pen
                d=[X[i,0]-P[i,0],X[i,1]-P[i,1],X[i,2]-P[i,2]]; dn=d[0]*gr[0]+d[1]*gr[1]+d[2]*gr[2]; t0=d[0]-dn*gr[0];t1=d[1]-dn*gr[1];t2=d[2]-dn*gr[2]; tl=np.sqrt(t0*t0+t1*t1+t2*t2)+1e-12; k=min(1.,mu*pen/tl+ (mu*.0004*S if tl<mu*.0004*S else 0.)/tl)
                X[i,0]-=t0*k;X[i,1]-=t1*k;X[i,2]-=t2*k
        for i in range(N):
            for c in range(3): V[i,c]=(X[i,c]-P[i,c])/dt
@njit(cache=True)
def _lunak(X,NN,w,exi1,exj1,D,lo,h,gap,n,lam):
    q=np.zeros(3); gr=np.zeros(3); Y=X.copy()
    for it in range(n):
        for i in range(len(X)):
            if w[i]==0: continue
            m=exi1[i+1]-exi1[i]; 
            if m==0: continue
            dd=np.zeros(3)
            for c in range(3):
                a=0.
                for k in range(exi1[i],exi1[i+1]): a+=X[exj1[k],c]
                dd[c]=lam*(a/m-X[i,c])
            pr=dd[0]*NN[i,0]+dd[1]*NN[i,1]+dd[2]*NN[i,2]
            for c in range(3): Y[i,c]=X[i,c]+pr*NN[i,c]
        for i in range(len(X)):
            for c in range(3): q[c]=Y[i,c]
            f=_amb(D,lo,h,q)
            if w[i]>0 and f<gap[i]:
                for c in range(3): q[c]+=.003; f1=_amb(D,lo,h,q); q[c]-=.006; f0=_amb(D,lo,h,q); q[c]+=.003; gr[c]=f1-f0
                l=np.sqrt((gr**2).sum())+1e-9; pen=min(gap[i]-f,.02)
                for c in range(3): Y[i,c]+=gr[c]/l*pen
            for c in range(3): X[i,c]=Y[i,c]
class Kain:
    def __init__(s,X,F,L3=None,panjang=None,lentur=1e-6,gap=.004,tekuk=1.):
        """X awal, F segitiga, panjang(E): panjang diam tiap pasangan titik"""
        s.X=np.array(X,float); s.V=np.zeros_like(s.X); s.F=F; s.E,s.B,s.tw,s.tepi=rusuk(F); rng=np.random.default_rng(1); s.L=panjang(s.E); s.Lb=panjang(s.B)*tekuk; o=rng.permutation(len(s.E)); s.E,s.L=s.E[o],s.L[o]; o=rng.permutation(len(s.B)); s.B,s.Lb=s.B[o],s.Lb[o]
        s.w=np.ones(len(X)); s.cb=np.full(len(s.B),float(lentur)); s.gap=np.full(len(X),float(gap)); s.angin=np.zeros_like(s.X); s.sabuk=np.zeros((0,1,3)); s.sar=np.zeros((0,3))
        A=sp.coo_matrix((np.ones(len(s.E)*2),(np.r_[s.E[:,0],s.E[:,1]],np.r_[s.E[:,1],s.E[:,0]])),shape=(len(X),)*2).tocsr(); A=A+sp.eye(len(X)); A3=(A@A@A).tocsr(); s.exi,s.exj=A3.indptr.astype(np.int64),A3.indices.astype(np.int64)
    def kaku_di(s,U,pusat,r,n=900,lentur=3e-6):   # kain berlapis (lambang yang dijahit) lebih kaku
        i=np.where(np.linalg.norm(U-pusat,axis=1)<r)[0]; g=np.random.default_rng(4); a,b=g.choice(i,n*3),g.choice(i,n*3); L=np.linalg.norm(U[a]-U[b],axis=1); m=np.where(L>.03)[0][:n]; s.B=np.r_[s.B,np.stack([a[m],b[m]],1)]; s.Lb=np.r_[s.Lb,L[m]*.985]; s.cb=np.r_[s.cb,np.full(len(m),lentur)]
    def jalan(s,D,lo,h,detik,dt=1/500,g=9.8,mu=.35,redam=.995,td=.006,vmax=2.5,tiap=2):
        n=int(detik/dt); T=time.time(); _langkah(s.X,s.V,s.w,s.E.astype(np.int64),s.L,s.B.astype(np.int64),s.Lb,s.cb,D,np.asarray(lo,float),float(h),s.gap,mu,n,dt,g,redam,s.sabuk,s.sar,1.,s.exi,s.exj,td,s.angin,vmax,tiap)
        l=np.linalg.norm(s.X[s.E[:,0]]-s.X[s.E[:,1]],axis=1)/s.L; f=np.array([_amb(D,np.asarray(lo,float),float(h),x) for x in s.X[::7]]); print(f'   sim {detik}s ({time.time()-T:.0f} dt) regang {np.percentile(l,[1,50,99]).round(3)} v {np.linalg.norm(s.V,axis=1).mean():.3f} tembus min {f.min()*1000:.1f} mm y {s.X[:,1].min():.3f}..{s.X[:,1].max():.3f}',flush=True)
    def lunak(s,D,lo,h,n=8,lam=.5):   # hilangkan kerut sebesar petak jala; titik tepi hanya dihaluskan sepanjang tepinya
        A=sp.coo_matrix((np.ones(len(s.E)*2),(np.r_[s.E[:,0],s.E[:,1]],np.r_[s.E[:,1],s.E[:,0]])),shape=(len(s.X),)*2).tolil(); t=np.unique(s.tepi); nb_={}; [ (nb_.setdefault(a,[]).append(b),nb_.setdefault(b,[]).append(a)) for a,b in s.tepi]
        ex=[A.rows[i] for i in range(len(s.X))]; i_=np.r_[0,np.cumsum([len(x) for x in ex])].astype(np.int64); j_=np.concatenate([np.array(x,np.int64) for x in ex]); X0=s.X.copy(); [_lunak(s.X,nor(s.X,s.F),s.w,i_,j_,D,np.asarray(lo,float),float(h),s.gap,1,lam) for _ in range(n)]; print('   lunak geser maks mm',round(np.linalg.norm(s.X-X0,axis=1).max()*1000,1))
def normal_jala(X,F): return nor(X,F)
def lingkar(tepi):   # rusuk tepi berarah -> daftar lingkaran titik
    nx={}; [nx.setdefault(a,[]).append(b) for a,b in tepi]; o=[]
    while nx:
        a=next(iter(nx)); c=[a]
        while True:
            b=nx[c[-1]].pop(); 
            if not nx[c[-1]]: del nx[c[-1]]
            if b==a: break
            c.append(b)
        o.append(np.array(c))
    return o
# ---------- badan penghalang ----------
LAMA=None
def lama():
    global LAMA
    if LAMA is None: LAMA=buka_glb('mannequin_male')
    return LAMA
def potong(m,ok): f=m[2][ok]; return (m[0],m[1],f)
def pose_ksatria(ts,t_samping=8,t_cabut=11,t_perisai=12): G,_=gerak_ksatria(t_samping,t_cabut,t_perisai); return [pose_pada(G,t) for t in ts]
def penghalang(ts=(),lengan=True,h=.005,lo=(-.44,-1.70,-.36),hi=(.44,.18,.36),tambah=(),bahu_saja=False,nama=('gambeson','baju_rantai','sarung_tangan','tudung_rantai','celana_rantai')):
    """medan jarak: badan + rantai pada pose diam, ditambah lengan pada pose lain (ts: waktu gerak ksatria lama 8/11/12). lengan=False: tanpa lengan"""
    M,Bb,_,_=lama(); L=[]
    for n in nama:
        m=M[n]; B=Bb.get(n); 
        if not lengan and n=='sarung_tangan': continue
        if B is not None and not lengan: m=potong(m,B[:,0][m[2]].mean(1)>.30)
        L.append(m)
    mk=lapis_['manekin'] if 'manekin' in lapis_ else MANEKIN['manekin']; mk=MANEKIN['manekin']; Bm=BOBOT_M['manekin']; L.append(mk if lengan else potong(mk,Bm[:,0][mk[2]].mean(1)>.30))
    for ps in pose_ksatria(ts):
        for n in('baju_rantai','sarung_tangan'):
            m=M[n]; B=Bb[n]; q=posekan('_x',m,ps,B); ok=B[:,0][m[2]].mean(1)<.97
            if bahu_saja: c=q[0][m[2]].mean(1); ok&=(c[:,1]>-.37)&(np.abs(c[:,0])>.10)&(B[:,0][m[2]].mean(1)>.2)
            if ok.any(): L.append((q[0],q[1],m[2][ok]))
    return padat(Benda(L+list(tambah),h,lo,hi))
def padat(B,r=.006):   # isi kantong udara antarlapis: hanya ruang luar yang terhubung dan lebih lebar dari 2r dianggap kosong
    h=B.g.h; l,_=N.label(B.d>r); O=l==l[0,-1,0]; dn=N.distance_transform_edt(~O).astype(np.float32)*h; B.d=np.where(O,B.d,r-dn).astype(np.float32); B.d=N.gaussian_filter(B.d,.5); return B
def sabuk_lama():
    """jari-jari dalam sabuk lama per sudut: [sabuk pinggang, sabuk pedang][sudut] = (y, R, setengah lebar)"""
    M=lama()[0]; o=[]
    for n,yk in(('sabuk',-.5865),('sabuk_pedang',-9)):
        V=M[n][0]; V=V[V[:,1]>yk]; th=np.arctan2(V[:,0],V[:,2]+.01); r=np.hypot(V[:,0],V[:,2]+.01); k=120; q=np.full((k,3),np.nan)
        for a in range(k):
            t0=-np.pi+a*2*np.pi/k; d=np.abs((th-t0+np.pi)%(2*np.pi)-np.pi); m=d<.09
            if m.any(): q[a]=((V[m,1].min()+V[m,1].max())/2,np.percentile(r[m],4),.014)
        for c in range(3): z=np.isnan(q[:,c]); q[z,c]=np.interp(np.where(z)[0],np.where(~z)[0],q[~z,c],period=k)
        o.append(q)
    return np.array(o)
def sar_lama(): Q=json.load(open(AKAR+'/scabbard.json')); m,a,l=[np.array(Q[q]) for q in('mulut','arah','luar')]; return np.stack([m,a,l,np.cross(a,l)])
# ---------- jubah luar tanpa lengan ----------
def pola_jubah(a,hem,lh,cd=.300,cp=.285,sw=.200,nw=.088,nd=.085,nb=.018,slit=.72,lengkung=0.,lubang=.245,sl_lb=.004):
    """satu panel (u ke kiri pemakai, s ke bawah). hem: panjang, lh: setengah lebar tepi bawah, cd/cp: setengah lebar dada/pinggang, slit: awal belahan. Hasil tepi kanan dan kiri simetris; indeks jahitan"""
    H_=hem-.47; ds_=np.sqrt(H_**2-(lh-cp)**2); sb=.47+ds_*(1-lengkung)   # tepi bawah melengkung supaya jatuhnya rata
    leher=lambda d:halusk([(0,d),(nw*.55,d*.86),(nw*.93,d*.42),(nw,0)],max(6,int(.17/a)))[:-1]
    bahu=rapat([(nw,0),(sw,.045)],a,False)[:-1]; ket=halusk([(sw,.045),(sw-.012,.13),(cd-.045,lubang-.018),(cd,lubang)],int(.30/a))[:-1]
    sisi=rapat(np.concatenate([halusk([(cd,lubang),(cp,.40),(cp+.012,.47),(cp+(lh-cp)*.42,.47+ds_*.42),(lh,sb)],60)]),a,False); s_=np.linspace(0,1,2)
    b=halusk([(lh,sb),(lh*.52,sb+(hem-sb)*.76),(sl_lb,hem)],int(lh/a))[1:]; sl=rapat([(sl_lb,hem),(.0004,slit)],a,False)[1:]
    def panel(d):
        k=[leher(d),bahu,ket,sisi,b,sl]; idx=np.cumsum([0]+[len(x) for x in k]); R=np.concatenate(k); R[-1]=(0,slit)      # sisi kiri (u>0), dari leher ke belahan
        Lf=R[1:-1][::-1]*[-1,1]; T=np.concatenate([R,Lf]); return T,idx,len(R)
    return panel
def jubah(a,hem,lh,lambang=(),lambang_b=(),gor=.45,lipat=9,**k):
    """gor: pelebaran merata seluruh rok (potongan segitiga yang disisipkan), pecahan di tepi bawah"""
    pn=pola_jubah(a,hem,lh,**k); T0,ix0,nR=pn(k.get('nd',.085)); T1,ix1,_=pn(k.get('nb',.018)); 
    # leher harus punya jumlah titik sama supaya jahitan cocok: panel dibuat dengan fungsi yang sama
    Vd,Fd=jala_pola(T0,a,lambang); Vb,Fb_=jala_pola(T1,a,lambang_b); n0=len(Vd); nt=len(T0)
    # titik jahitan bahu [ix1..ix2] dan sisi [ix3..ix4], kiri dan cerminannya
    j_=np.r_[np.arange(ix0[1],ix0[2]+1),np.arange(ix0[3],ix0[4])]; cer=nt-j_; js=np.r_[j_,cer]
    assert np.allclose(T0[js],T1[js]),'jahitan'
    U=np.concatenate([Vd,Vb]); sisi=np.r_[np.zeros(n0,int),np.ones(len(Vb),int)]; F=np.concatenate([Fd[:,::-1],Fb_+n0]); peta=np.arange(len(U)); peta[n0+js]=js; F=peta[F]; pakai_=np.zeros(len(U),bool); pakai_[F.ravel()]=True; baru=np.cumsum(pakai_)-1; F=baru[F]; U=U[pakai_]; sisi=sisi[pakai_]
    ganda=np.zeros(len(U),bool); ganda[baru[js]]=True
    # letak awal
    u,s=U[:,0],U[:,1]; sk=T0[ix0[2]:ix0[4]+1]; kr=(sk[-1,0]-sk[-9,0])/(sk[-1,1]-sk[-9,1]); lb=np.maximum(np.interp(s,np.r_[0,sk[:,1],hem+.05],np.r_[.21,np.maximum(sk[:,0],.20),sk[-1,0]+kr*(hem+.05-sk[-1,1])]),.20); q=np.clip(u/lb,-1,1); bz=np.interp(s,[0,.03,.06,.12,.25,.5],[.015,.085,.125,.160,.180,.185]); ax=np.interp(s,[0,.05,.12,.25,.5,hem],[1,1,1,.78,.80,.55])*lb
    t=np.clip((s-.47)/(hem-.47),0,1.1); ax=ax*(1-ss(t*4))+(.205+.075*t)*ss(t*4); bz=bz*(1-ss(t*4))+(.170+.070*t)*ss(t*4)
    # lipatan awal: gelombang jari-jari yang panjang busurnya sama dengan lebar kain, supaya kain tidak kusut
    ph=q*np.pi/2; kel=np.pi*(ax+bz)/2; rt=np.maximum(lb*2*(1+gor*t)/kel,1); nl=lipat; Am=np.sqrt(np.maximum((rt**2-1)*2,0))*(kel/np.pi)/nl*.95; fase=np.where(sisi==0,0,.6)+.35*np.sin(3*ph+1); dr_=Am*np.cos(nl*ph+fase)
    X=np.stack([np.where(s<.13,u,ax*np.sin(ph)),-.080-s*.98,-.035+np.where(sisi==0,1,-1)*bz*np.sqrt(np.clip(1-q**2,0,1))],1); X[:,0]+=dr_*np.sin(ph); X[:,2]+=dr_*np.cos(ph)*np.where(sisi==0,1,-1); X[ganda,2]=-.035
    # panjang diam dari pola (pasangan lintas jahitan: lewat cermin)
    def panjang(E):
        A,B=U[E[:,0]],U[E[:,1]]; sm=(A[:,1]+B[:,1])/2; kg=1+gor*np.clip((sm-.47)/(hem-.47),0,1.1); d=np.hypot((A[:,0]-B[:,0])*kg,A[:,1]-B[:,1]); beda=(sisi[E[:,0]]!=sisi[E[:,1]])&~ganda[E[:,0]]&~ganda[E[:,1]]
        if beda.any():   # lintas jahitan: jarak ke rusuk jahitan dijumlahkan
            js_=U[ganda]; K=cKDTree(js_); da,ia=K.query(A[beda]); db,ib=K.query(B[beda]); d[beda]=np.sqrt((da+db)**2+((js_[ia]-js_[ib])**2).sum(1))
        return d
    return U,sisi,F,X,panjang

# ---------- mantel: potongan lingkaran, diikat tali di leher ----------
def mantel(a,r0=.262,panjang_=1.24,buka=118,lambang=(),psin=125,psid=88,y0=-.095):
    q=np.radians(buka/2); R=r0+panjang_; f=lambda r,t:np.stack([r*np.sin(t),-r*np.cos(t)],-1); n=lambda r:max(6,int(r*2*q/a))
    # sudut depan bawah dibulatkan
    rc=.10; tepi=np.concatenate([f(np.full(n(r0),r0),np.linspace(-q,q,n(r0)+1)[:-1]),f(np.linspace(r0,R-rc,int((R-rc-r0)/a)+1)[:-1],q)])
    A=f(np.array([R-rc]),q)[0]; B_=f(np.array([R]),q-rc/R)[0]; C=f(np.array([R]),q)[0]; t=np.linspace(0,1,12)[:-1,None]; tepi=np.concatenate([tepi,A*(1-t)**2+2*C*t*(1-t)+B_*t**2,f(np.full(n(R),R),np.linspace(q-rc/R,-q+rc/R,n(R)+1)[:-1])])
    m=[-1,1]; tepi=np.concatenate([tepi,B_*m*(1-t)**2+2*C*m*t*(1-t)+A*m*t**2,f(np.linspace(R-rc,r0,int((R-rc-r0)/a)+1)[:-1],-q)])
    U,F=jala_pola(tepi,a,lambang); F=F[:,::-1]; r=np.hypot(*U.T); ph=np.arctan2(U[:,0],-U[:,1]); al=ph/q; ps=np.radians(al*psin); pd=np.radians(al*psid)
    N_=np.stack([.125*np.sin(ps),np.full(len(U),y0)-.05*np.abs(al)**3,-.040-.135*np.cos(ps)],1); b=np.radians(14); s_=(r-r0)[:,None]; X=N_+s_*np.stack([np.sin(pd)*np.cos(b),np.full(len(U),-np.sin(b)),-np.cos(pd)*np.cos(b)],1)
    return U,F,X,(lambda E:np.linalg.norm(U[E[:,0]]-U[E[:,1]],axis=1)),al,r
def penghalang_mantel(jb,ts=(8.5,10.28,10.4,10.52,10.76,11,11.3,12),h=.006,benda=('sarung_kulit','sarung_logam','pedang_gagang','pedang_logam','sabuk_pedang'),tambah=()):
    M,_,_,j=lama(); s=j['sarung']; Rs=Ro.from_quat(s['q']); T=[]
    for n in benda: m=M[n]; T.append(m if n=='sabuk_pedang' else (Rs.apply(m[0])+np.array(s['p']),Rs.apply(m[1]),m[2]))
    return penghalang(ts,True,h,(-.62,-1.70,-.62),(.62,.10,.40),T+[jb]+list(tambah))
