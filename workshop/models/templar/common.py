"""bersama untuk paket Templar: benda dari Blender (hasil.npz), salib, pembersih jala"""
import sys,re; sys.path.insert(0,'/home/claude/zirah/bengkel/teutonik'); from shared import *; from my_helmet import helm,atlas
BL=np.load('/home/claude/zirah/bengkel/templar/hasil.npz'); D0='/home/claude/zirah/bengkel/templar/'; T0_='/tmp/tkh/t/'; os.makedirs(T0_,exist_ok=True)
def bl(n): return tuple(BL[n+'|'+k] for k in 'vnf')
def licin(m,sudut=50,rasio=1.):   # satukan titik kembar, haluskan normal kecuali di lipatan tajam
    V,i=np.unique(np.round(m[0],5),axis=0,return_inverse=True); F=i.ravel()[m[2]]; F=F[(F[:,0]!=F[:,1])&(F[:,1]!=F[:,2])&(F[:,0]!=F[:,2])]
    if rasio<1:
        import bpy; me=bpy.data.meshes.new('x'); me.from_pydata(V.tolist(),[],F.tolist()); ob=bpy.data.objects.new('x',me); bpy.context.scene.collection.objects.link(ob); d=ob.modifiers.new('d','DECIMATE'); d.ratio=rasio; e=ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); e.calc_loop_triangles(); V=np.array([q.co[:] for q in e.vertices]); F=np.array([t.vertices[:] for t in e.loop_triangles])
    t=trimesh.Trimesh(V,F,process=False); s=trimesh.graph.smooth_shade(t,angle=np.radians(sudut)) if hasattr(trimesh.graph,'smooth_shade') else t; return np.array(s.vertices),np.array(s.vertex_normals),np.array(s.faces)
def salib(cx,cy,t,l,w,naik=.44,ujung=1.25): w/=2; a,b=t*naik,t*(1-naik); u=w*ujung; return np.array([(-u,-a),(u,-a),(w,-w),(l/2,-u),(l/2,u),(w,w),(u,b),(-u,b),(-w,w),(-l/2,u),(-l/2,-u),(-w,-w)])+[cx,cy]
def pelat_helm(J): return [m for n,m in J.items() if re.search('muka_|belakang_|kabuto_tutup',n) and 'paku' not in n]
def rompi(rasio): return licin(bl('rompi__kain'),rasio=rasio)
def rompi_kurus(): m=rompi(.4); v=m[0]-m[1]*.004; c=v[m[2]].mean(1); return v,m[1],m[2][(c[:,1]<-.34)&(np.abs(c[:,0])<.215)]   # badan rompi saja, sedikit ditipiskan: menjadi bantalan baju luar
