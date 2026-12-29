import sys,json; sys.path.insert(0,'/home/claude/zirah/bengkel')
from modelkit import *
from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
P=json.load(open('web/src/data/armours.json')); L=[('ksatria','mannequin_male'),('samurai','mannequin_samurai'),('mamluk','mannequin_mamluk')]+[(p,f'page/armours/{p}/model.json') for p in P]
for id,f in L:
    M,B,E,j=buka_glb(f); print('\n##',id)
    for n,m in M.items():
        if n.startswith(('kabuto','manekin','tangan','tubuh','tarik0','lepas','tarik')): continue
        v=np.asarray(m[0],float); F=np.asarray(m[2]); _,i=np.unique(np.round(v*2e4).astype(int),axis=0,return_inverse=True); i=i.ravel(); q=i[F]; c,l=connected_components(coo_matrix((np.ones(len(q)*2),(np.r_[q[:,0],q[:,1]],np.r_[q[:,1],q[:,2]])),shape=(i.max()+1,)*2),directed=False); lv=l[i]; K=[]
        for a in range(c): p=v[lv==a]; b0,b1=p.min(0),p.max(0); K.append((np.linalg.norm(b1-b0),(b0+b1)/2,b1-b0))
        K.sort(key=lambda k:-k[0]); s=' '.join('%.2f(%s|%s)'%(k[0],','.join('%.2f'%x for x in k[1]),','.join('%.2f'%x for x in k[2])) for k in K[:3 if c>12 else 4 if c>4 else 4]); print(f'{n} n{c} {s}')
