exec(open(__import__('os').path.join(__import__('os').path.expanduser('~'),'Documents','Zirah Richard I','Templar','rt.py'),encoding='utf-8').read())
J=ekspor([o.name for o in bpy.data.objects if o.type=='MESH' and o.name.startswith(('kabuto','gada','kering','rompi'))],'hasil.npz'); result={'jala':J,'jumlah':sum(q[1] for q in J.values())}
