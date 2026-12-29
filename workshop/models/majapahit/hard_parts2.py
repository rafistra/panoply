# kain, wiru, sabuk, keris -> /tmp/maja_k2.npy ; letak keris -> /tmp/maja_keris.json
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel'); from modelkit import *
from scipy.interpolate import RectBivariateSpline as Rb
from scipy.spatial import ConvexHull
k=Kaku(); Z0=-.03; PI=np.pi; gs=lambda a,s,ax=0,m='nearest':N.gaussian_filter1d(a,s,axis=ax,mode=m)
NT=360; TH=np.linspace(0,2*PI,NT,endpoint=False); YS=np.linspace(-1.16,-.38,157)
class Rad:     # jari-jari r(sudut,y) mengelilingi sumbu tegak (0,Z0)
    def __init__(s,T): s.T=T; e=12; t=np.concatenate([TH[-e:]-2*PI,TH,TH[:e]+2*PI]); s.f=Rb(t,YS,np.concatenate([T[-e:],T,T[:e]]),kx=3,ky=3,s=0)
    def __call__(s,th,y): th,y=np.broadcast_arrays(np.asarray(th,float),np.asarray(y,float)); return s.f.ev(th%(2*PI),np.clip(y,YS[0],YS[-1]))
def P3(r,th,y): r,th,y=np.broadcast_arrays(np.asarray(r,float),np.asarray(th,float),np.asarray(y,float)); return np.stack([r*np.sin(th),y,Z0+r*np.cos(th)],-1)
luar=lambda Q:(Q-[0,0,Z0])*[1,0,1]
def raster(V,F,h=.003):    # jari-jari terluar dari sebuah jala pada kisi (sudut,y)
    p=titik_permukaan(V,F,h); th=np.arctan2(p[:,0],p[:,2]-Z0)%(2*PI); r=np.hypot(p[:,0],p[:,2]-Z0); T=np.zeros((NT,len(YS))); i=(th/(2*PI)*NT).round().astype(int)%NT; j=((p[:,1]-YS[0])/(YS[1]-YS[0])).round().astype(int); q=(j>=0)&(j<len(YS)); np.maximum.at(T,(i[q],j[q]),r[q]); return N.grey_closing(np.pad(T,((9,9),(0,0)),mode='wrap'),(5,3))[9:-9]
def cembung(T,ya,yb):   # sabuk yang tegang: lambung cembung per irisan
    o=T.copy()
    for j in np.where((YS>ya-.01)&(YS<yb+.01))[0]:
        p=np.stack([T[:,j]*np.sin(TH),T[:,j]*np.cos(TH)],1); H=p[ConvexHull(p).vertices]; a,b=H,np.roll(H,-1,0); u=np.stack([np.sin(TH),np.cos(TH)],1); e=b-a; den=u[:,None,0]*e[None,:,1]-u[:,None,1]*e[None,:,0]; den=np.where(abs(den)<1e-12,1e-12,den); s=(a[:,0]*e[:,1]-a[:,1]*e[:,0])[None]/den; w=(a[None,:,0]*u[:,None,1]-a[None,:,1]*u[:,None,0])/den; o[:,j]=np.where((s>0)&(w>=-1e-6)&(w<=1+1e-6),s,0).max(1)
    return o
# ---- celemek cawat (ujung kain cawat di depan dan belakang) ----
Q=np.load('/tmp/maja_medan.npz'); h=float(Q['h']); lo=Q['lo']; dT=Q['dT']
dt=lambda p:N.map_coordinates(dT,((np.asarray(p,float)-lo)/h).reshape(-1,3).T,order=1,mode='nearest').reshape(np.asarray(p).shape[:-1])
rs=np.arange(.02,.34,.002); y_,t_=np.meshgrid(YS,TH); q=P3(rs[None,None,:],t_[...,None],y_[...,None]); d=dt(q)
def hull(of,dy=0):        # lambung cembung tiap irisan: kain tertarik lurus menjembatani lekuk
    T=np.zeros((NT,len(YS))); 
    for j in range(len(YS)):
        i,m=np.where(d[:,j]<of); r=np.zeros(NT); np.maximum.at(r,i,rs[m]); p=np.stack([r*np.sin(TH),r*np.cos(TH)],1)[r>0]; H=p[ConvexHull(p).vertices]; a=H; b=np.roll(H,-1,0); u=np.stack([np.sin(TH),np.cos(TH)],1); e=b-a; den=u[:,None,0]*e[None,:,1]-u[:,None,1]*e[None,:,0]; s=(a[:,0]*e[:,1]-a[:,1]*e[:,0])[None]/np.where(abs(den)<1e-12,1e-12,den); w=(a[None,:,0]*u[:,None,1]-a[None,:,1]*u[:,None,0])/np.where(abs(den)<1e-12,1e-12,den); ok=(s>0)&(w>=-1e-6)&(w<=1+1e-6); T[:,j]=np.where(ok,s,0).max(1)
    return T
