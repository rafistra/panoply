import sys,glob; from PIL import Image,ImageDraw
a,k=sys.argv[1],int(sys.argv[2]); F=sorted(glob.glob(f'/tmp/{a}_[0-9]*_*.png')); w,h=Image.open(F[0]).size; o=Image.new('RGB',(k*w,-(-len(F)//k)*h),(190,175,140)); d=ImageDraw.Draw(o)
for i,f in enumerate(F): m=Image.open(f).convert('RGBA'); o.paste(m,((i%k)*w,(i//k)*h),m); d.text(((i%k)*w+4,(i//k)*h+2),f.split('/')[-1][len(a)+1:-4],fill=(120,0,0))
o.save(f'/tmp/{a}.png'); print(o.size)
