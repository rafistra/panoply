# kain: jubah merah berkerah bulat sampai lutut, celana putih lebar yang diikat di bawah lutut, sepatu bot hitam di dalam celana -> kain.npy, luar_*.npz
from toolkit import *
print('lutut',round(yK,3),'mata kaki',round(yA,3),'lantai',round(yF,3))
jubah(kelim=-1.120,kerah='bulat',mekar=.022,gelombang=.0170,pita=.024,longgar=.002,kelim_pita=.030,lengan=lambda s,a,no:.0040*bump(s,-.28,.04,.12,.08)+.0016*(1+np.sin(s*74+1.4*no+a*2))*bump(s,-.3,.10,.08,.08))
celana(gembung=.020,ikat=yK-.085,bawah=yA+.040,mekar=.026,kerut=.0055,pita='tali_celana')
bot(atas=yA+.085,ujung_naik=.006,longgar=.0020,celana_masuk=False,lis=None)
simpan_kain()
