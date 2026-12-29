_k=lambda w,ks=.93,u=.045,t='weave',ku=.5:dict(jenis='anyam',tekstur=t,ubin=u,kuat=ku,warna=w,kasar=ks,dua=True)
_p=lambda w,l,k,**o:dict(jenis='polos',warna=w,logam=l,kasar=k)|o
_u=lambda n:dict(jenis='ubin',peta=n+'.jpg',normal=n+'_n.jpg',orm=n+'_r.jpg',kuat=1.0,logam=0,kasar=1,dua=True)
B=dict(kain_baju=_k('#4d5a63'),kain_kerah=_k('#d9cfb8'),kain_hakama=_k('#5f5647',.95,.06),kain_gading=_k('#e2d8c2',.95,.05),kain_kyahan=_k('#23283a',.95,.04),kain_nila=_k('#1c2747',.92,.04),kain_tabi=_k('#9c917c',.95,.05,'cloth',.4),jerami=_k('#c9a862',.95,.028,ku=1.2),
 kain_kesemek=_k('#744529',.93,.035,ku=.6),rami_biru=_k('#1f2b4d',.94,.035,ku=.6),kulit_nila=_k('#22315c',.7,.06,'cloth',.3),kulit_hitam=_k('#262220',.72,.05,'cloth',.5),tepi_kulit_hitam=_p('#1f1b19',0,.6),
 rantai=dict(jenis='anyam',tekstur='mail',ubin=.030,kuat=1.35,warna='#4b4a4d',logam=.85,kasar=.45,dua=True),
 lak=_p('#14110f',.0,.24,dua=True),lakkecil=_p('#16120f',.0,.27,dua=True),lakkrisan=_p('#14110f',.0,.24,dua=True),tepi_lak=_p('#1b1917',.1,.28),lak_tanduk=_p('#1a1613',.0,.34),lak_singa=_p('#1c1714',.0,.36),
 besi_gelap=_p('#4a3a33',.9,.45),besi_karat=_p('#5a3a2a',.75,.52,dua=True),emas=_p('#d9ab52',1,.32),kuningan=_p('#a8854a',1,.42),emas_daun=dict(jenis='anyam',tekstur='steel',ubin=.10,kuat=.10,warna='#dcae4c',logam=1,kasar=.36),
 tali_hitam=_k('#1b1a1f',.88,.012,ku=.9),tali_putih=_k('#ddd5c2',.88,.012,ku=.9),rumbai_merah=_k('#a02a1c',.85,.010,ku=1.),kain_putih=_k('#e4ddcb',.95,.05,ku=.45),lak_sane=_u('sane'),lak_kebiki=_u('kebiki'),
 lak_raden=dict(jenis='ubin',peta='raden.jpg',logam=0,kasar=.24),baja=_p('#c9cdd4',1,.17),baja_gelap=_p('#6f7278',1,.34),pari=_p('#e6e0d0',0,.7))
B['kabuto_dalam__rami_biru']=_k('#7fa3ad',.95,.04,ku=.6); B['menpo__tepi_lak']=_p('#171412',.1,.3)
