# Zirah Makam II Vergina sekitar 336 SM: zirah besi berlis emas, helm besi bersirip, perisai upacara
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/greek/kit.py').read(),'greek/kit.py','exec'))
Z=Zirah('vergina'); K=Z.K
AS='assets/site/armours/vergina/'
im=kanvas(1024,1024,'#1d191a'); d=ImageDraw.Draw(im); W_=im.width; c=.5; emas='#d2a63f'; gad='#e6dcc2'; kaca='#35506f'
def cincin(r,w,warna): d.ellipse([(c-r)*W_,(c-r)*W_,(c+r)*W_,(c+r)*W_],outline=warna,width=int(w*W_))
cincin(.455,.010,emas); cincin(.345,.008,emas); cincin(.442,.016,gad); cincin(.363,.014,gad)
for R0 in(.434,.356):
    for k in range(72): a=k*np.pi/36; q=np.linspace(0,1,8); garis(im,[(c+(R0+.006*np.sin(t*np.pi))*np.cos(a+t*.075),c+(R0+.006*np.sin(t*np.pi))*np.sin(a+t*.075)) for t in q],'#8a7a58',2)
n=28      # meander melingkar
for k in range(n):
    a0=2*np.pi*k/n; da=2*np.pi/n; P_=lambda u,v:(c+(.372+.050*v)*np.cos(a0+da*u),c+(.372+.050*v)*np.sin(a0+da*u))
    if k%4==3: poli(im,[P_(.1,.1),P_(.9,.1),P_(.9,.9),P_(.1,.9)],kaca,emas,3); continue
    garis(im,[P_(u,0) for u in(0,.12)]+[P_(.12,1)]+[P_(u,1) for u in(.3,.6,.85)]+[P_(.85,.25),P_(.6,.25),P_(.40,.25),P_(.40,.62),P_(.62,.62)],emas,5); garis(im,[P_(.12,0),P_(1,0)],emas,4)
d.ellipse([(c-.252)*W_]*2+[(c+.252)*W_]*2,fill='#a8812f',outline=emas,width=8)
r_=.252; M=lambda x,y:(c+x*r_,c-y*r_); gel='#8d7d5c'      # dua sosok gading: prajurit dan perempuan yang rebah
def ruas(p,w,warna=gad):      # anggota badan yang menebal dan menipis: titik p, setengah lebar w
    p=np.array(p,float); e=np.linspace(0,1,len(p)); q=np.linspace(0,1,24); P=np.stack([Cs(e,p[:,0])(q),Cs(e,p[:,1])(q)],1); w=np.interp(q,np.linspace(0,1,len(w)),w); t=u_(np.gradient(P,axis=0)); n=np.stack([-t[:,1],t[:,0]],1); a=np.linspace(0,np.pi,9); b=np.vstack([P+n*w[:,None],P[-1]+w[-1]*(np.cos(a)[:,None]*n[-1]+np.sin(a)[:,None]*t[-1]),(P-n*w[:,None])[::-1],P[0]-w[0]*(np.cos(a)[:,None]*n[0]+np.sin(a)[:,None]*t[0])]); poli(im,[M(x,y) for x,y in b],warna,gel,2)
