# bulu pendek berlapis di atas permukaan mana pun; dijalankan lewat exec (memakai kelas Kulit dan alat dari toolkit)
def sebar(T,r,rng):      # titik berjarak paling sedikit r (sebaran merata acak); T (n,3). Hasil: nomor titik terpilih
    kt=cKDTree(T); u=rng.permutation(len(T)); mati=np.zeros(len(T),bool); o=[]
    for i in u:
        if not mati[i]: o.append(i); mati[kt.query_ball_point(T[i],r)]=True
    return np.array(o)
def bulu_(KZ,P0,D0,L,w,warna,rng,naik=(.0008,.0052),nu=4,nv=5,tegak=0.,lengkung=.0016):
    """bulu dari pangkal P0 ke arah D0 di atas permukaan KZ: panjang L, lebar w (boleh per bulu). naik = jarak dari permukaan di pangkal dan di ujung. Hasil jala dengan uv dan warna titik, tiap bulu nu x nv titik"""
    n=len(P0); L,w=[np.broadcast_to(np.asarray(v,float),(n,)) for v in(L,w)]; N0=KZ.n(P0); D=u_(D0-N0*(D0*N0).sum(1,keepdims=True)); S=np.cross(D,N0); U=np.linspace(-1,1,nu); V=np.linspace(0,1,nv)
    lb=np.interp(V,[0,.12,.45,.75,.90,1.],[.55,.80,1.,.96,.70,.30]); Q=P0[:,None,None]+S[:,None,None]*(w[:,None]*.5*lb[None])[:,None,:,None]*U[None,:,None,None]+D[:,None,None]*(L[:,None]*(V[None]))[:,None,:,None]
    q=Q.reshape(-1,3); off=(naik[0]+(naik[1]-naik[0])*V)[None,None]+lengkung*(1-U**2)[None,:,None]*V[None,None]**.5+rng.uniform(0,.0011,n)[:,None,None]+tegak*V[None,None]**2*L[:,None,None]; q=KZ.tempel(q,0.,3); q=q+KZ.n(q)*np.broadcast_to(off,Q.shape[:3]).reshape(-1,1); G=q.reshape(n,nu,nv,3)
    du=np.gradient(G,axis=1); dv=np.gradient(G,axis=2); nn=u_(np.cross(du,dv)); nn=nn*np.sign((nn*N0[:,None,None]).sum(-1,keepdims=True)); i,j=np.meshgrid(np.arange(nu-1),np.arange(nv-1),indexing='ij'); a=(i*nv+j).ravel(); f=np.concatenate([np.stack([a,a+1,a+nv+1],1),np.stack([a,a+nv+1,a+nv],1)]); p=G[0].reshape(-1,3); 
    if (np.cross(p[f[0,1]]-p[f[0,0]],p[f[0,2]]-p[f[0,0]])@nn[0].reshape(-1,3)[f[0,0]])<0: f=f[:,::-1]
    F=(f[None]+np.arange(n)[:,None,None]*nu*nv).reshape(-1,3); uv=np.broadcast_to(np.stack(np.meshgrid((U+1)/2,V,indexing='ij'),-1),(n,nu,nv,2)).reshape(-1,2); C=np.broadcast_to(warna[:,None,None],(n,nu,nv,3))*np.interp(V,[0,.5,.85,1.],[.55,.85,1.05,1.12])[None,None,:,None]; return G.reshape(-1,3),nn.reshape(-1,3),F,uv.copy(),np.clip(C,0,1).reshape(-1,3)
