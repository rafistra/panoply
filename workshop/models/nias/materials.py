# bahan paket Nias
_k=lambda w,ks=.93,u=.045,t='weave',ku=.5,**o:dict(jenis='anyam',tekstur=t,ubin=u,kuat=ku,warna=w,kasar=ks,dua=True)|o
_b=lambda w,k,ku=.25,**o:dict(jenis='anyam',tekstur='steel',ubin=.16,kuat=ku,warna=w,logam=1,kasar=k,dua=True)|o
_u=lambda peta,**o:dict(jenis='ubin',peta=peta,dua=True)|o
_p=lambda w,l,k,**o:dict(jenis='polos',warna=w,logam=l,kasar=k)|o
B=dict(tenun=_u('sash.jpg',kasar=.93),kain_merah=_k('#7a2420',.94,.026,ku=.7),kain_hitam=_k('#26211f',.94,.026,ku=.6),pinggir=_u('cuff.jpg',kasar=.92),pinggir_kuning=_k('#b98a33',.92,.018,ku=.7),
 seng_kuning=_b('#bd9440',.60,.5,logam=.38),seng_hitam=_b('#2b2826',.62,.4,logam=.4),lapis_gelap=_k('#2a231d',.95,.05,'steel',.5),
 seng=_b('#cfcabb',.40,.4,logam=.9),besi=_b('#77777a',.46,.45),baja=_b('#b9bcc0',.32,.3),kuningan=_b('#c39a48',.36,.3),tembaga=_b('#a8663f',.40,.35),
 tempurung=_p('#1d1613',0,.34),rotan=_k('#8d6a3c',.80,.03,'steel',.5),kayu=_u('wood.jpg',kasar=.70),kayu_gelap=_k('#3a261a',.52,.09,'steel',.5),
 taring=_p('#ded0ab',0,.42),kerang=_p('#e6dfcf',0,.38),rambut=_p('#1b1513',0,.75),tali=_k('#5d4327',.88,.02,'steel',.6))
