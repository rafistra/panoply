# Penunggang kuda berzirah kain Sudan sekitar 1898 menurut mantel AF3557 dan helm AF3558 (Penn Museum); pedang AF3365
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/africa/kit.py').read(),'africa/kit.py','exec'))
Z=Zirah('sudan'); K=Z.K
Z.bahan('besi','kuningan','tali_kulit','gagang','kayu_tombak',sol='kulit #6a4427',tali_sandal='kulit #553420',sirwal='linen #e2d8c2',kemeja='linen #ddd2b9',mantel=dict(jenis='ubin',peta='quilt.jpg',kasar=.95,dua=True),merah='katun #7a2630',hitam='katun #1e1b1c',hitam_bahu='katun #1e1b1c',merah_bahu='katun #7a2630',bunga=dict(jenis='ubin',peta='floral.jpg',kasar=.95,dua=True),biru_tua='katun #1b2028',kulit_sarung='kulit #6b3320',baja_helm='besi_gelap #6d675d',tempelan='kulit #5a3424')
# kain berlapis: kotak jahitan 1 cm, garis mendatar lebih jelas; satu gambar = 12 cm
rng=np.random.default_rng(5); n=480; a=np.arange(n)/n*12; X_,Y_=np.meshgrid(a,a); fx,fy=np.abs(X_-np.round(X_)),np.abs(Y_-np.round(Y_)+.05*np.sin(X_*2*np.pi/12*5)); wb=lambda s:(lambda q:q/q.std())(N.gaussian_filter(rng.normal(size=(n,n)),s,mode='wrap'))
g=1-.50*np.exp(-(fy/.075)**2)*(.8+.2*wb((1,9)).clip(-1,1))-.20*np.exp(-(fx/.06)**2)+.05*(1-(2*fx)**2)*(1-(2*fy)**2)+.035*wb(1)+.05*wb(26)+.030*wb((.6,4)); im=Image.fromarray(np.clip(g[...,None]*np.array([202,178,134]),0,255).astype(np.uint8)); im.save(AS(Z)+'quilt.jpg',quality=88)
# kain merah berbunga kuning, jahitan tegak 1,1 cm; satu gambar = 22 cm, menyambung di semua sisi
n=880; im=Image.new('RGB',(n,n),(178,52,34)); d=ImageDraw.Draw(im); kun,hij=(202,160,52),(150,132,50)
def ulang(f): [f(dx,dy) for dx in(-n,0,n) for dy in(-n,0,n)]
def sulur(dx,dy):
    for k in range(4):
        x0,y0=n*(k+.5)/4,n*((k*.37)%1); q=[(x0+62*np.sin(t*2*np.pi)+22*np.sin(t*4*np.pi+k)+dx,y0+t*n+dy) for t in np.linspace(0,1,60)]; d.line(q,fill=kun,width=5)
        for j in range(8): t=j/8+.05; p=(x0+62*np.sin(t*2*np.pi)+22*np.sin(t*4*np.pi+k)+dx,y0+t*n+dy); s=1 if j%2 else -1; d.polygon([p,(p[0]+s*34,p[1]-16),(p[0]+s*52,p[1]+4),(p[0]+s*28,p[1]+14)],fill=kun if j%3 else hij)
ulang(sulur); B_=[(n*((i*.382+.11)%1),n*((i*.618+.2)%1),30+8*(i%3)) for i in range(13)]
def kembang(dx,dy):
    for i,(x,y,r) in enumerate(B_):
        for k in range(6): a=k*np.pi/3+i; c=(x+dx+r*.72*np.cos(a),y+dy+r*.72*np.sin(a)); d.ellipse([c[0]-r*.42,c[1]-r*.42,c[0]+r*.42,c[1]+r*.42],fill=kun)
        d.ellipse([x+dx-r*.34,y+dy-r*.34,x+dx+r*.34,y+dy+r*.34],fill=hij)
ulang(kembang); G_=np.asarray(im).astype(float); a=np.arange(n)/n*20; fx=np.abs(a-np.round(a))[None]; rng=np.random.default_rng(7); wb=lambda s:(lambda q:q/q.std())(N.gaussian_filter(rng.normal(size=(n,n)),s,mode='wrap')); G_=N.gaussian_filter(G_,(1.2,1.2,0),mode='wrap')*(1-.48*np.exp(-(fx/.10)**2)+.10*(1-(2*fx)**2)+.05*wb((9,2))+.03*wb(1)+.05*wb(30))[...,None]; Image.fromarray(np.clip(G_,0,255).astype(np.uint8)).resize((640,640),Image.LANCZOS).save(AS(Z)+'floral.jpg',quality=88)
Z.celana('sirwal','sirwal',bawah=-1.370,prof=((-.72,.022),(-.90,.040),(-1.10,.042),(-1.25,.040),(-1.40,.038)),gombrong=.014,lipat=.010,n=12000)
Z.baju('kemeja','kemeja',hem=-.930,lengan=ALL-.030,longgar=.002,lengan_prof=[(0,.004),(ALL,.003)],kibar=.015,lipat=.008,leher=-.112)
Z.sandal('sandal','sol','tali_sandal',tebal=.0085,lebih=.0060,jenis='jepit',lebar=.0090,ikat=0)
Z.baju('mantel','mantel',hem=-1.125,lengan=ALL-.030,tebal=.0100,jarak=.0016,longgar=.006,lengan_prof=[(0,.010),(.25,.016),(ALL,.013)],kibar=.090,lipat=.006,nl=7,leher=-.126,kerah=.022,dekolte=.06,ikat=None,belah=[('depan',-.610),('belakang',-.610)],tepi='merah',tepi_w=.0105,tepi_di=('hem','lengan','belah'),tepi2='hitam',tepi2_w=.0045,n=26000); Z.peta_kain(['mantel__mantel'],.120)
for t0 in(0,180):
    for sg in(1,-1):
        for b,w,o,y0 in(('hitam',.0230,.0010,-.236),('merah',.0092,.0026,-.235)): Z.jalur('mantel',b+'_bahu',t0,sg*.128,w,y0,-.500,off=o+.0018,teb=.0018); Z.jalur('mantel',b,t0,sg*.128,w,-.497,-1.1215,off=o,teb=.0018)
