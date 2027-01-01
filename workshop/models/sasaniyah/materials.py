_k=lambda w,ks=.93,u=.045,t='weave',ku=.5,**o:dict(jenis='anyam',tekstur=t,ubin=u,kuat=ku,warna=w,kasar=ks,dua=True)|o
_b=lambda w,k,ku=.35,**o:dict(jenis='anyam',tekstur='steel',ubin=.16,kuat=ku,warna=w,logam=1,kasar=k,dua=True)|o
_r=lambda u,w:dict(jenis='anyam',tekstur='mail',ubin=u,kuat=1.3,logam=.9,kasar=.44,warna=w,dua=True)
_u=lambda peta,**o:dict(jenis='ubin',peta=peta+'.jpg',normal=peta+'_n.jpg',dua=True)|o
B=dict(kain_medali=_u('cloth',kuat=.5,kasar=.78,logam=0),pita_emas=_k('#c99a3c',.72,.020,ku=.6),kain_celana=_k('#8f3226',.92,.030),kain_dalam=_k('#b9a883',.95,.03),
 kulit_bot=_k('#6e2b26',.66,.08,'cloth',.3),lis_bot=_k('#c2923c',.7,.03,'cloth',.3),sol=_k('#3a2a1e',.9,.06,'cloth',.3),kulit_lis=_k('#4b2a1b',.74,.06,'cloth',.3),
 rantai=_r(.034,'#8f9298'),rantai_halus=_r(.028,'#8f9298'),perak_bulu=_u('feather',orm='feather_r.jpg',kuat=.9,logam=1,kasar=1),besi=_b('#9a9c9e',.42,.35),kuningan=_b('#cf9f4e',.36,.25),perunggu=_b('#c99748',.40,.30),perak=_b('#c6c5bf',.36,.25),
 kulit_sabuk=_k('#4a2418',.70,.05,'cloth',.3),kulit_tali=_k('#4a2418',.72,.04,'cloth',.3),kulit_sarung=_k('#26324a',.60,.05,'cloth',.25),kulit_gagang=_k('#2c1d15',.66,.03,'cloth',.3),
 kulit_panah=_k('#7d2f26',.64,.06,'cloth',.3),kulit_gelap=_k('#2a1a12',.85,.05,'cloth',.3),batang_panah=_k('#b08a58',.66,.04,'cloth',.2),bulu_panah=_k('#d8cdb4',.85,.012,ku=.5),
 kulit_perisai=_k('#8f3226',.66,.07,'cloth',.3),garis=_b('#c99748',.40,.30),kayu_papan=_k('#8a633c',.72,.08,'cloth',.3),kayu=_k('#7c5835',.66,.05,'cloth',.25))
