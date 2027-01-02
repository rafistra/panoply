# menyatukan semua bagian; dua pedang dan gerak menghunusnya dari Masamune -> model.json
from toolkit import *
exec(open('/home/claude/zirah/bengkel/japan/export.py').read())
JL={}; [JL.update(muat(f+'.npy')) for f in('kain','badan','helm')]; BB=bobot_jepang(JL); bobot_talisode(JL,BB); dorong(JL,'hakama__kain_hakama')
P_,G,BD=pedang_masamune(3.,7.,9.,tali_nila='tali_hitam',tali_biru='tali_biru',kain_nila='kain_sabuk'); JL|=P_
tembus(JL,BB,G,[4,7.35,7.95,9.3,9.5,9.66,10]); simpan_model('haramaki',JL,BB,tahap(JL),G,BD,uv=('odoshi','kulit_motif'))
