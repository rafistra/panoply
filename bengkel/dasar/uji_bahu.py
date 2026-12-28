import re,numpy as np,sys,trimesh
src=open('penuh.py').read(); i=src.index("def bahu("); sys.argv=['x','male']; exec(src[:i]); v0=v.copy(); J0={n:p.copy() for n,p in J.items()}
A={'sekarang':(.036,.040,.030,.095),'asli':(0,0,.03,.095),'a':(.008,.020,.030,.095),'b':(.012,.016,.04,.12),'c':(.014,.010,.05,.12)}
def mk(p,w,a): wb=ss((-.095-p[:,1])/.075); wx=np.maximum(w,ss((np.abs(p[:,0])-a[2])/a[3])*ss((p[:,1]+.62)/.25)); q=p.copy(); q[:,1]-=wb*(a[0]+a[1]*wx); return q
import cv2
L=[]
for n,a in A.items():
    V=mk(v0,wa,a); j=mk(J0['shoulder'][None],np.ones(1),a)[0]; b_=V[np.unique(Fb)]
    def at(x,zr=.05): q=b_[(abs(abs(b_[:,0])-x)<.006)&(b_[:,1]>-.45)]; return q[:,1].max()
    print(n,'sendi',j.round(3),'puncak bahu x.17',at(.17).round(3),'trapezius x.06/.08/.10/.12',[at(x).round(3) for x in(.06,.08,.10,.12)],'lantai',b_[:,1].min().round(3),'lebar bahu',(2*np.abs(b_[(b_[:,1]>j[1]-.05)&(b_[:,1]<j[1]+.02)][:,0]).max()).round(3))
    S=900; im=np.zeros((S,520,3),np.uint8)+30; f=Fb; P=V[f]; nr=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]); nr/=np.maximum(np.linalg.norm(nr,axis=1,keepdims=True),1e-12); sh=np.clip(nr@np.array([-.45,.45,.77]),0,1)*.75+.2; o=np.argsort(P[:,:,2].mean(1)); k_=480
    for t in o:
        if nr[t,2]>0: cv2.fillConvexPoly(im,np.round(np.stack([P[t,:,0]*k_+260,(.13-P[t,:,1])*k_],1)*16).astype(np.int32),[int(230*sh[t])]*3,cv2.LINE_AA,4)
    cv2.putText(im,n,(10,30),0,.9,(80,200,255),2); L.append(im)
cv2.imwrite('bahu.png',np.hstack(L))
