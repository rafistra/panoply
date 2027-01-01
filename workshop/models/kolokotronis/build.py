# Theodoros Kolokotronis sekitar 1828 dari perlengkapan asli di Museum Sejarah Nasional Athena dan lukisan Peytier
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/greek/kit.py').read(),'greek/kit.py','exec'))
Z=Zirah('kolokotronis'); K=Z.K
Z.bahan('besi','besi_gelap','besi_tempa','kuningan','linen','linen_putih','kulit_sabuk','tali_kulit','sol','tepi_sepatu','kulit','gading','bulu_kuda',biru_tua='wol_halus #262b40',biru_muda='polos #7f9ec0',pita_biru='pita #7f9ec0',bot_='kulit #43291c',rompi_='wol_halus #33261f',sulam='polos #8a6a44',lapis_merah='linen #8a2f2a',perak_gelap='logam_kusam #7f7b74',emas_tua='emas #b58c41',emas_ukir='emas #bd9346',sash='wol_halus #7d8a9c',kulit_tokas='kulit #4a3020',beludru_='beludru #7c2024',kuning_='logam_kilap #c2983f',bulu_abu='polos #8b8d77',bulu_abu2='polos #6f715f',ekor_='polos #3a2f28',pet='kulit_hitam' if False else 'kulit #1e1b1a',putih_logam='logam #cfd0cf',sarung_logam='logam_kilap #b39253')
Z.baju('kemeja','linen_putih',n=14500,hem=-.860,lengan=ALL-.012,longgar=.004,lengan_prof=[(0,.008),(.15,.022),(.35,.030),(ALL-.05,.026),(ALL-.012,.006)],kibar=.020,lipat=.010,leher=-.118,ikat=-.600,kerut=.002)
Z.sepatu('bot','bot_',tinggi=.300,tepi='tepi_sepatu',longgar=.003,lancip=.016,tumit=.016)
rok_lipit(Z,'rok','biru_tua',y0=-.585,y1=-1.170,n=40,kembang=.155,garis_='biru_muda',hem='biru_muda')
Z.baju('rompi','rompi_',n=14500,hem=-.625,lengan=.030,tebal=.0040,longgar=.003,kibar=.006,lipat=.002,leher=-.150,leher_lebar=.03,ikat=-.590,cekik=.002,kerut=0,tepi='lapis_merah',tepi_w=.006,tepi_di=('leher',))
Fb=Z.muka_badan(-1)
for sg in(1,-1):      # sulaman tali di punggung dan sisi
    for k in range(5): y=np.linspace(-.215,-.585,30); x=sg*(.022+.022*k+.018*np.sin((y+.215)/.37*np.pi)); K.pipa('rompi__sulam',Fb(x,y,.0008),.0013,ns=4)
    e=np.linspace(0,1,30); K.pipa('rompi__sulam',Fb(sg*(.060+.030*(1-e)*np.cos(e*12)),-.290+.030*(1-e)*np.sin(e*12),.0016),.0015,ns=4)
