import sys,glob,os,json
from PIL import Image
G='/tmp/gm/';P='/home/claude/pb/u/';A=json.load(open('/home/claude/utama/data/inventory.json'))['alat']
def pot(i):return i.crop(i.getchannel('A').point(lambda a:255 if a>8 else 0).getbbox())
def tg(a,h):return a.resize((round(a.width*h/a.height),h),Image.LANCZOS)
def simpan(a,n,q):
    ad=os.path.exists(P+n+'.webp');h=Image.open(P+n+'.webp').height if ad else 300;ad or a.save(P+n+'.webp');a=tg(a,h);print(n,Image.open(P+n+'.webp').size,'->',a.size);a.save(P+n+'.webp',quality=q);return a
for z in sys.argv[1:]:
    W=Image.new('RGB',(1500,1500),(214,196,150));B=lambda f:Image.open(G+z+'_'+f+'.png').convert('RGBA')
    a=tg(simpan(pot(B('l')),'figure_'+z,86),580);W.paste(a,(0,0),a);x=a.width+20
    for f in sorted(glob.glob(G+z+'_q_*.png')):
        a=simpan(pot(Image.open(f).convert('RGBA')),'pose_'+os.path.basename(f)[:-4].replace('_q_','_'),86);W.paste(a,(x,0),a);x+=a.width+10
    o=Image.new('RGBA',Image.open(f'page/images/{z}.webp').size if os.path.exists(f'page/images/{z}.webp') else (1500,300*(-(-sum(a['zirah']==z for a in A)//5))))
    for a in A:
        if a['zirah']==z:k=a['petak'];o.paste(B(f'i{k}'),(k%5*300,k//5*300))
    o.save(f'src/buku/atlas_{z}.webp',quality=82,method=6)
    k=next((a['petak'] for a in A if a['zirah']==z and a['jala']=='helm' or a['id'].endswith('helm') and a['zirah']==z),None)
    if k is None:continue
    h=simpan(pot(o.crop((k%5*300,k//5*300,k%5*300+300,k//5*300+300))),'head_'+z,88);W.paste(h,(1250,320),h);o2=o.resize((1500,o.height));W.paste(o2,(0,600),o2);W.save(f'/tmp/gk_{z}.png')
