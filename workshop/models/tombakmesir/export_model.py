# menyatukan semua bagian, menaruh perisai di tangan kiri dan tombak di tangan kanan, menyusun gerak, menulis model.json
from toolkit import *; from shield import *
HT=dict(kabuto_atas=(1,[0,.06,0],0,1),kabuto_sisi=(2,[0,-.04,0],0,1)); PP=Papan(tepi(),zf,.030)
rakit('tombakmesir',('kain.npy','bawaan.npy','kepala.npy'),HT,1.,ikut=(),
 kanan=dict(f='tombak.npy',titik=[-.335,-.560,.170],r=.0124,NL=4.,lantai=True),
 kiri=dict(f='perisai.npy',masuk=PP.masuk(),di=[0,0,ZG],zg=ZG,r=.0125,NS=3.,gps=[[x,y,z] for x in(.14,.18,.22,.26,.30) for y in(-.62,-.68) for z in(.24,.28,.32,.36)],hadap=50,tegak=6.,xmin=.20,ymaks=-.62))
