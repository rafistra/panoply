exec(open(__import__('os').path.join(__import__('os').path.expanduser('~'),'Documents','Zirah Richard I','rb.py'),encoding='utf-8').read())
bahan2(); qz=np.load(os.path.join(DIR,'dasar.npz')); sc=bpy.context.scene; sc.gravity=(0,0,-9.81)
def tabrak(o,luar_=.004,gesek=8.):
    if not any(m.type=='COLLISION' for m in o.modifiers): o.modifiers.new('tabrak','COLLISION')
    c=o.collision; c.thickness_outer=luar_; c.thickness_inner=.02; c.cloth_friction=gesek; c.use_culling=False
# ---------- TUNIK: badan pas badan + rok kain yang dijatuhkan
for n in('_pose','mantel','_badan','_rok','tunik','tunik_rok','tunik_atas','tunik_tali'): hapus(n)
def halus1(a,k,ax):   # rata-rata melingkar (ax 0) atau lurus (ax 1)
    for _ in range(k): a=(np.roll(a,1,0)+2*a+np.roll(a,-1,0))/4 if ax==0 else (np.concatenate([a[:,:1],a[:,:-1]],1)+2*a+np.concatenate([a[:,1:],a[:,-1:]],1))/4
    return a
badan=bvh('manekin','braies','celana_rantai'); gam=bvh('gambeson'); CX,CZ_=0.,-.025
def sinar(b,th,y,R=.262,masuk=True):
    d=Vector((math.sin(th),0,math.cos(th))); rm=min(R,(.182 if y>-.70 else .215 if y>-.80 else .238)/max(abs(d.x),1e-6)) if y>-.96 else .45
    h=b.ray_cast(Vector((CX,y,CZ_))+d*rm,-d,rm) if masuk else b.ray_cast(Vector((CX,y,CZ_)),d,.45)
    return (rm-h[3] if masuk else h[3]) if h[0] is not None else np.nan
def selubung(p,z):  # jari jari selubung cembung dari penampang
    q=np.stack([p[1:-1]*0,p[1:-1]*0],1); return p
nt,ny=256,84; th=np.arange(nt)*2*np.pi/nt; yy=np.linspace(-.585,-1.515,ny)
H=np.array([[sinar(badan,t,v) for v in yy] for t in th]); H=np.nan_to_num(H,nan=0.)
# selubung cembung per ketinggian supaya kain menjembatani dua kaki
C=np.zeros_like(H); D=np.cos(th[:,None]-th[None])   # fungsi dukung
for j in range(ny): sup=(H[None,:,j]*D).max(1); C[:,j]=(sup[None]/np.where(D>.05,D,np.nan)).T[...] .T[:, :].T.min(0) if False else np.nanmin(sup[None]/np.where(D>.05,D,np.nan),1)
C=halus1(halus1(C,3,0),3,1)+.007; np.savez(os.path.join(DIR,'_selubung.npz'),C=C,yy=yy)
fs=np.cumsum(np.random.default_rng(3).uniform(.7,1.3,nt)); fs=fs/fs[-1]*2*np.pi*19
Gr=np.array([[sinar(gam,t,v,masuk=False) for v in(-1.045,-1.06,-1.075)] for t in th]); Gr=np.min(np.where(np.isnan(Gr),9,Gr),1); Gr[Gr>1]=np.nan
for _ in range(40): M_=np.fmin(np.roll(Gr,1),np.roll(Gr,-1)); Gr=np.where(np.isnan(Gr),M_,Gr)
Gr=np.min([np.roll(Gr,k) for k in range(-4,5)],0)[:,None]; Gr=halus1(Gr,30,0)-.012   # jari jari tunik di bibir baju berlapis
Cj=np.maximum.accumulate(C,1); w=ss((-.72-yy)/.34)[None]; R0_=Cj*(1-w)+np.maximum(Gr,Cj*0)*w; Cl=C+.004; R0_=np.maximum(R0_,Cl); R0_=np.maximum(halus1(halus1(R0_,4,0),4,1),Cl); t_=np.clip((-1.075-yy)/.44,0,1)[None]; R=R0_+.115*t_**1.15+(.5*.040*np.clip((-1.0-yy)/.515,0,1)**.8)[None]*(1+np.sin(fs+.5*np.sin(2*th)))[:,None]*(1+.25*np.sin(3*th+1))[:,None]
np.savez(os.path.join(DIR,'_batas.npz'),G=Gr[:,0]+.006,C=C,yy=yy)
S=np.stack([CX+np.sin(th)[:,None]*R,np.broadcast_to(yy,R.shape),CZ_+np.cos(th)[:,None]*R],-1); kel=2.3; uv=np.stack([np.repeat(np.arange(nt)[:,None]/nt*kel/.24,ny,1),np.broadcast_to(yy/.24,(nt,ny))],-1).reshape(-1,2)
v,f=kisi(S,False,False); v2=np.concatenate([v,S[0]]); uv2=np.concatenate([uv,uv[:ny]+[kel/.24-.0,0]]); 
o=obj('tunik_rok',v,f+[((nt-1)*ny+j,j,j+1,(nt-1)*ny+j+1) for j in range(ny-1)],None,'samit',sudut=0); luar(o)
L=o.data.uv_layers.new(name='UV'); ix=np.empty(len(o.data.loops),int); o.data.loops.foreach_get('vertex_index',ix); q=uv[ix].copy(); ls=np.empty(len(o.data.polygons),int); o.data.polygons.foreach_get('loop_start',ls)
i4=ix.reshape(-1,4)//ny; wr=(i4.max(1)-i4.min(1)>nt//2); q4=q.reshape(-1,4,2); q4[...,0]+=np.where(wr[:,None]&(i4==0),kel/.24,0); L.data.foreach_set('uv',q4.ravel().astype('f4'))
g=o.vertex_groups.new(name='jepit'); 
for j,wt in((0,1.),(1,1.),(2,.9),(3,.6),(4,.3)): g.add([i*ny+j for i in range(nt)],wt,'REPLACE')
c=o.modifiers.new('kain','CLOTH'); s=c.settings; s.quality=6; s.mass=.35; s.tension_stiffness=s.compression_stiffness=25; s.shear_stiffness=6; s.bending_stiffness=1.2; s.air_damping=1.5; s.vertex_group_mass='jepit'; c.collision_settings.distance_min=.004; c.collision_settings.collision_quality=2; c.collision_settings.use_self_collision=False; c.point_cache.frame_start=1; c.point_cache.frame_end=80
for n in('tubuh','celana_rantai','manekin'): tabrak(bpy.data.objects[n])
# badan atas: pakaian pas badan, longgar sedikit, dari kisi volume
def tutup_padat(o):
    b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.remove_doubles(b,verts=b.verts,dist=1e-5); bmesh.ops.holes_fill(b,edges=[e for e in b.edges if e.is_boundary],sides=0); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(o.data); b.free()
