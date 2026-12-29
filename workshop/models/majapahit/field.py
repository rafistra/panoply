import sys; sys.path.insert(0,'/home/claude/zirah/bengkel'); from modelkit import *
import time; t=time.time()
with antre():
    m=medan_badan(.004); g=m.g
    np.savez('/tmp/maja_medan.npz',dT=m.dT.astype(np.float32),d0=m.d0.astype(np.float32),eA=m.eA.astype(np.float32),no=m.no.astype(np.float32),lo=g.lo,h=g.h)
print(g.n,time.time()-t)
