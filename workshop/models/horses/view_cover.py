import sys; from view import *; from parts import *
nm=sys.argv[1]; T=np.load(f'/home/claude/zirah/bengkel/horses/tutup_{nm}.npz'); G=[]
W=dict(kuda=(60,95,150),kuku=(60,65,70),tapal=(170,170,175),mata=(10,10,15),rambut=(45,45,50),alas=(196,205,215),dudukan=(52,80,122),busur=(38,60,96),kekang=(42,66,104),besi_kekang=(165,167,170))
for p in ('diam','serbu'):
    d=np.load(f'/home/claude/zirah/bengkel/horses/hasil_{p}.npz'); L=[(d[k+'|v'],d[k+'|f'],c) for k,c in W.items() if k!='rambut' or p=='']; L.append((T[p],T['f'],np.where(T['r'][:,1:2]>1.05,235,60)*np.ones(3)))
    G+=[lukis2(L,np.pi/2),lukis2(L,.6),lukis2(L,-1.9,.15),lukis2(L,.9,.05,c=(0,1.6,.6),t=1.1)]
jejer(G,4,'/tmp/k.png'); import cv2; cv2.imwrite('/tmp/k.jpg',cv2.resize(cv2.imread('/tmp/k.png'),(2000,1000),interpolation=cv2.INTER_AREA))
