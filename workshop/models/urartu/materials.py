_k=lambda w,ks=.93,u=.045,t='weave',ku=.5,**o:dict(jenis='anyam',tekstur=t,ubin=u,kuat=ku,warna=w,kasar=ks,dua=True)|o
_p=lambda w,l,k,**o:dict(jenis='polos',warna=w,logam=l,kasar=k)|o
_b=lambda w,k,ku=.35,**o:dict(jenis='anyam',tekstur='steel',ubin=.16,kuat=ku,warna=w,logam=1,kasar=k,dua=True)|o
_u=lambda peta,**o:dict(jenis='ubin',peta=peta+'.jpg',normal=peta+'_n.jpg',orm=peta+'_r.jpg',kuat=.35,logam=1,kasar=1,dua=True)|o
B=dict(wol_tunik=_k('#31456f',.95,.040,ku=.55),wol_lis=_k('#8f3226',.95,.020,ku=.6),wol_kuning=_k('#c99a3c',.95,.020,ku=.6),
 kulit_bot=_k('#6b4527',.72,.10,'steel',.45),lis_bot=_k('#7d5430',.75,.08,'steel',.45),sol=_k('#3c2718',.85,.10,'steel',.5),tali_bot=_k('#3a2617',.8,.05,'steel',.4),
 kain_dalam=_k('#6b5033',.95,.05,ku=.6),kulit_tepi=_k('#553722',.76,.06,'cloth',.4),kulit_sabuk=_k('#4a2f1c',.72,.06,'cloth',.35),sisik=_u('scale'),sabuk_gambar=_u('belt',kuat=.8),
 perunggu_helm=_b('#bd8748',.32,.28),perunggu=_b('#c08b4c',.30,.22),wol_topi=_k('#6d6250',.96,.03,ku=.7),besi=_b('#7c7f82',.40,.35),
 perunggu_perisai=_b('#b47c40',.33,.30),perunggu_dalam=_b('#8d6233',.46,.40),perunggu_tepi=_b('#c08b4c',.30,.22),perunggu_gagang=_b('#a87440',.38,.30),
 kulit_sarung=_k('#3a2418',.58,.08,'cloth',.3),kayu_gagang=_k('#5d3d24',.55,.10,'steel',.4),kayu=_k('#7c5835',.66,.05,'cloth',.25))
