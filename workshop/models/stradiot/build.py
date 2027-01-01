# Stradiot Balkan sekitar 1500 menurut cetakan Pertempuran Fornovo: jaket berlapis, topi tinggi, perisai genting
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/eastern/kit.py').read(),'eastern/kit.py','exec'))
Z=Zirah('stradiot'); K=Z.K
Z.bahan('besi','besi_gelap','besi_tempa','baja','linen','linen_putih','kulit_sabuk','tali_kulit','sol','kulit_sarung','gagang','kulit','kayu_tombak','kayu','papan','tepi_perisai','tali_pegangan','tepi_sepatu','rambut_kepala',kulit_bot='kulit #5b3822',wol_celana='wol #6e2b28',berlapis='linen #2f4160',jahitan='polos #1f2c44',topi='wol #1f1c1e',pita_topi='sutra #7c2624',kain_panji='sutra #c9bfa4',kerah_='wol_halus #c9bda0',muka='kulit #6f201f')
Z.celana('celana','wol_celana',bawah=-1.40,prof=((-.72,.008),(-.95,.014),(-1.10,.012),(-1.22,.005),(-1.40,.002)))
Z.sepatu('bot','kulit_bot',tinggi=.300,tepi='tepi_sepatu',longgar=.003)
Z.baju('jaket','berlapis',hem=-1.10,lengan=ALL-.010,tebal=.0130,longgar=.006,lengan_prof=[(0,.006),(.25,.009),(.42,.005),(ALL,.001)],kibar=.044,lipat=.006,leher=-.104,ikat=-.590,cekik=.010,belah=[('depan',-.80),('belakang',-.80)],kerut=.0008,n=22000)
U=np.minimum(Z.B,.2); ys=np.linspace(-.17,-1.085,62); tt=np.linspace(0,2*np.pi,121); TT,YY=np.meshgrid(tt,ys,indexing='ij'); dd=np.stack([np.sin(TT),0*TT,np.cos(TT)],-1); R0=radius(U,Z.lo,Z.h,np.stack([0*TT,YY,0*TT+Z.CZ],-1).reshape(-1,3),dd.reshape(-1,3),.34).reshape(TT.shape); from scipy.interpolate import RegularGridInterpolator as RG; rf=RG((tt,ys[::-1]),R0[:,::-1],bounds_error=False,fill_value=None); NG=22
for i in range(NG):
    for sg in(1,-1):
        y=np.linspace(-.20,-1.08,90); t=np.mod(i*2*np.pi/NG+sg*(y+.2)*5.6,2*np.pi); r=rf(np.stack([t,y],1)); p=np.stack([r*np.sin(t),y,Z.CZ+r*np.cos(t)],1); ok=(r<.30)&((y<-.40)|(np.abs(p[:,0])<.132))&~((y<-.79)&(np.abs(p[:,0])<.016+.06*(-.79-y)))&(np.abs(np.gradient(r))<.010); idx=np.flatnonzero(ok)
        for g_ in np.split(idx,np.flatnonzero(np.diff(idx)>1)+1):
            if len(g_)>4: K.pipa('jaket__jahitan',p[g_]+u_(p[g_]*[1,0,1]-[0,0,Z.CZ])*.0002,.0011,ns=4)
Z.kancing('jaket','besi_tempa',-.205,-.560,10,r=.0044)
Z.sabuk('sabuk','kulit_sabuk',y=-.594,w=.0150,logam='besi_tempa',ujung=.18)
Z.tudung('kerah','kerah_',rb=.170,atas=-.096,miring=.50,muka=((0,.3),(.01,.01)),tebal=.0060,n=9000)
Z.rambut(janggut=True)
H=Helm(Z,AX=.1060,AF=.1250,AB=.1260,Yb=.048,Yt=.248,profil=[(0,1),(.10,.965),(.50,.905),(.86,.865),(.945,.835),(.985,.72),(1,.05)])
H.kubah('topi',gulung=0,nv=41); H.pita_datar('pita_topi',.015,.145,teb=.0014,nm='pita'); H.pinggiran('topi',lebar=lambda t:.054+0*t,turun=lambda t,v:.10*v,gulung=.0030,teb=.0034)
LB=.76; lb=[(0,.0155),(.3,.0160),(.65,.0200),(.80,.0215),(.93,.0140),(1,.0006)]
KP=Kaku(); g=sarung_pedang(KP,LB,lb,RC=1.35,logam='besi_tempa',gelang=(.08,.34),nm='sabel',gelang_h=.010); palang_pedang(KP,'sabel__besi_tempa',.012,L=.050,h=.0050,t=.0070); gagang_pedang(KP,'sabel__gagang',w=.0125,t=.0090); bonggol(KP,'sabel__besi_tempa',-.044,'kacang',r=.0140,t=.0080); Z.gantung(KP,g,sisi=1)
KG=Kaku(); q=Kaku(); gada(q,'gada','flens',yk=.0,YP=-.47,r=.0100,logam='besi_tempa',n=6,R=.030,H=.085); [KG.tambah(n,(m[0]*[1,-1,1],m[1]*[1,-1,1],np.asarray(m[2])[:,::-1])+tuple(m[3:])) for n,m in q.hasil().items()]; KG2=Kaku(); [KG2.tambah(n,(np.asarray(m[0])*[1,-1,1]+[0,.02,0],np.asarray(m[1])*[1,-1,1],np.asarray(m[2])[:,::-1])+tuple(m[3:])) for n,m in KG.hasil().items()]; KG3=Kaku(); [KG3.tambah(n,(np.asarray(m[0])*[1,-1,1],np.asarray(m[1])*[1,-1,1],np.asarray(m[2])[:,::-1])+tuple(m[3:])) for n,m in KG2.hasil().items()]; Z.gantung(KG3,[(0,.08,0),(0,.20,0)],sisi=-1,pit=(74,80,86),yaw=(-8,0,8),zz=(-.02,.02,.05))
T=Kaku(); tombak_lengkap(T,-1.05,1.10,.20,.0115,'tombak',bentuk=((0,.14,.24,.42,.80,1),(.0078,.0084,.0130,.0150,.0095,.0006)),besi='besi'); bubut(T,'tombak__besi',[-1.100,-1.05,-1.00,-.995],[.0006,.0090,.0125,.0112],14); panji(T,'tombak',.86,1.02,.26,ekor=2)
S=Kaku(); WP,HP=.30,.55
def SP(u,v):
    u,v=np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float)); a=u*W(82); R_=WP/2/np.sin(W(82)); tp=.055*ss((u-.35)/.65)-.050*np.sqrt(np.clip(1-((u-.30)/.26)**2,0,1)); return np.stack([R_*np.sin(a),HP/2*v+np.clip(v,0,1)**2*tp+.03,R_*np.cos(a)-R_],-1)
perisai_papan(S,SP,TK=.009,nu=57,nv=41,paku_='besi_tempa'); dl,B_=dalam_dari(SP); bl=B_(.009)
Z.ikut=dict(janggut='helm')
Z.selesai(['celana','bot','jaket','kerah','sabuk','helm','sabel','gada','tombak','perisai'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0115,titik=(-.41,-.52,.215),lantai=-1.105),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=[0,0,-.050],r=.0098))
