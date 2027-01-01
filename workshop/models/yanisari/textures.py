# kain ikat pinggang bergaris dan pita anyaman emas untuk topi (pola digambar sendiri)
import sys
exec(compile(open('/home/claude/zirah/bengkel/ornament.py').read(),'ornament.py','exec')); import run; DEST=run.alih('/home/claude/zirah/page/armours/yanisari'); os.makedirs(DEST,exist_ok=True); pi=np.pi
# kain: garis memanjang merah, kuning gading, dan hijau, dengan deret belah ketupat kecil
b=Bidang(512,256,(158,44,34)); KR,HI,KU=(232,214,170),(44,92,72),(206,150,60)
for v0,v1,c in((.06,.11,KR),(.13,.25,HI),(.27,.32,KR),(.68,.73,KR),(.75,.87,HI),(.89,.94,KR)): b.tutup(np.clip((b.v-v0)*200,0,1)*np.clip((v1-b.v)*200,0,1),c)
for i in range(8):
    x=(i+.5)/8; b.isi([np.array([[x-.040,.5],[x,.5-.105],[x+.040,.5],[x,.5+.105]])],KU); b.isi([np.array([[x-.022,.5],[x,.5-.058],[x+.022,.5],[x,.5+.058]])],KR); b.bintik([(x+1/16,.5),(x,.19),(x,.81)],.010,KU)
n=np.sin(b.u*2*pi*128)*np.sin(b.v*2*pi*64); b.im*=(1+.07*n)[...,None]; b.rel+=.35*n; b.derau(.05).simpan('sash',86,.9)
# pita emas: bunga kecil di antara dua garis, di atas benang emas
b=Bidang(1024,128,(190,146,70)); [b.garis([[[0,v],[1,v]]],.006,(120,40,30),naik=1.) for v in(.10,.90)]
for i in range(16): bunga(b,((i+.5)/16,.5),.019,(232,206,142),(130,42,32),6,naik=1.4); b.bintik([(i/16,.34),(i/16,.66),(i/16,.5)],.0045,(232,206,142),naik=1.2)
n=np.sin(b.u*2*pi*256)*np.sin(b.v*2*pi*32); b.im*=(1+.09*n)[...,None]; b.rel+=.5*n; b.derau(.05); b.simpan('gold_band',86,1.,(.75+0*b.u,.46+0*b.u))