H0=hull(.0105); R0=gs(gs(H0,2.5,0,'wrap'),1.5,1); R0=np.maximum(R0,H0-.0005)
def jatuh(T,m):            # turun dari atas ke bawah: menyempit paling banyak m meter per meter
    T=T.copy(); dy=YS[1]-YS[0]
    for j in range(len(YS)-2,-1,-1):
        if YS[j]<-.70: T[:,j]=np.maximum(T[:,j],T[:,j+1]-m*dy)
    return T
ap=Rad(gs(jatuh(R0,.55),2,1))
for t0,yb,nm in((0,-.93,'depan'),(PI,-.90,'belakang')):
    us=np.linspace(-1,1,29); vs=np.linspace(0,1,22); lb=lambda v:.052+.022*np.clip(v*3,0,1)
    def S(U,V,t0=t0,yb=yb): y=-.628+(yb+.628)*V-.004*np.cos(U*5); r=ap(t0,y); x=U*lb(V)*(1 if t0==0 else -1); th=t0+x/r; return P3(ap(th,y)+.0015+.0042*(1+np.cos(U*PI*3))*np.clip(V*2.2,.15,1)*(.6+.4*V)-.0015,th,y)
    k.lembar('cawat__katun',S,us,vs,0.,.0022,luar)
celemek=raster(*[k.hasil()['cawat__katun'][i] for i in(0,2)])
# ---- kain: melilit sedikit lebih dari satu putaran, jatuh sampai atas lutut ----
R1=np.maximum(R0,celemek+.0010*(celemek>0)); R1=cembung(R1,-1.16,-.40); R1=jatuh(R1,.05); R1=np.maximum(gs(gs(R1,3,0,'wrap'),2.5,1),R1-.001)
YA,YB=-.574,-1.075; rg=np.random.default_rng(11); ph=rg.uniform(0,6.28,8)
def lipat(th,y):
    s=np.clip((-.63-y)/.40,0,1)**.8; lk=np.abs(((th+PI)%(2*PI))-PI); jaga=ss((lk-.30)/.35); a=.0180*s
    tg_=((np.asarray(th)+PI)%(2*PI))-PI; dl=np.hypot(tg_*.17,-.60-y); am=np.arctan2(tg_*.17,np.maximum(-.60-y,1e-4)); dep=1-ss((lk-1.15)/.7); tarik=dep*jaga*ss((dl-.05)/.10)*(.0075*(.5+.5*np.sin(15*am+.6*np.sign(tg_)))**1.4)      # lipatan tegang memancar dari simpul
    tajam=lambda q:(.5+.5*np.sin(q))**2.0
    return .0028+tarik+a*1.25*jaga*(1-.45*dep)*tajam(13*th+ph[0]+1.6*np.sin(2*th+ph[1])+.5*np.sin(9*y+th))+a*.65*jaga*(1-.3*dep)*tajam(22*th+ph[2]+2.*np.sin(3*th)+.6*np.sin(7*y))+.0016*(1+np.sin(26*y+5*np.sin(th+ph[3])))*ss((-.63-y)/.05)*ss((y+.92)/.15)*.7+.005*s**1.6
