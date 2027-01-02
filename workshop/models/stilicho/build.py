# Stilicho menurut diptikon gading Monza: tunik dan mantel bermotif, bros busur silang emas, pedang, tombak, perisai berpotret
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/roman/kit.py').read(),'roman/kit.py','exec'))
Z=Zirah('stilicho'); K=Z.K
Z.bahan('besi','besi_tempa','besi_gelap','besi_terang','perunggu','perunggu_terang','linen','linen_cawat','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','kayu_gagang','kayu','kayu_perisai','tali_pegangan','tepi_perisai','kulit','tepi_sepatu','kuningan','tulang_gagang','gelap','emas_sepuh','rambut_kepala',kain_pola=dict(jenis='ubin',peta='tunic.jpg',kasar=.9),mantel_pola=dict(jenis='ubin',peta='cloak.jpg',kasar=.92),wol_celana='wol #4f3a2c',kulit_sepatu='kulit #6e3a28',tenun='wol_halus #5d2340',muka='kulit #7c2b26',sisik_cat='polos #c79b4a')
ubin_kain(Z,'tunic.jpg','#ddd0b0','#7c2c3c','spiral'); ubin_kain(Z,'cloak.jpg','#43223a','#cdbb92','roset')
Z.celana('celana','wol_celana',gombrong=.0)
Z.sepatu_tali('sepatu','kulit_sepatu',tinggi=.115)
Z.tunika('tunik','kain_pola',hem=-1.120,lengan=.50,lengan_prof=[(0,.005),(.20,.008),(.38,.006),(.50,.003)],tepi='tenun',tepi_w=.030,tepi_di=('hem','lengan')); Z.motif_kain('tunik__kain_pola',skala=.15,halus=25)
Z.sabuk('sabuk','kulit_sabuk',y=-.585,w=.0200,logam='emas_sepuh',ujung=0); [permata(K,'sabuk__emas_sepuh','sabuk__emas_sepuh',Z.Sb(2*np.pi*i/26+.12,0.,.0036),Z.luar(Z.Sb(2*np.pi*i/26+.12,0.,0.)),r=.0110,h=.0030) for i in range(26)]
KP=Kaku(); LB=.75; g=sarung_pedang(KP,LB,[(0,.0270),(.5,.0265),(.93,.0240),(1,.0200)],kulit='kulit_sarung',logam='emas_sepuh',gelang=(.10,.24),ujung=.060,nm='pedang',pang=3.); KP.pipa('pedang__tulang_gagang',np.array([[0,y,0] for y in np.linspace(.008,-.085,15)]),.0125+.0010*np.cos(np.arange(15)*np.pi),ns=14); bonggol(KP,'pedang__emas_sepuh',-.082,'bola',r=.0190); Z.gantung(KP,g,sisi=1,pit=(74,82),yaw=(-8,0),zz=(.0,.04,.08))
Z.jubah_mulus('jubah','mantel_pola',y1=-1.545,geser=-70,lebar=64,ruang=.024,lipat=.020,bros=None,nl=9); Z.motif_kain('jubah__mantel_pola',skala=.20,halus=60)
bros_bahu(Z,'jubah__mantel_pola','jubah__emas_sepuh',sk=1.30)
Z.rambut(janggut=True,nm='rambut',tebal=.0075)
T=Kaku(); b=hasta(T,L=1.85,mata=.17)
S=Kaku(); SP=scutum(.50,.80,.045,'lonjong',p=2.2); qp=perisai_siap(S,SP,muka='muka',dalam='kayu_perisai',tepi='perunggu_terang'); F=titik_muka(SP); dl=lambda x,y,m=.016:(np.abs(x)/(.25-m))**2.2+(np.abs(y)/(.40-m))**2.2<1
for j in range(36):
    for i in range(-10,11):
        x,y=(i+.5*(j%2))*.0270,.400-.0225*j
        if dl(x,y) and np.hypot(x,y)>.082 and not(abs(x)<.090 and .100<y<.235): a=np.linspace(np.pi,2*np.pi,7); S.pipa('perisai__sisik_cat',F(x+.0130*np.cos(a),y+.0160*np.sin(a),.0006),.0014,ns=4); S.pipa('perisai__sisik_cat',F(np.array([x,x]),np.array([y+.002,y-.010]),.0006),.0009,ns=4)
umbo(S,SP,'perunggu_terang',r=.050,h=.052,flens=.022,puncak=.020)
q=.5; S.pipa('perisai__emas_sepuh',F(np.array([-.078,.078,.078,-.078]),np.array([.108,.108,.226,.226]),.002),.0042,True,ns=6); KV=Kanvas(.150,.112,px=3000)
for sg in(1,-1): KV.poli([(sg*.036-.030,-.054),(sg*.036+.030,-.054),(sg*.036+.024,-.016),(sg*.036,-.004),(sg*.036-.024,-.016)],150); KV.garis([(sg*.036,-.010),(sg*.036,.004)],.014,160); KV.bulat((sg*.036,.018),.0150,190,.0190); KV.bulat((sg*.036,.030),.0165,215,.0095); KV.bulat((sg*.036+.016,-.020),.005,210)
relief_warna(S,'perisai',lambda x,y,o=0.:F(x,y,o),KV,'emas_sepuh',tinggi=.0060,n=(100,76),geser=(0,.167))
Z.ikut=dict(rambut='tunik',janggut='tunik')
Z.selesai(['celana','sepatu','tunik','sabuk','pedang','jubah','tombak','perisai'],'jubah',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0125,titik=(-.40,-.46,.215),lantai=b),perisai=qp)
