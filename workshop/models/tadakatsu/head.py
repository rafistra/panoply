"""Helm Honda Tadakatsu: mangkuk 12 bidang, mabizashi, shikoro 4 tingkat, fukigaeshi, muka singa bertanduk (shigami), dan tanduk rusa besar.
Jalan di Windows tanpa /home/claude: py tadakatsu/head.py <hasil.glb>. Butuh numpy, scipy, scikit-image, trimesh, fast-simplification.
Ruang: meter, titik nol di antara mata, +Y atas, +Z depan, +X kiri pemakai. Ukuran dan sumber ada di notes.md."""
import sys
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline as Cs
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter
SINI=Path(__file__).resolve().parent; sys.path.insert(0,str(SINI.parent))
import trimesh, fast_simplification
from skimage.measure import marching_cubes
import rigid as R
R.trimesh=trimesh; R.Cs=Cs
_t=(SINI.parent/'masamune/toolkit.py').read_text(encoding='utf-8'); exec(compile(_t[_t.index('def tata('):_t.index('def tambang(')],'masamune/toolkit.py','exec'),R.__dict__)   # tirai, tata, tepian, biji: dipakai bersama
from rigid import *
W=np.radians; K=Kaku(); ss=lambda t:(lambda t:t*t*(3-2*t))(np.clip(t,0,1))

# ================= mangkuk: 22,0 x 24,5 x 17,8 cm =================
YB,YP=.020,.198                                    # tepi bawah ikat pinggang mangkuk, puncak
C=np.array([0,.044,-.006]); ax,azf,azb=.108,.121,.120; ay=YP-C[1]-.003
def rr(H_): return (1-np.clip(H_,0,1)**2.15)**(1/1.95)
def Bw(t,f,o=0.):
    t,f=np.broadcast_arrays(np.asarray(t,float),np.asarray(f,float)); H_=np.sin(f); r=rr(H_); az=np.where(np.cos(t)>0,azf,azb); c=np.cos(f)**.5
    return np.stack([(ax*r+o*c)*np.sin(t),C[1]+(ay+o)*H_,C[2]+(az*r+o*c)*np.cos(t)],-1)
def luar(p):                                       # kira-kira jarak ke sisi luar mangkuk; negatif di dalam
    x,y,z=p[...,0],p[...,1]-C[1],p[...,2]-C[2]; az=np.where(z>0,azf,azb); q=np.sqrt((x/ax)**2+(z/az)**2); s=rr(np.clip(y/ay,0,1))
    return np.where(y<ay,(q-s)*.108,np.sqrt(np.clip(y-ay,0,None)**2+(q*.108)**2))
rk=lambda Q:Q-C-[0,.02,0]
def tutupkan(G,rj):
    G=np.concatenate([G,G[:1]]); m=kisi(G); n=m[1].reshape(G.shape).copy(); n[0]=n[-1]=u_(n[0]+n[-1]); s=np.sign((n*rj(G)).sum()); return (m[0],n.reshape(-1,3)*s,m[2] if s>0 else m[2][:,::-1])
NP=12; FT=W(83)
# tiap bidang rata tipis, lalu tepinya berdiri menjadi rusuk (suji)
fr=np.array([0,.14,.32,.5,.68,.86,.935,.965,.975,.995]); hg=np.array([0,.0002,.0004,.0005,.0004,.0004,.0008,.0040,.0042,.0036]); tp=((np.arange(NP)[:,None]+fr[None])*2*np.pi/NP).ravel()
fs_=np.concatenate([np.linspace(W(1),W(62),14),W(np.array([67,71,75,79,83]))]); fd=np.clip((W(84)-fs_)/W(12),0,1)**.6
K.tambah('kabuto_batok__lak',tutupkan(Bw(tp[:,None],fs_[None])+u_(rk(Bw(tp[:,None],fs_[None])))*(np.tile(hg,NP)[:,None]*fd[None])[...,None],rk))
t6=np.linspace(0,2*np.pi,73)[:-1]
K.tambah('kabuto_batok__lak',tutupkan(Bw(t6[:,None],np.linspace(0,FT,14)[None],-.0030),lambda Q:-rk(Q)))
# tehen: cincin rendah bertingkat di puncak
for f,r in((83,.0026),(85.6,.0020)): K.pipa('kabuto_batok__tepi_lak',Bw(t6[::2],0*t6[::2]+W(f),.0012),r,True,ns=8)
K.bola('kabuto_batok__lak',[0,YP-.0030,C[2]],.0125,(1,.26,1),2)
# ikat pinggang mangkuk (koshimaki)
def SK(a,v): a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); return Bw(a,0*a)*[1,0,1]+np.stack([np.sin(a)*.0014,.052-(.052-YB)*v,np.cos(a)*.0014],-1)
a=np.linspace(0,2*np.pi,73); rs0=lambda Q:(Q-C)*[1,0,1]; K.lembar('kabuto_batok__lak',SK,a,np.linspace(0,1,4),-.0030,.0056,rs0)
for v_ in(0,1.): q=SK(a[:-1],v_); q=q+u_(rs0(q))*.0018; K.pipa('kabuto_batok__tepi_lak',q,.0019,True,ns=6)
# paku kecil di kaki tiap rusuk
for i in range(NP): K.bola('kabuto_batok__lak',SK((i+.47)*2*np.pi/NP,.45)+u_(rs0(SK((i+.47)*2*np.pi/NP,.45)))*.0028,.0030,(1,1,1),1)

