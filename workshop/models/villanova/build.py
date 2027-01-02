# Prajurit Villanova dari Veii, makam Quattro Fontanili AA1: helm berjambul pelat, pedang bersarung perunggu, perisai bundar, tombak
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/roman/kit.py').read(),'roman/kit.py','exec'))
Z=Zirah('villanova'); K=Z.K
Z.bahan('besi','perunggu','perunggu_terang','linen','kulit_sabuk','tali_kulit','tepi_sepatu','sol','kayu_tombak','tulang_gagang','gading','tali_pegangan',kulit_bot='kulit #5e3d26',wol_tunik='wol_halus #ddd0b2',garis_merah='pita #7f3a28',wol_jubah='wol #6f3326',pita_biru='pita #474a7c')
Z.sepatu_tali('sepatu','kulit_bot',tinggi=.075)
Z.tunika(hem=-.905,lengan=.16,tepi='garis_merah',tepi_w=.020,tepi_di=('hem',))
Z.sabuk('sabuk','kulit_sabuk',y=-.600,w=.0200,logam='perunggu',ujung=0)
LB=.42; lb=[(0,.0275),(.5,.0190),(.9,.0110),(1,.0085)]; KP=Kaku(); GP=.044; g=sarung_pedang(KP,LB,lb,kulit='perunggu_terang',logam='perunggu',gelang=(.04,.15),ujung=.020,nm='pedang',gelang_h=.005)
y=np.linspace(.050,LB-.035,40); w=np.interp(y/LB,*zip(*lb))+.0036
for x in(.42,.56,.70,.84): [KP.pipa('pedang__perunggu_terang',np.stack([sg*w*x,.020+y,z*(.0076-.0020*y/LB)*np.sqrt(1-x**2.6)+z*.0008+0*y],1),.0008,ns=4) for sg in(1,-1) for z in(1,-1)]
bubut(KP,'pedang__perunggu',.020+LB+np.array([.006,.012,.016,.020,.024,.028,.032,.036,.040,.044,.050,.052]),[.0060,.0045,.0068,.0045,.0068,.0045,.0068,.0045,.0110,.0135,.0080,.0006],16)
balok(KP,'pedang__tulang_gagang',np.linspace(-GP,GP+.004,14),np.full(14,.0115),np.full(14,.0100),2.2,nn=16); [balok(KP,'pedang__gading',c+np.array([-.0045,-.003,.003,.0045]),np.array([.0115,.0148,.0148,.0115]),np.array([.0100,.0130,.0130,.0100]),2.2,nn=16) for c in(-.022,0,.022)]
balok(KP,'pedang__gading',-GP+np.array([-.0185,-.0165,-.010,.001]),np.array([.006,.0250,.0225,.0125]),np.array([.0060,.0170,.0155,.0105]),2.2,nn=20); x=np.linspace(-1,1,21); KP.pipa('pedang__gading',np.stack([x*.040,GP+.004-.012*np.abs(x)**2.2,0*x],1),np.interp(np.abs(x),[0,.8,1],[.0085,.0068,.0035]),ns=9)
Z.gantung(KP,g,sisi=1,pit=(66,74),yaw=(-10,-2))
mantel(Z,y1=-1.12,geser=-74,bros='perunggu_terang',lebar=66,tepi='pita_biru',tepi_w=.030)
H=Helm(Z,AX=.1060,AF=.1180,AB=.1200,Yb=.036,Yt=.196,pang=2.05,profil=[(0,1),(.18,.975),(.38,.895),(.58,.755),(.76,.545),(.90,.300),(1,.03)]); H.kubah('perunggu_terang',gulung=.0016)
a=np.linspace(-np.pi,np.pi,181)[:-1]
for i,f in enumerate((.035,.105,.175,.245,.315,.385)): H.garis_kubah('perunggu_terang',a,0*a+f,.0011,tutup=True,nm='hias'); i<5 and H.baris_bintil('perunggu_terang',f+.035,jarak=.0105,r=.0016)
H.tahap('hias',17,(0,.02,.12))
for sg in(1,-1):      # perahu matahari: garis lengkung dengan dua kepala burung air dan tonjolan di tengah
    e=np.linspace(-1,1,33); t=sg*np.pi/2+e*.55; f=.50+.085*np.abs(e)**2.2; H.garis_kubah('perunggu_terang',t,f,.0015,nm='hias')
    for c in(1,-1): b=np.array([(.55,.585),(.60,.640),(.66,.665),(.70,.640),(.745,.630)]); H.garis_kubah('perunggu_terang',sg*np.pi/2+c*b[:,0],b[:,1],np.array([.0016,.0018,.0024,.0017,.0006]),nm='hias')
    paku(K,'kabuto_hias__perunggu_terang',H(sg*np.pi/2,.62,.0014)[None],H.n(sg*np.pi/2,.62)[None],.0120,.0075)
H.jambul_pelat('perunggu_terang',[(.116,.046),(.150,.075),(.160,.115),(.146,.165),(.108,.212),(.060,.244),(.026,.272),(.008,.318),(.000,.352),(-.010,.318),(-.030,.272),(-.066,.244),(-.114,.212),(-.152,.165),(-.166,.115),(-.156,.075),(-.120,.046)],rusuk=(.006,.011,.021),titik=.016)
for sg in(1,-1): paku(K,'kabuto_jambul__perunggu_terang',np.array([[sg*.0025,.235,0.]]),[[sg*1.,0,0]],.0140,.0100)
for s_ in(1,-1):
    for i in range(3): y=.058+i*.0125; z=float(H(0. if s_>0 else np.pi,(y-.036)/.20,0.)[2]); K.pipa('kabuto_jambul__perunggu',np.array([[0,y,z+s_*.020],[0,y,z+s_*.050]]) if False else np.array([[0,y,z-s_*.002],[0,y,z+s_*.072]]),np.array([.0034,.0026]),ns=8)
T=Kaku(); b=hasta(T,L=2.00,mata=.30,besi='perunggu_terang',tumit='perunggu_terang',bentuk=((0,.10,.20,.34,.52,.80,1),(.0100,.0098,.0102,.0215,.0200,.0110,.0006)))
S=Kaku(); SP=bundar_(.3475,.022); q=perisai_siap(S,SP,muka='perunggu_terang',dalam='perunggu',tepi='perunggu',TK=.0026,rt=.0034,tali='perunggu',rg=.0095,genggam=.050,lebar_g=.105); F=titik_muka(SP); t=np.linspace(0,2*np.pi,97)[:-1]
for i,r in enumerate(np.linspace(.035,.325,13)): S.pipa('perisai__perunggu_terang',F(r*np.sin(t),r*np.cos(t),.0002),.0017,True,ns=5)
for r,n,rb in((.118,8,.0135),(.245,16,.0135)): a=np.arange(n)*2*np.pi/n; paku(S,'perisai__perunggu_terang',F(r*np.sin(a),r*np.cos(a)),[[0,0,1.]],rb,.0085)
paku(S,'perisai__perunggu_terang',F(np.zeros(1),np.zeros(1)),[[0,0,1.]],.0200,.0100)
for r in(.070,.170,.290): n=int(r*2*np.pi/.0135); a=np.arange(n)*2*np.pi/n; paku(S,'perisai__perunggu_terang',F(r*np.sin(a),r*np.cos(a)),[[0,0,1.]],.0022,.0015)
Z.selesai(['tunik','sepatu','sabuk','pedang','jubah','helm','tombak','perisai'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0125,titik=(-.40,-.52,.215),lantai=b),perisai=q)
