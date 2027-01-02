# Pemakai helm bertanduk Vekso, Denmark, sekitar 900 SM: dua helm upacara dari Brons Mose, pakaian wol dari peti kayu ek, kapak upacara, perisai dan pedang perunggu
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/greek/kit.py').read(),'greek/kit.py','exec'))
exec(compile(open('/home/claude/zirah/bengkel/europe/bronze.py').read(),'europe/bronze.py','exec'))
Z=Zirah('vekso'); K=Z.K
Z.bahan('perunggu','perunggu_terang','linen','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu','tali_pegangan','papan','rambut_kepala','tepi_sepatu','bulu_kuda',wol_cokelat='wol #5a4230',wol_kaki='wol #8a7355',wol_jubah='wol #3f2f24',tepi_jubah='wol #6b5138',kulit_sepatu='kulit #7a5434',tanduk_gagang='polos #3a2a1e')
Z.selubung_kaki('sepatu','wol_kaki',atas=yA+.125,bawah=yA-.006,naik=.0052,tebal=.0074,gel=.045,n=13000)
Z.sepatu('sepatu','kulit_sepatu',tinggi=.028,tepi='tepi_sepatu')
# kain badan: dililit dari dada sampai lutut, digantung dua tali kulit di bahu
Z.baju('kain','wol_cokelat',hem=-1.085,leher=-.135,lengan=0,longgar=.005,kibar=.032,lipat=.014,nl=7,ikat=-.600,cekik=.012,belah=(('samping',-.80),))
Z.potong_bidang(('kain',),[0,-.262,0],[0,1.,0])
g=Grid(Z.lo,Z.lo+(np.array(Z.B.shape)-.5)*Z.h,Z.h); T_=g.Y>-.262; Z.B=np.where(T_,_baca('dT'),Z.B).astype(F4); Z.L=np.where(T_,_baca('dA'),Z.L).astype(F4); Z.kunci=hashlib.sha1((Z.kunci+'kain').encode()).hexdigest()
Z.pita_badan('kain','tepi_jubah',-.290,-.262,off=.0004,teb=.0022)
for s in(1,-1):      # tali bahu menempel di kulit bahu dan ikut bergerak bersama bahu (bukan benda kaku)
    Z.K=Kaku(); c_,N_=Z.tali_badan('x','x',[[.092*s,-.286,.085],[.104*s,-.215,.050],[.112*s,-.165,-.025],[.106*s,-.200,-.110],[.092*s,-.286,-.135]],w=.0100,teb=.0032,off=.0032,n=60); Z.K=K
    m=Sj.pita(c_,u_(np.cross(np.gradient(c_,axis=0),N_)),.0032,.0100); m=(m[0],m[1],m[2],np.zeros((len(m[0]),2))); W_=bobot_titik(m[0]); k='kain__kulit_sabuk'
    Z.J[k],Z.W[k]=(sambung([Z.J[k],m]),np.concatenate([Z.W[k],W_])) if k in Z.J else (m,W_)
    for i in(3,-4): paku(K,'kain__perunggu_terang',(c_[i]+N_[i]*.0016)[None],[N_[i]],.0046,.0030)
Z.sabuk('sabuk','kulit_sabuk',y=-.600,w=.0190,ujung=.20,logam=None); Z.cakram_sabuk('sabuk','perunggu_terang',r=.027,bonggol_=.008,cincin_=2)
Z.tambah_medan(('sabuk__',))
Z.rambut(janggut=False,nm='rambut',garis=((0,.064),(.55,.060),(.95,.030),(1.25,-.030),(1.50,-.060),(1.75,-.085),(2.10,-.110),(3.15,-.118)),tebal=.0090)
H=Helm(Z,AX=.1030,AF=.1250,AB=.1270,Yb=.012,Yt=.182,pang=2.1,profil=[(0,1),(.18,.985),(.38,.93),(.57,.82),(.74,.655),(.88,.435),(.97,.19),(1,.03)])
H.kubah('perunggu_terang',gulung=.0016); b='__perunggu_terang'
# kisi bonggol besar kecil di kedua sisi
q=H.tahap('bonggol',40,[0,.02,.05]); rg=np.random.default_rng(4); P_=[];N_=[]
for j,(f,m,r) in enumerate(((.135,26,.0046),(.215,24,.0062),(.300,22,.0050),(.385,20,.0064),(.470,18,.0050),(.555,14,.0060),(.640,12,.0046),(.730,8,.0052))):
    for i in range(m):
        t=(i+.5*(j%2))/m*2*np.pi; d=q_(t); R_=float(H.Re(t)*H.r_(f))
        if min(d,180-d)/57.3*R_<.017 or (d<34 and f>.24) or (abs(d-90)<15 and f>.50): continue
        paku(K,q+b,H(t,f,.0012),H.n(t,f),r*(1+.12*np.sin(i*2.1)),r*.72)
