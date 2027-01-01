# menyatukan semua bagian, menaruh busur di tangan kiri dan anak panah di tangan kanan, menyusun gerak, menulis model.json
from toolkit import *; from bow import BENTUK
HT=dict(kabuto_puncak=(1,[0,.13,0],0,1),kabuto_sisik=(2,[0,.06,0],0,1),kabuto_dalam=(3,[0,-.02,0],0,1),kabuto_tali=(3,[0,-.02,0],0,1))
b_=np.array(BENTUK); y_=np.linspace(b_[0,0],b_[-1,0],120); tb=cKDTree(np.concatenate([np.stack([0*y_,y_,Cs(b_[:,0],b_[:,1])(y_)],1),np.stack([0*y_,y_,0*y_+b_[0,1]],1)])); masuk=lambda L:np.where((np.abs(L[:,1])<.10)&(L[:,2]>-.10),-1,.030-tb.query(L,distance_upper_bound=.2)[0].clip(0,.2))
rakit('mitanni',('kain.npy','zirah.npy','bahu.npy','bawaan.npy','kepala.npy'),HT,2.,ikut=('tunik','sepatu'),bahu=('bahu',),
 kanan=dict(f='panah.npy',titik=[-.330,-.560,.260],poros=[.34,.10,.94],mata=[0,1.,0],r=.0060,NL=6.),
 kiri=dict(f='busur.npy',masuk=masuk,di=[0,0,-.004],zg=-.004,r=.0130,NS=6.,gps=[[x,y,z] for x in(.28,.32,.36,.40) for y in(-.48,-.54,-.60) for z in(.16,.20,.24,.28)],hadap=15,tegak=2.,xmin=.0,ymaks=.5,siku=0),
 tutup=lambda c,l:(c[:,1]<-.20)&(c[:,1]>-1.10)&(l|~l&(np.abs(c[:,0])<.24)),
 pisah=[('tunik__wol_tunik','tunikdalam__wol_tunik',lambda c,s1:(c[:,1]>-.980)&((c[:,1]<-.235)&(np.abs(c[:,0])<.160)&(s1>.090)|(c[:,1]<-.540)&(np.abs(c[:,0])<.2)|(c[:,1]<-.200)&(np.abs(c[:,0])<.105)))])
