exec(open(__import__('os').path.join(__import__('os').path.expanduser('~'),'Documents','Zirah Richard I','rb.py'),encoding='utf-8').read())
bahan2(); qz=np.load(os.path.join(DIR,'dasar.npz')); sc=bpy.context.scene
# ---------- rapikan rok tunik: terapkan hasil jatuh, jepit ke dalam baju berlapis
o=bpy.data.objects['tunik_rok']
if o.modifiers:
    terap(o); o.vertex_groups.clear(); X=np.empty(len(o.data.vertices)*3); o.data.vertices.foreach_get('co',X); X=B2S(X.reshape(-1,3)); g=bvh('gambeson'); CZ_=-.025; n=0
    B_=np.load(os.path.join(DIR,'_batas.npz')); G_,C_,yy=B_['G'],B_['C'],B_['yy']; nt=len(G_)
    def ambil(A,x,z,y=None):
        a=(math.atan2(x,z-CZ_)%(2*np.pi))/(2*np.pi)*nt; i0=int(a)%nt; q=a-int(a)
        if y is None: return A[i0]*(1-q)+A[(i0+1)%nt]*q
        j=min(max(int(round(np.interp(-y,-yy,np.arange(len(yy))))),0),len(yy)-1); return A[i0,j]*(1-q)+A[(i0+1)%nt,j]*q
    for i in range(len(X)):
        x,y,z=X[i]; r=math.hypot(x,z-CZ_); r2=r
        if -1.36<y<-.97: hi=ambil(G_,x,z)+max(0,-1.085-y)*.42; r2=min(r,hi)
        if y>-1.0: r2=max(r2,ambil(C_,x,z,y)-.002)
        if r2!=r: X[i,0]*=r2/r; X[i,2]=CZ_+(z-CZ_)*r2/r; n+=1
    o.data.vertices.foreach_set('co',S2B(X).ravel()); o.data.update()
    e=bpy.data.objects['tunik_atas']; Y=np.empty(len(e.data.vertices)*3); e.data.vertices.foreach_get('co',Y); Y=B2S(Y.reshape(-1,3))
    for i in range(len(Y)):
        x,y,z=Y[i]
        if y<-.52 and abs(x)<.215: w=ss((-.52-y)/.07); r=math.hypot(x,z-CZ_); q=max(r,ambil(C_,x,z,-.60)+.004); k=(r+(q-r)*w)/r; Y[i]=[x*k,y,CZ_+(z-CZ_)*k]
    e.data.vertices.foreach_set('co',S2B(Y).ravel()); e.data.update()
    # tali pinggang tunik
    b=bvh('tunik_rok','tunik_atas'); P=[]
    for t in np.linspace(0,2*np.pi,96,endpoint=False):
        d=Vector((math.sin(t),0,math.cos(t))); r=[]
        for y in(-.617,-.607,-.597):
            rm=min(.3,.19/max(abs(d.x),1e-6)); h=b.ray_cast(Vector((0,y,CZ_))+d*rm,-d,rm); r.append(rm-h[3] if h[0] is not None else .1)
        P.append([d.x*max(r),-.607,CZ_+d.z*max(r)])
    P=np.array(P)
    for _ in range(3): P=(np.roll(P,1,0)+2*P+np.roll(P,-1,0))/4
    v,f=pita(P,[0,1,0],.026,.007,True); luar(obj('tunik_tali',v,f,None,'sutra',sudut=60))
# ---------- MANTEL setengah lingkaran, digantung ke belakang
hapus('mantel'); hapus('_pose')
V=[];F=[];k=0
for n in('8.6','9.4','9.52','9.76','10','11'): v=qz[f'pose{n}|v']; V.append(v); F+=(qz[f'pose{n}|f']+k).tolist(); k+=len(v)
for n in('tudung_rantai','gambeson','tunik_rok'):
    m=bpy.data.objects[n].data; v=np.empty(len(m.vertices)*3); m.vertices.foreach_get('co',v); V.append(B2S(v.reshape(-1,3))); m.calc_loop_triangles(); F+=(np.array([t.vertices[:] for t in m.loop_triangles])+k).tolist(); k+=len(v)//3
p=obj('_pose',np.concatenate(V),F,None,None,'_bantu',sudut=0); m=p.modifiers.new('r','REMESH'); m.mode='VOXEL'; m.voxel_size=.009; terap(p)
b=bmesh.new(); b.from_mesh(p.data); b.faces.ensure_lookup_table(); lih=np.zeros(len(b.faces),bool); best=[]
for f0 in b.faces:   # hanya kulit luar yang dipakai
    if lih[f0.index]: continue
    st=[f0]; lih[f0.index]=True; g_=[]
    while st:
        a=st.pop(); g_.append(a)
        for e in a.edges:
            for l in e.link_faces:
                if not lih[l.index]: lih[l.index]=True; st.append(l)
    if len(g_)>len(best): best=g_
