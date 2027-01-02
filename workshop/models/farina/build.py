# Pemotong kawat Italia 1915 (Compagnie della morte): zirah Farina seperti di Wina dan Museo Tre Sassi, helm Farina seperti di Morges 1010178
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/europe/modern.py').read(),'europe/modern.py','exec'))
Z=Zirah('farina'); K=Z.K
cat_=lambda c,k=.62:dict(jenis='anyam',tekstur='steel',ubin=.16,kuat=.45,warna=c,logam=.30,kasar=k,dua=True)
Z.bahan('besi','besi_gelap','besi_tempa','linen','sol','tali_kulit',celana='wol #66695d',giubba='wol #6e7264',kerah='wol #6e7264',puttee='wol #74766a',jahit='polos #50543f',bot_kulit='kulit #5a3d28',kulit_hijau='kulit #5c5a3c',kulit_coklat='kulit #6b4427',farina=cat_('#5b6250'),farina_helm=cat_('#5f684f',.58),topi='wol #6b6f54',tali_boot='polos #2e241c',kanvas='linen #b5a684',benang='polos #8d7f60',cat_hitam=dict(jenis='polos',warna='#3c3f43',logam=.35,kasar=.55),kayu_gagang='kayu #a9824f',kuningan='emas #b08a48')
Z.celana('celana','celana',bawah=-1.27,prof=((-.72,.014),(-.95,.024),(-1.08,.020),(-1.17,.010),(-1.27,.001)),gombrong=.004,lipat=.006)
Z.sepatu('sepatu','bot_kulit',tinggi=.075,tepi='bot_kulit',longgar=.002); tali_sepatu(Z,'sepatu','tali_boot')
Z.selubung_kaki('mollettiere','puttee',atas=-1.160,bawah=yA+.030,tebal=.0068,naik=.0048,gel=.052,n=12000)
Z.baju('giubba','giubba',hem=-.850,lengan=ALL-.012,tebal=.0062,longgar=.007,lengan_prof=[(0,.009),(.25,.012),(.42,.010),(ALL,.005)],kibar=.018,lipat=.011,leher=-.136,ikat=-.615,cekik=.008,n=25000,buka='tengah')
haluskan_ketiak(Z,'giubba__giubba')
F=Muka(Z,-.88,-.155); y=np.linspace(-.160,-.838,41)
DR=depan_rapat(Z); K.lembar('giubba__giubba',lambda a,b:DR(.016+.021*np.asarray(a),-.158-.684*np.asarray(b),.0014),np.linspace(-1,1,5),np.linspace(0,1,41),0.,.0028,F.luar); jahitan(K,'giubba','jahit',DR(.032,y,.0046)); jahitan(K,'giubba','jahit',DR(-.0035,y,.0044))
kerah_tegak(Z,'kerah','kerah',jahit='jahit'); lengan_manset(Z,'giubba','giubba',AL2-.060,AL2-.012,tebal=.0026,lebih=.0016,jahit='jahit')
Z.sabuk('cinturone','kulit_hijau',y=-.622,w=.0210,logam='kuningan',ujung=.0)
for t in(-64,64):      # kantong peluru kulit ganda di kiri dan kanan
    q=Kaku(); [q.loft('cinturone__kulit_hijau',np.linspace(-.036,.036,7),x,[.027,.0285,.0285,.0285,.0285,.0285,.027],[.015,.0170,.0175,.0175,.0170,.0165,.0150],nj=18,pang=5.) for x in(-.030,.030)]; [q.isi('cinturone__kulit_hijau',[Sj.pita(np.array([[x,.036,-.010],[x,.0385,.006],[x,.032,.0185],[x,.006,.0195]]),np.repeat([[1.,0,0]],4,0),.0024,.0280)]) for x in(-.030,.030)]; [q.bola('cinturone__kuningan',[x,.010,.0215],.0050,(1,1,.6),1) for x in(-.030,.030)]; gantung_di(Z,q,t,-.640,.0205)
