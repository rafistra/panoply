# Perwira kereta perang Mesir sekitar 1325 SM menurut zirah sisik kulit, khopesh, dan perisai dari makam Tutankhamun (KV62)
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/africa/kit.py').read(),'africa/kit.py','exec'))
Z=Zirah('mesirbaru'); K=Z.K
Z.bahan('tali_kulit','kulit','papan','tali_pegangan',linen_halus='linen #eae3d0',linen_alas='kulit #6b2a1b',jerami='anyaman #8c7145',papirus='anyaman #a08552',sisik_merah='kulit #7a2d1d',sisik_merah2='kulit #6a2618',sisik_hijau='kulit #223f36',tepi_merah='kulit #742a1b',tepi_hijau='kulit #28483c',putih='linen #e8dfc8',perunggu_khopesh='perunggu #6f5430',kayu_hitam='kayu #241a15',rambut_kepala='polos #17120f',tepi_perisai='kulit #e0cfa6',muka=dict(jenis='ubin',peta='shield.jpg',kasar=.9))
Z.kain_lilit('rok','linen_halus',atas=-.585,hem=-1.045,kibar=.020,lipat=.010,nl=13,tebal=.0062,longgar=.0026)
Z.sandal('sandal','jerami','papirus',tebal=.0055,lebih=.0060,jenis='jepit',lebar=.0070)
Z.baju('zirah','linen_alas',hem=-.840,lengan=0.,tebal=.0070,jarak=.0016,longgar=.0015,kibar=.006,lipat=.001,leher=-.146,dekolte=.060,leher_lebar=.040,kerut=0,tepi='tepi_merah',tepi_w=.008,tepi_di=('leher','hem','lengan'),potong=lambda X,Y,Z_:np.where(Y>-.44,np.abs(X)-.172-.10*np.clip((-.375-Y)/.05,0,1),-1.))
RUSUK[0]=.0016; lh=lambda p:(p[:,1]<-.168-.30*np.clip(p[:,2],0,1)*(np.abs(p[:,0])<.075))&((np.abs(p[:,0])<.150)|(p[:,1]<-.392))
for b,sisa in(('sisik_hijau',(0,)),('sisik_merah',(1,)),('sisik_merah2',(2,))):
    for arah in(0,1): Z.badan_lempeng('zirah',b,-.830,-.158,w=.0158,h=.0560,step=.0300,jenis='sisik',teb=.0013,nt=4,na=5,kali=1.50,miring=.0011*(1-2*arah),cembung=.0004,bulat=.34,leher=lh,lengan_batas=.150,pilih=lambda k,sisa=sisa,arah=arah:k%3 in sisa and k%2==arah)
# empat jalur sisik kecil di atas bahu
KL=Z._licin(Z.B); RUSUK[0]=.0009
for i,x in enumerate((.078,.096,.114,.130)):
    z=np.linspace(-.075,.050,15); C=Z.bahu_atas(x+0*z,z); C=C[(C[:,1]>-.205)&(C[:,1]<-.05)]; b='sisik_hijau' if i==1 else 'sisik_merah'
    for sg in(1,-1): Z._keping(f'zirah__{b}',KL,C*[sg,1,1],np.repeat([[sg*1.,-.35,0]],len(C),0),np.full(len(C),.0135),.0260,(.0010,.0040),4,5,bulat=.34,teb=.0012,cembung=.0004,badan=True)
RUSUK[0]=0.; Z.tambah_medan(tuple(f'zirah__{b}' for b in('sisik_hijau','sisik_merah','sisik_merah2')))
Z.tali_sudut('ikatan','tepi_merah',[(180,-.190),(180,-.34),(180,-.50),(180,-.66),(180,-.822)],w=.030,teb=.0022,off=.0008)
for y in(-.235,-.395,-.560,-.720):
    Z.tali_sudut('ikatan','tepi_hijau',[(168,y+.004),(180,y),(192,y+.004)],w=.008,teb=.0022,off=.0028)
    for sg in(1,-1): Z.tali_sudut('ikatan','tali_kulit',[(180+sg*.5,y),(180+sg*3.5,y-.028),(180+sg*5,y-.072)],w=.0052,teb=.0020,off=.0036)
Z.pelindung_lengan('gelang','tepi_merah',x0=.020,x1=.235,penuh=True,teb=.0018,lebih=.0030,tepi=.0022,jns_tepi='tepi_hijau',tali=None)
for n in[n for n in list(Z.J) if n.startswith('gelang')]:      # hanya di lengan kiri
    m=Z.J[n]; v=np.asarray(m[0])[:,0]; f=np.asarray(m[2]); k=(v[f]>0).all(1); a,u=potong_(tuple(m),k); Z.J[n]=a; Z.W[n]=Z.W[n][u]