bs=set(best); bmesh.ops.delete(b,geom=[q for q in b.faces if q not in bs],context='FACES'); b.to_mesh(p.data); b.free()
T=bvh('_pose'); leher=bvh('tudung_rantai')
R0,TH,LM=.27,RD(47),1.20; nu,nr=140,92; u=np.linspace(-1,1,nu); r=np.linspace(0,1,nr)*LM
rata=np.stack([(R0+r[None])*np.sin(u[:,None]*TH),-(R0+r[None])*np.cos(u[:,None]*TH)],-1)
# garis leher di atas tudung rantai: tengkuk tinggi, depan turun ke tulang selangka
A=RD(125); N=[]
for a in u*A:
    x,z=math.sin(a)*.131,-.03-math.cos(a)*(.102 if abs(a)<np.pi/2 else .135); h=T.ray_cast(Vector((x,-.135,z)),Vector((0,-1,0)),.3); N.append([x,(h[0].y if h[0] is not None else -.22)+.010,z])
N=np.array(N)
for _ in range(3): N[1:-1]=(N[:-2]+2*N[1:-1]+N[2:])/4
S=np.zeros((nu,nr,3)); sg=np.sign(u); au=np.abs(u); kd=ss((au-.42)/.5)
def bez(P,n):   # kurva halus lewat titik kendali, dibagi menurut panjang
    P=np.array(P,float); Q=np.concatenate([[2*P[0]-P[1]],P,[2*P[-1]-P[-2]]]); o=[]
    for i in range(1,len(Q)-2):
        t=np.linspace(0,1,40,endpoint=False)[:,None]; p0,p1,p2,p3=Q[i-1:i+3]; o.append(.5*(2*p1+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3))
    o=np.concatenate(o+[P[-1:]]); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(o,axis=0),axis=1))]; return np.stack([np.interp(np.linspace(0,s[-1],n),s,o[:,k]) for k in range(3)],1)
for i in range(nu):
    x=u[i]; k=kd[i]; q=N[i]; at=np.array([q[0]*1.32+sg[i]*.012*k,q[1]+.004,q[2]*(1-k)+(-.045)*k-.012*(1-k)]); pu=np.array([x*.265,-.335,-.175-.015*(1-k)]); tg=np.array([x*.315,-.62,-.215]); kl=np.array([x*.40,-1.33+.05*k,-.285])
    S[i]=bez([q,at,pu,tg,kl] if k>.05 else [q,pu,tg,kl],nr)
def tolak(S,jr,k=1.):   # dorong keluar dari badan di semua sikap lengan
    for i in range(nu):
        for j in range(2,nr):
            if S[i,j,1]<-.75: break
            p_=Vector(S[i,j]); h=T.find_nearest(p_,.12)
            if h[0] is None: continue
            d=(p_-h[0]).dot(h[1]); 
            if d<jr: S[i,j]+=np.array(h[1])*(jr-d)*k
    return S
def tolak2(S):
    for it in range(5):
        S=tolak(S,.013); Z=S.copy(); Z[1:-1,1:-1]=(S[:-2,1:-1]+S[2:,1:-1]+S[1:-1,:-2]+S[1:-1,2:]+2*S[1:-1,1:-1])/6; S=Z
    return tolak(S,.013)
# arah muka benda bantu harus keluar
S=tolak2(S); yv=S[...,1]; lp=.040*ss((-.30-yv)/.55)*np.sin(u*np.pi*8.5+.7+.5*np.sin(u*5))[:,None]*(1+.25*np.sin(u*13)[:,None]); S[...,2]+=lp-np.abs(lp).max(0)[None]*.75
v,f=kisi(S); uv=(rata/.36).reshape(-1,2); o=obj('mantel',v,f,uv,'mantel',sudut=0)
g=o.vertex_groups.new(name='jepit'); W=1-ss((-.30-yv)/.09); W[:,:2]=1
for i in range(nu):
    for j in range(nr):
        if W[i,j]>.002: g.add([i*nr+j],float(W[i,j]),'REPLACE')
c=o.modifiers.new('kain','CLOTH'); s=c.settings; s.quality=6; s.mass=.45; s.tension_stiffness=s.compression_stiffness=20; s.shear_stiffness=5; s.bending_stiffness=1.6; s.air_damping=2.; s.vertex_group_mass='jepit'; q=c.collision_settings; q.distance_min=.006; q.collision_quality=2; q.use_self_collision=False; c.point_cache.frame_start=1; c.point_cache.frame_end=120
for n in('tubuh','celana_rantai','manekin'):
    e=bpy.data.objects[n]; [e.modifiers.remove(m) for m in list(e.modifiers) if m.type=='COLLISION']
p.modifiers.new('tabrak','COLLISION'); cc=p.collision; cc.thickness_outer=.006; cc.thickness_inner=.03; cc.cloth_friction=6; cc.use_culling=False; p.hide_render=True; p.hide_set(False); sc.frame_set(1); result={'n':len(v),'leher':N[[0,nu//2,-1]].round(3).tolist(),'pose':len(p.data.vertices),'N':N[::20].round(3).tolist()}
