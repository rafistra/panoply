import sys; sys.path.insert(0,'/home/claude/zirah/bengkel'); from modelkit import *
b=np.unique(Fb); V=v[b]
for y in(.10,.08,.06,.04,.02,0,-.02,-.04,-.06,-.08,-.10,-.12):
    q=V[abs(V[:,1]-y)<.004]; s=q[abs(q[:,0])<.02]; print(y,'xmax',q[:,0].max().round(4),'z di xmax',q[q[:,0].argmax(),2].round(3),'zmin/max',s[:,2].min().round(3),s[:,2].max().round(3))
e=V[(V[:,0]>.074)&(V[:,1]>-.08)&(V[:,1]<.08)]; print('telinga',e.min(0).round(3),e.max(0).round(3)); l=e[e[:,1]<-.02]; print('cuping',l.round(3).tolist()[:25])
