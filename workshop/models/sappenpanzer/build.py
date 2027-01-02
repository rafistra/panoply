# Penjaga parit Jerman 1917: Infanterie-Panzer (AWM REL/14716, NAM 2001-04-162-1), Stahlhelm M1916 dengan pelat dahi, Bluse 1915, Gewehr 98
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/europe/modern.py').read(),'europe/modern.py','exec'))
Z=Zirah('sappenpanzer'); K=Z.K
cat_=lambda c,k=.66:dict(jenis='anyam',tekstur='steel',ubin=.16,kuat=.45,warna=c,logam=.28,kasar=k,dua=True)
Z.bahan('besi','besi_gelap','besi_tempa','linen','sol','kulit_sabuk','tali_kulit',tali_boot='polos #2a211b',celana='wol #62635e',bluse='wol #6a6d62',kerah='wol_halus #585e55',puttee='wol #6a6a5c',jahit='polos #43483b',kancing='polos #5b6152',kelim='linen #d6d2c2',bot_kulit='kulit #4a3324',baja_cat=cat_('#4e5149'),helm_cat=cat_('#585b50',.7),pelat_cat=cat_('#494b45'),kempa='wol #6d685a',anyaman='linen #8b8266',tenun='linen #5b5743',cat_granat=cat_('#5a5e54'),cat_kaleng=cat_('#585d52'),kayu_granat='kayu #a67f4e',kayu_popor=dict(jenis='polos',warna='#6b432a',kasar=.5))
Z.celana('celana','celana',bawah=-1.27,prof=((-.72,.013),(-.95,.022),(-1.08,.020),(-1.17,.010),(-1.27,.001)),gombrong=.004,lipat=.006)
Z.sepatu('sepatu','bot_kulit',tinggi=.075,tepi='bot_kulit',longgar=.002); tali_sepatu(Z,'sepatu','tali_boot')
Z.selubung_kaki('puttee','puttee',atas=-1.165,bawah=yA+.030,tebal=.0068,naik=.0048,gel=.050,n=12000)
Z.baju('bluse','bluse',hem=-.868,lengan=ALL-.012,tebal=.0062,longgar=.007,lengan_prof=[(0,.009),(.25,.013),(.42,.010),(ALL,.005)],kibar=.020,lipat=.012,leher=-.136,ikat=-.625,cekik=.008,n=25000,buka='tengah')
haluskan_ketiak(Z,'bluse__bluse')
F=Muka(Z,-.90,-.155); y=np.linspace(-.160,-.855,41)      # lajur penutup kancing, saku miring, dan jahitan
DR=depan_rapat(Z); K.lembar('bluse__bluse',lambda a,b:DR(.016+.021*np.asarray(a),-.158-.700*np.asarray(b),.0014),np.linspace(-1,1,5),np.linspace(0,1,41),0.,.0028,F.luar); jahitan(K,'bluse','jahit',DR(.032,y,.0046)); jahitan(K,'bluse','jahit',DR(-.0035,y,.0044))
for sg in(1,-1): saku(Z,F,'bluse','bluse',sg*W(40),-.710,.072,.10,lid=.052,ujung=.014,kancing='kancing',rk=.0075,badan=False,miring=-sg*.16,jahit='jahit')
lengan_manset(Z,'bluse','bluse',AL2-.056,AL2-.012,tebal=.0026,lebih=.0016,jahit='jahit')
Z.sabuk('sabuk','kulit_sabuk',y=-.632,w=.0225,ujung=.0); q=Kaku(); q.loft('sabuk__besi_tempa',[0.,.0006,.0030,.0034],0.,[.030,.0315,.0315,.030],[.021,.0225,.0225,.021],nj=26,pang=5.); q.lembar('sabuk__besi_tempa',lambda u,v:(lambda u,v:np.stack([.0140*u*np.sqrt(1-v**2*.5),.0034+.0022*np.clip(1-u**2-v**2,0,1)**.5,.0140*v*np.sqrt(1-u**2*.5)],-1))(*bc_(u,v)),np.linspace(-1,1,13),np.linspace(-1,1,13),0.,.0008,lambda Q:0*Q+[0,1.,0]); R_=np.array([[1.,0,0],[0,0,-1],[0,1.,0]]).T@np.eye(3)
gantung_di(Z,(lambda KK:([KK.tambah(n,(np.asarray(m[0])[:,[0,2,1]]*[1,1,1],np.asarray(m[1])[:,[0,2,1]],np.asarray(m[2])[:,::-1])) for n,m in q.hasil().items()],KK)[1])(Kaku()),0.,-.632,.0040)
tali_pundak(Z,'bluse','bluse',sisip='kelim',kancing='kancing'); kerah_rebah(Z,'bluse','kerah',jahit='jahit')
Z.tambah_medan(('bluse','sabuk'))
# kaleng masker di pinggul kiri belakang, bertali dari bahu kanan
Kl=Kaku(); kaleng_masker(Kl,'kaleng'); ke=gantung_di(Z,Kl,104,-.765,.0610); p=ke([[-.050,.050,0],[.050,.050,0]]); ta=ke([[-.050,.082,-.058],[.050,.082,-.058]])
tc,tn=Z.tali_badan('kaleng','anyaman',[ke([-.064,.100,-.060]),[.158,-.590,.085],[.108,-.510,.135],[.0,-.380,.15],[-.090,-.230,.09],[-.112,-.150,-.03],[-.070,-.300,-.14],[.060,-.520,-.15],ke([.066,.112,-.060])],w=.0140,teb=.0024,n=120); ts=u_(np.cross(np.gradient(tc,axis=0),tn)); sx=u_(ke([.05,0,0])-ke([-.05,0,0]))
for q_,ie,ia in((-.0570,0,5),(.0570,-1,-6)):      # ujung tali turun dari jas, lalu melingkari telinga kaleng
    tb=halus_garis([tc[ia],tc[ie],*ke([[q_,.070,-.0560],[q_,.050,-.046],[q_,.045,-.030],[q_,.044,-.014],[q_,.034,.004]])],7); s0=ts[ie]*np.sign(ts[ie]@sx); q=np.clip(np.linspace(0,2.2,len(tb)),0,1)[:,None]; K.isi('kaleng__anyaman',[Sj.pita(tb,u_(s0*(1-q)+sx*q),.0024,.0110)]); K.bola('kaleng__besi',ke([q_,.044,-.002]),.0055,(1,1,1),1)
