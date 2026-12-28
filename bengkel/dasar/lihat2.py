import numpy as np,cv2,sys
# pratinjau cepat: rasterisasi z-buffer sederhana
def render(parts,az,W=440,H=1000,sc=520,cy=-.78):
    zb=np.full((H,W),-9.,np.float32); im=np.full((H,W,3),(40,30,90),np.uint8); c,s=np.cos(az),np.sin(az); L=np.array([-.45,.55,.7]);L/=np.linalg.norm(L)
    for (v,n,f),col in parts:
        r=np.array([[c,0,-s],[0,1,0],[s,0,c]]); q=v@r.T; m=n@r.T; x=W/2+q[:,0]*sc; y=H/2-(q[:,1]-cy)*sc; sh=np.clip(m@L,0,1)*.8+.2
        t=np.stack([x[f],y[f]],-1); fr=((t[:,1,0]-t[:,0,0])*(t[:,2,1]-t[:,0,1])-(t[:,1,1]-t[:,0,1])*(t[:,2,0]-t[:,0,0]))<0
        for a,T in zip(f[fr],t[fr]):
            x0,y0=np.floor(T.min(0)).astype(int);x1,y1=np.ceil(T.max(0)).astype(int); x0=max(x0,0);y0=max(y0,0);x1=min(x1,W-1);y1=min(y1,H-1)
            if x1<x0 or y1<y0: continue
            gx,gy=np.meshgrid(np.arange(x0,x1+1),np.arange(y0,y1+1)); d=(T[1,0]-T[0,0])*(T[2,1]-T[0,1])-(T[1,1]-T[0,1])*(T[2,0]-T[0,0])
            if abs(d)<1e-9: continue
            w1=((gx-T[0,0])*(T[2,1]-T[0,1])-(gy-T[0,1])*(T[2,0]-T[0,0]))/d; w2=((T[1,0]-T[0,0])*(gy-T[0,1])-(T[1,1]-T[0,1])*(gx-T[0,0]))/d; w0=1-w1-w2
            ok=(w0>=-.001)&(w1>=-.001)&(w2>=-.001); z=w0*q[a[0],2]+w1*q[a[1],2]+w2*q[a[2],2]; Z=zb[y0:y1+1,x0:x1+1]; ok&=z>Z
            Z[ok]=z[ok]; g=(w0*sh[a[0]]+w1*sh[a[1]]+w2*sh[a[2]])[ok]; im[y0:y1+1,x0:x1+1][ok]=np.clip(g[:,None]*np.array(col),0,255)
    return im
if __name__=='__main__':
    K={'manekin':(190,200,210),'celana_rantai':(95,95,100),'ikat_lutut':(40,70,120),'gambeson':(120,165,205),'baju_rantai':(110,108,108),'topi_kain':(205,220,235),'topi_baja':(150,145,140),'tudung_rantai':(95,95,100),'jubah':(225,232,236),'sabuk':(35,60,110)}
    o=list(K); S=[1,3,4,5,8,10]; rows=[]
    for s in sys.argv[1:]:
        L=np.load(f'lapis2_{s}.npy',allow_pickle=True)[0]; rows.append(np.hstack([render([(L[k],K[k]) for k in o[:n]],-.5) for n in S]+[render([(L[k],K[k]) for k in o],-1.57)]))
    cv2.imwrite('lihat.jpg',np.vstack(rows))
