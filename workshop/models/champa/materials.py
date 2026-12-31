# bahan paket Champa. Relief batu tidak berwarna, jadi semua warna dan bahan perkiraan
_k=lambda w,ks=.93,u=.045,t='weave',ku=.5,**o:dict(jenis='anyam',tekstur=t,ubin=u,kuat=ku,warna=w,kasar=ks,dua=True)|o
_p=lambda w,l,k,**o:dict(jenis='polos',warna=w,logam=l,kasar=k)|o
_u=lambda peta,**o:dict(jenis='ubin',peta=peta)|o
B=dict(kain_bawah=_k('#7b5a3b',.95,.030),kain_pita=_k('#8f6a3a',.93,.016,ku=.8),kain_jaket=_k('#c9ba97',.95,.034,ku=.7),kelim_jaket=_k('#8a5a38',.92,.016,ku=.7),kain_tudung=_k('#6b4430',.94,.018,ku=.8),pita_tudung=_k('#8b6a45',.93,.016,ku=.8),kelopak=_k('#5c2a20',.55,.10,'steel',.35),kenop=_k('#6e3a22',.5,.10,'steel',.3),
 kayu_tombak=_p('#4a2f1e',0,.55),besi_tombak=_k('#6f7075',.44,.12,'steel',.4,logam=1),rotan=_p('#a87d45',0,.7),muka_perisai=_u('shield.jpg',normal='shield_n.jpg',kuat=.8,kasar=.62,dua=True),kayu_dalam=_k('#6b4a2e',.8,.16,'steel',.5),tepi_perisai=_p('#a07a48',0,.55),tali_pegangan=_k('#4c321e',.85,.012,ku=.9))
