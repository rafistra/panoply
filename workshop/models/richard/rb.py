# rb.py: alat bantu Blender untuk zirah Richard I. Koordinat situs: X kiri pemakai, Y atas, Z depan (meter)
import bpy, bmesh, os, math, json, numpy as np
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
DIR=os.path.join(os.path.expanduser('~'),'Documents','Zirah Richard I'); RD=np.radians
S2B=lambda v:np.stack([np.asarray(v)[...,0],-np.asarray(v)[...,2],np.asarray(v)[...,1]],-1)
B2S=lambda v:np.stack([np.asarray(v)[...,0],np.asarray(v)[...,2],-np.asarray(v)[...,1]],-1)
u_=lambda a:np.asarray(a,float)/np.maximum(np.linalg.norm(a,axis=-1,keepdims=True),1e-12)
ss=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
def koleksi(n):
    c=bpy.data.collections.get(n)
    if not c: c=bpy.data.collections.new(n); bpy.context.scene.collection.children.link(c)
    return c
def hapus(n):
    o=bpy.data.objects.get(n)
    if o: m=o.data; bpy.data.objects.remove(o,do_unlink=True); (m.users==0 and isinstance(m,bpy.types.Mesh)) and bpy.data.meshes.remove(m)
def gb(nm): p=os.path.join(DIR,'tekstur',nm); return bpy.data.images.load(p,check_existing=True)
def bahan(n,warna=(.8,.8,.8),logam=0.,kasar=.5,tek=None,skala=1.,kuat=1.,proj=False):
    m=bpy.data.materials.get(n) or bpy.data.materials.new(n); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); o=t.nodes.new('ShaderNodeOutputMaterial'); p=t.nodes.new('ShaderNodeBsdfPrincipled'); t.links.new(p.outputs[0],o.inputs[0]); p.inputs['Base Color'].default_value=(*warna,1); p.inputs['Metallic'].default_value=logam; p.inputs['Roughness'].default_value=kasar; m.diffuse_color=(*warna,1)
    if tek:
        c=t.nodes.new('ShaderNodeTexCoord'); mp=t.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(skala,skala,skala); t.links.new(c.outputs['UV'],mp.inputs[0])
        def T(f,non):
            i=t.nodes.new('ShaderNodeTexImage'); i.image=gb(f); i.image.colorspace_settings.name='Non-Color' if non else 'sRGB'; t.links.new(mp.outputs[0],i.inputs[0]); return i
        t.links.new(T(tek+'.jpg',0).outputs[0],p.inputs['Base Color']); r=T(tek+'_r.jpg',1); sp=t.nodes.new('ShaderNodeSeparateColor'); t.links.new(r.outputs[0],sp.inputs[0]); t.links.new(sp.outputs[1],p.inputs['Roughness']); t.links.new(sp.outputs[2],p.inputs['Metallic']); n_=T(tek+'_n.jpg',1); nm=t.nodes.new('ShaderNodeNormalMap'); nm.inputs[0].default_value=kuat; t.links.new(n_.outputs[0],nm.inputs[1]); t.links.new(nm.outputs[0],p.inputs['Normal'])
    return m
def bahan2():
    bahan('baja',(.46,.48,.51),1,.30); bahan('emas',(.86,.58,.20),1,.26); bahan('perak',(.80,.79,.76),1,.28); bahan('rantai',(.36,.38,.41),.9,.45); bahan('lapis',(.62,.50,.33),0,.92); bahan('kulit',(.16,.07,.035),0,.6); bahan('kain',(.75,.70,.58),0,.95); bahan('manekin',(.48,.42,.36),0,.62); bahan('sutra',(.35,.03,.05),0,.55); bahan('kayu',(.38,.25,.13),0,.8)
    bahan('perisai',tek='perisai'); bahan('jambul',tek='jambul'); bahan('mantel',tek='mantel'); bahan('samit',tek='samit'); bahan('sisik',tek='sisik')
