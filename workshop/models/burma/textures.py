# tekstur buatan sendiri: sulaman payet, kain kotak, dan selendang bertitik emas
import numpy as np,cv2,os
from scipy import ndimage as N
D='/home/claude/zirah/page/armours/burma/'; os.makedirs(D,exist_ok=True); rng=np.random.default_rng(71)
nz=lambda h,w,s:(lambda x:x/x.std())(N.gaussian_filter(rng.standard_normal((h,w)),s,mode='wrap')); simpan=lambda f,im,q=82:open(D+f,'wb').write(cv2.imencode('.jpg',np.clip(im[...,::-1],0,255).astype(np.uint8),[1,q])[1].tobytes())
kain=lambda H,W:(.86+.16*((np.mgrid[:H,:W][0]//2+np.mgrid[:H,:W][1]//2)%2))*(1+.05*nz(H,W,40))
def payet(W=512):      # dasar merah jingga, sulur benang emas, dan taburan payet
    im=np.zeros((W,W,3),np.uint8); im[:]=(158,58,34); x=np.arange(-20,W+20,4)
    def lk(P,c,t):
        for ox in(-W,0,W):
            for oy in(-W,0,W): cv2.polylines(im,[np.int32(np.asarray(P)+[ox,oy])],False,c,t,cv2.LINE_AA)
    for j in range(4):
        y0=W*(j+.5)/4; lk(np.stack([x,y0+26*np.sin(x/W*4*np.pi+j*np.pi)],1),(214,164,66),6)
        for k in range(4):
            xc=W*(k+.5)/4; sg=1 if (k+j)%2 else -1; e=np.linspace(0,5,34); lk(np.stack([xc+(26-4.6*e)*np.cos(e),y0+sg*18+(26-4.6*e)*np.sin(e)*sg],1),(228,182,84),4)
    n=900; P=rng.uniform(0,W,(n,2))
    for i,(a,b) in enumerate(P):
        c=[(240,214,150),(244,236,214),(224,170,74)][i%3]
        for ox in(-W,0,W):
            for oy in(-W,0,W):
                if -8<a+ox<W+8 and -8<b+oy<W+8: q=(int(a+ox),int(b+oy)); cv2.circle(im,q,5,(112,52,26),-1,cv2.LINE_AA); cv2.circle(im,q,4,c,-1,cv2.LINE_AA); cv2.circle(im,q,1,(120,70,30),-1)
    simpan('sequin.jpg',im.astype(float)*(1+.05*nz(W,W,2))[...,None],80)
def pahsoe(W=512):
    x=np.arange(W)/W; w=np.array([[196,82,38],[226,206,170],[132,38,28]],float); g=lambda t:np.select([t<.62,t<.68,t<.74,t<.80,t<.94],[0,1,0,1,2],0); a=w[g(x)]; im=.55*a[:,None]+.45*a[None]; simpan('pahsoe.jpg',im*kain(W,W)[...,None])
def selendang(W=256):
    im=np.zeros((W,W,3),np.uint8); im[:]=(196,92,98)
    for k in range(-1,5):
        for j in range(-1,5):
            q=(int(W*(k+.5+.5*(j%2))/4),int(W*(j+.5)/4)); cv2.circle(im,q,8,(226,186,96),-1,cv2.LINE_AA); cv2.circle(im,q,3,(196,92,98),-1,cv2.LINE_AA); cv2.circle(im,(q[0]+32,q[1]),3,(238,222,186),-1,cv2.LINE_AA)
    simpan('sash.jpg',im*kain(W,W)[...,None])
if __name__=='__main__': payet(); pahsoe(); selendang(); print({f:os.path.getsize(D+f)//1024 for f in sorted(os.listdir(D))})
