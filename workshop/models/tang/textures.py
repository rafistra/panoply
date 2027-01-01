# lukisan pada zirah Tang, warnanya mengikuti patung berwarna Zheng Rentai (664) tetapi polanya digambar sendiri
import sys
exec(compile(open('/home/claude/zirah/bengkel/ornament.py').read(),'ornament.py','exec')); DEST='/home/claude/zirah/page/armours/tang'; os.makedirs(DEST,exist_ok=True); import run; DEST=run.alih(DEST)
EMAS,MERAH,KREM,HIJAU,BIRU,HITAM=(204,160,78),(122,38,28),(226,210,176),(52,104,86),(58,92,128),(38,32,30); pi=np.pi
# panel dada: medan hijau berawan, pinggir merah tua berbunga dengan garis emas
b=Bidang(512,512,HIJAU); x,y=2*b.u-1,2*b.v-1; r=(np.abs(x)**3.2+np.abs(y)**3.2)**(1/3.2)
for i,(u,v) in enumerate(((.30,.30),(.70,.30),(.30,.72),(.70,.72))): awan(b,(u,v),.085,(120,160,128),.006,.3*(-1)**i,(-1)**i)
b.tutup(ss:=np.clip((r-.735)/.01,0,1),MERAH); [bunga(b,(.5+.5*.86*np.sign(np.cos(a))*abs(np.cos(a))**.62,.5+.5*.86*np.sign(np.sin(a))*abs(np.sin(a))**.62),.030,KREM,EMAS,6,a) for a in np.linspace(0,2*pi,21)[:-1]]
b.tutup(np.clip(1-np.abs(r-.735)/.016,0,1)*1.6,EMAS,naik=1.); b.derau(.05).simpan('panel',86,1.5)
# rok zirah: pinggir merah berbunga krem, di dalamnya baris lempeng emas tua dengan jahitan merah
W,H=1536,576; b=Bidang(W,H,(150,108,58)); n=34; br=7
for k in range(br):
    v0,v1=.02+k*.118,.02+(k+1)*.118; f=(b.u*n+.5*(k%2))%1; m=(b.v>=v0)&(b.v<v1); t=(b.v-v0)/(v1-v0); b.im*=np.where(m,1-.30*np.clip((.12-np.minimum(f,1-f))/.12,0,1)-.22*np.clip((t-.86)/.14,0,1)+.10*np.clip((.25-np.abs(t-.35))/.25,0,1),1)[...,None]; b.rel+=np.where(m,np.clip(np.minimum(f,1-f)/.10,0,1)*.8+.5*t,0)
    b.tutup(np.clip(1-np.abs(b.v-v0-.020)/.0085,0,1)*1.5*m,(140,40,30)); b.tutup(np.clip(1-np.abs(b.v-v0-.020)/.022,0,1)*(np.abs(f-.5)<.05)*1.4*m,HITAM)
pg=np.maximum((b.v-.855)/.012,(.052-b.u)/.004); b.tutup(pg,MERAH); b.rel*=1-np.clip(pg,0,1)
for i in range(30): bunga(b,(.075+.0315*i,.928),.0125,KREM,EMAS,8)
for i in range(7): bunga(b,(.026,.06+.128*i),.0105,KREM,EMAS,8)
b.tutup(np.clip(1-np.abs(np.maximum(b.v-.855,(.052-b.u)*W/H*1.)) /.006,0,1)*1.5,EMAS,naik=.8); b.derau(.05).simpan('skirt',85,1.6)
# rok lipit: lajur biru, krem, merah, hijau; kelim hijau bertepi emas
W,H=2048,640; b=Bidang(W,H,KREM); N_=48; i=np.floor(b.u*N_).astype(int)%4
for k,c in enumerate((BIRU,KREM,(150,52,36),HIJAU)): b.tutup((i==k)*1.,c)
for k in range(N_):
    c={0:KREM,1:BIRU,2:KREM,3:KREM}[k%4]
    for j in range(7): bunga(b,((k+.5)/N_,.14+.115*j+.055*(k%2)),.0052,c,EMAS,6)
b.tutup((b.v>.925)*1.,HIJAU); b.tutup(np.clip(1-np.abs(b.v-.925)/.006,0,1)*1.6,EMAS); b.derau(.06).simpan('pleats',84)
# tirai leher: krem bersulur halus, tepi emas
W,H=1024,512; b=Bidang(W,H,(222,206,172))
for k in range(8):
    for j in range(3): sulur(b,((k+.5)/8,(j+.55)/3.1),.052,(178,140,86),.0032,1.2*k+j,1 if (k+j)%2 else -1,1.5)
