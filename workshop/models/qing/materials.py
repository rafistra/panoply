_k=lambda w,ks=.93,u=.045,t='weave',ku=.5,**o:dict(jenis='anyam',tekstur=t,ubin=u,kuat=ku,warna=w,kasar=ks,dua=True)|o
_p=lambda w,l,k,**o:dict(jenis='polos',warna=w,logam=l,kasar=k)|o
B=dict(kain_jubah=_k('#26324d',.92,.040,ku=.42),kain_kerah=_k('#1d2438',.92,.03,ku=.45),kain_celana=_k('#3a4358',.94,.045,ku=.42),kain_biru=_k('#56779e',.92,.035,ku=.42),
 kulit_bot=_k('#1e1c1d',.88,.030,ku=.42),lis_bot=_k('#15130f',.85,.03,ku=.4),sol=_p('#d8cfb9',0,.92),
 kain_kuning=_k('#d9a521',.62,.016,ku=.24),kain_lis=_k('#a3291d',.66,.016,ku=.26),paku_putih=_p('#c9ccc8',1,.30),
 tali_hitam=_k('#1c1817',.78,.02,'cloth',.4),kulit_hitam=_k('#241d1a',.56,.09,'cloth',.3),kulit_hijau=_k('#23493a',.52,.030,'cloth',.55),lak_hitam=_p('#15110f',0,.24),
 kuningan=_p('#c39a4b',1,.34),besi=_p('#74777a',1,.42),rambut_hitam=_k('#17130f',.85,.010,ku=.9),
 tali_biru=_k('#2c4f86',.85,.010,ku=.8),tali_merah=_k('#9a2a1e',.85,.010,ku=.7),kayu=_k('#c0a06c',.68,.05,'cloth',.2),bulu=_k('#d8d2c3',.95,.012,ku=.4,dua=True),
 tanduk=_p('#1f1a17',0,.28),kulit_kayu=_k('#8a5a30',.62,.05,'cloth',.3),senar=_k('#cdbd98',.8,.01))
