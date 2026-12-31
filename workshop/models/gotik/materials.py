# bahan paket Gotik; hanya memakai tekstur bersama
_k=lambda w,ks=.93,u=.045,t='weave',ku=.5,**o:dict(jenis='anyam',tekstur=t,ubin=u,kuat=ku,warna=w,kasar=ks,dua=True)|o
_b=lambda w,k,ku=.25,**o:dict(jenis='anyam',tekstur='steel',ubin=.16,kuat=ku,warna=w,logam=1,kasar=k,dua=True)|o
B=dict(wol_celana=_k('#7e2f28',.95,.026,ku=.7),linen_wambais=_k('#b9a987',.95,.028,ku=.6),pinggir=_k('#8d7a58',.95,.022,ku=.8),tali_wambais=_k('#6e2620',.8,.02,ku=.5),
 rantai=dict(jenis='anyam',tekstur='mail',ubin=.034,kuat=1.3,logam=.9,kasar=.44,warna='#8f9298',dua=True),
 baja=_b('#c3c6ca',.33),baja_gelap=_b('#9a9da1',.36,.35),emas=_b('#c99a45',.32,.3),emas_tua=_b('#a87b34',.40,.4),lubang=dict(jenis='polos',warna='#15161a',logam=.3,kasar=.8,dua=True),
 kulit=_k('#4a3222',.74,.08,'steel',.5),lapis=_k('#a8946c',.97,.030,ku=.8),kulit_tangan=_k('#7d5c3c',.80,.08,'steel',.4),
 bilah=_b('#cdd0d4',.24,.2),kulit_gagang=_k('#33241b',.78,.03,'steel',.6),kulit_sarung=_k('#3a281c',.68,.10,'steel',.5))
