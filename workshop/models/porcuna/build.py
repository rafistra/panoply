# Prajurit Iberia sekitar 450 SM menurut patung "Guerrero de la doble armadura", Cerrillo Blanco, Porcuna (Museo Ibero, Jaen): cakram dada bertali, pelindung bahu, helm kulit dan perunggu, falcata, caetra, soliferreum
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/greek/kit.py').read(),'greek/kit.py','exec'))
exec(compile(open('/home/claude/zirah/bengkel/europe/bronze.py').read(),'europe/bronze.py','exec'))
Z=Zirah('porcuna'); K=Z.K
Z.bahan('perunggu','perunggu_terang','besi','besi_tempa','linen','kulit_sabuk','tali_kulit','kulit_sarung','kulit_sepatu','tepi_sepatu','sol','papan','tepi_perisai','tali_pegangan','gagang','rambut_kepala',tunik='linen #e8dec6',tepi_merah='pita #8c2f2a',kulit_helm='kulit #6a3f25',kulit_bahu='kulit #8a5532',muka='kulit #7d4a2a')
Z.sepatu('sepatu','kulit_sepatu',tinggi=.022,tepi='tepi_sepatu')
V=lambda X,Y,Z_:np.maximum(np.where(Z_>.0,Y-(-.222+1.15*np.abs(X)),-9.),np.where(Z_<=.0,Y-(-.168+.75*np.abs(X)),-9.))
Z.baju('tunik','tunik',hem=-.925,leher=-.120,lengan=.13,longgar=.0015,lengan_prof=[(0,.002),(.13,.004)],kibar=.034,lipat=.018,tepi='tepi_merah',tepi_w=.011,tepi_di=('hem','lengan'),ikat=-.600,cekik=.008,potong=V)
Z.sabuk('sabuk','kulit_sabuk',y=-.590,w=.0330,ujung=0)
for v in(-.98,-.34,.34,.98): a=np.linspace(0,2*np.pi,121)[:-1]; K.pipa('sabuk__kulit_sabuk',Z.Sb(a,0*a+v,.0038),.0024,True,ns=6)
K.lembar('sabuk__perunggu_terang',lambda u,v:Z.Sb(.235*np.asarray(u),.92*np.asarray(v),0.),np.linspace(-1,1,13),np.linspace(-1,1,9),.0062,.0018,Z.luar); e=np.linspace(-1,1,13); K.pipa('sabuk__perunggu_terang',np.concatenate([Z.Sb(.235*e,0*e-.92,.0072),Z.Sb(0*e[1:-1]+.235,.92*e[1:-1],.0072),Z.Sb(.235*e[::-1],0*e+.92,.0072),Z.Sb(0*e[1:-1]-.235,.92*e[1:-1][::-1],.0072)]),.0017,True,ns=6)
for y in(-.55,0,.55): K.pipa('sabuk__perunggu_terang',Z.Sb(np.linspace(-.16,.16,11),0*np.linspace(0,1,11)+y,.0082),.0030,ns=8); paku(K,'sabuk__perunggu_terang',Z.Sb(np.array([-.19,.19]),np.array([y,y]),.0080),Z.luar(Z.Sb(np.array([-.19,.19]),np.array([y,y]))),.0042,.0030)
Z.tambah_medan(('sabuk__',))
# pelindung bahu kulit berlapis
Z._lidah_bahu('bahu','kulit_bahu',x=.122,lebar=.044,y0=-.262,a0=14,a1=150,teb=.0036,naik=.0026,kaku=.5,bentuk=lambda e:np.interp(e,[0,.12,.5,.88,1],[.62,.92,1.,.92,.62]),gulung='tepi_sepatu',rg=.0020); Z._tambah_lapis(Z.LB_)
LB2=Z._lidah_bahu('bahu','kulit_bahu',x=.132,lebar=.030,y0=-.255,a0=34,a1=132,teb=.0030,naik=.0016,kaku=.5,bentuk=lambda e:np.interp(e,[0,.15,.5,.85,1],[.55,.95,1.,.95,.55]),gulung='tepi_sepatu',rg=.0017); Z._tambah_lapis(Z.LB_)
# cakram dada dan punggung dengan tali lebar yang menyilang di punggung
q_d=.140; pd,nd=Z.cakram_badan('cakram','perunggu_terang',0.,-.345,q_d,cembung=.010,tepi=.008); pb,nb_=Z.cakram_badan('cakram','perunggu_terang',180.,-.345,q_d,cembung=.010,tepi=.008)
def di_cakram(p,n,r,a,o=.0): R=bingkai_bidang(p,n); a=np.asarray(a,float); return p+np.outer(r*np.sin(a),R[:,0])+np.outer(r*np.cos(a),R[:,1])+n*o
for p,n in((pd,nd),(pb,nb_)):
    a=np.linspace(0,2*np.pi,61)[:-1]; K.pipa('cakram__perunggu_terang',di_cakram(p,n,q_d-.004,a,.0015),.0028,True,ns=7); K.pipa('cakram__perunggu_terang',di_cakram(p,n,.030,a[::2],.0105),.0018,True,ns=6); K.bola('cakram__perunggu_terang',p+n*.0112,.0100,(1,1,.9) if False else (1,1,1),2)
