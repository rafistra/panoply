# rok linen sangat pendek yang dililit dan terbuka di depan, pita pinggang, dan lidah kain di belahannya; kaki dan dada telanjang -> kain.npy
from toolkit import *
rok_lilit('rok','linen',-.606,-.930,mekar=.022,gelombang=.0030,kali=26,rapat=.0060,tebal=.0050,segitiga=9000,lipit=34,belah=lambda a,Y,X,Z:np.where(Z>-.02,(.030+.055*np.clip((-.66-Y)/.27,0,1)-np.abs(X))*.8,-.2))
o=simpan_kain(); K=Kaku(); q=np.load(SINI+'luar_atas.npz'); KL=Kulit(q['jk'],q['lo'],float(q['h']))
# pita pinggang
P_,N_,a=garis_kelim(-.612,150); P_=N.gaussian_filter1d(P_,2,axis=0,mode='wrap'); f,fn=sabuk(K,'rok__linen_pita',P_+N_*.0006,N_,.046,.0028)
# lidah: kain sempit dari pita ke bawah kelim
i=int(np.argmax(P_[:,2])); p0=P_[i]; zt=max(float(P_[i,2]),0); dT=np.load(SINI+'medan.npz')['dT']; y=np.linspace(0,1,24); q0=np.load(SINI+'medan.npz')
def muka(x,yy): z=np.linspace(.0,.30,150); v=sampel(q0['dT'],np.array([-.47,yF-.04,-.40]),.004,np.stack([x[...,None]+0*z,yy[...,None]+0*z,0*x[...,None]+z],-1)); return z[np.argmax(v>.010,-1)]
def S(u,v): x=u*(.040+.012*v); yy=-.5915-.380*v; zz=np.maximum.accumulate(muka(0*v[:1]+0*x[:1],yy[:1])[0]) if 0 else None; return np.stack([x,yy,np.interp(v,VV,ZZ)-.10*x**2/.05+.0016*np.sin(u*9)*v],-1)
VV=np.linspace(0,1,40); xs=np.linspace(-.05,.05,9); M=np.array([muka(xs,0*xs-.5915-.380*v).max() for v in VV]); M=np.maximum.accumulate(M); ZZ=N.gaussian_filter1d(np.maximum(M,np.interp(VV,[0,.10,1],[zt+.0038,zt+.0042,zt+.010])),2,mode='nearest'); print('lidah z',ZZ[[0,10,20,39]].round(3))
K.lembar('rok__linen',S,np.linspace(-1,1,17),np.linspace(0,1,26),.0,.0030,lambda Q:Q*0+[0,0,1.])
for n,m in K.hasil().items(): o[n]=sambung([o[n][:3],m[:3]]) if n in o else m[:3]
simpan('kain.npy',o); jumlah(o)
