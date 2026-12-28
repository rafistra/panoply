"""Dua ubin untuk src/usang.js: usang.jpg (R noda lebar, G kotoran halus, B goresan) dan usang_n.jpg (penyok, kusut, parit goresan). Keduanya bersambung di tepi."""
import numpy as np,cv2,os
os.chdir('/home/claude/zirah');N=512;r=np.random.default_rng(7)
f=np.fft.fftfreq(N)*N;K=np.hypot(*np.meshgrid(f,f))
def derau(a,k0,k1,s):
    g=np.random.default_rng(s).normal(size=(N,N));H=np.where(K>0,1/np.maximum(K,1)**a,0)*np.exp(-(K/k1)**4)*(1-np.exp(-(K/k0)**4));x=np.fft.ifft2(np.fft.fft2(g)*H).real;return (x-x.mean())/x.std()
rata=lambda x:(np.argsort(np.argsort(x.ravel())).reshape(x.shape)/(x.size-1))
R=rata(derau(1.5,1.2,60,1))
G=.6*rata(derau(.9,6,256,2))+.4*rata(np.abs(derau(1.1,5,120,3)))**.6;G=rata(G)
def goresan(n,s,Lmin,Lmax,tebal):
    q=np.random.default_rng(s);S=4;M=np.zeros((N*2,N*2),np.uint8);A=np.zeros((N,N),np.float32)
    for i in range(n):
        T=np.zeros((N*2*3,N*2*3),np.uint8) if False else None
        L=q.uniform(Lmin,Lmax)*2;a=q.normal(.9,.5) if q.random()<.6 else q.uniform(0,np.pi);c=q.uniform(0,N*2,2);b=q.normal(0,.12);p=np.linspace(-.5,.5,9);P=np.c_[c[0]+np.cos(a)*p*L-np.sin(a)*b*L*(p**2-.08),c[1]+np.sin(a)*p*L+np.cos(a)*b*L*(p**2-.08)]
        v=int(q.uniform(90,255))
        for dx in(-N*2,0,N*2):
            for dy in(-N*2,0,N*2):
                Q=P+[dx,dy]
                if Q.max()<0 or Q.min()>N*2:continue
                w=int(q.choice(tebal));cv2.polylines(M,[np.round(Q*16).astype(np.int32)],False,v,w,cv2.LINE_AA,4)
    return cv2.resize(M,(N,N),interpolation=cv2.INTER_AREA).astype(float)/255
B=np.clip(goresan(170,11,14,120,(1,1,1,2))+goresan(26,12,60,220,(2,2,3)),0,1)
cv2.imwrite('page/tekstur/usang.jpg',np.dstack([B*255,G*255,R*255]).astype(np.uint8),[1,88,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444])
# tinggi: penyok lebar (lubang membulat), kusut, parit goresan
q=np.random.default_rng(5);H=derau(2.2,2,18,21)*2.2
yy,xx=np.mgrid[0:N,0:N]
for i in range(26):
    c=q.uniform(0,N,2);s=q.uniform(9,30);dx=(xx-c[0]+N/2)%N-N/2;dy=(yy-c[1]+N/2)%N-N/2;H-=q.uniform(1,3.2)*(s/20)*np.exp(-(dx**2+(dy*q.uniform(.6,1.6))**2)/(2*s*s/3))
H-=2.0*B
gx=(np.roll(H,-1,1)-np.roll(H,1,1))/2;gy=(np.roll(H,-1,0)-np.roll(H,1,0))/2;k=1.6;n=np.dstack([-gx*k,gy*k,np.ones_like(H)]);n/=np.linalg.norm(n,axis=2,keepdims=True)
cv2.imwrite('page/tekstur/usang_n.jpg',((n[...,::-1]*.5+.5)*255).round().astype(np.uint8),[1,90,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444])
for a in('usang.jpg','usang_n.jpg'):print(a,os.path.getsize('page/tekstur/'+a))
cv2.imwrite('/tmp/pola.png',np.hstack([cv2.cvtColor((x*255).astype(np.uint8),cv2.COLOR_GRAY2BGR) for x in(R,G,B)]+[cv2.imread('page/tekstur/usang_n.jpg')]))
