# pedang perunggu berpelindung salib (ruang sendiri, sumbu gagang = y, bilah ke atas) -> pedang.npy
from toolkit import *
K=Kaku(); GP=.046; YB=.060; LB=.680
s=np.r_[np.linspace(-.012,.52,26),np.linspace(.52,LB,18)[1:]]; t=np.clip(s/LB,0,1); w=np.interp(t,[0,.05,.3,.75,1],[.0215,.0200,.0185,.0145,.0125]); uj=np.clip((t-.86)/.14,0,1); w=w*np.sqrt(np.clip(1-uj**2.2,.0004,1)); u=np.array([-1,-.93,-.6,-.27,-.20,-.10,0,.10,.20,.27,.6,.93,1.]); pr=np.array([.06,.22,.34,.42,.80,.97,1,.97,.80,.42,.34,.22,.06]); tb=.0046*(1-.42*t)*np.sqrt(np.clip(1-uj**3,.02,1))
for z in(1,-1): S=np.stack([w[:,None]*u,np.repeat((YB+s)[:,None],len(u),1),z*tb[:,None]*pr],-1); m=kisi(S); K.tambah('pedang__bilah',m[:3] if m[1][:,2].sum()*z>0 else (m[0],-m[1],m[2][:,::-1]))
# rangka gagang: perunggu, melebar menjadi dua lengan membulat di pangkal bilah
def garis(o=0.):
    q=np.linspace(-np.pi/2,np.pi/2,9); k=[(.0105-o,-GP-.004)]+[(.0105-o+.0022*np.sin(np.pi*(y+GP)/(2*GP))**2,y) for y in np.linspace(-GP,GP-.010,9)]+[(.018-o,GP-.004)]+[(.0370+(.0095-o)*np.cos(a),GP+.0075+(.0095-o)*np.sin(a)) for a in q]+[(.0225-o,GP+.021-o),(.0150-o,GP+.026-o)]; k=np.array(k); return np.concatenate([k,(k*[-1,1])[::-1]])
keping(K,'pedang__bilah',garis(),-.0034,.0034,miring=.0008)
for z in(1,-1):      # keping gading di kedua sisi, dikunci paku berkepala emas
    keping(K,'pedang__gading',garis(.0020),.0034,.0088,lambda Q,z=z:np.stack([Q[:,0],Q[:,1],z*Q[:,2]],1),.0030); P_=np.array([[x,y,z*.0088] for x,y in((-.0355,GP+.0075),(.0355,GP+.0075),(0,GP+.012),(0,.012),(0,-.026))]); paku(K,'pedang__emas',P_,[0,0,z],.0042,.0019)
bubut(K,'pedang__emas',-GP-np.array([-.001,.001,.004,.007,.008]),[.0118,.0150,.0158,.0150,.0110],24)
y=np.linspace(0,1,12); bubut(K,'pedang__gading',-GP-.007-.034*y,np.r_[.012,.0215,.0262,.0285,.0290,.0284,.0268,.0240,.0200,.0150,.0085,.0003],26); K.pipa('pedang__emas',np.stack([.0291*np.cos(np.linspace(0,2*np.pi,33)[:-1]),0*np.arange(32)-GP-.0194,.0291*np.sin(np.linspace(0,2*np.pi,33)[:-1])],1),.0011,True,ns=6)
G=K.hasil(); al=np.concatenate([m[0] for m in G.values()]); print('pedang cm',round((al[:,1].max()-al[:,1].min())*100,1)); simpan('pedang.npy',{n:m[:3] for n,m in G.items()}); jumlah(G)
