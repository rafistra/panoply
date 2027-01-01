# Emir Abdelkader sekitar 1840 menurut potret Godefroid (Musée de l'Armée) serta saksi mata Roches, De France, dan Scott
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/africa/kit.py').read(),'africa/kit.py','exec'))
Z=Zirah('abdelkader'); K=Z.K
Z.bahan('sol','besi','kuningan','perak',gamis='linen #f0eadb',gandoura='wol_halus #e6ddc8',haik='wol_halus #ece4d1',tali_unta='katun #d2c4a2',burnus_putih='wol_halus #e4dac3',burnus_gelap='wol #33241b',pinggir_krem='pita #c9b88f',selop='kulit #b98f3c',rambut_kepala='polos #1d1611',kayu_popor='kayu #3c2317',besi_gelap='besi_gelap #55565a',batu_api='polos #55504a',koral='polos #b8442c')
Z.baju('gamis','gamis',hem=-1.250,lengan=ALL-.010,longgar=.003,lengan_prof=[(0,.005),(.25,.008),(ALL,.0055)],kibar=.030,lipat=.008,leher=-.118)
Z.baju('gandoura','gandoura',hem=-1.495,lengan=.420,tebal=.0062,longgar=.006,lengan_prof=[(0,.010),(.20,.020),(.420,.042)],kibar=.050,lipat=.012,nl=9,leher=-.124,dekolte=.070)
Z.sepatu('selop','selop',tinggi=.022,lancip=.006,naik=.002)
Z.rambut(janggut=True)
Z.tudung('haik','haik',tebal=.0062,rb=.172,muka=((0,-.046),(.074,.112)),n=17000,lipat=.006)
H=Helm(Z,AX=.1030,AF=.1180,AB=.1240,Yb=.032,Yt=.190,pang=2.15,profil=[(0,1),(.16,1.02),(.36,1.0),(.58,.90),(.78,.68),(.91,.42),(1,.04)],rim=lambda t:.026*np.cos(t)-.006,relief=lambda t,f:.0016*np.sin(t*13+f*9)*np.sin(f*11+t*3)+.0012*np.sin(t*29+f*7)*np.clip(1-f,0,1)); H.kubah('haik',teb=.0040,nu=145,nv=49,nm='kain',gulung=.0026,lapis='haik')
q=H.tahap('tali_unta',12,(0,.14,.02)); t=np.linspace(0,2*np.pi,181)[:-1]
for i in range(5):
    f0=.185+.060*i; p=H(t,f0+.012*np.sin(t*2+i),.0040); K.pipa(f'{q}__tali_unta',p,.0044*(1+.10*np.sin(t*90)),True,ns=7)
Z.jubah('burnus_putih','burnus_putih',y1=-1.500,y0=-.140,lebar=112.,depan=176.,tebal=.0040,ruang=.010,lipat=.012,nl=10,kembang=.03,batas=.300)
Z.jubah('burnus_gelap','burnus_gelap',y1=-1.460,y0=-.134,naik=.012,tepi_teb=.0030,lebar=88.,depan=162.,tebal=.0052,ruang=.030,lipat=.012,nl=9,kembang=.07,batas=.345); fj=Z.FJ; e=np.linspace(0,1,90)
K.pipa('burnus_gelap__pinggir_krem',np.concatenate([fj(0*e-1,e),fj(np.linspace(-1,1,140)[1:-1],1.),fj(0*e+1,e[::-1])]),.0062,ns=8)      # pinggir krem digulung di sepanjang tepi
Z.tudung_turun('burnus_gelap','burnus_gelap',y0=-.150,panjang=.300,lebar=.135,gembung=.034,rumbai='burnus_gelap')
T=Kaku(); senapan(T,'senapan',yb=-1.100,yt=.560,jenis='arab',gelang=8,logam='perak',popor_hias='kuningan'); rg=np.random.default_rng(3)
for sg in(1,-1):
    for i in range(34): y=-1.100+.22*rg.uniform(.08,1)**1.2; c=np.interp(y,[-1.1,-.98,-.86],[.040,.022,.006]); w=np.interp(y,[-1.1,-.98,-.86],[.050,.034,.016]); x=c+w*rg.uniform(-.8,.8); paku(T,f'senapan__{"koral" if i%3 else "perak"}',np.array([[x,y,sg*.0126]]),[[0,0,sg*1.]],rg.uniform(.0022,.0036),.0016)
Z.ikut=dict(janggut='helm',rambut='helm',haik='helm')
Z.selesai(['gamis','gandoura','selop','helm','burnus_putih','burnus_gelap','senapan'],'burnus_gelap',kanan=dict(K=T,grup='senapan',nama='senapan',r=.0160,titik=(-.43,-.54,.235),lantai=-1.114))
