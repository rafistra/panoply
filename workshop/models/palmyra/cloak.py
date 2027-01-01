# mantel pendek yang dikaitkan bros di bahu kanan, kalung, dan manik -> mantel.npy
from toolkit import *
Z=np.load(SINI+'luar_zirah.npz'); lo,h=Z['lo'],float(Z['h']); ZR=np.minimum(Z['zr'],.2); P0=(-.118,-.158)
def atas(X,Y,Zz): return sampel(ZR,lo,h,np.stack([X,Y,Zz],-1))-.016
dada=lipatan_dada(P0,lambda s:.060+.100*s,lambda s:-.112-.030*s,lambda s:.045+.118*s,lipat=5.6,puncak=.42)
mantel('mantel','wol_mantel',bawah=-1.10,tepi='wol_lis',mekar=.045,lipat=.012,longgar=.010,atas=atas,dada=dada,segitiga=19000)
o=simpan_kain('mantel.npy'); K=Kaku(); q=np.load(SINI+'mantel.npz'); KM=Kulit(q['f'],q['lo'],float(q['h']))
# bros bundar dengan puting di tengah
p=KM.tempel(np.array([[P0[0]+.012,P0[1]-.010,.10]]),.0010,8)[0]; nb_=u_(KM.n(p[None])[0]+[0,0,.5]); e1=u_(np.cross([0,1.,0],nb_)); e2=np.cross(nb_,e1); w=np.linspace(0,2*pi,33); r=np.array([0,.006,.012,.018,.0235,.0235]); z=np.array([.0105,.0095,.0055,.0042,.0036,-.004]); G=p+(r[:,None,None]*(np.cos(w)[None,:,None]*e1+np.sin(w)[None,:,None]*e2))+z[:,None,None]*nb_; m=kisi(G); K.tambah('mantel__perunggu',m[:3] if (m[1]@nb_).sum()>0 else (m[0],-m[1],m[2][:,::-1])); K.pipa('mantel__perunggu',p+.0225*(np.cos(w[:-1])[:,None]*e1+np.sin(w[:-1])[:,None]*e2)+nb_*.0036,.0026,True,ns=7); K.bola('mantel__batu',p+nb_*.0095,.0065,(1,1,.8),1)
# kalung logam dengan batu lonjong dan sebaris manik di bawahnya
T=np.load(SINI+'luar_atas.npz'); KT=Kulit(np.minimum(np.load(SINI+'medan.npz')['dT'],.2),np.array([-.47,yF-.04,-.40]),.004); a=np.linspace(0,2*pi,73)[:-1]
def leher(y0,y1,off): d=np.stack([np.sin(a),0*a,np.cos(a)],1); g=np.stack([0*a,y0+(y1-y0)*(.5+.5*np.cos(a)),0*a-.018],1); t=np.linspace(.20,.03,120); q=g+t[:,None,None]*d; v=np.stack([KT.at(x) for x in q]); i=np.argmax(v<=0,0); c=q[i,np.arange(len(a))]; return N.gaussian_filter1d(c,2,axis=0,mode='wrap')+d*off
c=leher(-.078,-.112,.0060); K.pipa('mantel__perunggu',c,.0046,True,ns=9); K.bola('mantel__batu',c[0]+[0,0,.0040],.0085,(1.25,.95,.7),1); K.pipa('mantel__perunggu',c[0]+np.stack([.0115*np.cos(w[:-1]),.0088*np.sin(w[:-1]),0*w[:-1]+.0036],1),.0017,True,ns=5)
c=leher(-.090,-.128,.0052); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.vstack([c,c[:1]]),axis=0),axis=1))]; n=int(s[-1]/.0088); x=np.linspace(0,s[-1],n+1)[:-1]; [K.bola('mantel__perunggu',np.array([np.interp(t,s,np.r_[c[:,j],c[0,j]]) for j in range(3)]),.0045,(1,1,1),0) for t in x]
for nm,m_ in K.hasil().items(): o[nm]=m_[:3]
simpan('mantel.npy',o); jumlah(o)
