# lak hitam dengan lukisan merah dan kuning: lempeng dada, bingkai bertingkat untuk lempeng kecil, sisik rok, dan pelindung lengan (gambar sendiri mengikuti susunan motif zirah di Museum Burke)
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel/nuosu'); from toolkit import tekstur_lempeng; import plates as PL
exec(compile(open('/home/claude/zirah/bengkel/ornament.py').read(),'ornament.py','exec')); DEST='/home/claude/zirah/page/armours/nuosu'; os.makedirs(DEST,exist_ok=True); import run; DEST=run.alih(DEST); pi=np.pi
HIT,MER,KUN,JIN=(24,20,19),(158,38,24),(206,152,56),(214,112,40)
def lak(b,nama,q=87,kasar=.28):
    n2,n3,n1=nz(b.H,b.W,24,4),nz(b.H,b.W,70,5),nz(b.H,b.W,2.,6); b.im*=(1+.05*n2+.05*n3+.05*n1)[...,None]; au=np.clip((n2*.9+n3*.7+n1*.35-2.5)*.5,0,.32); b.tutup(au,(70,44,30)); b.rel+=.06*n2+.04*n1; b.simpan(nama,q,.45,(0*b.u,kasar+.05*n2+.35*au))
def sisir(b,P_,jarak,panjang,lebar,warna,tutup=True):      # rantai daun kecil sepanjang garis
    P_=np.vstack([P_,P_[:1]]) if tutup else P_; A=np.array([1,b.W/b.H])
    for a,c in zip(P_[:-1],P_[1:]):
        v=(c-a)/A; L=np.linalg.norm(v); e=v/L; n=np.array([-e[1],e[0]]); m=max(2,int(L/jarak)); t=(np.arange(m)+.5)/m; c0=a+(c-a)*t[:,None]; b.garis([np.array([x-e*panjang*A,x+(e*.1+n)*panjang*A*.9]) for x in c0]+[np.array([x-e*panjang*A,x+(e*.1-n)*panjang*A*.9]) for x in c0],lebar,warna)
# ---- lempeng dada: kotak 36 cm
W=H=1024; b=Bidang(W,H,HIT); G=lambda j:PL.uv(*PL.dalam(j).T); cm=.01/PL.UK
b.garis(G(.0035),.20*cm*1.6,MER,True)
g=PL.dalam(.0155)
for i in range(5):      # bunga empat kelopak di tepi miring
    a,c=g[i],g[(i+1)%5]; 
    if i==2: continue
    m=int(np.linalg.norm(c-a)/.0235); 
    for k in range(m+(i!=1)):
        p=PL.uv(*(a+(c-a)*(k/m if i!=1 else k/m))); w1,w2=(KUN,MER) if (k+i)%2 else (MER,KUN); b.bintik([p+np.array([dx,dy])*.42*cm for dx,dy in((1,0),(-1,0),(0,1),(0,-1))],.27*cm,w1); b.bintik([p],.16*cm,w2)
b.garis(G(.0295),.30*cm,MER,True); b.garis(G(.0345),.16*cm,KUN,True); b.garis(G(.0425),.16*cm,KUN,True); sisir(b,G(.0385),.0125,.0062,.11*cm,KUN); b.garis(G(.0470),.22*cm,MER,True)
def kunci(P_,sx,sy):      # kisi bersudut di pojok
    for r,w in((0,KUN),(.0065,MER),(.0130,KUN)):
        q=np.array([[0,.034-r],[.008,.034-r],[.008,.024-r*.4],[.018,.024-r*.4],[.018,.012],[.030-r,.012],[.030-r,0]]); b.garis(PL.uv(P_[0]+sx*q[:,0],P_[1]+sy*q[:,1]),.13*cm,w)
