# brokat jubah, lempeng persegi berhias, pita helm, pelat baja berukir, dan kain sutra perisai (semua pola digambar sendiri; tulisan asli tidak ditiru)
import sys
exec(compile(open('/home/claude/zirah/bengkel/ornament.py').read(),'ornament.py','exec')); import run; DEST=run.alih('/home/claude/zirah/page/armours/akkoyunlu'); os.makedirs(DEST,exist_ok=True); pi=np.pi
BAJA,EMAS,PERAK,GELAP=(146,149,154),(206,160,82),(214,214,208),(58,54,52)
def logam(b,nama,kasar=.36,normal=1.2,a=.9): d=np.clip(b.rel/2,0,1); b.derau(.05); b.simpan(nama,86,normal,(.96+0*b.u,kasar-.06*d+.05*nz(b.H,b.W,20,9)))
# brokat: dasar kuning tua, tangkai berulir dan bunga biru serta putih
K0=(188,126,46); b=Bidang(512,512,K0)
for u,v,d in((.25,.25,1),(.75,.75,-1)): sulur(b,(u,v),.20,(120,68,28),.010,0.,d); sulur(b,(u,v),.20,(120,68,28),.010,pi,d)
for u,v in((.25,.25),(.75,.75)): bunga(b,(u,v),.085,(44,72,118),(232,216,180),8,naik=.8)
for u,v in((.75,.25),(.25,.75)): bunga(b,(u,v),.062,(232,216,180),(150,46,36),6,naik=.8); [bunga(b,(u+dx,v+dy),.022,(150,46,36),(232,216,180),5) for dx,dy in((.11,0),(-.11,0),(0,.11),(0,-.11))]
n=np.sin(b.u*2*pi*128)*np.sin(b.v*2*pi*128); b.im*=(1+.05*n)[...,None]; b.rel+=.2*n; b.derau(.04).simpan('brocade',86,.9)
# lempeng persegi: bingkai emas, mawar perak, sudut bersulur
b=Bidang(256,256,BAJA); e=.085; b.garis([[[e,e],[1-e,e],[1-e,1-e],[e,1-e]]],.030,EMAS,True,naik=2.); bunga(b,(.5,.5),.235,PERAK,EMAS,8,pi/8,naik=1.8); [b.garis([np.stack([.5+sx*(.20+.13*np.cos(t)),.5+sy*(.27+.06*np.sin(t))],1)],.014,EMAS,naik=1.2) for t in(np.linspace(-.6,pi*1.3,20),) for sx in(1,-1) for sy in(1,-1)]; b.bintik([(.5+sx*.43,.5+sy*.43) for sx in(1,-1) for sy in(1,-1)],.026,EMAS,naik=2.5); logam(b,'plate')
# pita helm: sulur perak di atas dasar gelap, di antara dua garis emas
b=Bidang(1024,160,(96,97,100)); [b.garis([[[0,v],[1,v]]],.0055,EMAS,naik=2.) for v in(.07,.93)]; u=np.linspace(0,1,500); b.garis([np.stack([u,.5+.24*np.sin(u*2*pi*8)],1)],.0060,PERAK,naik=1.6)
for i in range(16): c=((i+.5)/16,.5-.10*(-1)**i); bunga(b,c,.020,PERAK,EMAS,6,naik=1.6); sulur(b,(c[0]+.022,c[1]),.016,PERAK,.0026,0,(-1)**i,1.1,naik=1.)
logam(b,'band',.34)
# pelat baja: bingkai dan sulur tipis berperak
b=Bidang(384,512,(150,153,158)); e=.05; b.garis([[[e,e*.75],[1-e,e*.75],[1-e,1-e*.75],[e,1-e*.75]]],.014,EMAS,True,naik=1.6)
for j in range(3): [sulur(b,(.5+sx*.19,.20+.30*j),.17,(196,197,196),.007,0 if sx>0 else pi,sx,1.3,naik=.8) for sx in(1,-1)]; bunga(b,(.5,.20+.30*j),.055,(204,204,200),EMAS,6,naik=1.)
logam(b,'steel_engraved',.34,.9)
# perisai: gelang sutra berwarna dengan delapan bintang dan sulur
b=Bidang(768,768,(150,46,36)); x,y=b.u-.5,b.v-.5; r=np.hypot(x,y); a=np.arctan2(y,x); BI,KR,HI=(40,66,112),(228,212,172),(58,96,78)
for r0,r1,c in((.10,.155,BI),(.155,.17,KR),(.385,.40,KR),(.40,.46,BI),(.46,.475,KR)): b.tutup(np.clip((r-r0)/.003,0,1)*np.clip((r1-r)/.003,0,1),c)
for i in range(8):
    w=i*pi/4; c=(.5+.278*np.cos(w),.5+.278*np.sin(w)); t=np.arange(16)*pi/8; P_=lambda s:np.stack([c[0]+s*np.where(np.arange(16)%2,.62,1)*np.cos(t+w),c[1]+s*np.where(np.arange(16)%2,.62,1)*np.sin(t+w)],1); b.isi([P_(.088)],KR); b.isi([P_(.074)],HI); bunga(b,c,.040,KR,(150,46,36),8,w); w+=pi/8; [sulur(b,(.5+q*np.cos(w),.5+q*np.sin(w)),.040,(214,164,84),.0055,w+pi*(q>.28),1 if q>.28 else -1,1.2) for q in(.235,.325)]
for i in range(24): w=i*pi/12; bunga(b,(.5+.430*np.cos(w),.5+.430*np.sin(w)),.019,KR,(214,164,84),6,w)
g=(r*94)%1; b.im*=(1-.30*np.clip(1-np.minimum(g,1-g)/.16,0,1))[...,None]; b.rel+=5*np.sqrt(np.clip(1-(2*g-1)**2,0,1)); s=np.sin(a*260+np.floor(r*94)*2.); b.im*=(1+.05*s)[...,None]; b.derau(.04).simpan('shield',86,.8)
