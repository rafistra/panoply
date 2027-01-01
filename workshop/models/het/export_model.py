# menyatukan semua bagian, menaruh perisai di tangan kiri dan tombak di tangan kanan, menyusun gerak, menulis model.json
from toolkit import *; from shield import tepi,zf
HT=dict(kabuto_pita=(1,[0,.16,-.03],0,1),kabuto_mangkuk=(2,[0,.05,0],0,1),kabuto_dalam=(3,[0,-.04,0],0,1),kabuto_pipi=(4,[0,-.10,.04],0,1),kabuto_tengkuk=(5,[0,-.10,-.06],0,1)); PP=Papan(tepi(),zf,.042)
rakit('het',('kain.npy','zirah.npy','bahu.npy','bawaan.npy','kepala.npy'),HT,2.,ikut=('tunik','bot'),bahu=('bahu',),
 kanan=dict(f='tombak.npy',titik=[-.400,-.560,.200],r=.0124,NL=6.,lantai=True),
 kiri=dict(f='perisai.npy',masuk=PP.masuk(),di=[0,0,-.012],zg=-.012,r=.0125,NS=5.,gps=[[x,y,z] for x in(.30,.34,.38,.42) for y in(-.58,-.64) for z in(.14,.18,.22,.26)],hadap=66,tegak=5.,xmin=.24,ymaks=-.56),
 tutup=lambda c,l:(c[:,1]<-.20)&(c[:,1]>-1.18)&(l&(c[:,1]>-.380)|~l&(np.abs(c[:,0])<.24)),
 pisah=[('tunik__wol_tunik','tunikdalam__wol_tunik',lambda c,s1:(c[:,1]>-.960)&((c[:,1]<-.235)&(np.abs(c[:,0])<.160)&(s1>.090)|(c[:,1]<-.540)&(np.abs(c[:,0])<.2)|(c[:,1]<-.200)&(np.abs(c[:,0])<.105)))])
