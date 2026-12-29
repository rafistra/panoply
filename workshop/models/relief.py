"""Ukiran relief: gambar goresan pada panel (milimeter), lalu jadikan peta warna, normal, dan ORM. Cukup numpy dan Pillow.
Pakai: P=Panel(60,90,14); P.kelompok([[(x,y,setengah lebar),...],...]); peta(P,'folder/nama'). Contoh lengkap: uji/relief_sample.py"""
import numpy as np
from PIL import Image,ImageDraw
def catmull(P,n=10):
    P=np.asarray(P,float)
    if len(P)<3: return np.linspace(P[0],P[-1],8)
    Q=np.concatenate([2*P[:1]-P[1:2],P,2*P[-1:]-P[-2:-1]]); o=[]
    for i in range(len(Q)-3):
        a,b,c,d=Q[i:i+4]; t=np.linspace(0,1,n,endpoint=False)[:,None]; o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t**2+(3*b-a-3*c+d)*t**3))
    return np.concatenate(o+[P[-1:]])
class Panel:                     # W x H mm, k piksel per mm; x ke kanan, y ke bawah; h = tinggi 0..1 lebih; lubang = tembus
    def __init__(s,W,H,k): s.W,s.H,s.k=W,H,k; s.h=np.zeros((int(round(H*k)),int(round(W*k)))); s.lubang=np.zeros_like(s.h,bool)
    def kotak(s,p,m):
        k=s.k; a=np.floor((p.min(0)-m)*k).astype(int); b=np.ceil((p.max(0)+m)*k).astype(int)+1; x0,y0=max(a[0],0),max(a[1],0); x1,y1=min(b[0],s.h.shape[1]),min(b[1],s.h.shape[0])
        return None if x1<=x0 or y1<=y0 else (slice(y0,y1),slice(x0,x1))
    def jarak(s,p,m,ujung=True):
        sl=s.kotak(p,m)
        if sl is None: return None
        Y,X=np.mgrid[sl]; X=(X+.5)/s.k; Y=(Y+.5)/s.k; D=np.full(X.shape,99.); L=np.zeros(X.shape); s.T=np.zeros(X.shape); n=len(p)-1; pj=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]
        for i in range(n):
            a,b=p[i],p[i+1]; q=np.stack([a,b]); z=s.kotak(q,m)
            if z is None: continue
            w=(slice(z[0].start-sl[0].start,z[0].stop-sl[0].start),slice(z[1].start-sl[1].start,z[1].stop-sl[1].start)); v=b-a; l=np.hypot(*v)
            if l<1e-9: continue
            v=v/l; dx,dy=X[w]-a[0],Y[w]-a[1]; t=dx*v[0]+dy*v[1]; c=dx*v[1]-dy*v[0]; tc=np.clip(t,0,l); d=np.hypot(t-tc,c)
            if not ujung: d=np.where(((i==0)&(t<0))|((i==n-1)&(t>l)),99.,d)
            g=d<D[w]; D[w][g]=d[g]; L[w][g]=c[g]; s.T[w][g]=(pj[i]+tc[g])/pj[-1]
        return sl,D,L
    # satu goresan; w = setengah lebar. Yang digambar belakangan memotong yang di bawahnya selebar sela
    def gores(s,p,w,H=1.,sela=.45,lunak=.35,ujung=True,alur=(),punggung=0.):
        r=s.jarak(np.asarray(p,float),w+sela+.1,ujung)
        if r is None: return
        sl,D,L=r; e=np.clip((w-D)/lunak,0,1); pr=H*(np.sqrt(1-(1-e)**2))*(.86+.14*np.clip(1-(D/w)**2,0,1))
        pr=pr*(1-punggung*(2*s.T-1)**2)
        for a in alur: pr=pr*(1-.75*np.exp(-((L-a)/.17)**2))
        z=s.h[sl]; q=np.clip((D-w)/sela,0,1); q=q*q*(3-2*q); s.h[sl]=np.where(D<w,pr,np.where(D<w+sela,z*q,z))
    def isi(s,P,H=.8,lunak=.7):   # bidang tertutup, tepinya membulat
        im=Image.new('L',(s.h.shape[1],s.h.shape[0]),0); ImageDraw.Draw(im).polygon([tuple(q) for q in np.asarray(P)*s.k],fill=255); m=np.asarray(im)>0; r=s.jarak(np.concatenate([P,P[:1]]),lunak+.5)
        if r is None: return
        sl,D,_=r; z=s.h[sl]; e=np.clip(D/lunak,0,1); pr=H*np.sqrt(1-(1-e)**2); M=m[sl]; q=np.clip(D/.45,0,1); s.h[sl]=np.where(M,np.where(D<lunak,pr,H),z*np.where(D<.45,q,1)); s.h[m&(s.h==0)]=H
    def _medan(s,q,m):           # lebar setempat dikurangi jarak ke garis (mm); di dalam goresan > 0
        sl=s.kotak(q[:,:2],m+q[:,2].max())
        if sl is None: return None
        Y,X=np.mgrid[sl]; X=(X+.5)/s.k; Y=(Y+.5)/s.k; F=np.full(X.shape,-9.)
        for a,b in zip(q[:-1],q[1:]):
            z=s.kotak(np.stack([a,b])[:,:2],m+max(a[2],b[2]))
            if z is None: continue
            w=(slice(z[0].start-sl[0].start,z[0].stop-sl[0].start),slice(z[1].start-sl[1].start,z[1].stop-sl[1].start)); v=b[:2]-a[:2]; t=np.clip(((X[w]-a[0])*v[0]+(Y[w]-a[1])*v[1])/(v@v+1e-12),0,1)
            F[w]=np.maximum(F[w],a[2]+(b[2]-a[2])*t-np.hypot(X[w]-a[0]-t*v[0],Y[w]-a[1]-t*v[1]))
        return sl,F
    def kelompok(s,L,H=1.,sela=.5,lebur=.32,bahu=.95,bidang=None,gurat=()):
        """satu bagian yang menyatu: goresan [(x,y,setengah lebar),...] di L melebur di sambungannya (lebur = lengkung di sudutnya).
        Kelompok yang lebih akhir lewat di atas yang lebih awal, dengan celah selebar sela. bidang: poligon datar yang ikut menyatu. gurat: [(goresan, dalamnya 0..1)] ditoreh ke dalamnya."""
        F=np.full(s.h.shape,-9.)
        def lebar(q): c=catmull(q,9); c[:,2]=np.maximum(c[:,2],.15); return c
        def gabung(sl,f): h=np.clip(.5+.5*(F[sl]-f)/lebur,0,1); F[sl]=f+(F[sl]-f)*h+lebur*h*(1-h)
        for q in L:
            r=s._medan(lebar(q),1.4)
            if r: gabung(*r)
        if bidang is not None:
            p=np.asarray(bidang,float); im=Image.new('L',s.h.shape[::-1],0); ImageDraw.Draw(im).polygon([tuple(c) for c in p*s.k],fill=255); m=np.asarray(im)>0; q=np.concatenate([p,p[:1]]); r=s._medan(np.concatenate([q,0*q[:,:1]],1),1.6)
            if r: gabung(r[0],np.where(m[r[0]],-r[1],r[1])); F[m&(F<-8)]=2.
        e=np.clip(F/bahu,0,1); pr=H*np.sqrt(1-(1-e)**2)
        for q,d in gurat:
            r=s._medan(lebar(q),.5)
            if r: pr[r[0]]*=1-d*np.clip(r[1]/.22+.5,0,1)
        q=np.clip(-F/sela,0,1); q=q*q*(3-2*q); s.h[:]=np.where(F>0,pr,s.h*q)
    def anyam(s,L,w,H=1.):       # L dari anyaman(): utas bawah dulu, lalu utas atas yang memotongnya
        for p,u in L:
            if not u: s.gores(p,w,H*.80,sela=.01)
        for p,u in L:
            if u: c=p.mean(0); s.gores(c+(p-c)*.9,w,H,sela=.42,ujung=False,punggung=.2)
