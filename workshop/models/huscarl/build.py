# Huscarl di Hastings, 14 Oktober 1066, menurut Permadani Bayeux: rantai selutut dengan tudung, helm kerucut, kapak Dane dua tangan, perisai layang-layang di punggung, pedang, kumis
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/europe/early.py').read(),'europe/early.py','exec'))
Z=Zirah('huscarl'); K=Z.K
Z.bahan('baja','besi','besi_gelap','linen','kulit_muda','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','papan','tali_pegangan','gagang','rambut_kepala',rantai='rantai #8f9299',besi_helm='besi #7e8187',kaus='wol_halus #26364e',sepatu_='kulit #3a2a20',sepatu_t='kulit #6a4a2e',wol_tunik='wol_halus #8b3a28',oker='kulit #b98a44',muka='wol_halus #24405c',tepi_perisai='kulit #b07f3c',oker_cat='polos #c19a4e'); Z.BH['rantai']['ubin']=.028
Z.celana('celana','kaus',bawah=-1.56,prof=((-.72,.006),(-.95,.007),(-1.10,.004),(-1.20,.002),(-1.55,.0012)),lipat=.0016,n=9500)
Z.sepatu('sepatu','sepatu_',tinggi=.056,tepi='sepatu_t',lancip=.010)
Z.baju('tunik','wol_tunik',hem=-1.040,lengan=ALL-.008,longgar=.002,lengan_prof=[(0,.003),(.25,.004),(.42,.004),(ALL,.0012)],kibar=.022,lipat=.012,ikat=-.590,leher=-.150,n=11000)
Z.baju('rantai','rantai',hem=-1.100,lengan=.390,tebal=.0052,longgar=.004,lengan_prof=[(0,.004),(.22,.005),(.30,.008),(.390,.014)],kibar=.038,lipat=.014,ikat=-.590,belah=[('depan',-.80),('belakang',-.80)],leher=-.140,tepi='oker',tepi_w=.018,tepi_di=('hem','lengan'),n=27000); kain_ketiak(Z,'rantai','rantai')
Z.rambut(janggut=False,n=3500)
F_=np.minimum(Z.B,.2)      # kumis: untaian dari bawah hidung ke sudut mulut
for sg in(1,-1):
    for i in range(5):
        e=np.linspace(0,1,12); x=sg*(.0025+.040*e); y=-.0500-.0022*i*(1-.3*e)-.006*e-.030*np.clip(e-.45,0,1)**1.6; d=u_(np.stack([x,0*x,.088+0*x],1)); c=np.stack([0*x,y,0*x],1); r=radius(F_,Z.lo,Z.h,c,d,.16); r=N.gaussian_filter1d(r,1.,mode='nearest'); K.pipa('kumis__rambut_kepala',c+d*(r+.0012+.0010*np.sin(np.pi*e))[:,None],.0021*np.interp(e,[0,.2,.7,1],[.8,1.1,.9,.25]),ns=6)
Z.tudung('tudung','rantai',rb=.158,muka=((0,-.018),(.058,.066)),n=15000)
LB=.77; lb=[(0,.0255),(.3,.0240),(.7,.0205),(.90,.0150),(.97,.0080),(1,.0004)]; KP=Kaku(); g=sarung_pedang(KP,LB,lb,logam='besi',gelang=(.070,),nm='pedang',ujung=.040); palang_pedang(KP,'pedang__besi_gelap',.012,L=.072,h=.0058,t=.0085); gagang_pedang(KP,'pedang__gagang'); palang_pedang(KP,'pedang__besi_gelap',-.050,L=.030,h=.0035,t=.0085)
e=np.linspace(-1,1,13); balok(KP,'pedang__besi_gelap',-.0665+.0125*np.sin(e*np.pi/2),np.maximum(.0265*np.sqrt(np.clip(1-e**2,0,1))**.9,.0010),np.maximum(.0098*np.sqrt(np.clip(1-e**2,0,1)),.0008),2.2)
Z.sabuk('sabuk','kulit_sabuk',y=-.600,w=.0130,logam='besi',ujung=.14); U_tanpa=np.minimum(Z.B,.2); R_p,T_p,A_p=gantung_tetap(Z,KP,[(.0245,.020,0.),(-.0240,.090,0.)],25,8,5,(.2105,-.655,-.090),g[0],logam='besi'); Z.tambah_medan(('pedang',))
# ================= helm kerucut =================
H=Helm(Z,AX=.1030,AF=.1210,AB=.1220,Yb=.030,Yt=.222,pang=2.05,profil=[(0,1),(.14,.97),(.32,.855),(.52,.655),(.72,.415),(.88,.190),(1,.030)]); H.kubah('besi_helm',teb=.0016,gulung=0,lapis='kulit_muda')
H.pita_tegak('besi_gelap',4,.0155,.0060,.06,.975,teb=.0014,paku_='besi',jarak=.030,nm='rusuk',cembung=.0012); H.pita_datar('besi_gelap',0,.115,paku_='besi',jarak=.030); H.hidung('besi_gelap',w=.0125,panjang=.066,teb=.0030,f0=.10,ujung=1.25); H.puncak('besi_gelap',((0,.0110),(.003,.0095),(.007,.0040),(.011,.0005)))
# ================= perisai layang-layang disandang di punggung =================
S=Kaku(); HW,HH=.560,1.120; D_,B_,Sf=perisai_lengkap(S,'tetes',HW,HH,cekung=.060,TK=.009,pegang=('tengah',-.024)); 
bo=np.array([0,.170]); zb=float(Sf(*bo)[...,2]) if False else None
def di_muka(x,y):      # tinggi muka depan perisai di (x,y)
    V=S.hasil()['perisai__muka'][0]; i=cKDTree(V[:,:2]).query([x,y],k=8)[1]; return float(V[i,2].max())
