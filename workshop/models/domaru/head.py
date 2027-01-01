from toolkit import *      # helm 42 bidang berusuk emas, kuwagata lebar dan rendah -> helm.npy
H=Helm(ax=.110,azf=.124,azb=.126,yp=.186); H.mangkuk(42,rusuk_bahan='emas',rusuk=.0026); H.lubang(); H.ikat(); H.visor('kulit_motif','emas'); H.leher(lambda k,nm,S,n,r:sisik(k,nm,S,n,r,'odoshi_nila',nu=49,mimi='tali_belang',hishi=('tali_merah',2)),4,lebar=.222,turun=.082,buka_=60,belakang=.012,depan=.168); H.sayap('kulit_motif',w=.054,p=.074); H.dalam(); H.dagu(titik({'m':MANEKIN['manekin']},.003),'tali_asagi',.0042); H.kuwagata(tinggi=.235,bentang=.118,lebar=.025)
agemaki(H.K,'kabuto_shikoro__tali_merah',H.B(np.pi,W(16),.006),[0,.1,-1.],.034,.0034)
D=H.hasil(); simpan('helm.npy',D); jumlah(D)
