_k=lambda w,ks=.93,u=.045,t='weave',ku=.5,**o:dict(jenis='anyam',tekstur=t,ubin=u,kuat=ku,warna=w,kasar=ks,dua=True)|o
_p=lambda w,l,k,**o:dict(jenis='polos',warna=w,logam=l,kasar=k)|o
B=dict(kain_jubah=_k('#4d6954',.92,.05,ku=.45),kain_ungu=_k('#7b657f',.9,.045,ku=.45),kain_merah=_k('#93341f',.9,.045,ku=.45),kain_celana=_k('#70909c',.95,.05),kain_pembebat=_k('#8e9f86',.95,.035,ku=.7),tali_kain=_k('#6d5a70',.92,.02,ku=.7),kaus=_k('#b9ac90',.95,.04),
 kain_sepatu=_k('#231d1b',.85,.05,'weave',.4),tepi_sepatu=_k('#3b2c26',.85,.03),sol=_p('#8d7a5c',0,.95),
 pelat=_p('#5a3524',0,.46,warnaTitik=True),kulit_dalam=_k('#2f1d14',.88,.10,'cloth',.25),tepi_kulit=_k('#2b1a12',.7,.10,'cloth',.22),tali_merah=_k('#9a3324',.85,.012,ku=.6),simpul=_p('#e2dccb',0,.7),
 rambut_kepala=_p('#1c1613',0,.6),klip=_p('#e6e0d2',0,.55),pita_merah=_k('#a63a28',.8,.02,ku=.5),
 perunggu=_p('#b08d4c',1,.34),lak=_p('#4a2618',0,.38),tali_batang=_k('#7a5a3c',.9,.012,ku=.8))
