# Katafraktos Seleukia sekitar 190 SM: helm bertopeng dan pelindung lengan bergelang dari relief Pergamon, pelindung kaki, bahu, dan sisik dari Ai Khanoum
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/greek/kit.py').read(),'greek/kit.py','exec'))
Z=Zirah('seleukia'); K=Z.K
Z.bahan('perunggu','perunggu_terang','besi','besi_tempa','linen','kulit_sabuk','tali_kulit','kulit_sepatu','tepi_sepatu','sol','kayu_tombak','kulit_sarung','gading',wol_jaket='wol #7d2a26',wol_celana='wol #7d2a26',lamel='logam #8b8d91',sisik_besi='logam #84868b',ungu='wol_halus #57305f',tepi_emas='pita #b9913f')
Z.celana('celana','wol_celana',bawah=-1.50,prof=((-.72,.005),(-.95,.006),(-1.10,.004),(-1.20,.0015),(-1.55,.0012)))
Z.sepatu('sepatu','kulit_sepatu',tinggi=.030,tepi='tepi_sepatu')
Z.baju('jaket','wol_jaket',hem=-.90,leher=-.110,lengan=ALL-.010,longgar=.004,lengan_prof=[(0,.004),(.25,.005),(ALL,.001)],kibar=.030,lipat=.014,ikat=-.60)
Z.bilah_kaki('kaki','lamel',-.985,-1.530,25,tali='kulit_sabuk',lebih=.0055,sudut=158)
Z.pelindung_kaki('kaki','lamel',y0=-.845,y1=-1.010,sudut=104,lebih=.0085,tali='tali_kulit',n_tali=2,tepi=.0016)
def punggung_kaki(K2):      # satu pelat besi di punggung kaki, dihitung dari permukaan luar sepatu supaya selalu di atasnya
    m=Z.J['sepatu__kulit_sepatu']; P=titik_permukaan(m[0],m[2],.0025); P=P[P[:,0]>0]; p=P[P[:,1]<yF+.050][:,[0,2]]; c0=p.mean(0); w,v=np.linalg.eigh(np.cov(p.T)); d=v[:,1]*np.sign(v[1,1]); D=np.array([d[0],0,d[1]]); E_=np.array([d[1],0,-d[0]]); q=(p-c0)@d; a0,a1=q.min(),q.max(); o=np.array([c0[0],yF+.016,c0[1]])
    k=(P-o)@D; e=(P-o)@E_; h=P[:,1]-o[1]; an=np.arctan2(e,h); rd=np.hypot(e,h); ks=np.linspace(a0+(a1-a0)*.42,a1-.012,30); aa=np.linspace(W(-72),W(72),25); R=np.zeros((30,25))
    for i,x in enumerate(ks):
        u=np.abs(k-x)<.005
        for j,y in enumerate(aa): g_=u&(np.abs(an-y)*rd<.007)&(rd<.11); R[i,j]=rd[g_].max() if g_.any() else np.nan
    R=np.where(np.isnan(R),np.nanmedian(R,1,keepdims=True),R); R=np.maximum(N.gaussian_filter(R,1.4,mode='nearest'),R)+.0028; R=np.maximum(N.gaussian_filter(R,1.,mode='nearest'),R-.0015); dr=np.cos(aa)[:,None]*np.array([0,1.,0])+np.sin(aa)[:,None]*E_; S=o+ks[:,None,None]*D+R[...,None]*dr[None]
    from scipy.interpolate import RegularGridInterpolator as RG; G=RG((ks,aa),S,bounds_error=False,fill_value=None); F=lambda x,a:G(np.stack(np.broadcast_arrays(np.asarray(x,float),np.asarray(a,float)),-1)); lu=lambda Q:(Q-o)-((Q-o)@D)[...,None]*D
    K2.lembar('kaki__besi_tempa',F,ks,aa,0.,.0014,lu); bd=np.concatenate([F(ks[0]+0*aa,aa),F(ks,aa[-1]+0*ks),F(ks[-1]+0*aa,aa[::-1]),F(ks[::-1],aa[0]+0*ks)]); K2.pipa('kaki__besi_tempa',bd,.0015,True,ns=6)