# kapal matahari di tepi bawah: deret bintik kecil, haluannya kepala unggas air
for f in(.030,.062): t=np.linspace(0,2*np.pi,118)[:-1]; paku(K,q+b,H(t,0*t+f,.0012),H.n(t,0*t+f),.0019,.0014)
for s in(1,-1):
    for t0,z in((20,1),(160,-1)):
        R_=float(H.Re(W(t0))); g2=np.array([(-.010,-.0075),(-.002,-.004),(.001,.003),(-.001,.009),(.004,.0145),(.011,.0135),(.020,.008)])*[z,1]; p=Cs(range(7),g2)(np.linspace(0,6,25)); K.pipa(q+b,H(W(t0)*s+s*p[:,0]/R_,.075+p[:,1]/H.LP,.0024),np.interp(np.linspace(0,1,25),[0,.6,.8,1],[.0017,.0017,.0024,.0008]),ns=6)
# pita silang dan jambul beralur dengan paruh kait
q=H.tahap('jambul_logam',22,[0,.10,.02]); t,f=H.garis_puncak(0.,.50,61); tb,fb=H.garis_puncak(0.,.04,61); i0=30; t=np.r_[t[:31],tb[31:]]; f=np.r_[f[:31],fb[31:]]
n0=np.array(H.n(t,f)); n0[:,0]=0; n0=u_(N.gaussian_filter1d(u_(n0),3,axis=0,mode='nearest')); PJ=H(t,f,.0012); hj=np.interp(np.linspace(0,1,61),[0,.12,.6,1],[.016,.020,.018,.006])
for x in(-.0058,.0058): K.isi(q+b,[Sj.pita(PJ+n0*(hj/2)[:,None]+[x,0,0],n0,.0018,hj/2+.001)]) if False else None
def lambung(x0,x1,h0,h1):      # lembar tegak atau dasar alur di sepanjang jambul
    v=np.linspace(0,1,5)[None,:,None]; A=PJ+n0*h0[:,None]+[x0,0,0]; B=PJ+n0*h1[:,None]+[x1,0,0]; return A[:,None]*(1-v)+B[:,None]*v
for s in(1,-1):
    for x,ar in((.0078,1),(.0050,-1)):
        S=lambung(s*(x+.0035*(ar>0)),s*x,0*hj-.002,hj); m=kisi(S); K.tambah(q+b,m[:3] if m[1][:,0].sum()*s*ar>0 else (m[0],-m[1],m[2][:,::-1]))
    K.pipa(q+b,PJ+n0*hj[:,None]+[s*.0064,0,0],.0019,ns=7)
m=kisi(lambung(-.0052,.0052,hj*.45,hj*.45)); K.tambah(q+b,m[:3] if (m[1]*np.repeat(n0,5,0)).sum()>0 else (m[0],-m[1],m[2][:,::-1]))
p0=PJ[0]+n0[0]*.008; K.pipa(q+b,halus_garis([p0+[0,.004,-.004],p0+[0,-.006,.008],p0+[0,-.018,.016],p0+[0,-.030,.014],p0+[0,-.036,.004],p0+[0,-.030,-.002]],6)[:,:] if False else Cs(range(5),np.array([p0+[0,.006,-.006],p0+[0,-.004,.010],p0+[0,-.018,.018],p0+[0,-.032,.014],p0+[0,-.036,.004]]))(np.linspace(0,4,25)),np.interp(np.linspace(0,1,25),[0,.3,.8,1],[.0095,.0090,.0062,.0030]),ns=12)
for s in(1,-1): y=np.linspace(.50,.96,15); K.isi(q+b,[Sj.pita(H(s*np.pi/2+0*y,y,.0022),np.repeat([[0,0,1.]],15,0),.0014,.0085)]); p=H(s*np.pi/2,.90,.002); n_=H.n(s*np.pi/2,.90); K.pipa(q+b,np.array([p-n_*.002,p+n_*.017,p+n_*.018]),np.array([.0052,.0052,.0042]),ns=12)
H.jambul_kuda('bulu_kuda',tinggi=.040,lebar=.0072,f0=.30,ekor=.10,n=430,r=.0013,dudukan=.010,dari=.17,sampai=.97)
# mata dan alis
q=H.tahap('mata',20,[0,.03,.14])
for s in(1,-1):
    t0,f0=W(20.5)*s,.43; p=H(t0,f0,.0005); n_=H.n(t0,f0); K.bola(q+b,p+n_*.002,.0185,(1,1,.9),3); R_=float(H.Re(t0)*H.r_(f0)); a=np.linspace(0,2*np.pi,33)[:-1]; K.pipa(q+b,H(t0+.0212*np.cos(a)/R_,f0+.0212*np.sin(a)/H.LP,.0014),.0017,True,ns=6)
    a=np.linspace(W(8),W(176),21); K.pipa(q+b,H(t0+s*.0285*np.cos(a)/R_,f0+.006/H.LP+.0300*np.sin(a)/H.LP,.0016),np.interp(a,[0,1.5,3.1],[.0020,.0034,.0024]),ns=8)
