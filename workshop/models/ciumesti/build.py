# Panglima Kelt dari Ciumești: helm besi berburung perunggu bersayap, baju rantai, pelindung kaki Yunani, tombak, perisai panjang
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/roman/kit.py').read(),'roman/kit.py','exec'))
Z=Zirah('ciumesti'); K=Z.K
Z.bahan('besi','besi_tempa','besi_gelap','perunggu','perunggu_terang','linen','kulit_sabuk','tali_kulit','tepi_sepatu','sol','kayu_tombak','rantai','kayu','kulit','tali_pegangan','kulit_sarung','kayu_gagang','tepi_perisai',kotak=dict(jenis='ubin',peta='checks.jpg',kasar=.95),wol_tunik='wol_halus #93402c',pita_kuning='pita #c29a45',kulit_bot='kulit #5c3c26',muka='kulit #6e2a24',rusuk_kayu='kayu #8a6a42',papan='kayu #9a764c',koral='polos #b5402c',mata_putih='polos #e6dfcf',umbo_besi='besi_tempa #6d7076')
kotak_kain(Z,'checks.jpg','#5f6a40',[(0,.50,'#6a4a30'),(.47,.06,'#3b3a28')],n=6)
Z.celana('celana','kotak',gombrong=.012); Z.motif_kain('celana__kotak',skala=.24,halus=40)
Z.sepatu_tali('sepatu','kulit_bot',tinggi=.112)
Z.tunika(hem=-.935,lengan=.50,lengan_prof=[(0,.006),(.20,.010),(.38,.007),(.50,.004)],tepi='pita_kuning',tepi_w=.014,tepi_di=('hem','lengan'))
betis_hoplit(Z,'perunggu_terang',y0=-1.055,y1=-1.470,lutut=.030)
Z.hamata('rantai',hem=-.800,lengan=.020)
Z.bahu_ganda('rantai',bentuk='lidah',y0=-.335,x0=.045,x1=.125)
F=Z.muka_badan(1)
for sg in(1,-1):      # dua cakram perunggu berpola S di ujung pelapis bahu
    p=F(np.array([sg*.085]),np.array([-.318]),.0010)[0]; q=[F(np.array([sg*.085+dx]),np.array([-.318+dy]),0.)[0] for dx,dy in((.015,0),(-.015,0),(0,.015),(0,-.015))]; n_=u_(np.cross(q[0]-q[1],q[2]-q[3])); n_*=np.sign(n_[2]); u=u_(np.cross([0,1.,0],n_)); v=np.cross(n_,u); R=np.stack([u,n_,np.cross(u,n_)],1); bubut(K,'rantai2__perunggu_terang',[-.002,-.0018,.0018,.0030,.0022,.0024,.0024],[.0003,.0205,.0210,.0195,.0180,.0100,.0003],36,R=R,T=p+n_*.002); K.bola('rantai2__perunggu_terang',p+n_*.0046,.0058,(1,1,.8),2)
    for i in range(6): a=i*np.pi/3; e=np.linspace(-1,1,13); r=.0135+.0028*np.sin(e*np.pi); K.pipa('rantai2__perunggu_terang',p+n_*.0050+(r*np.cos(a+e*.36))[:,None]*u+(r*np.sin(a+e*.36))[:,None]*v,.0011,ns=5)
Z.sabuk('sabuk','kulit_sabuk',y=-.600,w=.0190,logam='perunggu',ujung=0)
LB=.65; KP=Kaku(); g=sarung_pedang(KP,LB,[(0,.0225),(.6,.0215),(.93,.0150),(1,.0030)],kulit='besi_tempa',logam='besi_gelap',gelang=(.05,.20),ujung=.060,nm='pedang',gelang_h=.006); gagang_sarung(KP,'pedang__kayu_gagang',GP=0.054); palang_pedang(KP,'pedang__besi_tempa',.012,L=.027,h=.0055,t=.0095,turun=.008); bonggol(KP,'pedang__kayu_gagang',-.050,'bola',r=.0165)
Z.gantung(KP,g,sisi=-1,pit=(66,74),yaw=(-10,-2),zz=(-.02,.02,.05),tali='besi_gelap')
def rantai_sabuk(t0,t1,y0,turun,r=.0052,n=26):      # rantai besi bermata yang melengkung dari sabuk
    e=np.linspace(0,1,n); t=W(t0+(t1-t0)*e); c=Z.Sb(t,-1.05,Z.sabuk_teb+.004); c[:,1]-=turun*4*e*(1-e); c=c+u_(c*[1,0,1]-[0,0,Z.CZ])*(.020*4*e*(1-e))[:,None]; U=Z.iris(-1.,-.4) if False else None
    for i in range(n):
        d=u_(c[min(i+1,n-1)]-c[max(i-1,0)]); o=u_(c[i]*[1,0,1]-[0,0,Z.CZ]); s_=u_(np.cross(d,o)); w_=s_ if i%2 else o; a=np.linspace(0,2*np.pi,13)[:-1]; K.pipa('sabuk__besi_gelap',c[i]+(r*1.25*np.cos(a))[:,None]*d+(r*.72*np.sin(a))[:,None]*w_,.0013,True,ns=5)
