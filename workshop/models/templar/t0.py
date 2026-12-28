exec(open(__import__('os').path.join(__import__('os').path.expanduser('~'),'Documents','Zirah Richard I','Templar','rt.py'),encoding='utf-8').read())
f=os.path.join(DIR,'zirah_templar.blend')
if bpy.data.filepath!=f: bpy.ops.wm.save_as_mainfile(filepath=f)
for k in('Richard','Ekspor'):
    c=bpy.data.collections.get(k)
    if c:
        for o in list(c.objects): bpy.data.objects.remove(o,do_unlink=True)
        bpy.data.collections.remove(c)
for n in('_pose','_alat'): hapus(n)
bpy.data.orphans_purge(do_recursive=True); bahan2(); bahan('besi',(.40,.42,.45),1,.36); bahan('wolputih',(.86,.82,.73),0,.95); bahan('gelap',(.075,.065,.065),0,.95); bahan('kulitmuda',(.34,.18,.09),0,.65)
bpy.ops.wm.save_mainfile(); result={'berkas':bpy.data.filepath,'objek':{o.name:len(o.data.polygons) for o in bpy.data.objects if o.type=='MESH'}}