Z.tambah_medan(('cakram__',))
def tali(a,b,tengah,w=.0105): Z.tali_badan('cakram','kulit_sabuk',[a]+tengah+[b],w=w,teb=.0028,n=46)
for s in(1,-1):
    A=di_cakram(pd,nd,q_d-.012,np.array([W(38)*s]),.004)[0]; B=di_cakram(pb,nb_,q_d-.012,np.array([W(-38)*s]),.004)[0]; B=B if B[0]*s>0 else di_cakram(pb,nb_,q_d-.012,np.array([W(38)*s]),.004)[0]
    tali(A,B,[np.array([.072*s,-.190,.050]),np.array([.072*s,-.130,-.020]),np.array([.072*s,-.185,-.105])])
    for p,n,sg in((pd,nd,1),(pb,nb_,1)):
        C=di_cakram(p,n,q_d-.010,np.array([W(128)*s]),.004)[0]; D_=np.array([.150*s,-.520,p[2]*.45+(-.008)]); Z.tali_badan('cakram','kulit_sabuk',[C,(C+D_)/2+[.012*s,0,0],D_,np.array([.158*s,-.592,-.012])],w=.0080,teb=.0028,n=36)
    for P_ in(A,B): paku(K,'cakram__perunggu',P_[None]+(nd if P_ is A else nb_)*.0028,[nd if P_ is A else nb_],.0070,.0050)
Z.tambah_medan(('cakram__',))
for s in(1,-1): P_=Z.Sb(np.arctan2(.158*s,-.012-Z.CZ),0.,.0068); paku(K,'cakram__perunggu_terang',P_[None],[u_(Z.luar(P_))],.0095,.0065)
# dua cakram kecil di bahu
for s in(1,-1):
    f=LB2[s]; p=f(0.,.40,.0045); n=u_(f(0.,.40,.02)-f(0.,.40,0.)); R=bingkai_bidang(p,n,(0,0,1.)); K2=Kaku(); cakram_z(K2,'bahu__perunggu_terang',.03,[(.0004,.0095),(.006,.0085),(.010,.0045),(.022,.0040),(.027,.0030),(.029,-.001),(.0285,-.006)],na=40); pasang(K,K2,R,p)
gelang_lengan_(Z,'gelang','perunggu_terang',AL1-.085,n=4.6,r=.0042,jarak=.0105,sisi=(1,),atas=True,spiral=True)
Z.rambut(janggut=False,nm='rambut',garis=((0,.064),(.55,.060),(.95,.040),(1.25,-.012),(1.50,.008),(1.75,-.050),(2.10,-.105),(3.15,-.118)))
# helm: kubah kulit tinggi membulat, bibir tebal, pita tengah perunggu, pelindung telinga yang menggantung lurus
H=Helm(Z,AX=.1030,AF=.1260,AB=.1290,Yb=.030,Yt=.176,pang=2.25,profil=[(0,1),(.20,1.01),(.42,.975),(.62,.865),(.79,.68),(.92,.42),(.985,.16),(1,.03)])
H.kubah('kulit_helm',teb=.0032,gulung=.0030); H.pita_datar('perunggu_terang',f0=.0,f1=.13,teb=.0024,nm='dahi',tepi='perunggu')
q=H.tahap('dahi',20,[0,.05,.03])+'__perunggu_terang'; a=np.linspace(-np.pi,np.pi,97)[:-1]; K.pipa(q,H(a,0*a+.004,.0045),.0052,True,ns=9); H.pita_tegak('perunggu_terang',n=2,w0=.027,w1=.020,f0=.13,f1=.99,teb=.0014,paku_='perunggu',jarak=.040)
H.pipi('kulit_helm',panjang=.122,profil=((0,.024),(.3,.021),(.7,.018),(.9,.019),(1,.016)),tengah=((0,-.006),(.5,-.002),(1,.010)),teb=.0034,tepi='perunggu_terang',engsel='kulit_sabuk',rapat=.006,lebar_x=.0940,gulung=.0024)
q=H.tahap('hias',15,[0,.02,.14])+'__perunggu_terang'; e=np.linspace(0,1,44)
for s in(1,-1):
    R_=float(H.Re(W(88))); th=e*4.6*np.pi; rr=.021*(1-e*.86); K.pipa(q,H(s*(W(88)+rr*np.cos(th)/R_),.42+rr*np.sin(th)/H.LP,.0052),np.interp(e,[0,1],[.0034,.0022]),ns=7); K.bola(q,H(s*W(88),.42,.005),.0055,(1,1,1),2)
