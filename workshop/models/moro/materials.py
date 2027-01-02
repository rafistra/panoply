# bahan paket Moro. Tanduk, kuningan, dan kayu mengikuti foto museum; warna kain perkiraan
_k=lambda w,ks=.93,u=.045,t='weave',ku=.5,**o:dict(jenis='anyam',tekstur=t,ubin=u,kuat=ku,warna=w,kasar=ks,dua=True)|o
_p=lambda w,l,k,**o:dict(jenis='polos',warna=w,logam=l,kasar=k)|o
_b=lambda w,k,ku=.35,**o:dict(jenis='anyam',tekstur='steel',ubin=.14,kuat=ku,warna=w,logam=1,kasar=k,dua=True)|o
_u=lambda peta,**o:dict(jenis='ubin',peta=peta)|o
B=dict(kain_celana=_k('#d9d0ba',.94,.030),kelim_celana=_k('#b9ab8a',.9,.016,ku=.6),kain_baju=_k('#e2dac6',.94,.030),kelim_baju=_k('#b9ab8a',.9,.014,ku=.7),
 rantai=dict(jenis='anyam',tekstur='mail',ubin=.044,kuat=1.4,logam=.9,kasar=.48,warna='#7d6c4c',dua=True),tanduk=_u('horn.jpg',kasar=.36,dua=True),cincin=_p('#8a7446',1,.44),kait=_b('#a08048',.40,.3),
 kain_selempang=_k('#8c2430',.7,.024,ku=.5),ujung_selempang=_u('sash.jpg',kasar=.72,dua=True),kain_kepala=_k('#7a2030',.85,.022,ku=.5),
 kuningan=_b('#a88a4e',.36,.35),kuningan_ukir=_u('band.jpg',normal='band_n.jpg',kuat=1.,logam=1,kasar=.38,dua=True),lapis_helm=_p('#4a3a22',.7,.6,dua=True),bulu=_p('#a3201f',0,.75,dua=True),
 kayu_sarung=_k('#6a3b22',.45,.16,'steel',.3),perak=_p('#c3c4c0',1,.32),gading=_p('#dccfae',0,.42),tanduk_hulu=_p('#1d1815',0,.35),
 kayu_tombak=_p('#33211a',0,.5),besi_tombak=_k('#74777b',.40,.12,'steel',.4,logam=1),rotan=_p('#a87d45',0,.7),kayu_ukir=_u('shield.jpg',normal='shield_n.jpg',kuat=1.,kasar=.52,dua=True),kayu_dalam=_k('#6a432a',.7,.16,'steel',.5),tepi_kayu=_p('#4d2c1a',0,.55),tali_pegangan=_k('#4c321e',.85,.012,ku=.9))
