# menyatukan semua bagian, menaruh perisai di tangan kiri dan tombak di tangan kanan, menyusun gerak, menulis model.json
from toolkit import *; from shield import RP,ZG,zf
HT=dict(kabuto_atas=(1,[0,.06,0],0,1),kabuto_sisi=(2,[0,-.04,0],0,1))
m0=masuk_bundar(RP,zf,.0080); masuk=lambda L:np.where((np.hypot(L[:,0],L[:,2]-ZG)<.055)&(np.abs(L[:,1])<.085),np.maximum(m0(L),.014-np.hypot(L[:,0],L[:,2]-ZG)),m0(L))
rakit('palmyra',('kain.npy','rumbai.npy','zirah.npy','bahu.npy','mantel.npy','bawaan.npy','kepala.npy'),HT,6.,ikut=('tunik','celana'),bahu=('bahu__',),
 kanan=dict(f='tombak.npy',titik=[-.355,-.470,.190],r=.0125,NL=8.,lantai=True),
 kiri=dict(f='perisai.npy',masuk=masuk,di=[0,0,ZG],zg=ZG,r=.0105,NS=7.,gps=[[x,y,z] for x in(.28,.32,.36,.40) for y in(-.42,-.47,-.52) for z in(.24,.28,.32,.36)],hadap=45,tegak=4.,xmin=.26,ymaks=-.44),
 tutup=lambda c,l:(c[:,1]<-.20)&(c[:,1]>-.98)&(l&(c[:,1]>-.370)|~l&(np.abs(c[:,0])<.24)),
 pisah=[('tunik__wol_tunik','tunikdalam__wol_tunik',lambda c,s1:(c[:,1]>-.700)&((c[:,1]<-.235)&(np.abs(c[:,0])<.168)&(s1>.090)|(c[:,1]<-.540)&(np.abs(c[:,0])<.2)|(c[:,1]<-.200)&(np.abs(c[:,0])<.110)))])
