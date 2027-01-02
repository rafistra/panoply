# Prajurit Tiryns makam XXVIII sekitar 1050 SM: helm perunggu dua belahan berpelindung pipi, belati besi
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/greek/kit.py').read(),'greek/kit.py','exec'))
Z=Zirah('tiryns'); K=Z.K
Z.bahan('besi','besi_gelap','perunggu','perunggu_terang','linen','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','gading','tepi_sepatu','bulu_kuda','papan','tali_pegangan','rambut_kepala','emas',wol_alam='wol_halus #86684a',topi='kulit #3a271c',lapis_linen='linen #d8cbab',muka='kulit #93663f',kulit_sp='kulit #6b4a2e')
Z.sepatu('sepatu','kulit_sp',tinggi=.045,tepi='tepi_sepatu')
Z.baju('tunik','wol_alam',hem=-.975,leher=-.135,lengan=.20,longgar=.005,kibar=.046,lipat=.024,ikat=-.60)
Z.sabuk('sabuk','kulit_sabuk',y=-.600,w=.0250,logam=None,ujung=0)
H=Helm(Z,AX=.1000,AF=.1180,AB=.1210,Yb=.040,Yt=.205,pang=2.1,profil=[(0,1),(.18,.985),(.40,.90),(.62,.735),(.80,.52),(.92,.30),(1,.03)]); H.kubah('topi',gulung=.0020)
q=H.tahap('pelat',30,[0,.10,.02]); xb=.022
# dua belahan perunggu kiri dan kanan, celah di tengah memperlihatkan kulit
def muka_belah(sg):
    def F(a,y,o=0.):      # a = jarak menyamping di denah puncak: dari dahi (-1) lewat samping ke tengkuk (1)
        a,y,o=np.broadcast_arrays(np.asarray(a,float),np.asarray(y,float),np.asarray(o,float)); f=np.clip(y/H.LP,0,.985); r=H.r_(f); g=np.arcsin(np.clip(xb/np.maximum(r*.118,xb*1.0001),0,1)); t=g+(np.pi-2*g)*(a+1)/2; return H(sg*t,f,.0020+o)
    return F
for sg in(1,-1):
    F=muka_belah(sg); ym=.168; K.lembar(f'{q}__perunggu_terang',lambda a,v,F=F:F(a,.004+ym*np.asarray(v)),np.linspace(-1,1,45),np.linspace(0,1,23),0.,.0012,H.luar)
    a=np.linspace(-1,1,45); v=np.linspace(0,1,23); bd=np.concatenate([F(a,0*a+.004),F(0*v+1,.004+ym*v),F(0*v-1,.004+ym*v[::-1])]); K.pipa(f'{q}__perunggu_terang',bd+u_(H.luar(bd))*.0010,.0016,True,ns=5)
    FP=lambda s_,o,F=F:F(np.interp(s_,[0,1,2,3],[-.90,.90,.80,-.80]),.004+ym*np.interp(s_,[0,1,2,3],[.10,.10,.90,.90]),o)
    jal=np.concatenate([np.stack([np.linspace(-.90,.90,24),0*np.arange(24)+.11],1),np.stack([np.linspace(.90,.55,15),np.linspace(.16,.90,15)],1),np.stack([np.linspace(-.55,-.90,15),np.linspace(.90,.16,15)],1)])
    P_=F(jal[:,0],.004+ym*jal[:,1],.0013); N_=u_(H.luar(P_))
    for p,n_ in zip(P_,N_): keping(K,f'{q}__topi',lambda a,y,o,p=p,n_=n_:(lambda a,y,o:p+np.stack([a,a,a],-1)*u_(np.cross([0,1.,0],n_))+np.stack([y,y,y],-1)*u_(np.cross(n_,np.cross([0,1.,0],n_)))+np.stack([o,o,o],-1)*n_)(*np.broadcast_arrays(np.asarray(a,float),np.asarray(y,float),np.asarray(o,float))),0.,0.,[(-.0030,-.0026),(.0030,-.0026),(0,.0034)],o=.0002,teb=.0003)
    jt=np.concatenate([np.stack([np.linspace(-.84,.84,40),0*np.arange(40)+.17],1),np.stack([np.linspace(.82,.48,26),np.linspace(.20,.88,26)],1),np.stack([np.linspace(-.48,-.82,26),np.linspace(.88,.20,26)],1)]); P_=F(jt[:,0],.004+ym*jt[:,1],.0012); paku(K,f'{q}__perunggu_terang',P_,H.luar(P_),.0012,.0010)
    c=F(np.array([0.]),np.array([.072]),.0012)[0]; n_=u_(H.luar(c[None])[0]); e1=u_(np.cross([0,1.,0],n_)); e2=np.cross(n_,e1); K.bola(f'{q}__perunggu_terang',c,.0085,(1,1,1),2)
    for R_,m in((.0135,16),(.0195,24)): a=np.arange(m)*2*np.pi/m; P_=c+R_*(np.cos(a)[:,None]*e1+np.sin(a)[:,None]*e2)-n_*(R_**2*3.6); paku(K,f'{q}__perunggu_terang',P_,np.repeat(n_[None],m,0),.0013,.0012)
    t,f=H.garis_puncak(0.,.004,61); P0=H(t,f,.0016)+[sg*(xb-.004),0,0]; nn=H.n(t,f); K.isi(f'{q}__perunggu',[Sj.pita(P0,np.cross(nn,np.gradient(P0,axis=0))/np.linalg.norm(np.cross(nn,np.gradient(P0,axis=0)),axis=1,keepdims=True),.0016,.0110)])
