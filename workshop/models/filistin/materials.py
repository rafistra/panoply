_k=lambda w,ks=.93,u=.045,t='weave',ku=.5,**o:dict(jenis='anyam',tekstur=t,ubin=u,kuat=ku,warna=w,kasar=ks,dua=True)|o
_b=lambda w,k,ku=.35,**o:dict(jenis='anyam',tekstur='steel',ubin=.16,kuat=ku,warna=w,logam=1,kasar=k,dua=True)|o
B=dict(linen_rok=_k('#ddd0ad',.94,.024,ku=.5),wol_merah=_k('#93392b',.95,.026,ku=.5),wol_biru=_k('#3f5876',.95,.026,ku=.5),wol_kuning=_k('#c89a45',.94,.026,ku=.5),wol_dalam=_k('#b9a883',.95,.030),
 kulit_korslet=_k('#9a6b45',.78,.05,'cloth',.22),kulit_lis=_k('#532f1e',.74,.06,'cloth',.3),kulit_topi=_k('#7d5436',.80,.05,'cloth',.22),kulit_pita=_k('#6a3a26',.76,.05,'cloth',.25),bilah_luar=_k('#d8c69a',.86,.03,'cloth',.3),bilah_dalam=_k('#b0905c',.88,.03,'cloth',.3),
 perunggu=_b('#c0924c',.44,.35),kulit_perisai=_k('#c9ad7e',.84,.08,'cloth',.22),kayu=_k('#8a633c',.66,.05,'cloth',.25),kayu_papan=_k('#9c7547',.72,.07,'cloth',.3))
