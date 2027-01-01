# kancing dolama, ikat pinggang, belati, kapak kecil, pedang kilij, tanduk mesiu dan kantong peluru -> bawaan.npy; senapan sumbu -> tufek.npy
from toolkit import *
K=Kaku(); KN=muat('kain.npy'); DL=awan_titik(KN['dolama__kain_dolama'][:3],KN['dolama__lis_dolama'][:3],h=.005); q=np.load(SINI+'luar_jubah.npz'); KZ=Kulit(q['jk'],q['lo'],float(q['h'])); BD=DL[(np.abs(DL[:,0])<.19)&(DL[:,1]<-.30)]
# kancing dan simpul tali di depan
y=np.linspace(-.165,-.500,12); z=np.array([DL[(np.abs(DL[:,0])<.012)&(np.abs(DL[:,1]-v)<.012)&(DL[:,2]>0)][:,2].max() for v in y]); z=N.gaussian_filter1d(z,1,mode='nearest')
K.pipa('dolama__lis_dolama',np.stack([0*y-.004,y,z+.0012],1),.0022,ns=6)
for v,w in zip(y,z):
    K.bola('dolama__kuningan',np.array([.004,v,w+.0050]),.0052,(1,1,1),1); [K.pipa('dolama__lis_dolama',KZ.tempel(np.array([[.004+sx*.006,v,w+.004],[.004+sx*.018,v+.002,w+.004],[.004+sx*.032,v,w+.004],[.004+sx*.036,v-.004,w+.004]]),.0018,4),.0019,ns=5) for sx in(1,-1)]
# ---- ikat pinggang: empat lilitan yang saling menindih
SB=[]
for i,(y0,mir,of) in enumerate(((-.535,.03,.0022),(-.566,-.04,.0050),(-.598,.05,.0030),(-.630,-.02,.0054))):
    c,nn,L=lingkar(BD,np.array([0,y0,0]),u_(np.array([mir,1.,0])),.040,off=of,ikut=.5); sabuk(K,'kusak__kain_kusak',c,nn,.041,.0050); SB.append((c,nn))
SP=awan_titik(*[m[:3] for n,m in K.hasil().items() if n.startswith('kusak')],h=.004); SD=np.concatenate([DL,SP])
# ujung kain yang menggantung di kiri depan
v=np.linspace(0,1,15); u=np.linspace(-1,1,9); U,V_=np.meshgrid(u,v,indexing='ij'); P0=np.stack([.095+.045*U*(1+.10*V_)+.010*V_,-.620-.270*V_,0*U+.5],-1); t_=cKDTree(SD[:,:2]); dp=SD[SD[:,2]>-.02]; tk=cKDTree(dp[:,:2]); zz=np.array([dp[tk.query_ball_point(p,.016),2].max() for p in P0[...,:2].reshape(-1,2)]).reshape(U.shape); zz=N.gaussian_filter(N.maximum_filter(zz,3),(1.2,1.6),mode='nearest')+.0040+.0030*np.sin(U*7); P0[...,2]=zz
for sg in(1,-1):
    G=P0+[0,0,sg*.0016]; m=kisi(G); uv=np.stack([V_*1.1,(U+1)/2],-1).reshape(-1,2); m=m[:3] if m[1][:,2].sum()*sg>0 else (m[0],-m[1],m[2][:,::-1]); K.tambah('kusak__kain_kusak',(*m,uv))
g=np.random.default_rng(5); e=P0[:,-1]; us=np.linspace(0,8,26); [K.pipa('kusak__rumbai',(lambda p:np.stack([p+[g.normal(0,.0015)*s,-.040*s*(1+.1*g.normal()),.002*s] for s in np.linspace(-.06,1,4)]))(np.array([np.interp(k,np.arange(9),e[:,j]) for j in range(3)])),.0017,ns=4) for k in us]
# ---- belati terselip miring di depan kanan
def taruh(KH,nama,pg,ax,nl,jarak=.0045,dorong=(.0,.09)):      # benda bersumbu y, muka +z ke luar; didorong keluar sampai tidak menyentuh SD
    ax=u_(np.array(ax,float)); nl=np.array(nl,float); nl=u_(nl-ax*(nl@ax)); R=np.stack([np.cross(ax,nl),ax,nl],1); A=np.concatenate([titik_permukaan(m[0],m[2],.006) for m in KH.hasil().values()]); kt=cKDTree(SD)
    for d in np.arange(*dorong,.002):
        T=np.array(pg)+nl*d
        if kt.query(A@R.T+T)[0].min()>jarak: break
    print(nama,'didorong',round(d,3)); [K.tambah(n,(np.asarray(m[0])@R.T+T,np.asarray(m[1])@R.T,*m[2:])) for n,m in KH.hasil().items()]; return R,T
