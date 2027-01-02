# Peltastes Iphikrates sekitar 370 SM menurut Diodoros dan Nepos: zirah linen, pelte kecil, tombak dan pedang panjang, bot ringan
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/greek/kit.py').read(),'greek/kit.py','exec'))
Z=Zirah('iphikrates'); K=Z.K
Z.bahan('besi','besi_tempa','perunggu','perunggu_terang','linen','linen_putih','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','gading','kulit_perisai','tali_pegangan','tepi_sepatu','bulu_kuda','rambut_kepala','gagang',kulit_bot='kulit #8d6238',wol_tunik='wol_halus #a65a44',tepi_krem='linen #d8cdb0',sabuk_='pita #6b4a2c',merah='polos #8f3a2c',muka='kulit #c0935c')
Z.sepatu('bot','kulit_bot',tinggi=.170,tepi='tepi_sepatu')
for sg in(1,-1):
    T_,L_=Z.tungkai(-1.400,-1.545,.0045)
    for i in range(7): x=.008+i*.019; a=np.linspace(-.34,.34,9); q=T_(a,x+.014*(a/.34)*(1 if i%2 else -1)); K.pipa('bot__tali_kulit',q*[sg,1,1],.0019,ns=5)
Z.baju('tunik','wol_tunik',hem=-1.010,leher=-.135,lengan=.18,longgar=.004,lengan_prof=[(0,.005),(.18,.016)],kibar=.048,lipat=.028,nl=11,ikat=-.60)
linotoraks(Z,tepi='tepi_krem',panjang=.180,n=20,lapis=1); Z.sabuk('sabuk','sabuk_',y=-.592,w=.0130,ujung=.09)
H=helm_pilos(Z,tepi=.006)
KP=Kaku(); g=sarung_xiphos(KP,LB=.66,lb=[(0,.0195),(.5,.0180),(.9,.0120),(1,.0008)],gagang='gagang'); Z.telamon(KP,g)
S=Kaku(); R_=.30; D_=.040; zf=lambda r:-D_*np.clip(np.asarray(r)/R_,0,1)**2.; r=np.r_[.0005,np.linspace(.02,R_,28)]; putaran(S,'perisai__muka',r,zf(r)); putaran(S,'perisai__kulit_perisai',r,zf(r)-.006,keluar=-1); e=np.linspace(0,2*np.pi,97)[:-1]; S.pipa('perisai__merah',np.stack([R_*np.sin(e),R_*np.cos(e),0*e-D_-.003],1),.0062,True,ns=8)
y=np.linspace(-1,1,25); S.isi('perisai__kulit_sabuk',[Sj.pita(np.stack([0*y+.02,.062*y,-.007-.100*np.sqrt(np.clip(1-y**2,0,1))**.9],1),np.repeat([[1.,0,0]],25,0),.0024,.026)]); hz=-D_*.8-.006-.046*np.sqrt(np.clip(1-y**2,0,1)); S.pipa('perisai__tali_pegangan',np.stack([0*y-.262,.058*y,hz],1),.0078,ns=8)
_LENGAN.update(siku=(.02,0.,-.052)); dl,bl,HZ=(lambda x,y:np.hypot(x,y)<R_+.010),(lambda x,y:zf(np.minimum(np.hypot(x,y),R_))-.010),[-.262,0,float(hz.min())]
T=Kaku(); b=dory(T,L_atas=2.50,bawah=-1.10,mata=.30,r=.0150,tumit='besi')
Z.selesai(['bot','tunik','zirah','sabuk','helm','pedang','tombak','perisai'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0150,titik=(-.40,-.52,.225),lantai=b),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=HZ,r=.0078,hadap=62))
