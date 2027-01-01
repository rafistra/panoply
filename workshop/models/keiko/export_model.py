# menyatukan semua bagian, pedang lurus di pinggang kiri, busur di tangan kiri -> model.json
from toolkit import *
exec(open('/home/claude/zirah/bengkel/japan/export.py').read())
JL={}; [JL.update(muat(f+'.npy')) for f in('kain','badan','helm','tabung')]; BB=bobot_jepang(JL); BB['lengandalam__kain_baju']=bobot_lengan_longgar(JL['lengandalam__kain_baju']); dorong(JL,'hakama__kain_hakama'); sk,sa=siaga(24,8); NZ,NT=4.,11.
for n in JL:
    if n.startswith('tomo'): BB[n]=bobot_lengan_longgar(JL[n])
    if n.startswith('kote'): x=np.asarray(JL[n][0]); f=u_(P['hand']-P['elbow']); q=np.abs(x)*[1,0,0]+x*[0,1,1]; t=((q-P['hand'])@f)<.004; a=bobot_lengan_longgar(JL[n]); b=bobot_untuk(n,JL[n],'tangan'); BB[n]=np.where(t[:,None],a,b)
S0,E0=P['shoulder'],P['elbow']; f=u_(E0-S0)
for n in JL:
    if n.startswith('sode'): x=np.asarray(JL[n][0]); u=(np.abs(x)*[1,0,0]+x*[0,1,1]-S0)@f; w=ss((u+.060)/.150); B_=np.zeros((len(x),nb)); B_[:,0]=1-w; B_[x[:,0]>0,ix['lengan_ki']]=w[x[:,0]>0]; B_[x[:,0]<0,ix['lengan_ka']]=w[x[:,0]<0]; BB[n]=B_
k=Kaku(); yg=-.40; busur(k,'busur',yg-.84,yg+1.16,yg,D=.15); halang_lengan(JL,'do__','sabuk','paha'); TJ,JKI,PI=tegak_kiri({n:m[:3] for n,m in k.hasil().items()},yg,.0135,NZ,NT,sk,GT=(.365,-.500,.235))
M,tk=pedang_lurus('pedang',.76,.155,sarung='lak_merah'); LN=np.concatenate([lengan_siaga(JL,BB,sk,sa),lengan_siaga(JL,BB,{**sk,**PI},sa),titik(TJ,.02)]); JL|=tachi({n:m for n,m in JL.items() if n not in BB},LN,nm='pedang',mentah=(M,tk),tali='tali_merah',hias='besi',a=(.060,.250),y0=-.655,sabuk=(.16,-.595)); JL|=TJ
periksa_lengan(JL,BB,[('siaga',{**sk,**sa}),('akhir',{**sk,**PI,**sa})],('pedang','busur','do__','tabung')); simpan_model('keiko',JL,BB,tahap(JL,*URUT_HELM),[JKI,siaga_jalur(sa,NZ)],{})
