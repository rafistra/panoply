# Pelukis tekstur sederhana: bidang warna datar dengan garis tepi, goresan kuas, dan keausan tipis. Hasil JPG di paketnya.
from PIL import Image,ImageDraw,ImageFilter
def kanvas(w,h,warna): return Image.new('RGB',(w*2,h*2),warna)      # digambar dua kali lebih besar lalu dikecilkan
def poli(im,pts,warna,garis=None,tebal=4): d=ImageDraw.Draw(im); q=[(x*im.width,y*im.height) for x,y in pts]; d.polygon(q,fill=warna); garis and d.line(q+[q[0]],fill=garis,width=tebal*2,joint='curve')
def bulat(im,c,r,warna,garis=None,tebal=4): d=ImageDraw.Draw(im); x,y=c[0]*im.width,c[1]*im.height; rr=r*im.width; d.ellipse([x-rr,y-rr,x+rr,y+rr],fill=warna,outline=garis,width=tebal*2 if garis else 1)
def garis(im,pts,warna,tebal=6): d=ImageDraw.Draw(im); q=[(x*im.width,y*im.height) for x,y in pts]; d.line(q,fill=warna,width=tebal*2,joint='curve'); [d.ellipse([x-tebal,y-tebal,x+tebal,y+tebal],fill=warna) for x,y in q]
def simpan_cat(im,f,aus=.5,seed=1,mutu=86):
    import numpy as np; import scipy.ndimage as N
    im=im.resize((im.width//2,im.height//2),Image.LANCZOS); a=np.asarray(im).astype(float); r=np.random.default_rng(seed); h,w=a.shape[:2]; n1=N.gaussian_filter(r.normal(size=(h,w)),22); n1/=n1.std(); n2=N.gaussian_filter(r.normal(size=(h,w)),(.8,7)); n2/=n2.std(); n3=N.gaussian_filter(r.normal(size=(h,w)),2.2); n3/=n3.std(); a=a*(1+.045*n1+.022*n2)[...,None]; k=np.clip((n3*.6+n1*.7-2.5+.35*aus)*1.6,0,1)[...,None]*aus; a=a*(1-k*.55)+np.array([120,98,70])*k*.55; Image.fromarray(np.clip(a,0,255).astype('uint8')).save(f,quality=mutu)
