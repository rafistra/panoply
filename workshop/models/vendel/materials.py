_k=lambda w,ks=.93,u=.045,t='weave',ku=.5,**o:dict(jenis='anyam',tekstur=t,ubin=u,kuat=ku,warna=w,kasar=ks,dua=True)|o
_p=lambda w,l,k,**o:dict(jenis='polos',warna=w,logam=l,kasar=k)|o
_b=lambda w,k,ku=.35,**o:dict(jenis='anyam',tekstur='steel',ubin=.14,kuat=ku,warna=w,logam=1,kasar=k,dua=True)|o
_u=lambda peta,**o:dict(jenis='ubin',peta=peta)|o
B=dict(linen=_k('#cfc0a0',.95,.05),wol_mantel=_k('#2c4058',.95,.045,ku=.7),pita_tenun=_u('band.jpg',normal='band_n.jpg',kuat=.6,kasar=.88),wol_celana=_k('#54483a',.96,.055,ku=.75),kulit_sepatu=_k('#50331f',.70,.10,'steel',.5),tepi_sepatu=_k('#3a2416',.72,.10,'steel',.5),sol=_p('#2c1c12',0,.88),
 rantai=dict(jenis='anyam',tekstur='mail',ubin=.034,kuat=1.3,logam=.9,kasar=.44,warna='#8f9298',dua=True),rantai_tangan=dict(jenis='anyam',tekstur='mail',ubin=.030,kuat=1.3,logam=.9,kasar=.44,warna='#8f9298',dua=True),
 bilah=_u('splint.jpg',normal='splint_n.jpg',kuat=.8,logam=1,kasar=.36),kuningan=_p('#c39a4c',1,.34),tali_kulit=_k('#5f3a22',.66,.10,'steel',.5),
 kulit_sabuk=_k('#4b2c1a',.62,.10,'steel',.5),kulit_sarung=_k('#3b2417',.58,.10,'steel',.5),emas=_p('#d3a448',1,.30),tanduk=_p('#c9b790',0,.55),gagang=_k('#4a2d1c',.72,.04,'steel',.6),baja=_b('#c3c6cb',.27,.2,dua=False),
 besi=_b('#7d7f84',.42),lembar=_u('foil.jpg',normal='foil_n.jpg',kuat=.9,logam=1,kasar=.40),perunggu=_p('#a27a40',1,.38),perunggu_hias=_p('#b0854a',1,.34),
 kayu=_u('wood.jpg',kasar=.7),muka=_u('shield.jpg',kasar=.70),muka_gelap=_p('#3a1d10',0,.8),papan=_u('board.jpg',kasar=.86),
 rambut=_p('#8a5a30',0,.62,warnaTitik=True),rambut_kepala=_p('#774c28',0,.62))
