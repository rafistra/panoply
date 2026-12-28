exec(open(__import__('os').path.join(__import__('os').path.expanduser('~'),'Documents','Zirah Richard I','Templar','rt.py'),encoding='utf-8').read())
info={}
def nolkan(o,fn):   # potong jala persis di garis fn=0, buang sisi fn>0
    b=bmesh.new(); b.from_mesh(o.data); b.verts.ensure_lookup_table(); X=B2S(np.array([v.co[:] for v in b.verts])); g=fn(X); g=np.where(np.abs(g)<4e-4,0,g); nl=set(np.where(g==0)[0].tolist()); nv=[b.verts[i] for i in nl]
    for e in list(b.edges):
        i,j=e.verts[0].index,e.verts[1].index
        if i<len(g) and j<len(g) and g[i]*g[j]<0: _,v=bmesh.utils.edge_split(e,e.verts[0],float(g[i]/(g[i]-g[j]))); nv.append(v)
    ns=set(nv)
    for f in list(b.faces):
        q=[v for v in f.verts if v in ns]
        if len(q)==2 and not any(e.verts[0] in q and e.verts[1] in q for e in f.edges): bmesh.utils.face_split(f,q[0],q[1])
    b.verts.ensure_lookup_table(); X=B2S(np.array([v.co[:] for v in b.verts])); g=fn(X); bmesh.ops.delete(b,geom=[v for v,k in zip(b.verts,g) if k>2e-4 and v not in ns],context='VERTS'); bmesh.ops.delete(b,geom=[f for f in b.faces if fn(B2S(np.array(f.calc_center_median()[:])[None]))[0]>1e-4],context='FACES'); bmesh.ops.delete(b,geom=[v for v in b.verts if not v.link_faces],context='VERTS'); b.to_mesh(o.data); b.free()
# ---- badan rompi: kulit badan ditarik keluar sampai menutup baju rantai
bj=bpy.data.objects['baju_rantai']; V=titik(bj); F=[tuple(p.vertices) for p in bj.data.polygons]; lim=lambda y:np.where(y>-.31,.176,np.where(y>-.70,.188,.232)); C=np.array([V[list(f)].mean(0) for f in F]); Fk=[f for f,c in zip(F,C) if abs(c[0])<lim(c[1]) and c[1]>-.80]
br=BVHTree.FromPolygons([Vector(p) for p in V.tolist()],Fk)
bahan('kainrompi',(.30,.20,.12),0,.9); hapus('rompi__kain'); hapus('_tb'); tb=bpy.data.objects['tubuh']; o=obj('_tb',titik(tb),[tuple(p.vertices) for p in tb.data.polygons],None,None)
def padat_(o):
    b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.remove_doubles(b,verts=b.verts,dist=1e-5); bmesh.ops.holes_fill(b,edges=[e for e in b.edges if e.is_boundary],sides=0); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(o.data); b.free()
padat_(o); nolkan(o,lambda P:np.maximum(np.abs(P[:,0])-.170,-.50-P[:,1])); padat_(o)
nt=96; th=np.arange(nt)*2*np.pi/nt; ys=np.linspace(-.325,-.800,48); R=np.zeros((48,nt))
for i,y in enumerate(ys):
    for j,t in enumerate(th):
        d=np.array([math.sin(t),0,math.cos(t)]); r=min(.30,(lim(y)+.004)/max(abs(d[0]),1e-6)); h=br.ray_cast(Vector((np.array([0,y,-.02])+d*r).tolist()),Vector((-d).tolist()),r); R[i,j]=r-h[3] if h[0] is not None else 0
