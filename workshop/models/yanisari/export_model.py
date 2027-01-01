# menyatukan semua bagian, menaruh senapan sumbu di tangan kanan, menyusun gerak, menulis model.json
from toolkit import *
HT=dict(kabuto_bulu=(1,[0,.10,.02],0,1),kabuto_tabung=(2,[0,.02,.10],0,1),kabuto_pita=(3,[0,-.07,.03],0,1),kabuto_bork=(4,[0,.03,0],0,1))
rakit('yanisari',('kain.npy','bawaan.npy','kepala.npy'),HT,5.,ikut=('kemeja','celana','betis','dolama__kain','dolama__lis'),
 kanan=dict(f='tufek.npy',titik=[-.345,-.600,.215],r=.0185,NL=7.,lantai=True),
 tutup=lambda c,l:(c[:,1]<-.20)&(c[:,1]>-1.05)&(l&(c[:,1]>-.620)|~l&(np.abs(c[:,0])<.24)),
 pisah=[('kemeja__kain_kemeja','kemejadalam__kain_kemeja',lambda c,s1:(c[:,1]<-.170)&((np.abs(c[:,0])<.20)|(c[:,1]>-.345)))])