Fv=Z.muka_badan(1)      # tokas: alas kulit, satu baris atas dan empat baris pelat lonjong timbul
u=np.linspace(-1,1,31); v=np.linspace(0,1,31); wd=lambda v:.118+.010*np.sin(np.pi*v); AL=lambda a,b,o=.0:(lambda a,b:Fv(a*wd(b),-.215-.345*b-.020*(1-a**2)*np.clip(1-b*6,0,1),.0030+o))(*np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float))); K.lembar('zirah__kulit_tokas',AL,u,v,0.,.0024,lambda Q:0*Q+[0,0,1.]); bd=np.concatenate([AL(u,0*u),AL(0*v+1,v),AL(u[::-1],0*u+1),AL(0*v-1,1-v)]); K.pipa('zirah__perak_gelap',bd+[0,0,.0016],.0026,True,ns=6)
im=kanvas_abu(256,256); o=lukis(im); o.bulat((0,0),.98,90); o.bulat((0,0),.84,150); [o.garis([(.0,.0),(.66*np.cos(a),.66*np.sin(a))],.10,215) for a in np.arange(8)*np.pi/4]; [o.bulat((.62*np.cos(a),.62*np.sin(a)),.11,235) for a in np.arange(8)*np.pi/4+.39]; o.bulat((0,0),.24,250); [o.bulat((.91*np.cos(a),.91*np.sin(a)),.045,220) for a in np.linspace(0,2*np.pi,28)[:-1]]; ht=peta_tinggi(im)
Fa=lambda a,y,o:Fv(a,y,np.asarray(o)+.0054)
for j in range(5):
    yb=(-.262,-.335,-.402,-.469,-.534)[j]; hh=(.082,.060,.060,.060,.058)[j]
    for i in range(4): x=(-1.5+i)*.056; yb_=yb+(.010*abs(-1.5+i)-.006 if j==0 else 0); G=lambda a,y,o:Fa(a,y,o); relief_di(K,'zirah__perak_gelap' if (i+j)%2 else 'zirah__emas_tua',G,ht,x,yb_,.055,hh,.0060,n=16,ny=17,dasar=.0004,potong=.05); q=np.linspace(0,2*np.pi,25)[:-1]; K.pipa('zirah__perak_gelap',Fa(x+.0272*np.cos(q),yb_+hh*.495*np.sin(q),.0010),.0015,True,ns=4)
roset(K,'zirah__emas_tua',Fa,0.,-.236,R=.021,n=12,o=.0060)
for sg in(1,-1): Z.tali_miring('zirah','kulit_tokas',[sg*.085,-.180,-.015],[sg*.086,-.240,Z.CZ+.10],w=.0090,teb=.0024,off=.0010,arah=1,kendur=.002) if False else K.isi('zirah__kulit_tokas',[Sj.pita(Fv(0*np.arange(9)+sg*.088,np.linspace(-.222,-.176,9),.0030),np.repeat([[1.,0,0]],9,0),.0024,.0085)])
Z.tambah_medan(('zirah__',))
Z.baju('jaket','biru_tua',n=14500,hem=-.585,lengan=.060,tebal=.0060,longgar=.004,lengan_prof=[(0,.004),(.06,.010)],kibar=.006,lipat=.002,leher=-.128,leher_lebar=.02,ikat=None,kerut=.001); Z.belah_depan('jaket',.128)
Fv2=Z.muka_badan(1); CZ=Z.CZ
for sg in(1,-1):
    y=np.linspace(-.182,-.578,34); V=np.asarray(Z.J['jaket__biru_tua'][0]); tp=V[(np.abs(V[:,0]-sg*.128)<.004)&(V[:,2]>CZ)]; yy=[];zz=[]
    for y0 in y: q=tp[np.abs(tp[:,1]-y0)<.010]; len(q) and (yy.append(y0),zz.append(q[:,2].max()))
    zf=np.interp(-y,-np.array(yy),zz); zf=N.gaussian_filter1d(zf,1.5,mode='nearest'); K.isi('jaket__pita_biru',[Sj.pita(np.stack([0*y+sg*.1315,y,zf+.0006],1),np.repeat([[1.,0,-.25*sg*sg]],34,0),.0030,.0070)])
    for y0 in np.linspace(-.205,-.560,13): K.bola('jaket__biru_muda',[sg*.1445,y0,float(np.interp(-y0,-y,zf))-.0015],.0048,(1,1,.8),1)
    e=np.linspace(0,1,24); K2=Kaku(); pj=np.stack([sg*(.185+.030*np.sin(e*1.8)),-.225-.500*e,-.098-.030*np.sin(e*np.pi*.8)],1); ww=.050-.012*e      # lengan jaket yang tergantung di belakang lengan
    for s_ in(1,-1): pass
    a=np.linspace(0,2*np.pi,25); S_=pj[:,None]+np.stack([np.cos(a)[None]*ww[:,None],0*a[None]+0*ww[:,None],np.sin(a)[None]*(.0130+.004*np.sin(e*9))[:,None]],-1); m=kisi(S_); c=pj.repeat(25,0); ok=((m[1]*(S_.reshape(-1,3)-c)).sum()>0); K.tambah('jaket__biru_tua',(m[0],m[1] if ok else -m[1],m[2] if ok else m[2][:,::-1])); [K.pipa('jaket__biru_muda',S_[i,:-1],.0024,True,ns=5) for i in(-1,-3)]; [K.tambah('jaket__biru_tua',(np.vstack([S_[i,:-1],pj[i]]),np.tile([0,float(dy),0],(25,1)),np.array([[j,(j+1)%24,24] if dy*(1)>0 else [(j+1)%24,j,24] for j in range(24)]))) for i,dy in((0,1),(-1,-1))]
