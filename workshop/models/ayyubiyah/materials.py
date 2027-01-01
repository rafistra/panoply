_k=lambda w,ks=.93,u=.045,t='weave',ku=.5,**o:dict(jenis='anyam',tekstur=t,ubin=u,kuat=ku,warna=w,kasar=ks,dua=True)|o
_b=lambda w,k,ku=.35,**o:dict(jenis='anyam',tekstur='steel',ubin=.16,kuat=ku,warna=w,logam=1,kasar=k,dua=True)|o
_r=lambda u,w:dict(jenis='anyam',tekstur='mail',ubin=u,kuat=1.3,logam=.9,kasar=.44,warna=w,dua=True)
_u=lambda peta,**o:dict(jenis='ubin',peta=peta+'.jpg',normal=peta+'_n.jpg',dua=True)|o
B=dict(linen=_k('#d9ceb2',.95,.030),linen_lis=_k('#c9b98f',.95,.026),sutra_lajur=_u('quilt',kuat=.9,kasar=.66,logam=0),kain_lis=_k('#c0923f',.70,.022,ku=.6),tiraz=_u('tiraz',kuat=.6,kasar=.62,logam=0),
 kain_celana=_k('#7c2f2a',.93,.030),kain_dalam=_k('#b9a883',.95,.03),kulit_bot=_k('#3b2a20',.62,.08,'cloth',.3),lis_bot=_k('#8a5a34',.72,.05,'cloth',.3),sol=_k('#2c1f16',.9,.06,'cloth',.3),kulit_lis=_k('#5a3722',.74,.06,'cloth',.3),
 rantai=_r(.034,'#8f9298'),rantai_halus=_r(.030,'#8f9298'),besi_helm=_b('#9aa2ad',.36,.30),kuningan=_b('#cf9f4e',.36,.25),besi=_b('#94979b',.42,.35),perak=_b('#c6c5bf',.38,.25),
 kulit_sabuk=_k('#3a2118',.70,.05,'cloth',.3),kulit_sarung=_k('#6b2a26',.62,.05,'cloth',.25),kulit_gagang=_k('#2c1d15',.66,.03,'cloth',.3),
 rotan=_k('#b98f52',.74,.030,'cloth',.35),katun_merah=_k('#8f2f28',.92,.016,ku=.7),katun_biru=_k('#2f4a72',.92,.016,ku=.7),kayu=_k('#7c5835',.66,.05,'cloth',.25))