poli(im,[M(x,y) for x,y in((-.34,.44),(-.62,.30),(-.74,-.10),(-.66,-.42),(-.48,-.30),(-.40,.02),(-.24,.20))],'#cfa23c','#8a6420',3); [garis(im,[M(-.40-.06*k,.34-.07*k),M(-.60-.01*k,-.20-.03*k)],'#8a6420',2) for k in range(3)]
ruas([(.00,-.04),(.24,-.20),(.22,-.50)],[.115,.090,.055]); ruas([(.22,-.50),(.27,-.72),(.22,-.84),(.34,-.86)],[.055,.050,.034,.026]); ruas([(-.14,-.04),(-.30,-.34),(-.44,-.50)],[.120,.085,.055]); ruas([(-.44,-.50),(-.56,-.66),(-.68,-.70),(-.72,-.80)],[.055,.050,.032,.024])
poli(im,[M(x,y) for x,y in((-.26,.40),(.06,.42),(.10,.22),(.06,.02),(.14,-.18),(-.24,-.18),(-.20,.06),(-.26,.22))],gad,gel,2); [garis(im,[M(x,.0),M(x*1.25,-.17)],gel,2) for x in(-.16,-.08,0,.06)]; garis(im,[M(-.20,.04),M(.06,.04)],gel,3); garis(im,[M(-.06,.38),M(-.07,.08)],gel,2)
ruas([(.02,.36),(.24,.24),(.44,.18)],[.060,.046,.030]); ruas([(-.24,.36),(-.38,.52),(-.24,.66)],[.058,.046,.032]); garis(im,[M(-.52,.74),M(.06,.58)],'#8a6420',5); poli(im,[M(x,y) for x,y in((.06,.62),(.18,.545),(.05,.54))],'#c9c2ae',gel,1)
ruas([(-.09,.42),(-.06,.52)],[.050,.050]); poli(im,[M(-.05+.095*np.cos(a),.62+.115*np.sin(a)) for a in np.linspace(0,2*np.pi,30)],gad,gel,2); poli(im,[M(x,y) for x,y in((-.16,.62),(-.15,.74),(-.04,.80),(.06,.74),(.06,.66),(-.02,.66),(-.06,.56),(-.13,.54))],'#cfa23c','#8a6420',2); garis(im,[M(-.02+.14*np.cos(a),.72+.13*np.sin(a)) for a in np.linspace(.6,3.4,14)],'#8a6420',5)
poli(im,[M(x,y) for x,y in((.40,.10),(.62,.08),(.64,-.14),(.74,-.40),(.70,-.66),(.42,-.62),(.40,-.34),(.42,-.10))],'#cfa23c','#8a6420',3); [garis(im,[M(.46+.06*k,-.12),M(.47+.065*k,-.58)],'#8a6420',2) for k in range(4)]; ruas([(.62,.04),(.76,-.10),(.72,-.28)],[.045,.036,.026]); ruas([(.44,.06),(.40,.16),(.44,.20)],[.042,.034,.026]); ruas([(.52,-.62),(.44,-.72),(.52,-.80)],[.055,.040,.024]); ruas([(.66,-.62),(.74,-.66),(.72,-.76)],[.050,.036,.022])
ruas([(.52,.10),(.53,.18)],[.040,.040]); poli(im,[M(.54+.080*np.cos(a),.26+.095*np.sin(a)) for a in np.linspace(0,2*np.pi,30)],gad,gel,2); poli(im,[M(.56+.105*np.cos(a),.29+.11*np.sin(a)) for a in np.linspace(-.9,2.6,24)],'#7a5a2c','#4a3418',2)
simpan_cat(im,AS+'shield.jpg',aus=.25)
Z.bahan('besi','besi_gelap','besi_tempa','perunggu','emas','perak','linen','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','gading','tepi_sepatu','kulit_perisai','tali_pegangan',ungu='wol_halus #57305a',putih='pita #e2dac6',kulit_abu='kulit #8f8068',emas_sepuh='logam_kilap #d0a545',besi_zirah='logam #63656a',kayu_hitam='polos #231d1b',muka=dict(jenis='ubin',peta='shield.jpg'))
Z.sandal(naik=.036,silang=3)
Z.baju('tunik','ungu',hem=-.985,leher=-.135,lengan=.18,longgar=.004,lengan_prof=[(0,.005),(.18,.014)],kibar=.044,lipat=.026,ikat=-.60,tepi='putih',tepi_w=.010,tepi_di=('hem','lengan'))
n0=len(Z.K.hasil()); betis_hoplit(Z,bahan='emas_sepuh',y0=-1.050,y1=-1.500,lutut=.030,k=1.1)
V_=Z.K.hasil()['betis__emas_sepuh'] if 'betis__emas_sepuh' in Z.K.hasil() else None
Z.pteruges('zirah','kulit_abu',y0=-.600,panjang=.215,n=24,lapis=2)
yp=-.600; Tp=TabungBadan(np.minimum(Z.B,.2),Z.lo,Z.h,Z.CZ,-.85,-.56,.004,None,None,halus=(3.,3.))
for i in range(24): t=-np.pi+2*np.pi*(i+.25)/24; r=Tp.r(np.array([t]),np.array([-.795]))[0]; p=np.array([r*np.sin(t),-.795,Tp.CZ+r*np.cos(t)]); paku(K,'zirah__emas',p[None],[[np.sin(t),0,np.cos(t)]],.0078,.0030)
Z.zirah_dada('zirah','besi_zirah',y0=-.615,y_leher=-.235,y_ketiak=-.390,ruang=.008,teb=.0026,tepi=.0032,jns_tepi='emas',kembang=.004,lonjong=None); Z.tambah_medan(('zirah__',))
for y0,y1 in((-.420,-.400),(-.505,-.478),(-.612,-.598)): Z.pita_badan('zirah','emas',y0,y1,off=.0006,teb=.0014,nv=4); T_=Z.pita_badan('zirah','emas',y0-.0012,y0+.0012,off=.0016,teb=.0016)
for sg in(1,-1): Fv=lambda a,b,sg=sg:None; y=np.linspace(-.605,-.400,30); Ts=TabungBadan(np.minimum(Z.B,.2),Z.lo,Z.h,Z.CZ,-.64,-.38,.0008,None,None,halus=(2.,2.)); [K.isi('zirah__emas',[Sj.pita(np.stack([Ts.r(0*y+t,y)*np.sin(t),y,Ts.CZ+Ts.r(0*y+t,y)*np.cos(t)],1),np.repeat([[np.cos(t),0,-np.sin(t)]],30,0),.0016,.0052)]) for t in(W(62)*sg,W(118)*sg)]
def singa(p,n_,r=.0125):      # kepala singa emas dengan cincin di mulut
    n_=u_(np.asarray(n_,float)); K.bola('zirah__emas',p+n_*.003,r,(1.1,1.1,.55),2); K.bola('zirah__emas',p+n_*.009+[0,-.003,0],r*.52,(1.1,.8,.8),2); [K.bola('zirah__emas',p+n_*.004+np.array([s_*r*.75,r*.75,0]),r*.28,(1,1,.7),1) for s_ in(1,-1)]; t=np.linspace(0,2*np.pi,13)[:-1]; K.pipa('zirah__emas',p+n_*.010+np.stack([.0068*np.cos(t),-.012+.0068*np.sin(t),0*t],1),.0012,True,ns=5)
