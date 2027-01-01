_k=lambda w,ks=.93,u=.045,t='weave',ku=.5,**o:dict(jenis='anyam',tekstur=t,ubin=u,kuat=ku,warna=w,kasar=ks,dua=True)|o
_b=lambda w,k,ku=.35,**o:dict(jenis='anyam',tekstur='steel',ubin=.16,kuat=ku,warna=w,logam=1,kasar=k,dua=True)|o
_u=lambda peta,**o:dict(jenis='ubin',peta=peta+'.jpg',normal=peta+'_n.jpg',dua=True)|o
B=dict(kain_kemeja=_k('#e9e1cd',.94,.026),lis_kemeja=_k('#d9cfae',.93,.026),kain_dolama=_k('#2c4873',.95,.030,ku=.6),lis_dolama=_k('#1f3558',.85,.022),kain_celana=_k('#2a4468',.95,.030),kain_betis=_k('#b08a58',.95,.028),
 kulit_sepatu=_k('#8f2b22',.62,.08,'cloth',.3),lis_sepatu=_k('#5c1b16',.7,.03,'cloth',.3),sol=_k('#2c1f16',.9,.06,'cloth',.3),
 kain_kusak=_u('sash',kuat=.6,kasar=.85,logam=0),rumbai=_k('#a8342a',.9,.02),kempa=_k('#efeadd',.98,.016,ku=.28),pita_emas=_u('gold_band',orm='gold_band_r.jpg',kuat=.7,logam=1,kasar=1),benang_emas=_b('#cfa04e',.45,.2),emas=_b('#d6a64e',.30,.15),
 batu_merah=dict(jenis='anyam',tekstur='cloth',ubin=.2,kuat=.05,warna='#8a1020',kasar=.15,dua=True),batu_biru=dict(jenis='anyam',tekstur='cloth',ubin=.2,kuat=.05,warna='#2a8f93',kasar=.25,dua=True),bulu=_k('#f3f0e6',.95,.02,ku=.3),
 besi=_b('#8d9096',.42,.35),laras=_b('#5f6268',.40,.35),lubang=_k('#0b0b0b',1.,.05),kuningan=_b('#c99c50',.36,.25),kayu=_k('#6a3f22',.62,.09,'cloth',.35),kayu_gagang=_k('#4a2b18',.6,.06,'cloth',.3),tanduk=_k('#3a2a1e',.38,.10,'cloth',.2),
 kulit_sabuk=_k('#4b2a1b',.72,.05,'cloth',.3),kulit_sarung=_k('#23211f',.58,.05,'cloth',.25),kulit_gagang=_k('#2c1d15',.66,.03,'cloth',.3),kulit_kantong=_k('#6b3f25',.72,.06,'cloth',.3),sumbu=_k('#c9b78c',.96,.012,ku=.7))