KH=Kaku(); B=lambda nm,y,w,t,pang=2.6,nn=16:balok(KH,nm,np.asarray(y,float),w,t,pang,nn=nn)
B('belati__kulit_sarung',[-.215,-.214,-.19,-.05,-.001,0],[.0050,.0085,.0110,.0150,.0160,.0155],.0062); B('belati__besi',[-.222,-.221,-.192,-.190],[.0035,.0070,.0112,.0108],[.005,.0070,.0072,.0066]); B('belati__besi',[-.030,-.029,-.003,-.002],.0172,.0074); B('belati__kayu_gagang',[.0005,.001,.03,.07,.090,.0920],[.0150,.0160,.0098,.0110,.0150,.0120],[.0070,.0076,.0070,.0074,.0084,.0070],2.2); B('belati__besi',[.090,.0905,.098,.1020],[.0140,.0165,.0150,.0060],[.0080,.0092,.0084,.0040],2.2)
taruh(KH,'belati',[-.060,-.560,.085],[-.50,.86,0],[-.30,.05,1.])
# ---- kapak kecil terselip di punggung kanan
KH=Kaku(); B('kapak__kayu',[-.330,-.329,-.20,.10,.150,.1510],[.0095,.0105,.0098,.0100,.0110,.0100],[.0120,.0130,.0118,.0120,.0130,.0120],2.2); B('kapak__besi',[.098,.0985,.1415,.1420],.0150,.0175,3.)
yy=np.linspace(.0995,.1405,7); f=np.linspace(0,1,9); G=lambda sg:np.stack([np.stack([.0135+.085*f,.120+(v-.120)*(1+2.1*f**1.8)-.006*f**2,0*f+sg*(.0085*(1-f)**1.1+.0007)],1) for v in yy])
for sg in(1,-1): m=kisi(G(sg)); KH.tambah('kapak__besi',m[:3] if m[1][:,2].sum()*sg>0 else (m[0],-m[1],m[2][:,::-1]))
for j in(0,-1): a=np.stack([G(1)[j],G(-1)[j]],0); m=kisi(a); KH.tambah('kapak__besi',m[:3] if m[1][:,1].sum()*(1 if j else -1)>0 else (m[0],-m[1],m[2][:,::-1]))
KH.pipa('kapak__besi',(G(1)[:,-1]+G(-1)[:,-1])/2,.0011,ns=5); B('kapak__besi',[.108,.1085,.1315,.1320],[.0220,.0225,.0225,.0220],.0120,3.)
taruh(KH,'kapak',[-.090,-.600,-.130],[-.55,.83,-.05],[-.25,0,-1.])
# ---- kilij berlengkung di kiri, sarung kulit hitam, logam besi
AL=np.concatenate([SD,awan_titik(KN['celana__kain_celana'][:3],KN['betis__kain_betis'][:3],h=.008),awan_titik(*[m[:3] for n,m in K.hasil().items() if n.startswith(('kusak','belati'))],h=.005)])
c,nn=SB[2]; LK=.17; lengkung=lambda m:(lambda V:(np.stack([V[:,0]-LK*np.clip(-V[:,1],0,None)**2,V[:,1],V[:,2]],1),*m[1:]))(np.asarray(m[0],float)); KH=Kaku(); LS=.790; w_,t_=.0215,.0085; W_=lambda y:np.interp(y,[-LS,-LS+.05,-.22,-.10,0],[w_*.78,w_*.98,w_*1.02,w_*.95,w_])
yy=np.r_[-LS,np.linspace(-LS+.002,-.004,26),0]; B('kilij__kulit_sarung',yy,W_(yy)*np.r_[.88,np.ones(26),1],t_); yy=np.r_[-LS-.010,np.linspace(-LS-.008,-LS+.085,8),-LS+.086]; B('kilij__besi',yy,np.r_[w_*.5,W_(yy[1:-1])*np.linspace(.86,1.02,8)+.0008,w_*.9],t_+.0012)
for y0 in(-.060,-.300): yy=np.array([y0-.0125,y0-.0115,y0+.0115,y0+.0125]); B('kilij__besi',yy,W_(yy)+.0020,t_+.0018); gelung(KH,'kilij__besi',np.array([w_+.0085,y0,0]),np.array([1.,0,0]),np.array([0,1.,0]),.0080,.0080,r=.0019)
B('kilij__besi',[.0006,.0012,.0110,.0118],[.0720,.0750,.0740,.0700],[.0066,.0074,.0072,.0062],3.); B('kilij__besi',[-.034,-.0330,.044,.0450],[.0035,.0065,.0065,.0035],t_+.0032,3.)
G_=Kaku(); balok(G_,'kilij__kulit_gagang',np.array([.0110,.0116,.035,.060,.085,.110,.1180]),[.0125,.0132,.0118,.0120,.0128,.0160,.0130],[.0096,.0100,.0092,.0094,.0098,.0108,.0092],2.3,nn=16)
for nm,m in G_.hasil().items(): V=np.array(m[0]); V[:,0]+=3.2*np.clip(V[:,1]-.062,0,1)**2*2; KH.tambah(nm,(V,*m[1:]))
H={nm:lengkung(m) for nm,m in KH.hasil().items()}; kt=cKDTree(AL); lg=lengan_siaga('ki',np.concatenate([KN['kemeja__kain_kemeja'][0],KN['dolama__kain_dolama'][0]])); R,T=sandang(K,H,1,arah_pedang((0,10,20,30),(44,50,56,62)),[w_,-.070,0],-.720,(-.04,0,.04,.08),kt,lg,ideal=52,nama='kilij')
c2,nn2,_=lingkar(SD[(np.abs(SD[:,0])<.19)],np.array([0,-.612,0]),u_(np.array([.12,1.,0])),.018,off=.0030,ikut=.3); sabuk(K,'kilij__kulit_sabuk',c2,nn2,.018,.0030)
for y0 in(-.060,-.300): p1=R@np.array([(w_+.0165)-LK*y0**2,y0,0])+T; i=int(np.argmin(np.linalg.norm((c2-p1)*[1,.5,1],axis=1))); s=c2[i]; n_=u_(s*[1,0,1]); tali_antara(K,'kilij__kulit_sabuk',s+n_*.0040,p1,kt,r=.0034); gelung(K,'kilij__besi',s+n_*.0020,n_,np.array([0,1.,0]),.0130,.0058)
# ---- tanduk mesiu dan kantong peluru di tali silang dari bahu kiri ke pinggul kanan
SD=np.concatenate([DL,awan_titik(*[m[:3] for n,m in K.hasil().items()],h=.005)]); ax=u_(np.array([.66,.75,0])); ab=np.array([-.165,-.640]); aa=np.array([.085,-.170]); tt=u_(aa-ab); nb=np.array([tt[1],-tt[0],0]); D2=SD[(np.abs(SD[:,0])<.20)&(SD[:,1]<-.10)&(SD[:,1]>-.72)]
D2=D2[(np.hypot(D2[:,0]-.17,D2[:,1]+.2)>.05)]; c3,nn3,_=lingkar(D2,np.array([(aa[0]+ab[0])/2,(aa[1]+ab[1])/2,-.01]),nb,.016,off=.0026,ikut=.25); sabuk(K,'mesiu__kulit_sabuk',c3,nn3,.016,.0028)
iL=int(np.argmin(c3[:,1])); pL=c3[iL]; print('titik terendah tali',pL.round(3)); KT=awan_titik(KN['celana__kain_celana'][:3],h=.008); SD=np.concatenate([SD,KT])
KH=Kaku(); yy=np.linspace(0,.215,16); s=yy/.215; w=.0060+.0270*(s**.8); H_=Kaku(); balok(H_,'mesiu__tanduk',yy,w,w*.78,2.,nn=18); balok(H_,'mesiu__kuningan',np.array([.2140,.2146,.2200,.2240]),[.0330,.0345,.0335,.0150],[.0260,.0272,.0262,.0110],2.,nn=18); balok(H_,'mesiu__kuningan',np.array([-.030,-.0295,-.004,.014,.0146]),[.0035,.0045,.0065,.0092,.0080],[.0035,.0045,.0060,.0076,.0066],2.,nn=12); balok(H_,'mesiu__kuningan',np.array([.150,.1505,.1590,.1595]),[.0278,.0292,.0298,.0284],[.0218,.0232,.0238,.0224],2.,nn=18)
for nm,m in H_.hasil().items(): V=np.array(m[0]); V[:,0]+=1.5*(V[:,1]-.10)**2; KH.tambah(nm,(V,*m[1:]))
R1,T1=taruh(KH,'tanduk',[pL[0]-.005,-.860,.060],[.15,1.,-.10],[-.85,0,.55],dorong=(-.02,.16))
KH=Kaku(); yy=np.array([-.085,-.083,-.060,-.030,-.004,0]); balok(KH,'mesiu__kulit_kantong',yy,[.022,.030,.037,.036,.031,.029],[.010,.015,.019,.018,.013,.010],2.6,nn=20); balok(KH,'mesiu__kulit_sabuk',np.array([-.046,-.0445,-.002,.006,.0068]),[.022,.0300,.0372,.0300,.0280],[.0185,.0205,.0202,.0120,.0100],2.6,nn=20); KH.bola('mesiu__kuningan',np.array([0,-.038,.0215]),.0060,(1,1,.7),1)
R2,T2=taruh(KH,'kantong',[pL[0]+.030,-.705,.115],[.05,1.,0],[-.50,0,.85],dorong=(-.04,.14)); kt=cKDTree(SD)
for R_,T_,y0 in((R1,T1,.155),(R1,T1,.010),(R2,T2,.004)): p1=R_@np.array([1.5*(y0-.10)**2 if R_ is R1 else 0,y0,(.024 if y0>.1 else .008) if R_ is R1 else .006])+T_; i=int(np.argmin(np.linalg.norm((c3-p1)*[1,.6,1],axis=1))); tali_antara(K,'mesiu__kulit_sabuk',c3[i]+nn3[i]*.0035,p1,kt,r=.0022)
o={n:(m if 'kusak__kain' in n else m[:3]) for n,m in K.hasil().items()}; simpan('bawaan.npy',o); jumlah(o)
# ---- senapan sumbu 125 cm: y = ke arah moncong, +z = sisi laras, +x = sisi kanan senapan
K=Kaku(); L=1.25; B=lambda nm,y,w,t,pang=2.6,nn=18,z=0.,x=0.:balok(K,f'tufek__{nm}',np.asarray(y,float),w,t,pang,nn=nn,z=z,x=x)
yy=np.array([0,.002,.06,.16,.24,.300,.36,.80,1.165,1.170]); zs=np.array([-.050,-.050,-.044,-.030,-.018,-.010,-.0085,-.0075,-.0070,-.0070]); B('kayu',yy,np.array([.0170,.0190,.0195,.0185,.0180,.0185,.0180,.0160,.0140,.0120]),np.array([.0420,.0450,.0410,.0280,.0200,.0190,.0160,.0140,.0120,.0100]),3.6,24,z=zs); B('besi',[-.004,-.0035,.006,.0065],.0180,.0440,3.6,20,z=-.050)
B('laras',[.325,.326,.45,.90,1.225,1.2255,1.249,1.250],np.array([.0150,.0158,.0148,.0120,.0108,.0135,.0135,.0125]),np.array([.0150,.0158,.0148,.0120,.0108,.0135,.0135,.0125]),2.,8,z=.0095); B('lubang',[1.2500,1.2506],.0075,.0075,2.,12,z=.0095); K.bola('tufek__kuningan',np.array([0,1.236,.0245]),.0030,(1,1,1),0)
for y0,w in((.400,.0200),(.640,.0188),(.880,.0172),(1.120,.0158)): B('kuningan',[y0-.008,y0-.0075,y0+.0075,y0+.008],w,w*1.16,2.4,18,z=.0015)
K.pipa('tufek__kayu',np.array([[0,.42,-.0262],[0,.80,-.0236],[0,1.19,-.0200]]),.0035,ns=7)
# mangkuk mesiu di sisi kanan, ular penjepit sumbu, dan tuas bawah
B('besi',[.338,.3385,.3615,.362],.0125,.0060,3.,12,z=.0075,x=.0235); K.pipa('tufek__besi',np.array([[.0195,.255,-.030],[.0205,.262,-.012],[.0215,.285,.006],[.0220,.300,.024],[.0222,.318,.036],[.0222,.338,.037],[.0222,.350,.028]]),np.array([.0024,.0030,.0036,.0036,.0032,.0032,.0040]),ns=8); K.pipa('tufek__besi',np.array([[.0195,.262,-.016],[.0150,.250,-.040],[.0080,.232,-.056],[.0040,.205,-.060]]),np.array([.0034,.0032,.0030,.0036]),ns=8); K.bola('tufek__besi',np.array([.0205,.272,-.004]),.0062,(.7,1,1),0)
# sumbu: melilit gagang lalu masuk ke penjepit
t=np.linspace(0,2*pi*4,97); yy=.150+.0085*t/(2*pi); K.pipa('tufek__sumbu',np.stack([.0228*np.cos(t),yy,-.0305+.0335*np.sin(t)],1),.0030,ns=6); K.pipa('tufek__sumbu',np.array([[.0228,.184,-.0305],[.030,.215,-.018],[.033,.262,.012],[.030,.312,.040],[.0235,.345,.036],[.0222,.357,.022]]),.0030,ns=6)
o={n:m[:3] for n,m in K.hasil().items()}; simpan('tufek.npy',o); jumlah(o)