# ================= mabizashi: lebar, bibirnya hampir datar =================
def Sv(a,v):
    a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); t=a*W(66); q=Bw(t,0*t,.0032); d=u_(np.stack([np.sin(t)*.58,-1.02+0*t,np.cos(t)*.95],-1))
    return q+[0,.004,0]+d*(v*(.024+.044*np.cos(a*1.20)**.5))[...,None]+np.stack([0*t,.006*np.sin(np.pi*v),0*t],-1)
rv=lambda Q:np.array([0,1,.4])+0*Q; us=np.linspace(-1,1,45); vs=np.linspace(0,1,9); K.lembar('kabuto_visor__lak',Sv,us,vs,0.,.0024,rv)
A_,V_=tepian(Sv,us,vs); q,_=tata(Sv,A_,V_,.0012,rv); K.pipa('kabuto_visor__tepi_lak',q,.0022,True,ns=6)
for a in(-.70,-.35,0,.35,.70): q,_=tata(Sv,a,.15,.0026,rv); K.bola('kabuto_visor__lak',q,.0034,(1,1,1),1)

# ================= shikoro: 4 tingkat, kulit hitam berkerut, tali hitam jarang =================
TS=W(60)
def Sk(a,v):
    a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); t=np.pi+a*(np.pi-TS+W(4)*v); e=np.sin(np.clip(v,0,1.12)/1.12*np.pi/2)**.95; y=C[1]-.006-.112*v-.016*v*(1-np.cos(t))/2
    rx=ax-.0020+(.190-ax)*e; rf=azf-.0020+(.148-azf)*e; rb=azb-.0020+(.194-azb)*e; return np.stack([rx*np.sin(t),y,C[2]+np.where(np.cos(t)>0,rf,rb)*np.cos(t)],-1)
rs=lambda Q:(Q-np.array([0,-.30,0])); tirai(K,'kabuto_shikoro',Sk,np.linspace(0,1,5),rs,nu=57,kolom=np.linspace(-.88,.88,15),tindih=.14,mimi=.975,silang=1,teb=.0024,tumpuk=.0052,rm=.0026,rt=.0019,lak='kulit_hitam',nila='tali_hitam',moegi='tali_hitam')
# paku yang mengikat shikoro ke koshimaki
for a in np.linspace(-.92,.92,11): q,_=tata(Sk,a,.045,.0082,rs); K.bola('kabuto_shikoro__lak',q,.0030,(1,1,1),1)

# ================= fukigaeshi: sayap kecil runcing, kulit sama =================
for sg in(1,-1):
    E=Sk(-sg*1.,np.array(.02)); mj=u_(np.array([sg*.93,.02,.20])); at_=np.array([0,1.,0]); at_=u_(at_-mj*(at_@mj)); nr=np.cross(mj,at_); nr=nr*np.sign(nr[2])
    def Sf(a,v,E=E,mj=mj,at_=at_,nr=nr):
        a,v=np.broadcast_arrays(np.asarray(a,float),np.clip(np.asarray(v,float),-.002,None)); v0=np.clip(v,0,None); w=.0165*(1-.72*v0**1.6); return E+mj*(.050*v)[...,None]+at_*(a*w+.004+.017*v0**1.7)[...,None]+nr*(.004+.014*np.sin(np.clip(v*1.15,0,1)*np.pi/2))[...,None]
    rf=lambda Q,nr=nr:nr+0*Q; us=np.linspace(-1,1,11); vs=np.linspace(0,1,14); K.lembar('kabuto_fukigaeshi__kulit_hitam',Sf,us,vs,0.,.0024,rf); A_,V_=tepian(Sf,us,vs); q,_=tata(Sf,A_,V_,.0012,rf); K.pipa('kabuto_fukigaeshi__tepi_lak',q,.0018,True,ns=6)
    for v_ in(.12,.42): q,_=tata(Sf,0.,v_,.0028,rf); K.bola('kabuto_fukigaeshi__lak',q,.0028,(1,1,1),1)

