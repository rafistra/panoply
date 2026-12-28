# menaikkan tepi belakang helm: python3 helm_tepi.py .029
import json,struct,base64,numpy as np,sys,scipy.sparse as sp
R=float(sys.argv[1]); d=json.load(open('arsip/helm_salib_kuningan_lurus.json')); b=bytearray(base64.b64decode(d['glb'])); L=struct.unpack('<I',b[12:16])[0]; j=json.loads(bytes(b[20:20+L])); o=28+L; ss=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1)); done=set()
naik=lambda q:R*ss((.052-q[:,2])/.085)*ss((.150-q[:,1])/.150)**.8
for n in j['nodes']:
    if 'mesh' not in n: continue
    for pr in j['meshes'][n['mesh']]['primitives']:
        i=pr['attributes']['POSITION']; x=j['accessors'][i]
        if i in done: continue
        done.add(i); v=j['bufferViews'][x['bufferView']]; s0=o+v.get('byteOffset',0)+x.get('byteOffset',0); a=np.frombuffer(bytes(b[s0:s0+x['count']*12]),'<f4').reshape(-1,3).copy()
        if n['name'].startswith('paku'):   # paku digeser utuh, bukan diregangkan
            I=j['accessors'][pr['indices']]; w=j['bufferViews'][I['bufferView']]; t={5123:'<u2',5125:'<u4'}[I['componentType']]; s1=o+w.get('byteOffset',0)+I.get('byteOffset',0); f=np.frombuffer(bytes(b[s1:s1+I['count']*np.dtype(t).itemsize]),t).astype(int).reshape(-1,3); _,u=np.unique(a.round(5),axis=0,return_inverse=True); u=u.ravel(); g=sp.coo_matrix((np.ones(len(f)*3),(u[f].ravel(),u[np.roll(f,1,1)].ravel())),shape=(u.max()+1,)*2); c=sp.csgraph.connected_components(g,directed=False)[1][u]; m=np.stack([np.bincount(c,a[:,k])/np.bincount(c) for k in range(3)],1); a[:,1]+=naik(m)[c]
        else: a[:,1]+=naik(a)
        b[s0:s0+x['count']*12]=a.astype('<f4').tobytes(); x['min']=[float(q) for q in a.min(0)]; x['max']=[float(q) for q in a.max(0)]
js=json.dumps(j,separators=(',',':')).encode(); js+=b' '*(-len(js)%4); bb=bytes(b[o:]); g=struct.pack('<III',0x46546C67,2,28+len(js)+len(bb))+struct.pack('<II',len(js),0x4E4F534A)+js+struct.pack('<II',len(bb),0x004E4942)+bb; d['glb']=base64.b64encode(g).decode(); json.dump(d,open('page/data/helm_salib_kuningan.json','w'))
