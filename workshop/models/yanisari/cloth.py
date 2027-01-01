# kemeja, celana selutut, kain betis, sepatu rendah, dan dolama biru yang ujung depannya disingsingkan -> kain.npy
from toolkit import *
jubah('kemeja','kain_kemeja',kelim=-.900,kerah='bulat',bahan_kerah='lis_kemeja',mekar=.006,gelombang=.0040,pita=.014,leher=-.022,segitiga=8000,lengan=lambda s,a,no:.0006+(.0034+.0028*(1+np.sin(2*pi*s/.052+a)))*ss((s+.075)/.06))
celana('betis','kain_betis',gembung=.0025,bawah=-1.552,segitiga=5000)
sepatu('sepatu','kulit_sepatu',tepi='lis_sepatu',sol='sol')
celana('celana','kain_celana',gembung=.024,bawah=-1.190,segitiga=6500)
jubah('dolama','kain_dolama',kelim=-1.330,kerah='bulat',bahan_kerah='lis_dolama',pita=.022,kelim_pita=.016,mekar=.060,gelombang=.0200,rapat=.0135,tebal=.0080,pendek=.040,lengan=lambda s,a,no:.0100+.0014*(1+np.sin(a*3+no)),segitiga=17000,simpan_ke='luar_jubah.npz')
o=simpan_kain(); Y0=-.640
def naik(m):      # ujung depan ditarik ke atas dan diselipkan di pinggang
    V=np.array(m[0]); a=np.arctan2(V[:,0],V[:,2]+.015); f=.50+.50*ss((np.abs(a)-.35)/1.35); k=V[:,1]<Y0; s=(Y0-V[:,1])/(1.33+Y0); f=1-(1-f)*ss(s/.35); V[k,1]=Y0+(V[k,1]-Y0)*f[k]; r=1+.10*(1-f)*np.sin(np.pi*np.clip(s,0,1)); V[k,0]*=r[k]; V[k,2]*=r[k]
    n=np.zeros_like(V); T=np.asarray(m[2]); c=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]); [np.add.at(n,T[:,j],c) for j in range(3)]; n=n/(np.linalg.norm(n,axis=1,keepdims=True)+1e-12); n*=np.sign((n*m[1]).sum(1).mean()); return (V,n,*m[2:])
for n in list(o):
    if n.startswith('dolama'): o[n]=naik(o[n])
simpan('kain.npy',o); print({n:len(m[2]) for n,m in o.items()})
