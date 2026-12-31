# bahan paket prajurit elang Mexica
_k=lambda w,ks=.93,u=.045,t='weave',ku=.5,**o:dict(jenis='anyam',tekstur=t,ubin=u,kuat=ku,warna=w,kasar=ks,dua=True)|o
_p=lambda w,l,k,**o:dict(jenis='polos',warna=w,logam=l,kasar=k)|o
_u=lambda peta,**o:dict(jenis='ubin',peta=peta,dua=True)|o
B=dict(katun=_k('#d9d0bc',.95,.035,ku=.5),katun_tebal=_k('#c9bfa6',.95,.05,ku=.55),jahit=_k('#a89c80',.95,.02,ku=.5),kulit=_k('#7a5434',.85,.08,'cloth',.3),
 kain_dasar=_k('#3a2a1e',.96,.03,ku=.5),bulu=_u('feather.jpg',normal='feather_n.jpg',kuat=.8,kasar=.74,warnaTitik=True),tulang_bulu=_p('#b7a47c',0,.6),
 kulit_kaki=_k('#b98a35',.62,.05,'cloth',.5),cakar=_p('#1d1916',0,.30),paruh=_p('#ffffff',0,.38,warnaTitik=True),mulut=_p('#6d2f27',0,.75),mata=_p('#c8962f',0,.18),pupil=_p('#0d0b0b',0,.10),
 sol=_k('#8f7b58',.9,.02,ku=.8),tumit=_k('#d6ccb6',.93,.03,ku=.5),tali_merah=_k('#8e2c22',.92,.012,ku=.7),jet=_p('#131214',0,.18),batu_api=_p('#6f675c',0,.45),
 perisai=_u('shield.jpg',normal='shield_n.jpg',kuat=.8,kasar=.85),bambu=_u('cane.jpg',kasar=.72),kayu=_u('oak.jpg',kasar=.62),obsidian=_p('#101216',.15,.10),damar=_p('#23160f',0,.5))
