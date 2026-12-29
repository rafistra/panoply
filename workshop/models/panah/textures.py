import numpy as np,cv2,sys
def kayu(f,dasar,gelap,seed=1,W=256,H=1024,n=9):   # serat memanjang arah v
    r=np.random.default_rng(seed); x=np.linspace(0,1,W)[None]; y=np.linspace(0,1,H)[:,None]
    wv=cv2.GaussianBlur(r.standard_normal((H,W)).astype(np.float32),(0,0),sigmaX=26,sigmaY=130); wv/=wv.std(); s=.5+.5*np.sin((x*n+wv*.35)*2*np.pi); hal=cv2.GaussianBlur(r.standard_normal((H,W)).astype(np.float32),(0,0),sigmaX=.9,sigmaY=26); hal/=hal.std(); pori=cv2.GaussianBlur((r.random((H,W))>.9975).astype(np.float32),(0,0),sigmaX=.7,sigmaY=7); pori/=pori.max()
    t=np.clip(.32*s**2+.10*hal+.12*wv+.25,0,1)[...,None]; im=np.array(dasar)*(1-t)+np.array(gelap)*t; im*=(1-.35*np.clip(pori,0,1))[...,None]; im=np.concatenate([im[:,:W//2],im[:,:W//2][:,::-1]],1); cv2.imwrite(f,np.clip(im[...,::-1],0,255).astype(np.uint8),[1,90])
if __name__=='__main__':
    import os; d='/home/claude/zirah/page/armours/panah'; os.makedirs(d,exist_ok=True); kayu(d+'/wood.jpg',(176,126,78),(104,64,34))
