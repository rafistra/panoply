# tekstur prosedural: kawung (lingkaran berpotongan), sabuk, rotan, pamor
import numpy as np, cv2
D='/home/claude/zirah/page/armours/majapahit/'; rg=np.random.default_rng(4)
def der(h,w,s,b=1.):   # derau halus yang menyambung di tepi
    f=np.fft.rfft2(rg.standard_normal((h,w))); y=np.fft.fftfreq(h)[:,None]; x=np.fft.rfftfreq(w)[None]; f*=np.exp(-2*(np.pi*s)**2*(x**2+y**2)); o=np.fft.irfft2(f,(h,w)); return o/o.std()*b
def tenun(h,w,p=4):    # tinggi benang lungsin dan pakan (penuh ubin)
    y,x=np.mgrid[:h,:w]; a=np.abs(np.sin(np.pi*x/p)); b=np.abs(np.sin(np.pi*y/p)); c=((x//p+y//p)%2); return np.where(c,a**.6*(.55+.45*b),b**.6*(.55+.45*a))
def normal_(hh,k):
    gx=(np.roll(hh,-1,1)-np.roll(hh,1,1))*k; gy=(np.roll(hh,-1,0)-np.roll(hh,1,0))*k; n=np.stack([-gx,gy,np.ones_like(hh)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); return ((n*.5+.5)*255).round().astype(np.uint8)
def simN(f,im): cv2.imwrite(f,im,[cv2.IMWRITE_JPEG_QUALITY,82])
def simpan(f,rgb): cv2.imwrite(D+f,np.clip(rgb,0,255).round().astype(np.uint8)[...,::-1],[cv2.IMWRITE_JPEG_QUALITY,84] if f.endswith('jpg') else [])
hx=lambda s:np.array([int(s[i:i+2],16) for i in(1,3,5)],float)
# ---- kain tenun polos: u sepanjang lilitan (ubin 24 cm), v dari pinggang (0) ke kelim (1); garis tepi sederhana, tanpa motif ----
H,W=1024,512; y,x=np.mgrid[:H,:W]+.5; v=y/H; da=hx('#74412f'); ec=hx('#c9b182'); gl=hx('#3a1d17'); C=np.tile(da,(H,W,1)); t=tenun(H,W,4)
jl=lambda c,l:np.clip((l-np.abs(v-c))*H/2,0,1)[...,None]
C=C*(1+.035*np.sin(2*np.pi*x/W*32)*(np.sin(2*np.pi*x/W*4)>0))[...,None]      # garis lungsin samar
for c,l,w in((.945,.022,gl),(.918,.0028,ec),(.972,.0028,ec),(.945,.0035,ec)): C=C*(1-jl(c,l))+w*jl(c,l)
C=C*((.90+.12*t)*(1+der(H,W,1.2,.05)+der(H,W,90,.02)))[...,None]; simpan('weave.jpg',C)
simN(D+'weave_n.jpg',cv2.resize(normal_(t*.7,1.),(256,512),interpolation=cv2.INTER_AREA)[...,::-1])
# ---- sabuk: u sepanjang (ubin 12 cm), v melintang (0..1) ----
H,W=512,512; y,x=np.mgrid[:H,:W]+.5; v=y/H; da=hx('#1f2b45'); C=np.tile(da,(H,W,1)); gar=lambda c,l:np.clip((l-np.abs(v-c))*H/2,0,1)
g=gar(.055,.010)+gar(.945,.010)+gar(.105,.005)+gar(.895,.005)
g=np.clip(g,0,1)[...,None]; t=tenun(H,W,4); C=(C*(1-g)+hx('#c9a35c')*g)*((.80+.26*t)*(1+der(H,W,1.2,.04)+der(H,W,40,.05)))[...,None]; simpan('belt.jpg',C); simN(D+'belt_n.jpg',normal_(t*1.2,1.)[...,::-1])
# ---- rotan melingkar: u = keliling (ubin), v = satu lilitan ----
H,W=256,1024; y,x=np.mgrid[:H,:W]+.5; m=4; rh=H/m; yy=(y%rh)/rh; row=(y//rh); prof=np.sqrt(np.clip(1-(2*yy-1)**2,0,1)); q=W/16; fs_=((x+row%2*q/2)%q)/q; ik=np.clip((.10-np.abs(fs_-.5))*q/3,0,1)
hh=prof*6+ik*2.6*prof; ser=np.repeat(der(H,1,.6,1)*0+der(H,W,1,1).mean(1,keepdims=True)*8,W,1); C=hx('#b98a4a')*(1-ik[...,None])+hx('#7d5326')*ik[...,None]; C=C*((.42+.62*prof**.7)*(1+der(H,W,2,.05)+der(H,W,30,.07)+ser*.02))[...,None]; simpan('rattan.jpg',C); simN(D+'rattan_n.jpg',normal_(hh,.55)[...,::-1])
# ---- pamor: u melintang bilah, v memanjang; lapisan terang pada besi gelap ----
H,W=1024,256; y,x=np.mgrid[:H,:W]+.5; d=der(H,W,9,1)*6+der(H,W,34,1)*9; p=(x+d+10*np.sin(y/60))/W*11; l=np.abs(np.sin(np.pi*p)); g=np.clip((l-.62)*4,0,1)*(.55+.45*np.clip(der(H,W,5,1)+.6,0,1)); tp=np.clip(np.minimum(x,W-x)/22,0,1)**.6; g=(g*tp)[...,None]
C=(hx('#57534e')*(1-g)+hx('#918d86')*g)*(1+der(H,W,1,.05)+der(H,W,3,.05))[...,None]; simpan('pamor.jpg',C); simN(D+'pamor_n.jpg',normal_(cv2.GaussianBlur(g[...,0],(0,0),1.2)*.8+der(H,W,1.5,.10),1.)[...,::-1])