Z.tiap_kaki(punggung_kaki)
Z.badan_lempeng('zirah','sisik_besi',-.720,-.312,w=.0430,h=.0530,step=.0340,jenis='lamelar',teb=.0013,cembung=.0020,bulat=.45,lengan_batas=.20)
Z.tambah_medan(('zirah__sisik_besi',)); Z.tali_bahu('zirah','kulit_sabuk',x=.098,y0=-.330,lebar=.014,logam='besi_tempa'); Z.lapis_dari('zirah')
ujung=lambda e:np.clip(np.sqrt(np.clip(1-(1-np.clip(e/.30,0,1))**2,0,1)),.12,1)
Z._lidah_bahu('bahu','besi',x=.112,lebar=.058,y0=-.352,a0=4,a1=66,teb=.0016,kaku=.8,naik=.0060,gulung='besi',bentuk=ujung)
for i in range(4): Z._lidah_bahu('bahu','lamel',x=.112,lebar=.060,y0=-.352,a0=62+i*13,a1=79+i*13,teb=.0014,kaku=.7,naik=.0078-.0016*(i%2),gulung='besi',bentuk=lambda e:0*e+1,rg=.0010,na=11)
Z._lidah_bahu('bahu','besi',x=.112,lebar=.058,y0=-.352,a0=112,a1=160,teb=.0016,kaku=.8,naik=.0060,gulung='besi',bentuk=lambda e:np.clip(1-np.clip((e-.35)/.65,0,1)**1.6,.04,1))
Z.gelang_lengan('lengan','lamel',.100,ALL-.022,17)
H=Helm(Z,AX=.1060,AF=.1280,AB=.1260,Yb=.030,Yt=.190,pang=2.1,profil=[(0,1),(.18,.985),(.40,.89),(.60,.74),(.78,.53),(.91,.31),(1,.04)],relief=lambda t,f:.0055*g_(f-.30*np.clip(1-(q_(t)/70)**1.6,0,1),.05)*np.clip((80-q_(t))/10,0,1))
H.kubah('perunggu_terang',gulung=.0016); H.dinding('perunggu_terang',lambda t:np.interp(q_(t),[78,100,130,180],[.060,.090,.110,.114]),lambda t,v:.022*np.clip((v-.65)/.35,0,1)**2-.006*np.sin(np.pi*v),t0=78,nu=71,nv=15)
def muka_(x,y):
    a=np.abs(x); ikal=.0026*(np.sin(x*420)*np.sin(y*420+np.floor(x*67)*1.5)); jg=ss((-.052-y)/.012)*ss((a-.020*ss((y+.085)/.02))/.006+.6); hid=.0135*np.exp(-(a/.0085)**2)*ss((y+.050)/.008)*ss((.030-y)/.02); al=.0045*np.exp(-((y-.020+a*.10)/.0055)**2)*ss((.062-a)/.01); bb=.0036*(g_(y+.066,.0050)+g_(y+.079,.0050))*ss((.024-a)/.006); kum=(.0035+ikal)*np.exp(-((y+.057+a*.25)/.0060)**2)*ss((.034-a)/.008); return hid+al+bb+kum+(.0070+ikal)*jg*ss((a*.45-.100-y)/.02+1.4)
H.topeng('perunggu_terang',y0=-.135,y1=.034,sudut=80,jarak=.0090,relief=muka_,tepi='perunggu',mata=((.032,-.004),(.0150,.0066)),nu=81,nv=69)
H.puncak('perunggu',profil=((0,.014),(.006,.012),(.012,.007),(.022,.010),(.030,.008),(.040,.0008)))
lb=[(0,.0210),(.6,.0190),(.92,.0130),(1,.0010)]
KP=Kaku(); g=sarung_pedang(KP,.62,lb,logam='perunggu_terang',gelang=(.05,.18),nm='pedang',gelang_h=.009,ujung=.035); gagang_pedang(KP,'pedang__gading',GP=.048,lilit=0); palang_pedang(KP,'pedang__perunggu_terang',.010,L=.034,h=.0070,t=.0100); bonggol(KP,'pedang__perunggu_terang',-.048,'cakram',r=.019,t=.010)
Z.sabuk('pedang','kulit_sabuk',y=-.640,w=.0110,ujung=0,logam='besi_tempa')
Z.lapis_dari('bahu'); Z.jubah_mulus('jubah','ungu',y1=-1.15,lebar=62.,depan=158.,ruang=.024,lipat=.016,tepi='tepi_emas',bros='perunggu_terang')
Z.gantung(KP,g,sisi=1)
T=Kaku(); b=dory(T,L_atas=2.15,bawah=-1.10,mata=.30,r=.0150)
Z.selesai(['celana','jaket','sepatu','kaki','zirah','bahu','lengan','helm','jubah','pedang','tombak'],'jubah',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0150,titik=(-.42,-.52,.235),lantai=b))
