# Almogavar, infanteri ringan Mahkota Aragon sekitar 1300: pakaian menurut Desclot bab 79, tudung merah menurut lukisan Saló del Tinell
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/europe/medieval.py').read(),'europe/medieval.py','exec'))
Z=Zirah('almogavar'); K=Z.K
Z.bahan('besi','besi_gelap','besi_tempa','linen','kulit_sabuk','tali_kulit','sol','kulit_sarung','gagang','kayu_tombak','rambut_kepala','kulit',kaus_kulit='kulit #7a5838',avarca='kulit #59402c',gonella='wol #a89878',tudung_merah='wol_halus #9a2f28',kulit_tas='kulit #6f4c2e')
Z.celana('celana','kaus_kulit',bawah=-1.575,prof=((-.72,.004),(-.95,.005),(-1.10,.004),(-1.20,.003),(-1.575,.0012)),lipat=.0020)
Z.sepatu('sandal','avarca',tinggi=.022)
def tali_(K2):      # tali kulit melilit mata kaki dan betis bawah
    T_,L=Z.tungkai(-1.300,-1.560,.0034); e=np.linspace(0,1,150)
    for ar in(1,-1): th=ar*e*2*np.pi*2.5; p=T_(np.mod(th+np.pi,2*np.pi)-np.pi,L*(1-.99*e)); lu=u_(T_.luar(p)); K2.isi('sandal__tali_kulit',[Sj.pita(p,u_(np.cross(u_(np.gradient(p,axis=0)),lu)),.0020,.0036)])
    for y in(.006,L-.004): a=np.linspace(-np.pi,np.pi,49); p=T_(a,0*a+y); K2.isi('sandal__tali_kulit',[Sj.pita(p,np.repeat([[0,1.,0]],49,0),.0022,.0042)])
Z.tiap_kaki(tali_)
Z.baju('gonella','gonella',hem=-.945,lengan=ALL-.020,tebal=.0054,longgar=.005,lengan_prof=[(0,.005),(.24,.007),(.40,.004),(ALL,.001)],kibar=.036,lipat=.018,nl=11,leher=-.116,ikat=-.600,cekik=.009,buka='belahan',buka_y=-.235,n=26000,tambal='angkat')
Z.sabuk('sabuk','kulit_sabuk',y=-.603,w=.0155,logam='besi_tempa',ujung=.16)
KA=Kaku(); g=tas_kulit(KA,'tas',kulit='kulit_tas'); Z.gantung(KA,g,sisi=-1,pit=(0,),yaw=(-8,0,8),zz=(-.02,.0,.02),lengan_=False,luar=10,x0=.10)
LB=.46; lb=[(0,.0200),(.35,.0205),(.7,.0175),(.92,.0090),(1,.0005)]; KP=Kaku(); g=sarung_pedang(KP,LB,lb,logam='besi_tempa',gelang=(.04,.15),nm='coltell'); palang_pedang(KP,'coltell__besi_tempa',.012,L=.034,h=.0050,t=.0075); gagang_pedang(KP,'coltell__gagang',GP=.050,w=.0130,t=.0100); bonggol(KP,'coltell__besi_tempa',-.050,'cakram',r=.0160,t=.0080); Z.gantung(KP,g,sisi=1,pit=(54,62),lengan_=False,luar=8)
Z.rambut(janggut=True); Z.B=np.minimum(Z.B,np.where(Z.iris(-9,9).Y>-.16,N.gaussian_filter(Z.B,2.6)-.0030,9.)).astype(F4); Z.kunci+='halus'      # alur rambut dihaluskan supaya tudung tidak bergaris
halus_dagu(Z); Z.tudung('tudung','tudung_merah',rb=.150,muka=((0,-.034),(.064,.094)),tebal=.0054,n=18000,jarak=.0052,lipat=.003)
T=Kaku(); tombak_lengkap(T,-1.10,.98,.24,.0118,'tombak',bentuk=((0,.14,.24,.42,.80,1),(.0078,.0086,.0140,.0175,.0100,.0006)),besi='besi')
L_=Kaku(); _dua_tombak(L_,'lembing',bawah=-.44,L=.58,mata=.17,r=.0080,beda=.05,bentuk=((0,.14,.26,.45,.80,1),(.0055,.0062,.0100,.0120,.0075,.0006)))
Z.ikut=dict(janggut='tudung')
Z.selesai(['celana','sandal','gonella','sabuk','coltell','tas','tudung','lembing','tombak'],'tudung',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0118,titik=(-.41,-.52,.215),lantai=-1.112),kiri=dict(K=L_,grup='lembing',nama='lembing',r=.0160,titik=(.40,-.56,.190),poros=(.03,1.,.20)))
