# Legiuner perang Dacia menurut metope Adamclisi: zirah sisik berumbai, pelindung lengan kanan, helm berpalang, scutum bersiku L
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/roman/kit.py').read(),'roman/kit.py','exec'))
Z=Zirah('adamklissi'); K=Z.K
Z.bahan('besi','besi_tempa','besi_gelap','besi_terang','perunggu','perunggu_terang','linen','linen_cawat','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','kayu_gagang','kayu','kayu_perisai','tali_pegangan','tepi_perisai','kulit','tepi_sepatu','kuningan','tulang_gagang','gelap',alas_sisik='logam_kusam #74787b',sisik='logam_kusam #8b8f92',sisik_kuning='logam_kusam #ae8c4c',wol_tunik='wol_halus #9c3c2e',lidah='kulit #bfa47a',muka=dict(jenis='ubin',peta='shield.jpg',kasar=.55))
Z.caligae(naik=.070,silang=5)
Z.tunika(hem=-1.045,lengan=.22)
Z.pelindung_kaki('betis','besi_terang',y0=-1.090,y1=-1.545,sudut=112,lebih=.0050,relief=lambda a,x:.0050*np.exp(-(a/.07)**2)*ss((x-.03)/.05)+.004*np.exp(-(x/.018)**2),tepi=.0022,tali='tali_kulit',n_tali=2)
Z.squamata('zirah','sisik',y0=-.850,w=.0270,h=.044,lengan=.110,tepi='tali_kulit')
Z.pteruges('zirah','lidah',y0=-.840,panjang=.090,n=22,lapis=1,bulat=.35,kembang=.010); Z.pteruges('zirah','lidah',y0=-.905,panjang=.095,n=22,lapis=1,bulat=.35,kembang=.016)
Z.pteruges_bahu('zirah','lidah',s0=.100,s1=.165,n=11,sudut=150)
Z.cingulum('sabuk','kulit_sabuk','perunggu',y=-.620,w=.0205,n=16,tali=0)
Z.manica_logam('lengan','besi_terang',s0=-.020,s1=None,n=27,sudut=132,teb=.0010,naik=.0085,kembang=.010)
H=helm_galea(Z,'besi_terang','perunggu',jenis='italia',leher=.096,turun=.060,alis=False,bos=False,silang='besi_tempa',jambul_duduk=None,Yt=.166,pipi=PIPI_LEBAR,panjang=.128,dahi=True,tepi='kuningan',miring=.42,rusuk=2)
H.pita_busur('besi',-78,78,.01,.135,teb=.0016,nm='dahi',urut=20); H.puncak('besi_tempa',profil=((0,.0130),(.003,.0135),(.008,.0100),(.014,.0085),(.020,.0050),(.024,.0006)))
KP=Kaku(); LB=.50; g=sarung_pedang(KP,LB,[(0,.0270),(.75,.0265),(.90,.0190),(1,.0030)],YB=.0,kulit='kulit_sarung',logam='kuningan',gelang=(.07,.145),ujung=.060,nm='pedang2',gelang_h=.006); Z.telamon(KP,g,w=.0120,sisi=-1)
T=Kaku(); gladius_terhunus(T,jenis='pompeii',LB=.50)
c=Cat(.72,1.00,'#8a2a22'); w_='#d8b24a'; c.bingkai(.014,.020,'#b08a3c')
for sx in(1,-1):
    for sy in(1,-1): c.garis([(sx*(.36-.075),sy*(.50-.195)),(sx*(.36-.075),sy*(.50-.075)),(sx*(.36-.195),sy*(.50-.075))],w_,.020)
c.poli([(.130,-.028),(.130,.028),(.235,.028),(.235,-.028)],w_); [c.poli([(x,0),(x+s_*.026,.022),(x+s_*.026,-.022)],w_) for x,s_ in((.130,-1),(.235,1))]; c.poli([(.137,-.020),(.137,.020),(.228,.020),(.228,-.020)],'#8a2a22'); [c.garis([(.145+.012*i,-.010),(.145+.012*i,.010)],w_,.003) for i in range(7)]
c.simpan(AS(Z)+'shield.jpg')
S=Kaku(); SP=scutum(.50,1.00,.25,'persegi'); qp=perisai_siap(S,SP,muka='muka',dalam='kayu_perisai',tepi='kuningan'); umbo(S,SP,'besi_tempa',r=.064,h=.062)
Z.selesai(['sepatu','tunik','betis','zirah','sabuk','lengan','helm','pedang','perisai'],'helm',kanan=dict(K=T,grup='pedang',nama='pedang',r=.0135,titik=(-.37,-.60,.22)),perisai=qp)
