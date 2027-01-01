# Hoplites Sparta di Thermopylae 480 SM: helm marmer Leonidas dengan kepala domba, zirah lonceng, jubah merah
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/greek/kit.py').read(),'greek/kit.py','exec'))
Z=Zirah('thermopylae'); K=Z.K
Z.bahan('besi','besi_tempa','perunggu','perunggu_terang','linen','linen_putih','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','gading','kulit_perisai','tali_pegangan','tepi_sepatu','bulu_kuda','rambut_kepala','gagang',wol_tunik='wol_halus #7e2a24',merah_jubah='wol_halus #862b25',bulu_merah='polos #7a2620',arsir='polos #3a2a20')
Z.sandal(naik=.034)
Z.baju('tunik','wol_tunik',hem=-.955,leher=-.135,lengan=.08,longgar=.004,kibar=.044,lipat=.024,ikat=-.60)
betis_hoplit(Z,y0=-1.045,y1=-1.515,lutut=.038,nu=35,nv=45)
Z.zirah_dada('zirah','perunggu_terang',y0=-.625,y_leher=-.225,y_ketiak=-.395,ruang=.007,teb=.0014,relief=lonceng(),kembang=.034,tepi=.0032,nu=85,nv=69); Z.tambah_medan(('zirah__',))
for sg in(1,-1): c=np.array([sg*.072,-.338]); e=np.linspace(0,1,44); rr=.036*(1-.82*e); th=(.2+e*3.3*np.pi); K.pipa('zirah__perunggu_terang',np.array([Z._titik_dada(c[0]+sg*a*np.cos(t),c[1]+a*np.sin(t))+[0,0,.0006] for a,t in zip(rr,th)]),.0019,ns=5)
rambut_panjang(Z)
H=helm_korintus(Z,warna2='bulu_merah',tinggi=.095,ekor=.30,helai=720,celah=6.5,hidung=.064,mata=(.021,.046)); g_h,F=H.Gd
for sg in(1,-1):      # kepala domba jantan dengan tanduk melingkar di tiap pipi
    nmh=H.tahap('hias',36,[0,-.02,.06])+'__perunggu_terang'; rel_spiral(K,nmh,F,.064,-.083,R=.0165,putar_=1.6,sisi=sg,w0=.0036,w1=.0014,arah=-1); K.bola(nmh,F(np.array([.046*sg]),np.array([-.101]),.001)[0],.0090,(1.,1.5,.45),2); K.bola(nmh,F(np.array([.041*sg]),np.array([-.114]),.001)[0],.0060,(1.,1.3,.5),2)
KP=Kaku(); g=sarung_xiphos(KP,LB=.38,gagang='gagang'); Z.telamon(KP,g); Z.lapis_dari('pedang__tali')
Z.jubah_mulus('jubah','merah_jubah',y1=-1.36,geser=-20,lebar=60.,bros='perunggu_terang',lipat=.018,halangan=('pedang__','rambut__','zirah__'))
S=Kaku(); dl,bl,HZ=aspis(S,R=.46,bibir=.056,muka='perunggu_terang',dalam_=.100)
zf=lambda r:-.100*np.clip(r/.404,0,1)**3.2; e=np.linspace(0,2*np.pi,73)[:-1]
for q in(.300,.385): S.pipa('perisai__perunggu_terang',np.stack([q*np.sin(e),q*np.cos(e),0*e+zf(q)+.0010],1),.0022,True,ns=6)
for i in range(72): a=e[i]; r_=np.linspace(.306,.380,3); S.pipa('perisai__perunggu_terang',np.stack([r_*np.sin(a+(r_-.34)*1.2),r_*np.cos(a+(r_-.34)*1.2),zf(r_)+.0008],1),.0014,ns=4)
S.bola('perisai__perunggu_terang',[0,0,0],.030,(1,1,.30),3)
T=Kaku(); b=dory(T,L_atas=1.32,bawah=-1.10,mata=.28,r=.0125)
Z.ikut=dict(rambut='tunik')
Z.selesai(['sepatu','tunik','betis','zirah','pedang','jubah','helm','tombak','perisai'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0125,titik=(-.40,-.52,.225),lantai=b),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=HZ,r=.0082,hadap=65))
