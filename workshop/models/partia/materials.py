_k=lambda w,ks=.93,u=.045,t='weave',ku=.5,**o:dict(jenis='anyam',tekstur=t,ubin=u,kuat=ku,warna=w,kasar=ks,dua=True)|o
_b=lambda w,k,ku=.35,**o:dict(jenis='anyam',tekstur='steel',ubin=.16,kuat=ku,warna=w,logam=1,kasar=k,dua=True)|o
_r=lambda u,w:dict(jenis='anyam',tekstur='mail',ubin=u,kuat=1.3,logam=.9,kasar=.44,warna=w,dua=True)
B=dict(wol_tunik=_k('#8d3b2e',.94,.026),wol_lis=_k('#d2a557',.94,.026),wol_celana=_k('#47566b',.95,.028),kain_dalam=_k('#b9a883',.95,.03),
 kulit_sepatu=_k('#7a4a2b',.72,.06,'cloth',.3),kulit_lis=_k('#4b2a1b',.74,.06,'cloth',.3),sol=_k('#3a2a1e',.9,.06,'cloth',.3),kulit_dalam=_k('#6b3a26',.80,.05,'cloth',.3),tali_lempeng=_k('#a8452f',.84,.03,'cloth',.3),
 rantai=_r(.034,'#8f9298'),rantai_halus=_r(.030,'#8f9298'),lempeng=_b('#a7abb0',.40,.32),besi_ruas=_b('#a2a6ab',.40,.32),besi_lis=_b('#85888d',.44,.30),besi_helm=_b('#a2a6ab',.38,.32),besi_pita=_b('#8b8e93',.42,.32),besi=_b('#9a9c9e',.42,.35),perunggu=_b('#c0924c',.44,.35),
 kulit_sabuk=_k('#5a3220',.74,.05,'cloth',.3),kulit_sarung=_k('#6e2b26',.66,.05,'cloth',.25),kayu=_k('#8a633c',.66,.05,'cloth',.25),kayu_gagang=_k('#4e3320',.6,.05,'cloth',.25))
