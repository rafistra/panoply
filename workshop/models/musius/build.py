# Aquilifer Cn. Musius menurut batu nisannya di Mainz: elang legiun, jalinan medali, zirah kulit berumbai, perisai lonjong
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/roman/kit.py').read(),'roman/kit.py','exec'))
Z=Zirah('musius'); K=Z.K
Z.bahan('besi','besi_tempa','besi_gelap','besi_terang','perunggu','perunggu_terang','linen','linen_cawat','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','kayu_gagang','kayu','kayu_perisai','tali_pegangan','tepi_perisai','kulit','tepi_sepatu','kuningan','tulang_gagang','gelap','perak','emas_sepuh','rambut_kepala',wol_tunik='wol_halus #a24a36',kulit_zirah='kulit #83502f',lidah='kulit #cdbd96',rumbai='linen #c9b98e',tali_gelap='kulit #4a3022',muka=dict(jenis='ubin',peta='shield.jpg',kasar=.55))
Z.cawat('cawat','linen_cawat',sabuk=None,turun=-.80)
Z.caligae(naik=.095,silang=6)
Z.tunika(hem=-1.055,lengan=.16)
Z.pteruges('zirah','lidah',y0=-.650,panjang=.170,n=22,lapis=1,kembang=.020)
Z.pteruges('zirah','rumbai',y0=-.800,panjang=.110,n=46,lapis=2,kembang=.010,rumbai='rumbai') if False else Z.helaian('zirah','rumbai',-.795,.120,n=200,r=.0046,ruang=.006,lapis=2,acak=.08,seed=5)
otot_perunggu(Z,'zirah','kulit_zirah',y0=-.640,ptera=None,bahu=False,turun=.0,y_leher=-.232,k=0.)
for s0 in(.105,.055): Z.pteruges_bahu('zirah','lidah',s0=s0,s1=s0+.065,n=12,sudut=150,kembang=.006)
Z.gelang_lengan('zirah','kulit_zirah',-.045,.085,7,sudut=150,teb=.0030,naik=.0075,tumpang=1.20,cembung=.0045,kembang=.004)
Z._lidah_bahu('zirah','kulit_zirah',x=.092,lebar=.031,y0=-.275,a0=24,a1=150,teb=.0030,kaku=.6)
Z.tambah_medan(('zirah__',))
F=Z.muka_badan(1)
def rapat(x,y,o=.0014): Q=F(x,y,o); Q[:,2]=np.maximum(N.gaussian_filter1d(Q[:,2],2.5,mode='nearest'),Q[:,2]-.0008); return Q
tl=lambda Q,w=.0095:K.isi('medali__tali_gelap',[Sj.pita(Q,u_(np.cross(np.gradient(Q,axis=0),[0,0,1.])),.0028,w)])
y0s=(-.345,-.425,-.505); R0=.0385
for sg in(1,-1): y=np.linspace(-.238,-.560,30); tl(rapat(0*y+sg*.128*np.interp(y,[-.56,-.34,-.24],[.96,1.,.80]),y))
for y in(-.298,-.385,-.465,-.552): x=np.linspace(-.126,.126,34); tl(rapat(x,0*x+y))
def cakram(x,y,R):
    q=np.array([F(np.array([x+R*.8*np.sin(a)]),np.array([y+R*.8*np.cos(a)]),0.)[0] for a in np.linspace(0,2*np.pi,13)[:-1]]); c=q.mean(0); n=np.linalg.svd(q-c)[2][2]; n*=np.sign(n[2]); c=c+n*(max(float(((q-c)@n).max()),float((F(np.array([x]),np.array([y]),0.)[0]-c)@n))+.0035); ux=u_(np.cross([0,1.,0],n)); bubut(K,'medali__perak',[-.003,-.0028,.0012,.0034,.0036,.0020,.0018,.0034,.0034,.0018,.0016,.0050,.0066],np.array([.0003,.98,1.,.95,.88,.82,.60,.55,.47,.42,.24,.18,.0005])*[1]+0. if False else np.array([.0003/R,.98,1.,.95,.88,.82,.60,.55,.47,.42,.24,.18,.0005/R])*R,40,R=np.stack([ux,n,np.cross(ux,n)],1),T=c)
