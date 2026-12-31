# bahan paket Bugis. Warna kain perkiraan; kuningan dan tembaga mengikuti benda museum
_k=lambda w,ks=.93,u=.045,t='weave',ku=.5,**o:dict(jenis='anyam',tekstur=t,ubin=u,kuat=ku,warna=w,kasar=ks,dua=True)|o
_p=lambda w,l,k,**o:dict(jenis='polos',warna=w,logam=l,kasar=k)|o
_b=lambda w,k,ku=.35,**o:dict(jenis='anyam',tekstur='steel',ubin=.14,kuat=ku,warna=w,logam=1,kasar=k,dua=True)|o
_u=lambda peta,**o:dict(jenis='ubin',peta=peta)|o
B=dict(kain_celana=_u('breeches.jpg',kasar=.7,dua=True),kelim_celana=_k('#7a2430',.7,.016,ku=.6),kain_baju=_k('#7c2a2c',.92,.030,ku=.5),kelim_baju=_k('#c09040',.6,.012,ku=.8),
 rantai=dict(jenis='anyam',tekstur='mail',ubin=.034,kuat=1.3,logam=.9,kasar=.46,warna='#94815c',dua=True),pelat_kuningan=_b('#a3884f',.44,.35),cincin=_p('#a88a4c',1,.40),tembaga=_b('#b0704a',.38,.3),emas_keris=_p('#d2a242',1,.32),
 kain_selempang=_k('#c9992f',.62,.026,ku=.45),ujung_selempang=_u('sash.jpg',kasar=.66,dua=True),rambut=_p('#17110e',0,.60),kain_kepala=_u('headcloth.jpg',kasar=.92,dua=True),kain_simpul=_k('#c9992f',.8,.020,ku=.5),
 kayu_tombak=_p('#7c2219',0,.42),besi_tombak=_k('#777a7e',.38,.12,'steel',.35,logam=1),rotan=_p('#b08a50',0,.7),anyaman=_u('shield.jpg',normal='shield_n.jpg',kuat=1.,kasar=.78,dua=True),anyaman_dalam=_k('#8a6636',.85,.022,ku=1.1),tepi_rotan=_p('#7c5527',0,.6),tali_pegangan=_k('#4c321e',.85,.012,ku=.9))