Z.bilah_bahu('bahu','emas_tua',-.085,.040,6,sudut=62,nu=25)
for sg in(1,):      # kepala singa di ujung bahu dan rantai kecil
    L_=np.minimum(Z.L,.2); n_=u_(np.array([.72,.52,.20])); rr=float(radius(L_,Z.lo,Z.h,(SH+AF1*.030)[None],n_[None],.16)[0]); c=SH+AF1*.030+n_*(rr+.008); K2=Kaku(); f_=u_(np.array([.85,-.35,.25])); K2.bola('bahu__emas_tua',c,.0240,(1,.95,1),2); K2.bola('bahu__emas_tua',c+f_*.019+[0,-.003,0],.0125,(1,.8,1),2); [K2.bola('bahu__emas_tua',c+f_*.010+np.array([-.004,.014,z]),.0065,(1,1,.7),1) for z in(.014,-.014)]; [K2.bola('bahu__besi_gelap',c+f_*.0190+np.array([0,.0075,z]),.0026,(1,1,1),1) for z in(.0080,-.0080)]; r0=np.random.default_rng(1)
    for i in range(22): a=i*2*np.pi/22; b1=u_(np.cross(f_,[0,1.,0])); b2=np.cross(b1,f_); d=b1*np.cos(a)+b2*np.sin(a); K2.pipa('bahu__emas_tua',np.array([c+d*.018+f_*.006,c+d*.030+f_*.001,c+d*.036-f_*.008]),np.array([.0050,.0042,.0012]),ns=5)
    for i in range(7): p=c+np.array([.006,-.020,-.027+.009*i]); K2.pipa('bahu__emas_tua',p+np.stack([0*np.linspace(0,1,9)+.006*np.linspace(0,1,9),-.050*np.linspace(0,1,9),.0015*np.sin(np.linspace(0,1,9)*20)],1),.0019,ns=4)
    Z.tempel_tulang(K2,SH+AF1*.02)
