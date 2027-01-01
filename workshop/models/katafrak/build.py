# Katafraktos Bizantium sekitar 970: gabungan fresko Hosios Loukas, gading Demetrios, dan buku perang
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/eastern/kit.py').read(),'eastern/kit.py','exec'))
Z=Zirah('katafrak'); K=Z.K
Z.bahan('rantai','rantai_gelap','besi','besi_gelap','besi_tempa','perak','linen','kulit_sabuk','tali_kulit','sol','papan','tali_pegangan','gading','kulit','tepi_sepatu','kayu',kulit_bot='kulit #27304d',hose='wol_halus #5a4634',tunik_hijau='wol #3f5f43',tunik_biru='wol_halus #27365c',pita_emas='pita #cfa44e',lempeng='logam #b38a4e',bilah_merah='kulit #7a3423',mutiara='polos #e6dfd0',emas_sepuh='emas #cf9f45',selempang='sutra #9c2a28',kulit_sarung='kulit #8c2b28',tepi_perisai='kulit #6b4629',muka=dict(jenis='ubin',peta='shield.jpg',kasar=.62))
import os; AS=os.path.join(os.getcwd(),'assets/site/armours',Z.id)+'/'; os.makedirs(AS,exist_ok=True)

im=kanvas(512,1024,'#8a2a24'); c=(.5,.36)
for i in range(8): a=i*np.pi/4; q=lambda r,o:(c[0]+(r*np.sin(a)+o*np.cos(a)),c[1]-(r*np.cos(a)-o*np.sin(a))/2); poli(im,[q(.04,0),q(.15,.070),q(.25,.045),q(.285,0),q(.25,-.045),q(.15,-.070)],'#e0c98e' if i%2==0 else '#c98f45','#4a1712',3)
bulat(im,c,.060,'#2f4b76','#4a1712',3); simpan_cat(im,AS+'shield.jpg',aus=.4)
Z.celana('celana','hose',bawah=-1.40,prof=((-.72,.005),(-.95,.007),(-1.10,.006),(-1.20,.003),(-1.40,.0015)))
Z.sepatu('bot','kulit_bot',tinggi=.300,tepi='tepi_sepatu',longgar=.002)
Z.pelindung_kaki('betis','kulit',y0=-1.200,y1=-1.545,sudut=120,tali='tali_kulit',tepi=.0016,bilah=dict(n=6,bahan='besi',pita='kulit_sabuk',letak=(-.86,.84),w=.040))
Z.baju('tunik','tunik_hijau',hem=-1.06,lengan=ALL-.012,longgar=.002,lengan_prof=[(0,.003),(.25,.004),(.42,.003),(ALL,.0015)],kibar=.036,lipat=.020,tepi='pita_emas',tepi_w=.014,tepi_di=('hem','lengan'),ikat=-.590)
Z.baju('rantai','rantai',hem=-.72,lengan=.235,tebal=.0050,longgar=.002,lengan_prof=[(0,.004),(.235,.007)],kibar=.006,lipat=0,leher=-.116,ikat=-.590,n=20000)
Z.baju('rok','bilah_merah',hem=-1.000,lengan=0,tebal=.0050,longgar=.001,kibar=.030,lipat=.006,leher=-.150,ikat=-.590,kerut=0,belah=[('depan',-.70),('belakang',-.70)])
cel=lambda q:(np.abs(q[:,0])<.014+.04*np.clip((-.70-q[:,1])/.3,0,1))&(q[:,1]<-.70)
Z.badan_lempeng('rok','bilah_merah',-.990,-.640,w=.0340,h=.120,step=.1120,jenis='sisik',bulat=.14,teb=.0022,cembung=.0030,celah=cel,nt=4); m=Z.J['rok__bilah_merah']
KL=Z._licin(np.minimum(Z.B,.2))
for y in(-.972,-.860,-.748):
    a=np.linspace(0,2*np.pi,61)[:-1]; d=np.stack([np.sin(a),0*a,np.cos(a)],-1); c_=np.stack([0*a,0*a+y,0*a+Z.CZ],-1); r=radius(np.minimum(Z.B,.2),Z.lo,Z.h,c_,d,.42); p=c_+d*(r+.0072)[:,None]; k=~cel(p); paku(K,'rok__mutiara',p[k],d[k],.0048,.0040)
