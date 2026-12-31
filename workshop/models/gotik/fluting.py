# alat pelat beralur: satu lembar baja dengan alur (relief), tepi digulung, hiasan tepi kuningan, dan kerawang bunga bakung
from toolkit import *
from scipy.interpolate import RegularGridInterpolator as RG, PchipInterpolator as PC
TB=.0012
def alur(f,tajam=1.):      # alur cekung di antara punggung tipis: f = nomor alur (bisa pecahan). Hasil 0..1, 1 di punggung
    return 1-np.abs(np.sin(np.pi*f))**tajam
def rapat(n,k=.35): return np.sin(np.linspace(-np.pi/2,np.pi/2,n))*k+np.linspace(-1,1,n)*(1-k)
def sudut_(F,sd,pk): return lambda a,b:F(a*(1-sd[0]*np.abs(b)**pk),b*(1-sd[1]*np.abs(a)**pk))
def arah_(G,rujuk,a,b,Q=None): Q=G(a,b) if Q is None else Q; n=normal(G,np.clip(a,-.998,.998),np.clip(b,-.998,.998)); return n*np.sign((n*rujuk(Q)).sum(-1,keepdims=True))
def pelat(kk,nm,F,rujuk,off=0.,relief=None,nu=41,nv=25,sd=(.0,.0),pk=10,jns='baja',tepi=.0010,jt=None,us=None,vs=None,sisi=None):
    """F(a,b): bujur sangkar -1..1 ke permukaan. relief(a,b): tinggi alur (m) searah normal. Satu lapis karena bahannya dua sisi; tepinya pipa tipis. Hasil G(a,b) yang sudah memuat off dan relief"""
    G0=sudut_(F,sd,pk)
    def G(a,b):
        a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); Q=G0(a,b); h=off(a,b) if callable(off) else off; h=h+(relief(a,b) if relief else 0); return Q+arah_(G0,rujuk,a,b,Q)*np.broadcast_to(np.asarray(h,float),a.shape)[...,None]
    us=rapat(nu) if us is None else us; vs=rapat(nv) if vs is None else vs; U,V=np.meshgrid(us,vs,indexing='ij'); S=G(U,V); m=kisi(S); m=m if (m[1].reshape(S.shape)*rujuk(S)).sum()>0 else (m[0],-m[1],m[2][:,::-1]); kk.tambah(f'{nm}__{jns}',m[:3])
    if tepi and sisi:      # tepi hanya di sisi yang terlihat
        for q in sisi:
            s=np.linspace(-1,1,60); L_=G(s,0*s+(1 if q=='a' else -1)) if q in 'ab' else G(0*s+(1 if q=='k' else -1),s); kk.pipa(f'{nm}__{jt or jns}',jarak_(L_,.012)(L_),tepi,ns=4)
    elif tepi:
        A,B=garis_tepi(G); L_=G(A,B); s=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(np.vstack([L_,L_[:1]]),axis=0),axis=1))]); k=np.linspace(0,s[-1],max(int(s[-1]/.011),12)+1)[:-1]; kk.pipa(f'{nm}__{jt or jns}',np.stack([np.interp(k,s,np.append(L_[:,i],L_[0,i])) for i in range(3)],1),tepi,True,ns=4)
    return G
def jarak_(p,d):      # titik berjarak sama di sepanjang garis
    s=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]); n=max(int(round(s[-1]/d)),2); k=np.linspace(0,s[-1],n+1); return lambda V:np.stack([np.interp(k,s,V[:,i]) for i in range(V.shape[1])],1)
