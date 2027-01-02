# Orang Etruska dari makam kereta Monteleone di Vulci (Osteria): helm Negau berjambul, korset linen, perisai perunggu, dua lembing cadangan
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/roman/kit.py').read(),'roman/kit.py','exec'))
Z=Zirah('etruria'); K=Z.K
Z.bahan('besi','besi_tempa','besi_gelap','besi_terang','perunggu','perunggu_terang','linen','linen_cawat','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','kayu_gagang','kayu','kayu_perisai','tali_pegangan','tepi_perisai','kulit','tepi_sepatu','kuningan','tulang_gagang','gelap','linen_putih','kulit_perisai',wol_tunik='wol_halus #a5402f',tepi_krem='pita #e0d3ac',garis_merah='pita #7c2620',bulu_merah='polos #97281f',muka='perunggu_terang #b78a45')
Z.BH['bulu_merah']=dict(BAHAN['bulu_kuda'],warna='#7e2420')
Z.sandal(naik=.045,silang=3)
Z.tunika(hem=-.930,lengan=.16,tepi='tepi_krem',tepi_w=.014,tepi_di=('hem','lengan'))
betis_hoplit(Z,y0=-1.060,y1=-1.495)
linotoraks(Z,tepi='garis_merah',panjang=.160,n=20,lapis=2,kembang=.008,tepi_ptera='garis_merah'); [Z.pita_badan('zirah','garis_merah',y,y+.007,off=.0006,teb=.0010) for y in(-.470,-.448)]
KP=Kaku(); g=sarung_xiphos(KP,LB=.55,gagang='tulang_gagang'); Z.telamon(KP,g)
b='perunggu_terang'; pr=[(0,1),(.03,.985),(.09,.962),(.155,.962),(.178,1.012),(.30,1.0),(.46,.925),(.64,.765),(.80,.545),(.92,.300),(1,.03)]
H=Helm(Z,AX=.1080,AF=.1210,AB=.1230,Yb=.034,Yt=.212,pang=2.05,profil=pr,relief=lambda t,f:.0095*np.exp(-np.abs(np.abs(np.sin(t))*np.interp(f,*zip(*pr))/.17)**1.5)*ss((f-.17)/.05)*ss((1.02-f)/.14)); H.kubah(b,gulung=.0016,nu=181,nv=49)
H.pinggiran(b,lebar=lambda t:.0125+0*t,turun=lambda t,v:.30*v,nm='pinggiran',gulung=.0026,nv=5)
a=np.linspace(-np.pi,np.pi,241)[:-1]; q=H.tahap('hias',17,(0,.02,.12)); H.baris_bintil(b,.030,jarak=.0098,r=.0022,nm='hias'); H.baris_bintil(b,.142,jarak=.0098,r=.0022,nm='hias'); [H.garis_kubah(b,a,0*a+f,.0009,tutup=True,nm='hias') for f in(.048,.124)]
for i in range(28): t=2*np.pi*(i+.5)/28; e=np.linspace(0,1,18); an=e*3.4*np.pi; rr=.0072*(1-e*.85); K.pipa(f'{q}__{b}',H(t+rr*np.sin(an)/.115+.0095*(1-e)**4/.115,.086+rr*np.cos(an)/H.LP,.0016),.0010,ns=4)
H.jambul_sikat('bulu_merah',tinggi=.095,lebar=.011,f0=.22,ekor=.13,alas='perunggu',dudukan=.014,n=720,r=.0023)
for t0 in(0.,np.pi):      # kepala singa kecil di dahi dan tengkuk, di atas undakan
    p=H(t0,.205,.001); f=np.array([0,0,1. if t0==0 else -1.]); qj='kabuto_jambul__perunggu'; K.bola(qj,p+f*.008,.0095,(1,1,1.05),2); K.pipa(qj,np.array([p+f*.010+[0,-.001,0],p+f*.021+[0,-.004,0]]),np.array([.0066,.0046]),ns=9); [K.bola(qj,p+f*.006+[s_*.0085,.0085,0],.0032,(1,1,.7),1) for s_ in(1,-1)]
T=Kaku(); b_=dory(T,L_atas=1.02,bawah=-1.08,mata=.26,r=.0122)
S=Kaku(); dl,bl,HZ=aspis(S,R=.45,bibir=.050,bibir_b='perunggu_terang')
q=Kaku(); Ld=[((-.011,0),.02),((.011,-.004),-.03)]
for (x,z),dy in Ld:
    k=Kaku(); tombak_lengkap(k,-.78+dy,.70+dy,.17,.0085,'lembing',besi='besi',kayu='kayu_tombak'); Rl=sumbu([0,0,1.],0.); [S.tambah(n_.replace('tombak__','lembing__'),putar(m,Rl,np.array([HZ[0]+x,0,HZ[2]-.018+z]))) for n_,m in k.hasil().items()]
Z.selesai(['tunik','sepatu','betis','zirah','pedang','helm','tombak','lembing','perisai'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0125,titik=(-.40,-.52,.225),lantai=b_),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=HZ,r=.0082,hadap=65))