Z.badan_lempeng('klibanion','lempeng',-.668,-.160,w=.0195,h=.060,step=.0410,jenis='lamelar',teb=.0013,cembung=.0016,tali='kulit_sabuk',lengan_batas=.150,nt=3); Z.tali_bahu('klibanion','kulit_sabuk',x=.098,y0=-.270,lebar=.018); Z.tambah_medan(('klibanion__lempeng',))
Z.lengan_lempeng('bahu','bilah_merah',s0=-.030,s1=.250,w=.0300,h=.100,step=.0850,jenis='sisik',bulat=.14,teb=.0022,cembung=.0030,setengah=120)
f_,_=Z.jalan_lengan(); UL=np.minimum(Z.B,Z.L)
Z.pelindung_lengan('lengan','kulit',x0=.030,sudut=150,tali='tali_kulit',tepi=.0016,bilah=dict(n=6,bahan='besi',pita='kulit_sabuk',letak=(-.86,.84),w=.038))
Z.sabuk('sabuk','kulit_sabuk',y=-.610,w=.0130,logam='perak',ujung=.16)
c1,n1=Z.tali_badan('selempang','selempang',[[-.150,-.420,.05],[-.06,-.405,.11],[.06,-.405,.11],[.150,-.420,.05],[.155,-.425,-.05],[.05,-.42,-.13],[-.05,-.42,-.13],[-.155,-.425,-.05],[-.150,-.420,.05]],w=.0135,teb=.0036,n=110); i=int(np.argmax(c1[:,2])); p=c1[np.argmin(np.abs(c1[:,0])+(c1[:,2]<0)*9)]+[0,0,.006]; K.bola('selempang__selempang',p,.0125,(1.15,.95,.7),2); [K.isi('selempang__selempang',[Sj.pita(np.array([p+[sg*.004,-.004,0],p+[sg*.020,-.030,.004],p+[sg*.030,-.075,.002],p+[sg*.034,-.115,-.001]]),np.repeat([[1.,0,0]],4,0),.0026,.0090)]) for sg in(1,-1)]
H=Helm(Z,AX=.1030,AF=.1210,AB=.1230,Yb=.026,Yt=.196,profil=[(0,1),(.16,.97),(.36,.87),(.56,.70),(.75,.47),(.90,.23),(1,.05)])
H.kubah('besi',gulung=0); H.pinggiran('besi',lebar=lambda t:.006+.012*np.cos(t)**2,turun=lambda t,v:.45*v,gulung=.0020); H.pita_datar('emas_sepuh',.03,.20,teb=.0010,tepi='emas_sepuh')
for i in range(26):
    a=W(i*360/26); R_=float(H.Re(a)); u=lambda x,y:H(a+np.asarray(x)*.0115/R_,.055+np.asarray(y)*.120,.0032); K.pipa('kabuto_dahi__besi_gelap',u([-1,-1,-.3,-.3],[0,.9,.9,.25]) if i%3==0 else u([-.8,.1,.1,.8],[0,0,1,.55]) if i%3==1 else u([-.9,-.4,.3,.3],[.5,0,.15,1.]),.0011,ns=5)
H.puncak('besi',((0,.012),(.003,.009),(.008,.0055),(.016,.0085),(.024,.0070),(.034,.0035),(.044,.0005))); H.tirai('rantai_gelap',rb=.150,mk=.07,buka=0.,muka=-.030,cincin=None,n=15000,turun=-.002)
LB=.74; lb=[(0,.0255),(.3,.0245),(.7,.0210),(.90,.0155),(.97,.0085),(1,.0004)]
KP=Kaku(); g=sarung_pedang(KP,LB,lb,logam='emas_sepuh',gelang=(.05,.18),nm='pedang'); palang_pedang(KP,'pedang__emas_sepuh',.012,L=.050,h=.0060,t=.0090); gagang_pedang(KP,'pedang__gading',lilit=.012); bonggol(KP,'pedang__emas_sepuh',-.046,'bola',r=.016); Z.gantung(KP,g,sisi=1,logam='perak')
T=Kaku(); gada(T,'gada','flens',yk=.48,YP=-.14,r=.0125,logam='besi_tempa',n=6,R=.036,H=.105)
S=Kaku(); dl,bl,_s=perisai_lengkap(S,'tetes',.45,.90,cekung=.060,atas=.10,tegak=.02,paku_='besi_tempa')
Z.ikut=dict(bahu='klibanion')
Z.selesai(['celana','bot','betis','tunik','rantai','rok','klibanion','lengan','sabuk','selempang','helm','pedang','gada','perisai'],'helm',kanan=dict(K=T,grup='gada',nama='gada',r=.0125,titik=(-.36,-.60,.25),poros=(-.18,1.,.45),mata=(0,-.4,1.)),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=[0,0,-.050],r=.0098,bawah=-.55))