b.tutup(np.clip((np.maximum(b.v,np.abs(b.u-.5)*2*.985)-.945)/.006,0,1),EMAS); b.derau(.05).simpan('curtain',84)
# penutup perut: kulit krem keemasan bermotif bunga kecil
b=Bidang(1024,256,(206,178,124))
for k in range(22):
    for j in range(3): bunga(b,((k+.5*(j%2)+.3)/22,(j+.5)/3),.0095,(176,134,70),MERAH,4)
b.derau(.05).simpan('belly',84)
# pelindung bahu berkepala binatang: krem kemerahan, hidung merah, alis hijau, belang di samping
b=Bidang(768,512,(206,160,98)); c=(b.u-.5)*2*.98; s=b.v*.142; a=np.abs(c); G=lambda a0,s0,ra,rs:np.exp(-((a-a0)/ra)**2-((s-s0)/rs)**2); g=lambda f,t=5:np.clip(.5+f*t,0,1); W_=(66,38,24)
b.tutup(g(G(0,.116,.30,.026)-.45,6),(232,214,182)); b.tutup(g(G(.37,.060,.150,.0190)-.45,6),(232,214,182))      # moncong dan sekitar mata lebih pucat
b.tutup(g(G(.37,.060,.100,.0095)-.42,8),(40,24,18)); b.tutup(g(G(.37,.060,.080,.0075)-.42,8),(226,172,60)); b.tutup(g(G(.37,.060,.022,.0068)-.42,8),(16,12,12))      # mata kuning berpupil tegak
b.tutup(g(.0052-np.abs(s-(.036+.090*(a-.22)**2)),400)*(a>.10)*(a<.62),W_); b.tutup(g(.0032-np.abs(s-.0155-.030*a),500)*(a<.34),W_); b.tutup(g(.0032-np.abs(s-.0280-.030*a),500)*(a<.20),W_); b.tutup(g(.020-a,60)*(s>.010)*(s<.046),W_)      # alis dan belang dahi
b.tutup(g(G(0,.108,.105,.0075)-.45,7),(140,44,34)); b.tutup(g(.010-a,90)*(s>.112)*(s<.128),W_); b.tutup(g(.0030-np.abs(s-.1255-.040*a**1.5),500)*(a<.56),(96,22,18)); b.tutup(g(.0022-np.abs(s-.1185-.040*a**1.5),500)*(a<.50)*(a>.03)*(np.sin(a*95)>.55),W_)      # hidung, bibir, titik kumis
b.tutup(np.clip((a-.58)/.05,0,1)*np.clip((np.sin(a*26+s*120)-.15)*3,0,1),W_); b.tutup(np.clip((.008-s)/.002,0,1),EMAS); b.derau(.06).simpan('beast',85)
# pelindung lengan bawah: hijau di atas, pita emas, krem berbunga di bawah
b=Bidang(512,512,(56,106,84)); b.tutup((b.v>.50)*1.,KREM)
for k in range(8): awan(b,((k+.5)/8,.26),.034,(128,164,128),.0045,0,(-1)**k); [bunga(b,((k+.5*(j%2)+.25)/8,.62+.13*j),.022,(150,52,36),EMAS,8) for j in range(3)]
b.tutup(np.clip(1-np.abs(b.v-.50)/.026,0,1)*3,EMAS); b.derau(.05).simpan('forearm',84)
# pita helm: merah dengan sisik bergaris gelap
W,H=1024,256; b=Bidang(W,H,(140,42,30)); n=44
for j in range(7): yy=(j+1)/7.2; f=((b.u*n+.5*(j%2))%1-.5)*2; d=b.v-(yy-.075*(1-np.sqrt(np.clip(1-f**2,0,1)))*-1-.075); b.tutup(np.clip(1-np.abs(d)/.012,0,1)*1.3*(np.abs(f)<1),(58,18,16),naik=-.5)
b.derau(.05).simpan('brow',84,1.)
# punggung: kulit emas tua bersulur
b=Bidang(768,512,(168,120,62)); x,y=2*b.u-1,2*b.v-1; r=(np.abs(x)**4+np.abs(y)**4)**.25
for u,v,d in((.27,.5,1),(.73,.5,-1)): sulur(b,(u,v),.15,(214,176,104),.008,pi/2,d,1.7)
bunga(b,(.5,.5),.085,KREM,MERAH,10,tepi=MERAH); b.tutup(np.clip((r-.86)/.012,0,1),MERAH); b.derau(.05).simpan('back',84)
