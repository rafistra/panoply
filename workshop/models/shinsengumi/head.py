# rambut diikat, pelat dahi (hachigane 7,8 x 16 cm), dan ikat kepala putih yang membungkusnya -> kepala.npy
from toolkit import *
K=Kaku(); rambut(K); V,A,F=[np.asarray(x) for x in MANEKIN['manekin'][:3]]; kp=potong((V,A,F),V[F].mean(1)[:,1]>-.06); H=K.hasil(); T0=Tempel(kp,H['rambut__rambut'][:3])
def dahi(a,v,o): a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); y=.030+.066*v-.004*(1-np.abs(a)**2)*(1-2*v); t=a*W(50); q=np.stack([.13*np.sin(t),y,-.015+.13*np.cos(t)],-1); return q
def kulit_(Q,o):      # jarak ke kepala menurut garis dari sumbu kepala, supaya pelatnya mulus
    c=np.array([0,0,-.015]); d=(Q-c)*[1,0,1]; r=np.linalg.norm(d,axis=-1); u=d/r[...,None]; h=V[(V[:,1]>.01)&(V[:,2]>-.03)]; th=np.arctan2(h[:,0],h[:,2]+.015); rr=np.hypot(h[:,0],h[:,2]+.015); g=np.stack([h[:,1]*12,th*1.2],1); p=np.stack([Q[...,1]*12,np.arctan2(u[...,0],u[...,2])*1.2],-1); D,i=cKDTree(g).query(p.reshape(-1,2),k=12); w=1/(D+.01)**2; R=((rr[i]*w).sum(1)/w.sum(1)).reshape(r.shape); return c*[1,0,1]+u*(R+o)[...,None]+[0,1,0]*Q
Sp=lambda a,v:kulit_(dahi(a,v,0),.0032); us,vs=np.linspace(-1,1,31),np.linspace(0,1,11); ru=lambda Q:Q-np.array([0,.02,-.02]); K.lembar('hachigane__besi',Sp,us,vs,0.,.0022,ru); A_,V_=tepian(Sp,us,vs); q,_=tata(Sp,A_,V_,.0011,ru); K.pipa('hachigane__besi',q,.0017,True,ns=6)
pl=K.hasil()['hachigane__besi'][:3]; TP=Tempel(T0 and kp,geser(H['rambut__rambut'][:3],0.)); dp=lambda x:ss((.44-np.minimum(x,1-x)*2)/.13)      # x=0 di dahi, .5 di belakang
pt=[[.0,.063,.105],[.055,.060,.085],[.085,.052,.030],[.084,.040,-.030],[.050,.026,-.090],[.0,.020,-.110]]; pt=pt+[[-p[0],*p[1:]] for p in pt[1:-1][::-1]]
c,nn,_=pita_badan(K,'hachimaki__kain_putih',TP,pt,lambda x:.0200+.0235*dp(x),lambda x:.0036+.0046*dp(x),.0016,True,120,.0005,np.linspace(-1,1,11))
b=c[60]+nn[60]*.007; simpul(K,'hachimaki__kain_putih',b,nn[60],[0,1,0],.030,.0042,.5,8)
for sg,pj in((1,.20),(-1,.235)):
    s=np.linspace(0,1,18); q=b+np.outer(s*.030*sg,[1,0,0])-np.outer(s*pj,[0,1,0])+np.outer(-.004-.030*np.sin(np.pi*np.minimum(s*1.1,1))-.012*s,[0,0,1]); K.isi('hachimaki__kain_putih',[Sj.pita(q,np.array([1.,0,.25*sg]),.0016,np.float64(.0130))])
D={n:tuple(m[:3]) for n,m in K.hasil().items()}; D['rambut__tali_putih']=D.get('rambut__tali_putih',D['rambut__rambut']); simpan('kepala.npy',D); jumlah(D)
