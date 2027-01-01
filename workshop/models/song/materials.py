_k=lambda w,ks=.93,u=.045,t='weave',ku=.5,**o:dict(jenis='anyam',tekstur=t,ubin=u,kuat=ku,warna=w,kasar=ks,dua=True)|o
_p=lambda w,l,k,**o:dict(jenis='polos',warna=w,logam=l,kasar=k)|o
_u=lambda peta,**o:dict(jenis='ubin',peta=peta)|o
B=dict(kain_jubah=_k('#5f3328',.94,.045,ku=.46),kain_kerah=_k('#8a8069',.92,.03,ku=.4),kain_celana=_k('#8f8468',.94,.045,ku=.42),kain_syal=_k('#8a8068',.94,.035,ku=.5),pita=_k('#4a241c',.9,.02,ku=.6),
 kulit_bot=_k('#33261f',.62,.12,'cloth',.28),lis_bot=_k('#4a3427',.75,.06,'cloth',.3),sol=_p('#8d7c62',0,.9),
 pelat=_u('plate.jpg',normal='plate_n.jpg',orm='plate_r.jpg',kuat=.8,logam=1,kasar=1,dua=True),pelat_kecil=_u('plate_small.jpg',normal='plate_small_n.jpg',orm='plate_small_r.jpg',kuat=.8,logam=1,kasar=1,dua=True),
 kulit_dalam=_k('#5b4130',.8,.10,'cloth',.3),tepi_kulit=_k('#3f2a1e',.68,.06,'cloth',.3),tali_kulit=_k('#6d4b31',.8,.02,'cloth',.4),kain_sabuk=_k('#4c241d',.92,.03,ku=.5),
 baja_helm=_p('#a9adb0',1,.30),baja=_p('#b4b8bb',1,.30),besi=_p('#77797c',1,.42),kapas=_k('#6f3a2c',.95,.05),rambut_merah=_k('#7c2219',.9,.010,ku=.9),
 kayu=_k('#6a4a30',.62,.10,'cloth',.25),tali_batang=_k('#3a2a20',.9,.012,ku=.8))
