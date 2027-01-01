_k=lambda w,ks=.93,u=.045,t='weave',ku=.5,**o:dict(jenis='anyam',tekstur=t,ubin=u,kuat=ku,warna=w,kasar=ks,dua=True)|o
_b=lambda w,k,ku=.35,**o:dict(jenis='anyam',tekstur='steel',ubin=.16,kuat=ku,warna=w,logam=1,kasar=k,dua=True)|o
_r=lambda u,w:dict(jenis='anyam',tekstur='mail',ubin=u,kuat=1.3,logam=.9,kasar=.44,warna=w,dua=True)
_u=lambda peta,**o:dict(jenis='ubin',peta=peta+'.jpg',normal=peta+'_n.jpg',dua=True)|o
_l=lambda peta,**o:_u(peta,orm=peta+'_r.jpg',kuat=.7,logam=1,kasar=1)|o
B=dict(kain_kemeja=_k('#6fa3a0',.92,.026),lis_kemeja=_k('#d9cfae',.93,.026),brokat=_u('brocade',kuat=.5,kasar=.70,logam=0),kain_lis=_k('#2f4a72',.80,.022,ku=.6),kain_celana=_k('#2f3c5c',.93,.030),kain_dalam=_k('#8f3a2c',.93,.03),
 kulit_bot=_k('#7a2a22',.60,.08,'cloth',.3),lis_bot=_k('#c2923c',.7,.03,'cloth',.3),sol=_k('#2c1f16',.9,.06,'cloth',.3),kulit_lis=_k('#4b2a1b',.74,.06,'cloth',.3),
 rantai=_r(.034,'#8f9298'),rantai_halus=_r(.028,'#8f9298'),lempeng=_l('plate'),pita_ukir=_l('band'),baja_ukir=_l('steel_engraved'),baja_helm=_b('#a9adb3',.33,.28),kuningan=_b('#cf9f4e',.36,.25),perak=_b('#c6c5bf',.38,.25),
 kulit_sabuk=_k('#3a2118',.70,.05,'cloth',.3),kulit_sarung=_k('#23231f',.58,.05,'cloth',.25),kulit_gagang=_k('#2c1d15',.66,.03,'cloth',.3),sutra=_u('shield',kuat=.7,kasar=.66,logam=0))
