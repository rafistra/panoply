# bahan paket Husar bersayap
_k=lambda w,ks=.93,u=.045,t='weave',ku=.5,**o:dict(jenis='anyam',tekstur=t,ubin=u,kuat=ku,warna=w,kasar=ks,dua=True)|o
_b=lambda w,k,ku=.25,**o:dict(jenis='anyam',tekstur='steel',ubin=.16,kuat=ku,warna=w,logam=1,kasar=k,dua=True)|o
_u=lambda peta,**o:dict(jenis='ubin',peta=peta,dua=True)|o
B=dict(wol_zupan=_k('#8e2028',.93,.030,ku=.55),pinggir=_k('#6a151c',.9,.018,ku=.7),wol_celana=_k('#33415f',.95,.028,ku=.6),kulit_kuning=_k('#b98a34',.62,.10,'steel',.45),sol=_k('#3a2618',.85,.08,'steel',.5),
 rantai=dict(jenis='anyam',tekstur='mail',ubin=.034,kuat=1.3,logam=.9,kasar=.44,warna='#8f9298',dua=True),
 baja=_b('#bfc2c6',.33),baja_gelap=_b('#85888d',.40,.35),emas=_b('#c99a45',.32,.3),emas_pola=_u('brass.jpg',normal='brass_n.jpg',kuat=1.,logam=1,kasar=.36),lambang=_u('emblem.jpg',normal='emblem_n.jpg',kuat=1.,logam=1,kasar=.36),
 kulit=_k('#4a2b1e',.74,.08,'steel',.5),kulit_merah=_k('#6b2320',.76,.08,'steel',.5),lapis=_k('#7c2a2a',.97,.030,ku=.6),
 macan=_u('leopard.jpg',normal='leopard_n.jpg',kuat=.7,kasar=.92),sutra=_k('#8c1f2c',.55,.030,ku=.3),
 beludru=_k('#7d1626',.97,.030,ku=.3),bulu=dict(jenis='polos',warna='#ffffff',logam=0,kasar=.85,dua=True,warnaTitik=True),
 lubang=dict(jenis='polos',warna='#17120f',logam=0,kasar=1,dua=True),bilah=_b('#cdd0d4',.24,.2),besi=_b('#6f7277',.42,.35),kulit_hitam=_k('#221c1a',.62,.06,'steel',.5))
