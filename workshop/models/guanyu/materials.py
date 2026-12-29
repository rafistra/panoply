_k=lambda w,ks=.93,u=.045,t='weave',ku=.5,**o:dict(jenis='anyam',tekstur=t,ubin=u,kuat=ku,warna=w,kasar=ks,dua=True)|o
_p=lambda w,l,k,**o:dict(jenis='polos',warna=w,logam=l,kasar=k)|o
_u=lambda n:dict(jenis='ubin',peta=n+'.jpg',normal=n+'_n.jpg',orm=n+'_r.jpg',kuat=1.0,logam=1,kasar=1,dua=True)
B=dict(kain_jubah=_k('#57271d',.92,.05,ku=.45),kain_kerah=_k('#2b2524',.9,.045,ku=.45),kain_celana=_k('#a5967a',.95,.05),kain_pembebat=_k('#5a4d3e',.95,.035,ku=.7),tali_kain=_k('#3a2f28',.92,.02,ku=.7),kulit_sepatu=_k('#2a211d',.75,.06,'cloth',.35),tepi_sepatu=_k('#6b5a46',.85,.03),sol=_p('#8d7a5c',0,.95),
 sisik=_u('scale'),lajur=_u('lame'),kulit_dalam=_k('#3b2618',.85,.10,'cloth',.25),tepi_kulit=_k('#4a2b1b',.68,.10,'cloth',.22),tali_kulit=_p('#6b2a1c',0,.8),
 kulit_sabuk=_k('#2d1d15',.6,.12,'cloth',.2),perunggu=_p('#a8803f',1,.38),emas=_p('#d9ab52',1,.3),pita_ungu=_k('#3b2045',.72,.03,ku=.6),
 besi=dict(jenis='anyam',tekstur='steel',ubin=.14,kuat=.35,warna='#757370',logam=1,kasar=.5,dua=True),besi_gelap=dict(jenis='anyam',tekstur='steel',ubin=.14,kuat=.4,warna='#5d5b58',logam=1,kasar=.5,dua=True),baja=_p('#c3c6ca',1,.22),
 lak_hitam=_p('#1c1512',0,.32),lak_merah=_p('#6e1d17',0,.36),kayu=_p('#a98558',0,.6),benang=_k('#5b1f1a',.9,.012,ku=.9),bulu_putih=_p('#d8cdb6',0,.8),bulu_merah=_p('#8e2419',0,.8),
 rambut=_p('#2a211c',0,.62,warnaTitik=True),rambut_kepala=_p('#1c1613',0,.6),kain_ikat=_k('#2e2726',.92,.04,ku=.45),kain_helm=_k('#6a5a45',.95,.05))
