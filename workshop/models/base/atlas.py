import json,os
from PIL import Image,ImageDraw
A=json.load(open('page/data/inventaris.json'))['alat'];os.makedirs('page/gambar',exist_ok=True);N=300
for z in('ksatria','samurai','mamluk'):
    o=Image.new('RGBA',(5*N,3*N))
    for a in A:
        if a['zirah']==z: o.paste(Image.open(f"kecil/{a['id']}.png").convert('RGBA').resize((N,N),Image.LANCZOS),(a['petak']%5*N,a['petak']//5*N))
    o.save(f'page/gambar/{z}.webp',quality=82,method=6);bg=Image.new('RGBA',o.size,(107,32,35,255));bg.alpha_composite(o);bg.convert('RGB').save(f'atlas_{z}.png');print(z,os.path.getsize(f'page/gambar/{z}.webp'))