rantai_sabuk(-20,-88,-.60,.060)
H=Helm(Z,AX=.1000,AF=.1150,AB=.1180,Yb=.040,Yt=.162,pang=2.1,profil=PROFIL_BULAT,rim=lambda t:-.018*ss((q_(t)-125)/35)); H.kubah('besi_tempa',gulung=.0020)
H.tengkuk_pelat('besi_tempa',lebar=.034,w=62,miring=.75,rusuk=1); H.pita_busur('besi',62,118,.0,.34,nm='hias',urut=17,bentuk=lambda u:np.sqrt(np.clip(1-np.abs(u)**2.4,0,1)),cermin_=True) if False else None
H.tahap('hias',17,(0,.02,.12))
for sg in(1,-1):
    e=np.linspace(-1,1,21); v=np.linspace(0,1,9); K.lembar('kabuto_hias__besi',lambda a,b,sg=sg:H(sg*W(90)+a*.62,.015+b*.40*np.sqrt(np.clip(1-np.abs(a)**2.6,0,1)),.0016),e,v,0.,.0012,H.luar); H.garis_kubah('besi',sg*W(90)+e*.62,.015+.40*np.sqrt(np.clip(1-np.abs(e)**2.6,0,1)),.0016,o=.0016,nm='hias')
    for t,f in((90,.285),(76,.125),(104,.125)): p=H(W(sg*t),f,.0028); paku(K,'kabuto_hias__perunggu_terang',p[None],H.n(W(sg*t),f)[None],.0100,.0080)
