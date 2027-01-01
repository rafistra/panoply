# Bangsawan Makam Lubang Mykenai sekitar 1550 SM menurut belati perburuan singa: helm gading babi hutan, perisai angka delapan
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/greek/kit.py').read(),'greek/kit.py','exec'))
Z=Zirah('mykenai'); K=Z.K
AS='assets/site/armours/mykenai/'; r0=np.random.default_rng(3)
im=kanvas(640,1024,'#ddd0b4')      # kulit sapi berbercak, tepi berpita
for i in range(34):
    x,y=r0.uniform(.06,.94),r0.uniform(.05,.95); R_=r0.uniform(.022,.048); q=np.linspace(0,2*np.pi,18)[:-1]; f=1+.28*np.sin(3*q+i)+.16*np.sin(5*q+2*i); poli(im,[(x+R_*a*np.cos(b),y+R_*.62*a*np.sin(b)) for a,b in zip(f,q)],'#6a3a24')
simpan_cat(im,AS+'shield.jpg',aus=.5)
Z.bahan('besi','perunggu','perunggu_terang','emas','perak','linen','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','gading','tepi_sepatu','bulu_kuda','papan','tali_pegangan','rambut_kepala',gading_babi='polos #e2d4b0',kulit_topi='kulit #5b3d27',wol_putih='wol_halus #e3d9c3',merah='pita #7d2b27',hitam='pita #2c2624',kulit_betis='kulit #8a6142',sarung_merah='kulit #6d2f22',emas_sepuh='logam_kilap #d0a545',niello='logam_kusam #2d2c33',tepi_kuning='kulit #c7a050',muka=dict(jenis='ubin',peta='shield.jpg'))
Z.sandal(naik=.034)
Z.celana('celana','wol_putih',bawah=-.935,prof=((-.60,.002),(-.72,.003),(-.95,.004),(-1.10,.004)),lipat=.0012)
Z.baju('tunik','linen',hem=-.655,leher=-.135,lengan=.10,longgar=.002,kibar=.006,lipat=.004,ikat=-.60,cekik=.006)
rok_=Z.keliling_badan(-.76,-.64,.0008)
for y0,y1,b_ in((-.690,-.684,'merah'),(-.716,-.710,'merah')): Z.pita_badan('celana',b_,y0,y1,off=.0010,teb=.0012)
t=np.linspace(-np.pi,np.pi,145); K.pipa('celana__hitam',rok_(t[:-1],-.700+.0062*np.where(np.arange(144)%4<2,1,-1)*1.,.0016),.0016,True,ns=4)
def pita_kaki(K2):
    T,L=Z.tungkai(-.820,-.925,.0012); a=np.linspace(-np.pi,np.pi,61)
    for x,b_,w in((.070,'merah',.004),(.096,'merah',.004)): p=T(a,0*a+x); K2.isi(f'celana__{b_}',[Sj.pita(p,np.repeat([[0,1.,0]],61,0),.0020,w)])
    K2.pipa('celana__hitam',T(a[:-1],.083+.0050*np.where(np.arange(60)%4<2,1,-1))+u_(T.luar(T(a[:-1],0*a[:-1]+.083)))*.0010,.0014,True,ns=4)
Z.tiap_kaki(pita_kaki)
Z.sabuk('sabuk','kulit_sabuk',y=-.625,w=.0200,ujung=0)
pembalut(Z,'betis','kulit_betis',-1.110,-1.480,tali='tali_kulit',putaran_=7,gelang=((.045,'tali_kulit',.0050),(.965,'tali_kulit',.0040)))
def jepit(K2):
    T,L=Z.tungkai(-1.110,-1.480,.0080); p=T(np.array([W(62)]),np.array([.017]))[0]; n_=u_(T.luar(p[None])[0]); K2.pipa('betis__emas',np.array([p+[0,-.030,0]+n_*.001,p+n_*.003,p+[0,.014,0]+n_*.002]),.0026,ns=7); K2.bola('betis__emas',p+[0,.012,0]+n_*.003,.0085,(1,1,.45),2); K2.bola('betis__emas',p+[0,-.026,0]+n_*.002,.0055,(1,1,.5),1)
