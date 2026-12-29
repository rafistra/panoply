# lihat cepat: python3 coba.py <id sementara> <berkas lapis...>  -> page/paket/<id>  (tiap jala = grup sendiri)
from bantu import *
id_=sys.argv[1]; D={}
for f in sys.argv[2:]: D.update(muat_lapis(f))
G=sorted({'helm' if n.startswith('kabuto') else n.split('__')[0] for n in D}); BH=json.load(open(SIM+('../norman/' if 'norman' in id_ else '')+'bahan.json'))
HT={n.split('__')[0]:(1,[0,.1,0],0,1) for n in D if n.startswith('kabuto')}; ekspor(id_,D,{},HT,[],{})
json.dump(dict(id=id_,nama='c',tahun=1300,tempat='x',peta=dict(w='eropa',x='x'),pembuka='',bahan=BH,urut=G,datang={n:[0,.2,.1,1.1] for n in G},ruang=[[0,.45,.2]],langkah=[dict(nama=str(i),petak=0,teks='',kenapa='',tombol='',keyakinan='terbukti') for i in range(len(G))],bongkar=[],bagian=[],sumber=[],inventaris=[dict(id='p',kat='zirah',nama='P',jala='.',az=.3,el=.1)]),open(f'{AKAR}/page/paket/{id_}/zirah.json','w'))
