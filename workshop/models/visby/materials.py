# bahan paket Visby; hanya memakai tekstur bersama
_k=lambda w,ks=.93,u=.045,t='weave',ku=.5,**o:dict(jenis='anyam',tekstur=t,ubin=u,kuat=ku,warna=w,kasar=ks,dua=True)|o
_p=lambda w,l,k,**o:dict(jenis='polos',warna=w,logam=l,kasar=k)|o
_b=lambda w,k,ku=.35,**o:dict(jenis='anyam',tekstur='steel',ubin=.14,kuat=ku,warna=w,logam=1,kasar=k,dua=True)|o
B=dict(wol_tunik=_k('#8f3a2c',.95,.030,ku=.8),wol_kaus=_k('#5d6874',.95,.030,ku=.8),linen_jaket=_k('#cbbd9c',.95,.030,ku=.6),pinggir=_k('#a8946c',.95,.022,ku=.8),kulit_sepatu=_k('#5a3a24',.76,.10,'steel',.5),sol=_k('#3f281a',.85,.10,'steel',.5),
 rantai=dict(jenis='anyam',tekstur='mail',ubin=.034,kuat=1.3,logam=.9,kasar=.44,warna='#8f9298',dua=True),
 kulit_zirah=_k('#77492b',.66,.13,'steel',.55),kulit_tepi=_k('#5f3820',.72,.10,'steel',.5),tali_kulit=_k('#4d301c',.72,.08,'steel',.5),paku=_b('#8b8d90',.42,.3),besi=_b('#8d9094',.42,.45),besi_gelap=_b('#6d7074',.50,.6),
 besi_topi=_b('#999ca0',.40,.40),lapis=_k('#a8946c',.97,.030,ku=.8),kulit_tangan=_k('#8a6540',.78,.08,'steel',.4),kuningan=_b('#b98f45',.40,.35),
 baja=_b('#c0c3c7',.32,.3),kayu=_k('#a07a4c',.72,.09,'steel',.5),kulit_sarung=_k('#4a2c1a',.66,.10,'steel',.5),kayu_gagang=_k('#6f4a2a',.6,.10,'steel',.4))
