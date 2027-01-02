# menyatukan semua bagian; dua pedang dan gerak menghunus dari Masamune -> model.json
from toolkit import *
exec(open('/home/claude/zirah/bengkel/japan/export.py').read())
JL={}; [JL.update(muat(f+'.npy')) for f in('kain','badan','topeng','helm')]; siap_kain(JL); JL['obi__tali_besar']=JL.pop('do__tali_besar'); BB=bobot_jepang(JL); dorong(JL,'hakama__kain_hakama')
P_,G,BD=pedang_masamune(4.,7.,10.,tali_nila='tali_hitam',tali_biru='tali_biru',kain_nila='kain_sabuk'); JL|=P_
tembus(JL,BB,G,[5,7.35,7.95,10.3,10.5,10.66,11]); HT=tahap(JL,'hias','shikoro','batok','dalam'); HT['kabuto_bulu']=(5,[0,.10,-.16],0,1); simpan_model('nanban',JL,BB,HT,G,BD,uv=('odoshi',))
