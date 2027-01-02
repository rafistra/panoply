# bahan paket Kayan. Warna mengikuti benda museum dari Sungai Mendalam dan Putus Sibau
_k=lambda w,ks=.93,u=.045,t='weave',ku=.5,**o:dict(jenis='anyam',tekstur=t,ubin=u,kuat=ku,warna=w,kasar=ks,dua=True)|o
_p=lambda w,l,k,**o:dict(jenis='polos',warna=w,logam=l,kasar=k)|o
_u=lambda peta,**o:dict(jenis='ubin',peta=peta)|o
B=dict(rambut=_p('#17110e',0,.6),anting_timah=_p('#8f8c84',1,.42),kulit_kayu=_k('#8a6236',.95,.030,ku=.9),kain_tindas=_u('quilt.jpg',normal='quilt_n.jpg',kuat=1.2,kasar=.95,dua=True),tepi_merah=_k('#a3302a',.92,.018,ku=.6),garis_biru=_k('#1d2030',.92,.014,ku=.6),garis_kuning=_k('#b98a35',.9,.012,ku=.6),kancing=_p('#e4dfd2',0,.35),pasak=_p('#2a1e17',0,.5),
 sabuk_anyam=_k('#4b2c22',.85,.012,ku=1.),kayu_sarung=_k('#5c3a22',.6,.10,'steel',.5),ukiran=_p('#7a5230',0,.6),gading=_p('#d9c79d',0,.42),serat_gelap=_p('#2b1d15',0,.75),rambut_jumbai=_p('#1c1310',0,.6),rambut_merah=_p('#7a2320',0,.65),besi=_k('#75777b',.40,.12,'steel',.4,logam=1),
 kulit_macan=_u('pelt.jpg',kasar=.93,dua=True),paruh=_p('#d9a566',0,.42),bulu_putih=_p('#d8d2c2',0,.8,dua=True),bulu_hitam=_p('#191719',0,.6,dua=True),bulu_tipis=_p('#8e6c44',0,.85,dua=True),tangkai=_p('#c9a45a',0,.6),
 topi_rotan=_u('cane.jpg',normal='cane_n.jpg',kuat=1.3,kasar=.6,dua=True),rotan=_p('#b98139',0,.6),kayu_tombak=_p('#4a2f1e',0,.5),besi_tombak=_k('#6c6d72',.42,.12,'steel',.4,logam=1),muka_perisai=_u('shield.jpg',kasar=.62,dua=True),kayu_perisai=_k('#5a3a22',.75,.16,'steel',.5),gagang_perisai=_k('#4a2e1c',.6,.12,'steel',.4))
