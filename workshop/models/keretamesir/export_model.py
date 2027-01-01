# menyatukan semua bagian, menaruh busur di tangan kiri dan khopesh di tangan kanan, menyusun gerak, menulis model.json
from toolkit import *; from bow import BENTUK
HT=dict(kabuto_atas=(1,[0,.06,0],0,1),kabuto_sisi=(2,[0,-.04,0],0,1))
b_=np.array(BENTUK); y_=np.linspace(b_[0,0],b_[-1,0],120); tb=cKDTree(np.concatenate([np.stack([0*y_,y_,Cs(b_[:,0],b_[:,1])(y_)],1),np.stack([0*y_,y_,0*y_-.208],1)])); masuk=lambda L:np.where((np.abs(L[:,1])<.10)&(L[:,2]>-.10),-1,.030-tb.query(L,distance_upper_bound=.2)[0].clip(0,.2))
rakit('keretamesir',('kain.npy','zirah.npy','bawaan.npy','kepala.npy'),HT,2.,ikut=('tunik',),kaku_lengan={'pelindung':'siku'},
 kanan=dict(f='khopesh.npy',titik=[-.375,-.560,.230],poros=[-.20,.86,.46],mata=[-.30,0,1.],r=.0118,NL=5.),
 kiri=dict(f='busur.npy',masuk=masuk,di=[0,0,-.004],zg=-.004,r=.0130,NS=6.,gps=[[x,y,z] for x in(.26,.30,.34,.38) for y in(-.48,-.54,-.60) for z in(.16,.20,.24,.28)],hadap=15,tegak=2.,xmin=.0,ymaks=.5,siku=0),
 tutup=lambda c,l:(c[:,1]<-.20)&(c[:,1]>-.95)&(l&(c[:,1]>-.330)|~l&(np.abs(c[:,0])<.24)),
 pisah=[('tunik__linen','tunikdalam__linen',lambda c,s1:(c[:,1]>-.780)&((c[:,1]<-.235)&(np.abs(c[:,0])<.160)&(s1>.090)|(c[:,1]<-.540)&(np.abs(c[:,0])<.2)|(c[:,1]<-.200)&(np.abs(c[:,0])<.105)))])
