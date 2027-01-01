_k=lambda w,ks=.93,u=.045,t='weave',ku=.5,**o:dict(jenis='anyam',tekstur=t,ubin=u,kuat=ku,warna=w,kasar=ks,dua=True)|o
_b=lambda w,k,ku=.35,**o:dict(jenis='anyam',tekstur='steel',ubin=.16,kuat=ku,warna=w,logam=1,kasar=k,dua=True)|o
B=dict(linen=_k('#e6dfcd',.94,.024,ku=.45),linen_pita=_k('#dccfb2',.94,.020,ku=.55),rambut=_k('#1c1614',.72,.05,'cloth',.5),
 kulit_sarung=_k('#6a3f26',.66,.08,'cloth',.35),kulit_tali=_k('#8a5a36',.78,.05,'cloth',.35),kulit_tepi=_k('#8f3f28',.74,.06,'cloth',.4),kulit_dalam=_k('#b39a78',.86,.12,'steel',.4),
 tembaga=_b('#b8704a',.36,.35),kayu=_k('#a8814f',.66,.05,'cloth',.25),gading=_k('#dccfae',.45,.08,'cloth',.15),kulit_sapi=dict(jenis='ubin',peta='hide.jpg',normal='hide_n.jpg',kuat=.4,logam=0,kasar=.88,dua=True))
