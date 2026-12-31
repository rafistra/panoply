# bahan paket legiuner; tekstur buatan sendiri dari textures.py
_k=lambda w,ks=.93,u=.045,t='weave',ku=.5,**o:dict(jenis='anyam',tekstur=t,ubin=u,kuat=ku,warna=w,kasar=ks,dua=True)|o
_p=lambda w,l,k,**o:dict(jenis='polos',warna=w,logam=l,kasar=k)|o
_b=lambda w,k,ku=.35,**o:dict(jenis='anyam',tekstur='steel',ubin=.14,kuat=ku,warna=w,logam=1,kasar=k,dua=True)|o
_u=lambda peta,**o:dict(jenis='ubin',peta=peta)|o
B=dict(wol_tunik=_k('#d9cfb6',.95,.034,ku=.75),pinggir=_k('#c9bd9f',.95,.024,ku=.8),wol_fokal=_k('#8a4632',.96,.030,ku=.8),wol_celana=_k('#8d7a5c',.95,.034,ku=.8),pinggir_celana=_k('#7a684c',.95,.024,ku=.8),
 kulit_sandal=_k('#6b4427',.72,.10,'steel',.5),sol=_k('#4b2f1c',.85,.10,'steel',.5),tali_kulit=_k('#5a3820',.74,.08,'steel',.5),besi_paku=_b('#6d6c6a',.55),
 besi=_b('#a9acb0',.40,.22),besi_gelap=_b('#7f8184',.46,.5),baja=_b('#c3c6ca',.30,.3),kuningan=_b('#c79a4a',.34,.30),
 lapis=_k('#a8946c',.97,.030,ku=.8),kulit_sabuk=_k('#5b3520',.66,.10,'steel',.5),kulit_sarung=_k('#6d2a1c',.60,.10,'steel',.5),tulang=_p('#d8cba8',0,.48),kayu_gagang=_k('#6f4a2a',.55,.10,'steel',.4),
 kayu=_u('wood.jpg',kasar=.70,dua=True),papan=_u('back.jpg',kasar=.80,dua=True),muka=_u('face.jpg',kasar=.62),umbo=_b('#c79a4a',.33,.30),
 rambut=_p('#2a1c14',0,.62,warnaTitik=True),rambut_kepala=_p('#2a1c14',0,.62))
