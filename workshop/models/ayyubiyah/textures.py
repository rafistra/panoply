# kain sutra berlajur jahitan dan pita lengan berpola jalinan (bukan tulisan; kalimat aslinya tidak diketahui)
import sys
exec(compile(open('/home/claude/zirah/bengkel/ornament.py').read(),'ornament.py','exec')); import run; DEST=run.alih('/home/claude/zirah/page/armours/ayyubiyah'); os.makedirs(DEST,exist_ok=True); pi=np.pi
HIJAU,EMAS,MUDA,HITAM=(38,82,70),(196,152,76),(70,122,104),(34,30,32); b=Bidang(512,512,HIJAU); nj=5      # lima lajur selebar 3,5 cm
f=(b.u*nj)%1; gembung=np.sqrt(np.clip(1-(2*f-1)**2,0,1)); b.rel+=10*gembung; b.im*=(.66+.40*gembung)[...,None]
for i in range(nj):
    for j in range(5): c=((i+.5)/nj,((j+.5*(i%2)+.25)/5)%1); t=np.array([[0,-1],[.62,0],[0,1],[-.62,0]]); b.isi([np.array(c)+t*.034],EMAS,.8,naik=.5); b.isi([np.array(c)+t*.016],HIJAU,.9)
tusuk=(np.minimum(f,1-f)<.045)*((b.v*36)%1<.62); b.tutup(tusuk*1.,MUDA,.9,naik=1.2)
n=np.sin(b.u*2*pi*150)*np.sin(b.v*2*pi*150); b.im*=(1+.05*n)[...,None]; b.rel+=.2*n; b.derau(.04).simpan('quilt',86,.9)
W,H=1024,128; b=Bidang(W,H,HITAM)      # pita lengan: jalinan dua garis dengan bunga kecil di antaranya
for v in(.09,.91): b.garis([[[0,v],[1,v]]],.0045,EMAS,naik=1.)
u=np.linspace(0,1,400); [b.garis([np.stack([u,.5+s*.25*np.sin(u*2*pi*10)],1)],.0075,EMAS,naik=1.) for s in(1,-1)]
for i in range(20): bunga(b,((i+.5)/20,.5),.0085,EMAS,HITAM,6,naik=.8)
b.derau(.05).simpan('tiraz',86,1.1)
