# bagian kaku ō-yoroi: pelat bersisik, kulit bermotif, tepi emas, helm, tachi, ebira, busur -> sam_zirah.npy
import numpy as np, trimesh
from scipy import ndimage as N
from senjata import kisi,nor,gab as gab3
M=np.load('sam_medan.npz'); hit,lo,h=M['hit'],M['lo'],float(M['h'])
NK=.030
at=lambda p:N.map_coordinates(hit,((np.asarray(p)+[0,NK,0]-lo)/h).reshape(-1,3).T,order=1,mode='constant',cval=.2).reshape(np.asarray(p).shape[:-1])
Z={}; EX={}
u_=lambda a:a/np.linalg.norm(a,axis=-1,keepdims=True)
def tambah(nm,m):   # m: v,n,f,uv,col
    v,n,f=m[:3]; uv=m[3] if len(m)>3 and m[3] is not None else np.zeros((len(v),2)); c=m[4] if len(m)>4 and m[4] is not None else np.ones((len(v),3)); Z.setdefault(nm,[]).append((v,n,f,uv,c))
def rapikan():
    o={}
    for n,L in Z.items():
        k=0;F=[]
        for m in L: F.append(m[2]+k); k+=len(m[0])
        o[n]=tuple(np.concatenate([m[i] for m in L]) for i in(0,1))+(np.concatenate(F),)+tuple(np.concatenate([m[i] for m in L]) for i in(3,4))
    return o
lin=lambda hx:np.array([(c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4) for c in[(hx>>s&255)/255 for s in(16,8,0)]])
HT,HM=lin(0x2f6238),lin(0xdde6c6)          # moegi nioi: hijau tua di atas, memudar ke bawah
STP=np.array([[(c>>q&255)/255 for q in(16,8,0)] for c in(0x24522c,0x47793a,0x7ea04e,0xb9c987,0xe6e9c9)])
def lace(k,n): t=np.clip(k/max(n-1,1),0,1); c=np.array([np.interp(t,[0,.35,.62,.85,1],STP[:,i]) for i in range(3)]); return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def normal(S,U,V):
    e=1e-3; a=S(U+e,V)-S(U-e,V); b=S(U,V+e)-S(U,V-e); return u_(np.cross(a,b))
