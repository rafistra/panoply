# menyatukan semua bagian, menaruh perisai di tangan kiri dan tombak di tangan kanan, menyusun gerak, menulis model.json
from toolkit import *; from shield import RP,zf,XG,XS,ZG
HT=dict(kabuto_lambang=(1,[0,0,.13],0,1),kabuto_garis=(2,[0,-.07,0],0,1),kabuto_mangkuk=(3,[0,.07,0],0,1),kabuto_dalam=(4,[0,-.01,0],0,1))
m0=masuk_bundar(RP,zf,.0040)
rakit('urartu',('kain.npy','zirah.npy','bahu.npy','bawaan.npy','kepala.npy'),HT,2.,ikut=('tunik',),bahu=('bahu__',),
 kanan=dict(f='tombak.npy',titik=[-.345,-.470,.185],r=.0132,NL=6.,lantai=True),
 kiri=dict(f='perisai.npy',masuk=m0,di=[XG,0,ZG],zg=ZG,r=.0108,NS=5.,gps=[[x,y,z] for x in(.20,.24,.28,.32) for y in(-.45,-.50,-.55,-.60) for z in(.24,.28,.32,.36)],hadap=50,tegak=4.),
 tutup=lambda c,l:(c[:,1]<-.20)&(c[:,1]>-.98)&(l&(c[:,1]>-.370)|~l&(np.abs(c[:,0])<.24)),
 pisah=[('tunik__wol_tunik','tunikdalam__wol_tunik',lambda c,s1:(c[:,1]>-.700)&((c[:,1]<-.235)&(np.abs(c[:,0])<.168)&(s1>.090)|(c[:,1]<-.540)&(np.abs(c[:,0])<.2)|(c[:,1]<-.200)&(np.abs(c[:,0])<.110)))])