def tepi_emas(kk,nm,p,n,ke,r=.0027,jambul=.0052,jns='emas',pilin=.0135):
    """hiasan tepi kuningan: tali pilin di sepanjang p dan deretan jambul kecil yang mengarah ke `ke`. p,n,ke (k,3): titik, arah keluar, arah jambul"""
    J_=jarak_(p,.0052); q,n_,k=J_(p),u_(J_(np.broadcast_to(n,p.shape))),J_(np.broadcast_to(ke,p.shape)); t=u_(np.gradient(q,axis=0)); k=u_(k-t*(k*t).sum(1,keepdims=True)); w=u_(np.cross(t,k)); w=w*np.sign((w*n_).sum(1,keepdims=True)); m=len(q); f=np.arange(m)*.0052/pilin*np.pi; a=np.arange(4)*np.pi/2; S=np.stack([q+w*r*.45+r*(np.cos(f+x)[:,None]*k+np.sin(f+x)[:,None]*w) for x in a],1)
    fl=[]; v=[];nn=[]      # sisi pilin dibuat bermuka datar supaya terlihat seperti tali
    for j in range(4):
        A,B=S[:,j],S[:,(j+1)%4]; c=u_((A+B)/2-q-w*r*.45); i0=len(v)*2*m; v.append(np.stack([A,B],1).reshape(-1,3)); nn.append(np.repeat(c,2,0)); i=np.arange(m-1)*2+i0; fl.append(np.concatenate([np.stack([i,i+1,i+2],1),np.stack([i+1,i+3,i+2],1)]))
    v,nn,fl=np.concatenate(v),np.concatenate(nn),np.concatenate(fl); c=(np.cross(v[fl[:,1]]-v[fl[:,0]],v[fl[:,2]]-v[fl[:,0]])*nn[fl[:,0]]).sum(1)<0; fl[c]=fl[c][:,::-1]; kk.tambah(f'{nm}__{jns}',(v,nn,fl))
    if jambul:
        J2=jarak_(p,.0062); q,n_,k=J2(p),u_(J2(np.broadcast_to(n,p.shape))),J2(np.broadcast_to(ke,p.shape)); t=u_(np.gradient(q,axis=0)); k=u_(k-t*(k*t).sum(1,keepdims=True)); w=u_(np.cross(t,k)); w=w*np.sign((w*n_).sum(1,keepdims=True)); q=q+k*r*.7+w*.0006; b=.0024; pt=[q-t*b,q+t*b,q+k*jambul*.62+t*b*.9,q+k*jambul,q+k*jambul*.62-t*b*.9]; ct=q+k*jambul*.45+w*.0013; V=np.stack(pt+[ct],1); N_=np.stack([u_(w+.5*u_(x-ct)) for x in pt]+[w],1); g=np.array([[i,(i+1)%5,5] for i in range(5)]); F_=(np.arange(len(q))[:,None,None]*6+g[None]).reshape(-1,3); V,N_=V.reshape(-1,3),N_.reshape(-1,3); c=(np.cross(V[F_[:,1]]-V[F_[:,0]],V[F_[:,2]]-V[F_[:,0]])*N_[F_[:,0]]).sum(1)<0; F_[c]=F_[c][:,::-1]; kk.tambah(f'{nm}__{jns}',(V,N_,F_))
def tepi_pelat(kk,nm,G,rujuk,sisi,ke=None,a0=-1.,a1=1.,**o):      # hiasan di satu sisi pelat: 'atas','bawah','kiri','kanan' (b=1,b=-1,a=-1,a=1); jambul mengarah ke dalam pelat
    s=np.linspace(a0,a1,120); K_=dict(atas=(s,0*s+1),bawah=(s,0*s-1),kiri=(0*s-1,s),kanan=(0*s+1,s))[sisi]; e=.06; a,b=K_; a2,b2=(a*1.,b*(1-e)) if sisi in('atas','bawah') else (a*(1-e),b*1.); p=G(a,b); n=arah_(G,rujuk,a*.995,b*.995); d=G(a2,b2)-p; tepi_emas(kk,nm,p+n*.0004,n,d if ke is None else ke,**o); return p,n
# kerawang bunga bakung: garis tepi (x,y) dalam satuan 1, kaki di y=0, puncak di y=1
_sb=[(.00,.0),(.10,.0),(.10,.12),(.26,.10),(.36,.18),(.33,.30),(.22,.27),(.24,.20),(.16,.20),(.10,.30),(.20,.40),(.34,.42),(.42,.54),(.36,.66),(.25,.62),(.29,.53),(.20,.50),(.09,.52),(.10,.66),(.16,.76),(.07,.86),(.0,1.)]
BAKUNG=np.array(_sb+[(-x,y) for x,y in _sb[::-1][1:-1]])
def bakung(kk,nm,ke,tinggi,lebar=None,z=.0004,teb=.0012,jns='baja',paku_=True,lubang=True):      # ke(q): titik datar (x,y,z) ke permukaan; y ke puncak
    lebar=lebar or tinggi*.95; q=BAKUNG*[lebar,tinggi]
    if lubang: keping(kk,f'{nm}__lubang',np.array([(0,-.02),(.30,.02),(.46,.22),(.40,.36),(.50,.56),(.40,.74),(.24,.78),(.12,.94),(0,1.06),(-.12,.94),(-.24,.78),(-.40,.74),(-.50,.56),(-.40,.36),(-.46,.22),(-.30,.02)])*[lebar,tinggi],z-.0006,z,ke,.0001)
    keping(kk,f'{nm}__{jns}',q,z,z+teb,ke,.0003)
    if paku_: p=ke(np.array([[0,tinggi*.24,z+teb],[0,tinggi*.24,z+teb+1e-3]])); paku(kk,f'{nm}__emas',p[:1],p[1]-p[0],.0030,.0022)
def paku_garis(kk,nm,G,rujuk,a,b,r=.0028,h=.0021,jns='emas'): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); P_=G(a,b); n=arah_(G,rujuk,a,b); paku(kk,f'{nm}__{jns}',P_.reshape(-1,3),n.reshape(-1,3),r,h)
