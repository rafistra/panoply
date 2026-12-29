import sys; sys.path.insert(0,'/home/claude/zirah/bengkel'); from modelkit import *
K=np.load('kain.npy',allow_pickle=True).item(); m=K['deel__sutra_panel']; V=m[0]; print(V.min(0),V.max(0)); 
print(np.histogramdd(V,bins=(6,10,4))[0].sum((0)).astype(int)); print(np.histogram(V[:,0],20))
t=trimesh.Trimesh(m[0],m[2],process=False); c=trimesh.graph.connected_components(t.face_adjacency,nodes=np.arange(len(t.faces))); print(len(c),sorted(map(len,c))[-10:])
