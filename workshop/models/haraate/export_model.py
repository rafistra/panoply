# menyatukan semua bagian, pedang di sabuk, naginata di tangan kanan -> model.json
from toolkit import *
exec(open('/home/claude/zirah/bengkel/japan/export.py').read())
JL={}; [JL.update(muat(f+'.npy')) for f in('kain','badan','kepala')]; BB=bobot_jepang(JL); BB['lengandalam__kain_baju']=bobot_lengan_longgar(JL['lengandalam__kain_baju']); sk,sa=siaga(22,8); NZ,NT=3.,7.
KN=muat('kain.npy'); T=Badan(titik(saring(KN,'shitagi','hakama')),.0042); o=selip({n:m for n,m in JL.items() if n not in BB},lengan_siaga(JL,BB,sk,sa),T,'sarung',L=.66,ikat='obi__kain_sabuk',titik0=(.150,-.516,.050),yaw=(14,22,30,38),pit=(14,20,26),lebar=.0150); JL['sarung__kain_sabuk']=o.pop('_ikat'); JL|=o; BD={}      # satu uchigatana, mata bilah ke atas
k=Kaku(); YP,YU=-1.18,.52; tongkat(k,'naginata',YP,YU,.0145,kayu='kayu_gagang'); bilah_naginata(k,'naginata',YU+.010,.50,lebar=.017,lengkung_=.055); cincin(k,'naginata__besi_gelap',YU-.005,.0137,.030); cincin(k,'naginata__besi_gelap',YP+.03,.0140,.06); lilit(k,'naginata__tali_hitam',YU-.13,YU-.03,.0137)
halang_lengan(JL,'do__','obi'); TJ,JKA,PA=tegak_kanan({n:m[:3] for n,m in k.hasil().items()},YP,.0145,NZ,NT,sa,GT=(-.300,-.500,.262),putar_=-90); JL|=TJ
periksa_lengan(JL,BB,[('siaga',{**sk,**sa}),('akhir',{**PA,**sk})],('sarung','naginata','do__')); simpan_model('haraate',JL,BB,tahap(JL),[JKA,siaga_jalur(sk,NZ)],BD)
