# tombak bermata daun dan perisai anyaman bundar -> tombak.npy, perisai.npy
from toolkit import *
K=Kaku(); tombak_lengkap(K,-1.115,.560,.315,.0125,'bugis',lilit=((.500,7),(-.30,5)),bentuk=((0,.06,.13,.30,.72,1),(.0080,.0085,.0170,.0245,.0150,.0006)),tebal=.0072); simpan('tombak.npy',{n:x[:3] for n,x in K.hasil().items()}); al=np.concatenate([x[0] for x in K.hasil().values()]); print('tombak cm',round(np.ptp(al[:,1])*100,1))
KS=Kaku(); perisai_bundar(KS,.350,.0085,lambda r:.018*np.exp(-(np.asarray(r)/.075)**2)-.055*(np.asarray(r)/.35)**2,'anyaman','anyaman_dalam','tepi_rotan',rt=.0085,HG=-.046)
simpan('perisai.npy',{n:(x[:4] if n.endswith('__anyaman') else x[:3]) for n,x in KS.hasil().items()}); jumlah(KS.hasil())
