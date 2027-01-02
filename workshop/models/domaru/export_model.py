# menyatukan semua bagian, tachi di pinggang, naginata di tangan kanan -> model.json
from toolkit import *
exec(open('/home/claude/zirah/bengkel/japan/export.py').read())
JL={}; [JL.update(muat(f+'.npy')) for f in('kain','badan','helm')]; BB=bobot_jepang(JL); bobot_talisode(JL,BB); dorong(JL,'hakama__kain_hakama'); sk,sa=siaga(22,8); NZ,NT=3.,9.
JL|=tachi({n:m for n,m in JL.items() if n not in BB},lengan_siaga(JL,BB,sk,sa))
k=Kaku(); YP,YU=-1.18,.34; tongkat(k,'naginata',YP,YU,.0145); bilah_naginata(k,'naginata',YU+.010,.72,lebar=.019,lengkung_=.085); cincin(k,'naginata__kuningan',YU-.005,.0137,.030); cincin(k,'naginata__besi_gelap',YP+.03,.0140,.06); [cincin(k,'naginata__kuningan',y,.0140,.012) for y in(.05,.15,.25)]; lilit(k,'naginata__tali_merah',YU-.10,YU-.03,.0137)
halang_lengan(JL,'do__','sode','obi'); TJ,JKA,PA=tegak_kanan({n:m[:3] for n,m in k.hasil().items()},YP,.0145,NZ,NT,sa,GT=(-.300,-.500,.262),putar_=-90); JL|=TJ
periksa_lengan(JL,BB,[('siaga',{**sk,**sa}),('akhir',{**PA,**sk})],('tachi','naginata','do__')); simpan_model('domaru',JL,BB,tahap(JL),[JKA,siaga_jalur(sk,NZ)],{},uv=('odoshi','kulit_motif'))
