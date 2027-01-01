_k=lambda w,ks=.93,u=.045,t='weave',ku=.5,**o:dict(jenis='anyam',tekstur=t,ubin=u,kuat=ku,warna=w,kasar=ks,dua=True)|o
_p=lambda w,l,k,**o:dict(jenis='polos',warna=w,logam=l,kasar=k)|o
_b=lambda w,k,ku=.35,**o:dict(jenis='anyam',tekstur='steel',ubin=.16,kuat=ku,warna=w,logam=1,kasar=k,dua=True)|o
_u=lambda peta,**o:dict(jenis='ubin',peta=peta+'.jpg',normal=peta+'_n.jpg',orm=peta+'_r.jpg',kuat=.35,logam=1,kasar=1,dua=True)|o
B=dict(wol_tunik=_k('#8a2b22',.95,.040,ku=.55),wol_lis=_k('#22345e',.95,.020,ku=.6),wol_kaus=_k('#d8ccb0',.96,.024,ku=.8),
 kulit_bot=_k('#5a3a22',.72,.10,'steel',.45),lis_bot=_k('#7d5430',.75,.08,'steel',.45),sol=_k('#3c2718',.85,.10,'steel',.5),tali_bot=_k('#2c1d13',.8,.05,'steel',.4),
 kulit_dalam=_k('#4b3322',.82,.08,'cloth',.35),kulit_tepi=_k('#553722',.76,.06,'cloth',.4),kulit_sabuk=_k('#4a2f1c',.70,.06,'cloth',.35),sisik_besi=_u('scale'),
 besi_helm=_b('#8f9294',.38,.30),besi=_b('#7c7f82',.40,.35),perunggu=_b('#b98246',.34,.25),perunggu_perisai=_b('#b47c40',.33,.30),perunggu_dalam=_b('#8d6233',.46,.40),perunggu_tepi=_b('#c08b4c',.30,.22),
 kulit_perisai=_k('#6a4a2e',.84,.10,'cloth',.4),kulit_sarung=_k('#3a2418',.58,.08,'cloth',.3),gading=_p('#e4d6b4',0,.40),kayu=_k('#7c5835',.66,.05,'cloth',.25))
