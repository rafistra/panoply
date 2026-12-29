# alat bersama paket Guan Yu: isi tadakatsu/toolkit.py dengan folder sendiri, ditambah lempeng besi yang ditempelkan pada permukaan medan jarak
# jalankan dari akar repo: .venv/Scripts/python -X utf8 workshop/models/run.py workshop/models/guanyu/<skrip>.py
exec(compile(open('/home/claude/zirah/bengkel/tadakatsu/toolkit.py').read().replace("bengkel/tadakatsu/'","bengkel/guanyu/'"),'tadakatsu/toolkit.py','exec'))
class Kulit:      # permukaan F=0 dari medan jarak di kisi: letak, arah luar, dan proyeksi titik
    def __init__(s,F,lo,h): s.F,s.lo,s.h=np.asarray(F,np.float32),np.asarray(lo,float),float(h)
    def at(s,p): return sampel(s.F,s.lo,s.h,p)
    def n(s,p,e=.005): p=np.asarray(p,float); return u_(np.stack([s.at(p+d)-s.at(p-d) for d in np.eye(3)*e],-1)+1e-12)
    def tempel(s,p,off=0.,ulang=5):      # tarik titik ke jarak off dari permukaan
        p=np.array(p,float)
        for _ in range(ulang): p=p-s.n(p)*(s.at(p)-off)[...,None]*.9
        return p
# lempeng: badan persegi, ujung bawah membulat; kolom a -1..1, baris t 0 (atas) .. 1 (bawah)
def lempeng(k,nm,K,C,Dn,w,h,atas,bawah,bulat=.45,nt=5,na=5,teb=.0012,cembung=.0012,miring=.0007,ragam=None,rng=np.random.default_rng(3)):
    """banyak lempeng: C [n,3] titik tengah tepi atas di permukaan, Dn [n,3] arah turun, w lebar, h tinggi (angka atau [n]); atas/bawah = jarak sisi dalam dari permukaan di kedua ujungnya. bulat = bagian bawah yang membulat"""
    C=np.asarray(C,float); n=len(C); w=np.broadcast_to(np.asarray(w,float),(n,)); h=np.broadcast_to(np.asarray(h,float),(n,)); N0=K.n(C); d=u_(np.asarray(Dn,float)-N0*(np.asarray(Dn,float)*N0).sum(1,keepdims=True)); x=np.cross(d,N0)
    A=np.linspace(-1,1,na); T=1-(1-np.linspace(0,1,nt))**1.25; lb=np.where(T>1-bulat,np.sqrt(np.clip(1-((T-(1-bulat))/max(bulat,1e-6))**2*.86,0,1)),1.) if bulat else np.ones(nt)
    P=C[:,None,None]+x[:,None,None]*(A[None,None]*lb[None,:,None]*w[:,None,None]/2)[...,None]+d[:,None,None]*(T[None,:,None]*h[:,None,None]+0*A)[...,None]; P=K.tempel(P); nn=K.n(P); nn=u_(nn.mean((1,2),keepdims=True)*.5+nn)
    o=(atas+(bawah-atas)*T)[None,:,None]+cembung*(1-A**2)+miring*A; F=P+nn*(o+teb)[...,None]; G=P+nn*o[...,None]
    fn=u_(np.cross(np.gradient(F,axis=2),np.gradient(F,axis=1))); fn=np.where(((fn*nn).sum(-1)<0)[...,None],-fn,fn); r=rng.integers(0,4,n) if ragam is None else ragam; uv=np.stack([(r[:,None,None]+.5+A[None,None]*lb[None,:,None]*.47)/4,np.broadcast_to((.02+.96*T)[None,:,None],P.shape[:3])],-1)
    kl=np.r_[np.arange(nt)*na,(nt-1)*na+np.arange(1,na-1),np.arange(nt)[::-1]*na+na-1]; m=len(kl); V1,V2=F.reshape(n,-1,3),G.reshape(n,-1,3); c=V1.mean(1,keepdims=True); q=V1[:,kl]-c; f1=fn.reshape(n,-1,3); q=u_(q-(q*f1[:,kl]).sum(-1,keepdims=True)*f1[:,kl]); u1=uv.reshape(n,-1,2)
    vt=np.concatenate([V1,V1[:,kl],V2[:,kl]],1); no=np.concatenate([f1,q,q],1); uu=np.concatenate([u1,u1[:,kl],u1[:,kl]],1); g=np.arange(nt*na).reshape(nt,na); a_,b_,c_,d_=g[:-1,:-1].ravel(),g[:-1,1:].ravel(),g[1:,1:].ravel(),g[1:,:-1].ravel(); fa=np.concatenate([np.stack([a_,b_,c_],1),np.stack([a_,c_,d_],1)]); i=np.arange(m-1); s0=nt*na; rf=np.concatenate([np.stack([s0+i,s0+i+1,s0+m+i],1),np.stack([s0+i+1,s0+m+i+1,s0+m+i],1)])
    def arah(f): w_=np.cross(vt[0][f[:,1]]-vt[0][f[:,0]],vt[0][f[:,2]]-vt[0][f[:,0]]); return f if (w_*no[0][f[:,0]]).sum()>0 else f[:,::-1]
    ff=np.concatenate([arah(fa),arah(rf)]); L=vt.shape[1]; k.tambah(nm,(vt.reshape(-1,3),no.reshape(-1,3),(ff[None]+np.arange(n)[:,None,None]*L).reshape(-1,3),uu.reshape(-1,2))); return P
def sebar(q,lebar,tutup=True):      # titik berjarak sama sepanjang garis q; hasil titik dan jarak sebenarnya
    q=np.vstack([q,q[:1]]) if tutup else np.asarray(q); s=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]); n=max(1,int(round(s[-1]/lebar))); t=(np.arange(n)+(0 if tutup else .5))*s[-1]/n; return np.stack([np.interp(t,s,q[:,i]) for i in range(3)],-1),s[-1]/n
