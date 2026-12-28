import sys,glob; from PIL import Image,ImageDraw
z,s,k=sys.argv[1],sys.argv[2],int(sys.argv[3]); F=sorted(glob.glob(f'/tmp/lb/{z}_{s}_*.png')); w,h=Image.open(F[0]).size; o=Image.new('RGB',(k*w,-(-len(F)//k)*h),(190,175,140)); d=ImageDraw.Draw(o)
for i,f in enumerate(F): m=Image.open(f).convert('RGBA'); o.paste(m,((i%k)*w,(i//k)*h),m); d.text(((i%k)*w+4,(i//k)*h+2),f.split('_')[-2],fill=(120,0,0))
o.save(f'/tmp/lb_{z}_{s}.png'); print(o.size)