def kabur(a,r):                  # kabur Gauss sederhana lewat tiga rata-rata kotak
    n=max(1,int(round(r))); 
    for ax in(0,1):
        for _ in range(3): q=np.pad(a,[(n+1,n) if i==ax else (0,0) for i in(0,1)],mode='edge'); c=np.cumsum(q,ax); a=(np.take(c,range(2*n+1,c.shape[ax]),ax)-np.take(c,range(0,c.shape[ax]-2*n-1),ax))/(2*n+1)
    return a
def anyaman(nx,ny,cx,cy,putus,x0=0.,y0=0.,geser=0):
    """simpul pada kisi nx*ny sel; persilangan di i+j genap, atau ganjil kalau geser=1; nx dan ny genap dengan geser=1 = semua utas tersambung, selain itu ada utas buntu di sudut; putus: {(i,j):'|' atau '-'}. Hasil: (garis, di_atas)"""
    T=lambda i,j:np.array([x0+i*cx,y0+j*cy]); o=[]; busur=lambda a,b,ta,tb:(lambda t:np.outer((1-t)**3,a)+np.outer(3*(1-t)**2*t,a+ta)+np.outer(3*(1-t)*t**2,b+tb)+np.outer(t**3,b))(np.linspace(0,1,9))
    for i in range(nx+1):
        for j in range(ny+1):
            if (i+j)%2!=geser: continue
            c=T(i,j); K=[np.array([cx*a/2,cy*b/2]) for a,b in((-1,-1),(1,1),(-1,1),(1,-1))]; kiri,kanan,atas_,bawah_=i==0,i==nx,j==0,j==ny; f=.62
            if (kiri or kanan) and (atas_ or bawah_): continue
            if atas_: a,b=K[2],K[1]; o.append((busur(c+a,c+b,-a*f,-b*f),False)); continue
            if bawah_: a,b=K[0],K[3]; o.append((busur(c+a,c+b,-a*f,-b*f),False)); continue
            if kiri: a,b=K[3],K[1]; o.append((busur(c+a,c+b,-a*f,-b*f),False)); continue
            if kanan: a,b=K[0],K[2]; o.append((busur(c+a,c+b,-a*f,-b*f),False)); continue
            p=putus.get((i,j))
            if p=='-':
                for a,b in((K[0],K[3]),(K[2],K[1])): o.append((busur(c+a,c+b,-a*f,-b*f),False))
            elif p=='|':
                for a,b in((K[0],K[2]),(K[3],K[1])): o.append((busur(c+a,c+b,-a*f,-b*f),False))
            else: u=i%2==0; o.append((np.linspace(c+K[0],c+K[1],5),u)); o.append((np.linspace(c+K[2],c+K[3],5),not u))
    return o
