_k=lambda w,ks=.93,u=.045,t='weave',ku=.5,**o:dict(jenis='anyam',tekstur=t,ubin=u,kuat=ku,warna=w,kasar=ks,dua=True)|o
_p=lambda w,l,k,**o:dict(jenis='polos',warna=w,logam=l,kasar=k)|o
_u=lambda peta,**o:dict(jenis='ubin',peta=peta+'.jpg',normal=peta+'_n.jpg',orm=peta+'_r.jpg',kuat=.35,logam=1,kasar=1,dua=True)|o
B=dict(kain_baju=_k('#1f2a44',.93,.045,ku=.46),kain_kerah=_k('#161c2c',.92,.03,ku=.45),kain_celana=_k('#b9ad92',.94,.045,ku=.42),kain_pembebat=_k('#8b7f6a',.97,.07,ku=.7),tali_kain=_k('#5a3a26',.9,.015,ku=.6),
 kain_lutut=_k('#23242c',.94,.04,ku=.5),kain_putih=_k('#d8cdb2',.93,.012,ku=.5),jerami=_k('#a88b54',.95,.022,ku=.9),tali_jerami=_k('#9a7d48',.95,.010,ku=.9),
 lak_dada=_u('chest'),lak_bingkai=_u('panel'),lak_sisik=_u('scale'),lak_tepi=_u('hem'),lak_lengan=_u('armguard'),lak_merah=_p('#8e2416',0,.34),lak_hitam=_p('#1a1716',0,.30),
 tali_kulit=_k('#c9b68f',.80,.02,'cloth',.35),kulit_dalam=_k('#6b5236',.85,.08,'cloth',.3),kulit_cokelat=_k('#4f3524',.72,.06,'cloth',.35),tulang=_p('#e2d8c0',0,.48),
 kain_serban=_k('#20232e',.94,.03,ku=.55),perak=_p('#c4c1b8',1,.34),koral=_p('#b23a28',0,.34),ambar=_p('#d09a2c',0,.24),tali_hitam=_p('#1d1a18',0,.8),
 kayu=_k('#7a5636',.66,.05,'cloth',.25),besi=_p('#5e6062',1,.48),baja=_p('#b2b6b9',1,.30))
