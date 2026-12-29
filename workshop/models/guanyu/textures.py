# tekstur prosedural lempeng besi: 4 ragam bersebelahan (u), v = 0 tepi atas .. 1 tepi bawah; lubang tali, tepi tertempa, karat tipis
import numpy as np,cv2,os
from toolkit import AKAR
D=os.path.join(os.environ.get('TEKSTUR','assets/site/armours/guanyu'),''); os.makedirs(D,exist_ok=True); rng=np.random.default_rng(9); Wc,H=256,384
def der(s,sh=(H,Wc)): n=cv2.GaussianBlur(np.tile(rng.standard_normal(sh).astype(np.float32),(3,3)),(0,0),s)[sh[0]:2*sh[0],sh[1]:2*sh[1]]; return n/n.std()
tulis=lambda f,a,o=[]:open(D+f,'wb').write(cv2.imencode(f[f.rindex('.'):],a,o)[1].tobytes())
def buat(nama,lubang,tali,dasar):
    y,x=np.mgrid[0:H,0:Wc].astype(np.float32); u,v=x/Wc,y/H; L=[]
    for c in range(4):
        n1,n2,n3=der(3),der(13),der(40); tempa=cv2.GaussianBlur(np.abs(der(9)),(0,0),2); tp=np.clip((.5-np.abs(u-.5))/.07,0,1)*np.clip((1-v)/.05,0,1)*np.clip(v/.03,0,1)
        hh=.9*tp+.10*n2+.16*tempa+.03*n1; k=np.array(dasar,np.float32)*(1,.93,1.06,.88)[c]*(1+.035*n1+.07*n2+.06*n3)[...,None]; ka=np.clip((n2*.7+n3*.8+n1*.25-1.75)*.55,0,.42)*(1-.4*tp)+.10*(1-tp); k=k*(1-ka[...,None])+np.array([44,70,104],np.float32)*ka[...,None]; r=.46+.05*n2+.05*n3+.30*ka; m=.93-.5*ka
        for a,b in lubang:
            q=np.clip((.040-np.hypot((u-a),(v-b)*1.5))/.010,0,1); hh-=1.3*q; k*=(1-.8*q)[...,None]; r+=.4*q; m*=1-q
        for a0,b0,a1,b1 in tali:
            dx,dy=a1-a0,(b1-b0)*1.5; l=dx*dx+dy*dy; q=np.clip(((u-a0)*dx+(v-b0)*1.5*dy)/l,0,1); di=np.hypot(u-a0-q*dx,(v-b0)*1.5-q*dy); a_=np.clip((.036-di)/.010,0,1); by=np.clip((.075-di)/.04,0,1)*(1-a_); bu=np.sqrt(np.clip(1-(di/.036)**2,0,1)); pl=.5+.5*np.sin((q*np.sqrt(l)/.045+di*9)*2*np.pi)
            k=k*(1-.45*by)[...,None]; k=k*(1-a_[...,None])+np.array([34,50,112],np.float32)*(.55+.45*bu+.14*pl)[...,None]*a_[...,None]; hh=hh*(1-a_)+(1.5+1.5*bu+.25*pl)*a_; r=r*(1-a_)+.88*a_; m=m*(1-a_)
        k*=(1-.42*np.clip((.42-v)/.30,0,1))[...,None]; L.append((k,hh,np.clip(r,.2,1),np.clip(m,0,1)))
    k,hh,r,m=[np.concatenate([l[i] for l in L],1) for i in range(4)]; hh=cv2.GaussianBlur(hh.astype(np.float32),(0,0),1.); gx=cv2.Sobel(hh,cv2.CV_32F,1,0,ksize=3)*.55; gy=cv2.Sobel(hh,cv2.CV_32F,0,1,ksize=3)*.55; n=np.dstack([-gx,gy,np.ones_like(hh)]); n/=np.linalg.norm(n,axis=2,keepdims=True)
    tulis(nama+'.jpg',np.clip(k,0,255).astype(np.uint8),[1,90]); tulis(nama+'_n.jpg',np.clip((n[...,::-1]*.5+.5)*255+.5,0,255).astype(np.uint8),[1,88]); tulis(nama+'_r.jpg',np.clip(np.dstack([m,r,0*r])*255,0,255).astype(np.uint8),[1,90])
buat('scale',[(.24,.14),(.76,.14),(.40,.52),(.60,.52)],[(.40,.46,.40,.58),(.60,.46,.60,.58)],(104,104,104))
buat('lame',[(.5,.10),(.5,.90)],[(-.1,.12,1.1,.12),(-.1,.88,1.1,.88),(.5,.42,.5,.56)],(104,104,104)); print('tekstur di',D)
