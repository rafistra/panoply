exec(open(__import__('os').path.join(__import__('os').path.expanduser('~'),'Documents','Zirah Richard I','rb.py'),encoding='utf-8').read())
NU,NR=140,92; m=bpy.data.objects['mantel']; X=np.empty(len(m.data.vertices)*3); m.data.vertices.foreach_get('co',X); X=B2S(X.reshape(-1,3)).reshape(NU,NR,3)
# bis emas di tepi mantel, satu untai tertutup
kn=np.concatenate([X[::2,0],X[-1,1::2],X[::-1,-1][1::1],X[0,::-1][1:-1:2]]); v,f=pipa(kn,.0024,True,ns=6); luar(obj('mantel_bis',v,f,None,'emas',sudut=0))
# rok dibelah: bagian yang tertutup baju ikut tunik_atas
def belah(o,y,nama):
    c=bpy.data.objects.get(nama); hapus(nama); d=o.data.copy(); c=bpy.data.objects.new(nama,d); koleksi('Ekspor').objects.link(c)
    for q,atas in((d,True),):
        b=bmesh.new(); b.from_mesh(q); bmesh.ops.delete(b,geom=[g for g in b.faces if (g.calc_center_median().z<y)==atas],context='FACES'); b.to_mesh(q); b.free()
    return c
o=bpy.data.objects['tunik_rok']
if len(o.data.vertices)==256*84 and not o.get('rata'):   # hilangkan tonjolan mendatar di pinggul
    Y=np.empty(256*84*3); o.data.vertices.foreach_get('co',Y); Y=B2S(Y.reshape(-1,3)).reshape(256,84,3); r=np.hypot(Y[...,0],Y[...,2]+.025); r0=r.copy(); yy=Y[...,1]; w=ss((-.80-yy)/.10)*ss((yy+1.24)/.12)
    for _ in range(160): r[:,1:-1]+=w[:,1:-1]*.5*((r[:,:-2]+r[:,2:])/2-r[:,1:-1])
    r=np.where(yy>-1.088,np.minimum(r,r0+.004),r); k=r/r0; Y[...,0]*=k; Y[...,2]=-.025+(Y[...,2]+.025)*k; o.data.vertices.foreach_set('co',S2B(Y.reshape(-1,3)).ravel()); o.data.update(); o['rata']=1
belah(o,-.985,'e_rok_atas'); hapus('e_rok'); d=o.data.copy(); c=bpy.data.objects.new('e_rok',d); koleksi('Ekspor').objects.link(c); b=bmesh.new(); b.from_mesh(d); bmesh.ops.delete(b,geom=[g for g in b.faces if g.calc_center_median().z>=-.985],context='FACES'); b.to_mesh(d); b.free()
def salin(n,rasio,ke=None):
    ke=ke or 'e_'+n; 
    if ke!=n: hapus(ke); s=bpy.data.objects[n]; c=bpy.data.objects.new(ke,s.data.copy()); c.matrix_world=s.matrix_world; koleksi('Ekspor').objects.link(c)
    c=bpy.data.objects[ke]; m=c.modifiers.new('d','DECIMATE'); m.ratio=rasio; terap(c); return ke
salin('e_rok_atas',.35,'e_rok_atas'); salin('e_rok',.58,'e_rok'); salin('tunik_atas',.24); salin('mantel',.78); salin('kabuto_batok__baja',.62); salin('kabuto_muka__baja',.8); salin('kabuto_pita__emas',.75); salin('perisai_muka',.62); salin('kabuto_dalam__lapis',.7)
ganti={'mantel','tunik_atas','kabuto_batok__baja','kabuto_muka__baja','kabuto_pita__emas','perisai_muka','kabuto_dalam__lapis'}
nama=[q.name for q in koleksi('Richard').objects if q.name not in ganti|{'tunik_rok'}]+['e_rok','e_rok_atas']+['e_'+g for g in ganti]
bpy.context.view_layer.update(); J=ekspor(nama,'hasil.npz',('pedang','perisai','e_perisai'))
koleksi('Ekspor').hide_render=True; lc=bpy.context.view_layer.layer_collection.children.get('Ekspor'); lc.hide_viewport=True
potret('lihat_perisai.jpg',[(48,3,-.62,1.0,.27,.30),(100,10,-.62,1.0,.27,.30)],N=640,k=2,hanya=('perisai',))
bpy.ops.wm.save_mainfile(); result={'jala':J,'jumlah':sum(q[1] for q in J.values())}