K1=Rad(R1); Rk=lambda th,y:K1(th,y)+lipat(th,y)
T0=.10; TT=2*PI*1.10     # mulai di kanan garis tengah, ujung luar berakhir di kiri depan
kel=lambda th:YB+.010*np.sin(th-.3)+.034*np.exp(-((((np.asarray(th)+PI)%(2*PI))-PI)/.75)**2)+.006*np.sin(5*np.asarray(th)+1)
arc=np.interp(np.linspace(0,TT,400),np.linspace(0,TT,400),np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P3(Rk(T0+np.linspace(0,TT,400),-.85),T0+np.linspace(0,TT,400),-.85),axis=0),axis=1))])); ua=np.linspace(0,TT,400)
def Sk(U,V): y=YA+(kel(T0+U)-YA)*V; return P3(Rk(T0+U,y)+.0036*ss((U-(TT-2*PI*.10-.55))/.45),T0+U,y)
us=np.linspace(0,TT,280); vs=np.linspace(0,1,23); UB=.24
k.lembar('kain__tenun',Sk,us,vs,0.,.0018,luar,lambda U,V:np.stack([np.interp(U,ua,arc)/UB,.004+.992*V],-1))
# bayangan lembut di lekuk lipatan (warna titik)
_t,_y=np.meshgrid(TH,YS,indexing='ij'); _l=lipat(_t,_y); _a=N.minimum_filter(_l,(31,1),mode=('wrap','nearest')); _b=N.maximum_filter(_l,(31,1),mode=('wrap','nearest')); _f=gs((_l-_a)/np.maximum(_b-_a,.0015),1.2,0,'wrap')
_g=Rad(np.clip(1-.62*(1-_f)**1.3*np.clip((_b-_a)/.012,0,1)*ss((-.70-_y)/.14),.3,1))
for i,(v_,n_,f_,uv_,c_) in enumerate(k.Z['kain__tenun']): k.Z['kain__tenun'][i]=(v_,n_,f_,uv_,np.repeat(_g(np.arctan2(v_[:,0],v_[:,2]-Z0),v_[:,1])[:,None],3,1))
def isi_bawah(T):
    T=T.copy()
    for j in range(len(YS)-2,-1,-1):
        if YS[j]<-.70: T[:,j]=np.maximum(T[:,j],T[:,j+1]-.001) if YS[j]>-1.05 else np.where(T[:,j]<T[:,j+1]-.004,T[:,j+1]+.0002,T[:,j])
    return T
RK=isi_bawah(raster(*[k.hasil()['kain__tenun'][i] for i in(0,2)])); RKs=Rad(np.maximum(gs(RK,1.2,0,'wrap'),RK-.0008))
# ---- wiru: lipatan pipih bertumpuk di depan ----
np_=7; TC=.0
def lintasan(sk):   # penampang zigzag satu susun wiru: x melintang, z tebal
    X=[];Z=[]; x=0.
    for i in range(np_): X+=[x,x+.026]; Z+=[.0,.0]; x+=.0095*sk
    X=np.array(X); return X-X.max()/2
