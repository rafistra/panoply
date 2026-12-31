# bahan paket Alor. Warna zirah, sabuk, perisai, dan cawat mengikuti benda museum; sisanya perkiraan
_k=lambda w,ks=.93,u=.045,t='weave',ku=.5,**o:dict(jenis='anyam',tekstur=t,ubin=u,kuat=ku,warna=w,kasar=ks,dua=True)|o
_p=lambda w,l,k,**o:dict(jenis='polos',warna=w,logam=l,kasar=k)|o
_u=lambda peta,**o:dict(jenis='ubin',peta=peta)|o
B=dict(rambut=_p('#17110e',0,.6),kain_cawat=_k('#5a4632',.94,.022,ku=.6),kain_lidah=_u('flap.jpg',kasar=.92,dua=True),rumbai=_p('#8a7350',0,.85),sabuk=_u('belt.jpg',normal='belt_n.jpg',kuat=1.1,kasar=.6,dua=True),kulit=_u('hide.jpg',normal='hide_n.jpg',kuat=.8,kasar=.62,dua=True),kulit_tepi=_k('#7d5c34',.7,.10,'steel',.5),kulit_dada=_k('#5d3d26',.6,.10,'steel',.6),jalur_merah=_k('#7a2230',.85,.018,ku=.6),jahitan=_p('#6b4c2a',0,.65),taring=_p('#e8e0cc',0,.33),kerang=_p('#e9e4da',0,.32),tali=_p('#4a3524',0,.8),
 tabung=_k('#a9834f',.7,.030,ku=.6),lilitan=_p('#8a2a24',0,.55),bambu=_p('#b3904f',0,.5),jumbai=_p('#ddd6c6',0,.85,dua=True),pita_manik=_u('headband.jpg',kasar=.6,dua=True),bulu_hitam=_p('#15161a',0,.5,dua=True),bulu_putih=_p('#dcd7ca',0,.8,dua=True),
 kayu_busur=_p('#50331f',0,.45),kuningan=_p('#a9894a',1,.4),tali_busur=_p('#a08a62',0,.8),gelagah=_p('#b8955a',0,.55),kayu_panah=_p('#33231a',0,.55),tali_pegangan=_k('#4c321e',.85,.012,ku=.9))