Z.tambah_medan(('giubba','kerah','cinturone'))
# sangkur M1891 di pinggul kiri belakang
KP=Kaku(); lb=[(0,.0115),(.9,.0105),(.97,.0050),(1,.0005)]; g=sarung_pedang(KP,.30,lb,YB=.011,kulit='kulit_hijau',logam='besi_gelap',gelang=(.05,),nm='sangkur',gelang_h=.010,ujung=.030); KP.loft('sangkur__kayu_gagang',[-.100,-.095,-.060,-.010,.002],0.,[.0120,.0140,.0120,.0125,.0125],[.0090,.0100,.0095,.0095,.0095],nj=14,pang=3.); KP.loft('sangkur__besi_gelap',[.002,.003,.011,.012],.006,[.022,.024,.024,.022],[.0085,.0095,.0095,.0085],nj=14,pang=3.); KP.loft('sangkur__besi_gelap',[-.112,-.110,-.098,-.096],0.,[.0120,.0145,.0145,.0125],[.0090,.0105,.0105,.0095],nj=14,pang=3.); Z.gantung(KP,g,sisi=1,pit=(92,98),tali='kulit_hijau')
# ---- zirah Farina: lembar dada trapesium, dua pelat bahu bertali kulit, dan celemek kanvas berisi
T=TabungBadan(np.minimum(Z.B,.2),Z.lo,Z.h,Z.CZ,-.70,-.150,.0125,None,None,halus=(6.,6.)); YT,YB_=-.222,-.566
def FD(a,b): a,b=bc_(a,b); y=YB_+(YT-YB_)*(b+1)/2; x=a*np.interp(b,[-1,-.55,.5,1],[.182,.178,.146,.130]); t=np.arcsin(np.clip(x/.235,-.97,.97)); r=np.maximum(T.r(t,y),T.r(t,np.clip(y-.05,-.60,0))*.55+T.r(t,y)*.45); return np.stack([x,y,T.CZ+r*np.cos(t)+.004*(1-a**2)+.004],-1)
G=pelat_tepi(K,'zirah',FD,0.,T.luar,'farina',nu=45,nv=41,sudut=(.05,.05),teb=.0032,gulung=.0022,paku_=('farina',.062,.016,.0052,.0026)); lr=lambda q:u_(T.luar(q))
Z.tambah_medan(('zirah',)); SD,lu=pelat_daun(Z,'zirah','farina',x0=.092,paku_=('farina',.058,.014,.0048,.0024))
K2=Kaku(); xg=.104      # lidah kulit berpaku antara lembar dada dan pelat bahu, dan tali silang di punggung
p=np.array([G(np.array(xg/.136),np.array(b))+lr(G(np.array([xg/.136]),np.array([b])))[0]*.0036 for b in(.50,.66,.84,.97)]+[SD(np.array(-.90),np.array(.09))+np.array([0,-.002,.0060]),SD(np.array(-.72),np.array(.10))+np.array([0,.0045,.0050])]); q=halus_garis(p,6); K2.isi('zirah__kulit_coklat',[Sj.pita(q,np.repeat([[1.,0,0]],len(q),0),.0030,.0135)]); paku(K2,'zirah__besi_tempa',p[[0,1,5]]+np.array([[0,0,.0020],[0,0,.0020],[0,.0016,.0014]]),[[0,0,1.],[0,0,1],[0,.7,.7]],.0052,.0028)
for n,m in K2.hasil().items(): K.tambah(n,m); K.tambah(n,cermin([m])[0])
pa=SD(np.array(.60),np.array(.12)); pb=G(np.array(-.95),np.array(-.80))
for sg in(1,-1): m_=np.array([sg,1,1.]); Z.tali_badan('zirah','kulit_coklat',[pa*m_+[0,.0,.002],[sg*.095,-.300,-.14],[0,-.420,-.15],[-sg*.120,-.505,-.10],[-sg*.178,-.535,-.02],pb*m_-[0,0,.004]],w=.0125,teb=.0026,off=.0022*(1+(sg<0)),n=90)
fz,T2=depan_gantung(Z,-.88,-.50,.0050); LC=lambda b:np.interp(b,[0,.08,.3,1],[.110,.117,.124,.176])
def FC(a,b,o=0.): a,b,o=bc_(a,b,o); x=a*LC(b); y=-.540-.440*b-.012*(1-a**2)*b; return np.stack([x,y,fz(x)+.010*b*(1-.5*np.abs(a))+.0022*np.cos(a*7+2*b)*b+o+.0032*np.abs(np.sin((x/.050+(y+.5)/.062)*np.pi/1.)*np.sin((x/.050-(y+.5)/.062)*np.pi))**.5],-1)
K.lembar('celemek__kanvas',FC,np.linspace(-1,1,73),np.linspace(0,1,73),0.,.0060,lambda Q:0*Q+[0,0,1.]); e=np.linspace(-1,1,61); K.pipa('celemek__kanvas',unik(np.concatenate([FC(0*e-1,(1-e)/2,.003),FC(e,0*e,.003),FC(0*e+1,(e+1)/2,.003),FC(-e,0*e+1,.003)])),.0042,True,ns=7)
for x in(-.085,.085): p=np.array([G(np.array(x/.18),np.array(b)) for b in(-.60,-.86)]+[FC(np.array(x/.13),np.array(b),.0070) for b in(.05,.11)]); p[:2]-=lr(p[:2])*.0035; K.isi('celemek__kulit_coklat',[Sj.pita(p,np.repeat([[1.,0,0]],4,0),.0026,.0110)]); paku(K,'celemek__besi_tempa',p[-1:]+[0,.004,.0016],[[0,0,1.]],.0050,.0026)
# ---- helm Farina: batok rendah, pita depan tinggi berlapis dengan lekuk mata, pita belakang pendek
H=Helm(Z,AX=.1050,AF=.1215,AB=.1260,Yb=.082,Yt=.158,profil=[(0,1),(.12,.985),(.36,.92),(.60,.79),(.80,.58),(.93,.34),(1,.004)],pang=2.1); H.kubah('farina_helm',gulung=0,teb=.0022)
def pita(nm,t0,t1,ya,yb,o,teb,urut,paku_):
    q=H.tahap(nm,urut,[0,-.02,.10 if urut<40 else -.08])
    def f(a,b): a,b=bc_(a,b); t=W(t0+(t1-t0)*(a+1)/2); lo=yb(np.degrees(t)); y=lo+(ya-lo)*(b+1)/2; r=H.Re(t)+o+.20*(ya-y)*.6*(.6+.4*np.abs(np.cos(t))); return np.stack([r*np.sin(t),y,H.CZ+r*np.cos(t)],-1)
    lu=lambda Q:(Q-[0,0,H.CZ])*[1,0,1]; g=pelat_tepi(K,q,f,0.,lu,'farina_helm',nu=89 if nm=='muka_baja' else 61,nv=17,sudut=(.02,.02),teb=teb,gulung=.0016); [paku(K,f'{q}__farina_helm',g(a,b)+u_(lu(g(a,b)))*teb,lu(g(a,b)),.0056,.0032) for a,b in paku_]; return g
