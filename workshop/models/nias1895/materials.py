# bahan paket Nias. Foto rujukannya hitam putih, jadi semua warna kain perkiraan
_k=lambda w,ks=.93,u=.045,t='weave',ku=.5,**o:dict(jenis='anyam',tekstur=t,ubin=u,kuat=ku,warna=w,kasar=ks,dua=True)|o
_p=lambda w,l,k,**o:dict(jenis='polos',warna=w,logam=l,kasar=k)|o
_u=lambda peta,**o:dict(jenis='ubin',peta=peta)|o
B=dict(kain_cawat=_u('loincloth.jpg',kasar=.95,dua=True),kain_baju=_k('#25232a',.94,.030),kelim=_k('#7a2a22',.92,.014),manset=_u('cuff.jpg',kasar=.92,dua=True),
 timah=_u('tin.jpg',normal='tin_n.jpg',kuat=.9,logam=.9,kasar=.40,dua=True),kulit_rompi=_k('#3a281c',.80,.10,'steel',.5),rusuk=_p('#4a4742',.75,.5),tepi=_p('#1d1916',.1,.7),gerigi=_p('#2a2622',.4,.55))
B|=dict(besi_helm=_k('#4b4640',.55,.12,'steel',.5,logam=.85),timah_helm=_k('#cfccc0',.36,.12,'steel',.3,logam=.9),rotan=_k('#a5793f',.8,.012,ku=1.),batang=_p('#5a4632',.2,.6),tanduk=_p('#cdbf9f',0,.45),tangkai=_p('#3a2a22',0,.7),benang_pucat=_p('#d8c9a0',0,.8),rumbai=_p('#231d1c',0,.85),tali_kumis=_p('#3c2a1e',0,.8),tempurung=_p('#2b1b14',0,.32),alur=_p('#120b08',0,.6),kuningan=_p('#c29a4e',1,.34))
B|=dict(kuningan_tua=_k('#8d6b35',.48,.12,'steel',.4,logam=.9),kain_pinggang=_k('#1f1a1c',.95,.03),kain_ujung=_u('panel.jpg',kasar=.95,dua=True),rumbai_cawat=_p('#3a1c18',0,.9),sarung_kayu=_p('#3b2417',0,.5),kayu_hulu=_p('#2c1a12',0,.42),anyaman=_k('#6d4f2c',.85,.010,ku=1.2),taring=_p('#e2d6b8',0,.35),kima=_p('#ddd6c6',0,.42),kayu_tombak=_p('#33211a',0,.55),besi_tombak=_k('#74757a',.42,.12,'steel',.4,logam=1),kayu_baluse=_k('#54402d',.80,.20,'steel',.55))
