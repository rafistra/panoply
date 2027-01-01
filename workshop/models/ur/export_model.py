# menyatukan semua bagian, menaruh tombak di tangan kanan, menyusun gerak, menulis model.json
from toolkit import *
HT=dict(kabuto_mangkuk=(1,[0,.09,0],0,1),kabuto_dalam=(2,[0,-.03,0],0,1),kabuto_tali=(3,[0,-.10,.02],0,1))
rakit('ur',('kain.npy','bawaan.npy','kepala.npy'),HT,1.,ikut=(),sikap=(13,10),kanan=dict(f='tombak.npy',titik=[-.330,-.560,.200],r=.0124,NL=4.,lantai=True))
