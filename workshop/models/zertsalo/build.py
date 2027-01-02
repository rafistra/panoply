# Zirah cermin Tsar Mikhail Romanov 1616 (Kremlin Or-124/1) dengan helm dan pelindung lengan karya Davydov
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/eastern/kit.py').read(),'eastern/kit.py','exec'))
Z=Zirah('zertsalo'); K=Z.K
Z.bahan('rantai','rantai_gelap','baja','besi','besi_tempa','linen','tali_kulit','kulit_sabuk','sol','gagang','tepi_sepatu','rambut_kepala',kulit='kulit #7e2c25',kulit_bot='kulit #8a2c24',wol_celana='wol #3d3a52',kaftan='beludru #7b1f26',pita_emas='pita #cfa44e',emas_sepuh='emas #d0a248',perak='logam_kilap #cfd1d2',rumbai='wol #7a5738',lapis='linen #b9a98a',sutra_sabuk='sutra #7b1f26',kulit_sarung='kulit #2b1a1a')
Z.celana('celana','wol_celana',bawah=-1.42,prof=((-.72,.010),(-.95,.018),(-1.10,.016),(-1.24,.008),(-1.42,.002)))
Z.sepatu('bot','kulit_bot',tinggi=.265,tepi='tepi_sepatu',longgar=.003)
Z.baju('kaftan','kaftan',hem=-1.15,lengan=ALL-.010,tebal=.0066,longgar=.003,lengan_prof=[(0,.004),(.25,.005),(.42,.003),(ALL,.001)],kibar=.046,lipat=.026,leher=-.106,ikat=-.590,tepi='pita_emas',tepi_w=.014,tepi_di=('hem','lengan'),belah=[('depan',-.78)])
Z.baju('rantai','rantai',hem=-.945,lengan=.300,tebal=.0052,longgar=.003,lengan_prof=[(0,.005),(.22,.007),(.30,.011)],kibar=.032,lipat=.010,leher=-.120,ikat=-.590,belah=[('depan',-.78),('belakang',-.78)],n=24000)
Z.baju('zirah','lapis',hem=-.735,lengan=0,tebal=.0050,longgar=.003,kibar=.012,lipat=0,leher=-.150,ikat=-.590,cekik=.004,kerut=0,tepi='rumbai',tepi_w=.008,tepi_di=('hem','leher'),n=13000)
def pola(wd,y0,y1,t0,baris=.0135,kolom=.0200):
    def hias(K2,G,T):
        hi=abs(y1-y0); nb_=max(2,int(round(hi/baris))); R0=float(np.mean(T.r(np.array([W(t0)]),np.array([(y0+y1)/2]))))
        for k in range(nb_):
            v=(k+.5)/nb_; w=float(wd(v))-.006; m=max(1,int(round(2*w/kolom))); x=(np.arange(m)+.5)/m*2*w-w; t=W(t0)+x/R0; y=y0+(y1-y0)*v+0*t; r=T.r(t,y)+.0016; d=np.stack([np.sin(t),0*t,np.cos(t)],-1); p=np.stack([0*t,y,0*t+T.CZ],-1)+d*r[:,None]; n=T.luar(p); u=np.stack([np.cos(t),0*t,-np.sin(t)],-1); j=(np.arange(m)+(m//2))%2==0
            for q,b in((j,'emas_sepuh'),(~j,'perak')): q.any() and lidah(K2,f'zirah__{b}',p[q],n[q],u[q],w/m*.97,baris*.43,.0022)
        e=np.linspace(-1,1,max(3,int(2*float(wd(.5))/.026))); [paku(K2,'zirah__emas_sepuh',G(e,0*e+s_),T.luar(G(e,0*e+s_)),.0022,.0016) for s_ in(.97,-.97)]
    return hias
def lempeng(wd,y0,y1,t0,**k): Z.lempeng_badan('zirah','perak',wd,y0,y1,t0=t0,ruang=.0025,tepi=.0030,jns_tepi='rumbai',nu=13,nv=9,hias=pola(wd,y0,y1,t0),**k)
for t0 in(0,180):
    lempeng(lambda v:np.interp(v,[0,1],[.118,.108]),-.222 if t0==0 else -.200,-.470,t0); lempeng(lambda v:.155+0*v,-.632,-.722,t0)
for t0 in(66,114): lempeng(lambda v:.046+0*v,-.400,-.622,t0,cermin_=True)
lempeng(lambda v:.070+0*v,-.632,-.722,90,cermin_=True)
Z.tambah_medan(('zirah__perak',))
for t0 in(0,180):
    p,n=Z.cakram_badan('zirah','perak',t0,-.480,r=.112,cembung=.022,tepi=.008,bahan_tepi='rumbai',paku_='emas_sepuh'); u=u_(np.cross([0,1.,0],n)); v_=np.cross(n,u); e=np.linspace(0,2*np.pi,61)[:-1]
    K.isi('zirah__rumbai',[Sj.pita(p-n*.0005+.121*(np.cos(np.r_[e,0])[:,None]*u+np.sin(np.r_[e,0])[:,None]*v_),np.repeat((np.cos(np.r_[e,0])[:,None]*u+np.sin(np.r_[e,0])[:,None]*v_)[:1],61,0)*0+(np.cos(np.r_[e,0])[:,None]*u+np.sin(np.r_[e,0])[:,None]*v_),.0024,.0100)])
    z_=lambda r:.0016+.022*(1-(r/.104)**2)
    def sinar(m,r0,r1,lb_,pilin):
        for j in(0,1): a=(np.arange(m)+.5*j)*2*np.pi/m; rm=(r0+r1)/2; d=np.cos(a)[:,None]*u+np.sin(a)[:,None]*v_; tg=-np.sin(a)[:,None]*u+np.cos(a)[:,None]*v_; lidah(K,f"zirah__{('emas_sepuh','perak')[j]}",p+n*(z_(rm)+.0006)+d*rm,n+d*.25,d+tg*pilin-n*.35*rm/.104,(r1-r0)/2*(1+abs(pilin)*.2),lb_,.0030)
    sinar(12,.020,.056,.0052,.55); sinar(24,.060,.100,.0052,0.)
    K.pipa('zirah__emas_sepuh',p+n*(z_(.058)+.0006)+.058*(np.cos(e)[:,None]*u+np.sin(e)[:,None]*v_),.0016,True,ns=5); K.bola('zirah__emas_sepuh',p+n*(z_(0)-.001),.0160,(1,1,.55),2)
U=np.minimum(Z.B,Z.L); t=np.linspace(0,2*np.pi,73)[:-1]; d=np.stack([np.sin(t),0*t,np.cos(t)],-1); yk=-.140-.022*np.cos(t); c0=np.stack([0*t,yk,0*t-.004],-1); R=N.gaussian_filter1d(radius(U,Z.lo,Z.h,c0,d,.24),5,mode='wrap')+.006
def FK(a,b): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); th=np.mod(a,2*np.pi); r=np.interp(th,np.r_[t,2*np.pi],np.r_[R,R[0]])+.005*b; return np.stack([r*np.sin(th),np.interp(th,np.r_[t,2*np.pi],np.r_[yk,yk[0]])+.015*b,-.004+r*np.cos(th)],-1)
K.lembar('zirah__emas_sepuh',FK,np.linspace(0,2*np.pi,73),np.linspace(-1,1,5),0.,.0016,lambda Q:Q*[1,0,1]); [K.pipa('zirah__emas_sepuh',FK(t,0*t+s_),.0026,True,ns=6) for s_ in(1,-1)]
Z.bilah_bahu('zirah','perak',-.030,.080,1,sudut=62,jns_tepi='rumbai',nv=9); 
for sg in(1,-1):
    for y in(-.43,-.58): Z.tali_badan('zirah','kulit_sabuk',[[sg*.155,y,.055],[sg*.19,y,-.01],[sg*.155,y,-.075]],w=.0065,n=24)
Z.pelindung_lengan('lengan','besi',x0=-.035,sudut=104,siku=.034,tali='tali_kulit',tepi=.0020,jns_tepi='emas_sepuh',dalam='besi',relief=lambda a,x:.0030*np.exp(-(a/.06)**2)+.0012*np.cos(a*26)*np.exp(-((x-.10)/.07)**2))
Z.sabuk('sabuk','sutra_sabuk',y=-.627,w=.0110,logam='emas_sepuh',ujung=.16)
Z.rambut(janggut=True)
H=Helm(Z,AX=.1040,AF=.1225,AB=.1235,Yb=.026,Yt=.222,profil=[(0,1),(.16,.97),(.36,.865),(.56,.69),(.76,.45),(.91,.215),(1,.045)],relief=lambda t,f:.0022*np.cos(t*18)*ss((f-.16)/.05)*(1-f)); E='emas_sepuh'
H.kubah('baja',nu=121,nv=27,gulung=0); H.pita_datar(E,0,.145,teb=.0012,tepi=E); [lidah(K,'kabuto_dahi__perak',H(a,.072+0*a,.0026),H.n(a,.072+0*a),np.stack([np.cos(a),0*a,-np.sin(a)],-1),.0150,.0060,.0026) for a in(np.arange(16)*np.pi/8+.2,)]; [K.pipa('kabuto_kubah__'+E,H(a+np.pi/18+.018*np.sin(np.linspace(0,14,22)),np.linspace(.19,.86,22),.0010),.0012,ns=4) for a in np.arange(18)*np.pi/9]
H.puncak(E,((0,.012),(.004,.010),(.010,.0055),(.018,.0082),(.026,.0070),(.040,.0030),(.050,.0006)))
H.pinggiran('baja',lebar=lambda t:.046*np.clip(np.cos(t*90/70),0,1)**.55+.001,turun=lambda t,v:.28*v,t0=-68,t1=68,gulung=.0022,jns_gulung=E,nm='pet')
pz=H(0.,.02)[2]+.032; q=H.tahap('hidung',14,[0,.06,.10]); y=np.linspace(.090,-.055,17); K.isi(f'{q}__{E}',[Sj.pita(np.stack([0*y,y,np.interp(y,[-.055,.0,.03,.066,.09],[pz+.002,pz+.003,pz+.003,pz-.004,pz-.016])],1),np.repeat([[1.,0,0]],17,0),.0028,np.interp(y,[-.055,-.038,-.02,.070,.080,.09],[.0120,.0135,.0060,.0058,.0110,.0030]))])
H.pipi('baja',panjang=.122,engsel='kulit',paku_=E,tepi=E); H.tengkuk('baja',n=4,w=66,h=.0290,luar_=.052,paku_=E,tepi=E)
LB=.78; lb=[(0,.0165),(.4,.0162),(.72,.0160),(.80,.0185),(.94,.0115),(1,.0005)]
KP=Kaku(); g=sarung_pedang(KP,LB,lb,RC=1.40,logam='emas_sepuh',gelang=(.10,.36),nm='sarung',gelang_h=.013); Z.gantung(KP,g,sisi=1,logam='emas_sepuh')
T=Kaku(); pedang_tangan(T,'sabel',LB,lb,logam='baja',hias='emas_sepuh',RC=1.40,jenis='satu',palang=.055,GP=.048,bong='kacang',br=.0145,bt=.0085)
Z.ikut=dict(janggut='helm')
Z.selesai(['celana','bot','kaftan','rantai','zirah','lengan','sabuk','helm','sarung','sabel'],'helm',kanan=dict(K=T,grup='sabel',nama='sabel',r=.0130,titik=(-.36,-.60,.25),poros=(-.20,1.,.42),mata=(0,-.4,1.)))
