# bahan paket Khmer. Relief batu tidak berwarna, jadi semua warna perkiraan
_k=lambda w,ks=.93,u=.045,t='weave',ku=.5,**o:dict(jenis='anyam',tekstur=t,ubin=u,kuat=ku,warna=w,kasar=ks,dua=True)|o
_p=lambda w,l,k,**o:dict(jenis='polos',warna=w,logam=l,kasar=k)|o
_u=lambda peta,**o:dict(jenis='ubin',peta=peta)|o
B=dict(rambut=_p('#17110e',0,.62),kain_cawat=_k('#b9a37c',.95,.030),kain_lidah=_u('flap.jpg',kasar=.95,dua=True),tali_serat=_k('#a98a58',.95,.012,ku=1.3),serat_gelap=_k('#5e4426',.92,.010,ku=1.),perunggu=_p('#a9793c',1,.36),
 kayu_tombak=_p('#4a2f1e',0,.55),besi_tombak=_k('#6f7075',.44,.12,'steel',.4,logam=1),rotan=_p('#a87d45',0,.7),kulit_perisai=_u('shield.jpg',normal='shield_n.jpg',kuat=.8,kasar=.62,dua=True),kayu_dalam=_k('#6b4a2e',.8,.16,'steel',.5),tepi_perisai=_p('#3a2417',0,.55),manik=_p('#b5894a',.85,.40),tali_pegangan=_k('#4c321e',.85,.012,ku=.9))
