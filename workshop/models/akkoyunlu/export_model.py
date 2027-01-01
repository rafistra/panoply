# menyatukan semua bagian, menaruh perisai di tangan kiri dan gada di tangan kanan, menyusun gerak, menulis model.json
from toolkit import *; from shield import RP,ZG,zf
HT=dict(kabuto_hidung=(1,[0,.04,.08],0,1),kabuto_mangkuk=(2,[0,.06,0],0,1),kabuto_dalam=(3,[0,-.005,0],0,1),kabuto_tirai=(4,[0,-.10,0],0,1))
m0=masuk_bundar(RP,zf,.0100); masuk=lambda L:np.where((np.hypot(L[:,0],L[:,2]-ZG)<.055)&(np.abs(L[:,1])<.085),np.maximum(m0(L),.014-np.hypot(L[:,0],L[:,2]-ZG)),m0(L))
_f=u_(P['elbow']-P['shoulder']); atas_siku=lambda c:(np.stack([np.abs(c[:,0]),c[:,1],c[:,2]],1)-P['elbow'])@_f      # jarak dari siku, negatif = di atasnya
rakit('akkoyunlu',('kain.npy','kaki.npy','zirah.npy','lengan.npy','bawaan.npy','kepala.npy'),HT,5.,ikut=('kemeja','celana','jubah','rantai'),kaku_lengan={'lengan__':'siku'},
 kiri=dict(f='perisai.npy',masuk=masuk,di=[0,0,ZG],zg=ZG,r=.0105,NS=7.,gps=[[x,y,z] for x in(.30,.34,.38,.42) for y in(-.42,-.47,-.52) for z in(.24,.28,.32,.36)],hadap=45,tegak=4.,xmin=.27,ymaks=-.44),
 kanan=dict(f='gada.npy',titik=[-.375,-.560,.230],poros=[-.22,.86,.44],mata=[-.30,0,1.],r=.0124,NL=8.),
 tutup=lambda c,l:(c[:,1]<-.20)&(c[:,1]>-1.00)&(l&(c[:,1]>-.620)|~l&(np.abs(c[:,0])<.24)),
 pisah=[('kemeja__kain_kemeja','kemejadalam__kain_kemeja',lambda c,s1:(c[:,1]<-.150)&((np.abs(c[:,0])<.20)|(atas_siku(c)<-.022))),('jubah__brokat','jubahdalam__brokat',lambda c,s1:(c[:,1]<-.150)&(c[:,1]>-.880)&((np.abs(c[:,0])<.20)|(c[:,1]>-.250)))])
