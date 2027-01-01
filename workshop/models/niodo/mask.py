# topeng lak merah dengan kumis bulu panjang dan pelindung leher empat tingkat -> topeng.npy
from toolkit import *
D=topeng('lak_merah','tali_tosca',False,4); D={n:tuple(np.asarray(x) for x in m[:3]) for n,m in D.items()}; K=Kaku(); M=D['menpo__topeng']; Tm=Tempel(M); rn=np.random.default_rng(5); G=[]; v=M[0]; c=v[(np.abs(v[:,0])<.006)&(v[:,1]<-.030)&(v[:,1]>-.062)]; z0=c[:,2].max(); y0=float(c[c[:,2].argmax()][1]); print('bibir atas',round(y0,3),round(z0,3))
for i in range(210):
    sg=1 if i%2 else -1; x=abs(rn.normal(0,.014)); p0=np.array([sg*x,y0+rn.uniform(-.004,.006),z0+.020]); p0=Tm(p0,.0005); L_=rn.uniform(.055,.098); s=np.linspace(0,1,8); G.append(p0+np.outer(s*L_*.90,[sg,0,0])+np.outer(.012*np.sin(s*np.pi*.9)-.012*s**2+rn.normal(0,.004)*s,[0,1,0])+np.outer(.014*np.sin(s*np.pi/2)-L_*.55*s**1.8+rn.normal(0,.003)*s,[0,0,1]))
helai(K,'menpo__sabut',G,.0026); D|={n:m[:3] for n,m in K.hasil().items()}; simpan('topeng.npy',D); jumlah(D)