npt=9
def penampang(sk):
    x=lintasan(sk); P=[]; z=0
    for i in range(len(x)-1):
        zi=(i//2)*.0021+(.0012 if i%2 else 0); t=np.linspace(0,1,npt)[:-1]; P.append(np.stack([x[i]+(x[i+1]-x[i])*t,zi+(.0021+0*t)*t*(1 if i%2 else .55)],1))
    P=np.concatenate(P+[np.array([[x[-1],(np_-1)*.0021+.0012]])]); return gs(P,1.1)
sks=np.linspace(.55,1.9,12); PN=np.stack([penampang(s) for s in sks]); from scipy.interpolate import RegularGridInterpolator as Rg
fp=Rg((sks,np.linspace(0,1,PN.shape[1])),PN,bounds_error=False,fill_value=None); yw=lambda V:-.580+(-1.108+.580)*V
def Sw(U,V): sk=.62+1.15*np.clip(V,0,1)**1.25; q=fp(np.stack([sk,np.clip(U,0,1)],-1)); y=yw(V)-.010*(U-.5); x=q[...,0]*(.86+.22*V); r=RKs(TC,y); th=TC+x/r; b=np.maximum(RKs(th,y),RKs(TC,y)*.985); return P3(b+.0012+q[...,1]*(1+.9*V),th,y)
nu=PN.shape[1]*1; us=np.linspace(0,1,nu); lp=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(PN[6],axis=0),axis=1))]); k.lembar('kain__tenun',Sw,us,np.linspace(0,1,26),0.,.0011,luar,lambda U,V:np.stack([(np.interp(U,us,lp)+.03)/UB,.004+.992*V],-1))
kn=k.hasil()['kain__tenun']; RK2=isi_bawah(raster(kn[0],kn[2])); np.save('/tmp/maja_RK.npy',RK2)
# ================= keris: ruang lokal, Y = pangkal bilah ke ujung (sarung), hulu di y<0 =================
LB=.335; yb=np.concatenate([np.linspace(0,.03,5),np.linspace(.045,LB*.80,16),LB*(1-.20*np.linspace(1,0,12)[1:]**1.25)]); tb=yb/LB
wk=np.interp(tb,[0,.045,.10,.20,.55,.80,.93,1],[.0330,.0215,.0150,.0125,.0112,.0098,.0060,.0004]); wg=np.interp(tb,[0,.045,.10,.20,.55,.80,.93,1],[.0210,.0165,.0135,.0122,.0112,.0098,.0060,.0004]); wk,wg=[np.maximum(gs(a,.8),.0004) for a in(wk,wg)]
q=np.linspace(-1,1,13); te=.0034*(1-.45*tb)*np.clip(np.minimum(wk,wg)/.006,.05,1)
S=np.stack([np.where(q[None]>0,wk[:,None]*q,wg[:,None]*q),np.repeat(yb[:,None],13,1),te[:,None]*(1-np.abs(q)[None]**1.35)],-1); uv=np.stack([.5+S[...,0]/.066,S[...,1]/.264],-1).reshape(-1,2)
for sg in(1,-1): m=kisi(S*[1,1,sg]); m=m if m[1][:,2].sum()*sg>0 else (m[0],-m[1],m[2][:,::-1]); k.tambah('keris__pamor',(*m,uv))
ug=np.linspace(-1,1,17); S=[]   # ganja: palang pangkal, ekornya menipis
for z in(1,-1):
    G=np.stack([np.stack([np.where(ug>0,.0375*ug,.0235*ug),np.full(17,yy)+.0022*ug**2*(1 if yy<0 else 0),z*te0*np.clip(1.08-np.abs(ug)**3,0.12,1)],-1) for yy,te0 in((-.0075,.0036),(-.0070,.0046),(.0008,.0044),(.0012,.0036))]); m=kisi(G); m=m if m[1][:,2].sum()*z>0 else (m[0],-m[1],m[2][:,::-1]); k.tambah('keris__pamor',(*m,np.stack([.5+G[...,0]/.075,G[...,1]/.1+.3],-1).reshape(-1,2)))
