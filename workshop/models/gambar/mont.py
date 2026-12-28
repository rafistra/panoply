from PIL import Image as I
N=['Siapa','Pakai','Bagian','Tempur','Serbu','Benda','BendaPeriksa','Kuda','KudaPeriksa']
for g,L in enumerate([N[:4],N[4:8]]):
    m=I.new('RGB',(2560,1600))
    for k,n in enumerate(L):m.paste(I.open(f'/tmp/pb_L-{n}.png').crop((0,0,1280,800)),((k%2)*1280,k//2*800))
    m.save(f'/tmp/A{g}.png')
for g,L in enumerate([N[:5],N[5:]]):
    m=I.new('RGB',(400*len(L),1100),'white')
    for k,n in enumerate(L):m.paste(I.open(f'/tmp/pb_H-{n}.png').crop((0,0,390,1100)),(k*400,0))
    m.save(f'/tmp/B{g}.png')
