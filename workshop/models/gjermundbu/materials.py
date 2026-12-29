_k=lambda w,ks=.93,u=.045,t='weave',ku=.5,**o:dict(jenis='anyam',tekstur=t,ubin=u,kuat=ku,warna=w,kasar=ks,dua=True)|o
_p=lambda w,l,k,**o:dict(jenis='polos',warna=w,logam=l,kasar=k)|o
_b=lambda w,k,ku=.35,**o:dict(jenis='anyam',tekstur='steel',ubin=.14,kuat=ku,warna=w,logam=1,kasar=k,dua=True)|o
B=dict(wol_tunik=_k('#3d5a45',.95,.050,ku=.7),pita_tenun=_k('#b98a3a',.85,.018,ku=.9),wol_celana=_k('#4a3a2e',.96,.055,ku=.75),wol_lilitan=_k('#7d6a4e',.96,.030,ku=.8),tali_wol=_k('#8e3b2a',.9,.014,ku=.9),kulit_sepatu=_k('#50331f',.70,.10,'steel',.5),tepi_sepatu=_k('#3a2416',.72,.10,'steel',.5),sol=_p('#2c1c12',0,.88),
 rantai=dict(jenis='anyam',tekstur='mail',ubin=.034,kuat=1.3,logam=.9,kasar=.44,warna='#8f9298',dua=True),
 kulit_sabuk=_k('#4b2c1a',.62,.10,'steel',.5),tali_kulit=_k('#5f3a22',.66,.10,'steel',.5),kulit_sarung=_k('#3b2417',.58,.10,'steel',.5),perunggu=_p('#a8803f',1,.38),
 gagang=_k('#4a2d1c',.72,.04,'steel',.6),perak=dict(jenis='ubin',peta='silver.jpg',normal='silver_n.jpg',kuat=.9,logam=1,kasar=.36),perak_polos=_p('#cfccc4',1,.3),baja=_b('#c3c6cb',.27,.2,dua=False),
 besi=_b('#85878c',.42),besi_gelap=_b('#5f6064',.5),garis_hias=_p('#c9b88c',1,.34),linen=_k('#cfc0a0',.95,.05),
 kayu=dict(jenis='ubin',peta='wood.jpg',kasar=.7),muka=dict(jenis='ubin',peta='shield.jpg',kasar=.76),papan=dict(jenis='ubin',peta='board.jpg',kasar=.86),kulit_tepi=_k('#c4a677',.72,.09,'steel',.5),benang=_p('#7a5a36',0,.85),
 rambut=_p('#7a4a26',0,.62,warnaTitik=True),rambut_kepala=_p('#6a4122',0,.62))