Gr=Kaku(); granat_batang(Gr,'granat',kait=-1); gantung_kait(Z,Gr,67,-.632,-.915,.128); Z.tambah_medan(('kaleng',))
# ---- Infanterie-Panzer: pelat dada satu lembar, dua kait bahu, tiga pelat perut pada tali tenun berbantal kempa
T=TabungBadan(np.minimum(Z.B,.2),Z.lo,Z.h,Z.CZ,-.90,-.150,.0120,None,None,halus=(5.,5.)); Y0=-.590
y_=np.linspace(-.66,-.15,103); tm=N.gaussian_filter1d(np.interp(y_,[-.60,-.45,-.36,-.285,-.235,-.200,-.170],[53,55,53,52,57,65,71]),2.,mode='nearest'); TM=lambda y:W(np.interp(y,y_,tm))
def FD(a,b): a,b=bc_(a,b); yt=np.interp(np.abs(a),[0,.20,.42,.58,.70,.90,1],[-.228,-.224,-.206,-.187,-.178,-.179,-.190]); yb=Y0-.006*(1-a**2); y=yb+(yt-yb)*(b+1)/2; t=TM(y)*a; r=T.r(t,y)+.006*np.exp(-((y+.42)/.13)**2)+.011*np.exp(-(1-b)/.045)*np.clip(1-(np.abs(a)/.60)**4,0,1)+.006*np.clip((Y0+.05-y)/.05,0,1)**2; return np.stack([r*np.sin(t),y,T.CZ+r*np.cos(t)],-1)
G=pelat_tepi(K,'zirah',FD,0.,T.luar,'baja_cat',nu=61,nv=45,sudut=(.05,.02),teb=.0034,gulung=.0026); lr=lambda q:u_(T.luar(q))
Z.tambah_medan(('zirah',)); SB=kait_bahu(Z,'zirah','baja_cat',xa=.084,xb=.160,ph=(36,158),off=.0016,paku_=('baja_cat',.0062))
for x in(-.47,.47): p=G(np.array([x]),np.array([-.38])); paku(K,'zirah__baja_cat',p+lr(p)*.0034,lr(p),.0058,.0042)
for x in(-.47,.47): K.lembar('zirah__kempa',lambda a,b,x=x:G(x+.20*np.asarray(a),-.30+.30*np.asarray(b))-lr(G(x+.20*np.asarray(a),-.30+.30*np.asarray(b)).reshape(-1,3)).reshape(np.broadcast(a,b).shape+(3,))*.0125,np.linspace(-1,1,7),np.linspace(-1,1,7),0.,.0070,T.luar)
T2=TabungBadan(np.minimum(Z.B,.2),Z.lo,Z.h,Z.CZ,-.86,-.50,.0060,None,None,halus=(5.,5.)); RD=T2.r(np.linspace(-1.1,1.1,61)[:,None],np.linspace(-.60,-.80,21)[None]).max(1); GP=[]
def FP(ya,yb,wa,wb,o,bulat=0.):
    def f(a,b):
        a,b=bc_(a,b); v=(1-b)/2; w=wa+(wb-wa)*v
        if bulat: w=np.where(v>bulat,wb*np.sqrt(np.clip(1-((v-bulat)/(1.02-bulat))**2,.0025,1)),wa+(wb-wa)*v/bulat)
        y=ya+(yb-ya)*v; x=a*w; t=np.arcsin(np.clip(x/.235,-.97,.97)); r=N.gaussian_filter1d(RD,3,mode='nearest'); z=np.interp(t,np.linspace(-1.1,1.1,61),r)*np.cos(t)+.0030*(1-a**2); return np.stack([x,y,T2.CZ+z+o],-1)
    return f
