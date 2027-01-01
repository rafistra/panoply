# menyatukan semua bagian, menaruh tombak di tangan kanan, menyusun gerak, menulis model.json
from toolkit import *
HT=dict(kabuto_pita=(1,[0,.09,0],0,1),kabuto_mangkuk=(2,[0,.05,0],0,1),kabuto_dalam=(3,[0,-.005,0],0,1),kabuto_cadar=(4,[0,-.10,0],0,1))
rakit('partia',('kain.npy','kaki.npy','zirah.npy','lengan.npy','bawaan.npy','kepala.npy'),HT,6.,ikut=('tunik','celana','rantai'),lengan=('lengan__',),
 kanan=dict(f='tombak.npy',titik=[-.365,-.480,.200],r=.0155,NL=8.,lantai=True),
 tutup=lambda c,l:(c[:,1]<-.20)&(c[:,1]>-.95)&(l&(c[:,1]>-.370)|~l&(np.abs(c[:,0])<.24)),
 pisah=[('tunik__wol_tunik','tunikdalam__wol_tunik',lambda c,s1:(c[:,1]<-.150)&((np.abs(c[:,0])<.20)|(c[:,1]>-.325)))])
