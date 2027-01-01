# menyatukan semua bagian, menaruh perisai di tangan kiri dan tombak di tangan kanan, menyusun gerak, menulis model.json
from toolkit import *; from shield import RP,ZG,zf
HT=dict(kabuto_pita=(1,[0,.09,0],0,1),kabuto_hidung=(1,[0,.03,.06],0,1),kabuto_mangkuk=(2,[0,.05,0],0,1),kabuto_dalam=(3,[0,-.005,0],0,1),kabuto_tudung=(4,[0,-.10,0],0,1))
m0=masuk_bundar(RP,zf,.0060); masuk=lambda L:np.where((np.hypot(L[:,0],L[:,2]-ZG)<.055)&(np.abs(L[:,1])<.085),np.maximum(m0(L),.014-np.hypot(L[:,0],L[:,2]-ZG)),m0(L))
rakit('ayyubiyah',('kain.npy','zirah.npy','bawaan.npy','kepala.npy'),HT,5.,ikut=('tunik','celana','rantai','kazaghand','lenganpita'),
 kiri=dict(f='perisai.npy',masuk=masuk,di=[0,0,ZG],zg=ZG,r=.0105,NS=7.,gps=[[x,y,z] for x in(.30,.34,.38,.42) for y in(-.42,-.47,-.52) for z in(.24,.28,.32,.36)],hadap=45,tegak=4.,xmin=.27,ymaks=-.44),
 kanan=dict(f='tombak.npy',titik=[-.390,-.480,.200],r=.0150,NL=8.,lantai=True),
 tutup=lambda c,l:(c[:,1]<-.20)&(c[:,1]>-1.00)&(l&(c[:,1]>-.620)|~l&(np.abs(c[:,0])<.24)),
 pisah=[('tunik__linen','tunikdalam__linen',lambda c,s1:c[:,1]<-.150)])
