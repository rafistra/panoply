# bahan paket Dendra; hanya memakai tekstur bersama
_k=lambda w,ks=.93,u=.045,t='weave',ku=.5,**o:dict(jenis='anyam',tekstur=t,ubin=u,kuat=ku,warna=w,kasar=ks,dua=True)|o
_p=lambda w,l,k,**o:dict(jenis='polos',warna=w,logam=l,kasar=k)|o
_b=lambda w,k,ku=.35,**o:dict(jenis='anyam',tekstur='steel',ubin=.16,kuat=ku,warna=w,logam=1,kasar=k,dua=True)|o
B=dict(linen=_k('#ddd5c0',.95,.026,ku=.7),pinggir=_k('#7a3b2c',.95,.022,ku=.8),linen_balut=_k('#d3c9b1',.95,.022,ku=.8),kulit_sepatu=_k('#6b4427',.74,.10,'steel',.5),sol=_k('#4b2f1c',.85,.10,'steel',.5),tali_kulit=_k('#5a3820',.74,.08,'steel',.5),
 perunggu=_b('#b98246',.36,.28),perunggu_tua=_b('#8d6233',.44,.45),kelim=_k('#5e3b22',.80,.10,'steel',.6),lubang=_p('#2a1c12',0,.9),
 taring=_p('#e6d9ba',0,.42,warnaTitik=True),topi=_k('#6a4a2e',.90,.05,'steel',.7),tali_topi=_k('#4c3220',.85,.05,'steel',.5),flanel=_k('#a8946c',.97,.030,ku=.8),
 bilah=_b('#c08a4b',.30,.25),emas=_b('#e0b24c',.26,.22),gading=_p('#e4d6b4',0,.40),kayu_gagang=_k('#5d3d24',.55,.10,'steel',.4))
