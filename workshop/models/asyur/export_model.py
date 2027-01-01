# menyatukan semua bagian, menaruh perisai di tangan kiri dan tombak di tangan kanan, menyusun gerak, menulis model.json
from toolkit import *
RP,HP=.392,.075; zf=lambda r:HP*(1-np.clip(np.asarray(r,float)/RP,0,1)**1.35)
HT=dict(kabuto_tali=(1,[0,-.13,.05],0,1),kabuto_telinga=(2,[0,-.07,0],0,1),kabuto_hiasan=(3,[0,.10,0],0,1),kabuto_mangkuk=(4,[0,.045,0],0,1),kabuto_dalam=(5,[0,-.02,0],0,1))
rakit('asyur',('kain.npy','zirah.npy','bahu.npy','bawaan.npy','kepala.npy'),HT,2.,ikut=('tunik',),bahu=('bahu__',),
 kanan=dict(f='tombak.npy',titik=[-.345,-.470,.185],r=.0132,NL=6.,lantai=True),
 kiri=dict(f='perisai.npy',masuk=masuk_bundar(RP,zf,.0040),zg=.012,r=.0112,NS=5.,gps=[[x,y,z] for x in(.24,.28,.32,.36) for y in(-.50,-.55,-.60) for z in(.24,.28,.32,.36)],hadap=38,tegak=4.),
 tutup=lambda c,l:(c[:,1]<-.20)&(c[:,1]>-.96)&(l&(c[:,1]>-.370)|~l&(np.abs(c[:,0])<.24)),
 pisah=[('tunik__wol_tunik','tunikdalam__wol_tunik',lambda c,s1:(c[:,1]>-.600)&((c[:,1]<-.235)&(np.abs(c[:,0])<.168)&(s1>.090)|(c[:,1]<-.200)&(np.abs(c[:,0])<.110)))])
