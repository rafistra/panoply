# menyatukan semua bagian, dua pedang dan gerak menghunus dari Masamune -> model.json
from toolkit import *
exec(open('/home/claude/zirah/bengkel/japan/export.py').read())
JL={}; [JL.update(muat(f+'.npy')) for f in('kain','badan','topeng','helm')]; siap_kain(JL); BB=bobot_jepang(JL); dorong(JL,'hakama__kain_hakama')
P_,G,BD=pedang_masamune(4.,7.,10.,tali_nila='tali_hitam',tali_biru='tali_biru',kain_nila='kain_sabuk'); JL|=P_
tembus(JL,BB,G,[5,7.35,7.95,10.3,10.5,10.66,11]); simpan_model('tatami',JL,BB,tahap(JL,'hias','fukigaeshi','shikoro','visor','batok','dalam'),G,BD)
