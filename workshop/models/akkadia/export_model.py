# menyatukan semua bagian, menaruh busur di tangan kiri dan kapak di tangan kanan, menyusun gerak, menulis model.json
from toolkit import *; from bow import BENTUK,TALI
HT=dict(kabuto_mangkuk=(1,[0,.10,0],0,1),kabuto_pita=(2,[0,.04,0],0,1),kabuto_dalam=(3,[0,-.02,0],0,1),kabuto_tali=(4,[0,-.10,.02],0,1),kabuto_tengkuk=(4,[0,-.08,-.06],0,1))
b_=np.array(BENTUK); y_=np.linspace(b_[0,0],b_[-1,0],120); tb=cKDTree(np.concatenate([np.stack([0*y_,y_,np.interp(y_,b_[:,0],b_[:,1])],1),np.stack([0*y_,y_,0*y_+TALI],1)])); masuk=lambda L:np.where((np.abs(L[:,1])<.10)&(L[:,2]>-.10),-1,.030-tb.query(L,distance_upper_bound=.2)[0].clip(0,.2))
rakit('akkadia',('kain.npy','kepala.npy'),HT,1.,ikut=('selempang',),sikap=(14,9),
 kanan=dict(f='kapak.npy',titik=[-.375,-.560,.230],poros=[-.16,.90,.40],mata=[-.30,0,1.],r=.0120,NL=4.),
 kiri=dict(f='busur.npy',masuk=masuk,di=[0,0,.004],zg=.004,r=.0135,NS=3.,gps=[[x,y,z] for x in(.28,.32,.36,.40) for y in(-.50,-.56,-.62) for z in(.16,.20,.24,.28)],hadap=15,tegak=2.,xmin=.0,ymaks=.5,siku=0))