# tanduk berbentuk S di soket bundar
q=H.tahap('tanduk',12,[0,.24,.02]); ps=H(np.pi/2,.58,0.); ns_=u_(H.n(np.pi/2,.58)+[.3,0,0]); c=tanduk_(K,q+b,[ps-ns_*.004,ps+ns_*.040,ps+[.088,.070,-.022],ps+[.082,.150,-.026],ps+[.052,.225,.004],ps+[.036,.268,.050],ps+[.032,.272,.078]],[(0,.0135),(.3,.0128),(.7,.0105),(1,.0088)],n=64,ns=16,cincin=((.035,.0185,.007),(.085,.0155,.004),(.925,.0120,.003),(.985,.0160,.004)))
for s in(1,-1): pu=c(.985)*[s,1,1]; d=u_(c(.985,1)*[s,1,1]); K.pipa(q+b,np.array([pu,pu+d*.0045]),np.array([.0158,.0110]),ns=18)
# pedang di pinggul kiri
LB=.56; lb=[(0,.0175),(.10,.0150),(.55,.0185),(.80,.0150),(1,.0012)]
KP=Kaku(); g=sarung_pedang(KP,LB,lb,logam='perunggu',gelang=(.05,.17),nm='pedang',gelang_h=.006,ujung=.030); gagang_perunggu(KP,'pedang','perunggu_terang',jenis='cakram',isi='tanduk_gagang'); Z.gantung(KP,g,sisi=1)
Z.jubah('jubah','wol_jubah',y1=-1.17,y0=-.138,profil=([.150,.165,.20,.25,.32,.45],[174.,150.,110.,98.,72.,66.]),tebal=.0036,ruang=.016,lipat=.009,batas=.252,kembang=.05,tepi='tepi_jubah',tepi_w=.014,tepi_rapat=True,bros='perunggu_terang',bros_jenis='bundar',halangan=('pedang',))
# kapak upacara berbilah sabit lebar di tangan kanan
T=Kaku(); kapak(T,'kapak',yk=.46,YP=-.36,r=.0135,logam='perunggu_terang',kayu='kayu',depan=.155,atas=.105,bawah=.105,leher=.022,belakang=.040); bubut(T,'kapak__perunggu_terang',[.395,.397,.400,.520,.523,.526],[.0140,.0185,.0190,.0190,.0185,.0140],20); bubut(T,'kapak__perunggu_terang',[.526,.530,.540,.546],[.0140,.0170,.0150,.0004],20)
# perisai perunggu tipis
S=Kaku(); R=.330; rb=lambda a,r:.0042*(g_(r-.36,.016)+g_(r-.58,.016)+g_(r-.79,.016))+.0052*g_(r-.985,.02)
dl,bl=perisai_lingkar(S,R,.022,TK=.0030,muka='perunggu_terang',dalam='perunggu',tepi='perunggu_terang',rt=.0042,relief=rb,pegang=('tengah',-.050),paku_pegang='perunggu_terang'); zf=lambda r:-.022*(r/R)**2
cakram_z(S,'perisai__perunggu_terang',R,[(.0004,.034),(.022,.031),(.044,.021),(.060,.009),(.068,.0016),(.0685,-.002)])
for r,m,d in((.090,24,.0062),(.157,42,.0062),(.226,60,.0062),(.292,78,.0062)): a=np.arange(m)*2*np.pi/m; paku(S,'perisai__perunggu_terang',np.stack([r*np.sin(a),r*np.cos(a),0*a+zf(r)+.0002],1),[[0,0,1.]],d,.0046)
Z.ikut=dict(rambut='helm')
Z.selesai(['sepatu','kain','sabuk','pedang','jubah','helm','kapak','perisai'],'helm',kanan=dict(K=T,grup='kapak',nama='kapak',r=.0135,titik=(-.36,-.50,.27),poros=(-.06,1.,.14),mata=(-.35,0,1.)),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=[0,0,-.050],r=.0098))
