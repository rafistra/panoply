# Pemanah Kreta sekitar 400 SM: perisai kecil perunggu menurut Xenophon, busur dari stater Kydonia, mata panah Kreta tipe A1
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/greek/kit.py').read(),'greek/kit.py','exec'))
Z=Zirah('pemanahkreta'); K=Z.K
Z.bahan('besi','besi_tempa','perunggu','perunggu_terang','linen','kulit_sabuk','tali_kulit','kulit_sarung','sol','kulit','gagang','rambut_kepala','tepi_sepatu','tali_busur','bulu_panah','kayu_panah','tali_pegangan','kulit_perisai','urat',wol_tunik='wol_halus #d9c79a',garis_bata='pita #96432c',kayu_busur='polos #6d4526',kulit_tabung='kulit #6f4526')
Z.sandal(naik=.034,silang=3)
Z.baju('tunik','wol_tunik',hem=-.985,leher=-.135,lengan=.0,longgar=.006,kibar=.050,lipat=.026,tepi='garis_bata',tepi_w=.008,tepi_di=('hem',),ikat=-.600,cekik=.012,leher_lebar=.02)
Z.sabuk('sabuk','kulit_sabuk',y=-.600,w=.0150,logam='perunggu',ujung=.15)
Z.rambut(janggut=True)
KP=Kaku(); g=sarung_pedang(KP,.22,[(0,.0130),(.6,.0115),(1,.0010)],logam='perunggu',gelang=(.05,),nm='belati',gelang_h=.006,ujung=.022); gagang_pedang(KP,'belati__gagang',GP=.040,lilit=0,w=.0105,t=.0080); palang_pedang(KP,'belati__besi',.006,L=.020,h=.0040,t=.0080); bonggol(KP,'belati__gagang',-.040,'bola',r=.011); Z.gantung(KP,g,sisi=-1,pit=(64,72),zz=(-.02,.02,.05))
KT=Kaku(); g=tabung_panah(KT,L=.52,w0=.050,w1=.056,t=.036,bahan='kulit_tabung',pinggir='tepi_sepatu',n=13,bulu='bulu_panah'); Z.telamon(KT,g,w=.0090,pit=(54,60,66),yaw=(-8,-2,4),zz=(-.06,-.03,.0)); Z.lapis_dari('panah')
S=Kaku(); R_=.25; zf=lambda r:-.060*np.clip(np.asarray(r)/R_,0,1)**2.; r=np.r_[.0005,np.linspace(.02,R_,26)]; putaran(S,'perisai__perunggu_terang',r,zf(r)); putaran(S,'perisai__kulit_perisai',r,zf(r)-.006,keluar=-1); e=np.linspace(0,2*np.pi,97)[:-1]; S.pipa('perisai__perunggu_terang',np.stack([R_*np.sin(e),R_*np.cos(e),0*e-.063],1),.0055,True,ns=8)
y=np.linspace(-1,1,21); S.pipa('perisai__tali_pegangan',np.stack([0*y,.065*y,-.008-.045*np.sqrt(np.clip(1-y**2,0,1))],1),.0070,ns=8)
pk=Z.di_punggung(S,y=-.345,geser=.0,condong=-4.); a,b=pk([-.11,.20,-.066]),pk([.19,-.12,-.066])
Z.tali_miring('perisai','tali_kulit',[.095,-.180,-.015],[-.150,-.545,Z.CZ+.02],w=.0090,arah=1)      # tali perisai melintang dada dari bahu kiri, kedua ujungnya ke tepi perisai
for A_,B_ in((np.array([.095,-.128,-.045]),a),(np.array([-.168,-.540,-.02]),b)): c=Cs(range(3),np.array([A_,(A_+B_)/2+[0,0,-.012],B_]))(np.linspace(0,2,14)); K.isi('perisai__tali_kulit',[Sj.pita(c,np.repeat([[1.,0,0]],14,0),.0016,.0080)])
B=Kaku(); T_=.575; n=61; t=np.linspace(-1,1,n); z=.020-.150*np.abs(t)**1.35+.045*np.clip((np.abs(t)-.86)/.14,0,1)**1.5+.016*np.exp(-(t/.10)**2)*-1; p=np.stack([0*t,T_*t,z],1); batang_busur(B,'busur__kayu_busur',p,np.interp(np.abs(t),[0,.12,.3,.9,1],[.0115,.0120,.0140,.0085,.0050]),np.interp(np.abs(t),[0,.12,.3,.9,1],[.0115,.0115,.0085,.0062,.0045])); k=np.abs(t)<.10; batang_busur(B,'busur__tali_kulit',p[k],np.full(k.sum(),.0130),np.full(k.sum(),.0130)); B.pipa('busur__tali_busur',np.array([p[1],(p[1]+p[-2])/2,p[-2]]),.0013,ns=6)
T=Kaku(); q=Kaku(); panah_lepas(q,'anak',[0,.16,0],L=.72,arah=(0,1.,0)); [T.tambah(n_,m) for n_,m in q.hasil().items()]
yb=.16-.72; mp=[(0,-.052),(.0112,-.004),(.0108,.006),(.0040,-.002),(.0030,.010),(-.0030,.010),(-.0040,-.002),(-.0108,.006),(-.0112,-.004)]      # mata panah Kreta: segitiga lebar berkait dengan rusuk tengah
for sg in(1,-1): lembar_garis(T,'anak__perunggu',lambda x,y_,o=0.,sg=sg:np.stack(np.broadcast_arrays(x,np.asarray(y_)+yb,sg*(.0016*np.clip(1-np.abs(x)/.011,0,1)+np.asarray(o))),-1),mp,.0003,lambda Q,sg=sg:0*Q+[0,0,sg*1.],h=.003)
T.pipa('anak__perunggu',np.array([[0,yb-.05,0],[0,yb-.01,0],[0,yb+.02,0]]),.0024,ns=6); T.pipa('anak__urat',np.array([[0,yb+.004,0],[0,yb+.030,0]]),.0046,ns=8)
Z.ikut=dict(janggut='tunik')
Z.selesai(['sepatu','tunik','sabuk','belati','panah','perisai','anak','busur'],'perisai',kanan=dict(K=T,grup='anak',nama='anak panah',r=.0045,titik=(-.40,-.58,.22)),kiri=dict(K=B,grup='busur',nama='busur',r=.0130,titik=(.40,-.60,.24),poros=(.05,1,.16),mata=(1,0,-.25)))