g=PL.dalam(.0495); kunci(g[3],1,1); kunci(g[2],-1,1); kunci(g[4]+[.0115,-.0035],1,-.70); kunci(g[1]+[-.0115,-.0035],-1,-.70)
# teratai
c0=np.array([0,.004]); uvp=lambda q:PL.uv(c0[0]+q[:,0],c0[1]+q[:,1])
def kelopak(th,L,w): t=np.linspace(0,1,24); wd=w*np.sin(pi*t**.75)**.9*(1-t*.25); ax=np.array([np.sin(th),np.cos(th)]); nx=np.array([ax[1],-ax[0]]); m=np.outer(L*t,ax); return np.concatenate([m+np.outer(wd,nx),(m-np.outer(wd,nx))[::-1]])
for th,L,w in((-1.32,.030,.0052),(1.32,.030,.0052),(-1.0,.034,.0066),(1.0,.034,.0066),(-.62,.036,.0078),(.62,.036,.0078),(-.30,.038,.0082),(.30,.038,.0082),(0,.041,.0088)): q=uvp(kelopak(th,L,w)); b.isi([q],JIN); b.garis(q,.10*cm,MER,True); b.garis(uvp(np.outer(np.linspace(.15,.8,8)*L,[np.sin(th),np.cos(th)])),.08*cm,KUN)
b.bintik([PL.uv(x,y) for x,y in((0,.052),(-.027,.044),(.027,.044))],.28*cm,KUN)
# lidah membulat dengan satu mata di tepi bawah
t=np.linspace(pi,0,30); yb=PL.Y0
b.isi([PL.uv(np.r_[-.030,.030*np.cos(t),.030],np.r_[yb-.01,yb+.030+.0285*np.sin(t),yb-.01])],HIT)
for r,w,l in((.030,MER,.22),(.0262,KUN,.14),(.0215,MER,.20)): b.garis(PL.uv(np.r_[-r,r*np.cos(t),r],np.r_[yb,yb+.030+r*np.sin(t)*.95,yb]),l*cm,w)
t=np.linspace(0,1,24); q=np.concatenate([np.stack([-.0125+.025*t,yb+.030+.0072*np.sin(pi*t)],1),np.stack([.0125-.025*t,yb+.030-.0072*np.sin(pi*t)],1)]); b.isi([PL.uv(*q.T)],MER); b.garis(PL.uv(*q.T),.12*cm,KUN,True); b.bintik([PL.uv(0,yb+.030)],.42*cm,KUN); b.bintik([PL.uv(0,yb+.030)],.24*cm,HIT); lak(b,'chest')
# ---- lempeng kecil: bingkai mengikuti tepi jala
W,H=384,512; b=Bidang(W,H,HIT); R=lambda j:np.array([[j,j*W/H],[1-j,j*W/H],[1-j,1-j*W/H],[j,1-j*W/H]])
b.garis(R(.020),.016,MER,True); b.garis(R(.140),.022,MER,True); b.garis(R(.185),.012,KUN,True); sisir(b,R(.222),.040,.021,.0085,KUN); b.garis(R(.262),.012,KUN,True); b.garis(R(.305),.018,MER,True); lak(b,'panel',85)
# ---- sisik rok: dua jenis, polos dan berbingkai kuning (baris bawah)
tekstur_lempeng(DEST,'scale',dasar=(20,21,25),logam=0.,kasar=.30,karat=.26,warna_karat=(26,40,78),gelap=.25,ukur=(256,192),seed=21,tempaan=.35,kilap_tepi=.5)
W,H=128,256; b=Bidang(W,H,HIT); b.garis(np.array([[.16,.05],[.16,.80],[.84,.80],[.84,.05]]),.075,KUN); b.isi(np.array([[0,.885],[1,.885],[1,1],[0,1]]),MER); lak(b,'hem',85,.32)
# ---- pelindung lengan: u mengelilingi, v dari pergelangan ke siku
W,H=512,768; b=Bidang(W,H,HIT); L=lambda v:np.array([[-.01,v],[1.01,v]])
for v,w,l in((.055,MER,.022),(.085,KUN,.006),(.185,KUN,.006),(.215,MER,.016),(.50,MER,.016),(.53,KUN,.006),(.63,KUN,.006),(.66,MER,.016),(.945,MER,.026)): b.garis(L(v),l,w)
for v0 in(.135,.58):
    for i in range(18): u=(i+.5)/18; b.bintik([[u,v0]],.017,KUN if i%2 else MER); b.bintik([[u,v0]],.008,HIT)
for i in range(4):      # tanduk domba berpasangan
    for m_ in(1,-1): t=np.linspace(0,1,40); r=.052*(1-.8*t); th=t*2*pi*1.15; u=(i+.5)/4+m_*(.055-r*np.cos(th)+.0); v=.355-r*np.sin(th)*W/H*1.15; b.garis(np.stack([u,v],1),.011,MER if i%2 else KUN)
lak(b,'armguard',85)
