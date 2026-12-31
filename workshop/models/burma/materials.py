# bahan paket Burma. Warna mengikuti satu halaman manuskrip istana sekitar 1880 (V&A IM.320-1924)
_k=lambda w,ks=.93,u=.045,t='weave',ku=.5,**o:dict(jenis='anyam',tekstur=t,ubin=u,kuat=ku,warna=w,kasar=ks,dua=True)|o
_p=lambda w,l,k,**o:dict(jenis='polos',warna=w,logam=l,kasar=k)|o
_u=lambda peta,**o:dict(jenis='ubin',peta=peta)|o
B=dict(kain_kotak=_u('pahsoe.jpg',kasar=.85,dua=True),beludru_merah=_k('#a3201f',.95,.020,ku=.4),beludru_hijau=_k('#17452f',.95,.020,ku=.4),payet=_u('sequin.jpg',kasar=.55,dua=True),tepi_hijau=_k('#123a2a',.9,.012,ku=.5),sutra=_k('#d08d92',.6,.020,ku=.3),
 selendang=_u('sash.jpg',kasar=.7,dua=True),emas=_p('#d3a13a',1,.30),emas_pernis=_p('#d9a83c',.85,.36),rantai=_p('#d8aa45',1,.32),permata=_p('#8f1d22',.1,.25),permata_hijau=_p('#1e5d47',.1,.25),garis_emas=_p('#cfa044',1,.45),
 gading=_p('#e4d6b4',0,.42),perak=_p('#b9b7b0',1,.32),sarung_kulit=_k('#6b3a1c',.55,.08,'steel',.4),lilit_hitam=_p('#231812',0,.6),tali_hijau=_k('#3f7a35',.85,.008,ku=.8))