H_=Z._lidah_bahu('zirah','besi_zirah',x=.086,lebar=.037,y0=-.300,a0=6,a1=150,teb=.0022,kaku=.75,naik=.0055,gulung='emas',rg=.0022,bentuk=lambda e:np.interp(e,[0,.05,.20,1],[.80,.86,.92,1.08]))
for sg,F in H_.items(): e=np.linspace(.03,.97,40); [K.pipa('zirah__emas',F(0*e+u,e,.0026),.0012,ns=5) for u in(-.78,.78)]; p=F(0.,.060,.0026); singa(p,u_(F(0.,.06,.01)-F(0.,.06,0.))); z=Z._titik_dada(sg*.055,-.452); singa(z+[0,0,.001],[sg*.2,.0,1.]); q=np.linspace(0,1,13)[:,None]; c_=p+[0,-.014,.010]+(z+[0,-.010,.010]-p-[0,-.014,.010])*q; K.pipa('zirah__tali_kulit',c_,.0018,ns=5); t=W(66)*sg; r=Ts.r(np.array([t]),np.array([-.545]))[0]; singa(np.array([r*np.sin(t),-.545,Ts.CZ+r*np.cos(t)]),[np.sin(t),0,np.cos(t)])
t=W(-90); r=Ts.r(np.array([t]),np.array([-.448]))[0]; u=np.linspace(-1,1,7); K.lembar('zirah__emas',lambda a,b:(lambda a,b:(lambda tt,y:np.stack([Ts.r(tt,y)*np.sin(tt),y,Ts.CZ+Ts.r(tt,y)*np.cos(tt)],-1))(t+.13*a,-.448+.022*b))(*np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float))),u,u,.0008,.0012,Ts.luar); K.bola('zirah__emas',[r*np.sin(t)-.0016,-.445,Ts.CZ+r*np.cos(t)],.0110,(.35,1.3,.8),2)
Z._tambah_lapis(Z.LB_)      # pelindung tengkuk persegi yang berdiri di belakang leher
K.lembar('zirah__besi_zirah',lambda a,b:(lambda a,b:np.stack([.082*a,-.168+.088*b,-.112-.014*b+.030*a**2],-1))(*np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float))),np.linspace(-1,1,21),np.linspace(0,1,11),0.,.0024,lambda Q:0*Q+[0,0,-1.])
q=np.linspace(-1,1,15); bd=np.concatenate([np.stack([0*q[::2]-1,(q[::2]+1)/2],1),np.stack([q,0*q+1],1),np.stack([0*q[::2]+1,(1-q[::2])/2],1)]); K.pipa('zirah__emas',np.stack([.082*bd[:,0],-.168+.088*bd[:,1],-.1132-.014*bd[:,1]+.030*bd[:,0]**2],1),.0024,ns=6)
Fg=Z.gorget('leher','besi_gelap',y0=-.112,y1=-.215,sisi=118,ruang=.004,tepi='besi_gelap',runcing=.80,kerah=.014)
for j in range(9):
    for i in range(34+(j%2)): u=-.93+1.86*(i+.5*(j%2))/34; v=.20+.085*j; p=Fg(np.array([u-.018,u-.012,u,u+.012,u+.018]),np.array([v,v+.055,v+.075,v+.055,v])); K.pipa('leher__besi_gelap',p+u_((p-[0,0,Z.CZ])*[1,0,1]+[0,.03,0])*.0024,.0009,ns=3)