for k,(ya,yb,wa,wb,o,bl) in enumerate(((-.560,-.735,.176,.170,.0075,0),(-.712,-.868,.158,.150,.0038,0),(-.845,-.985,.112,.106,.0,.35))): GP.append(pelat_tepi(K,'perut',FP(ya,yb,wa,wb,o,bl),0.,T2.luar,'baja_cat',nu=39,nv=19,sudut=(.05,.05) if not bl else (.02,.02),teb=.0032,gulung=.0023))
for x in(-.062,.062):      # dua tali tenun di balik pelat, dipaku ke tiap pelat
    p=np.array([G(np.array(x/.18),np.array(b)) for b in(-.55,-.80)]+[GP[0](np.array(x/.175),np.array(b)) for b in(.5,-.6)]+[GP[1](np.array(x/.155),np.array(b)) for b in(.3,-.6)]+[GP[2](np.array(x/.110),np.array(b)) for b in(.5,-.1)])-[0,0,.0080]; K.isi('perut__tenun',[Sj.pita(p,np.repeat([[1.,0,0]],len(p),0),.0026,.0170)])
    for g,q in zip(GP,(.175,.155,.110)): p=g(np.array([x/q]*2),np.array([.35,-.05])); paku(K,'perut__baja_cat',p+lr(p)*.0032,lr(p),.0050,.0026)
# ---- helm baja M1916: tanduk ventilasi menahan pelat dahi
H=Helm(Z,AX=.1060,AF=.1220,AB=.1270,Yb=.030,Yt=.176,profil=[(0,1),(.25,.985),(.50,.915),(.70,.785),(.86,.58),(.955,.34),(1,.004)],pang=2.15); d_=lambda t:np.degrees(np.abs(np.mod(t+np.pi,2*np.pi)-np.pi)); hl=lambda t:ss((d_(t)-46)/30)
H.kubah('helm_cat',gulung=0,teb=.0016); lb=lambda t:.030*(1-hl(t))+(.022+.011*ss((d_(t)-110)/60))*hl(t); tr=lambda t:.016*(1-hl(t))+(.072-.006*ss((d_(t)-120)/60))*hl(t); H.pinggiran('helm_cat',lebar=lb,turun=lambda t,v:tr(t)/lb(t)*(v**.72*hl(t)+(1-hl(t))*(.6*v+.4*v**2)),gulung=.0016,nm='tepi',nu=145,nv=11,teb=.0016)
a=np.array([W(s*x) for s in(1,-1) for x in(42,112)]+[np.pi]); paku(K,'kabuto_kubah__helm_cat',H(a,.035+0*a,.0016),H.n(a,.035+0*a),.0062,.0024)
for sg in(1,-1): c=H(W(sg*82),.40,.0); n_=H.n(W(sg*82),.40); n_=u_(n_*[1,.25,1]); ax=u_(np.cross([0,0,1.],n_)); bubut(K,'kabuto_kubah__helm_cat',[0,.0012,.0070,.0074,.0190,.0200,.0200],[.0165,.0150,.0120,.0092,.0092,.0084,.0060],20,R=np.stack([ax,n_,np.cross(ax,n_)],1),T=c)
H.tali_dagu('tali_kulit',w=.0085)
q=H.tahap('pelat_dahi',12,[0,.02,.16]); FH=lambda a,b:(lambda a,b:H(W(79)*a,(.045+.20*np.abs(a)**2.6)*(1-b)/2+(.76-.34*np.abs(a)**2.2)*(1+b)/2,.0046+.0030*(1-np.abs(a)**3)))(*bc_(a,b)); pelat_tepi(K,q,FH,0.,H.luar,'pelat_cat',nu=49,nv=25,sudut=(.03,.02),teb=.0058,gulung=.0034)
t=np.linspace(W(80),W(280),49); K.isi(f'{q}__tali_kulit',[Sj.pita(H(t,.345+.03*np.sin(np.linspace(0,np.pi,49)),.0036),np.repeat([[0,1.,0]],49,0),.0024,.0085)]); c=H(np.pi,.375,.0055); K.pipa(f'{q}__besi',c+np.array([[x*.012,y*.011,0] for x,y in((-1,-1),(-1,1),(1,1),(1,-1))]),.0016,True,ns=5)
T=Kaku(); senapan98(T,'senapan',tali='tali_kulit')

Z.selesai(['celana','sepatu','puttee','bluse','sabuk','kaleng','granat','zirah','perut','helm','senapan'],'helm',kanan=dict(K=T,grup='senapan',nama='senapan',r=.0180,titik=(-.375,-.625,.245),poros=(-.03,1.,-.03),lantai=-1.040,mata=(.15,0,1.)))
