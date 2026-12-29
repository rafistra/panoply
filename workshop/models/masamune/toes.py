from toolkit import *
p=v[(v[:,1]<-1.60)&(v[:,0]>0)&(v[:,2]>.05)]
for z in np.arange(.06,.18,.01):
    q=np.sort(p[abs(p[:,2]-z)<.004][:,0]); 
    if len(q)>3: d=np.diff(q); print(round(z,3),q.min().round(3),q.max().round(3),'celah',[(q[i].round(3),q[i+1].round(3)) for i in np.where(d>.006)[0]])
m=medan(); print(m.g.n)
