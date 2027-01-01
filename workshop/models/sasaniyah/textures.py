# kain bermedali manik dengan bunga, dan lempeng helm bermotif bulu (gambar sendiri; binatang milik raja sengaja tidak dipakai)
import sys
exec(compile(open('/home/claude/zirah/bengkel/ornament.py').read(),'ornament.py','exec')); import run; DEST=run.alih('/home/claude/zirah/page/armours/sasaniyah'); os.makedirs(DEST,exist_ok=True); pi=np.pi
BIRU,KREM,MERAH,EMAS=(44,70,112),(226,208,168),(150,48,38),(204,158,82); b=Bidang(512,512,BIRU); r=np.hypot(b.u-.5,b.v-.5); pita=lambda a,c,l:np.clip((l-np.abs(r-a))/.004,0,1)
b.tutup(pita(.375,0,.052),MERAH,naik=.6); [b.tutup(pita(a,0,.006),KREM,naik=1.) for a in(.322,.428)]; b.bintik([(.5+.375*np.cos(a),.5+.375*np.sin(a)) for a in np.arange(20)*pi/10],.026,KREM,naik=1.2)
bunga(b,(.5,.5),.235,KREM,MERAH,8,pi/8,naik=1.); bunga(b,(.5,.5),.130,EMAS,MERAH,8,0,naik=1.)
for u in(0,1):
    for v in(0,1): bunga(b,(u,v),.125,EMAS,KREM,4,pi/4,naik=1.)
n=(np.sin(b.u*2*pi*128)*np.sin(b.v*2*pi*128)); b.im*=(1+.05*n)[...,None]; b.rel+=.25*n; b.derau(.035).simpan('cloth',86,1.2)
W,H=768,512; b=Bidang(W,H,(150,152,154)); nx,ny=12,8
for j in range(ny-1,-2,-1):      # baris bulu dari atas ke bawah; ujung bawah menutup pangkal baris berikutnya
    f=(b.u*nx+.5*(j%2))%1-.5; v=b.v*ny-j; ujung=1.35-1.5*np.abs(f)**2.2; m=np.clip((ujung-v)/.05,0,1)*(v>0)
    w_=.98-.30*np.clip((.10-(ujung-v))/.10,0,1)-.26*np.clip((.05-np.abs(f))/.03,0,1)*(v<ujung-.14)-.13*(np.sin((v+np.abs(f)*1.4)*34)>.25)*(np.abs(f)>.05); tinggi=.8-.5*np.abs(f)+.7*v-.9*np.clip((.05-np.abs(f))/.03,0,1)*(v<ujung-.14)
    b.im=b.im*(1-m[...,None])+np.array((206,206,202),F4)*(w_*m)[...,None]; b.rel=b.rel*(1-m)+tinggi*3*m
b.derau(.05).simpan('feather',86,1.1,(.92,.38))