def obj(n,v,f,uv=None,mat=None,kol='Richard',halus=True,sudut=35,situs=True):
    """v koordinat situs; f daftar muka; uv per titik (v ke atas)"""
    hapus(n); m=bpy.data.meshes.new(n); m.from_pydata(np.asarray(S2B(v) if situs else v,float).tolist(),[],[tuple(int(i) for i in q) for q in f]); m.update()
    if uv is not None: L=m.uv_layers.new(name='UV'); idx=np.empty(len(m.loops),int); m.loops.foreach_get('vertex_index',idx); L.data.foreach_set('uv',np.asarray(uv,float)[idx].ravel())
    o=bpy.data.objects.new(n,m); koleksi(kol).objects.link(o); mat and m.materials.append(bpy.data.materials[mat])
    if halus: m.shade_smooth(); sudut and m.set_sharp_from_angle(angle=RD(sudut))
    return o
def kisi(S,tu=False,tv=False):   # [i,j,3] -> titik, muka segi empat; tu/tv tertutup
    ni,nj=S.shape[:2]; F=[]
    for i in range(ni if tu else ni-1):
        for j in range(nj if tv else nj-1): F.append((i*nj+j,((i+1)%ni)*nj+j,((i+1)%ni)*nj+(j+1)%nj,i*nj+(j+1)%nj))
    return S.reshape(-1,3),F
def gab(L):
    V=[];F=[];U=[];k=0
    for q in L: V.append(q[0]);F+=[tuple(i+k for i in f) for f in q[1]];U.append(q[2] if len(q)>2 and q[2] is not None else np.zeros((len(q[0]),2)));k+=len(q[0])
    return np.concatenate(V),F,np.concatenate(U)
def luar(o,balik=False):   # arahkan semua muka ke luar
    b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b,faces=b.faces); balik and bmesh.ops.reverse_faces(b,faces=b.faces); b.to_mesh(o.data); b.free(); o.data.update(); return o
def terap(o):   # terapkan semua modifier
    dg=bpy.context.evaluated_depsgraph_get(); e=o.evaluated_get(dg); m=bpy.data.meshes.new_from_object(e,preserve_all_data_layers=True,depsgraph=dg); l=o.data; o.modifiers.clear(); o.data=m; m.name=o.name; l.users==0 and bpy.data.meshes.remove(l); return o
def tebal(o,t,off=-1.,rim=True): m=o.modifiers.new('tebal','SOLIDIFY'); m.thickness=t; m.offset=off; m.use_even_offset=True; m.use_rim=rim; return o
def tumpul(o,w,seg=2,sudut=30): m=o.modifiers.new('tumpul','BEVEL'); m.width=w; m.segments=seg; m.limit_method='ANGLE'; m.angle_limit=RD(sudut); m.harden_normals=False; return o
def potong(o,alat): m=o.modifiers.new('potong','BOOLEAN'); m.object=alat; m.operation='DIFFERENCE'; m.solver='EXACT'; return o
def pipa(p,r,tutup=False,ns=8,pip=(1,1)):
    p=np.asarray(p,float); t=u_(np.roll(p,-1,0)-np.roll(p,1,0)) if tutup else u_(np.gradient(p,axis=0)); a=np.cross(t[0],[.31,.87,.38]); a/=np.linalg.norm(a); S=[]; R=np.broadcast_to(np.asarray(r,float),(len(p),)); ph=np.arange(ns)*2*np.pi/ns
    for i in range(len(p)): a=a-t[i]*(a@t[i]); a/=np.linalg.norm(a); b=np.cross(t[i],a); S.append(p[i]+R[i]*(np.cos(ph)[:,None]*a*pip[0]+np.sin(ph)[:,None]*b*pip[1]))
    v,f=kisi(np.array(S),tutup,True)
    if not tutup: n=len(p); f+= [tuple(range(ns))[::-1],tuple((n-1)*ns+i for i in range(ns))]
    return v,f