Z.sabuk('sabuk','sash',y=-.612,w=.0620,lilit=4,ujung=0) ; Z.sabuk('sabuk','kulit_sabuk',y=-.620,w=.0240,logam='emas_ukir',ujung=0); Z.sabuk('sabuk','kulit_sabuk',y=-.580,w=.0130,ujung=0)
im=kanvas_abu(320,352); o=lukis(im); o.poli([(-.97,1),(.97,1),(.97,-.62),(.50,-.86),(0,-.98),(-.50,-.86),(-.97,-.62)],60); o.garis([(-.90,.92),(.90,.92),(.90,-.56),(.46,-.78),(0,-.89),(-.46,-.78),(-.90,-.56),(-.90,.92)],.05,200); o.garis([(-.90,.34),(.90,.34)],.05,210); o.bulat((0,-.20),.34,210,.27); o.bulat((0,-.20),.25,70,.19); [o.bulat((sg*.48,.64),.20,210) for sg in(1,-1)]; [o.bulat((sg*.48,.64),.11,110) for sg in(1,-1)]
for sg in(1,-1): [o.garis([(sg*(.50+.14*np.cos(a+k)),-.20+.36*k/2+.14*np.sin(a+k)) for a in np.linspace(0,4,10)],.035,200) for k in(-1,0,1)]; o.garis([(sg*.06,.52),(sg*.12,.66),(sg*.05,.80)],.035,200)
hk=peta_tinggi(im,1.0); Fk=Z.keliling_badan(-.74,-.54,.002,halus=(4.,4.)); wk,hk_=.055,.060
for sg in(1,-1):
    t0=W(138)*sg; r0_=float(Fk.T.r(np.array([t0]),np.array([-.640]))[0]); n_=np.array([np.sin(t0),0,np.cos(t0)]); t_=np.array([np.cos(t0),0,-np.sin(t0)]); c=np.array([0,-.645,Z.CZ])+n_*(r0_+.007); Fo=lambda a,y,o:(lambda a,y,o:c+a[...,None]*t_+np.stack([0*y,y,0*y],-1)+(.040+o-3.2*a**2)[...,None]*n_)(*np.broadcast_arrays(np.asarray(a,float),np.asarray(y,float),np.asarray(o,float)))
    G=[(-wk,-.040),(-wk,hk_),(wk,hk_),(wk,-.040),(.030,-.053),(0,-.060),(-.030,-.053)]; lembar_garis(K,'sabuk__perak_gelap',Fo,G,.0020,lambda Q:0*Q+n_,h=.006); relief_di(K,'sabuk__emas_ukir',Fo,hk,0.,0.,.106,.116,.0034,n=34,ny=37,dasar=.0024,potong=.30)
    bt=np.array(G+[G[0]]); 
    for i in range(7):      # sisi kotak
        p,q=bt[i],bt[i+1]; m_=7; x=np.linspace(0,1,m_); A_=p[0]+(q[0]-p[0])*x; Y=p[1]+(q[1]-p[1])*x; S_=np.stack([Fo(A_,Y,.0006),Fo(A_,Y,.0006)-np.repeat((Fo(A_,Y,0.)-c)@n_,3).reshape(-1,3)*n_],1); m=kisi(S_); cc=c+n_*.02; ok=((m[1]*(S_.reshape(-1,3)-cc)).sum()>0); K.tambah('sabuk__perak_gelap',(m[0],m[1] if ok else -m[1],m[2] if ok else m[2][:,::-1]))
    K.pipa('sabuk__emas_ukir',Fo(np.array([g_[0] for g_ in G]),np.array([g_[1] for g_ in G]),.0016),.0022,True,ns=6)
Z.tambah_medan(('sabuk__',)); Fv3=Z.muka_badan(1)
for sg in(1,-1):      # dua pistol terselip di sabuk depan, gagang ke atas dan ke tengah
    KP=Kaku(); pistol(KP,'pistol',L=.42); dn=u_(np.array([sg*.62,-.78,0.])); side=np.array([-dn[1],dn[0],0.])*-sg; pv=np.array([sg*.048,-.560,0.]); s_=np.linspace(-.04,.20,12); P2=pv[:2]+np.outer(s_,dn[:2]); z_=Fv3(P2[:,0],P2[:,1],0.)[:,2]; cz=np.polyfit(s_,z_,1); up=(z_-np.polyval(cz,s_)).max(); Yd=u_(np.array([dn[0],dn[1],cz[0]])); Nz=u_(np.array([0,0,1.])-Yd*Yd[2]); Xd=np.cross(Yd,Nz); M3=np.stack([Xd,Yd,Nz],1); flip=-1. if (Xd[1]<0) else 1.
    for n_,m in KP.hasil().items():
        V=np.asarray(m[0])*[flip,1,1]; Nn=np.asarray(m[1])*[flip,1,1]; F_=np.asarray(m[2]); F_=F_ if flip>0 else F_[:,::-1]; K.tambah(n_,(V@M3.T+[pv[0],pv[1],cz[1]+up+.0200],Nn@M3.T,F_))