k.loft('keris__pamor',np.array([-.0075,-.008]),0.007,np.array([.022,.018]),np.array([.0040,.0036]),16)
yy=np.array([-.0215,-.0205,-.018,-.0150,-.0120,-.0085,-.0078]); k.loft('keris__emas',yy,.002,[.0060,.0088,.0100,.0088,.0106,.0090,.0070],[.0060,.0084,.0094,.0084,.0100,.0086,.0066],20)
yh=np.linspace(-.118,-.020,40); t=(yh+.118)/.098; xh=.002+.018*(1-t)**2.0; wh=np.interp(t,[0,.03,.12,.25,.42,.62,.85,1],[.004,.0115,.0165,.0165,.0132,.0112,.0108,.0088]); wh[0]=.0015; k.loft('keris__tanduk',yh,xh,gs(wh,1),gs(wh,1)*np.interp(t,[0,.3,1],[.80,.84,.95]),22,2.2)
for a in(.30,.36,.80): y0=-.118+.098*a; k.loft('keris__tanduk',y0+np.array([-.0014,-.0007,.0007,.0014]),np.interp(y0,yh,xh),np.interp(y0,yh,wh)+[-.0005,.0010,.0010,-.0005],(np.interp(y0,yh,wh)*.87+[-.0005,.0010,.0010,-.0005]),22,2.2)
# sarung: kepala kayu (warangka) dan batangnya (gandar)
yg=np.concatenate([np.linspace(.012,LB+.010,26),[LB+.014]]); wgd=np.interp(yg,[.012,.05,.12,LB*.9,LB+.004,LB+.010,LB+.014],[.0250,.0205,.0175,.0140,.0125,.0100,.0060]); tgd=np.interp(yg,[.012,.12,LB*.9,LB+.010,LB+.014],[.0112,.0104,.0086,.0066,.0035]); k.loft('warangka__kayu',yg,0.,wgd,tgd,26,2.4)
u=np.linspace(-1,1,41); xs=np.where(u>0,.066*u,.050*u)+.004; yt=-.0060+.0*u-.020*np.clip(np.abs(u)-.45,0,1)**1.6*np.where(u>0,1.5,1.2); yl=.034-.034*np.abs(u)**2.3+yt*np.abs(u)**2.3*.72+.0*u; tt=.0140*np.clip(1-np.abs(u)**4*.75,.18,1)
S=[]; a=np.arange(16)*2*PI/16
for i in range(41): c=np.array([xs[i],(yt[i]+yl[i])/2,0]); hy=max((yl[i]-yt[i])/2,.0018); S.append(c+np.stack([0*a,hy*np.sign(np.sin(a))*np.abs(np.sin(a))**.7,tt[i]*np.sign(np.cos(a))*np.abs(np.cos(a))**.8],1))
S=np.array(S); m=luarkan(kisi(S,True)); k.tambah('warangka__kayu',m)
for e in(0,-1): r_=np.vstack([S[e],S[e].mean(0)]); i=np.arange(16); f=np.stack([i,(i+1)%16,np.full(16,16)],1); sg=np.sign(u[e]); fn=np.cross(r_[f[0,1]]-r_[f[0,0]],r_[f[0,2]]-r_[f[0,0]]); k.tambah('warangka__kayu',(r_,np.tile([sg,0,0.],(17,1)),f if fn[0]*sg>0 else f[:,::-1]))
for y0,w in((.052,.0035),(.300,.0035)): yy=y0+np.array([-w,-w+.0008,w-.0008,w]); k.loft('warangka__emas',yy,0.,np.interp(yy,yg,wgd)+[.0004,.0018,.0018,.0004],np.interp(yy,yg,tgd)+[.0004,.0018,.0018,.0004],26,2.4)
# ---- letak keris: terselip miring di sabuk belakang, hulu ke kanan ----
Zk=k.hasil(); gd=np.concatenate([Zk[n][0] for n in Zk if n.startswith('warangka')]); hl=np.concatenate([Zk[n][0] for n in Zk if n.startswith('keris')]); gd=gd[::4]; hl=hl[hl[:,1]<0][::4]; al=np.concatenate([gd,hl]); RKb=Rad(np.maximum(gs(RK2,2,0,'wrap'),RK2)); zb=None
K1_=np.load('/tmp/maja_k1.npy',allow_pickle=True).item(); L1_=np.load('/tmp/maja_kain.npy',allow_pickle=True).item(); ZR=np.maximum.reduce([H0-.0095]+[raster(m[0],m[2]) for m in(K1_['zirah__lempeng'],K1_['zirah__kerang'],K1_['zirah__tepi'],K1_['zirah__lidah'],L1_['zirah__kulit'])]); ZR=N.maximum_filter(ZR,(5,3),mode=('wrap','nearest')); RZ=Rad(gs(ZR,1,0,'wrap'))
punggung=lambda p:np.where(p[:,1]>-.575,RZ(np.arctan2(p[:,0],p[:,2]-Z0),p[:,1])+.0010,RKb(np.arctan2(p[:,0],p[:,2]-Z0),p[:,1])+.0005)
dbg=[]
for tilt in W([44,46]):
  for y0k in(-.538,-.545):
    for cd in W(np.arange(-4,24,2)):            # kemiringan ujung menjauhi badan
        for x0 in(-.035,-.028,-.020):
            ar=np.array([np.sin(tilt)*np.cos(cd),-np.cos(tilt)*np.cos(cd),-np.sin(cd)]); zz=u_(np.array([0,0,-1.])-ar*(-ar[2])); R=np.stack([np.cross(ar,zz),ar,zz],1); p=al@R.T+[x0,y0k,-.03]; s=np.arange(.05,.19,.003); g_=np.stack([np.hypot(p[:,0],p[:,2]-Z0-z_)-punggung(p-[0,0,z_]) for z_ in s],1); ok=g_.min(0)>0; 
            if not ok.any(): continue
            i=np.argmax(ok); gg=g_[:len(gd),i]; b=gg[np.abs(gd[:,1]-.09)<.05].mean()+.7*gg[gd[:,1]<.03].mean()+.3*gg[gd[:,1]>.25].mean()
            dbg.append((round(b*1000,1),np.degrees([tilt,cd]).round().tolist(),x0,round(s[i],3)))
            if zb is None or b<zb[0]: zb=(b,R,np.array([x0,y0k,-.03-s[i]]),np.degrees([tilt,cd]))
