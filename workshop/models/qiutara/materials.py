_k=lambda w,ks=.93,u=.045,t='weave',ku=.5,**o:dict(jenis='anyam',tekstur=t,ubin=u,kuat=ku,warna=w,kasar=ks,dua=True)|o
_p=lambda w,l,k,**o:dict(jenis='polos',warna=w,logam=l,kasar=k)|o
_u=lambda peta,**o:dict(jenis='ubin',peta=peta)|o
B=dict(kain_jubah=_k('#75281d',.93,.045,ku=.46),kain_kerah=_k('#4d2a20',.92,.03,ku=.45),kain_celana=_k('#b8ae97',.94,.045,ku=.42),tali_celana=_k('#7c2b20',.9,.015,ku=.6),
 kulit_bot=_k('#2a2421',.6,.12,'cloth',.28),sol=_p('#7d6b52',0,.9),
 pelat=_u('plate.jpg',normal='plate_n.jpg',orm='plate_r.jpg',kuat=.9,logam=1,kasar=1,dua=True),
 kulit_dalam=_k('#53382a',.82,.10,'cloth',.3),tepi_merah=_k('#7d261c',.9,.016,ku=.6),tali_kulit=_k('#4a3022',.74,.03,'cloth',.4),kulit_hitam=_k('#2b231e',.58,.09,'cloth',.3),kain_sabuk=_k('#75281d',.92,.03,ku=.5),
 besi_helm=_p('#8a8c8e',1,.40),besi=_p('#6d6f71',1,.46),baja=_p('#b2b6b9',1,.30),perunggu=_p('#a9834a',1,.40),perak=_p('#bdb9ae',1,.36),kapas=_k('#6f3a2c',.95,.05),rambut_merah=_k('#8b2319',.9,.010,ku=.9),
 lak_cokelat=_p('#4a2a1a',0,.30),lak_merah=_p('#6e2118',0,.38),kayu=_k('#9a7a50',.7,.05,'cloth',.2),bulu=_k('#d3cbb8',.95,.012,ku=.4,dua=True))
