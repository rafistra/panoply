# rt.py: alat bantu untuk varian Templar; memakai rb.py dari Richard I
exec(open(__import__('os').path.join(__import__('os').path.expanduser('~'),'Documents','Zirah Richard I','rb.py'),encoding='utf-8').read())
D0=DIR; DIR=os.path.join(D0,'Templar'); os.makedirs(DIR,exist_ok=True)
def gb(nm): return bpy.data.images.load(os.path.join(D0,'tekstur',nm),check_existing=True)
def titik(o): m=o.data; v=np.empty(len(m.vertices)*3); m.vertices.foreach_get('co',v); return B2S(v.reshape(-1,3))
def ray(b,p,d,j=1.):
    h=b.ray_cast(Vector(np.asarray(p,float).tolist()),Vector(np.asarray(d,float).tolist()),j); return None if h[0] is None else (np.array(h[0][:]),np.array(h[1][:]),h[3])
def halusL(a,k,ax=0,tutup=True):
    a=np.asarray(a,float)
    for _ in range(k):
        b=np.roll(a,1,ax); c=np.roll(a,-1,ax)
        if not tutup: s=[slice(None)]*a.ndim; s[ax]=0; b[tuple(s)]=a[tuple(s)]; s[ax]=-1; c[tuple(s)]=a[tuple(s)]
        a=(b+2*a+c)/4
    return a