# jambul: binatang buas rebah, hanya dua kaki depannya yang selamat di patung
q=H.tahap('jambul',8,[0,.18,0])+'__perunggu_terang'; pt=float(H(0.,.995)[1])+.0045; zc=H.CZ; B=lambda p,r,sk=(1,1,1):K.bola(q,np.array(p,float)+[0,pt,zc],r,sk,3)
pj=np.array([[0,.0150,-.072],[0,.0190,-.050],[0,.0200,-.015],[0,.0210,.018],[0,.0290,.038],[0,.0360,.050]]); pj=Cs(range(6),pj)(np.linspace(0,5,30)); K.pipa(q,pj+[0,pt,zc],np.interp(np.linspace(0,1,30),[0,.10,.25,.5,.72,.88,1],[.0060,.0165,.0175,.0140,.0170,.0150,.0125]),ns=14); B([0,.0400,.056],.0150,(1,.95,1.05)); B([0,.0350,.070],.0085,(1,.85,1.1))
for s in(1,-1):
    B([s*.0100,.0520,.050],.0048); K.pipa(q,Cs(range(4),np.array([[s*.013,.018,.026],[s*.015,.006,.040],[s*.015,.0035,.062],[s*.015,.0030,.082]]))(np.linspace(0,3,14))+[0,pt+.001-0*.001,zc]-np.c_[np.zeros((14,1)),(np.linspace(0,1,14)**2*.012)[:,None],np.zeros((14,1))],np.interp(np.linspace(0,1,14),[0,.5,.9,1],[.0085,.0068,.0075,.0050]),ns=10); B([s*.0135,.0110,-.052],.0125,(.75,1.,1.35)); K.pipa(q,np.array([[s*.016,.004,-.050],[s*.017,.0025,-.034],[s*.017,.0020,-.022]])+[0,pt,zc],np.array([.0070,.0062,.0045]),ns=9)
K.pipa(q,Cs(range(4),np.array([[0,.014,-.076],[.014,.004,-.084],[.024,-.004,-.066],[.026,-.006,-.044]]))(np.linspace(0,3,18))+[0,pt,zc],np.linspace(.0042,.0030,18),ns=8)
# falcata di sarung, tergantung di tali bahu lebar
LB=.47; lb=[(0,.0170),(.18,.0155),(.45,.0205),(.70,.0265),(.88,.0190),(1,.0010)]
KP=Kaku(); g=sarung_pedang(KP,LB,lb,RC=-.85,logam='besi',gelang=(.05,.19),nm='falcata',gelang_h=.008,ujung=.035); gagang_burung(KP,'falcata','besi_tempa'); balok(KP,'falcata__perunggu',np.array([.002,.004,.016,.018]),np.array([.0170,.0200,.0205,.0175]),np.array([.0085,.0105,.0105,.0085]),2.4,nn=16); Z.telamon(KP,g,bahan='kulit_sabuk',w=.0165)
# soliferreum: lembing besi utuh, pegangan menebal di tengah, ujung berkait
T=Kaku(); y=np.array([-1.10,-1.02,-.20,-.075,-.060,-.045,0,.045,.060,.075,.20,.70,.74]); T.loft('soliferreum__besi',y,0.,np.array([.0008,.0052,.0058,.0062,.0092,.0080,.0094,.0080,.0092,.0062,.0058,.0054,.0054]),np.array([.0008,.0052,.0058,.0062,.0092,.0080,.0094,.0080,.0092,.0062,.0058,.0054,.0054]),nj=12)
bilah_pedang(T,'soliferreum__besi',.16,[(0,.0054),(.12,.0060),(.45,.0105),(.70,.0095),(1,.0006)],YB=.735,jenis='intan',tb=.0050)
for s in(1,-1): T.pipa('soliferreum__besi',np.array([[s*.009,.800,0],[s*.0125,.782,0],[s*.0165,.764,0]]),np.array([.0030,.0024,.0006]),ns=7)
# caetra: papan bundar berlapis kulit dengan bonggol dan pegangan logam
S=Kaku(); R=.270; dl,bl=perisai_lingkar(S,R,.020,TK=.009,rt=.0062,paku_='perunggu_terang',umbo='perunggu_terang',umbo_r=.052,umbo_h=.036,tali='besi_tempa',paku_pegang='perunggu_terang',pegang=('tengah',-.048)); zf=lambda r:-.020*(r/R)**2; e=np.linspace(0,2*np.pi,61)[:-1]
for r in(.100,.190): S.pipa('perisai__tepi_perisai',np.stack([r*np.sin(e),r*np.cos(e),0*e+zf(r)+.0008],1),.0024,True,ns=6)
for i in range(8): a=i*np.pi/4; x=np.array([.145*np.sin(a)]); yy=np.array([.145*np.cos(a)]); paku(S,'perisai__perunggu_terang',np.stack([x,yy,0*x+zf(.145)+.0006],1),[[0,0,1.]],.0115,.0060)
Z.ikut=dict(rambut='helm')
Z.selesai(['sepatu','tunik','sabuk','bahu','cakram','gelang','helm','falcata','soliferreum','perisai'],'helm',kanan=dict(K=T,grup='soliferreum',nama='soliferreum',r=.0098,titik=(-.40,-.52,.215),lantai=-1.100),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=[0,0,-.048],r=.0098))
