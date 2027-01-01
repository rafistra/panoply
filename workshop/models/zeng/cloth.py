# kain: jubah sutra sampai lutut dengan pita bermotif, celana merah lebar, sepatu kain -> kain.npy, luar_*.npz
from toolkit import *
jubah(kelim=-1.190,kerah='silang',mekar=.040,gelombang=.0190,pita=.034,longgar=.004,kelim_pita=.040,leher=-.002,lengan=lambda s,a,no:.0030*bump(s,-.30,.10,.06,.06)+.0014*(1+np.sin(s*80+1.4*no+a*2))*bump(s,-.16,.12,.06,.08))
celana(gembung=.022,bawah=-1.545,mekar=.006)
sepatu(mulut=-1.515)
simpan_kain()