H=Helm(Z,AX=.1000,AF=.1200,AB=.1230,Yb=.042,Yt=.172,pang=2.1,profil=[(0,1),(.20,.985),(.42,.905),(.62,.77),(.80,.56),(.92,.34),(1,.03)],relief=lambda t,f:.0042*g_(f-.12*np.clip(1-q_(t)/85,0,1)**1.2-.03,.035)*np.clip((100-q_(t))/10,0,1)); H.kubah('besi_zirah',gulung=0)
H.pinggiran('besi_zirah',lebar=lambda t:np.interp(q_(t),[0,45,85,105,180],[.016,.014,.002,.022,.036]),turun=lambda t,v:np.interp(q_(t),[0,90,120,180],[.5,.6,1.3,1.2])*v); H.pipi('besi_zirah',engsel='besi',tepi='besi',panjang=.118,profil=((0,.030),(.12,.040),(.30,.037),(.45,.043),(.62,.035),(.82,.026),(1,.008)))
nm_=H.tahap('jambul',12,[0,.14,0]); t,f=H.garis_puncak(0.,.10,81); P0=H(t,f,0.); ar=np.linspace(0,1,81); tg=.105*np.sin(np.pi*ar**.85)**.75+.004; nn=u_(P0-[0,H.Yb+.01,H.CZ]); nn[:,0]=0
for sg in(1,-1): S_=np.stack([P0+nn*(tg*v)[:,None]+np.array([sg*(.0046*(1-v)**1.5+.0010),0,0]) for v in np.linspace(-.02,1,9)],1); m=kisi(S_); ok=m[1][:,0].sum()*sg>0; K.tambah(f'{nm_}__besi_zirah',(m[0],m[1] if ok else -m[1],m[2] if ok else m[2][:,::-1]))
K.pipa(f'{nm_}__besi_zirah',P0+nn*tg[:,None],.0021,ns=6)
for sg in(1,-1): e=np.linspace(0,1,36); rr=.014*(1-e*.86); K.pipa(H.tahap('hias',15,[0,.02,.10])+'__besi_zirah',H(W(90)*sg+sg*(rr*np.cos(e*12+2.6))/.10,.06+(rr*np.sin(e*12+2.6))/H.LP,.0026),np.interp(e,[0,1],[.0028,.0016]),ns=6)
p=H(0.,.175,.004); K.bola(H.tahap('hias',15,[0,.02,.10])+'__besi_zirah',p,.0125,(.85,1.15,.75),2); K.bola(H.tahap('hias',15,[0,.02,.10])+'__besi_zirah',p+[0,.010,-.001],.0105,(1.05,.7,1.),2)
LB=.56; lb=[(0,.0200),(.4,.0175),(.65,.0200),(.9,.0140),(1,.0010)]; KP=Kaku(); g=sarung_pedang(KP,LB,lb,kulit='kayu_hitam',logam='gading',gelang=(.05,),nm='pedang',gelang_h=.014,ujung=.050); gagang_pedang(KP,'pedang__kayu_hitam',GP=.050,lilit=0); palang_pedang(KP,'pedang__kayu_hitam',.010,L=.036,h=.0070,t=.0105); palang_pedang(KP,'pedang__emas',.0165,L=.037,h=.0012,t=.0110); palang_pedang(KP,'pedang__emas',.004,L=.034,h=.0012,t=.0108); bonggol(KP,'pedang__kayu_hitam',-.050,'kacang',r=.019,t=.011); paku(KP,'pedang__emas',np.array([[0,-.062,.0125],[0,-.022,.0115],[0,-.062,-.0125],[0,-.022,-.0115]]),[[0,0,1.],[0,0,1.],[0,0,-1.],[0,0,-1.]],.0085,.0022); Z.telamon(KP,g,w=.0090)
T=Kaku(); b=dory(T,L_atas=1.55,bawah=-1.10,mata=.45,r=.0130,bentuk=((0,.30,.40,.55,.82,1),(.0105,.0100,.0200,.0270,.0160,.0006)))
S=Kaku(); dl,bl,HZ=aspis(S,R=.45,bibir=.045,bibir_b='emas',porpax='emas',anyam=True)
Z.selesai(['sepatu','tunik','betis','zirah','leher','helm','pedang','tombak','perisai'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0130,titik=(-.40,-.52,.225),lantai=b),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=HZ,r=.0082,hadap=65))
