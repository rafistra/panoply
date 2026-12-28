import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
from bengkel import *
with antre(): m=medan_badan(.006)
h=.015; lo=np.array([-.315,-1.665,-.21]); n=np.array([43,121,31]); g=[lo[i]+np.arange(n[i])*h for i in range(3)]; Pp=np.stack(np.meshgrid(*g,indexing='ij'),-1)
f=N.gaussian_filter(m.dT.astype(np.float32),1.0); d=N.map_coordinates(f,((Pp-m.g.lo)/m.g.h).reshape(-1,3).T,order=1,mode='nearest').reshape(n)
q=np.clip((d+.06)/.16*255,0,255).round().astype('u1'); b=q.transpose(2,1,0).tobytes()   # x tercepat
json.dump({'lo':lo.tolist(),'n':n.tolist(),'h':h,'d':base64.b64encode(b).decode()},open('/home/claude/zirah/page/data/badan.json','w')); print(len(b),d.min(),d.max())
