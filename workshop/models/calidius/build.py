# Centurion Titus Calidius Severus menurut nisannya di Wina (KHM III 365): baju sisik berumbai, pelindung kaki berwajah, helm berjambul melintang, tongkat anggur
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/roman/kit.py').read(),'roman/kit.py','exec'))
Z=Zirah('calidius'); K=Z.K
Z.bahan('besi_terang','besi','besi_gelap','kuningan','perunggu','perunggu_terang','linen','kulit_sabuk','tali_kulit','tepi_sepatu','sol','kulit_sarung','kayu_gagang','tulang_gagang','kayu_anggur','alas_sisik',sisik='logam_kusam #a68a58',wol_tunik='wol_halus #ddd3bb',kulit_bot='kulit #5a3a24',ptera='linen #b9a27c',wol_jubah='wol #7a3a2c',jambul_merah='polos #8e2b22')
Z.sepatu('bot','kulit_bot',tinggi=.120,tepi='tepi_sepatu')
for sg in(1,-1):
    T_,L_=Z.tungkai(-1.465,-1.565,.0012)
    for i in range(5): x=.010+i*.017; a=np.linspace(-.42,.42,9); K.pipa('bot__tali_kulit',T_(a,x+.016*a*(1 if i%2 else -1))*[sg,1,1],.0017,ns=5)
Z.tunika(hem=-1.03,lengan=.17)
Z.squamata('zirah','sisik',y0=-.800,w=.0200,h=.033,lengan=.055,tepi='tali_kulit')
Z.pteruges('zirah','ptera',y0=-.795,panjang=.100,n=26,lapis=1,tepi='tali_kulit')
def muka_lutut(a,x):      # wajah berjanggut timbul di lutut, rusuk rendah di bawahnya
    u=a*.062; v=.052-x; return muka_topeng(u*1.55,v*1.55-.018,1.05,cambang=True,kumis=True)*ss((.108-x)/.012)+.0030*np.exp(-((x-.052)**2/.050**2+u**2/.046**2-1)**2/.05)+.0035*np.exp(-(u/.006)**2)*ss((x-.120)/.02)
Z.pelindung_kaki('betis','perunggu_terang',y0=-1.065,y1=-1.475,sudut=108,lebih=.006,relief=muka_lutut,tepi=.0024,tali='tali_kulit',n_tali=2,nu=39,nv=67)
Z.cingulum('sabuk',logam='perunggu_terang',n=16,y=-.600,w=.020)
KD=Kaku(); pugio(KD,'belati'); Z.pasang_pugio(KD,t=-62)
KP=Kaku(); g=gladius(KP,'pompeii','pedang'); Z.telamon(KP,g,w=.0095)
Z.sagum('jubah',y1=-1.10,geser=-72,lebar=48,ruang=.018,bros=None,lipat=.018)
H=helm_galea(Z,'besi_terang','kuningan',leher=.050,alis=False,bos=False,jambul_duduk=None,pipi=PIPI_LEBAR,panjang=.128)
H.jambul_melintang('jambul_merah',tinggi=.060,f0=.20,tiang=.026,lebar=.011,n=900)
Z.gabung_tahap(telinga='tengkuk')
T=Kaku(); vitis(T,'tongkat')
Z.selesai(['tunik','bot','betis','zirah','sabuk','belati','pedang','jubah','helm','tongkat'],'helm',kanan=dict(K=T,grup='tongkat',nama='tongkat',r=.0100,titik=(-.36,-.62,.20)))