[cakram(x*.0800,y,R0) for y in y0s for x in(-1,0,1)]
for sg in(1,-1): a=np.linspace(W(-163),W(163),41); Q=F(sg*.066+.046*np.sin(a),-.238+.046*np.cos(a),.0100); Q[:,2]=np.maximum(Q[:,2],N.gaussian_filter1d(Q[:,2],4,mode='nearest')); K.pipa('medali__emas_sepuh',Q,.0092,ns=12); [K.bola('medali__emas_sepuh',Q[i],.0118,(1,1,1),2) for i in(0,-1)]
Z.gelang_lengan('medali','perak',ALL-.058,ALL-.028,1,sudut=179.5,teb=.0022,naik=.0026,tumpang=1.,cembung=.0012,kembang=0.,nu=45,nv=5); Z.satu_sisi(('medali__perak',),-1) if 'medali__perak' in Z.J else None
Z.cingulum('sabuk','kulit_sabuk','kuningan',y=-.625,w=.0270,n=14,tali=4,panjang=.29,bandul='daun')
KP=Kaku(); g=gladius(KP,'mainz',sarung='kulit_sarung',logam='kuningan',LB=.48); Z.gantung(KP,g,sisi=-1,pit=(70,78),yaw=(4,12),zz=(-.01,.03,.06),tali='kulit_sabuk')
Z.rambut(janggut=False,nm='rambut',tebal=.0065)
T=Kaku(); b=tiang(T,'panji',bawah=-1.10,atas=.36,r=.0155,palang=0); bubut(T,'panji__perunggu_terang',[.060,.062,.075,.090,.345,.360,.368,.372],[.016,.026,.026,.0215,.0215,.0250,.0250,.010],24); bubut(T,'panji__emas_sepuh',[.066,.070,.078,.082],[.024,.030,.030,.024],24); elang(T,'panji',y=.385,sk=.98)
T.pipa('panji__besi',np.array([[0,.030,0],[.030,.034,0],[.062,.020,0],[.080,-.012,0],[.082,-.040,0]]),np.array([.0090,.0095,.0080,.0055,.0010]),ns=10)
c=Cat(.45,.76,'#7e2a22',px=800); w_='#d8b04a'; c.bingkai(.012,.012,w_,lambda v:np.clip(1-np.abs(v)**2.1,0,1)**(1/2.1))
for sg in(1,-1):
    for dx in(-.035,0,.035): e=np.linspace(0,1,15); c.garis([(dx*(1+1.6*x)+.014*np.sin(x*11+dx*60),sg*(.085+.23*x*(1-.25*abs(dx)/.035))) for x in e],w_,.011); c.poli([(dx*2.6-.016,sg*(.085+.225*(1-.25*abs(dx)/.035))),(dx*2.6+.016,sg*(.085+.225*(1-.25*abs(dx)/.035))),(dx*2.8,sg*(.125+.225*(1-.25*abs(dx)/.035)))],w_)
c.simpan(AS(Z)+'shield.jpg')
S=Kaku(); SP=scutum(.45,.76,.05,'lonjong',p=2.1); qp=perisai_siap(S,SP,muka='muka',dalam='kayu_perisai'); umbo(S,SP,'besi_tempa',r=.050,h=.050,kotak=(.085,.055))
Z.ikut=dict(rambut='tunik')
Z.selesai(['cawat','sepatu','tunik','zirah','medali','sabuk','pedang','panji','perisai'],'pedang',kanan=dict(K=T,grup='panji',nama='panji',r=.0155,titik=(-.40,-.54,.215),lantai=b,mata=(1.,0,0)),perisai=qp)
