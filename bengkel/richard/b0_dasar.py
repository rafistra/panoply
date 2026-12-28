exec(open(__import__('os').path.join(__import__('os').path.expanduser('~'),'Documents','Zirah Richard I','rb.py'),encoding='utf-8').read())
for n in('Cube','Light','Camera'): o=bpy.data.objects.get(n); o and bpy.data.objects.remove(o,do_unlink=True)
bahan2(); q=np.load(os.path.join(DIR,'dasar.npz'))
for n,m in(('manekin','manekin'),('tubuh','manekin'),('tangan','manekin'),('braies','kain')): dari_npz(q,n,n,m,'Manekin')
for n,m in(('celana_rantai','rantai'),('ikat_lutut','kulit'),('gambeson','lapis'),('baju_rantai','rantai'),('sarung_tangan','rantai'),('telapak','kulit'),('topi_kain','kain'),('tudung_rantai','rantai')): dari_npz(q,n,n,m,'Rantai dasar')
studio(); bpy.ops.wm.save_as_mainfile(filepath=os.path.join(DIR,'zirah_richard_I.blend'))
result={'objek':[o.name for o in bpy.data.objects],'gpu':bpy.context.scene.render.engine}
