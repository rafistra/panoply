# topi kempa di bawah helm -> topi.npy
from my_tools import *
with antre():
    g=Grid([-.13,-.10,-.16],[.13,.16,.16],.0025); X,Y,Z=g.X,g.Y,g.Z; e0=bertanda(g,body); d=np.maximum(e0,np.abs(X)-.0800); d=np.maximum(d,-.045-Y); r=np.random.default_rng(4); no=g.S(r.standard_normal(g.n).astype(np.float32),.015); no/=no.std()
    f=np.minimum(g.S(g.tutup(d,.05,.004,1),.004),d+.0015)-.0060-.0005*no; muka=(np.sqrt((X/.066)**2+((Y+.045)/.075)**2)-1)*.06; bw=np.minimum(-muka,Z-.004); f=np.where(Y<0,np.maximum(f,np.abs(X)-.0885),f)
    jala(g,'topi__kempa_topi',mx(f,-(f+.0048),bw,-.028-Y+.0*Z),3600); a=np.arctan2(X,Z+.01); jala(g,'topi__lis_topi',mx(f-.0012,-(f+.0040),np.minimum(np.abs(np.abs(X)-.0)-.0030,np.abs(Z+.005)-.0030),-.02-Y,.030-Y+0*X),900)
np.save(D_+'topi.npy',np.array(dict(lapis),dtype=object),allow_pickle=True); m=lapis['topi__kempa_topi'][0]; print('topi',m.min(0),m.max(0),{n:len(m[2]) for n,m in lapis.items()})
