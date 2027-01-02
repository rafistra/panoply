# Perwira Kartago sekitar 300 SM dengan zirah dada Ksour Essef (Museum Bardo); helm Montefortino, perisai putih, dan kopis dari benda sezaman
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/africa/kit.py').read(),'africa/kit.py','exec'))
Z=Zirah('kartago'); K=Z.K
Z.bahan('perunggu','besi','tali_kulit','kulit_sabuk','kulit_sarung','rambut_kepala','kulit','papan','tepi_perisai','tali_pegangan','kayu_tombak','linen',wol_tunik='wol_halus #e4dac4',garis_merah='pita #7a2a26',alas='kulit #b79a6c',sol='kulit #6b4526',tali_sandal='kulit #5a351d',emas_tembaga='perunggu_terang #c89a4c',emas_pudar='perunggu #8f7440',perunggu_sabuk='perunggu_terang #a8813f',muka='polos #e6e0d0',**{b:dict(jenis='ubin',peta=f'{f}_c.webp',normal=f'{f}_n.webp',orm=f'{f}_r.webp',logam=1.,kasar=1.,kuat=1.,dua=True) for b,f in(('pelat_dada','chest'),('pelat_punggung','back'))},kayu_gagang='kayu #4a2f1c')
Z.baju('tunik','wol_tunik',hem=-1.020,lengan=.270,longgar=.005,lengan_prof=[(0,.006),(.27,.022)],kibar=.050,lipat=.022,leher=-.126,ikat=-.600,tepi='garis_merah',tepi_w=.014,tepi_di=('hem',))
Z.sandal('sandal','sol','tali_sandal',tebal=.0090,lebih=.0050,jenis='silang',lebar=.0070,ikat=2)
Z.baju('alas','alas',hem=-.640,lengan=0.,tebal=.0068,jarak=.0014,longgar=.0015,kibar=.004,lipat=.001,leher=-.140,dekolte=.075,kerut=0,tepi='tali_kulit',tepi_w=.005,tepi_di=('leher','hem','lengan'))
g_=lambda d,w:np.exp(-(d/w)**2); gel=lambda r,c,w:g_(r-c,w)
def dada(depan):
    def f(x,v):      # x dari tengah (m), y ke bawah dari tepi atas (m)
        y=v*.300; ax=np.abs(x); r=np.hypot(ax-.0655,y-.103); h=0*x+.0005
        cakram=np.where(r<.0585,.0035*gel(r,.0555,.0016)+.0028*gel(r,.0490,.0013)+(.0100*np.clip(1-r/.046,0,1)+.0016*gel(r,.0330,.0012)+.0016*gel(r,.0290,.0011)+.0030*gel(r,.0105,.0016) if depan else .0030*gel(r,.0445,.0012)+.0022*np.abs(np.cos(4*np.arctan2(y-.103,ax-.0655)))**.5*(r>.013)*(r<.041)+.0060*np.clip(1-r/.011,0,1)**.5),0); h=h+cakram
        bebas=r>.060
        h=h+bebas*(y<.022)*(.0016*gel(y,.019,.0012)+.0026*gel(np.hypot((ax-.0075-np.round((ax-.0075)/.015)*.015) if not depan else np.minimum(np.abs(ax-.066),np.abs(ax-.112)),y-.010),.0052,.0011))      # lingkaran di pinggir atas
        if depan: k=np.clip(ax,0,.056); xx=(k+.0072)%.0144-.0072; h=h+(ax<.057)*.0038*np.exp(-(xx/.0036)**2-((y-.017-.010*(1-(k/.06)**2)*0)/.0072)**2)      # untaian buah ek
        h=h+(y>.02)*(y<.060)*bebas*.0024*(g_(ax-.1100,.0042)+(0 if depan else g_(ax-.0350,.0042)))*(1+.3*np.cos(ax*2400))      # tiang Ionia
        h=h+.0062*np.exp(-((ax-.0880)/.0070)**2-((y-.018)/.0090)**2)+.0040*np.exp(-((ax-.0975+.0)/.0035)**2-((y-.010)/.0030)**2)      # kepala sapi
        h=h+bebas*(y>.035)*(y<.150)*(.0030*g_(ax,.0032)+.0026*g_(ax-.018*np.abs(np.sin((y-.040)*52)),.0024)*(ax<.024))      # tangkai teratai
        fy=(y-.232)/.040; fx=ax/.0270; w=np.clip(1-fx**2-fy**2,0,1)**.5; muka_=.0170*w+.0055*np.exp(-(ax/.0042)**2-((y-.232)/.0130)**2)-.0030*np.exp(-((ax-.0105)/.0055)**2-((y-.222)/.0035)**2)+.0024*np.exp(-(ax/.0090)**2-((y-.2540)/.0024)**2)+.0022*np.exp(-((ax-.0110)/.0075)**2-((y-.2155)/.0016)**2); h=h+muka_
        h=h+.0060*np.clip(1-ax/.034,0,1)*((y>.172+.38*ax)&(y<.206))+.0026*gel(y,.205-.15*ax,.0016)*(ax<.030)      # pelindung dahi helm Athena
        rs=np.hypot(ax-.0340,y-.1830); th=np.arctan2(y-.1830,ax-.0340); h=h+(rs<.024)*(ax>.010)*(.0045+.0020*np.cos(th*13)*(rs>.011)+.0030*gel(rs,.0100,.0020))      # jambul melingkar
        h=h+(y>.196)*(y<.272)*np.clip((ax-.026)/.004,0,1)*np.clip((.056-.16*np.clip(y-.225,0,1)-ax)/.005,0,1)*(.0050+.0022*np.sin((ax+.004*np.sin(y*190))*1350))      # rambut ikal
        h=h+.0030*(y>.270)*(y<.284)*np.exp(-(((ax+.0036)%.0072-.0036)/.0024)**2)*(ax<.026)      # kalung
        rt=np.hypot(ax-.084,y-.178); h=h+bebas*(rt<.020)*(ax>.058)*.0026*np.clip(np.cos(rt*900-np.arctan2(y-.178,ax-.084)*1.),0,1)      # sulur
        return h
    return f
