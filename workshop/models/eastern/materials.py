# Daftar bahan bersama 39 paket Eropa Timur. Z.bahan('rantai','baja',wol_tunik='wol #7a2e25') memilih dan mewarnai; hasilnya masuk ke kunci "bahan" di armour.json.
def _w(warna,ubin=.05,kuat=.7,kasar=.95,tekstur='weave',**k): return dict(jenis='anyam',tekstur=tekstur,ubin=ubin,kuat=kuat,warna=warna,kasar=kasar,dua=True,**k)
def _m(warna,kasar=.36,ubin=.14,kuat=.30): return dict(jenis='anyam',tekstur='steel',ubin=ubin,kuat=kuat,warna=warna,logam=1,kasar=kasar,dua=True)
def _p(warna,logam=0,kasar=.6): return dict(jenis='polos',warna=warna,logam=logam,kasar=kasar)
POLA=dict(wol=lambda c:_w(c),wol_halus=lambda c:_w(c,.032,.5,.93),linen=lambda c:_w(c,.040,.45),sutra=lambda c:_w(c,.022,.35,.55),beludru=lambda c:_w(c,.014,.35,.98),pita=lambda c:_w(c,.018,.9,.85),kulit=lambda c:_w(c,.10,.5,.66,'steel'),kapitan=lambda c:_w(c,.115,1.1,.93,'gambeson'),bulu=lambda c:_w(c,.10,1.2,1.,'fur'),rantai=lambda c:dict(jenis='anyam',tekstur='mail',ubin=.034,kuat=1.3,logam=.9,kasar=.44,warna=c,dua=True),logam=lambda c:_m(c),logam_kilap=lambda c:_m(c,.24,.14,.2),logam_kusam=lambda c:_m(c,.50,.15,.6),kayu=lambda c:_p(c,0,.6),polos=lambda c:_p(c),emas=lambda c:_p(c,1,.28),rambut=lambda c:_p(c,0,.9))
BAHAN=dict(
 rantai=POLA['rantai']('#8f9298'),rantai_gelap=POLA['rantai']('#72757b'),rantai_kuning=POLA['rantai']('#a98548'),
 baja=_m('#c3c6cb',.27,.14,.2),besi=_m('#85878c',.42,.14,.35),besi_gelap=_m('#5f6064',.50,.14,.35),besi_tempa=_m('#7c8087',.50,.16,.7),baja_biru=_m('#3c4f74',.30,.11,.3),
 perunggu=_m('#b08646',.34,.16,.3),perunggu_terang=_m('#c79a55',.27,.16,.2),kuningan=_p('#b8934a',1,.33),emas=_p('#d0a545',1,.25),perak=_p('#cfccc4',1,.30),tembaga=_m('#a9673f',.38,.16,.3),
 linen=POLA['linen']('#d3c6a8'),linen_putih=POLA['linen']('#e6dec9'),kapitan=POLA['kapitan']('#bda987'),
 kulit_sabuk=POLA['kulit']('#4b2c1a'),tali_kulit=POLA['kulit']('#5f3a22'),kulit_sarung=POLA['kulit']('#3b2417'),kulit_sepatu=POLA['kulit']('#50331f'),tepi_sepatu=POLA['kulit']('#3a2416'),kulit=POLA['kulit']('#6a4428'),kulit_hitam=POLA['kulit']('#242022'),kulit_muda=POLA['kulit']('#9a7448'),sol=_p('#2c1c12',0,.88),
 kayu=_p('#7a5a38',0,.62),kayu_gelap=_p('#4a2f1e',0,.55),kayu_tombak=_p('#8a6a44',0,.6),papan=_w('#8a6b47',.16,.5,.8,'steel'),gagang=_w('#4a2d1c',.04,.6,.72,'steel'),gading=_p('#ddd0b2',0,.45),tanduk=_p('#5b4226',0,.42),urat=_p('#b99b6a',0,.7),tali_busur=_p('#d8c8a4',0,.8),
 kayu_panah=_p('#a5824f',0,.6),bulu_panah=_w('#d9d4c6',.10,.3,.95,'steel'),bulu=POLA['bulu']('#5a4230'),bulu_kuda=_p('#241c18',0,.9),rambut_kepala=_p('#3a2a1e',0,.62),
 tepi_perisai=POLA['kulit']('#6b4629'),tali_pegangan=POLA['pita']('#4c321e'))
def _bahan(s,*nama,**beri):
    """nama dari BAHAN; beri: nama='pola #warna' atau kamus lengkap (misalnya bahan bertekstur)"""
    s.BH=getattr(s,'BH',{})
    for n in nama: s.BH[n]=dict(BAHAN[n])
    for n,v in beri.items():
        if isinstance(v,str): a,c=v.split(); s.BH[n]=POLA[a](c) if a in POLA else dict(BAHAN[a],warna=c)
        else: s.BH[n]=v
    return s
Zirah.bahan=_bahan
