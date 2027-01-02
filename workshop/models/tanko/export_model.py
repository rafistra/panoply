# menyatukan semua bagian, pedang lurus di pinggang kiri, tombak di tangan kanan -> model.json
from toolkit import *
exec(open('/home/claude/zirah/bengkel/japan/export.py').read())
JL={}; [JL.update(muat(f+'.npy')) for f in('kain','badan','helm')]; BB=bobot_jepang(JL); BB['lengandalam__kain_baju']=bobot_lengan_longgar(JL['lengandalam__kain_baju']); dorong(JL,'hakama__kain_hakama'); sk,sa=siaga(22,8); NZ,NT=5.,10.
S0,E0=P['shoulder'],P['elbow']; f=u_(E0-S0)
for n in JL:
    if n.startswith('sode'): x=np.asarray(JL[n][0]); u=(np.abs(x)*[1,0,0]+x*[0,1,1]-S0)@f; w=ss((u+.050)/.130); B_=np.zeros((len(x),nb)); B_[:,0]=1-w; B_[x[:,0]>0,ix['lengan_ki']]=w[x[:,0]>0]; B_[x[:,0]<0,ix['lengan_ka']]=w[x[:,0]<0]; BB[n]=B_      # bilah bahu makin ikut lengan makin ke luar
M,tk=pedang_lurus('pedang',.74,.155); JL|=tachi({n:m for n,m in JL.items() if n not in BB},lengan_siaga(JL,BB,sk,sa),nm='pedang',mentah=(M,tk),tali='tali_kulit',hias='besi',a=(.060,.250),y0=-.665,sabuk=(.16,-.612))
k=Kaku(); YP,YU=-1.18,.66; tongkat(k,'tombak',YP,YU,.0145,kayu='kayu_gagang'); yb=np.array([-.085,-.080,0,.006,.030,.050,.14,.22,.262,.270]); w=np.array([.0142,.0158,.0150,.0110,.0110,.0170,.0155,.0130,.0045,.0006]); k.loft('tombak__besi_tombak',YU+yb,0.,w,np.array([.0142,.0158,.0150,.0100,.0080,.0058,.0054,.0048,.0030,.0006]),nj=12); lilit(k,'tombak__tali_kulit',YU-.15,YU-.085,.0137); cincin(k,'tombak__besi',YP+.03,.0140,.05)
halang_lengan(JL,'do__','rok','akabe'); TJ,JKA,PA=tegak_kanan({n:m[:3] for n,m in k.hasil().items()},YP,.0145,NZ,NT,sa,GT=(-.330,-.500,.262)); JL|=TJ
periksa_lengan(JL,BB,[('siaga',{**sk,**sa}),('akhir',{**PA,**sk})],('pedang','tombak','do__','rok')); simpan_model('tanko',JL,BB,tahap(JL),[JKA,siaga_jalur(sk,NZ)],{})
