"""tiap langkah: hanya benda yang sudah dipakai; kelompok potongan yang tidak tersambung (<= 4 mm) ke manekin dilaporkan"""
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel'); from modelkit import *
import scipy.sparse as sp; from scipy.sparse.csgraph import connected_components as cc
z=json.load(open(AKAR+'/page/armours/milan/armour.json')); M,Bb,E,j=buka_glb(AKAR+'/page/armours/milan/model.json'); U=z['urut']; ik=z['ikut']
for t in map(float,sys.argv[1:]):
    ps=pose_pada(j['gerak'],t); R_,T_=dunia(ps); C=[]
    for n,m in M.items():
        g='helm' if n.startswith('kabuto') else n.split('__')[0]
        if '__' in n and U.index(ik.get(g,g))+1>t: continue
        V=m[0]
        if n in Bb: V=posekan(n,m,ps,Bb[n])[0]
        elif g in j['benda']: k=[k for k in j['benda'][g] if k['t']<=t][-1]; V=Ro.from_quat(k['q']).apply(V)+k['p']
        _,q=np.unique(np.round(V,5),axis=0,return_inverse=True); q=q.ravel(); f=q[m[2]]; e=np.concatenate([f[:,[0,1]],f[:,[1,2]]]); _,l=cc(sp.coo_matrix((np.ones(len(e)),e.T),(q.max()+1,)*2),False); l=l[f[:,0]]
        for c in np.unique(l): C.append((n,titik_permukaan(V,m[2][l==c],.003)))
    I=np.concatenate([np.full(len(p),i) for i,(_,p) in enumerate(C)]); K=cKDTree(np.concatenate([p for _,p in C])); pr=K.query_pairs(.004,output_type='ndarray'); a,b=I[pr[:,0]],I[pr[:,1]]; _,l=cc(sp.coo_matrix((np.ones(len(a)),(a,b)),(len(C),)*2),False); d=l[[i for i,(n,_) in enumerate(C) if n=='manekin'][0]]
    L={}
    for i,(n,p) in enumerate(C):
        if l[i]!=d: L.setdefault(l[i],[]).append((n,p.mean(0).round(2).tolist()))
    print('langkah',t,'potongan',len(C),'lepas:',[(len(x),x[:3]) for x in L.values()][:12])
