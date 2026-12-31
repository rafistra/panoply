_k=lambda w,ks=.93,u=.045,t='weave',ku=.5,**o:dict(jenis='anyam',tekstur=t,ubin=u,kuat=ku,warna=w,kasar=ks,dua=True)|o
_p=lambda w,l,k,**o:dict(jenis='polos',warna=w,logam=l,kasar=k)|o
_b=lambda w,k,ku=.35,**o:dict(jenis='anyam',tekstur='steel',ubin=.14,kuat=ku,warna=w,logam=1,kasar=k,dua=True)|o
_u=lambda peta,**o:dict(jenis='ubin',peta=peta)|o
B=dict(wol_celana=_k('#43525f',.95,.040),wol_jubah=_k('#7a2a26',.94,.040),lapis_katun=_k('#c9b994',.95,.032),pinggir=_k('#3c2620',.9,.03),kancing=_p('#a98a4c',.9,.4),
 kulit_bot=_k('#85612f',.62,.10,'steel',.4),sol=_p('#2c1c12',0,.88),
 rantai=dict(jenis='anyam',tekstur='mail',ubin=.032,kuat=1.3,logam=.9,kasar=.44,warna='#85878c',dua=True),
 pelat=_u('plate.jpg',normal='plate_n.jpg',kuat=.8,logam=1,kasar=.36,dua=True),pelat_polos=_b('#8b8e93',.46),besi=_b('#6f7176',.44),
 pelat_kaki=_u('greave.jpg',normal='greave_n.jpg',kuat=.8,logam=1,kasar=.36,dua=True),lutut=_u('knee.jpg',normal='knee_n.jpg',kuat=.8,logam=1,kasar=.36,dua=True),
 kubah=_u('bowl.jpg',normal='bowl_n.jpg',kuat=.8,logam=1,kasar=.34,dua=True),perak=_p('#c9c9c4',1,.34),emas=_p('#c79a45',1,.36),tembaga=_p('#a8653c',1,.42),
 tali_kulit=_k('#4d2f1d',.66,.10,'steel',.5),kulit_hitam=_k('#231c19',.58,.09,'steel',.45),baja=_b('#c2c5ca',.27,.2),lubang=_p('#0d0908',0,.95))
