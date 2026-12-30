_k=lambda w,ks=.93,u=.045,t='weave',ku=.5,**o:dict(jenis='anyam',tekstur=t,ubin=u,kuat=ku,warna=w,kasar=ks,dua=True)|o
_p=lambda w,l,k,**o:dict(jenis='polos',warna=w,logam=l,kasar=k)|o
_b=lambda w,k,ku=.35,**o:dict(jenis='anyam',tekstur='steel',ubin=.14,kuat=ku,warna=w,logam=1,kasar=k,dua=True)|o
_u=lambda peta,**o:dict(jenis='ubin',peta=peta)|o
_r=dict(jenis='anyam',tekstur='mail',ubin=.032,kuat=1.3,logam=.9,kasar=.44,warna='#8a8c91',dua=True)
B=dict(sutra=_u('silk.jpg',kasar=.62,dua=True),pelisir=_k('#b8862f',.55,.016,ku=.7),pita_bunga=_u('band.jpg',kasar=.6),sutra_celana=_k('#7d1f2f',.55,.030,ku=.35),kulit_sepatu=_k('#6e2a1e',.55,.10,'steel',.4),sulam=_k('#c2923c',.5,.012,ku=.8),sol=_p('#2c1c12',0,.88),
 rantai=_r,rantai_wajik=_u('mail.jpg',warna='#cdcdd0',normal='mail_n.jpg',kuat=1.2,logam=.9,kasar=.42,dua=True),
 pelat_depan=_u('plate_front.jpg',normal='plate_front_n.jpg',kuat=.8,logam=1,kasar=.36),pelat_samping=_u('plate_side.jpg',normal='plate_side_n.jpg',kuat=.8,logam=1,kasar=.36),pelat_lengan=_u('vambrace.jpg',normal='vambrace_n.jpg',kuat=.8,logam=1,kasar=.32),
 kubah_ukir=_u('dome.jpg',normal='dome_n.jpg',kuat=.9,logam=1,kasar=.36),pita_dahi=_u('browband.jpg',normal='browband_n.jpg',kuat=.8,logam=1,kasar=.34),
 besi=_b('#6f7176',.44),baja=_b('#c6c9ce',.25,.2),emas=_p('#d6a648',1,.30),tali_kulit=_k('#5a3520',.66,.10,'steel',.5),
 patka=_k('#8c1c28',.6,.030,ku=.4),selempang=_u('sash.jpg',kasar=.62,dua=True),benang=_p('#c2923c',.2,.55),
 beludru=_k('#74182a',.97,.030,ku=.3),sulam_tangan=_k('#c2923c',.5,.012,ku=.8),lapis=_u('lining.jpg',kasar=.95,dua=True),lubang=_p('#0d0908',0,.95),
 bulu=_p('#15131a',0,.6,dua=True),muka=_u('shield.jpg',kasar=.30),kulit_dalam=_k('#5c3220',.72,.10,'steel',.5),tali_pegangan=_k('#7c1c28',.8,.012,ku=.8),
 rambut=_p('#2a1c14',0,.62,warnaTitik=True),rambut_kepala=_p('#1f1510',0,.62))
