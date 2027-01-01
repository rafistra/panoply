# Husar Hongaria sekitar 1550 menurut helm KHM B 202, perisai sayap WA 494, dan lukisan Pertempuran Orsha
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/eastern/kit.py').read(),'eastern/kit.py','exec'))
Z=Zirah('hungaria'); K=Z.K
Z.bahan('rantai','besi','besi_gelap','besi_tempa','baja','perak','linen','linen_putih','kulit_sabuk','tali_kulit','sol','gagang','kulit','kayu_tombak','papan','tali_pegangan','tepi_sepatu',kulit_bot='kulit #8a3a26',hose='wol_halus #8c2a2a',kaftan='wol_halus #2f5a44',tali_kaftan='pita #c79d48',emas_sepuh='emas #cf9f45',kulit_sarung='kulit #231b1a',tepi_perisai='emas #b98d3e',kain_panji='linen_putih #e6dec9',salib='sutra #a8292a',muka=dict(jenis='ubin',peta='shield.jpg',kasar=.6))
import os; AS=os.path.join(os.getcwd(),'assets/site/armours',Z.id)+'/'; os.makedirs(AS,exist_ok=True)

im=kanvas(512,1024,'#8c2422'); n=5
for i,c in enumerate(('#8c2422','#274a36','#c9a040','#8c2422','#274a36')): poli(im,[(i/n-.25,0),((i+1)/n-.25,0),((i+1)/n+.25,1),(i/n+.25,1)],c)
poli(im,[(1.0-.25,0),(1.5,0),(1.5,1),(1.25,1)],'#c9a040'); poli(im,[(-.5,0),(-.25,0),(.25,1),(-.5,1)],'#c9a040'); [garis(im,[(i/n-.25,0),(i/n+.25,1)],'#e0c98a',3) for i in range(0,7)]; simpan_cat(im,AS+'shield.jpg',aus=.45)
Z.celana('celana','hose',bawah=-1.42,prof=((-.72,.003),(-.95,.003),(-1.10,.0025),(-1.20,.0015),(-1.42,.0010)),lipat=.0012)
Z.sepatu('bot','kulit_bot',tinggi=.270,tepi='tepi_sepatu',longgar=.002)
Z.baju('kaftan','kaftan',hem=-.985,lengan=ALL-.010,tebal=.0062,longgar=.002,lengan_prof=[(0,.003),(.25,.004),(.42,.003),(ALL,.001)],kibar=.038,lipat=.030,nl=16,leher=-.104,ikat=-.590)
Z.baju('rantai','rantai',hem=-.845,lengan=.285,tebal=.0050,longgar=.002,lengan_prof=[(0,.004),(.22,.006),(.285,.010)],kibar=.024,lipat=.008,leher=-.118,ikat=-.590,n=24000)
Z.sabuk('sabuk','kulit_sabuk',y=-.594,w=.0120,logam='emas_sepuh',keping=10,ujung=.16)
H=Helm(Z,AX=.1030,AF=.1215,AB=.1225,Yb=.030,Yt=.222,profil=[(0,1),(.15,.965),(.34,.86),(.54,.685),(.74,.45),(.90,.21),(1,.045)]); E='emas_sepuh'
H.kubah('besi',gulung=0); [K.pipa('kabuto_kubah__besi',H(a,np.linspace(.13,.95,14),.0010),.0019,ns=6) for a in np.arange(12)*np.pi/6]; [K.pipa('kabuto_kubah__'+E,H(a+np.pi/12+.10*np.sin(np.linspace(0,9,20))*(1-np.linspace(0,1,20)*.4),np.linspace(.18,.80,20),.0008),.0010,ns=4) for a in np.arange(12)*np.pi/6]
H.pita_datar('besi',0,.115,teb=.0011,nm='dahi',paku_=E,jarak=.026,tepi=E); H.puncak(E,((0,.012),(.004,.010),(.010,.0055),(.018,.0085),(.026,.0070),(.036,.0006)))
H.pinggiran('besi',lebar=lambda t:.050*np.clip(np.cos(t*90/72),0,1)**.55+.001,turun=lambda t,v:.28*v,t0=-70,t1=70,gulung=.0022,jns_gulung=E,nm='pet')
yb=H.Yb; pz=H(0.,.02)[2]+.034; q=H.tahap('hidung',14,[0,.06,.10]); y=np.linspace(.066,-.052,15); K.isi(f'{q}__besi',[Sj.pita(np.stack([0*y,y,np.interp(y,[-.052,.0,.03,.066],[pz+.002,pz+.003,pz+.003,pz-.006])],1),np.repeat([[1.,0,0]],15,0),.0026,np.interp(y,[-.052,-.035,-.02,.066],[.0110,.0115,.0062,.0058]))]); K.bola(f'{q}__{E}',[0,.052,pz-.0005],.0052,(1,1,.9),2)
H.pipi('besi',panjang=.118,engsel='kulit',paku_=E,tepi=E); H.tengkuk('besi',n=4,w=64,h=.0250,luar_=.046,paku_=E)
LB=.79; lb=[(0,.0165),(.4,.0162),(.72,.0160),(.80,.0185),(.94,.0115),(1,.0005)]
KP=Kaku(); g=sarung_pedang(KP,LB,lb,RC=1.55,logam='perak',gelang=(.08,.34),nm='sabel',gelang_h=.012); palang_pedang(KP,'sabel__perak',.012,L=.072,h=.0050,t=.0070); gagang_pedang(KP,'sabel__gagang',w=.0125,t=.0090); bonggol(KP,'sabel__perak',-.044,'kacang',r=.0140,t=.0080); Z.gantung(KP,g,sisi=1,logam='emas_sepuh')
T=Kaku(); tombak_lengkap(T,-1.10,1.10,.18,.0115,'tombak',bentuk=((0,.14,.24,.42,.80,1),(.0078,.0084,.0120,.0140,.0090,.0006)),besi='besi'); panji(T,'tombak',.84,1.04,.30,ekor=2)
for o_ in(-1,1): x=np.linspace(0,1,9); [T.isi('tombak__salib',[Sj.pita(p_,np.repeat([n_],len(p_),0),.0006,.0075)]) for p_,n_ in((np.stack([-(.0120+.155*x),.945-.05*.30*(x*.5)**1.5,.016*np.sin(x*3.5)*x*.5+.010*np.sin(x*6.5+1)*x*.5+o_*.0014],1),[0,1.,0]),(np.stack([0*x-.088,.862+.160*x,.016*np.sin(.27*7)*.27+.010*np.sin(.27*13+1)*.27+0*x+o_*.0030+.0],1),[1.,0,0]))]
S=Kaku(); WP=.50
def SP(u,v): u,v=np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float)); k=np.clip((u+1)/2,0,1); at=.245+.345*k**1.55; bw=-.400; c=(v+1)/2; return np.stack([u*WP/2+.018*c*k,bw+(at-bw)*c,-.085*u**2-.030*np.clip(c-.45,0,1)**2*k],-1)
perisai_papan(S,SP,TK=.010,nu=41,nv=57,rt=.0050); dl,B_=dalam_dari(SP); bl=B_(.010)
Z.ikut={}
Z.selesai(['celana','bot','kaftan','rantai','sabuk','helm','sabel','tombak','perisai'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0115,titik=(-.41,-.52,.215),lantai=-1.112),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=[0,0,-.050],r=.0098))
