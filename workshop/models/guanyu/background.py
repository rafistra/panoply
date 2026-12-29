# latar halaman bergaya buku tua untuk Tiongkok: gunung karst berkabut -> assets/images/background_china{,_mobile}.webp
# jalankan langsung dari akar repo: .venv/Scripts/python workshop/models/guanyu/background.py. Bingkai, awan, dan rumput dipinjam dari dua latar yang sudah ada
import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
B=lambda n:np.asarray(Image.open(f'assets/images/background_{n}.webp').convert('RGB')).astype(float)
def derau(rng,s,r): g=nd.gaussian_filter(rng.normal(size=s),r); return g/g.std()
def buat(akhir,tanah,skala,seed=7):
    rng=np.random.default_rng(seed); F=B('mongol'+akhir); J=B('majapahit'+akhir); H,W=F.shape[:2]; X=np.arange(W); Y=np.arange(H)[:,None]
    n1,n2=derau(rng,(H,W),W*.045),derau(rng,(H,W),W*.012); kertas=np.array([208,192,150.])+(n1*4+n2*2)[...,None]; o=kertas.copy()
    def lapis(dasar,L,warna,kabut,garis):
        nonlocal o
        r=np.zeros(W)
        for c,w,h in L: u=np.clip(1-np.abs((X/W-c)/w)**2.4,0,1)**.62; r=np.maximum(r,h*u)
        r=dasar-r+nd.gaussian_filter1d(rng.normal(size=W),5)*.006*3+nd.gaussian_filter1d(rng.normal(size=W),18)*.02; r=r*H; d=(Y-r[None])/H; m=np.clip(d*H+.5,0,1); hal=np.clip(d/kabut,0,1)**1.2; c=np.array(warna)+(n1*4+n2*4)[...,None]
        o=o*(1-(m*(1-hal))[...,None])+c*(m*(1-hal))[...,None]; tb=1.0*skala*(1+.45*nd.gaussian_filter1d(rng.normal(size=W),9)*4); t=np.clip(tb[None]-np.abs(d*H)/np.sqrt(1+np.gradient(r)[None]**2),0,1)*garis*((r[None]<(dasar-.012)*H)|(kabut>9)); o=o*(1-t[...,None])+np.array([58,46,36.])*t[...,None]
    lapis(tanah-.10,[(.12,.13,.17),(.30,.10,.27),(.47,.12,.15),(.66,.09,.23),(.80,.12,.33),(.96,.12,.18)],[168,178,164],.30,.35)
    lapis(tanah-.045,[(.04,.13,.27),(.20,.09,.17),(.40,.12,.09),(.60,.10,.10),(.74,.09,.15),(.93,.13,.29)],[133,150,134],.26,.6)
    lapis(tanah+.0,[(.02,.17,.13),(.24,.14,.075),(.52,.20,.045),(.78,.14,.085),(.99,.15,.16)],[108,122,88],.16,.8)
    k=J/np.array([206,185,138.]); awan=[(.05,.07,.23,.14),(.77,.09,.96,.16)] if not akhir else []      # awan dikalikan ke atas kertas
    for x0,y0,x1,y1 in awan:
        a,b,c,d=int(x0*W),int(y0*H),int(x1*W),int(y1*H); p=k[b:d,a:c].min(2); l,_=nd.label(nd.binary_dilation(p<.80,iterations=2)); tepi=np.unique(np.r_[l[0],l[-1],l[:,0],l[:,-1]]); p=np.where((p<.80)&~np.isin(l,tepi),p,1.); p=nd.gaussian_filter(p,.6)[...,None]; p=p+(1-p)*np.array([.75,.42,.28])
        for dx,dy in(((.015,0),(.40,.11)) if x0<.5 else ((-.015,.02),)): xa,ya=int(a+dx*W),int(b+dy*H); o[ya:ya+d-b,xa:xa+c-a]*=p
    lapis(tanah+.012,[(.10,.60,.006),(.75,.55,.010)],[122,124,78],99.,.9)      # tanah lapang di depan
    for _ in range(26 if not akhir else 14):      # rumpun rumput kecil
        x,y=int(rng.uniform(.08,.92)*W),int(rng.uniform(tanah+.035,.94)*H)
        for k_ in(-1,0,1): t=np.arange(int(5*skala)); o[y-t,np.clip(x+(k_*t*.45).astype(int),0,W-1)]=o[y-t,np.clip(x+(k_*t*.45).astype(int),0,W-1)]*.55
    emas=(F[...,0]>165)&(F[...,1]>120)&(F[...,1]<195)&(F[...,2]<115); l,_=nd.label(nd.binary_dilation(emas,iterations=2)); u=np.bincount(l.ravel()); u[0]=0; cincin=l==u.argmax(); m=(nd.binary_fill_holes(cincin)&~cincin); l,_=nd.label(m); u=np.bincount(l.ravel()); u[0]=0; m=nd.binary_erosion(l==u.argmax(),iterations=1).astype(float)      # bidang di dalam garis emas bingkai
    merah=(F[...,0]-F[...,2]>55)&(F[...,1]<95); mr=nd.gaussian_filter(merah.astype(float),.7)[...,None]; ter=F.mean(2,keepdims=True)/75; F=F*(1-mr)+np.clip(np.array([62,38,34.])*ter,0,255)*mr      # bingkai merah menjadi lak gelap
    m=nd.gaussian_filter(m,.6)[...,None]; o=F*(1-m)+o*m; Image.fromarray(np.clip(o,0,255).astype(np.uint8)).save(f'assets/images/background_china{akhir}.webp',quality=86,method=6)
buat('',.875,1.5)
buat('_mobile',.875,1.2)
