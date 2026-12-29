from PIL import Image as I
N=['Samurai','Majapahit','Mamluk'];m=I.new('RGB',(2560,1980),'white')
for k,n in enumerate(N):m.paste(I.open(f'/tmp/pb_L-{n}.png').crop((0,0,1280,800)),((k%2)*1280,k//2*800));m.paste(I.open(f'/tmp/pb_H-{n}.png').crop((0,0,390,1160)),(1300+k*405,810))
m.save('/tmp/D0.png')