def putusan(nx,ny,n,benih,geser=0):      # sambungan acak yang dicerminkan, supaya anyamannya bervariasi
    r=np.random.default_rng(benih); C=[(i,j) for i in range(2,nx//2) for j in range(1,ny) if (i+j)%2==geser]; o={}
    for k in r.permutation(len(C)):
        i,j=C[k]
        if any(abs(i-a)+abs(j-b)<3 for a,b in o): continue
        o[(i,j)]=o[(nx-i,ny-j)]='-' if r.random()<.62 else '|'
        if len(o)>=n: break
    return o
def peta(P,nama,dasar=.40,tinggi=.62,relief=.9,gelap=1.):
    """tulis <nama>_c.png (warna), _n.png (normal, hijau ke atas), _r.png (merah = teduh, hijau = kasar, biru = logam). Bisa langsung dipakai bahan 'ubin' di armour.json.
    dasar, tinggi: terang alas dan ukiran; relief: curamnya; gelap: pekatnya celah"""
    h=P.h; k=P.k; r=np.random.default_rng(3); b=kabur(h,k*.16); d=kabur(h,k*.75)
    gy,gx=np.gradient(b*relief*k); n=np.stack([-gx,gy,np.ones_like(h)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True)      # hijau ke atas, sesuai glTF
    cek=np.clip((d-b)*2.1,0,1)*gelap; u=np.clip(b,0,1.1)/1.0; nois=kabur(r.standard_normal(h.shape),k*.5); nois=nois/nois.std()*.007+r.standard_normal(h.shape)*.007
    c=(dasar+(tinggi-dasar)*np.clip(u*1.3-.15,0,1)+np.clip((b-d)*.22,0,.12))*(1-cek)+.085*cek+nois; kas=np.clip(.36+.40*cek+.10*(1-np.clip(u,0,1))+nois*2,0,1); lo=np.clip(.95-.45*cek,0,1)
    I=lambda a:Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)); w=np.stack([c*1.0,c*.992,c*.975],-1); I(n*.5+.5).save(f'{nama}_n.png'); (I(np.concatenate([w,1.-P.lubang[...,None]],-1)) if P.lubang.any() else I(w)).save(f'{nama}_c.png'); I(np.stack([1-.8*cek,kas,lo],-1)).save(f'{nama}_r.png')