# pita yang sama menyeberang bahu dalam satu potong, di bidang tegak x = 12,8 cm
UB=np.minimum(Z.B,Z.L); sd=np.linspace(W(-8),W(188),19); d_=np.stack([0*sd,np.sin(sd),np.cos(sd)],1)
for sg in(1,-1):
    o_=np.array([[sg*.128,-.245,-.010]]).repeat(len(sd),0); rb_=radius(UB,Z.lo,Z.h,o_,d_,.25); pb=o_+d_*rb_[:,None]
    for b,w,o in(('hitam',.0230,.0046),('merah',.0092,.0064)): Z.pita_lebar('mantel',b+'_bahu',[tuple(q) for q in pb],w=w,teb=.0018,off=o,n=60)
for b in('hitam_bahu','merah_bahu'): Z.W['mantel__'+b]='baju'      # pita ikut bergerak bersama mantelnya
for tempat,x0,bn in(('lengan',.075,'lengan_'),('hasta',.120,'hasta_')):
    T_,ke_,_=Z.di_anggota(tempat,x0-.015,x0+.085,.0012); K2=Kaku()
    for i,b in enumerate(('merah','hitam')): K2.lembar(f'mantel__{b}',lambda a,v,i=i:T_(np.asarray(a),(.022 if tempat=='lengan' else .015)+.031*i+.030*np.asarray(v),.0024),np.linspace(-1.15,1.15,25),np.linspace(0,1,5),0.,.0020,lambda Q:T_.luar(Q))
    Z.pasang_anggota(K2,bn)
Z.ys=-.620; Z.kaskara('pedang',akhir=(.158,-.612,-.085),pit=(64,70,76),yaw=(-12,-5,2),zz=(-.140,-.115,-.090)); Z.tambah_medan(('mantel','pedang'))
# kerudung katun berlapis, terbuka di depan dan berbelah di belakang; dijahit ke mangkuk besi
Z.tudung('kerudung','bunga',tebal=.0085,jarak=.0088,rb=.335,gepeng=1.42,muka=((0,-.006),(.060,.052)),n=17000,lipat=.004,potong=lambda X,Y,Z_:np.maximum(np.where((Z_>0)&(Y<-.006),.060-.016*np.clip((-.10-Y)/.06,0,1)+.020*np.clip((-.22-Y)/.2,0,1)-np.abs(X),-1.),np.where((Z_<0)&(Y<-.215),(-.215-Y)*.30-np.abs(X),-1.)),tepi='biru_tua',tepi_w=.0070); Z.peta_kain(['kerudung__bunga'],.220)
H=Helm(Z,AX=.1050,AF=.1160,AB=.1230,Yb=.050,Yt=.148,pang=2.05,rim=lambda t:.006*np.cos(t)); H.kubah('baja_helm',teb=.0020,nu=145,nv=33,gulung=.0012,lapis='tempelan'); q=H.tahap('puncak',9,(0,.16,0)); c=H(0.,1-3e-3); bubut(K,f'{q}__baja_helm',c[1]+np.array([-.002,-.0015,.0015,.0022]),[.0230,.0245,.0240,.0010],26,T=np.array([0,0,H.CZ])); bubut(K,f'{q}__kuningan',c[1]+np.array([.001,.0015,.0050,.0065,.0080,.0120,.0165,.0205,.0235,.0240]),[.0060,.0080,.0078,.0045,.0050,.0078,.0074,.0052,.0022,.0004],18,T=np.array([0,0,H.CZ]))
t=np.linspace(0,2*np.pi,61)[:-1]; [K.bola('kabuto_kubah__hitam',p,.0015,(1,1,1),0) for p in H(t,.045,.0022)]; H.tempel('tempelan',[(0,.016),(.007,.010),(.010,0),(.007,-.010),(.002,-.014),(-.002,-.014),(-.007,-.010),(-.010,0),(-.007,.010)],t0=12,f0=.20,teb=.0014,nm='kubah_tempel')
T=Kaku(); tombak_lengkap(T,-1.112,.920,.46,.0125,'tombak',bentuk=((0,.14,.22,.44,.80,1),(.0100,.0100,.0200,.0330,.0190,.0006)),besi='besi')
Z.ikut=dict(kerudung='helm')
Z.selesai(['sirwal','kemeja','sandal','mantel','pedang','helm','tombak'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0125,titik=(-.42,-.52,.215),lantai=-1.116))
