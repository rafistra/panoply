import numpy as np
from scipy.spatial import cKDTree
Z,_=np.load('sam_zirah.npy',allow_pickle=True); K=np.load('sam_kain.npy',allow_pickle=True).item(); L=np.load('lapis2_male.npy',allow_pickle=True)[0]
bd=np.concatenate([K[n][0] for n in K if n.startswith(('hitatare','kote'))]+[L['manekin'][0]])
do=np.concatenate([Z[n][0] for n in Z if n.startswith(('do__sane','do__egawa','waidate'))])
def jr(a,b,nm): d=cKDTree(b).query(a)[0]*1000; print(f'{nm:26s} min {d.min():5.0f}  median {np.median(d):5.0f}  maks {d.max():5.0f} mm')
for sd in('ki','ka'): 
    v=Z[f'sode_{sd}__egawa'][0]; jr(v,bd,'sode atas '+sd); jr(Z[f'sode_{sd}__sane'][0],bd,'sode '+sd)
w=Z['do__egawa'][0]; m=(abs(w[:,0])>.06)&(abs(w[:,0])<.13)&(w[:,1]>-.235); jr(w[m],bd,'tali bahu')
v=Z['dada__egawa'][0]; jr(v,np.concatenate([bd,do]),'pelat dada'); jr(Z['ebira__besi'][0],do,'ebira'); jr(Z['tachi__besi'][0],do,'tachi')
k=K['kote__kain'][0]; a=np.concatenate([k,K['hitatare__kain'][0]]); 
for y in np.arange(-.16,-.68,-.04):
    m=(abs(a[:,1]-y)<.012)&(a[:,0]>0)&(abs(a[:,2]+.03)<.07); s=(abs(L['manekin'][0][:,1]-y)<.012)&(L['manekin'][0][:,0]>.0); print(round(y,2),'lengan luar x',a[m,0].max().round(3) if m.any() else None,'z',a[m][a[m,0].argmax(),2].round(3) if m.any() else None)
