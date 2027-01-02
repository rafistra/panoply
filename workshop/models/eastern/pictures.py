"""Memotong dan mengecilkan gambar mentah dari pictures.mjs menjadi lima berkas webp per zirah."""
import sys,json
from pathlib import Path
from PIL import Image
A=Path(__file__).resolve().parents[3]; F=Path(sys.argv[1]); B=lambda n:Image.open(F/f'{n}.png').convert('RGBA')
def potong(i): return i.crop(i.getchannel('A').point(lambda a:255*(a>10)).getbbox())
def tinggi(i,h): return i.resize((max(1,round(i.width*h/i.height)),h),Image.LANCZOS)
PUNCAK=dict(nuraghe=.97)      # tinggi bingkai untuk helm yang sangat tinggi, sama dengan pictures.mjs
for z in sys.argv[2:]:
    P=PUNCAK.get(z); hb=2*(P+.49) if P else 2.60; hk=2*(P-.07) if P else .72
    b=B(z+'_badan'); b=potong(b.crop((0,round(b.height/2-((P or .56)+.47)*b.height/hb),b.width,b.height)));      # tombak panjang dipotong sekitar 2,2 m dari lantai
    tinggi(b,934).save(A/f'assets/images/figure_{z}.webp',quality=88,method=6); tinggi(b,1000).save(A/f'assets/site/images/figure_{z}.webp',quality=88,method=6)
    B(z+'_dada').resize((420,420),Image.LANCZOS).save(A/f'assets/site/images/head_{z}.webp',quality=88,method=6)
    # kepala: dari puncak helm sampai pangkal leher
    k=B(z+'_kepala'); px=k.height/hk; dasar=round(k.height/2+(.165+.09)*px); k=potong(k.crop((0,0,k.width,dasar))); h=230 if k.height<1.45*k.width else min(300,round(230*k.height/k.width/1.45)); tinggi(k,h).save(A/f'assets/images/head_{z}.webp',quality=90,method=6)
    inv=json.load(open(A/f'assets/site/armours/{z}/armour.json'))['inventaris']; o=Image.new('RGBA',(1500,900))
    for n in range(len(inv)): o.paste(B(f'{z}_i{n}').resize((300,300),Image.LANCZOS),(n%5*300,n//5*300))
    o.save(A/f'assets/site/images/{z}.webp',quality=85,method=6)