def lembar(S,us,vs,off,teb,uvd,uvb,col=None,rujuk=None):   # lembar tebal; off(v) jarak dari S; rujuk: arah luar
    U,V=np.meshgrid(us,vs,indexing='ij'); Q=S(U,V); n=normal(S,U,V)
    if (n*rujuk(Q)).sum()<0: n=-n
    o=off(V) if callable(off) else off; A=Q+n*(np.asarray(o)[...,None]+teb if np.ndim(o) else o+teb); B=Q+n*(np.asarray(o)[...,None] if np.ndim(o) else o); L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(A[:,len(vs)//2],axis=0),axis=1))])
    def pas(G,nr): m=kisi(G); return m if (m[1].reshape(G.shape)*nr).sum()>0 else (m[0],-m[1],m[2][:,::-1])
    c=lambda k:None if col is None else np.tile(col,(k,1)); w,hh=U.shape
    uv=uvd(np.repeat(L[:,None],hh,1),V).reshape(-1,2); f=pas(A,n); b=pas(B,-n); kc=lambda a_,b_:(uvb+.008*np.stack(np.meshgrid(np.linspace(-1,1,a_),np.linspace(-1,1,b_),indexing='ij'),-1)).reshape(-1,2); ub=kc(w,hh); yield (*f,uv,c(w*hh)); yield (*b,ub,c(w*hh))
    dv=u_(S(U,V+1e-3)-S(U,V-1e-3)); du=u_(S(U+1e-3,V)-S(U-1e-3,V))
    for G,nr in((np.stack([A[:,0],B[:,0]],1),-np.stack([dv[:,0]]*2,1)),(np.stack([A[:,-1],B[:,-1]],1),np.stack([dv[:,-1]]*2,1)),(np.stack([A[0],B[0]],1),-np.stack([du[0]]*2,1)),(np.stack([A[-1],B[-1]],1),np.stack([du[-1]]*2,1))):
        m=pas(G,nr); yield (*m,kc(G.shape[0],2),c(len(m[0])))
UB=np.array([.5,.985]); PX=.060
def baris(nm,S,u0,u1,H,rujuk,nu=40,hishi=True,k0=0,nt=None,base=0.):   # H: batas tinggi tiap baris (dalam parameter v)
    n=len(H)-1
    for k in range(n):
        a,b=H[k],H[k+1]; t=(b-a); us=lambda:np.linspace(u0(a) if callable(u0) else u0,u1(a) if callable(u1) else u1,nu); vs=np.linspace(a,b+t*.10*(k<n-1),5); last=hishi and k==n-1
        off=lambda V,a=a,t=t:base+.0060*(1-np.clip((V-a)/t,0,1)); uvd=lambda L,V,a=a,t=t,last=last:np.stack([L/PX,np.clip((V-a)/t,0,1)*.488+(.506 if last else .004)],-1)
        for m in lembar(S,us(),vs,off,.0040,uvd,UB,np.ones(3) if last else lace(k+k0,nt or n),rujuk): tambah(nm+'__sane',m)
def kulit(nm,S,us,vs,off,teb,rujuk,sk=.16):
    uvd=lambda L,V:np.stack([(L-L[-1:].mean()/2)/sk,V*0+np.linspace(0,1,V.shape[1])[None]*tinggi/sk],-1)
    U,V=np.meshgrid(us,vs,indexing='ij'); q=S(U,V); tinggi=np.linalg.norm(np.diff(q[len(us)//2],axis=0),axis=1).sum()
    for m in lembar(S,us,vs,off,teb,uvd,np.array([.125,.293]),None,rujuk): tambah(nm+'__egawa',m)
def pipa(nm,p,r,tutup=False,ns=8,mat='emas'):
    p=np.asarray(p,float); t=np.roll(p,-1,0)-np.roll(p,1,0) if tutup else np.gradient(p,axis=0); t=u_(t); a=np.cross(t[0],[.31,.87,.38]); a=a/np.linalg.norm(a); fr=[]
    for i in range(len(p)): a=a-t[i]*(a@t[i]); a/=np.linalg.norm(a); fr.append((a,np.cross(t[i],a)))
    ph=np.arange(ns)*2*np.pi/ns; R=np.broadcast_to(np.asarray(r,float),(len(p),)); S=np.stack([p[i]+R[i]*(np.cos(ph)[:,None]*fr[i][0]+np.sin(ph)[:,None]*fr[i][1]) for i in range(len(p))])
    if tutup: S=np.concatenate([S,S[:1]])
    v,n,f=kisi(S,True); c=np.repeat(np.concatenate([p,p[:1]]) if tutup else p,ns,0)
    if ((v-c)*n).sum()<0: n,f=-n,f[:,::-1]
    tambah(f'{nm}__{mat}',(v,n,f))
def bingkai(nm,S,us,vs,off,r=.0026,rujuk=None):
    P=np.concatenate([np.stack([us,us*0+vs[0]],1),np.stack([vs*0+us[-1],vs],1)[1:],np.stack([us,us*0+vs[-1]],1)[::-1][1:],np.stack([vs*0+us[0],vs],1)[::-1][1:-1]]); q=S(P[:,0],P[:,1]); n=normal(S,P[:,0],P[:,1]); n=n if (n*rujuk(q)).sum()>0 else -n; pipa(nm,q+n*off,r,True)
def bola(nm,c,r,mat='emas',sk=(1,1,1),sub=1): s=trimesh.creation.icosphere(subdivisions=sub); v=np.array(s.vertices)*np.array(sk)*r; tambah(f'{nm}__{mat}',(v+c,np.array(s.vertices),np.array(s.faces)))
KN=np.load('sam_kain.npy',allow_pickle=True).item(); KN={n:(np.asarray(m[0])-[0,NK,0],)+tuple(m[1:]) for n,m in KN.items()}; LM=np.load('lapis2_male.npy',allow_pickle=True)[0]['manekin']
from scipy.interpolate import CubicSpline as Cs
def grad(p): e=.004; return u_(np.stack([at(p+np.eye(3)[i]*e)-at(p-np.eye(3)[i]*e) for i in range(3)],-1)+1e-9)
def rebah(P,g,n=60):   # tali yang berbaring di permukaan badan: ujung tetap, tengahnya ditempelkan
    p=Cs(np.arange(len(P)),np.array(P,float))(np.linspace(0,len(P)-1,n)); w=np.clip(np.minimum(np.arange(n),np.arange(n)[::-1])/6,0,1)[:,None]
    for _ in range(12): p=p+grad(p)*(g-at(p))[:,None]*w*.8; p[1:-1]=(p[1:-1]*2+p[:-2]+p[2:])/4
    p=np.where((at(p)<g)[:,None]&(w>.5),p+grad(p)*(g-at(p))[:,None],p); return p
def semua(*aw): return np.concatenate([m[0] for n in Z if n.startswith(aw) for m in Z[n]])
def celah(A,B,k,s,sel=.010):   # jarak terkecil A terhadap B searah sumbu k (s=arah keluar), dibandingkan per petak
    o=[i for i in range(3) if i!=k]; q=lambda V,d:np.round(V[:,o]/sel).astype(int)+d; T={}
    for a,b in((i,j) for i in(-1,0,1) for j in(-1,0,1)):
        for u,v in zip(map(tuple,q(B,np.array([a,b]))),B[:,k]*s): T[u]=max(T.get(u,-9),v)
    return min((v-T[u] for u,v in zip(map(tuple,q(A,0)),A[:,k]*s) if u in T),default=0)
keluar=lambda c:(lambda Q:Q-np.array(c))
# ================= badan zirah (dō) =================
W=np.radians
ys=np.linspace(-.20,-.66,47); rs=np.arange(.02,.34,.002)
def tepi(y,th): p=np.stack([rs*np.sin(th),rs*0+y,-.02+rs*np.cos(th)],1); f=at(p); i=np.where(f>0)[0]; return rs[i[0]] if len(i) else rs[-1]
zf=np.array([max(tepi(y,W(t))*np.cos(W(t)) for t in(-24,-12,0,12,24)) for y in ys]); zb=np.array([max(tepi(y,W(180+t))*np.cos(W(t))*(1 if abs(t)<30 else 1.04) for t in(-44,-36,-24,-12,0,12,24,36,44) if abs(t)<30 or y>-.40) for y in ys]); zb=np.minimum(zb,.150); xs_=np.array([max(tepi(y,W(90+t))*np.cos(W(t)) for t in(-16,0,16)) if -.60<y<-.52 else 0 for y in ys]); xs_=np.minimum(xs_,.200)
print('lebar',xs_.max().round(3),'depan',zf.max().round(3),'belakang',zb.max().round(3))
g1=lambda a,s=3:N.gaussian_filter1d(a,s,mode='nearest'); zf2=g1(np.maximum(zf+.014,(zf.max()+.014)*np.clip(1-(ys+.40)*1.1,0,1))); zb2=g1(np.maximum(zb+.018,(zb.max()+.019)*np.clip(1-(ys+.40)*.9,0,1))); ax2=max(.190,xs_.max()+.010); print('setengah lebar',ax2)
FZ=lambda y:np.interp(-y,-ys,zf2); BZ=lambda y:np.interp(-y,-ys,zb2)
def Sdo(th,y,tambahan=0.):
    s,c=np.sin(th),np.cos(th); z_=np.where(c>=0,FZ(y),BZ(y)); n=3.0; r=1/((np.abs(s)/ax2)**n+(np.abs(c)/z_)**n)**(1/n)+tambahan; return np.stack([r*s,y+0*r,-.02+r*c],-1)
pus=keluar([0,-.45,-.02]); YT_,YB_=-.420,-.640
# empat baris pinggang: dari kanan depan, lewat kiri, sampai kanan belakang
Hn=np.linspace(YT_,YB_,5); baris('do',lambda t,y:Sdo(t,y),W(-60),W(240),Hn,lambda Q:(Q-[0,0,-.02])*[1,0,1],110,hishi=False,k0=2,nt=9)
arm=lambda y:W(np.interp(-y,[.25,.31,.42],[38,41,58]))
baris('do',lambda t,y:Sdo(t,y),lambda y:-arm(y),lambda y:arm(y),np.linspace(-.310,YT_,3),lambda Q:Q*[0,0,1],44,hishi=False,k0=0,nt=9)
baris('do',lambda t,y:Sdo(t+np.pi,y),lambda y:-arm(y),lambda y:arm(y),np.linspace(-.262,YT_,4),lambda Q:Q*[0,0,1],44,hishi=False,k0=0,nt=9)
# tsurubashiri: kulit bermotif menutup muka zirah
uf=lambda y:np.interp(-y,[.31,.42,.52,.64],[W(37),W(45),W(50),W(51)]); St=lambda a,y:Sdo(a*uf(y),y,.0105); us=np.linspace(-1,1,44); vs=np.linspace(-.312,-.634,20)
kulit('do',St,us,vs,0.,.0022,lambda Q:Q*[0,0,1]); bingkai('do',St,us,vs,.0012,.0022,lambda Q:Q*[0,0,1])
Sm=lambda a,y:Sdo(a*W(35)*(1-.16*np.clip((y+.312)/.05,0,1)),y+.010*(1-a**2)*np.clip((y+.312)/.05,0,1),.0075); vs=np.linspace(-.262,-.316,6); us=np.linspace(-1,1,30); kulit('do',Sm,us,vs,0.,.0045,lambda Q:Q*[0,0,1]); bingkai('do',Sm,us,vs,.0022,.0028,lambda Q:Q*[0,0,1])
So=lambda a,y:Sdo(np.pi+a*W(40),y,.0070); vs=np.linspace(-.214,-.268,6); kulit('do',So,us,vs,0.,.0045,lambda Q:Q*[0,0,1]); bingkai('do',So,us,vs,.0022,.0028,lambda Q:Q*[0,0,1])
# tali bahu (watagami) dan pelat tegak shōji-no-ita
CW=np.array([-.300,-.020]); fE=np.pi-np.arctan2(.062,BZ(-.238)); ph_=np.linspace(np.arctan2(.012,FZ(-.292)),fE,46); bb_=np.linspace(-1,1,7); rr=np.arange(.235,.03,-.0015); WG={}
for sg in(1,-1):
    X=sg*(.103+.026*bb_); R=np.zeros((len(ph_),7))
    for i,ph in enumerate(ph_):
        for j,x in enumerate(X): f=at(np.stack([rr*0+x,CW[0]+rr*np.sin(ph),CW[1]+rr*np.cos(ph)],1)); k=np.where(f<0)[0]; R[i,j]=rr[k[0]] if len(k) else .03
    R=N.gaussian_filter1d(R,1.2,0,mode='nearest'); al=R.mean(1); be=(R*bb_).sum(1)/(bb_**2).sum(); be=g1(be,2); al=g1(al+(R-al[:,None]-be[:,None]*bb_).max(1),1.6)+.0045   # pita rata yang menumpang di pundak
    r0,r1=FZ(-.292)+.010,np.hypot(.062,BZ(-.238))+.004; k0=np.clip((ph_-ph_[0])/W(38),0,1); k1=np.clip((ph_[-1]-ph_)/W(34),0,1); hl=lambda t:t*t*(3-2*t); al=np.maximum(al,al*hl(k0)+r0*(1-hl(k0))); al=np.maximum(al,al*hl(k1)+r1*(1-hl(k1))); al=g1(al,1.2); be=be*hl(k0)*hl(k1)
    def Sw(a,b,sg=sg,al=al,be=be): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); r_=np.interp(a,ph_,al)+np.interp(a,ph_,be)*b; return np.stack([sg*(.103+.026*b),CW[0]+r_*np.sin(a),CW[1]+r_*np.cos(a)],-1)
    WG[sg]=Sw; rj=lambda Q:Q-[0,CW[0],CW[1]]*np.array([0,1,1])-Q*[1,0,0]; vs=np.linspace(-1,1,5); kulit('do',Sw,ph_,vs,0.,.0055,rj); bingkai('do',Sw,ph_,vs,.0028,.0022,rj)
    pc=W(97); b0=Sw(pc,-.72); a=np.linspace(0,np.pi,16)
    Sj=lambda t,r,sg=sg,b0=b0:np.stack([b0[0]-sg*.006*r*np.sin(t),b0[1]+.002+.058*r*np.sin(t),b0[2]+.054*r*np.cos(t)],-1); kulit('do',Sj,a,np.linspace(.02,1,5),0.,.0035,lambda Q,sg=sg:np.array([sg,0,0.])+0*Q); q=Sj(a,a*0+1.); pipa('do',np.concatenate([q,q[:1]]),.0024)
    q0=Sw(ph_[0],0.); q=np.array([q0+[0,.010,.008],[sg*.099,-.304,-.02+FZ(-.30)+.019],[sg*.090,-.324,-.02+FZ(-.32)+.020]]); pipa('do',q,.0035,mat='tali'); bola('do',q[1]+[0,0,.004],.008,'emas',(1.4,.7,.7))
# agemaki: simpul silang besar di punggung
c=np.array([0,-.285,-.02-BZ(-.285)-.017]); t=np.linspace(0,2*np.pi,60)
pipa('do',c+np.stack([.066*np.sin(t)*np.abs(np.cos(t/1.0))**.35*np.sign(1),.030*np.sin(2*t),.004*np.cos(t)],1),.0052,True,mat='tali')
for sg in(1,-1):
    q=np.linspace(0,1,14); p=c+np.stack([sg*(.004+.020*q),-.02-.185*q,-.004-.004*np.sin(q*3)],1); pipa('do',p,.0050,mat='tali'); e=p[-1]; pipa('do',np.array([e,e+[sg*.002,-.03,0],e+[sg*.003,-.075,0]]),[.007,.0095,.012],mat='tali',ns=10)
bola('do',c+[0,.034,0],.010,'emas')
# ---- rok empat panel (kusazuri) ----
ATAS={0:0.,1:np.pi/2,2:np.pi,3:-np.pi/2}; DB={0:.225,1:.274,2:.238,3:.274}; LB={0:.205,1:.170,2:.205,3:.170}
def panel(i):
    tc=ATAS[i]; d=np.array([np.sin(tc),0,np.cos(tc)]); t=np.array([np.cos(tc),0,-np.sin(tc)]); w=W(47) if i%2==0 else W(38)
    def S(a,v):
        y=-.688-.360*v; A=Sdo(tc+a*w,np.full(np.shape(a+v),-.64),.002); B=d*(DB[i]-.030*np.abs(a)[...,None]**2.4 if np.ndim(a) else DB[i]-.030*abs(a)**2.4)+t*(np.asarray(a)[...,None]*LB[i])+np.array([0,0,-.02]); q=A*(1-np.asarray(v)[...,None])+B*np.asarray(v)[...,None]; q[...,1]=y; return q
    return S,d
for i in range(4):
    S,d=panel(i); nm='waidate' if i==3 else 'do'; rj=lambda Q,d=d:d+0*Q; baris(nm,S,-1,1,np.linspace(0,1,6),rj,40,hishi=True,k0=4,nt=9)
    # tali penggantung (yurugi) antara badan zirah dan rok
    w=W(45) if i%2==0 else W(36); Sy=lambda a,v,tc=ATAS[i],w=w:Sdo(tc+a*w,-.632-.062*v,-.001)
    for m in lembar(Sy,np.linspace(-1,1,30),np.linspace(0,1,3),0.,.0025,lambda L,V:np.stack([L/PX,.12+V*.30],-1),UB,lace(5,9),rj): tambah(nm+'__sane',m)
# ---- waidate: pelat sisi kanan ----
Sa=lambda a,y:Sdo(-np.pi/2+a*W(40),y,-.0075); us=np.linspace(-1,1,26); vs=np.linspace(-.448,-.640,9); rj=lambda Q:np.array([-1.,0,0])+0*Q
kulit('waidate',Sa,us,vs,0.,.0040,rj); bingkai('waidate',Sa,us,vs,.0020,.0026,rj)
q=np.linspace(W(-180),W(180),121)[:-1]; pipa('waidate',Sdo(q,-.600+0*q,-.012),.0035,True,mat='tali')
# ================= ōsode (bahu) dan pelat dada =================
for sd,sg in(('ki',1),('ka',-1)):
    # tirai yang bersandar di lengan: kurva luar lengan (termasuk pelat kote) dijadikan cembung, lalu disusuri
    Q=np.concatenate([KN[n][0] for n in KN if n.startswith(('hitatare__kain','kote'))]); Q=Q[(Q[:,0]*sg>.10)&(Q[:,1]<-.15)&(Q[:,1]>-.70)]; bx=(Q[:,0]*sg)-(-.040)*np.clip(np.abs((Q[:,2]+.022)/.158),0,1)**2
    yb=np.arange(-.166,-.690,-.008); pr=np.array([bx[abs(Q[:,1]-y)<.007].max(initial=0) for y in yb])+.004
    from scipy.spatial import ConvexHull; pp=np.stack([yb,pr],1); H_=ConvexHull(np.vstack([pp,[[yb[0],-1],[yb[-1],-1]]])).vertices; H_=np.array(sorted([i for i in H_ if i<len(pp)])); pr2=N.gaussian_filter1d(np.interp(-yb,-yb[H_],pr[H_]),2.5,mode='nearest')+.0015
    s_=np.concatenate([[0],np.cumsum(np.hypot(np.diff(yb),np.diff(pr2)))]); s_=s_-np.interp(.168,pr2,s_)   # papan atas mulai di ujung pundak
    def S(a,v,sg=sg,s_=s_,pr2=pr2): a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); s=v*.430; x=np.interp(s,s_,pr2); y=np.interp(s,s_,yb); return np.stack([sg*(x-.040*np.abs(a)**2),y,-.022+a*.158*(1+.03*v)],-1)
    rj=lambda Q,sg=sg:np.array([sg,.3,0.])+0*Q; baris('sode_'+sd,S,-1,1,np.linspace(.085,1,8),rj,34)
    us=np.linspace(-1,1,30); vs=np.linspace(0,.095,4); kulit('sode_'+sd,S,us,vs,.0045,.0045,rj); bingkai('sode_'+sd,S,us,vs,.0070,.0028,rj)
    # tiga tali ke tali bahu, dan satu tali dari tepi belakang ke simpul punggung
    for a_,ph in((.62,W(62)),(.0,W(92)),(-.62,W(122))): w_=WG[sg](ph,.95)+[0,.005,0]; q=S(a_,.02)+np.array([sg*.006,.006,0]); pipa('sode_'+sd,rebah([q,(q+w_)/2+[0,.02,0],w_],.0065,16),.0034,mat='tali')
    q=S(-.97,.36)+np.array([sg*.004,0,-.004]); e=np.array([sg*.020,-.262,-.02-BZ(-.262)-.016]); g=np.array([sg*.135,-.290,-.155]); p_=Cs([0,1,2],np.array([q,(q+e)/2+[0,-.022,-.010],e]))(np.linspace(0,2,24)); f_=at(p_); p_=p_+grad(p_)*np.clip(.008-f_,0,.05)[:,None]; pipa('sode_'+sd,p_,.0032,mat='tali')
RT_=np.concatenate([KN['hitatare__kain'][0],semua('do__')]); RT_=RT_[(RT_[:,2]>0)&(abs(RT_[:,0])<.178)]
def dada(sg,w,y0,Lp,xc):   # cari bidang yang paling rapat ke badan dan tepi zirah
    Q=RT_[(RT_[:,0]*sg>0)]; best=None
    for ya in np.arange(0,50,4):
        for pt_ in np.arange(-14,15,4):
            n=np.array([sg*np.sin(W(ya))*np.cos(W(pt_)),np.sin(W(pt_)),np.cos(W(ya))*np.cos(W(pt_))]); t=u_(np.cross([0,1,0],n)); b=np.cross(n,t); o=np.array([sg*xc,y0,0.]); q=Q-o; a=q@t; v=-(q@b); k=(abs(a)<w+.004)&(v>-.004)&(v<Lp+.004)
            h_=q[k]@n; d=h_.max(); ia=np.clip(((a[k]+w)/(2*w)*4).astype(int),0,3); iv=np.clip((v[k]/Lp*7).astype(int),0,6); T=np.full((4,7),d-.05); np.maximum.at(T,(ia,iv),h_); c=(d-T).mean()
            if best is None or c<best[0]: best=(c,ya,pt_,n,t,b,o+n*(d+.0055))
    c,ya,pt_,n,t,b,o=best; print('pelat dada',sg,'celah rata',round(c*1000),'mm, putar',ya,pt_)
    return (lambda a,v:o+t*(np.asarray(a)*w+0*np.asarray(v))[...,None]-n*(.004*np.asarray(a)**2+0*np.asarray(v))[...,None]-b*(Lp*np.asarray(v)+0*np.asarray(a))[...,None]),(lambda Q:n+0*Q)
for sg,w,Lp,xc in((-1,.047,.190,.140),(1,.039,.205,.138)):
    S0_,rj=dada(sg,w,-.292,Lp,xc)
    if sg<0: S=S0_; baris('dada',S,-1,1,np.linspace(.26,1,4),rj,14); us=np.linspace(-1,1,12); vs=np.linspace(0,.28,5); kulit('dada',S,us,vs,.0045,.0040,rj); bingkai('dada',S,us,vs,.0065,.0024,rj)
    else: S=lambda a,v:S0_(a*(1-.10*np.asarray(v)-.0*a),v+.05*(1-np.abs(a))*np.asarray(v)); us=np.linspace(-1,1,12); vs=np.linspace(0,1,12); kulit('dada',S,us,vs,0.,.0045,rj); bingkai('dada',S,us,vs,.0022,.0026,rj)
    nn=rj(np.zeros(3)); q=WG[sg](W(20),.2)
    for a_ in(-.45,.45): q1=S(np.array(a_),np.array(.03)); pipa('dada',rebah([q1+nn*.008,(q1+q)/2+nn*.012,q+u_(q-[q[0],CW[0],CW[1]])*.008],.010,12),.0030,mat='tali')
# ================= kabuto =================
C=np.array([0,.040,-.012]); ax,ay,az=.125,.142,.139
def Bw(th,f): return np.stack([ax*np.cos(f)*np.sin(th),C[1]+ay*np.sin(f)-.010*(1-np.cos(th))/2*np.cos(f),C[2]+az*np.cos(f)*np.cos(th)],-1)
th=np.linspace(0,2*np.pi,73); f=np.linspace(0,W(82),22); G=Bw(th[:,None],f[None]); nk=20; rib=.0010*np.abs(np.cos(th*nk/2))**8; nG=u_((G-C)/np.array([ax,ay,az])**2); G2=G+nG*rib[:,None,None]
for A_,s_ in((G2,1),(G-nG*.0035,-1)):
    m=kisi(A_); m=m if (m[1]*(m[0]-C)).sum()*s_>0 else (m[0],-m[1],m[2][:,::-1]); tambah('kabuto_batok__besi',m)
pipa('kabuto_batok',Bw(th[:-1],0*th[:-1]),.0034,True,mat='besi')
hs=trimesh.creation.icosphere(subdivisions=1); hv=np.array(hs.vertices); kp=hv[:,2]>-.35; hf=np.array([q for q in hs.faces if kp[q].all()])
for i in range(nk):
    t=(i+.5)*2*np.pi/nk
    for j in range(9):
        fi=W(7+j*8.2); 
        if j>6 and i%2: continue
        p=Bw(np.array(t),np.array(fi)); n=u_((p-C)/np.array([ax,ay,az])**2); a=u_(np.cross(n,[0,1,.01])); b=np.cross(n,a); r=.0050-.00026*j; q=(hv[:,:1]*a+hv[:,1:2]*b)*r+n*(np.maximum(hv[:,2:],0)**.8*r*1.35+np.minimum(hv[:,2:],0)*r*.3); tambah('kabuto_batok__besi',(q+p,u_(hv[:,:1]*a+hv[:,1:2]*b+hv[:,2:]*n),hf))
for t,w_,a1 in((0,.0085,70),(W(17),.0055,58),(W(-17),.0055,58)):   # shinodare
    fi=np.linspace(W(4),W(a1),16); p=Bw(np.full(16,t),fi); n=u_((p-C)/np.array([ax,ay,az])**2); tg=np.array([np.cos(t),0,-np.sin(t)]); w=w_*np.sqrt(np.clip((1-np.linspace(0,1,16)**3),0.02,1)); S=np.stack([p-tg*w[:,None]+n*.0022,p+n*.0050,p+tg*w[:,None]+n*.0022],1); m=kisi(S); m=m if (m[1].reshape(S.shape)*n[:,None]).sum()>0 else (m[0],-m[1],m[2][:,::-1]); tambah('kabuto_hias__emas',m)
tp=Bw(np.array(0.),np.array(W(90)))
for r,y,rr_ in((.030,-.003,.0045),(.024,.0015,.0040),(.018,.004,.0035)): a=np.arange(36)*2*np.pi/36; pipa('kabuto_hias',tp+np.stack([r*np.cos(a)*(1+.10*np.cos(a*9)*(r>.025)),0*a+y,r*np.sin(a)*(1+.10*np.cos(a*9)*(r>.025))],1),rr_,True)
# visor
def Sv(a,v): t=a*W(64); q=Bw(t,0*t); d=np.stack([np.sin(t)*.75,-.62+0*t,np.cos(t)],-1); return q+u_(d)*(np.asarray(v)*(.052*np.cos(a*1.35)**.6))[...,None]
us=np.linspace(-1,1,40); vs=np.linspace(0,1,5); rj=lambda Q:np.array([0,1,.4])+0*Q; kulit('kabuto_visor',Sv,us,vs,0.,.0030,rj); q=Sv(us,us*0+1.); pipa('kabuto_visor',q,.0028)
# shikoro lima baris
TS=W(68)
def Sk(t,v): y=C[1]-.004-.165*np.asarray(v); e=np.clip(v,0,None)**.85; rx=.131+.112*e; rz=.146+.092*e; return np.stack([rx*np.sin(t),y+0*t,C[2]+rz*np.cos(t)],-1)
baris('kabuto_shikoro',Sk,TS,2*np.pi-TS,np.linspace(0,1,6),lambda Q:(Q-[0,-.30,0]),84)
for sg in(1,-1):   # fukigaeshi
    def Sf(w,v,sg=sg):
        w,v=np.broadcast_arrays(np.asarray(w,float),np.asarray(v,float)); t=sg*TS; E=Sk(np.full(v.shape,t),v*.78); tg=np.array([-sg*np.cos(TS)*.95,-.04,np.sin(TS)]); tg/=np.linalg.norm(tg); o=u_(np.array([sg*np.sin(TS),.10,np.cos(TS)])); r=.017; s=w*.150; a=np.clip(s/r,0,np.pi*.92); lur=np.clip(s-r*np.pi*.92,0,None); a1=np.pi*.92; return E+tg*(r*np.sin(a)+lur*np.cos(a1))[...,None]+o*(r*(1-np.cos(a))+lur*np.sin(a1)*.9+.004)[...,None]+np.array([0,1,0])*(.010*w)[...,None]
    us=np.linspace(0,1,34); vs=np.linspace(.0,1,8); U,V=np.meshgrid(us,vs,indexing='ij'); n=normal(Sf,U,V); rf=(lambda Q,n0=n:0*Q+n0[-1,4]*np.sign((n0[-1,4]*np.array([sg*.9,0,.3])).sum())); kulit('kabuto_shikoro',Sf,us,vs,0.,.0030,rf); bingkai('kabuto_shikoro',Sf,us,vs,.0015,.0026,rf); p=Sf(np.array([.80]),np.array([.5]))[0]; nn=n[-6,4]*np.sign((n[-6,4]*np.array([sg*.9,0,.3])).sum()); a=np.arange(24)*2*np.pi/24; e1=u_(np.cross(nn,[0,1,0])); e2=np.cross(nn,e1); pipa('kabuto_shikoro',p+nn*.004+(np.cos(a)[:,None]*e1+np.sin(a)[:,None]*e2)*.014,.0022,True); bola('kabuto_shikoro',p+nn*.004,.006,'emas')
# kuwagata
pd=Bw(np.array(0.),np.array(W(3)))+[0,.004,.012]
for sg in(1,-1):
    K=np.array([[.010,0,0],[.030,.020,.010],[.056,.062,.018],[.082,.120,.016],[.098,.185,.006],[.106,.245,-.008]])*[sg,1,1]+pd; tt=np.linspace(0,5,40); from scipy.interpolate import CubicSpline as Cs; cs=Cs(range(6),K); p=cs(tt); T=u_(cs(tt,1)); wd=u_(np.cross(T,[0,.12,1])); w=np.interp(tt,[0,1,3,4.4,5],[.0070,.0075,.0105,.0190,.0205]); q=np.linspace(-1,1,7); no_=np.cross(wd,T); ext=np.interp(tt,[0,4.2,5],[0,0,1])[:,None]*(np.abs(q)**1.5*.024)[None]
    F_=p[:,None]+wd[:,None]*(w[:,None]*q[None])[...,None]+T[:,None]*ext[...,None]
    for s_ in(1,-1): G_=F_+no_[:,None]*.0011*s_; m=kisi(G_); m=m if (m[1].reshape(G_.shape)*no_[:,None]*s_).sum()>0 else (m[0],-m[1],m[2][:,::-1]); tambah('kabuto_tanduk__emas',m)
    for j in(0,-1): pipa('kabuto_tanduk',F_[:,j],.0012,ns=6)
    pipa('kabuto_tanduk',F_[-1],.0012,ns=6)
S=lambda a,v:pd+np.stack([a*(.034-.010*v),-.012+.030*v+0*a,.004-.10*a**2*.1+0*v],-1); kulit('kabuto_tanduk',S,np.linspace(-1,1,12),np.linspace(0,1,4),0.,.0030,lambda Q:np.array([0,0,1.])+0*Q); bingkai('kabuto_tanduk',S,np.linspace(-1,1,12),np.linspace(0,1,4),.0015,.0022,lambda Q:np.array([0,0,1.])+0*Q)
# lapisan dalam
for s_ in(-1,): A_=G-nG*.0085; m=kisi(A_[:, :20]); m=m if (m[1]*(m[0]-C)).sum()*s_>0 else (m[0],-m[1],m[2][:,::-1]); tambah('kabuto_dalam__kain',m)
# tali dagu mengikuti kulit
from scipy.spatial import cKDTree; kt=cKDTree(LM[0])
from scipy.interpolate import CubicSpline as Cs
K=np.array([[.122,.036,-.01],[.094,-.010,.020],[.074,-.062,.045],[.040,-.112,.075],[0,-.128,.092]]); K=np.concatenate([K,K[-2::-1]*[-1,1,1]]); p=Cs(range(9),K)(np.linspace(0,8,90))
for _ in range(4): d,i=kt.query(p); s_=((p-LM[0][i])*LM[1][i]).sum(1); p=p+LM[1][i]*np.clip(.0075-s_,-.006,.02)[:,None]*(np.abs(p[:,:1])<.095); p[2:-2]=(p[2:-2]*2+p[1:-3]+p[3:-1])/4
pipa('kabuto_dalam',p,.0042,mat='tali')
for sg in(1,-1): q=np.linspace(0,1,8)[:,None]; pipa('kabuto_dalam',p[45]+[0,-.004,.004]+q*[sg*.022,-.085,.010],.0036,mat='tali')
EX={'kabuto_tanduk':(1,[0,.03,.16],0,1),'kabuto_visor':(2,[0,-.02,.14],0,1),'kabuto_shikoro':(3,[0,-.17,-.03],0,1),'kabuto_hias':(4,[0,.12,0],0,1),'kabuto_dalam':(5,[0,-.16,.0],0,1),'kabuto_batok':(5,[0,0,0],0,1)}
# ================= tachi, sisi tajam ke bawah =================
def busur_(nm,mat,s,w,t,R=2.75,L=.80,nj=18,gs=0.):   # penampang elips menyusuri lengkung; s sepanjang bilah
    s=np.asarray(s,float); ph=np.arange(nj)*2*np.pi/nj; a=(s-L*.42)/R; cx=R*(1-np.cos(a)); cy=R*np.sin(a); T=np.stack([np.sin(a),np.cos(a),0*a],1); Nn=np.stack([np.cos(a),-np.sin(a),0*a],1); w,t=np.broadcast_to(w,s.shape),np.broadcast_to(t,s.shape); S_=np.stack([cx,cy,0*a],1)[:,None]+Nn[:,None]*(w[:,None]*np.cos(ph))[...,None]+np.array([0,0,1])*(t[:,None]*np.sin(ph))[...,None]; v,n,f=kisi(S_,True); c=np.repeat(np.stack([cx,cy,0*a],1),nj,0); 
    if ((v-c)*n).sum()<0: n,f=-n,f[:,::-1]
    out=[(v,n,f)]
    for e,sg in((0,-1),(-1,1)): q=np.vstack([S_[e],S_[e].mean(0)]); k=np.arange(nj); f=np.stack([k,(k+1)%nj,np.full(nj,nj)],1); fn=np.cross(q[f[0,1]]-q[f[0,0]],q[f[0,2]]-q[f[0,0]]); d=T[e]*sg; out.append((q,np.tile(d,(nj+1,1)),f if fn@d>0 else f[:,::-1]))
    return [(nm,mat,m) for m in out]
TA=[]; TA+=busur_('tachi','besi',np.linspace(.004,.80,40),np.interp(np.linspace(0,1,40),[0,.9,1],[.0205,.0170,.0120]),np.interp(np.linspace(0,1,40),[0,1],[.0125,.0095]))
gg=np.linspace(-.250,-.012,60); TA+=busur_('tachi','putih',gg,.0165,.0118); 
for i in range(15): c0=-.236+i*.0155; TA+=busur_('tachi','tali',np.array([c0-.0044,c0-.0040,c0+.0040,c0+.0044]),[.0166,.0186,.0186,.0166],[.012,.0140,.0140,.012])
for a,b,w,t in((-.268,-.240,.0195,.0148),(-.016,-.006,.0205,.0160),(-.0065,.0000,.0400,.0360),(0,.030,.0225,.0148),(.075,.092,.0225,.0148),(.245,.262,.0215,.0142),(.40,.408,.0205,.0135),(.52,.528,.0200,.0130),(.735,.806,.0190,.0118)): TA+=busur_('tachi','emas',[a,a+.0015,b-.0015,b],[w-.002,w,w,w-.002],[t-.002,t,t,t-.002],nj=24)
def taruh(L,Rt,T_):
    for nm,mat,(v,n,f) in L: tambah(f'{nm}__{mat}',(v@Rt.T+T_,n@Rt.T,f))
dy=u_(np.array([.050,-.20,-.98])); atas=u_(np.array([0,1.,0])-dy*dy[1]); RT=np.stack([atas,dy,np.cross(atas,dy)],1); TT=np.array([.318,-.772,.150])-RT@np.array([0,-.33,0])*1.0
R_=2.75; pt=lambda s,x=0.:RT@np.array([R_*(1-np.cos((s-.336)/R_))+x*np.cos((s-.336)/R_),R_*np.sin((s-.336)/R_),0])+TT
TT=TT+np.array([.318,-.772,.150])-pt(0.); d=celah(np.concatenate([m[0]@RT.T+TT for _,_,m in TA]),semua('do__'),0,1); print('tachi digeser',round(d*1000)-3,'mm'); TT=TT-[d-.003,0,0]; taruh(TA,RT,TT)
for s_ in(.083,.253): a=pt(s_,.024); b=np.array([ax2+.002,-.618,a[2]*.9]); b[0]=Sdo(np.arctan2(b[0],b[2]+.02),np.array(-.618),.010)[0] if abs(b[2])<.12 else .150; b=np.array([b[0],-.618,np.clip(a[2],-.10,.09)]); m_=(a+b)/2+[.007,0,0]; pipa('tachi',Cs([0,1,2],np.array([a,m_,b]))(np.linspace(0,2,14)),.0042,mat='tali')
th_=np.linspace(0,2*np.pi,100)[:-1]; pipa('tachi',Sdo(th_,-.618+0*th_,.0145-.018*np.clip(1-np.abs((th_-1.5*np.pi)/W(42))**4,0,1)),.0046,True,mat='tali')
# ================= ebira (tabung panah) =================
_bd=semua('do__','waidate__'); _bd=_bd[_bd[:,2]<.02]; _t=np.arctan2(_bd[:,0],_bd[:,2]+.02)%(2*np.pi); _r=np.hypot(_bd[:,0],_bd[:,2]+.02); _g=np.zeros((180,90)); np.maximum.at(_g,((_t/(2*np.pi)*180).astype(int)%180,np.clip(((-.30-_bd[:,1])/.65*90).astype(int),0,89)),_r); _g=N.maximum_filter(_g,(3,3),mode=('wrap','nearest'))
_rs=lambda p:_g[(np.arctan2(p[...,0],p[...,2]+.02)%(2*np.pi)/(2*np.pi)*180).astype(int)%180,np.clip(((-.30-p[...,1])/.65*90).astype(int),0,89)]
_bs=None   # ebira: cari letak, arah, dan kemiringan supaya punggungnya menempel di pinggang
for _t0 in np.radians(np.arange(204,223,3)):
    for _pu in np.radians(np.arange(-24,25,6)):
        for _co in np.arange(-.30,.16,.03):
            _o=np.array([np.sin(_t0),0,np.cos(_t0)]); _nr=np.array([np.sin(_t0+_pu),0,np.cos(_t0+_pu)]); _dA=u_(np.array([0,1.,0])+_nr*(-_co)+np.array([-_nr[2],0,_nr[0]])*(-.18)); _eZ=u_(-_nr+_dA*(_nr@_dA)); _eX=np.cross(_dA,_eZ)
            for _y in(-.665,-.690):
                _c0=np.array([0,_y,-.02]); _bx=np.array([_c0+_eX*a*.0775+_dA*b+_eZ*.0365 for a in np.linspace(-1,1,9) for b in np.linspace(-.062,.062,9)]); _bp=np.array([_c0+_eX*a*.055+_dA*b+_eZ*.033 for a in np.linspace(-1,1,7) for b in np.linspace(.07,.25,9)]); _pt=np.concatenate([_bx,_bp]); _f=lambda k:np.hypot(_pt[:,0]+_o[0]*k,_pt[:,2]+.02+_o[2]*k)-_rs(_pt+_o*k)
                _k=next((k for k in np.arange(.10,.34,.002) if _f(k).min()>.0015),None)
                if _k is None: continue
                _m=_f(_k)[:81].mean()+.5*_f(_k)[81:].mean()
                if _bs is None or _m<_bs[0]: _bs=(_m,_c0+_o*_k,_dA,_eX,_eZ,np.degrees(_t0),np.degrees(_pu),_co)
_,eb,dA_,eX,eZ=_bs[:5]; print('ebira celah mm',round(_bs[0]*1000,1),_bs[5:],eb.round(3),'eX',eX.round(2),'dA',dA_.round(2))
def kotak(nm,mat,c,X_,Y_,Z_,hx,hy,hz):
    for n,a,b,d,e,q in((X_,Y_,Z_,hy,hz,hx),(-X_,Y_,Z_,hy,hz,hx),(Y_,X_,Z_,hx,hz,hy),(-Y_,X_,Z_,hx,hz,hy),(Z_,X_,Y_,hx,hy,hz),(-Z_,X_,Y_,hx,hy,hz)):
        p=np.array([c+n*q+a*d*i+b*e*j for i,j in((-1,-1),(1,-1),(1,1),(-1,1))]); f=np.array([[0,1,2],[0,2,3]]); fn=np.cross(p[1]-p[0],p[2]-p[0]); f=f if fn@n>0 else f[:,::-1]; tambah(f'{nm}__{mat}',(p,np.tile(n,(4,1)),f))
kotak('ebira','besi',eb,eX,dA_,eZ,.075,.062,.034); kotak('ebira','emas',eb+dA_*.058,eX,dA_,eZ,.0775,.0050,.0365); kotak('ebira','emas',eb-dA_*.058,eX,dA_,eZ,.0775,.0040,.0365); kotak('ebira','besi',eb+eZ*.028+dA_*.15,eX,dA_,eZ,.055,.10,.005)
rg=np.random.default_rng(4)
def panah(nm,p0,d,L,putar=0.,mata=False):
    pipa(nm,np.array([p0,p0+d*L*.5,p0+d*L]),.0040,ns=7,mat='bambu'); a=u_(np.cross(d,[.2,.1,1])); b=np.cross(d,a)
    for k in range(3):
        w=np.cos(putar+k*2.094)*a+np.sin(putar+k*2.094)*b; s=np.linspace(0,1,7); y=L-.020-.135*(1-s); hg=.0115*np.interp(s,[0,.12,.9,1],[.15,.8,1,.75]); A_=p0+d*y[:,None]; S=np.stack([A_+w*.003,A_+w*(.003+hg)[:,None]],1); nn=np.cross(d,w)
        for sg in(1,-1): m=kisi(S+nn*sg*.0004); m=m if (m[1]@nn).sum()*sg>0 else (m[0],-m[1],m[2][:,::-1]); tambah(nm+'__bulu_panah',m)
    for y in(L-.165,L-.016): pipa(nm,np.array([p0+d*(y-.006),p0+d*(y+.006)]),.0050,ns=7,mat='tali')
    if mata: pipa(nm,np.array([p0,p0-d*.02,p0-d*.055,p0-d*.080]),[.0035,.0060,.0050,.0004],ns=6,mat='baja')
for i in range(15): a=(i%8-3.5)/3.5; b=(i//8-.5); panah('ebira',eb-dA_*.02+eX*a*.056+eZ*b*.030,u_(dA_+eX*(a*.10+rg.normal()*.01)+eZ*b*.05),.83+rg.normal()*.008,rg.uniform(0,2))
q=eb+dA_*.17; pipa('ebira',np.array([q+eX*.075-eZ*.03,q+eX*.085,q+eX*.07+eZ*.036,q+eZ*.04,q-eX*.07+eZ*.036,q-eX*.085,q-eX*.075-eZ*.03]),.0042,mat='tali')
for dy_,yy in((.030,-.636),):   # tali pinggang wadah panah, melilit pinggang dari sisi ke sisi
    kA,kB=[eb+eX*sg_*.076+dA_*dy_+eZ*.020 for sg_ in(1,-1)]; aA,aB=[np.arctan2(k[0],k[2]+.02) for k in(kA,kB)]; aA,aB=aA%(2*np.pi),aB%(2*np.pi); lo_,hi_=min(aA,aB),max(aA,aB); t=np.linspace(hi_+.10,lo_+2*np.pi-.10,90); p=Sdo(t,yy+0*t,.0125-.016*np.clip(1-np.abs(((t%(2*np.pi))-1.5*np.pi)/W(42))**4,0,1)); u,v=(kA,kB) if aA>aB else (kB,kA); pipa('ebira',np.vstack([u,p,v]),.0046,mat='tali')
# ================= busur 221 cm, pegangan di sepertiga bawah =================
Lu,Ll=1.47,.74; t=np.concatenate([np.linspace(-1,0,40)[:-1],np.linspace(0,1,70)]); D=np.where(t<0,.155,.185); fz=1.62*t**2-.62*t**4; P_=np.stack([0*t,np.where(t<0,t*Ll,t*Lu),-D*fz],1); r=.0118-.0052*np.abs(t)**1.5
pipa('yumi',P_,r,ns=10,mat='besi'); pipa('yumi',np.array([P_[0]+[0,.012,-.004],(P_[0]+P_[-1])/2,P_[-1]+[0,-.012,-.004]]),.0016,ns=6,mat='putih')
sd=np.interp; yb=np.concatenate([np.linspace(-.70,-.10,9),np.linspace(.11,1.42,17)])
for y in yb:
    lb=.008 if abs(y)>.16 else .012; k=np.linspace(y-lb,y+lb,4); q=np.stack([0*k,k,np.interp(k,P_[:,1],P_[:,2])],1); pipa('yumi',q,np.interp(k,P_[:,1],r)+[.0002,.0016,.0016,.0002],ns=10,mat='rotan')
k=np.linspace(-.058,.062,8); q=np.stack([0*k,k,np.interp(k,P_[:,1],P_[:,2])],1); pipa('yumi',q,np.interp(k,P_[:,1],r)+.0018,ns=16,mat='tali')
panah('panah',np.array([0,-.60,0]),np.array([0,1.,0]),.86,.4,True)
Z=rapikan(); Z={n:((m[0]+[0,NK,0],)+tuple(m[1:]) if n.startswith(('do','waidate','sode','dada','tachi','ebira')) else m) for n,m in Z.items()}; np.save('sam_zirah.npy',np.array([Z,EX],dtype=object),allow_pickle=True)
for n,m in Z.items(): print(n,len(m[2]),end=' | ')
print('\ntotal',sum(len(m[2]) for m in Z.values()))
