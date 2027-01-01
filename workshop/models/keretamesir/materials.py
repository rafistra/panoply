_k=lambda w,ks=.93,u=.045,t='weave',ku=.5,**o:dict(jenis='anyam',tekstur=t,ubin=u,kuat=ku,warna=w,kasar=ks,dua=True)|o
_b=lambda w,k,ku=.35,**o:dict(jenis='anyam',tekstur='steel',ubin=.16,kuat=ku,warna=w,logam=1,kasar=k,dua=True)|o
_s=lambda p:dict(jenis='ubin',peta=p+'.jpg',normal=p+'_n.jpg',orm=p+'_r.jpg',kuat=.45,logam=1,kasar=1,dua=True)
B=dict(linen=_k('#e9e3d3',.94,.022,ku=.45),linen_pita=_k('#dfd5bd',.94,.020,ku=.55),anyaman=_k('#b89a62',.92,.030,ku=.8),tali_daun=_k('#a5854d',.9,.03,ku=.6),
 kulit_alas=_k('#6f241c',.72,.06,'cloth',.35),sisik_merah=_s('scalered'),sisik_hijau=_s('scalegreen'),kulit_merah=_k('#64201a',.62,.06,'cloth',.4),kulit_kerah=_k('#a5402c',.60,.06,'cloth',.35),
 pita_hias=dict(jenis='ubin',peta='band.jpg',normal='band_n.jpg',kuat=.4,logam=0,kasar=.72,dua=True),tali_kulit=_k('#c9a878',.74,.05,'cloth',.35),rambut=_k('#1a1513',.70,.05,'cloth',.5),
 kulit_sabuk=_k('#9a3a2a',.66,.06,'cloth',.35),kulit_gelang=_k('#b98a58',.70,.06,'cloth',.35),perunggu=_b('#a9763f',.38,.35),kayu_gelap=_k('#35231a',.50,.08,'steel',.35),kulit_kayu=_k('#a67a48',.58,.05,'cloth',.3),pita_busur=_k('#c4a468',.6,.04,'cloth',.3),tali_busur=_k('#d9cfb6',.8,.02,ku=.3))
