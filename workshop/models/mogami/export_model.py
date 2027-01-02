# menyatukan semua bagian, dua pedang di sabuk, tombak lurus di tangan kanan -> model.json
from toolkit import *
exec(open('/home/claude/zirah/bengkel/japan/export.py').read())
JL={}; [JL.update(muat(f+'.npy')) for f in('kain','badan','topeng','helm')]; BB=bobot_jepang(JL); bobot_talisode(JL,BB); dorong(JL,'hakama__kain_hakama'); sk,sa=siaga(22,8); NZ,NT=4.,11.
P_,_,BD=pedang_masamune(4.,8.,99.,tali_nila='tali_hitam',tali_biru='tali_biru',kain_nila='kain_sabuk'); JL|=P_; BD={n:[q for q in J if q['t']<90] for n,J in BD.items()}
k=Kaku(); YP,YU=-1.18,1.08; tongkat(k,'yari',YP,YU,.0145,kayu='kayu_gagang'); cincin(k,'yari__besi_gelap',YP+.04,.0140,.08); cincin(k,'yari__kuningan',YU-.006,.0137,.026); lilit(k,'yari__tali_hitam',YU-.14,YU-.03,.0137); [cincin(k,'yari__lak',y,.0140,.014) for y in(.55,.75)]
yb=np.array([0,.012,.03,.10,.17,.205,.215]); w=np.array([.0060,.0062,.0095,.0100,.0092,.0052,.0006]); k.loft('yari__besi_tombak',YU+yb,0.,w,w*np.array([1,1,.62,.60,.60,.60,1.]),nj=6)
halang_lengan(JL,'do__','sode','obi'); TJ,JKA,PA=tegak_kanan({n:m[:3] for n,m in k.hasil().items()},YP,.0145,NZ,NT,sa,GT=(-.305,-.500,.262)); JL|=TJ
periksa_lengan(JL,BB,[('siaga',{**sk,**sa}),('akhir',{**PA,**sk})],('sarung','yari','do__')); simpan_model('mogami',JL,BB,tahap(JL),[JKA,siaga_jalur(sk,NZ)],BD)
