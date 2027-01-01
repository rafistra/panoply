_k=lambda w,ks=.93,u=.045,t='weave',ku=.5,**o:dict(jenis='anyam',tekstur=t,ubin=u,kuat=ku,warna=w,kasar=ks,dua=True)|o
_b=lambda w,k,ku=.35,**o:dict(jenis='anyam',tekstur='steel',ubin=.16,kuat=ku,warna=w,logam=1,kasar=k,dua=True)|o
B=dict(wol_rok=_k('#d2c094',.95,.030,ku=.6),wol_pita=_k('#b79a66',.94,.026,ku=.6),kulit_mantel=_k('#7a4b2b',.82,.05,'cloth',.25),kulit_lis=_k('#4d2c19',.74,.06,'cloth',.4),
 tembaga=_b('#b8704a',.40,.35),tembaga_bintik=_b('#b8704a',.48,.35),tembaga_helm=_b('#b56c46',.40,.35),kulit_dalam=_k('#8a6444',.84,.06,'cloth',.35),kayu=_k('#9c7547',.66,.05,'cloth',.25))