# ================= lapisan dalam: rami biru muda, dijahit rapat =================
for o,rj in((-.0068,lambda Q:-rk(Q)),(-.0040,rk)): K.tambah('kabuto_dalam__rami_biru',tutupkan(Bw(t6[:,None],np.linspace(W(1),W(89.6),11)[None],o),rj))
K.pipa('kabuto_dalam__rami_biru',Bw(t6,0*t6+W(1),-.0054),.0024,True,ns=6)

# ================= benda pahat: medan jarak -> jala =================
def smin(a,b,k): t=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-t)+a*t-k*t*(1-t)
class Medan:
    def __init__(s,lo,hi,h): s.lo=np.array(lo,float); s.h=h; s.n=np.ceil((np.array(hi)-s.lo)/h).astype(int)+1; s.P=np.stack(np.meshgrid(*[s.lo[i]+np.arange(s.n[i])*h for i in range(3)],indexing='ij'),-1)
    def jala(s,f,nt):
        f=gaussian_filter(np.maximum(f,-.02).astype(np.float32),.55,mode='nearest'); assert min(f[0].min(),f[-1].min(),f[:,0].min(),f[:,-1].min(),f[:,:,0].min(),f[:,:,-1].min())>0,'benda menyentuh tepi kisi'
        v,F,_,_=marching_cubes(f,0.); g=np.stack(np.gradient(f),-1); v2,F=fast_simplification.simplify(v.astype(np.float32),F.astype(np.int32),target_count=min(nt,len(F)-1)); v2=np.asarray(v2,float)
        from scipy.ndimage import map_coordinates as mc
        n=u_(np.stack([mc(g[...,i],v2.T,order=1,mode='nearest') for i in range(3)],-1)); q=v2[F]; w=np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0]); F=np.asarray(F)
        if (w*n[F].mean(1)).sum()<0: F=F[:,::-1]
        return s.lo+v2*s.h,n,F
def rantai(P,titik,pipih=.62,alur=0,dalam=.0,n=260):
    """batang melengkung berpenampang lonjong. titik: (x,y,z,setengah lebar). alur: jumlah alur memanjang"""
    T=np.array(titik,float); s=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(T[:,:3],axis=0),axis=1))]); c=Cs(s,T)(np.linspace(0,s[-1],n)); p=c[:,:3]; r=np.clip(c[:,3],T[:,3].min(),None); t=u_(np.gradient(p,axis=0)); L=u_(np.cross(t,[0,0,1.])); D=np.cross(L,t)
    d,i=cKDTree(p).query(P.reshape(-1,3),distance_upper_bound=.085); ok=np.isfinite(d); i=np.where(ok,i,0); e=P.reshape(-1,3)-p[i]; u,w,q=[(e*A[i]).sum(1) for A in(L,D,t)]; a=r[i]; b=a*pipih; k=np.sqrt((u/a)**2+(w/b)**2+(q/a)**2)
    f=(k-1)*b
    if alur: f=f+dalam*np.cos(np.arctan2(w/b,u/a)*alur)*np.clip(1.5-np.abs(k-1)*6,0,1)*ss(np.minimum(i,n-1-i)/18)
    return np.where(ok,f,.085).reshape(P.shape[:-1])

# ================= tanduk rusa: garis tengah diukur dari foto 1915 =================
PX=.00088; ke=lambda x,y,z,w:(( x-440)*PX,.115+(590-y)*PX,z,w*PX)
UTAMA=[ke(548,618,.050,38),ke(530,545,.056,45),ke(531,482,.060,47),ke(545,412,.058,38),ke(567,350,.052,32),ke(581,290,.045,30),ke(594,235,.037,26),ke(612,170,.027,21),ke(618,100,.015,18),ke(607,38,.002,13)]
DALAM=[ke(574,305,.046,23),ke(541,262,.048,20),ke(518,222,.047,17),ke(512,180,.044,13)]
ATAS=[ke(560,378,.054,25),ke(610,392,.060,23),ke(655,364,.066,18),ke(683,330,.070,14),ke(692,306,.071,11)]
BAWAH=[ke(552,592,.052,30),ke(605,560,.062,23),ke(645,517,.070,18),ke(672,470,.075,14),ke(684,440,.076,11)]
def tanduk():
    m=Medan([.010,.050,-.030],[.245,.640,.110],.00165); P=m.P; f=rantai(P,UTAMA,.60,9,.0009)
    for T in(DALAM,ATAS,BAWAH): f=smin(f,rantai(P,T,.72,7,.0008),.014)
    return m.jala(np.maximum(f,-(luar(P)-.0004)),4400)