Dc=np.cos(th[:,None]-th[None]); R=np.array([np.nanmin((r_[None]*Dc).max(1)[None]/np.where(Dc>.05,Dc,np.nan),1) for r_ in R])*.5+R*.5; R=halusL(halusL(R,4,1),5,0,False)
S=np.stack([np.sin(th)[None]*R,np.repeat(ys[:,None],nt,1),-.02+np.cos(th)[None]*R],-1); v,f=kisi(S,False,True); f+=[tuple(range(nt)),tuple(47*nt+i for i in range(nt))[::-1]]; t_=bpy.data.objects['_tb']; Vt=titik(t_); k_=len(v); o=obj('rompi__kain',np.concatenate([v,Vt]),f+[tuple(i+k_ for i in p.vertices) for p in t_.data.polygons],None,'kainrompi'); hapus('_tb'); b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(o.data); b.free()
for vs,it in((.010,14),(.0075,14)):
    m=o.modifiers.new('r','REMESH'); m.mode='VOXEL'; m.voxel_size=vs; terap(o); m=o.modifiers.new('s','SMOOTH'); m.factor=.5; m.iterations=it; terap(o)
    X=titik(o); n_=np.empty(len(X)*3); o.data.vertices.foreach_get('normal',n_); n_=B2S(n_.reshape(-1,3)); s=np.zeros(len(X)); kena=np.zeros(len(X),bool)
    for i in range(len(X)):
        h=br.ray_cast(Vector((X[i]+n_[i]*.060).tolist()),Vector((-n_[i]).tolist()),.075)
        if h[0] is not None: s[i]=.060-h[3]; kena[i]=True
    E=np.array([e.vertices[:] for e in o.data.edges]); 
    def rata(a):
        q=np.zeros(len(X)); w=np.zeros(len(X)); np.add.at(q,E[:,0],a[E[:,1]]); np.add.at(q,E[:,1],a[E[:,0]]); np.add.at(w,E[:,0],1); np.add.at(w,E[:,1],1); return q/np.maximum(w,1)
    for _ in range(60): s=np.where(kena,s,rata(s))
    t=s.copy()
    for _ in range(14): t=np.maximum(rata(np.maximum(t,s)),s)
    for _ in range(12): t=.5*t+.5*rata(t)
    X=X+n_*(np.maximum(t,s)+.0035)[:,None]; o.data.vertices.foreach_set('co',S2B(X).ravel()); o.data.update()
m=o.modifiers.new('s','SMOOTH'); m.factor=.5; m.iterations=10; terap(o)
# ---- potongan: leher, ketiak, bibir bawah, belahan punggung
def garis(P):
    x,y,z=np.abs(P[:,0]),P[:,1],P[:,2]; q=ss((z+.075)/.07); leh=(.104-.004*q)-np.sqrt(x**2+((y+.170+.030*q)*(1+.05*q))**2); ket=x-np.interp(y,[-.50,-.40,-.375,-.35,-.31,-.26,-.20],[.40,.40,.200,.170,.154,.150,.152]); bwh=-.735-y; return np.maximum(np.maximum(leh,ket),bwh)
nolkan(o,garis); nolkan(o,lambda P:np.where(P[:,2]<-.04,.0045-np.abs(P[:,0]),-1.)); m=o.modifiers.new('s','SMOOTH'); m.factor=.3; m.iterations=1; terap(o); luar(o)
# ---- pelat tegak: garis sela sedikit masuk, ruang pelat sedikit menonjol
X=titik(o); n_=np.empty(len(X)*3); o.data.vertices.foreach_get('normal',n_); n_=B2S(n_.reshape(-1,3)); th=np.arctan2(X[:,0]/.19,(X[:,2]+.02)/.145); nk=14; ph=(th/(2*np.pi)*nk+.5)%1; d=np.abs(ph-.5)*2; yt,yb=-.445,-.722
w=ss((yt-X[:,1])/.016)*ss((X[:,1]-yb)/.012); a=w*(ss((1-d)/.22)*.0024); X=X+n_*a[:,None]; o.data.vertices.foreach_set('co',S2B(X).ravel()); o.data.update()
m=o.modifiers.new('d','SUBSURF'); m.levels=0; o.modifiers.remove(m); info['kain']=len(o.data.polygons)
# tepi: bis kulit
b=bmesh.new(); b.from_mesh(o.data); E=[e for e in b.edges if e.is_boundary]; nb={}
for e in E: i,j=e.verts[0].index,e.verts[1].index; nb.setdefault(i,[]).append(j); nb.setdefault(j,[]).append(i)
b.free(); X=titik(o); L=[]; sisa=set(nb); info['tepi']=[]
while sisa:
    a=next(iter(sisa)); c=[a]; sisa.discard(a)
    while True:
        q=[j for j in nb[c[-1]] if j in sisa]
        if not q: break
        c.append(q[0]); sisa.discard(q[0])
    if len(c)>12: P=halusL(X[c],3); L.append(pipa(P,.0024,True,6)); info['tepi'].append(len(c))