H=Helm(Z,AX=.0920,AF=.1015,AB=.1180,Yb=.040,Yt=.153,pang=2.2,profil=[(0,1.),(.2,1.0),(.42,.95),(.62,.82),(.80,.60),(.92,.35),(1,.03)],rim=lambda t:.020*np.exp(-(t/.9)**2),relief=lambda t,f:.0013*np.sin(t*34)*np.sin(f*44)*np.clip((1-f)*3,0,1))
H.kubah('rambut_kepala',teb=.0050,nu=121,nv=37,nm="rambut_atas",gulung=0,lapis='rambut_kepala'); rambut_sisi(H,'rambut_kepala',lambda t:.098+.026*np.clip(-np.cos(t),0,1),lambda t,v:.010*np.sin(v*np.pi*.75),t0=62.,alur=68,dalam=.0015,ikal=1.2,nv=29,nu=141,teb=.014)
# khopesh 59,7 cm: gagang, leher lurus, lalu bilah lengkung yang cembung ke arah sisi tajam
T=Kaku(); e=np.linspace(0,1,30); g=.060; leher=[(0,g+.010),(0,g+.160)]; xb=-.060*np.sin(np.pi*np.clip(e,0,1)**.92); yb=g+.160+.285*e; d=np.stack([np.gradient(xb),np.gradient(yb)],1); d/=np.linalg.norm(d,axis=1)[:,None]; nn=np.stack([-d[:,1],d[:,0]],1); w=np.interp(e,[0,.1,.8,.93,1],[.0130,.0155,.0150,.0190,.0170])
def pol(k): return [(.0105*k,g+.008),(.0105*k,g+.155)]+[(x-n[0]*q*k,y-n[1]*q*k) for x,y,n,q in zip(xb,yb,nn,w)]+[(.018*k,g+.475),(.004,g+.508+.003*k)]+[(x+n[0]*q*k,y+n[1]*q*k) for x,y,n,q in list(zip(xb,yb,nn,w))[::-1]]+[(-.0105*k,g+.152),(-.0105*k,g+.008)]
keping(T,'khopesh__perunggu_khopesh',pol(1.),-.0024,.0024,lambda q:q,.0016); keping(T,'khopesh__perunggu_khopesh',pol(.50),-.0044,.0044,lambda q:q,.0016)
T.loft('khopesh__kayu_hitam',[-.060,-.056,-.030,.0,.040,.060],[-.006,-.005,-.001,0,0,0],[.0205,.0200,.0140,.0125,.0130,.0135],[.0100,.0110,.0098,.0092,.0095,.0095],nj=18,pang=2.5); T.loft('khopesh__perunggu_khopesh',[.058,.060,.067,.069],0.,[.0180,.0220,.0220,.0170],[.0115,.0140,.0140,.0110],nj=18)
T.loft('khopesh__perunggu_khopesh',[-.068,-.066,-.058,-.056],-.006,[.0200,.0222,.0215,.0200],[.0100,.0118,.0115,.0100],nj=18)
# perisai kayu berlapis kulit antelop, 73,7 x 52 cm, atas membulat
rng=np.random.default_rng(4); im=kanvas(700,992,(150,98,54)); d_=ImageDraw.Draw(im); W_,H_=im.size
for _ in range(52000): x,y=rng.uniform(0,W_),rng.uniform(0,H_); c=int(rng.normal(0,15)); q=abs(x/W_-.5)*2; b_=np.array([152,98,54])*(1-.18*(1-q)**2)+np.array([46,42,34])*max(0,q-.62)*1.6+c; d_.line([x,y,x+rng.normal(0,3),y+rng.uniform(10,24)],fill=tuple(int(np.clip(v,0,255)) for v in b_),width=2)
simpan_cat(im,AS(Z)+'shield.jpg',aus=.25,seed=3)
S=Kaku(); SF=bentuk_garis(lambda y:np.where(np.asarray(y)<.118,.252+.008*np.clip((np.asarray(y)+.3685)/.48,0,1),.260*np.sqrt(np.clip(1-(np.clip(np.asarray(y)-.118,0,1)/.2505)**2,0,1))),-.3685,.3685,cekung=.022); dl,bl=perisai_kulit(S,SF,TK=.009,rt=.0070,paku_pegang=False)
Z.ikut=dict(ikatan='zirah')
Z.selesai(['rok','sandal','zirah','gelang','helm','khopesh','perisai'],'helm',kanan=dict(K=T,grup='khopesh',nama='khopesh',r=.0125,titik=(-.37,-.55,.24),poros=(-.12,1,.55)),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=[0,0,-.050],r=.0098))
