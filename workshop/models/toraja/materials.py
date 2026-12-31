# bahan paket Toraja. Warna baju, topi, dan perisai mengikuti benda museum; warna celana dan ikat pinggang perkiraan
_k=lambda w,ks=.93,u=.045,t='weave',ku=.5,**o:dict(jenis='anyam',tekstur=t,ubin=u,kuat=ku,warna=w,kasar=ks,dua=True)|o
_p=lambda w,l,k,**o:dict(jenis='polos',warna=w,logam=l,kasar=k)|o
_u=lambda peta,**o:dict(jenis='ubin',peta=peta)|o
B=dict(kain_celana=_k('#2b2a33',.95,.030),kain_ikat=_k('#4a3427',.94,.022,ku=.7),serat=_k('#40302a',.95,.020,ku=1.3),kain_merah=_k('#7c1a22',.9,.016,ku=.7),benang_rotan=_p('#b48f4d',0,.65),kerang=_p('#e6e4dc',0,.38),pasak=_p('#1d1512',0,.4),bulu_gelap=_k('#1b1614',1.,.030,ku=1.4),kulit_ban=_k('#57302a',.62,.10,'steel',.5),
 rotan_topi=_u('hat.jpg',normal='hat_n.jpg',kuat=1.1,kasar=.72,dua=True),tepi_topi=_p('#33231c',0,.65),ban_topi=_u('headband.jpg',kasar=.85,dua=True),papan=_u('board.jpg',kasar=.6,dua=True),bilah=_u('slat.jpg',kasar=.6,dua=True),papan_polos=_p('#2a201b',0,.65),bulu_hitam=_p('#171518',0,.55,dua=True),bulu_cokelat=_p('#6d3f22',0,.7,dua=True),bulu_putih=_p('#d5cfc0',0,.8,dua=True),
 kayu_tombak=_p('#3b2519',0,.5),besi_tombak=_k('#6c6d72',.42,.12,'steel',.4,logam=1),rotan=_p('#a87d45',0,.7),muka_perisai=_u('shield.jpg',kasar=.62,dua=True),kayu_perisai=_k('#9a6a36',.8,.18,'steel',.4),gagang_perisai=_k('#b08a58',.75,.12,'steel',.4))