tb=obj('tunik_atas',qz['tubuh|v'],qz['tubuh|f'],None,'samit'); tutup_padat(tb)
nk=obj('_leher',qz['manekin|v'],qz['manekin|f'],None,None,'_bantu'); b=bmesh.new(); b.from_mesh(nk.data); b.verts.ensure_lookup_table(); bmesh.ops.delete(b,geom=[p for p in b.verts if not(-.27<p.co.z<-.125)],context='VERTS'); b.to_mesh(nk.data); b.free(); tutup_padat(nk)
b=bmesh.new(); b.from_mesh(tb.data); b.from_mesh(nk.data); b.to_mesh(tb.data); b.free(); hapus('_leher'); m=tb.modifiers.new('r','REMESH'); m.mode='VOXEL'; m.voxel_size=.007; terap(tb); m=tb.modifiers.new('s','SMOOTH'); m.factor=.5; m.iterations=4; terap(tb)
m=tb.modifiers.new('d','DISPLACE'); m.strength=.010; m.mid_level=0; terap(tb); m=tb.modifiers.new('r','REMESH'); m.mode='VOXEL'; m.voxel_size=.0085; terap(tb); m=tb.modifiers.new('s','SMOOTH'); m.factor=.5; m.iterations=6; terap(tb)
b=bmesh.new(); b.from_mesh(tb.data); hd=np.array([.31596,-.75591,.06942]); el=np.array([.25171,-.51813,-.03486]); dr=u_(hd-el)
def iris(p,n,buang_luar=True): bmesh.ops.bisect_plane(b,geom=b.verts[:]+b.edges[:]+b.faces[:],plane_co=Vector(S2B(np.array(p))),plane_no=Vector(S2B(np.array(n))),clear_outer=buang_luar)
def buang(fn): 
    X=B2S(np.array([p.co[:] for p in b.verts])); k=fn(X); b.verts.ensure_lookup_table(); bmesh.ops.delete(b,geom=[b.verts[i] for i in np.where(k)[0]],context='VERTS')
def iris2(p,n,fn):   # potong lurus hanya di bagian yang dipilih, buang sisi luar
    X=B2S(np.array([q.co[:] for q in b.verts])); k=fn(X); b.verts.ensure_lookup_table(); V=[b.verts[i] for i in np.where(k)[0]]; vs=set(V); F=[q for q in b.faces if all(v in vs for v in q.verts)]; E=[q for q in b.edges if all(v in vs for v in q.verts)]
    bmesh.ops.bisect_plane(b,geom=V+E+F,plane_co=Vector(S2B(np.array(p,float))),plane_no=Vector(S2B(np.array(n,float))),clear_outer=True)
iris2([0,-.186,-.03],[0,1,.28],lambda X:X[:,1]>-.32); iris2([0,-.628,0],[0,-1,0],lambda X:(np.abs(X[:,0])<.215)&(X[:,1]<-.55))
for sg in(1,-1): iris2((hd-dr*.018)*[sg,1,1],dr*[sg,1,1],lambda X:(X[:,0]*sg>.24)&(X[:,1]<-.6))
b.to_mesh(tb.data); b.free(); tb.data.shade_smooth()
sc.frame_set(1); h_=bvh('celana_rantai','manekin','braies'); e_=[float((R-H)[:,j].min()) for j in range(0,ny,8)]; result={'jarak':np.round(e_,3).tolist(),'y':yy[::8].round(2).tolist(),'Gr_C':np.round((Gr[:,0]-C[:,np.argmin(abs(yy+1.06))])[::16],3).tolist()}
