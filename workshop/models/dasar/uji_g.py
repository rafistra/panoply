exec(open('rangka.py').read()); exec(open('genggaman.py').read())
import cv2
def gambar(G,r,az,f=mf):
    a=kul(G['ki']); L=[]
    n=np.linspace(-.09,.09,2); k=np.linspace(0,2*np.pi,25); c=G['CG']; cy=np.stack([c+G['PX']*z+(G['PM']*np.cos(t)+G['PT']*np.sin(t))*r for z in n for t in k]); fc=np.array([[i,i+1,i+25] for i in range(24)]+[[i+1,i+26,i+25] for i in range(24)])
    V=np.vstack([a,cy]); sel=f[(MW[f][:,:,[i for i,n_ in enumerate(nama) if n_[:4] in('tang','jari') and n_.endswith('ki')]].sum(2)>.5).all(1)]; F=np.vstack([sel,fc+len(a)]); col=np.r_[np.zeros(len(sel)),np.ones(len(fc))]
    # kamera berputar terhadap sumbu gagang, tegak
    e=G['PM']*np.cos(az)+G['PT']*np.sin(az); x=np.cross(G['PX'],e); Q=np.stack([(V-c)@x,(V-c)@G['PX'],(V-c)@e],1); im=np.full((420,420,3),40,np.uint8); T=Q[F]; nr=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]); nr/=np.linalg.norm(nr,axis=1,keepdims=True)+1e-12; sh=np.clip(nr@np.array([.4,.5,.77]),0,1)*.75+.2
    for i in np.argsort(T[:,:,2].mean(1)):
        if nr[i,2]<=0 and not col[i]: continue
        s_=max(sh[i],.3); cv2.fillConvexPoly(im,np.round(np.stack([210+T[i,:,0]*2000,210-T[i,:,1]*2000],1)).astype(int),(60*s_,60*s_,230*s_) if col[i] else (215*s_,)*3,cv2.LINE_AA)
    return im
def kul(o):
    R,T=dunia(o); V=np.zeros_like(mv)
    for i in range(nb):
        w=MW[:,i:i+1]
        if w.max()>1e-4: V+=w*((mv-pos[i])@R[i].T+T[i])
    return V
rows=[]
for nm,r,tb,ar in(('busur',.0135,0,{}),('panah',.0045,0,{}),('pedang',.0140,.0055,{}),('tali',.010,.0055,{})):
    G=rancang(r+tb,nama_=nm,**ar); rows.append(np.hstack([gambar(G,r,a) for a in np.radians([0,60,120,180,270])]))
cv2.imwrite('g_uji.png',np.vstack(rows))