lk=lambda d:-.040+.064*(1-ss((np.abs(d)-33)/9))+.004*np.cos(W(d*3))*0
e=np.array; GM=pita('muka_baja',-104,104,.094,lk,.0040,.0060,18,[(e([-.84,-.42,0,.42,.84]),0*e([1.]*5)+.84),(e([-.95,-.95,-.95,.95,.95,.95]),e([-.1,-.5,.62,-.1,-.5,.62])),(e([-.80,-.46,.46,.80]),0*e([1.]*4)-.84),(e([-.30,0,.30]),0*e([1.]*3)-.74)])
GB=pita('pita_belakang',92,268,.091,lambda d:.046+0*d,.0016,.0022,44,[(e([-.60,0,.60]),0*e([1.]*3)+.55)])
q=H.tahap('topi',89,[0,-.02,0]); H.putar(f'{q}__topi',lambda a,b,o:(lambda r:np.stack([r*np.sin(a),.046+.040*b-.026*np.clip(np.cos(a),0,1),H.CZ+r*np.cos(a)],-1))(H.Re(a)*(.945+.02*np.sin(np.pi*b))-.0015+o),np.linspace(-np.pi,np.pi,73),np.linspace(0,1,7),.0040)      # topi lapangan yang dipakai terbalik sebagai bantalan
H.tali_dagu('tali_kulit',w=.0085)
T=Kaku(); q2,d2=pemotong_kawat(T,'gunting',besi='cat_hitam',sudut=24.); GT=np.array([-.128,-.560,.265]); AR=u_(np.array([.30,.42,.86])); mt=np.array([1.,0,-.25]); mt=u_(mt-AR*(AR@mt)); R=np.stack([mt,AR,np.cross(mt,AR)],1)
Z.ikut=dict(kerah='giubba')
Z.selesai(['celana','sepatu','mollettiere','giubba','cinturone','zirah','celemek','helm','sangkur','gunting'],'helm',kanan=dict(K=T,grup='gunting',nama='gunting',r=.0142,titik=GT.tolist(),poros=AR.tolist(),mata=mt.tolist(),dua_tangan=dict(r=.0142,nama='gunting_kiri',titik=(R@q2+GT).tolist(),poros=(R@d2).tolist())))
