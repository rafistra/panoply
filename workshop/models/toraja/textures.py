# tekstur buatan sendiri, digambar ulang secara sederhana dari benda Wereldmuseum TM-46-8 (perisai) dan TM-46-41 (topi)
import numpy as np,cv2,os
D='/home/claude/zirah/page/armours/toraja/'; os.makedirs(D,exist_ok=True); rng=np.random.default_rng(31)
nz=lambda h,w,s:(lambda x:x/x.std())(cv2.GaussianBlur(rng.standard_normal((h,w)).astype(np.float32),(0,0),s)); tulis=lambda f,im,q:open(D+f,'wb').write(cv2.imencode('.jpg',im,[1,q])[1].tobytes())
def normal(f,h,k,q=80): gx=np.gradient(h,axis=1)*2*k; gy=np.gradient(h,axis=0)*2*k; n=np.stack([-gx,gy,np.ones_like(h)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); tulis(f,np.clip((n*.5+.5)*255,0,255).astype(np.uint8)[...,::-1],q)
HI,OR,KU,PU,ME=(38,32,29),(188,84,38),(196,150,58),(214,208,192),(140,44,34)
class G:      # gambar dalam satuan milimeter, dua kali lebih besar lalu dikecilkan
    def __init__(s,w,h,k): s.k=k; s.i=np.zeros((int(h*k),int(w*k),3),np.uint8); s.i[:]=HI
    def t(s,p): return np.round(np.asarray(p,float)*s.k*16).astype(np.int32)
    def isi(s,p,c): cv2.fillPoly(s.i,[s.t(p)],c,cv2.LINE_AA,4)
    def grs(s,p,c,t=1.2,tutup=False): cv2.polylines(s.i,[s.t(p)],tutup,c,max(1,int(round(t*s.k))),cv2.LINE_AA,4)
    def bul(s,c,r,w,t=-1): cv2.circle(s.i,tuple(int(v) for v in s.t(c)),int(r*s.k*16),w,t if t<0 else max(1,int(round(t*s.k))),cv2.LINE_AA,4)
    def kot(s,x0,y0,x1,y1,c): s.isi([[x0,y0],[x1,y0],[x1,y1],[x0,y1]],c)
    def simpan(s,f,W,H,q=82,aus=1.): im=cv2.resize(s.i,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32); im*=(1+aus*(.07*nz(H,W,30)+.05*nz(H,W,5)+.04*nz(H,W,1.3)))[...,None]; tulis(f,np.clip(im[...,::-1],0,255).astype(np.uint8),q)
salib=lambda x,y,r:[[x-r/3,y-r],[x+r/3,y-r],[x+r/3,y-r/3],[x+r,y-r/3],[x+r,y+r/3],[x+r/3,y+r/3],[x+r/3,y+r],[x-r/3,y+r],[x-r/3,y+r/3],[x-r,y+r/3],[x-r,y-r/3],[x-r/3,y-r/3]]
def orang(g,x,y,s,c,tombak=0):
    g.bul((x,y),4.2*s,c); g.grs([[x,y+4*s],[x,y+22*s]],c,5*s); g.grs([[x-10*s,y+20*s],[x-8*s,y+9*s],[x+8*s,y+9*s],[x+11*s,y+18*s]],c,2.2*s); g.grs([[x-6*s,y+42*s],[x-3*s,y+22*s],[x+3*s,y+22*s],[x+6*s,y+42*s]],c,3*s); g.grs([[x-10*s,y+42*s],[x-6*s,y+42*s]],c,2*s); g.grs([[x+6*s,y+42*s],[x+10*s,y+42*s]],c,2*s)
    if tombak: g.grs([[x-12*s,y-12*s],[x-12*s,y+40*s]],PU,1.2*s)
def perisai():
    w,h=350,750; g=G(w,h,2); a=np.linspace(0,2*np.pi,73)
    for cx in(98,252):      # dua lingkaran berjari
        g.bul((cx,98),68,PU,1.4); g.bul((cx,98),64,KU,1.4)
        for i in range(20): t=i*np.pi/10; d=np.array([np.cos(t),np.sin(t)]); e=np.array([-d[1],d[0]]); c=np.array([cx,98]); g.isi([c+d*60,c+d*42+e*6.2,c+d*42-e*6.2],KU)
        g.bul((cx,98),41,PU,1.2); g.bul((cx,98),35,OR,6); g.bul((cx,98),27,PU,1.); g.bul((cx,98),20,OR,5); g.bul((cx,98),13,PU,1.); g.isi([[cx,87],[cx+4,94],[cx+11,98],[cx+4,102],[cx,109],[cx-4,102],[cx-11,98],[cx-4,94]],PU)
    g.isi([[175,22],[187,48],[175,74],[163,48]],PU); g.bul((175,98),7,PU,1.2); g.isi([[175,122],[190,164],[160,164]],KU)
    for x,y,sx,sy in((22,22,1,1),(328,22,-1,1),(22,168,1,-1),(328,168,-1,-1)): g.isi([[x,y],[x+30*sx,y+10*sy],[x+36*sx,y+30*sy],[x+10*sx,y+26*sy]],OR); g.grs([[x,y],[x+34*sx,y+27*sy]],PU,1.4)
    for i in range(14): x=23+i*23.4; t=np.linspace(-1,1,15); d=np.stack([x+9*np.sqrt(1-t**2),198+22*t],1); e=np.stack([x-9*np.sqrt(1-t**2),198+22*t],1); g.isi(np.concatenate([d,e[::-1]]),KU if i%2 else OR); g.grs(np.concatenate([d,e[::-1]]),PU,1.); g.grs([[x,180],[x,216]],HI,2.4)
    g.kot(12,228,338,244,PU)
    # bentuk tanduk melengkung dengan anyaman wajik, dua orang di sisi
    for r,c,t in((0,OR,9),(10,KU,5),(-8,PU,1.4)):
        t_=np.linspace(0,1,60); x=np.interp(t_,[0,.25,.45,.62,.80,1],[66,74,100,122,144,175])+0*r; y=np.interp(t_,[0,.25,.45,.62,.80,1],[250,300,336,318,322,352]); x=cv2.GaussianBlur(x[None].astype(np.float32),(0,0),4)[0]; y=cv2.GaussianBlur(y[None].astype(np.float32),(0,0),4)[0]; g.grs(np.stack([x+r*.9,y-r*.5],1),c,t); g.grs(np.stack([350-x-r*.9,y-r*.5],1),c,t)
    g.kot(98,252,252,292,ME)
    for i in range(7):
        for j in range(2): x=109+i*22; y=262+j*20; g.isi([[x-10,y],[x,y-8],[x+10,y],[x,y+8]],PU if (i+j)%3==0 else KU); g.isi([[x-5,y],[x,y-4],[x+5,y],[x,y+4]],HI)
    g.grs([[98,252],[252,252],[252,292],[98,292]],PU,1.4,True); g.bul((175,356),17,PU); g.isi([[175,342],[179,352],[189,356],[179,360],[175,370],[171,360],[161,356],[171,352]],HI); orang(g,38,268,1.6,OR); orang(g,312,268,1.6,KU)
    for i in range(41): x=16+i*7.95; g.grs([[x,376],[x+4,383],[x+8,376]],PU,1.); g.grs([[x,390],[x+4,383],[x+8,390]],PU,1.)
    for i in range(20): x=16+i*16.7; g.grs([[x-2,398],[x+18,452]],KU if i%2 else PU,1.8); g.grs([[x+18,398],[x-2,452]],PU if i%2 else KU,1.8)
    g.kot(12,460,338,465,KU)
    for x0 in(16,232):      # kotak bertangga dengan silang di kiri dan kanan
        n=2; 
        for i in range(n):
            for j in range(4): x=x0+27+i*52; y=500+j*60; g.grs(salib(x,y,25),OR if i==j%2 else PU,1.4,True); g.isi(salib(x,y,17),KU if i!=j%2 else HI); g.grs(salib(x,y,17),PU,1.1,True)
    g.kot(128,470,222,604,OR); orang(g,176,498,2.1,HI,1); 
    for r,c in((62,PU),(56,HI),(46,OR),(34,HI),(24,ME),(12,HI)): g.isi([[175-r,734],[175,734-r*2.05],[175+r,734]],c)
    for i in range(38):      # bingkai putus-putus putih
        y=8+i*19.6; g.kot(2,y,9,y+11,PU); g.kot(341,y,348,y+11,PU)
    for i in range(18): x=8+i*19; g.kot(x,2,x+11,8,PU); g.kot(x,742,x+11,748,PU)
    g.simpan('shield.jpg',768,1648,80)
def papan():      # papan jambul: silang kuning, segi tiga merah putih di tepi, lingkaran di ujung
    g=G(52,300,8)
    for i in range(12): y=24+i*22; c=PU if i%2 else OR; g.isi([[2,y],[11,y+9],[2,y+18]],c); g.isi([[50,y],[41,y+9],[50,y+18]],c)
    for i in range(5): y=62+i*42; g.isi(salib(26,y,14),ME); g.isi(salib(26,y,11),KU); g.grs(salib(26,y,14),PU,.8,True)
    g.bul((26,20),11,PU,1.4); g.bul((26,20),6,OR,2.); [g.kot(4+i*8,284,8+i*8,296,KU if i%2 else PU) for i in range(6)]; g.simpan('board.jpg',256,1024,82)
def bilah():
    g=G(25,190,8)
    for i in range(7):
        y=3+i*27
        if i%2==0: [g.kot(4+c*4.25,y+r*5,8.25+c*4.25,y+5+r*5,(PU,KU,OR)[(r+c)%3]) for r in range(5) for c in range(4) if (r+c)%2==0]
        else: g.isi([[12.5,y+1],[20,y+12.5],[12.5,y+24],[5,y+12.5]],ME); g.grs([[12.5,y+1],[20,y+12.5],[12.5,y+24],[5,y+12.5]],PU,.9,True); g.grs([[4,y],[21,y+25]],PU,.6)
    g.grs([[2,0],[2,190]],OR,1.); g.grs([[23,0],[23,190]],OR,1.); g.simpan('slat.jpg',128,1024,82)
def ban(): 
    g=G(120,30,8); [g.kot(i*20+3,3,i*20+13,27,(PU,ME)[i%2]) for i in range(6)]; g.simpan('headband.jpg',512,128,82)
def topi(W=768,H=768,br=26,kl=64):      # anyaman gulung: baris mendatar yang diikat jahitan rapat
    y,x=np.mgrid[:H,:W]; v=y/H*br; r=np.floor(v); f=v-r; u=x/W*kl+.5*(r%2); h=np.sqrt(np.clip(1-(2*f-1)**2,0,1))*(.55+.45*np.sqrt(np.abs(np.sin(u*np.pi)))); normal('hat_n.jpg',cv2.GaussianBlur(h.astype(np.float32),(0,0),1.)*5,.8); im=np.array([74,51,38.])*(.42+.75*h[...,None])*(1+.10*nz(H,W,40)+.05*nz(H,W,2))[...,None]; tulis('hat.jpg',np.clip(im[...,::-1],0,255).astype(np.uint8),80)
if __name__=='__main__': perisai(); papan(); bilah(); ban(); topi(); print({f:os.path.getsize(D+f)//1024 for f in sorted(os.listdir(D))})
