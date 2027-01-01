_k=lambda w,ks=.93,u=.045,t='weave',ku=.5,**o:dict(jenis='anyam',tekstur=t,ubin=u,kuat=ku,warna=w,kasar=ks,dua=True)|o
_b=lambda w,k,ku=.35,**o:dict(jenis='anyam',tekstur='steel',ubin=.16,kuat=ku,warna=w,logam=1,kasar=k,dua=True)|o
B=dict(wol_tunik=_k('#b3a47c',.95,.030,ku=.55),wol_lis=_k('#7a2f28',.94,.030,ku=.55),kulit_bot=_k('#7a4a2a',.72,.06,'cloth',.4),lis_bot=_k('#54301b',.74,.06,'cloth',.4),sol=_k('#35241a',.85,.06,'cloth',.4),tali_bot=_k('#54301b',.74,.05,'cloth',.35),
 linen_alas=_k('#8f7a55',.92,.030,ku=.5),sisik=dict(jenis='ubin',peta='scale.jpg',normal='scale_n.jpg',orm='scale_r.jpg',kuat=.45,logam=1,kasar=1,dua=True),kulit_tepi=_k('#6b2f22',.68,.06,'cloth',.4),
 kulit_sabuk=_k('#7d4a2a',.66,.06,'cloth',.35),perunggu=_b('#a8763d',.40),perunggu_helm=_b('#ad7b40',.38,.3),kulit_dalam=_k('#6e4a30',.80,.06,'cloth',.35),
 kulit_sarung=_k('#5c3422',.66,.06,'cloth',.35),kayu_gelap=_k('#3b2619',.52,.08,'steel',.35),gading=_k('#dccfae',.45,.08,'cloth',.15),kayu=_k('#94683f',.64,.05,'cloth',.25),kulit_tali=_k('#a9835a',.78,.05,'cloth',.35),
 kulit_sapi=dict(jenis='ubin',peta='hide.jpg',normal='hide_n.jpg',kuat=.4,logam=0,kasar=.88,dua=True))
