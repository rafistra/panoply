# Prajurit Dacia sekitar 105 menurut relief Adamclisi: tanpa zirah, falx dua tangan
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/eastern/kit.py').read(),'eastern/kit.py','exec'))
Z=Zirah('dacia'); K=Z.K
Z.bahan('besi','besi_tempa','perunggu','linen','kulit_sabuk','kulit_sepatu','tali_kulit','tepi_sepatu','sol','kayu_tombak','kulit','rambut_kepala',wol_tunik='wol #b9a77f',wol_celana='wol #8a7654',wol_jubah='wol #6c4a36',wol_rumbai='wol #a58a62',kayu_falx='kayu #7c5a36')
Z.celana('celana','wol_celana',bawah=-1.545,prof=((-.72,.012),(-.95,.030),(-1.15,.032),(-1.35,.030),(-1.47,.016),(-1.51,.004),(-1.55,.0012)),gombrong=.006)
Z.sepatu('sepatu','kulit_sepatu',tinggi=.065,tepi='tepi_sepatu')
Z.baju('tunik','wol_tunik',hem=-1.05,lengan=ALL-.030,longgar=.005,lengan_prof=[(0,.006),(.25,.010),(.42,.008),(ALL,.008)],kibar=.042,lipat=.026,buka='belahan',buka_y=-.270,ikat=-.590,belah=[('samping',-.88)])
Z.sabuk('sabuk','kulit_sabuk',y=-.592,w=.0120,logam='perunggu',ujung=.20)
Z.jubah('jubah','wol_jubah',y1=-1.16,geser=-58,bros='perunggu',rumbai='wol_rumbai')
Z.rambut(janggut=True)
T=Kaku(); YP,YK=-.12,.68; tongkat(T,'falx',YP,YK,.0150,.0140,bahan='kayu_falx'); bilah_pedang(T,'falx__besi',.63,[(0,.0125),(.15,.0150),(.6,.0160),(.85,.0140),(.95,.0085),(1,.0005)],tb=.0042,YB=YK-.02,RC=-.66,jenis='satu',n=46)
[bubut(T,'falx__besi_tempa',[y-.010,y-.0095,y+.0095,y+.010],[.0140,.0172,.0168,.0140],18) for y in(YK-.012,YK-.085)]
Z.ikut={}
pr=u_(np.array([.80,1.,.25])); gk=np.array([-.20,-.68,.24])
Z.selesai(['celana','sepatu','tunik','sabuk','janggut','jubah','falx'],'jubah',kanan=dict(K=T,grup='falx',nama='falx',r=.0150,titik=gk.tolist(),poros=pr.tolist(),mata=(.5,-.5,1.),dua_tangan=dict(r=.0150,nama='falx_kiri',titik=(gk+pr*.24).tolist(),poros=pr.tolist())))
