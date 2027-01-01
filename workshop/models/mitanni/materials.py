_k=lambda w,ks=.93,u=.045,t='weave',ku=.5,**o:dict(jenis='anyam',tekstur=t,ubin=u,kuat=ku,warna=w,kasar=ks,dua=True)|o
_b=lambda w,k,ku=.35,**o:dict(jenis='anyam',tekstur='steel',ubin=.16,kuat=ku,warna=w,logam=1,kasar=k,dua=True)|o
_s=lambda p:dict(jenis='ubin',peta=p+'.jpg',normal=p+'_n.jpg',orm=p+'_r.jpg',kuat=.45,logam=1,kasar=1,dua=True)
B=dict(wol_tunik=_k('#d8cba8',.95,.030,ku=.55),wol_lis=_k('#8e2c24',.94,.030,ku=.55),wol_biru=_k('#2d4a78',.94,.030,ku=.55),kulit_sepatu=_k('#6b4428',.74,.06,'cloth',.4),tepi_sepatu=_k('#4a2d1b',.74,.06,'cloth',.4),sol=_k('#35241a',.85,.06,'cloth',.4),
 kulit_alas=_k('#5c3423',.78,.06,'cloth',.35),sisik=_s('scale'),sisik_kecil=_s('scalesmall'),kulit_merah=_k('#8c2c22',.64,.06,'cloth',.4),perunggu_kerah=_b('#b9853f',.42),
 kulit_sabuk=_k('#6a3b22',.66,.06,'cloth',.35),perunggu=_b('#b07c3e',.38),kulit_sarung=_k('#70402a',.66,.06,'cloth',.35),kayu=_k('#4a2f1e',.52,.08,'steel',.35),tulang=_k('#d9ccae',.55,.05,'steel',.2),
 kulit_tabung=_k('#b58a55',.70,.06,'cloth',.35),kulit_gelap=_k('#2c1d14',.85,.06,'cloth',.3),kayu_panah=_k('#b99a66',.62,.05,'steel',.3),bulu=_k('#e6ddc8',.9,.02,ku=.3),kulit_kayu=_k('#8a5c34',.56,.05,'cloth',.3),tali_busur=_k('#d9cfb6',.8,.02,ku=.3))