lb_=lambda v:np.interp(v,[0,.16,.22,.34,.44,.52,.58,.68,.80,.90,.96,1],[.119,.119,.126,.1325,.128,.110,.096,.088,.076,.055,.034,.004])
KT=.0068
# bentuk besar masuk jala; ukiran halus masuk peta normal (768 x 870 titik per pelat), dari fungsi timbul yang sama
def pelat_timbul(dep,bhn,nf):
    nw,nh=768,870; fu=(np.arange(nw)+.5)/nw*2-1; fv=(np.arange(nh)+.5)/nh; A_,V_=np.meshgrid(fu,fv); lw=lb_(V_); f=dada(dep); X_=A_*lw; H_=f(X_,V_); mm=(.260/nw,.300/nh); Hs=N.gaussian_filter(H_,(.0036/mm[1],.0036/mm[0]),mode='nearest'); Hh=N.gaussian_filter(H_,(.8,.8),mode='nearest'); D_=Hh-Hs
    gy,gx=np.gradient(D_); gx=gx/(2*np.maximum(lw,.02)/nw); gy=gy/(.300/nh); n=np.stack([-gx*1.15,-gy*1.15,np.ones_like(gx)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True)
    cel=np.clip(-(Hh-N.gaussian_filter(Hh,(7,7),mode='nearest'))/.0011,0,1); pun=np.clip((Hh-N.gaussian_filter(Hh,(7,7),mode='nearest'))/.0012,0,1); rg=np.random.default_rng(4+dep); n1=N.gaussian_filter(rg.normal(size=H_.shape),26); n1/=n1.std(); c=np.array([206,160,84.])*(1+.05*n1+.10*pun-.50*cel)[...,None]; k=(np.clip((n1*.6+cel*1.5-1.15)*1.2,0,.55))[...,None]; c=c*(1-k)+np.array([104,92,62.])*k
    im=lambda a,e,m:Image.fromarray((np.clip(a,0,255)+.5).astype(np.uint8)).save(AS(Z)+f'{nf}_{e}.webp',quality=m,method=6); im(c,'c',86); im((n*.5+.5)*255,'n',92); im(np.stack([255-90*cel,(.30+.34*cel+.10*k[...,0]+.03*n1)*255,(.97-.35*k[...,0])*255],-1),'r',84)
    from scipy.interpolate import RegularGridInterpolator as RGI; G_=RGI((fv,fu),Hs,bounds_error=False,fill_value=None); rel=lambda x,v:(lambda x,v:G_(np.stack([v,np.clip(x/lb_(v),-1,1)],-1).reshape(-1,2)).reshape(x.shape))(*np.broadcast_arrays(np.asarray(x,float),np.asarray(v,float)))
    K0=Z.K; Z.K=Kaku(); Z.lempeng_badan('zirah',bhn,lb_,-.222 if dep else -.205,-.522 if dep else -.505,t0=0. if dep else 180.,ruang=.0030,teb=.0014,tepi=.0018,jns_tepi='emas_tembaga',relief=rel,nu=71,nv=79,halus=(5.,5.),atas=(lambda a:-.014*np.clip(1-(a/.62)**2,0,1)) if dep else None); hs=Z.K.hasil(); Z.K=K0
    for nn,m in hs.items():
        if nn.endswith(bhn): uv=np.asarray(m[3]); m=(m[0],m[1],m[2],np.stack([uv[:,0],1-uv[:,1]],1))
        K0.tambah(nn,m)
for dep,bhn,nf in((True,'pelat_dada','chest'),(False,'pelat_punggung','back')): pelat_timbul(dep,bhn,nf)
def samping(x,v): y=v*.072; r=np.hypot(x,y-.036); ax=np.abs(x); return .0005+(r<.029)*(.0034*gel(r,.0265,.0014)+.0060*np.clip(1-(r/.024)**2,0,1))+.0026*(r>.030)*np.exp(-((ax-.038)/.0035)**2-((np.abs(y-.036)-.024)/.0035)**2)+.0022*(ax>.042)*np.abs(np.cos(5*np.arctan2(y-.036,ax-.040)))**.7*np.clip(1-np.hypot(ax-.040,y-.036)/.034,0,1)*(np.hypot(ax-.040,y-.036)>.006)
for sg in(1,-1): Z.lempeng_badan('zirah','emas_pudar',lambda v:.074+0*v,-.392,-.464,t0=sg*100,ruang=.0030,teb=.0014,tepi=.0014,relief=samping,nu=41,nv=23,halus=(5.,5.))
T6=TabungBadan(np.minimum(Z.B,.2),Z.lo,Z.h,Z.CZ,-.50,-.38,.0042,None,None); tk=lambda t,y:T6(np.array([W(t)]),np.array([y]))[0] if hasattr(T6,'__call__') else None
def cincin(p,n,r=.0085,b='emas_pudar',rp=.0016): u=u_(np.cross(n,[0,1,.01])); v=np.cross(n,u); a=np.linspace(0,2*np.pi,19)[:-1]; K.pipa(f'zirah__{b}',p+r*(np.cos(a)[:,None]*u+np.sin(a)[:,None]*v),rp,True,ns=6)
for sg in(1,-1):
    Z.tali_sudut('zirah','emas_pudar',[(sg*54,-.400),(sg*62,-.412),(sg*70,-.424)],w=.0060,teb=.0020,off=.0022)      # kait dan rantai pendek ke pelat samping
    c,N_=Z.tali_sudut('zirah','perunggu',[(sg*48,-.392),(sg*60,-.409),(sg*72,-.426)],w=.0030,teb=.0016,off=.0044); [cincin(c[i]+N_[i]*.0012,N_[i],.0078) for i in(10,24,38)]
    c,N_=Z.tali_sudut('zirah','perunggu',[(sg*128,-.428),(sg*140,-.425),(sg*152,-.420)],w=.0030,teb=.0016,off=.0044); [cincin(c[i]+N_[i]*.0012,N_[i],.0078) for i in(16,34)]
    z=np.linspace(-.048,.052,5); Pt=Z.bahu_atas(sg*.088+0*z,z) if sg>0 else Z.bahu_atas(.088+0*z,z)*[-1,1,1]; c,N_=Z.pita_lebar('zirah','emas_pudar',[tuple(p) for p in Pt],w=.023,teb=.0020,off=.0030,nu=9,n=46); q=c[len(c)//3]+N_[len(c)//3]*.0016; paku(K,'zirah__emas_tembaga',q[None],N_[len(c)//3][None],.0150,.0034); [paku(K,'zirah__emas_tembaga',(c[i]+N_[i]*.0016)[None],N_[i][None],.0060,.0024) for i in(4,30,44)]
    bu=lambda z:tuple(Z.bahu_atas(.088+np.zeros(1),np.zeros(1)+z)[0]); U2=[bu(.048),bu(.070),(.086,-.190,.108),(.084,-.226,.124)]; B2=[bu(-.044),bu(-.066),(.086,-.180,-.108),(.084,-.212,-.122)]
    for Q in(U2,B2): c,N_=Z.pita_lebar('zirah','perunggu',[(sg*x,y,zz) for x,y,zz in Q],w=.0055,teb=.0020,off=.0016,nu=5,n=46); [cincin(c[i]+N_[i]*.0016,N_[i],.0100,'perunggu',.0019) for i in(14,32)]
Z.sabuk('sabuk','perunggu_sabuk',y=-.615,w=.0450,tebal=.0026,ujung=0)
for sg in(1,-1): t=np.linspace(-.02,.30,14); K.pipa('sabuk__perunggu',Z.Sb(t,sg*.36,.0042+.0016*np.sin(np.linspace(0,np.pi,14))),.0034*np.interp(t,[-.02,.02,.24,.30],[1.3,.8,1.,1.7]),ns=7); [K.bola('sabuk__perunggu',Z.Sb(x,sg*.36,.0040),.0052,(1,1,.7),1) for x in(.305,)]; paku(K,'sabuk__perunggu',np.array([Z.Sb(x,sg*.36,.0027) for x in(-.10,-.19)]),u_(np.array([Z.Sb(x,sg*.36,.01)-Z.Sb(x,sg*.36,0.) for x in(-.10,-.19)])),.0030,.0012)
# kopis bersarung di pinggul kiri, tali bahu dari bahu kanan
KP=Kaku(); LB=.640; g=sarung_pedang(KP,LB,[(0,.0190),(.30,.0165),(.62,.0250),(.80,.0290),(.93,.0210),(1,.0070)],RC=-1.15,kulit='kulit_sarung',logam='perunggu',gelang=(.07,.26),nm='kopis',ujung=.05,lebih=.0042,cincin=True)
KP.loft('kopis__kayu_gagang',[-.092,-.088,-.074,-.050,-.020,.004,.014],[-.016,-.014,-.006,.0,.001,.0,.0],[.0160,.0235,.0200,.0130,.0125,.0155,.0160],[.0080,.0105,.0110,.0100,.0095,.0110,.0110],nj=18,pang=2.4); KP.pipa('kopis__perunggu',np.array([[-.034,-.084,0],[-.046,-.060,0],[-.044,-.020,0],[-.030,.006,0],[-.014,.010,0]]),.0034,ns=8)
Z.gantung(KP,g,sisi=1,pit=(58,66,74),yaw=(-12,-4,4),zz=(-.01,.02,.05)); 
Z.tambah_medan(('zirah',)); [Z.pita_lebar('kopis','tali_kulit',[(-.095,-.140,-.004*z),(-.060,-.230,.112*z),(.060,-.420,.135*z),(.140,-.535,.085*z),(.170,-.600,.045*z),(.176,-.650,.030*z)],w=.009,teb=.0030,off=.0024) for z in(1,-1)]
Z.rambut(janggut=True)
H=Helm(Z,AX=.1010,AF=.1150,AB=.1230,Yb=.030,Yt=.172,pang=2.1,profil=[(0,1),(.15,.985),(.36,.90),(.58,.72),(.76,.49),(.89,.26),(.96,.13),(1,.07)])
H.kubah('perunggu',teb=.0016,gulung=0); q=H.tahap('tali',12,(0,.02,.10)); t=np.linspace(0,2*np.pi,241)[:-1]
for f,r in((.008,.0030),(.045,.0018),(.070,.0014)): K.pipa(f'{q}__perunggu',H(t,f,.0012),r*(1+.22*np.sin(t*80)*(f<.02)),True,ns=6)
H.puncak('perunggu',profil=((-.004,.012),(.004,.0078),(.010,.0080),(.014,.0125),(.021,.0138),(.027,.0100),(.030,.0006)))
H.pinggiran('perunggu',lebar=lambda t:.036*np.clip(np.cos((t-np.pi)*.86),0,1)**.6,turun=lambda t,v:.62*v**1.2,t0=108.,t1=252.,nm='tengkuk',gulung=.0020)
def dek(Kc,G,q):
    for a,b in((.0,-.10),(-.34,.52),(.34,.52)): p=G(np.array(a),np.array(b)); paku(Kc,f'{q}__perunggu',(p+[.0016,0,0])[None],np.array([[1.,0,0]]),.0135,.0046); e=np.linspace(0,6.283,19)[:-1]; Kc.pipa(f'{q}__perunggu',p+np.stack([0*e+.0028,.0150*np.sin(e),.0150*np.cos(e)],1),.0012,True,ns=5)
H.pipi('perunggu',panjang=.112,profil=((0,.030),(.18,.038),(.42,.036),(.58,.029),(.74,.027),(.90,.018),(1,.006)),tengah=((0,-.006),(.5,.008),(1,.026)),dekor=dek)
T=Kaku(); tombak_lengkap(T,-1.114,1.060,.25,.0120,'tombak',bentuk=((0,.14,.24,.42,.80,1),(.0085,.0090,.0160,.0200,.0120,.0006)),besi='besi')
from scipy.interpolate import PchipInterpolator
R_=.440; zs=PchipInterpolator([0,.30,.60,.78,.865,.89,1.05],[0,-.006,-.028,-.056,-.078,-.082,-.083])
def SF(u,v): u,v=np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float)); a=np.arctan2(u,v)+0.; r=np.maximum(np.abs(u),np.abs(v)); return np.stack([R_*r*np.sin(a),R_*r*np.cos(a),zs(r)],-1)
S=Kaku(); perisai_papan(S,SF,TK=.009,nu=45,nv=45,tepi='perunggu',rt=.0055,pegang=('tengah',-.050),paku_pegang=False); dl,bk=dalam_dari(SF)
Z.ikut=dict(janggut='helm',rambut='helm')
Z.selesai(['tunik','sandal','alas','zirah','sabuk','kopis','helm','tombak','perisai'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0120,titik=(-.40,-.52,.215),lantai=-1.118),perisai=dict(K=S,dalam=dl,belakang=bk(.009),HZ=[0,0,-.050],r=.0098))
