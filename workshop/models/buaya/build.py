# Zirah kulit buaya dari Manfalut, Mesir Romawi sekitar tahun 300 (British Museum EA5473); pakaian menurut lukisan Julius Terentius di Dura-Europos
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/africa/kit.py').read(),'africa/kit.py','exec'))
Z=Zirah('buaya'); K=Z.K
Z.bahan('sol','tepi_sepatu','tali_kulit','linen','rambut_kepala',wol_tunik='wol_halus #e2dac6',wol_celana='wol #4a3526',kulit_sepatu='kulit #4a2d1b',sabuk_merah='wol #7a2420',buaya_halus=dict(jenis='anyam',tekstur='gambeson',ubin=.085,kuat=1.5,warna='#2e2620',kasar=.72,dua=True),buaya_keping='kulit #3a2f25',buaya_rusuk='kulit #8a6a3c',buaya_helm=dict(jenis='anyam',tekstur='gambeson',ubin=.060,kuat=1.4,warna='#5a4326',kasar=.70,dua=True),helm_keping='kulit #6a4f2b',helm_rusuk='kulit #a98548')
Z.celana('celana','wol_celana',bawah=-1.535); Z.sepatu('sepatu','kulit_sepatu',tinggi=.075,tepi='tepi_sepatu')
Z.baju('tunik','wol_tunik',hem=-.970,lengan=ALL-.015,longgar=.004,lengan_prof=[(0,.006),(.25,.008),(ALL-.06,.003),(ALL,.0018)],kibar=.034,lipat=.016,leher=-.118)
Z.sabuk('sabuk','sabuk_merah',y=-.600,w=.024,tebal=.0036,ujung=.20,t0=-38)
def sisik_(nc,nr,tinggi=.0075,rusuk=.0045,geser=0.):      # relief keping tulang: bantal persegi dengan rusuk tegak dan celah dalam di antara baris
    def f(a,v): x=(np.clip(a,-1,1)+1)/2*nc; y=np.clip(v,0,1)*nr; cx,cy=2*(x%1)-1,2*(y%1)-1; b=(1-np.abs(cx)**5)*(1-np.abs(cy)**4); return tinggi*b+rusuk*np.exp(-(cx/.20)**2)*np.clip(1-np.abs(cy)**3,0,1)
    return f
def rusuk_(F,nm,bahan,nc,nr,o,r=.0021,isi=.62):      # punggung rusuk yang aus, warnanya lebih terang
    for i in range(nc):
        for j in range(nr): v=(j+.5+np.linspace(-.5,.5,6)*isi)/nr; a=np.full(6,(i+.5)/nc*2-1); K.pipa(f'{nm}__{bahan}',F(a,v,o),r*np.array([.35,.9,1.15,1.1,.8,.3]),ns=5)
Z.baju('zirah','buaya_halus',hem=-.640,lengan=.150,tebal=.0062,longgar=.0045,lengan_prof=[(0,.010),(.08,.016),(.150,.026)],kibar=.020,lipat=.003,leher=-.136,dekolte=.110,leher_lebar=.020,hem_prof=lambda a:.008*np.sin(a*9)+.006*np.sin(a*17+1))
Z.celemek('zirah','buaya_keping',y0=-.235,y1=-.628,lebar=lambda v:.150+.028*np.sin(np.clip(v,0,1)*np.pi*.75),tebal=.0040,ruang=.0015,lipat=0.,sudut=6,relief=sisik_(5,7),nu=61,nv=85); rusuk_(Z.FC,'zirah','buaya_rusuk',5,7,.0046)
for sg in(1,-1): Z.celemek('zirah','buaya_keping',y0=-.215,y1=-.640,t0=sg*142,lebar=lambda v:.062+.010*v,tebal=.0036,ruang=.0015,lipat=0.,sudut=5,relief=sisik_(3,9,.0032,0.),nu=25,nv=55)
for y in(-.30,-.43,-.56): Z.tali_sudut('zirah','tali_kulit',[(160,y),(180,y-.006),(200,y)],w=.007,teb=.0024,off=.0020)
for i,(t0,lb,pj,nr) in enumerate(((-16,.050,.270,5),(17,.046,.235,4),(-52,.044,.215,4),(52,.047,.250,5),(-104,.050,.225,4),(104,.050,.240,4))):
    Z.celemek('juluran','buaya_keping' if abs(t0)<30 else 'buaya_halus',y0=-.618,y1=-.630-pj,t0=t0,lebar=lambda v,lb=lb:lb*np.sqrt(np.clip(1-np.clip((v-.72)/.30,0,1)**2,.02,1)),tebal=.0040,ruang=.0030,lipat=0.,relief=sisik_(2,nr,.0058,.0030) if abs(t0)<30 else None,nu=(25 if abs(t0)<30 else 13),nv=(45 if abs(t0)<30 else 21),bawah=lambda a,i=i:.006*np.sin(a*5+i))
    if abs(t0)<30: rusuk_(Z.FC,'juluran','buaya_rusuk',2,nr,.0046,.0017)
Z.rambut(janggut=True)
H=Helm(Z,AX=.1060,AF=.1200,AB=.1240,Yb=.034,Yt=.166,pang=2.2,profil=[(0,1),(.2,1.0),(.42,.955),(.64,.82),(.82,.58),(.93,.34),(1,.03)],rim=lambda t:.016*np.exp(-(t/.9)**2))
def rh(t,f):      # empat keping per baris dari dahi lewat ubun-ubun ke tengkuk; sisi hanya bersisik kecil
    t,f=np.broadcast_arrays(np.asarray(t,float),np.asarray(f,float)); p=H.dasar(t,f); x=p[...,0]; th=np.arctan2(p[...,2]-H.CZ,p[...,1]-H.Yb+.02); a=x/.062; w=np.clip((1.02-np.abs(a))/.06,0,1); v=(th+1.9)/3.8; return w*sisik_(4,11,.0052,.0032)(a,v)+(1-w)*.0016*np.abs(np.sin(np.arctan2(x,p[...,2])*17))*np.abs(np.sin(f*30))
H.relief=rh; H.kubah('helm_keping',teb=.0050,nu=141,nv=61,nm='kubah',gulung=0,lapis='linen')
rambut_sisi(H,'buaya_helm',lambda t:.118+.006*np.sin(t*7),lambda t,v:.010*v+.006*np.sin(v*np.pi),t0=66.,alur=24,dalam=.0026,ikal=.9,teb=.0050,nm='sisi',nu=101,nv=23,urut=2,geser=(0,-.02,0))
def rt(a,v): x=a*(.085+.040*np.clip(v*1.3,0,1)); b=x/(.056+.016*v); w=np.clip((1.02-np.abs(b))/.06,0,1); return w*sisik_(4,9,.0050,.0030)(b,v)+(1-w)*sisik_(9,11,.0024,0.)(a,v)
Z.BT=None; FT=tirai_tengkuk(H,'helm_keping',lambda v:.085+.040*np.clip(v*1.3,0,1),.325,relief=rt,nm='tengkuk',teb=.0050,nu=57,nv=61)
Z.ikut=dict(janggut='helm',rambut='helm'); del Z.BT
Z.selesai(['celana','sepatu','tunik','sabuk','zirah','juluran','helm'],'helm')