Z.tiap_kaki(jepit)
H=helm_babi(Z); ekor_puncak(H,'bulu_kuda',L=.30); K.bola(H.tahap('puncak',10,[0,.16,0])+'__gading_babi',H.pusat(.004),.0125,(1,.9,1),2)
LB=.84; KP=Kaku(); g=pedang_perunggu(KP,LB,[(0,.0250),(.10,.0205),(.5,.0165),(.9,.0110),(1,.0030)],sarung='sarung_merah',logam='emas_sepuh',gagang='gading',GP=.050,bahu=.032,r=.0200,ujung=.040)
for i in range(18):
    y=.075+i*.041; 
    for z in(1,-1): paku(KP,'pedang__emas_sepuh',np.array([[0,y,z*.0092]]),[[0,0,float(z)]],.0135,.0022); paku(KP,'pedang__emas',np.array([[0,y,z*.0112]]),[[0,0,float(z)]],.0045,.0016)
Z.telamon(KP,g,bahan='emas_sepuh',w=.0190,nm_tali='selempang',hias=roset_tali(K,'selempang','emas',r=.0135,jarak=.043))
KB=Kaku(); lb=[(0,.0240),(.35,.0190),(.75,.0110),(1,.0010)]; balok(KB,'belati__perunggu_terang',np.linspace(.0,.226,24),np.interp(np.linspace(0,1,24),*zip(*lb)),np.interp(np.linspace(0,1,24),[0,.9,1],[.0026,.0020,.0006]),2.,nn=12); y=np.linspace(.018,.200,20); balok(KB,'belati__niello',y,np.interp(y/.226,[0,1],[.0085,.0022]),.0034+0*y,2.6,nn=10)
for i in range(6): y=.040+.024*i; [KB.bola('belati__emas',[0,y,z*.0036],.0042*(1-.07*i),(.85,1.7,.25),1) for z in(1,-1)]; [KB.pipa('belati__emas',np.array([[-.0045*(1-.1*i),y+.008,z*.0036],[.0045*(1-.1*i),y-.004,z*.0036]]),.0007,ns=4) for z in(1,-1)]
gagang_pedang(KB,'belati__emas_sepuh',GP=.045,lilit=0); palang_pedang(KB,'belati__emas_sepuh',.004,L=.025,h=.0070,t=.0070,turun=.006); bonggol(KB,'belati__emas_sepuh',-.045,'bola',r=.0130); paku(KB,'belati__emas',np.array([[x,.006,z*.0080] for x in(-.016,-.006,.006,.016) for z in(1,-1)]),[[0,0,z*1.] for x in range(4) for z in(1,-1)],.0040,.0026)
Rb=np.array([[np.cos(W(58)),-np.sin(W(58)),0],[np.sin(W(58)),np.cos(W(58)),0],[0,0,1.]]); Fv=Z.muka_badan(1); q=KB.hasil()
pts=[(-.048+np.cos(W(58)+np.pi/2)*0,-.622)]; ax=np.array([np.sin(W(62)),-np.cos(W(62)),0.]); sm=np.array([np.cos(W(62)),np.sin(W(62)),0.]); c0=np.array([-.105,-.598]); P2=c0+np.outer(np.linspace(-.05,.22,14),ax[:2]); zz=Fv(P2[:,0],P2[:,1],0.)[:,2]; cz=np.polyfit(np.linspace(-.05,.22,14),zz,1); mz=(zz-np.polyval(cz,np.linspace(-.05,.22,14))).max(); nz=u_(np.array([ax[0],ax[1],cz[0]])); N3=u_(np.cross(sm,nz)); N3=N3*np.sign(N3[2]); M3=np.stack([np.cross(nz,N3),nz,N3],1)
for n_,m in q.items(): Z.K.tambah(n_,(np.asarray(m[0])@M3.T+[c0[0],c0[1],cz[1]+mz+.0095],np.asarray(m[1])@M3.T)+tuple(m[2:]))
T=Kaku(); tombak_lengkap(T,-1.10,1.30,.30,.0125,'tombak',besi='perunggu_terang',kayu='kayu_tombak')
S=Kaku(); SP=delapan(.70,1.15,bulge=.15); dl,bl,HZ=perisai_bentuk(S,SP,tepi='tepi_kuning',rt=.0085,TK=.009); tali_perisai(S,SP,.70,1.15)
q=np.linspace(-1,1,31); S.pipa('perisai__tepi_kuning',SP(0*q,q*.93)+[0,0,.0016],np.interp(np.abs(q),[0,.5,1],[.010,.006,.003]),ns=7)
Z.selesai(['sepatu','tunik','celana','sabuk','betis','helm','selempang','pedang','belati','tombak','perisai'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0125,titik=(-.40,-.52,.235),lantai=-1.10),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=HZ,r=.0098,bawah=-.58))