print(sorted(dbg)[:4],sorted(dbg)[-4:]); _,RKR,TKR,inf=zb; print('keris miring',inf.round(),'letak',TKR.round(3),'renggang mm',round(zb[0]*1000,1)); json.dump({'R':RKR.tolist(),'T':TKR.tolist()},open('/tmp/maja_keris.json','w'))
def gerakkan(nm):
    for i,(v_,n_,f_,uv_,c_) in enumerate(k.Z[nm]): k.Z[nm][i]=(v_@RKR.T+TKR,n_@RKR.T,f_,uv_,c_)
for n in('warangka__kayu','warangka__emas'): gerakkan(n)
wr=np.concatenate([k.hasil()[n][0] for n in('warangka__kayu','warangka__emas')]); wf=[];o_=0
for n in('warangka__kayu','warangka__emas'): m=k.hasil()[n]; wf.append(m[2]+o_); o_+=len(m[0])
RW=raster(wr,np.concatenate(wf))
# ================= sabuk =================
def lilitan(T,w=41): return N.grey_closing(np.pad(T,((90,90),(0,0)),mode='wrap'),(w,1))[90:-90]
YC=-.602; HS=.050; dasar=RK2.copy(); jt=np.where(YS>-.580)[0]; dasar[:,jt]=np.maximum(dasar[:,jt],dasar[:,[jt[0]-1]]-.0025)
sab=cembung(np.maximum(dasar,RW),YC-HS,YC+HS); sab=np.maximum(gs(sab,2.,1),sab); RS_=Rad(gs(sab,1.5,0,'wrap')+.0008)
def alur(th,v): return .0022+.0040*np.abs(np.sin(PI*(v*1.55+.10*np.sin(th*2+1)+.35)))**.8-.0030*np.abs(v)**4
yt_=lambda th,v:YC+HS*v+.006*np.sin(th-1.2)
_q=wr[np.abs(wr[:,1]+.562)<.012]; TKs=float(np.arctan2(_q[:,0].mean(),_q[:,2].mean()-Z0)%(2*PI)); print('keris menembus sabuk di sudut',round(np.degrees(TKs)))
_g=k.hasil()['warangka__kayu']; _l=(_g[0]-TKR)@RKR; _f=_g[2][(_l[_g[2]][...,1]>.036).all(1)]; _rg=N.grey_dilation(raster(_g[0],_f),(11,7),mode=('wrap','nearest')); _ku=np.where(H0>0,H0,.12)-.0105; RGs=Rad(gs(gs(np.maximum(_rg,_ku),4,0,'wrap'),2.0,1)+.0025*(gs((_rg>0).astype(float),5,0,'wrap')))
KU=Rad(gs(np.where(H0>0,H0,.12),2,0,'wrap')-.0105)
def Ss(U,V): y=yt_(U,V); r=RS_(U,y)+alur(U,V); w=ss((V-.66)/.34); return P3(r*(1-w)+np.maximum(KU(U,y)+.0030,RGs(U,y)+.0030)*w,U,y)
t=np.linspace(0,2*PI,151); La=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(Ss(t,0*t),axis=0),axis=1))]); k.lembar('sabuk__sabuk',Ss,t,np.linspace(-1,1,21),0.,.0022,luar,lambda U,V:np.stack([np.interp(U,t,La)/.12,V*.5+.5],-1))
sk=k.hasil()['sabuk__sabuk']; RSl=raster(sk[0],sk[2]); LUAR=np.maximum(RK2,RSl); Lh=N.maximum_filter(np.pad(LUAR,((9,9),(0,0)),mode='wrap'),(5,3))[9:-9]; Lh=np.maximum(gs(gs(Lh,2.0,0,'wrap'),1.5,1),LUAR+.0004); RL=Rad(Lh)
# simpul depan
tk=.05; nk=np.array([np.sin(tk),0,np.cos(tk)]); kk_=np.array([np.cos(tk),0,-np.sin(tk)]); ck=P3(RSl[int(tk/(2*PI)*NT),np.argmin(abs(YS-YC))]+.010,tk,YC-.004)
a=np.linspace(0,2*PI,41); b=np.linspace(-PI/2,PI/2,17)
def Sn(A,B_): r=1+.07*np.sin(A*5+B_*2); return ck+(np.cos(B_)*np.cos(A)*.0330*r)[...,None]*kk_+(np.cos(B_)*np.sin(A)*.0270*r)[...,None]*np.array([0,1.,0])+(np.sin(B_)*.0165)[...,None]*nk
S=Sn(*np.meshgrid(a,b,indexing='ij')); m=luarkan(kisi(S),ck); k.tambah('sabuk__sabuk',(*m,np.stack(np.meshgrid(a/6.28*1.0,.3+.4*(b/PI+.5),indexing='ij'),-1).reshape(-1,2)))
# lidah simpul: lipatan kain lebar yang keluar dari simpul dan jatuh pendek, ujungnya membulat (relief Krishnayana)
def permuk(x,y,of): r=RL(tk,y); th=tk+x/r; return P3(RL(th,y)+of,th,y)
def Slid(U,V): w=np.interp(V,[0,.18,.55],[.017,.029,.034])*np.sqrt(np.clip(1-(np.clip(V-.70,0,.297)/.302)**2.2,0,1)); y=YC-.014-.142*V-.004*(1-U**2)*V; return permuk(U*w+.002*V,y,.0125+.0065*np.abs(np.cos(U*PI*1.5))**.8*(1-.55*V)+.006*np.sin(np.clip(V,0,1)*PI)*(1-U**2)-.004*V)
us=np.linspace(-1,1,31); vs=np.linspace(0,1,24); k.lembar('sabuk__sabuk',Slid,us,vs,0.,.0024,luar,lambda U,V:np.stack([V*1.2,.14+.72*(U*.5+.5)],-1))
# ujung sabuk: dua lembar jatuh di depan
for x0,x1,yb_,wd,of in((.010,.034,-.905,.026,.0026),(-.006,-.030,-.862,.025,.0026)):
    def Su(U,V,x0=x0,x1=x1,yb_=yb_,wd=wd,of=of): y=YC-.016+(yb_-YC+.016)*V; w=wd*(.42+.58*np.clip(V*2.6,0,1)**.8); x=x0+(x1-x0)*V+U*w; f=.0032*(1+np.cos(U*PI*2.2+x0*90))*(1.15-.5*V); return permuk(x,y,of+f+.010*np.clip(1-V*6,0,1))
    us=np.linspace(-1,1,25); vs=np.linspace(0,1,34); L=abs(yb_-YC); k.lembar('sabuk__sabuk',Su,us,vs,0.,.0018,luar,lambda U,V,L=L:np.stack([V*L/.12,U*.5+.5],-1))
    for u0 in np.linspace(-.96,.96,17): p0=Su(np.array(u0),np.array(.997))+0; n_=u_(luar(p0)); L_=.030+.004*np.sin(u0*40); q=np.stack([p0+n_*.0009+np.array([.0015*np.sin(u0*30+j),-L_*j/5,0]) for j in range(6)]); k.pipa('sabuk__rumbai',q,np.linspace(.0014,.0011,6),ns=5)
# selempang pinggul: lengkung kain di kiri dan kanan
for sg in(1,-1):
    a0,a1=tk+sg*.20,sg*1.80; sag=.150
    def Sg(U,V,sg=sg,a0=a0,a1=a1): th=a0+(a1-a0)*U; b=np.clip(np.sin(PI*U),0,1)**.75; w=.012+.030*b; y=YC-.040-sag*b*(1-.12*U)+V*w; return P3(RL(th,y)+.0008+.0055*np.abs(np.cos(V*PI*1.5+.5*np.sin(U*3)))**.9*(.4+.6*b),th,y)
    s=np.linspace(0,1,52); ls=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(Sg(s,0*s),axis=0),axis=1))]); k.lembar('sabuk__sabuk',Sg,s,np.linspace(-1,1,17),0.,.0018,luar,lambda U,V,ls=ls:np.stack([np.interp(U,np.linspace(0,1,52),ls)/.12,V*.5+.5],-1))
np.save('/tmp/maja_k2.npy',np.array(k.hasil(),dtype=object),allow_pickle=True); print({n:len(m[2]) for n,m in k.hasil().items()})