def bintil(Tn):    # berderet mengikuti batang bawah, seperti pada foto; separuh bola yang menempel di permukaan
    T=np.array(UTAMA); c=Cs(np.linspace(0,1,len(T)),T); kt=cKDTree(Tn[0]); X,_=trimesh.sample.sample_surface(trimesh.Trimesh(Tn[0],Tn[2],process=False),250000,seed=1); kx=cKDTree(X); a_=np.arange(6)*np.pi/3; V=np.concatenate([np.stack([np.cos(a_)*r_,np.sin(a_)*r_,0*a_+z_],1) for r_,z_ in((.97,-.25),(.72,.69))]+[[[0,0,1.]]]); j_=np.arange(6); q_=(j_+1)%6; F=np.concatenate([np.stack([j_,q_,j_+6],1),np.stack([q_,q_+6,j_+6],1),np.stack([j_+6,q_+6,0*j_+12],1)]); o=[]
    for j,sx in enumerate((-.86,-.60,-.31,0,.31,.60,.86)):
        for x in np.arange(.05+.009*(j%2),.50,.018):
            q=c(x); d=u_(c(x+.01)[:3]-c(x-.01)[:3]); L=u_(np.cross(d,[0,0,1.])); D=np.cross(L,d)
            for sz in(1,-1):
                p=q[:3]+L*sx*q[3]+D*sz*np.sqrt(1-sx*sx)*q[3]*.60; e,i=kt.query(p,k=6)
                if e[0]>.007 or luar(p)<.003: continue
                w=1/(e+1e-4); w/=w.sum(); n=u_(w@Tn[1][i]); p=X[kx.query(p)[1]]-n*.0003; a=u_(np.cross(n,d)); M=np.stack([a,np.cross(n,a),n],1); r=.0026*(1-.35*x); o.append((V*[r,r*1.25,r*.62]@M.T+p,u_(V/[1,1.25,.62])@M.T,F))
    return o
Tn=tanduk(); Bn=bintil(Tn)
for L in([Tn]+Bn,cermin([Tn]+Bn)): K.isi('kabuto_tanduk__lak_tanduk',L)
# pasak pengunci (mekugi)
q=np.array(ke(548,592,.052,30))[:2]; _d=np.hypot(*(Tn[0][:,:2]-q).T); i=np.flatnonzero((_d<.006)&(Tn[1][:,2]>.7)); i=i[np.argmin(_d[i])]
for sg in(1,-1): p,n=Tn[0][i]*[sg,1,1],Tn[1][i]*[sg,1,1]; K.pipa('kabuto_tanduk__kuningan',np.array([p-n*.004,p+n*.0012,p+n*.0018]),[.0050,.0050,.0036],ns=16); K.bola('kabuto_tanduk__kuningan',p+n*.0014,.0032,(1,1,1),2)

# ================= shigami: muka singa bertanduk =================
CS=np.array([0,.083,C[2]+azf*rr((.083-C[1])/ay)+.004])
def singa():
    m=Medan(CS+[-.085,-.040,-.045],CS+[.085,.048,.050],.00095); P=m.P-CS; X,Y,Z=P[...,0],P[...,1],P[...,2]; aX=np.abs(X)
    el=lambda c,r:(lambda k:(k-1)*min(r))(np.sqrt(((aX-c[0])/r[0])**2+((Y-c[1])/r[1])**2+((Z-c[2])/r[2])**2))
    f=el((0,.002,-.006),(.050,.028,.026)); U=lambda b,k=.006:smin(f,b,k)
    f=U(el((0,-.007,.016),(.020,.0125,.019)))                          # moncong
    f=U(el((.010,-.009,.024),(.0125,.0095,.0115)),.004)                # bibir atas menggembung
    f=U(el((0,.002,.034),(.0095,.0060,.0065)),.003); f=U(el((.0085,.0005,.031),(.0058,.0048,.0060)),.0025)      # hidung pesek, cuping
    f=U(el((0,.012,.021),(.0065,.012,.010)),.004)                      # pangkal hidung
    t=np.clip((aX-.006)/.034,0,1); yb=.0145+.0085*np.sin(t*np.pi*.8); f=U(np.sqrt((Y-yb)**2+(Z-(.021-.018*t**1.5))**2+np.clip(np.abs(aX-.023)-.017,0,1)**2)-.0062*(1-.35*t),.0035)      # alis tebal
    f=U(el((.034,-.006,.007),(.0125,.0105,.011)),.004)                 # pipi
    f=np.maximum(f,-el((.0185,.0065,.0225),(.0088,.0056,.0075)))       # rongga mata
    f=np.maximum(f,-el((0,-.0235,.026),(.0235,.0080,.020)))            # mulut terbuka, menggigit tepi mangkuk
    for i,(a,r) in enumerate(((-52,.0105),(-22,.0115),(6,.0120),(33,.0115),(58,.0105),(82,.0095))):      # surai ikal
        c=np.array([.041*np.cos(W(a))+.008,.004+.027*np.sin(W(a)),-.002]); d=np.hypot(aX-c[0],Y-c[1]); g=np.sqrt(d**2+((Z-c[2])*.75)**2)-r; f=smin(f,g+.0013*np.sin(d*1500+np.arctan2(Y-c[1],aX-c[0])),.0025)
    f=U(el((.050,.017,.004),(.0135,.0065,.0055)),.003)                 # telinga
    f=np.maximum(f,-(luar(m.P)-.0003)); return m.jala(f,7400)