H=Helm(Z,AX=.0990,AF=.1180,AB=.1210,Yb=.045,Yt=.205,pang=2.1,profil=[(0,1),(.20,.995),(.42,.925),(.62,.79),(.80,.57),(.92,.34),(1,.03)]); H.kubah('beludru_',gulung=.0016)
q=H.tahap('pita',20,[0,.05,.03])
for f in(.035,.095): m=40; a=(np.arange(m)+.5*(f>.05))*2*np.pi/m; [keping(K,f'{q}__kuning_',lambda a_,y,o,x=x,f=f:H(x+np.asarray(a_)/.108,f+np.asarray(y)/H.LP,o),0.,0.,[(-.0085,.006),(.0085,.006),(.0085,-.003),(.005,-.008),(0,-.0095),(-.005,-.008),(-.0085,-.003)],o=.0016 if f>.05 else .0026,teb=.0006) for x in a]
H.pita_datar('kuning_',.115,.140,teb=.0014,nm='pita')
K.lembar(f"{H.tahap('pet',40,[0,-.03,.10])}__pet",lambda t,v:(lambda t,v:H(t,.0)*[1,0,1]+np.stack([.050*v*np.cos(t*.9)*np.sin(t),.052-.030*np.clip(v,0,1)**1.3+0*t,.052*v*np.clip(np.cos(t),0,1)**.6],-1))(*np.broadcast_arrays(np.asarray(t,float),np.asarray(v,float))),np.linspace(W(-72),W(72),41),np.linspace(0,1,9),0.,.0022,lambda Q:0*Q+[0,1.,.1]); tt=np.linspace(W(-72),W(72),41); K.pipa(f"{H.tahap('pet',40,[0,-.03,.10])}__kuning_",H(tt,.0)*[1,0,1]+np.stack([.050*np.cos(tt*.9)*np.sin(tt),0*tt+.0230,.052*np.clip(np.cos(tt),0,1)**.6],-1),.0026,ns=7)
for sg in(1,-1): roset(K,f"{H.tahap('pita',20,[0,.05,.03])}__kuning_",lambda a,y,o:H(W(88)*sg+np.asarray(a)/.10,.085+np.asarray(y)/H.LP,o),0.,0.,R=.021,n=10,o=.0046)
q=H.tahap('salib',15,[0,.02,.14]); Fc=lambda a,y,o:H(np.asarray(a)/.112,.255+np.asarray(y)/H.LP,o); lembar_garis(K,f'{q}__putih_logam',Fc,[(-.006,.006),(-.0095,.036),(.0095,.036),(.006,.006),(.030,.0095),(.030,-.0095),(.006,-.006),(.0095,-.036),(-.0095,-.036),(-.006,-.006),(-.030,-.0095),(-.030,.0095)],.0016,H.luar,h=.004)
t,f=H.garis_puncak(0.,.47,81); P0=H(t,f,0.); ar=np.linspace(0,1,81); tg=(.066*np.sin(np.pi*np.clip(ar,0,1)**.72)**.55)*(1-.25*ar)+.006; nn=u_(P0-[0,H.Yb+.01,H.CZ]); nn[:,0]=0; maju=np.array([0,0,1.])*(.020*np.exp(-((ar-.22)/.16)**2))[:,None]; q=H.tahap('jengger',12,[0,.14,0])
for sg in(1,-1):
    S_=np.stack([P0+(nn*tg[:,None]+maju*v)*v+np.array([sg*(.0085*(1-v)**1.2+.0035+.0016*np.abs(np.sin(v*np.pi*3))),0,0]) for v in np.linspace(-.02,1,13)],1); S_[...,0]+=sg*.0016*(np.sin(ar*np.pi*13)[:,None]**2)*np.linspace(0,1,13)[None]*np.linspace(1,0,13)[None]*4; m=kisi(S_); ok=m[1][:,0].sum()*sg>0; K.tambah(f'{q}__kuning_',(m[0],m[1] if ok else -m[1],m[2] if ok else m[2][:,::-1]))
