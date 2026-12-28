import glob,sys; from PIL import Image
k=int(sys.argv[1]); F=sorted(glob.glob('/tmp/dt_*.png')); w,h=Image.open(F[0]).size; o=Image.new('RGB',(k*w,-(-len(F)//k)*h),(190,175,140))
for i,f in enumerate(F): m=Image.open(f).convert('RGBA'); o.paste(m,((i%k)*w,(i//k)*h),m)
o.save('/tmp/dt.png'); print(o.size)