K.tambah('kabuto_singa__lak_singa',singa())
for sg in(1,-1):
    e=CS+[sg*.0185,.0062,.0165]; K.bola('kabuto_singa__emas',e,.0070,(1.08,.74,.80),3); K.bola('kabuto_singa__lak',e+[0,-.0003,.0047],.0024,(1,1,.55),2)
    for x,h,r in((.0033,.0070,.0030),(.0092,.0070,.0029),(.0156,.0125,.0036)): K.pipa('kabuto_singa__emas',CS+np.array([[sg*x,-.0095,.0305-55*x*x*.9],[sg*x,-.0165,.0320-55*x*x*.9],[sg*x,-.0165-h,.0318-55*x*x*.9]]),[r,r,r*.35],ns=8)
    # tanduk tipis panjang di depan tanduk rusa: jalurnya dari foto
    H=np.array([[.030,.100,.110],[.062,.106,.113],[.100,.124,.108],[.129,.166,.107],[.131,.222,.105],[.115,.272,.103],[.096,.304,.103]])*[sg,1,1]; H[0]=CS+[sg*.030,.017,.004]; h=Cs(range(7),H)(np.linspace(0,6,64)); K.pipa('kabuto_singa__lak',h,np.interp(np.linspace(0,1,64),[0,.12,.6,1],[.0074,.0068,.0050,.0016]),ns=12); K.bola('kabuto_singa__lak',h[-1],.0016,(1,1,1),1)

BAHAN={'lak':dict(warna=(.085,.080,.078),logam=.25,kasar=.33),'tepi_lak':dict(warna=(.10,.094,.09),logam=.3,kasar=.36),'lak_tanduk':dict(warna=(.095,.086,.080),logam=.1,kasar=.36),'lak_singa':dict(warna=(.10,.088,.080),logam=.1,kasar=.40),
 'kulit_hitam':dict(warna=(.15,.135,.125),logam=0.,kasar=.72),'tepi_kulit_hitam':dict(warna=(.12,.108,.10),logam=0.,kasar=.6),'tali_hitam':dict(warna=(.13,.12,.125),logam=0.,kasar=.88),'emas':dict(warna=(.86,.66,.30),logam=1.,kasar=.32),'kuningan':dict(warna=(.62,.48,.25),logam=1.,kasar=.42),'rami_biru':dict(warna=(.50,.64,.68),logam=0.,kasar=.95)}
def hasil(): return K.hasil()
if __name__=='__main__':
    from glb import tulis_glb
    H=hasil(); tulis_glb(sys.argv[1],H,{n:b for n,b in BAHAN.items() if any(x.endswith('__'+n) for x in H)}); v=np.concatenate([m[0] for m in H.values()]); print({n:len(m[2]) for n,m in H.items()},'total',sum(len(m[2]) for m in H.values())); print('ukuran cm',np.round((v.max(0)-v.min(0))*100,1))
    b=np.concatenate([H[n][0] for n in H if n.startswith('kabuto_batok')]); print('mangkuk cm (lebar, tinggi, panjang)',np.round((b.max(0)-b.min(0))*100,1)); t=H['kabuto_tanduk__lak_tanduk'][0]; print('tanduk cm (bentang, tinggi)',np.round((t.max(0)-t.min(0))[:2]*100,1))
