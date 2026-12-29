"""perisai panjang peralihan (c.1170): tepi atas hampir datar dengan sudut bulat, ekor meruncing"""
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel/norman'); import shield as Ps
from common import *
Ps.W_,Ps.H_,Ps.YT,Ps.RC=.54,1.02,.255,.46
def leb(y): y=np.asarray(y,float); s=np.clip(-y/(Ps.H_-Ps.YT),0,1); return np.where(y>=0,Ps.W_/2*np.clip(1-np.abs(y/Ps.YT)**7,0,1)**.42,Ps.W_/2*(1-s)**.70*(1+.52*s))
Ps.leb=leb
def buat(*a,**k):   # tanpa kubah tengah
    import inspect; s=inspect.getsource(Ps._buat0); i=s.index("    # umbo:"); j=s.index("    blk=lambda"); exec(s[:i]+s[j:],Ps.__dict__); r=Ps._buat0(*a,**k); return r
Ps._buat0=Ps.buat
import inspect
_s=inspect.getsource(Ps.buat); _s=_s[:_s.index("    # umbo:")]+_s[_s.index("    blk=lambda"):]; _s=_s.replace("np.cos(np.linspace(0,np.pi/2,20))","np.r_[1-.12*np.linspace(0,1,9)**2,np.linspace(.86,0,12)]"); exec(_s,Ps.__dict__); buat=Ps.buat
def lukis(f,W=560,H=1058):
    rng=np.random.default_rng(12); im=np.ones((H*2,W*2,3),np.float32)*(228,220,200); ke=lambda p:np.round(np.stack([(p[:,0]/Ps.W_+.5)*W*2,(Ps.YT-p[:,1])/Ps.H_*H*2],1)*16).astype(np.int32)
    w=.030; cy=.015
    for q in(np.array([(-w*1.15,.6),(w*1.15,.6),(w,cy),(w*1.0,-.9),(-w*1.0,-.9),(-w,cy)]),np.array([(-.4,cy+w*1.15),(0,cy+w),(.4,cy+w*1.15),(.4,cy-w*1.15),(0,cy-w),(-.4,cy-w*1.15)])): cv2.fillPoly(im,[ke(q)],(142,34,26),cv2.LINE_AA,4)
    im=cv2.resize(im,(W,H),interpolation=cv2.INTER_AREA); d=lambda q,a:(lambda x:x/x.std()*a)(cv2.GaussianBlur(rng.standard_normal((H,W)).astype(np.float32),(0,0),q)); im*=(1+d(60,.05)+d(7,.022)+d(1.1,.022))[...,None]; yy,xx=np.mgrid[0:H,0:W]; im*=(1+.012*(np.sin(xx*2.1)+np.sin(yy*2.1)))[...,None]
    ker=np.clip((d(4,1.)+.7*d(20,1.)-2.45)/.5,0,1)[...,None]*.55; im=im*(1-ker)+np.array([150,122,86])*ker; g=np.zeros((H,W),np.uint8)
    for _ in range(26): x0,y0=rng.uniform(0,W),rng.uniform(0,H*.8); a=rng.normal(.9,.6); l=rng.uniform(12,80); cv2.line(g,(int(x0),int(y0)),(int(x0+l*np.cos(a)),int(y0+l*np.sin(a))),int(rng.uniform(60,150)),1,cv2.LINE_AA)
    q=(g/255.)[...,None]*.7; im=im*(1-q)+np.array([128,104,76])*q; cv2.imwrite(f,np.clip(im[...,::-1],0,255).astype(np.uint8),[1,84])