R_=np.array([[1.,0,0],[0,0,-1.],[0,1.,0]]); z_=di_muka(0,.170); e=np.linspace(0,np.pi/2,8); bubut(S,'perisai__besi',np.r_[-.004,.0022,.0030,np.sin(e)*.030+.003],np.r_[.060,.0585,.0450,np.maximum(np.cos(e)*.0430,.0003)],32,R=R_,T=np.array([0,.170,z_]))
for k in range(6): a=W(60*k+30); x,y=.135*np.sin(a),.170+.135*np.cos(a); e=np.linspace(0,np.pi/2,5); bubut(S,'perisai__besi',np.r_[-.004,np.sin(e)*.0060+.0006],np.r_[.0120,np.maximum(np.cos(e)*.0115,.0002)],16,R=R_,T=np.array([x,y,di_muka(x,y)]))
G=S.hasil(); U=U_tanpa; rot=W(-10); cr,sr=np.cos(rot),np.sin(rot); best=None; A0=np.concatenate([titik_permukaan(np.asarray(m[0]),m[2],.012) for m in G.values()])
def M(V,tl): V=np.stack([-(V[:,0]*cr-V[:,1]*sr),V[:,0]*sr+V[:,1]*cr,-V[:,2]],1); c,s_=np.cos(tl),np.sin(tl); return np.stack([V[:,0],V[:,1]*c-V[:,2]*s_,V[:,1]*s_+V[:,2]*c],1)
for td in np.arange(-4,15,2.):      # miringkan sampai papan serapat mungkin dengan punggung
    A_=M(A0,W(td)); yo=-.170-A_[:,1].max()
    for zo in np.arange(-.08,-.42,-.004):
        d=sampel(U,Z.lo,Z.h,A_+[0,yo,zo])
        if d.min()>.004: break
    r=float(np.mean(d[(np.abs(A_[:,0])<.12)])); best=min(best or (9,),(r,float(td),float(zo),float(yo)))
print('perisai punggung',[round(x,3) for x in best]); td=W(best[1]); T_=np.array([0,best[3],best[2]]); A_=M(A0,td); M0=M; M=lambda V:M0(V,td)
for nm,m in G.items(): K.tambah(nm,(M(np.asarray(m[0]))+T_,M(np.asarray(m[1])),np.asarray(m[2]))+((m[3],) if len(m)>3 else ()))
inti=cKDTree(A_+T_)
def ke_perisai(p):      # sambungan tali ke papan: titik papan terdekat di belakangnya
    i=inti.query(p)[1]; return (A_+T_)[i]
Z.BT=mx(Z.B,Z.dT-.020)      # hanya permukaan badan, supaya tali di bawah ketiak tidak terdorong lengan baju
c,N_=Z.tali_badan('perisai','tali_kulit',[[-.105,-.190,-.105],[-.100,-.140,-.030],[-.085,-.190,.070],[-.020,-.330,.115],[.090,-.450,.105],[.155,-.490,.035],[.170,-.490,-.030],[.150,-.480,-.105]],w=.0120,teb=.0028,n=70,off=.0042); del Z.BT
nd=-M0(np.array([[0,0,1.]]),td)[0]; print('pedang ke perisai mm',round(float(inti.query(A_p)[0].min())*1000,1))
ujung_ke_papan(Z,'perisai__tali_kulit','perisai__besi',c,N_,0,1,A_+T_,nd,(0,-1,0),geser=(0,-.02,-.05)); ujung_ke_papan(Z,'perisai__tali_kulit','perisai__besi',c,N_,-1,-5,A_+T_,nd,(-1,0,0))
tali_ikut_badan(Z,'perisai__tali_kulit')
# ================= kapak Dane =================
T=Kaku(); YK,YP=.60,-.62; kapak(T,'kapak',yk=YK,YP=YP,r=.0140,logam='baja',kayu='kayu_tombak',depan=.185,atas=.118,bawah=.128,leher=.017,belakang=.022)
pr=u_(np.array([-.36,1.,.12])); gk=np.array([-.20,-.40,.285]); mt=np.array([-1.,-.3,.35]); mt=u_(mt-pr*(pr@mt))
Z.ikut=dict(kumis='rantai',janggut='rantai',ketiak='tunik'); hitung(Z,24,T=T)
ketiak_rapi(Z,'rantai__rantai','tunik__wol_tunik','rantai__rantai_k')
Z.selesai(['celana','sepatu','tunik','rantai','tudung','sabuk','pedang','helm','perisai','kapak'],'helm',kanan=dict(K=T,grup='kapak',nama='kapak',r=.0142,titik=gk.tolist(),poros=pr.tolist(),mata=mt.tolist(),dua_tangan=dict(r=.0142,nama='kapak_kiri',titik=(gk-pr*.27).tolist(),poros=pr.tolist())))
sembunyi_ketiak(Z,'rantai')
