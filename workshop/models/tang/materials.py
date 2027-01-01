_k=lambda w,ks=.93,u=.045,t='weave',ku=.5,**o:dict(jenis='anyam',tekstur=t,ubin=u,kuat=ku,warna=w,kasar=ks,dua=True)|o
_p=lambda w,l,k,**o:dict(jenis='polos',warna=w,logam=l,kasar=k)|o
_u=lambda peta,**o:dict(jenis='ubin',peta=peta)|o
B=dict(kain_jubah=_k('#8d3626',.92,.045,ku=.42),kain_kerah=_k('#8fa8b4',.9,.03,ku=.4),kain_celana=_k('#cbbf9f',.94,.045,ku=.4),pita=_k('#7a2a1e',.9,.02,ku=.6),
 kain_hijau=_k('#4d7a63',.9,.045,ku=.42),kain_emas=_k('#c69a4c',.7,.02,ku=.6),kain_merah=_k('#9b2f22',.9,.03,ku=.45),kain_lajur=_u('pleats.jpg',kasar=.9,dua=True),
 kulit_bot=_k('#1f1a18',.6,.12,'cloth',.28),lis_bot=_k('#3a2c24',.75,.06,'cloth',.3),sol=_p('#bdb29a',0,.9),
 kulit_merah=_k('#6d3526',.62,.10,'cloth',.3),pinggir=_k('#d9c8a2',.8,.03,'cloth',.3),panel=_u('panel.jpg',normal='panel_n.jpg',kuat=.6,kasar=.46,logam=.15),kulit_emas=_u('back.jpg',kasar=.55,logam=.1),kulit_perut=_u('belly.jpg',kasar=.62,logam=.05),kulit_binatang=_u('beast.jpg',kasar=.52),kulit_rok=_u('skirt.jpg',normal='skirt_n.jpg',kuat=.7,kasar=.5,logam=.15),kulit_lengan=_u('forearm.jpg',kasar=.6),kulit_tirai=_u('curtain.jpg',kasar=.7,dua=True),kulit_helm=_u('brow.jpg',normal='brow_n.jpg',kuat=.7,kasar=.5,logam=.1),
 emas=_p('#d2a24c',1,.30),pinggir_emas=_p('#c8994a',.9,.38),emas_helm=_p('#d8b264',1,.30),tepi_gelap=_k('#241d1b',.6,.05,'cloth',.3),tali_zirah=_k('#3a2620',.85,.012,ku=.8),tali_kulit=_k('#2a211e',.65,.08,'cloth',.3),tali_merah=_k('#9b2f22',.85,.012,ku=.8),
 bunga=_p('#a5402c',.0,.6),gigi=_p('#ece3cc',0,.5),rumbai=_k('#4a3326',.9,.02,ku=.6),kulit_hitam=_k('#1e1918',.55,.09,'cloth',.3),kapas=_k('#a8402f',.95,.05),tali_dagu=_k('#8c2c20',.9,.02,ku=.6),
 baja=_p('#b9bdc2',1,.28),kayu_merah=_k('#7a2b1e',.5,.10,'cloth',.25),rambut_merah=_k('#9a2c1f',.9,.010,ku=.9),lak_hitam=_p('#1d1a1a',0,.34),perak=_p('#c9c7bf',1,.32),besi=_p('#77797d',1,.42))
