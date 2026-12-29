# alat bersama milik paket mongol: permukaan zirah, susunan lempeng
import sys; sys.path[:0]=['/home/claude/zirah/bengkel','/home/claude/zirah/bengkel/mongol']; from modelkit import *
import modelkit as bk, gc
from scipy.interpolate import RectBivariateSpline as Rb, RegularGridInterpolator as Rg
for _n in [n for n,x in vars(bk).items() if isinstance(x,np.ndarray) and x.nbytes>2e7]:
    delattr(bk,_n); globals().pop(_n,None)
gc.collect()
D_='/home/claude/zirah/bengkel/mongol/'; g1=lambda a,s=3,m='nearest':N.gaussian_filter1d(a,s,mode=m); hl=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
_A=np.array([-1,-.52,.52,1.]); _T=np.array([0,.5,1.]); _jatuh=np.array([.0080,.0006,.0006,.0080])
_gi=np.arange(12).reshape(3,4); _gf=np.concatenate([np.stack([_gi[:-1,:-1],_gi[1:,:-1],_gi[1:,1:]],-1).reshape(-1,3),np.stack([_gi[:-1,:-1],_gi[1:,1:],_gi[:-1,1:]],-1).reshape(-1,3)])
_kl=np.array([8,4,0,1,2,3,7,11])      # tepi bawah tidak dibuat: selalu tertutup baris berikutnya atau bis
def sisik(k,nm,S,nrm,U,V,oT,oB,ragam,teb=.0016,miring=.0009,cembung=.0011,rng=np.random.default_rng(1)):
    """banyak lempeng sekaligus. U [n,4] (u di tiap a), V [n,3,4] (v di tiap t,a); oT/oB jarak tepi atas/bawah dari permukaan (atas lebih luar: tumpukan ke atas)"""
    n=len(U); UU=np.repeat(U[:,None],3,1); Q=S(UU,V); nn=nrm(UU,V); o=(oT+(oB-oT)*_T)[None,:,None]+miring*_A+cembung*(1-_A**2); F=Q+nn*(o+teb)[...,None]; G=Q+nn*o[...,None]
    da=np.gradient(F,axis=2); dt=np.gradient(F,axis=1); fn=u_(np.cross(da,dt)); fn=np.where(((fn*nn).sum(-1)<0)[...,None],-fn,fn)
    col=rng.integers(0,4,n); uv=np.stack([(col[:,None,None]+.03+.94*(_A+1)/2)/4+0*o,((ragam+.012+.976*_T[None,:,None])/2)+0*o+0*UU],-1)
    P1=F.reshape(n,12,3); P2=G.reshape(n,12,3); c=P1.mean(1,keepdims=True); r=P1[:,_kl]-c; r=r-(r*fn.reshape(n,12,3)[:,_kl]).sum(-1,keepdims=True)*fn.reshape(n,12,3)[:,_kl]; r=u_(r); vt=np.concatenate([P1,P1[:,_kl],P2[:,_kl]],1); no=np.concatenate([fn.reshape(n,12,3),r,r],1); uu=uv.reshape(n,12,2); ub=uu[:,_kl]; uv_=np.concatenate([uu,ub,ub],1)
    m=len(_kl); i=np.arange(m-1); j=i+1; rf=np.concatenate([np.stack([12+i,12+j,12+m+i],1),np.stack([12+j,12+m+j,12+m+i],1)]); f=np.concatenate([_gf,rf])
    a=vt[0][f[:12]]; w=np.cross(a[:,1]-a[:,0],a[:,2]-a[:,0]); f1=_gf if (w*no[0][f[:12,0]]).sum()>0 else _gf[:,::-1]; a=vt[0][rf]; w=np.cross(a[:,1]-a[:,0],a[:,2]-a[:,0]); f2=rf if (w*no[0][rf[:,0]]).sum()>0 else rf[:,::-1]
    # arah tiap lempeng bisa berbeda bila u terbalik: periksa per lempeng
    ff=np.concatenate([f1,f2]); L=vt.shape[1]; A=np.repeat(ff[None],n,0)+np.arange(n)[:,None,None]*L; k.tambah(nm,(vt.reshape(-1,3),no.reshape(-1,3),A.reshape(-1,3),uv_.reshape(-1,2)))
def lembut(p,s=1.5,it=1):
    for _ in range(it): q=g1(p,s) if p.ndim==1 else N.gaussian_filter1d(p,s,axis=0,mode='nearest'); q[0],q[-1]=p[0],p[-1]; p=q
    return p
def pita_(k,nm,p,luar,teb,setl):   # tali pipih: p titik, luar arah luar, setl setengah lebar
    p=np.asarray(p,float); L=np.cross(np.gradient(p,axis=0),luar); k.tambah(nm,Sj.pita(p,L,teb,setl))