def pita(p,arah,w,t,tutup=False):   # tali pipih: lebar penuh w menurut arah, tebal t
    p=np.asarray(p,float); tg=u_(np.roll(p,-1,0)-np.roll(p,1,0)) if tutup else u_(np.gradient(p,axis=0)); l=np.broadcast_to(np.asarray(arah,float),p.shape); l=u_(l-tg*(l*tg).sum(1,keepdims=True)); n=np.cross(tg,l); w=np.broadcast_to(np.asarray(w,float),(len(p),))[:,None]
    S=np.stack([p+l*w/2+n*t/2,p-l*w/2+n*t/2,p-l*w/2-n*t/2,p+l*w/2-n*t/2],1); v,f=kisi(S,tutup,True); m=len(p); return v,f if tutup else f+[(3,2,1,0),tuple((m-1)*4+i for i in range(4))]
def bola(c,r,sk=(1,1,1),seg=10,rg=6):
    th=np.arange(seg)*2*np.pi/seg; ph=np.linspace(0,np.pi,rg+1)[1:-1]; V=[[0,1,0]]+[[math.sin(p)*math.cos(t),math.cos(p),math.sin(p)*math.sin(t)] for p in ph for t in th]+[[0,-1,0]]; F=[(0,1+(i+1)%seg,1+i) for i in range(seg)]; k=len(ph)
    for a in range(k-1): F+=[(1+a*seg+i,1+a*seg+(i+1)%seg,1+(a+1)*seg+(i+1)%seg,1+(a+1)*seg+i) for i in range(seg)]
    e=len(V)-1; F+=[(e,1+(k-1)*seg+i,1+(k-1)*seg+(i+1)%seg) for i in range(seg)]; return np.array(V)*np.array(sk)*r+np.array(c),F
def bvh(*nm):
    V=[];F=[];k=0
    for n in nm: m=bpy.data.objects[n].data; v=np.empty(len(m.vertices)*3); m.vertices.foreach_get('co',v); V.append(B2S(v.reshape(-1,3))); F+=[tuple(i+k for i in p.vertices) for p in m.polygons]; k+=len(m.vertices)
    return BVHTree.FromPolygons([Vector(q) for q in np.concatenate(V)],F)
def dari_npz(q,n,nama,mat,kol): return obj(nama,q[n+'|v'],q[n+'|f'],None,mat,kol,sudut=0)
def studio():
    s=bpy.context.scene; w=s.world or bpy.data.worlds.new('W'); s.world=w; w.use_nodes=True; t=w.node_tree; t.nodes.clear(); o=t.nodes.new('ShaderNodeOutputWorld'); b=t.nodes.new('ShaderNodeBackground'); t.links.new(b.outputs[0],o.inputs[0]); p=os.path.join(bpy.utils.system_resource('DATAFILES'),'studiolights','world','studio.exr'); lp=t.nodes.new('ShaderNodeLightPath'); mx=t.nodes.new('ShaderNodeMixShader'); b2=t.nodes.new('ShaderNodeBackground'); b2.inputs[0].default_value=(.045,.10,.22,1); b.inputs[1].default_value=1.1
    if os.path.exists(p): e=t.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(p,check_existing=True); t.links.new(e.outputs[0],b.inputs[0])
    t.links.new(lp.outputs[0],mx.inputs[0]); t.links.new(b.outputs[0],mx.inputs[1]); t.links.new(b2.outputs[0],mx.inputs[2]); t.links.new(mx.outputs[0],o.inputs[0])
    l=bpy.data.objects.get('Kunci')
    if not l: l=bpy.data.objects.new('Kunci',bpy.data.lights.new('Kunci','SUN')); s.collection.objects.link(l)
    l.data.energy=2.6; l.data.angle=.12; l.rotation_euler=(RD(48),0,RD(-32)); s.render.engine='BLENDER_EEVEE'; s.view_settings.view_transform='AgX'
    try: s.eevee.use_raytracing=True; s.eevee.taa_render_samples=24
    except Exception: pass