top=P0+(nn*tg[:,None]+maju); K.pipa(f'{q}__kuning_',top,.0052,ns=8); qj=H.tahap('jambul',8,[0,.24,0]); r0=np.random.default_rng(6); tgv=u_(np.gradient(top,axis=0))
for i in range(640):
    u=r0.beta(1.1,1.5); j=u*80; p=np.array([np.interp(j,range(81),top[:,k]) for k in range(3)]); n0=np.array([np.interp(j,range(81),nn[:,k]) for k in range(3)]); th=r0.uniform(-1.25,1.25); d=u_(n0*np.cos(th)+np.array([np.sin(th),0,0])+np.array([0,.25,.30])*np.exp(-(u/.16)**2)); h=(.030+.030*np.exp(-(u/.28)**2))*r0.uniform(.8,1.1); cu=np.array([0,-1.,.3])*h*.35*abs(np.sin(th)); K.pipa(f"{qj}__{'bulu_abu' if i%3 else 'bulu_abu2'}",np.array([p,p+d*h*.55,p+d*h+cu]),np.array([.0030,.0034,.0012]),ns=3)
p0=top[-1]
for i in range(130): x=r0.uniform(-1,1); l=.26*r0.uniform(.85,1.05); e=np.linspace(0,1,9); c=np.stack([.007*x+.022*x*e,p0[1]+.004-l*e+.020*np.sin(e*np.pi*.6)*(1-e),p0[2]-.010-.030*np.sin(np.clip(e*2.2,0,1)*np.pi/2)+.018*e+r0.uniform(-.008,.004)],1); K.pipa(f'{qj}__ekor_',c,.0020*np.linspace(1.1,.4,9),ns=4)
KP=Kaku(); LB=.70; lb=[(0,.0165),(.5,.0165),(.80,.0185),(.94,.0115),(1,.0005)]; g=sarung_pedang(KP,LB,lb,RC=.95,kulit='sarung_logam',logam='emas_ukir',gelang=(.10,.32),nm='pedang',gelang_h=.014,ujung=.11)
for i in range(12): s_=.16+.040*i; c_,nx_=_jalur(.020,.95)(np.array([s_])); [roset(KP,'pedang__emas_ukir',lambda a,y,o,z=z:c_[0]+np.stack([np.asarray(a)+0*np.asarray(o),np.asarray(y)+0*np.asarray(o),z*(.0092+np.asarray(o))+0*np.asarray(a)],-1),0.,0.,R=.0085,n=5,o=.0004) for z in(1.,-1.)] if i not in(4,) else None
palang_pedang(KP,'pedang__emas_ukir',.012,L=.062,h=.0055,t=.0075); [KP.bola('pedang__emas_ukir',[sg*.064,.012,0],.0085,(1,1,1),2) for sg in(1,-1)]; y=np.linspace(0,1,20); KP.pipa('pedang__gading',np.stack([-.004-.020*np.clip((y-.55)/.45,0,1)**1.7*1.5,.006-.112*y,0*y],1),np.interp(y,[0,.5,.85,1],[.0125,.0120,.0150,.0120]),ns=12)
Z.gantung(KP,g,sisi=1,logam='emas_ukir',pit=(30,38,46))
T=Kaku(); tongkat(T,'topuz',-.20,.30,.0105,.0095,bahan='perak_gelap') if False else None
Z.selesai(['kemeja','bot','rok','rompi','zirah','jaket','bahu','sabuk','pistol','helm','pedang'],'helm')
