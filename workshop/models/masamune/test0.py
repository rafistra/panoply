import sys; sys.path.insert(0,'/home/claude/zirah/bengkel'); from modelkit import *
import time
print({k:np.round(J[k],3).tolist() for k in J}); print(yW,yH,yC,yK,yA,yF)
print({k:np.round(P[k],3).tolist() for k in P})
print('telap',telap,'maju',maju,'lebar',lebar)
t=time.time()
with antre(): m=medan_badan(.004)
print(m.g.n, time.time()-t, m.d0.dtype)
import resource; print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,'GB')
# profil badan
for y in np.arange(.14,-1.65,-.05):
    p=v[abs(v[:,1]-y)<.012]; q=p[abs(p[:,0])<(.19 if y>-.8 else .3)]
    if len(q): print(round(y,2),'x',q[:,0].min().round(3),q[:,0].max().round(3),'z',q[:,2].min().round(3),q[:,2].max().round(3))
