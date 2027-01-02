# bahan paket Jawa. Warna mengikuti gambar berwarna di buku Raffles (1817); jenis kainnya perkiraan
_k=lambda w,ks=.93,u=.045,t='weave',ku=.5,**o:dict(jenis='anyam',tekstur=t,ubin=u,kuat=ku,warna=w,kasar=ks,dua=True)|o
_p=lambda w,l,k,**o:dict(jenis='polos',warna=w,logam=l,kasar=k)|o
_u=lambda peta,**o:dict(jenis='ubin',peta=peta)|o
B=dict(rambut=_p('#15100e',0,.55),lurik=_u('stripes.jpg',kasar=.9,dua=True),kain_putih=_k('#d9d4c4',.93,.022,ku=.4),kancing_kecil=_p('#c9c2ae',0,.5),tepi_jaket=_k('#1c1f2c',.88,.014,ku=.5),emas=_p('#cf9f3e',1,.34),gelung=_p('#c99a3c',0,.6),
 batik=_u('batik.jpg',kasar=.92,dua=True),sabuk=_u('belt.jpg',kasar=.7,dua=True),kayu_warangka=_k('#8a4a22',.42,.07,'steel',.4),kayu_hulu=_p('#3a1810',0,.32),kayu_gandar=_k('#4d2415',.45,.07,'steel',.4),sarung_pedang=_k('#2a1b16',.5,.10,'steel',.4),hulu_hitam=_p('#17120f',0,.35),tepi_pucat=_p('#b59a6b',0,.5),
 kain_kepala=_u('headcloth.jpg',kasar=.92,dua=True),simpul=_k('#a59a90',.92,.016,ku=.6),beludru=_k('#14131a',1.,.020,ku=.5),tepi_emas=_p('#d0a23c',1,.38),
 kayu_tombak=_p('#4d3020',0,.45),lilit_kuning=_k('#c08f36',.6,.012,ku=.9),besi_tombak=_k('#6a6a6f',.40,.12,'steel',.4,logam=1))