luar(obj('rompi__kulit',*gab(L)[:2],None,'kulit',sudut=0)); tebal(o,.0030,-1.); o.modifiers['tebal'].use_even_offset=False; terap(o)
rm=bvh('rompi__kain'); K=[]; S_=[]
def tmp(t,y): d=np.array([math.sin(t),0,math.cos(t)]); h=ray(rm,np.array([0,y,-.02])+d*.34,-d,.3); return h
for i in range(nk):
    for dt in(-.27,.27):
        t=(i+dt)*2*np.pi/nk; t=math.atan2(math.sin(t)*.19,math.cos(t)*.145)
        for y in(-.478,-.596,-.704):
            h=tmp(t,y)
            if h and abs(h[0][0])<.24 and not(h[0][2]<-.04 and abs(h[0][0])<.012): K.append(bola(h[0]+h[1]*.0006,.0040,(1,1,1),8,5))
for x,y in((.055,-.335),(.105,-.335),(.055,-.385),(.105,-.385),(.120,-.285),(.120,-.250)):
    for s in(1,-1):
        for zz in(1,-1):
            h=ray(rm,[x*s,y,.34*zz],[0,0,-zz],.5)
            if h: K.append(bola(h[0]+h[1]*.0006,.0040,(1,1,1),8,5))
luar(obj('rompi__paku',*gab(K)[:2],None,'besi',sudut=0))
# tiga sabuk pengikat di punggung
G=[]
for y in(-.345,-.500,-.665):
    x=np.linspace(-.062,.066,26); H=[ray(rm,[q if abs(q)>.010 else math.copysign(.010,q+1e-9),y,-.34],[0,0,1],.5) for q in x]; ok=[i for i,h in enumerate(H) if h and h[0][2]<-.02]; info[f'sabuk{y}']=len(ok)
    if len(ok)<8: continue
    P=np.stack([x,0*x+y,np.interp(x,x[ok],[H[i][0][2]-.0026 for i in ok])],1); P=halusL(P,4,0,False); S_.append(pita(P,[0,1,0],.019,.0024)); c=P[17]+np.array([0,0,-.0026]); t=u_(P[18]-P[16]); q=np.linspace(0,2*np.pi,26,endpoint=False); G.append(pipa(c+np.sign(np.cos(q))[:,None]*(np.abs(np.cos(q))**.6)[:,None]*t*.0090+(np.sign(np.sin(q))*np.abs(np.sin(q))**.6)[:,None]*np.array([0,1,0])*.0135,.0018,True,7)); G.append(pipa(np.array([c-t*.009,c+[0,0,-.0018],c+t*.0100+np.array([0,0,-.0012])]),.0013,ns=6))
    for i in(1,3): G.append(bola(P[i]+[0,0,-.0014],.0030,(1,1,1),8,5))
    G.append(bola(P[-2]+[0,0,-.0014],.0030,(1,1,1),8,5))
luar(obj('rompi__sabuk',*gab(S_)[:2],None,'kulit',sudut=40)); luar(obj('rompi__besi',*gab(G)[:2],None,'besi',sudut=0))
studio(); potret('l4.jpg',[(25,8,-.45,.72),(90,4,-.45,.72),(180,6,-.45,.72),(0,60,-.45,.72)],N=560,k=4,hanya=('rompi','baju_rantai','manekin'))
bpy.ops.wm.save_mainfile(); info['muka']={o.name:len(o.data.polygons) for o in bpy.data.objects if o.name.startswith('rompi')}; result=info