def potret(berkas,sudut,N=640,k=4,sembunyi=(),hanya=None,fov=28):
    """sudut: daftar (az,el,y,h[,x]) derajat dan meter; hasil satu lembar gambar"""
    s=bpy.context.scene; c=bpy.data.objects.get('Kamera'); 
    if not c: c=bpy.data.objects.new('Kamera',bpy.data.cameras.new('Kamera')); s.collection.objects.link(c)
    s.camera=c; c.data.angle=RD(fov); c.data.clip_start=.02; s.render.resolution_x=s.render.resolution_y=N; s.render.resolution_percentage=100; s.render.image_settings.file_format='PNG'; st={}
    for o in s.objects:
        if o.type=='MESH': st[o]=o.hide_render; o.hide_render=o.hide_render or any(o.name.startswith(q) for q in sembunyi) or (hanya is not None and not any(o.name.startswith(q) for q in hanya))
    G=[]
    for i,a in enumerate(sudut):
        az,el,y,h=a[:4]; x=a[4] if len(a)>4 else 0; z=a[5] if len(a)>5 else 0; d=h/2/math.tan(RD(fov)/2); q=np.array([x,y,z]); p=q+d*np.array([math.sin(RD(az))*math.cos(RD(el)),math.sin(RD(el)),math.cos(RD(az))*math.cos(RD(el))]); pb,qb=Vector(S2B(p)),Vector(S2B(q)); c.location=pb; c.rotation_euler=(qb-pb).to_track_quat('-Z','Y').to_euler(); f=os.path.join(DIR,'_p.png'); s.render.filepath=f; bpy.ops.render.render(write_still=True); im=bpy.data.images.load(f); a_=np.empty(N*N*4,np.float32); im.pixels.foreach_get(a_); G.append(a_.reshape(N,N,4)); bpy.data.images.remove(im)
    for o,v in st.items(): o.hide_render=v
    r=-(-len(G)//k); O=np.zeros((r*N,k*N,4),np.float32); O[...,3]=1
    for i,g in enumerate(G): a,b=i//k,i%k; O[(r-1-a)*N:(r-a)*N,b*N:(b+1)*N]=g
    im=bpy.data.images.new('_l',k*N,r*N); im.pixels.foreach_set(O.ravel()); im.filepath_raw=os.path.join(DIR,berkas); im.file_format='JPEG'; im.save(); bpy.data.images.remove(im); os.path.exists(f) and os.remove(f)
def ekspor(nama,berkas,lokal=()):   # simpan jala jadi per sudut muka
    D={}; dg=bpy.context.evaluated_depsgraph_get(); J={}
    for n in nama:
        e=bpy.data.objects[n].evaluated_get(dg); m=e.to_mesh(); m.calc_loop_triangles(); nl=len(m.loops); vi=np.empty(nl,int); m.loops.foreach_get('vertex_index',vi); co=np.empty(len(m.vertices)*3); m.vertices.foreach_get('co',co); co=co.reshape(-1,3); no=np.array([c.vector[:] for c in m.corner_normals]); uv=np.zeros((nl,2))
        if m.uv_layers: a=np.empty(nl*2); m.uv_layers[0].data.foreach_get('uv',a); uv=a.reshape(-1,2)
        T=np.empty(len(m.loop_triangles)*3,int); m.loop_triangles.foreach_get('loops',T)
        if not n.startswith(tuple(lokal)): Mw=np.array(bpy.data.objects[n].matrix_world); co=co@Mw[:3,:3].T+Mw[:3,3]; no=no@Mw[:3,:3].T
        k=np.concatenate([vi[:,None],np.round(no*60),np.round(uv*4096)],1).astype(np.int64); _,i1,inv=np.unique(k,axis=0,return_index=True,return_inverse=True); D[n+'|v']=B2S(co[vi[i1]]).astype('f4'); D[n+'|n']=B2S(no[i1]).astype('f4'); D[n+'|u']=np.stack([uv[i1,0],1-uv[i1,1]],1).astype('f4'); D[n+'|f']=inv.ravel()[T].reshape(-1,3).astype('i4'); J[n]=[len(i1),len(D[n+'|f'])]; e.to_mesh_clear()
    np.savez_compressed(os.path.join(DIR,berkas),**D); return J
