_k=lambda w,ks=.93,u=.045,t='weave',ku=.5,**o:dict(jenis='anyam',tekstur=t,ubin=u,kuat=ku,warna=w,kasar=ks,dua=True)|o
_b=lambda w,k,ku=.35,**o:dict(jenis='anyam',tekstur='steel',ubin=.16,kuat=ku,warna=w,logam=1,kasar=k,dua=True)|o
B=dict(wol_rok=_k('#cdb98d',.95,.030,ku=.6),wol_lis=_k('#8a3d2a',.95,.026,ku=.6),wol_selempang=_k('#b5643f',.95,.030,ku=.6),wol_dalam=_k('#b9a883',.95,.030),kulit_helm=_k('#7b5133',.78,.05,'cloth',.22),kulit_lis=_k('#472a1a',.74,.06,'cloth',.3),
 perunggu=_b('#b98a4a',.44,.35),kayu=_k('#9c7547',.66,.05,'cloth',.25),kayu_busur=_k('#6e4526',.58,.05,'cloth',.25),tali_busur=_k('#ddd0b0',.80,.02,ku=.4))
