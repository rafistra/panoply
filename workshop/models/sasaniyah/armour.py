# sabuk pinggang bermanik dan sabuk pinggul dengan tali menjuntai -> zirah.npy; juga menyimpan luar_zirah.npz untuk cadar
from toolkit import *
K=Kaku(); R=Rompi(jarak=.0050,leher=lambda z:-.128-.24*z,XB=.158,pinggang=.004); KN=muat('kain.npy')
RT=awan_titik(KN['rantai__rantai'][:3],h=.004); RT=RT[(np.abs(RT[:,0])<.182)&(RT[:,1]<-.35)|(RT[:,1]<-.62)&(np.abs(RT[:,0])<.25)]
c,nn,L=lingkar(RT,np.array([.0,-.560,0]),np.array([0,1.,0]),.036,off=.0024,ikut=.3); sabuk(K,'sabuk__kulit_sabuk',c,nn,.036,.0034)
# kelompok manik: satu di tengah dikelilingi enam
d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))]; n=22; u=(np.arange(n)+.5)/n*d[-1]; C=np.stack([np.interp(u,d,c[:,i]) for i in range(3)],1); Nq=u_(np.stack([np.interp(u,d,nn[:,i]) for i in range(3)],1))
for p,q in zip(C,Nq):
    x=u_(np.cross([0,1.,0],q)); K.bola('sabuk__perunggu',p+q*.0044,.0042,(1,1,1),0); [K.bola('sabuk__perunggu',p+q*.0040+(x*np.cos(a)+np.array([0,1.,0])*np.sin(a))*.0098,.0034,(1,1,1),0) for a in np.arange(6)*pi/3]
# sabuk pinggul miring: turun ke kanan, dengan tali menjuntai berujung perunggu
c2,n2,L2=lingkar(RT,np.array([.0,-.650,0]),u_(np.array([-.24,1.,0])),.026,off=.0024,ikut=.3); sabuk(K,'sabukpinggul__kulit_sabuk',c2,n2,.026,.0032); paku(K,'sabukpinggul__perunggu',c2[::7]+n2[::7]*.0034,n2[::7],.0060,.0030); KR=cKDTree(RT)
for xt in(-.105,-.065,-.020,.030,.075,.115):
    f=np.where(c2[:,2]>0,np.abs(c2[:,0]-xt),9); i=int(np.argmin(f)); p0=c2[i]+n2[i]*.0036; pj=.125+.020*(abs(xt)<.05); y=np.linspace(0,-pj,16); g=np.stack([0*y+xt+(c2[i,0]-xt),p0[1]+y,0*y],1); z=[]
    for q in g: k=RT[(np.abs(RT[:,0]-q[0])<.010)&(np.abs(RT[:,1]-q[1])<.010)&(RT[:,2]>0)]; z.append(k[:,2].max()+.0030 if len(k) else z[-1])
    z=np.maximum(N.gaussian_filter1d(np.maximum.accumulate(np.array(z)) if 0 else np.array(z),2,mode='nearest')+.0015,0); z[0]=max(z[0],p0[2]-.002); g[:,2]=z; w=np.array([-.0075,.0075]); G=np.stack([g+[a,0,0] for a in w],1)
    F=dari_tabel(np.linspace(0,1,16),w,G); relief_(K,'sabukpinggul__kulit_tali',F,lambda a,b:np.zeros(np.broadcast(a,b).shape+(3,))+[0,0,1.],np.linspace(0,1,16),w,0.,.0026,uv=False); e=g[-1]; B2=Kaku(); balok(B2,'sabukpinggul__perunggu',np.array([-.030,-.022,0,.004]),np.array([.002,.0095,.0098,.0086]),np.array([.0016,.0034,.0036,.0030]),3.,nn=12); [K.tambah(n_,(m[0]+e+[0,.004,.0013],*m[1:])) for n_,m in B2.hasil().items()]
o={nm:m_[:3] for nm,m_ in K.hasil().items()}; simpan('zirah.npy',o); jumlah(o)
