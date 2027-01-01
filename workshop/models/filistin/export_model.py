# menyatukan semua bagian, menaruh perisai di tangan kiri dan pedang di tangan kanan, menyusun gerak, menulis model.json
from toolkit import *; from shield import RP,ZG,zf
HT=dict(kabuto_mahkota=(1,[0,.10,0],0,1),kabuto_pita=(2,[0,.03,0],0,1),kabuto_topi=(3,[0,-.02,0],0,1),kabuto_tali=(4,[0,-.11,.02],0,1),kabuto_tengkuk=(4,[0,-.09,-.06],0,1))
m0=masuk_bundar(RP,zf,.0100); masuk=lambda L:np.where((np.hypot(L[:,0],L[:,2]-ZG)<.045)&(np.abs(L[:,1])<.32),np.maximum(m0(L),.018-np.hypot(L[:,0],L[:,2]-ZG)),m0(L))
rakit('filistin',('kain.npy','zirah.npy','kepala.npy'),HT,2.,ikut=(),sikap=(16,11),
 kanan=dict(f='pedang.npy',titik=[-.375,-.590,.220],poros=[-.20,.86,.46],mata=[-.30,0,1.],r=.0125,NL=4.),
 kiri=dict(f='perisai.npy',masuk=masuk,di=[0,0,ZG],zg=ZG,r=.0130,NS=3.,gps=[[x,y,z] for x in(.30,.34,.38,.42) for y in(-.50,-.55,-.60) for z in(.14,.18,.22,.26)],hadap=62,tegak=4.,xmin=.24))