def dek(Kc,G,qq):
    A,B_=garis_tepi(G,34); p=G(A*.84,B_*.90); paku(Kc,f'{qq}__topi',p+[.0016,0,0],[[1.,0,0]],.0011,.0003); c=G(0.,.15); Kc.bola(f'{qq}__perunggu_terang',c+[.001,0,0],.0070,(.8,1,1),2)
    for R_,m in((.0115,14),(.0165,20)): a=np.arange(m)*2*np.pi/m; z=G(R_*np.cos(a)/.040,.15+R_*np.sin(a)/.080); paku(Kc,f'{qq}__perunggu_terang',z+[.0016,0,0],[[1.,0,0]],.0012,.0010)
H.pipi('perunggu_terang',engsel='topi',panjang=.160,y0=.030,tepi='perunggu_terang',dekor=dek,profil=((0,.034),(.12,.037),(.26,.030),(.42,.046),(.50,.047),(.62,.032),(.78,.026),(.90,.022),(1,.008)),tengah=((0,.002),(.26,-.002),(.46,.006),(.70,.006),(.88,.020),(1,.032)))
H.jambul_sikat('bulu_kuda',tinggi=.060,lebar=.010,alas='kayu_tombak',dudukan=.012,ekor=0,n=900)
KB=Kaku(); g=sarung_pedang(KB,.25,[(0,.0125),(.5,.0115),(.9,.0070),(1,.0008)],kulit='kulit_sarung',logam='perunggu',gelang=(.04,),nm='belati',gelang_h=.007,ujung=.020); gagang_pedang(KB,'belati__gading',GP=.032,lilit=0); palang_pedang(KB,'belati__besi_gelap',.005,L=.018,h=.0045,t=.0072); bonggol(KB,'belati__besi_gelap',-.032,'kacang',r=.012,t=.008); Z.gantung(KB,g,sisi=-1,tali='tali_kulit',tali_w=.0055)
T=Kaku(); tombak_lengkap(T,-1.10,1.11,.211,.0120,'tombak',besi='perunggu_terang',kayu='kayu_tombak',bentuk=((0,.30,.40,.55,.80,1),(.0088,.0092,.0200,.0250,.0160,.0006)))
S=Kaku(); SP=lonjong(.60,.60,bulge=.030,tegak=.030); dl,bl,HZ=perisai_bentuk(S,SP,tepi='kulit_sabuk',rt=.0075,TK=.009); z0=0.; h=np.array([0,.0016,.0035,.006,.022,.036,.044,.050,.066,.072]); r=np.array([.0525,.0520,.0460,.0240,.0222,.0170,.0085,.0055,.0030,.0008]); bubut(S,'perisai__perunggu_terang',h[::-1],r[::-1],40,R=np.array([[1.,0,0],[0,0,-1.],[0,1.,0]]),T=np.array([0,0,.0008])); th=np.arange(4)*np.pi/2+.6; paku(S,'perisai__perunggu_terang',np.stack([.044*np.sin(th),.044*np.cos(th),0*th+.0040],1),[[0,0,1.]],.0036,.0022)
e=np.linspace(0,2*np.pi,73)[:-1]; [S.pipa('perisai__tali_kulit',np.stack([q*np.sin(e),q*np.cos(e),0*e-.030*(q/.30)**2+.0012],1),.0012,True,ns=5) for q in(.270,.190)]
Z.selesai(['sepatu','tunik','sabuk','helm','belati','tombak','perisai'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0120,titik=(-.40,-.52,.225),lantai=-1.10),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=HZ,r=.0098))