def dek(Kc,G,q): [paku(Kc,f'{q}__perunggu_terang',(G(np.array(a_),np.array(b_))+[.0016,0,0])[None],[[1.,0,0]],.0082,.0060) for a_,b_ in((.45,.45),(-.45,.45),(.0,-.55))]
H.pipi('besi',panjang=.100,engsel='besi_tempa',dekor=dek,profil=((0,.026),(.14,.036),(.34,.038),(.52,.024),(.64,.021),(.80,.026),(.92,.021),(1,.006)),tengah=((0,-.006),(.4,.002),(.7,.018),(1,.026)))
q=H.tahap('puncak',6,[0,.24,0]); c=H.pusat(); yb=c[1]; cz=c[2]
bubut(K,f'{q}__besi',yb+np.array([-.012,-.010,.004,.012,.020,.022,.026,.030,.033,.037,.040,.052]),[.046,.0455,.030,.018,.0105,.0135,.0135,.0095,.0125,.0125,.0085,.0080],28,T=np.array([0,0,cz]))
yt=yb+.056; K.pipa(f'{q}__perunggu',np.array([[-.026,yt,cz],[.026,yt,cz]]),.0112,ns=18); [K.pipa(f'{q}__perunggu_terang',np.array([[sg*.024,yt,cz],[sg*.028,yt,cz]]),.0130,ns=18) for sg in(1,-1)]
B='perunggu_terang'; yk=yt+.098      # burung: badan, kepala, ekor, sayap, kaki
e=np.linspace(0,1,18); bd=Cs(range(6),np.array([[0,yk-.014,cz-.105],[0,yk-.006,cz-.070],[0,yk,cz-.010],[0,yk+.006,cz+.045],[0,yk+.030,cz+.078],[0,yk+.046,cz+.098]]))(e*5); K.pipa(f'{q}__{B}',bd,np.interp(e,[0,.2,.45,.65,.80,.90,1],[.010,.020,.0285,.0265,.0165,.0160,.0150]),ns=18); [K.pipa(f'{q}__perunggu',bd[i]+.0172*(np.cos(a)[:,None]*np.array([1.,0,0])+np.sin(a)[:,None]*u_(np.cross([1.,0,0],bd[i+1]-bd[i-1]))),.0016,True,ns=5) for i in(13,14) for a in[np.linspace(0,2*np.pi,21)[:-1]]]
kp=np.array([0,yk+.050,cz+.106]); K.bola(f'{q}__{B}',kp,.0185,(.95,.95,1.15),3); K.pipa(f'{q}__besi_gelap',np.array([kp+[0,.002,.016],kp+[0,.001,.030],kp+[0,-.008,.039],kp+[0,-.018,.038]]),np.array([.0085,.0068,.0042,.0006]),ns=10)
for sg in(1,-1):
    K.bola(f'{q}__mata_putih',kp+[sg*.0150,.005,.006],.0064,(.5,.8,1.25),2); K.bola(f'{q}__koral',kp+[sg*.0182,.005,.006],.0030,(.6,1,1),1)
    K.pipa(f'{q}__{B}',np.array([[sg*.012,yk-.014,cz+.004],[sg*.016,yk-.040,cz+.016],[sg*.015,yk-.066,cz-.004],[sg*.015,yt+.018,cz+.004]]),np.array([.0140,.0115,.0052,.0044]),ns=10)
    for dz,dy in((.016,-.004),(.014,.006),(-.014,-.004)): K.pipa(f'{q}__{B}',np.array([[sg*.015,yt+.018,cz+.004],[sg*.015+.004*np.sign(dy),yt+.0135,cz+dz*.9],[sg*.015+.005*np.sign(dy),yt-.002,cz+dz*1.05]]),np.array([.0040,.0036,.0012]),ns=7)
    a=np.linspace(0,1,29); w_=np.linspace(0,1,9); dn=W(25)
    def sy(a,w,o=0.,sg=sg): a,w,o=KET(a,w,o); x=.018+a*.200; lb_=np.interp(a,[0,.15,.6,.9,1],[.066,.074,.066,.052,.030]); z=cz+.040-.030*a**2-w*lb_; return np.stack([sg*x*np.cos(dn)*1.,yk+.012-x*np.sin(dn)*1.+.010*np.sin(a*np.pi)+o+.0014*np.abs(np.sin(w*np.pi*4+a*2))*ss((a-.25)/.1)+.0016*np.abs(np.sin(a*26+np.abs(w-.5)*4))*ss((.33-a)/.05),z],-1)
    for o_,s_ in((.0012,1),(0,-1)): S=sy(a[:,None],w_[None],o_); m=kisi(S); ok=(m[1][:,1].sum()*s_)>0; K.tambah(f'{q}__{B}',(m[0],m[1] if ok else -m[1],m[2] if ok else m[2][:,::-1]))
    K.pipa(f'{q}__{B}',np.concatenate([sy(a,0*a,.0006),sy(0*w_+1,w_,.0006)[1:],sy(a[::-1],0*a+1,.0006)[1:]]),.0017,ns=6); K.pipa(f'{q}__perunggu',np.array([[sg*.021,yk+.006,cz+.040],[sg*.021,yk+.004,cz-.034]]),.0034,ns=8)
for r_ in range(5):      # bulu punggung bertumpuk
    for k in range(5): a=(k-2+.5*(r_%2))*.42; z0=cz+.040-.026*r_; i=int(np.argmin(np.abs(bd[:,2]-z0))); R0=np.interp(i/17,[0,.2,.45,.65,.80],[.010,.020,.0285,.0265,.0165]); p=bd[i]+R0*np.array([np.sin(a),np.cos(a),0]); K.bola(f'{q}__{B}',p,.0080,(.8,.35,1.5),1)
for l in range(2):
    for k in range(5): x=(k-2)*.0085; K.pipa(f'{q}__{B}',np.array([[x*.7,yk-.012-.004*l,cz-.090],[x*1.2,yk-.026-.004*l,cz-.140+.02*l],[x*1.5,yk-.040-.004*l,cz-.190+.03*l]]),np.array([.0050,.0066,.0040]),ns=6)
T=Kaku(); b=hasta(T,L=2.30,mata=.30,bentuk=((0,.14,.24,.44,.78,1),(.0092,.0095,.0230,.0285,.0150,.0006)))
S=Kaku(); SP=scutum(.55,1.15,0.,'lonjong',p=2.3); qp=perisai_siap(S,SP,muka='muka',dalam='papan'); spina(S,SP,'rusuk_kayu',pelat='umbo_besi',pw=.110,ph=.045,w1=.032,h1=.050)
Z.selesai(['celana','sepatu','tunik','betis','rantai','sabuk','helm','pedang','tombak','perisai'],'pedang',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0125,titik=(-.40,-.52,.215),lantai=b),perisai=qp)
