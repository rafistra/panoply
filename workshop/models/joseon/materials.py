_k=lambda w,ks=.93,u=.045,t='weave',ku=.5,**o:dict(jenis='anyam',tekstur=t,ubin=u,kuat=ku,warna=w,kasar=ks,dua=True)|o
_p=lambda w,l,k,**o:dict(jenis='polos',warna=w,logam=l,kasar=k)|o
B=dict(kain_biru=_k('#5a6268',.92,.045,ku=.42),kain_putih=_k('#cfc8b6',.94,.045,ku=.42),kain_pita=_k('#8a8f92',.93,.03,ku=.5),tali_kain=_k('#b9b09a',.92,.02,ku=.6),
 kulit_bot=_k('#201c1b',.62,.12,'cloth',.28),lis_bot=_k('#3a2c24',.75,.06,'cloth',.3),sol=_p('#bdb29a',0,.9),
 pelat=_p('#232122',.25,.40,warnaTitik=True),kulit_dalam=_k('#33241a',.88,.10,'cloth',.25),tepi_kulit=_k('#4a3222',.8,.08,'cloth',.28),tali_rusa=_k('#765638',.9,.02,'cloth',.3),
 besi_lak=_p('#232224',.45,.36),paku=_p('#5e5a55',.8,.42),kuningan=_p('#a8864a',1,.36),kapas=_k('#b8a98a',.95,.05),tali_dagu=_k('#3a2a22',.9,.02,ku=.6),rumbai=_k('#6e211c',.9,.012,ku=.8),
 sabuk_anyam=_k('#5e3c32',.9,.018,ku=.9),lak_hitam=_p('#1d1a1a',0,.34),tali_hijau=_k('#4d5a48',.9,.015,ku=.7),
 tanduk=_p('#3a2f26',0,.38),kulit_kayu=_k('#a07a4c',.8,.05,'cloth',.3),senar=_k('#cbb98f',.8,.01,ku=.6),kulit_hitam=_k('#231d1a',.6,.09,'cloth',.3),bambu=_p('#b48e55',0,.55),bulu=_k('#8d8377',.95,.02,ku=.5),cincin=_p('#c9b88f',0,.35))
