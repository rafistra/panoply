_k=lambda w,ks=.93,u=.045,t='weave',ku=.5,**o:dict(jenis='anyam',tekstur=t,ubin=u,kuat=ku,warna=w,kasar=ks,dua=True)|o
_p=lambda w,l,k,**o:dict(jenis='polos',warna=w,logam=l,kasar=k)|o
_u=lambda peta,**o:dict(jenis='ubin',peta=peta)|o
B=dict(kain_jubah=_k('#8a6430',.80,.045,ku=.34),kain_kerah=_k('#40201b',.8,.03,ku=.4),kain_celana=_k('#5f2118',.86,.045,ku=.36),pita=_k('#40201b',.8,.02,ku=.5),
 kulit_sepatu=_k('#4a3a2c',.95,.02,ku=.7),tepi_sepatu=_k('#33271e',.9,.02,ku=.5),sol=_p('#9c8862',0,.9),
 kulit_lak=_u('lacquer_small.jpg',normal='lacquer_small_n.jpg',orm='lacquer_small_r.jpg',kuat=.6,logam=1,kasar=1,dua=True),kulit_keping=_u('lacquer.jpg',normal='lacquer_n.jpg',orm='lacquer_r.jpg',kuat=.6,logam=1,kasar=1,dua=True),
 kulit_dalam=_k('#2c211c',.75,.10,'cloth',.3),kulit_lis=_p('#2a1d19',0,.40),pita_merah=_k('#8e251a',.62,.010,ku=.5),tali_sutra=_k('#8e251a',.65,.010,ku=.6),kain_dalam=_k('#5a3a2a',.95,.05),
 lak_hitam=_p('#1c1614',0,.32),perunggu=_p('#a8844a',1,.36),giok=_p('#9db08a',0,.30),papan_lak=_u('shield.jpg',kasar=.42,dua=True),lak_tepi=_p('#1c1614',0,.34),kayu=_k('#4a2f22',.6,.10,'cloth',.25))
