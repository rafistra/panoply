import sys; sys.path.insert(0,'/home/claude/zirah/bengkel'); from modelkit import *
print(J); print('yW',yW,'yH',yH,'yC',yC,'yK',yK,'yA',yA,'yF',yF)
b=np.unique(Fb); V=v[b]; W_=wa[b]
for y in(-.13,-.16,-.19,-.22,-.26,-.30,-.34,-.38,-.42,-.46,-.50,-.54,-.58,-.62,-.66,-.70,-.75,-.80,-.9,-1.0,-1.1):
    k=(abs(V[:,1]-y)<.008)&(W_<.5); q=V[k]; c=q[abs(q[:,0])<.03]; print(y,'x',q[:,0].max().round(3),'z',q[:,2].min().round(3),q[:,2].max().round(3),'tengah z',c[:,2].min().round(3) if len(c) else '-',c[:,2].max().round(3) if len(c) else '-')
for n in MANEKIN: print(n,len(MANEKIN[n][2]),MANEKIN[n][0].min(0).round(3),MANEKIN[n][0].max(0).round(3))
