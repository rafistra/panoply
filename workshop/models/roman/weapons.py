# Senjata Romawi: gladius, pugio, spatha, pilum, hasta, sica, trisula, jala, tongkat anggur. Dijalankan dari roman/kit.py.
GLADIUS=dict(hispaniensis=(.640,[(0,.0260),(.30,.0235),(.55,.0225),(.78,.0250),(.90,.0160),(1,.0008)]),mainz=(.520,[(0,.0340),(.25,.0300),(.55,.0280),(.70,.0300),(.82,.0240),(1,.0006)]),pompeii=(.490,[(0,.0240),(.50,.0238),(.84,.0236),(.93,.0150),(1,.0006)]),spatha=(.690,[(0,.0220),(.50,.0210),(.90,.0190),(.96,.0120),(1,.0006)]),spatha_lebar=(.720,[(0,.0290),(.50,.0270),(.88,.0240),(.96,.0140),(1,.0006)]))
def gagang_sarung(K,nm,GP=.060,w=.0132,t=.0092,pang=2.3):      # gagang pedang yang masih tersarung: dari bonggol (-GP) sampai palang, tidak menembus mulut sarung
    y=np.linspace(-GP,.012,24); balok(K,nm,y,w-.0016*(y/GP)**2,t+0*y,pang,nn=14)
def hulu_gladius(KP,nm,kayu='kayu_gagang',tulang='tulang_gagang',logam='kuningan',GP=.043,bola=.0245):
    """gagang gladius: bonggol bulat, genggaman beralur empat jari, pelindung tangan setengah bola"""
    bubut(KP,f'{nm}__{kayu}',-GP+np.array([-.0560,-.0555,-.0480,-.0360,-.0220,-.0085,-.0030,-.0005]),np.array([.0006,.45,.82,1.,.98,.66,.45,.41])*bola,20); logam and KP.bola(f'{nm}__{logam}',[0,-GP-.0575,0],.0052,(1,.8,1),1); y=np.linspace(-GP-.001,GP+.001,45); f=(y/GP+1)*2; w=.0125+.0022*np.abs(np.sin(f*np.pi))**.7; balok(KP,f'{nm}__{tulang}',y,w,w*.86,2.2,nn=18); balok(KP,f'{nm}__{kayu}',GP-.023+np.array([.0005,.0015,.0060,.0130,.0175,.0182])+.018,np.array([.0300,.0335,.0370,.0365,.0325,.0300]),np.array([.0135,.0165,.0190,.0185,.0165,.0145]),2.4,nn=24)
    if logam: balok(KP,f'{nm}__{logam}',GP-.005+np.array([.0180,.0184,.0208,.0212]),np.array([.0305,.0318,.0318,.0305]),np.array([.0130,.0142,.0142,.0130]),2.6,nn=24)
def gladius(KP,jenis='pompeii',nm='pedang',sarung='kulit_sarung',logam='kuningan',kayu='kayu_gagang',tulang='tulang_gagang',hias=True,LB=None,rangka=False):
    """gladius atau spatha dalam sarung dengan empat cincin gantungan. rangka: bingkai logam di seluruh tepi sarung. Hasil titik gantungan"""
    L,lb=GLADIUS[jenis]; L=LB or L; GP=.043; YB=GP+.016; fw=Pc(*map(np.array,zip(*lb))); ring=(.070,.145) if 'spatha' not in jenis else (.055,.170); g=sarung_pedang(KP,L,lb,YB=YB,kulit=sarung,logam=logam,gelang=ring,ujung=.055,mulut=.036,nm=nm,gelang_h=.0065); hulu_gladius(KP,nm,kayu,tulang,logam,GP); y=np.linspace(.004,L+.010,60); w=np.maximum(fw(np.clip(y/L,0,.90)),.008)+.0046; w=w*np.sqrt(np.clip((L+.016-y)/.040,.03,1))
    if rangka or jenis=='mainz': [KP.pipa(f'{nm}__{logam}',np.stack([sg*w,YB+y,0*y],1),.0030,ns=7) for sg in(1,-1)]; KP.bola(f'{nm}__{logam}',[0,YB+L+.021,0],.0088,(1,1,1),2)
    else: k=y>L-.115; [KP.pipa(f'{nm}__{logam}',np.stack([sg*w[k],YB+y[k],0*y[k]],1),.0028,ns=7) for sg in(1,-1)]; KP.bola(f'{nm}__{logam}',[0,YB+L+.021,0],.0072,(1,1,1),2)
    if hias:      # pelat bergambar di mulut dan ujung sarung
        for z in(1,-1):
            zf=lambda Q,z=z:np.stack([Q[:,0],Q[:,1],z*(.0092+Q[:,2]-.0030*np.clip(np.abs(Q[:,0])/.026,0,1)**2.6)],1); a=.040; b=.066; wm=float(fw(.1))*.74; [KP.pipa(f'{nm}__{logam}',zf(np.stack([x*wm,YB+a+(b-a)*(.5+.5*np.sin(x*np.pi*2.5+ph)),0*x],1)),.0011,ns=5) for ph in(0,np.pi) for x in[np.linspace(-1,1,25)]]; _keping_ms(KP,f'{nm}__{logam}',np.array([[-.55*w[20],YB+L-.120],[0,YB+L-.100],[.55*w[20],YB+L-.120],[.0035,YB+L-.045],[-.0035,YB+L-.045]]),0.,.0010,zf,.0004)
    return g
def pugio(KD,nm='belati',logam='besi_gelap',hias='kuningan',sarung='kulit_sarung',L=.235,rangka=True):
    """belati berdaun lebar dalam sarung berbingkai, ditahan empat cincin. Titik nol di mulut sarung, +y ke bawah; hasil titik gantungan"""
    k=L/.262; ls=Pc(np.array([0,.03,.09,.16,.21,.245,.262])*k,[.0295,.0262,.0245,.0285,.0215,.0085,.0042]); yv=np.linspace(0,L,34); balok(KD,f'{nm}__{sarung}',yv,ls(yv)-.0016,.0058-.0018*yv/L,2.6,nn=20)
    if rangka: [KD.pipa(f'{nm}__{logam}',np.stack([s_*(ls(yv)-.0006),yv,0*yv],1),.0030,ns=7) for s_ in(1,-1)]
    for z in(.0058,-.0058): KD.pipa(f'{nm}__{logam}',np.array([[0,.012,z],[0,.12*k,z*.9],[0,.235*k,z*.72]]),.0016,ns=6); [paku(KD,f'{nm}__{hias}',np.array([[0,y,z*1.02]]),[[0,0,np.sign(z)]],.0068,.0020) for y in(.045*k,.165*k)]
    T=[]
    for y0 in(.004,.105*k):
        balok(KD,f'{nm}__{logam}',y0+np.array([-.0085,-.0080,.0080,.0085]),float(ls(y0))+np.array([.0004,.0018,.0018,.0004]),np.array([.0062,.0074,.0074,.0062]),2.6,nn=20)
        for s_ in(1,-1): a=np.linspace(0,2*np.pi,17)[:-1]; c=np.array([s_*(float(ls(y0))+.0072),y0,0]); KD.pipa(f'{nm}__{logam}',c+np.stack([.0066*np.cos(a),.0066*np.sin(a),0*a],1),.0015,True,ns=6)
    KD.bola(f'{nm}__{logam}',[0,L+.006,0],.0068,(1,1,.9),1); hy=-np.array([.0055,.0075,.0140,.0155,.030,.045,.052,.058,.064,.071,.086,.098,.104,.112,.118,.121]); hw=np.array([.0290,.0300,.0290,.0125,.0115,.0125,.0165,.0185,.0165,.0125,.0115,.0130,.0215,.0235,.0190,.0080]); balok(KD,f'{nm}__{logam}',hy[::-1],hw[::-1],np.where(hw>.02,.0068,.0062)[::-1],2.8,nn=22); [paku(KD,f'{nm}__{hias}',np.array([[x,-y_,z*.0066]]),[0,0,z*1.],.0030,.0022) for y_,x in((.0105,.022),(.0105,-.022),(.058,0),(.111,.014),(.111,-.014)) for z in(1,-1)]
    return [(-float(ls(.004))-.0138,.004,0),(float(ls(.004))+.0138,.004,0)]
def _pasang_pugio(s,KD,t=62.,miring=-7.,dy=.036,nm='belati',tali='kulit_sabuk',logam='kuningan',jarak=.0024):
    """belati tegak di depan pinggul, digantung dua tali pendek dari sabuk. t: arah (derajat, positif kiri pemakai)"""
    G=KD.hasil(); A=np.concatenate([titik_permukaan(m[0],m[2],.005) for m in G.values()]); c=s.Sb(W(t),0.,s.sabuk_teb); n0=u_(s.luar(c)); FB=np.minimum(s.B,.2); brg=cKDTree(np.concatenate([titik_permukaan(m[0],m[2],.005) for m in s.K.hasil().values()])) if s.K.Z else None; terbaik=None
    for th in range(0,37,4):      # belati boleh rebah mengikuti lebar rok
        dn=u_(np.array([0,-1.,0])*np.cos(W(th))+n0*np.sin(W(th))); n_=u_(n0-dn*(n0@dn)); xx=np.cross(dn,n_); R0=sumbu(n_,miring)@np.stack([xx,dn,n_],1)
        for o0 in np.arange(.006,.12,.002):
            T0=c+n0*o0+[0,-dy,0]; Q=A@R0.T+T0
            if sampel(FB,s.lo,s.h,Q).min()>jarak and (brg is None or brg.query(Q,distance_upper_bound=.05)[0].min()>.0022): break
        if terbaik is None or o0+th*.0004<terbaik[0]: terbaik=(o0+th*.0004,o0,R0,T0,n_)
    _,o_,R,T_,n_=terbaik
    print('  belati jarak dari sabuk mm',round(o_*1000)); [s.K.tambah(n,putar(m,R,T_)) for n,m in G.items()]; xs=[abs(v[0]) for v in(A,)][0].max() if False else .043
    for s_ in(1,-1): p1=R@np.array([s_*.0365,-.003,0])+T_; a=np.arctan2(p1[0],p1[2]-s.CZ); o=s.sabuk_teb; b0,b1=s.Sb(a,-.2,o+.0012),s.Sb(a,-1.10,o+.0016); p=Cs(range(4),np.array([s.Sb(a,.75,o+.0012),b0,b1+(p1-b1)*.25,p1]))(np.linspace(0,3,14)); s.K.isi(f'{nm}__{tali}',[Sj.pita(p,np.repeat([[np.cos(a),0,-np.sin(a)]],14,0),.0022,.0050)]); paku(s.K,f'{nm}__{logam}',s.Sb(a,.15,o+.0024)[None],s.luar(b0)[None],.0060,.0028)
    return s
Zirah.pasang_pugio=_pasang_pugio
BAHAN.update(kayu_gagang=_p('#6b4a2c',0,.55),tulang_gagang=_p('#d9ccae',0,.5))
# ---------------- pilum dan tombak ----------------
def pilum(T,nm='tombak',besi='besi',baja='besi_terang',kayu='kayu_tombak',jenis='pipih',bawah=-1.08,L=2.00,besi_L=.62,r=.0125,beban=None,x=0.,z=0.,dy=0.):
    """pilum: gagang kayu, tangkai besi panjang, mata piramida kecil. jenis 'pipih' (lidah berpaku di balok kayu), 'soket' (pilum ringan). beban = bahan bola pemberat. Hasil y pangkal"""
    K=Kaku(); b=bawah+dy; LW=b+L-besi_L; bubut(K,f'{nm}__{besi}',b+np.array([0,.0005,.030,.060,.075]),[.0006,.0040,r*.88,r*1.13,r*1.13],16); bubut(K,f'{nm}__{kayu}',np.r_[b+.070,np.linspace(b+.08,LW-.10,20)],np.full(21,r),16)
    if jenis=='pipih': balok(K,f'{nm}__{kayu}',LW+np.array([-.115,-.100,-.060,0,.030,.034]),np.array([.0125,.0165,.0230,.0230,.0190,.0150]),np.array([.0125,.0150,.0190,.0190,.0165,.0130]),6.,nn=16); [paku(K,f'{nm}__{besi}',np.array([[0,LW+y_,s_*.0190]]),[0,0,s_],.0042,.0026) for y_ in(-.045,-.015) for s_ in(1,-1)]; balok(K,f'{nm}__{besi}',LW+np.array([.026,.030,.046,.050]),np.array([.0150,.0185,.0150,.0070]),np.array([.0130,.0165,.0135,.0070]),6.,nn=16)
    else: bubut(K,f'{nm}__{besi}',LW+np.array([-.105,-.103,-.02,.046]),[r*1.02,r*1.20,r*1.05,.0070],14)
    ya=b+L; y=np.linspace(LW+.045,ya-.060,14); bubut(K,f'{nm}__{besi}',y,np.linspace(.0052,.0036,14),8); balok(K,f'{nm}__{baja}',ya-.0735+np.array([.003,.010,.018,.068,.0765]),np.array([.0036,.0060,.0068,.0022,.0004]),np.array([.0036,.0060,.0068,.0022,.0004]),2.,nn=4)
    if beban: K.bola(f'{nm}__{beban}',[0,LW-.155,0],.0300,(1,1,1),3)
    for n_,m in K.hasil().items(): T.tambah(n_,(np.asarray(m[0])+[x,0,z],)+tuple(m[1:]))
    return b
def hasta(T,nm='tombak',L=2.2,bawah=-1.08,mata=.24,r=.0125,besi='besi',kayu='kayu_tombak',tumit='besi',bentuk=((0,.18,.30,.48,.80,1),(.0088,.0095,.0165,.0205,.0120,.0006))): return dory(T,L_atas=bawah+L-mata,bawah=bawah,mata=mata,r=r,nm=nm,besi=besi,kayu=kayu,tumit=tumit,bentuk=bentuk)
def dua_pila(T,jenis=('pipih','soket'),**k): b=pilum(T,jenis=jenis[0],x=-.0130,**k); pilum(T,jenis=jenis[1],x=.0135,z=.002,dy=-.02,r=.0105,**{a:v for a,v in k.items() if a!='r'}); return b
def trisula(T,nm='tombak',L=1.75,bawah=-1.08,gigi=.19,lebar=.070,r=.0135,besi='besi',kayu='kayu_tombak',kait=True):
    """trisula bergigi tiga yang berkait"""
    ya=bawah+L-gigi; bubut(T,f'{nm}__{kayu}',np.linspace(bawah,ya-.06,24),np.full(24,r),16); bubut(T,f'{nm}__{besi}',[bawah-.003,bawah-.0025,bawah+.030,bawah+.032],[.0006,r*1.10,r*1.12,r],14); bubut(T,f'{nm}__{besi}',[ya-.120,ya-.118,ya-.020,ya],[r,r*1.18,r*.95,.0075],14)
    for x in(-1,0,1):
        e=np.linspace(0,1,16); X=x*lebar*np.interp(e,[0,.12,.30,1],[0,.62,.96,1]); Y=ya-.012+(gigi+.012-(.018 if x else 0))*np.interp(e,[0,.12,.30,1],[0,.05,.20,1]); T.pipa(f'{nm}__{besi}',np.stack([X,Y,0*X],1),np.interp(e,[0,.3,.85,1],[.0072,.0062,.0048,.0032]),ns=8); y1=Y[-1]
        _keping_ms(T,f'{nm}__{besi}',np.array([(x*lebar,y1+.022),(x*lebar-.0085,y1-.012),(x*lebar-.0035,y1-.008),(x*lebar+.0035,y1-.008),(x*lebar+.0085,y1-.012)] if kait else [(x*lebar,y1+.022),(x*lebar-.0048,y1-.004),(x*lebar+.0048,y1-.004)]),-.0022,.0022,lambda Q:Q,.0008)
    return bawah
def sica(T,nm='pedang',LB=.34,besi='besi',gagang_='kayu_gagang',logam='kuningan',siku=.58,sudut=38.,lebar=.0165,GP=.048):
    """pedang pendek Thrakia: bilah melengkung atau menyiku ke depan, tajam di dalam"""
    e=np.linspace(0,1,44); a=W(sudut)*ss((e-siku+.16)/.32); d=np.stack([np.sin(a),np.cos(a),0*a],1); c=np.array([0,GP+.006,0])+np.vstack([[0,0,0],np.cumsum((d[1:]+d[:-1])/2*LB/43,0)]); nx=np.stack([d[:,1],-d[:,0],0*a],1); w=lebar*np.interp(e,[0,.5,.75,.92,1],[1,1.02,1.05,.62,.02]); u=np.linspace(-1,1,11)
    for sg in(1,-1): S=c[:,None]+nx[:,None]*(w[:,None]*u)[...,None]+np.array([0,0,1.])*(sg*(.0026*(1-np.abs(u)*.95))[None]*np.clip(w/.008,.1,1)[:,None])[...,None]; m=kisi(S); T.tambah(f'{nm}__{besi}',m[:3] if m[1][:,2].sum()*sg>0 else (m[0],-m[1],m[2][:,::-1]))
    gagang_pedang(T,f'{nm}__{gagang_}',GP=GP,lilit=0); balok(T,f'{nm}__{logam}',GP+np.array([-.001,0,.008,.009]),np.array([.018,.0215,.0215,.018]),np.array([.0095,.0115,.0115,.0095]),2.6,nn=18); bonggol(T,f'{nm}__{gagang_}',-GP,'bola',r=.0165); return GP
def gladius_terhunus(T,nm='pedang',jenis='pompeii',LB=None,besi='besi_terang',kayu='kayu_gagang',tulang='tulang_gagang',logam='kuningan'):
    L,lb=GLADIUS[jenis]; L=LB or L; GP=.043; bilah_pedang(T,f'{nm}__{besi}',L,lb,tb=.0030,YB=GP+.016,jenis='intan'); hulu_gladius(T,nm,kayu,tulang,logam,GP); return GP
def vitis(T,nm='tongkat',L=.92,atas=.16,r=.0095,bahan='kayu_anggur'):
    """tongkat batang anggur centurion, berbuku dan sedikit bengkok; kepala membulat"""
    y=np.linspace(atas-L,atas,70); rr=r*(1+.10*np.sin(y*23)+sum(.42*np.exp(-((y-a)/.008)**2) for a in np.arange(atas-L+.06,atas-.02,.105))); x=.005*np.sin(y*9+1); z=.004*np.sin(y*7); k=np.exp(-(y/.07)**2); rr=rr*(1-.0*k); T.pipa(f'{nm}__{bahan}',np.stack([x*(1-k),y,z*(1-k)],1),rr,ns=11); T.bola(f'{nm}__{bahan}',[x[-1],atas+.004,z[-1]],r*1.75,(1,.85,1),2); T.bola(f'{nm}__{bahan}',[x[0],atas-L,z[0]],r*1.05,(1,.7,1),1); return atas-L
BAHAN.update(kayu_anggur=_p('#7d5a36',0,.7))
def lembing_cadangan(S,zf,n=2,nm='lembing',x0=-.06,jarak=.032,L=1.25,bawah=-.55,mata=.13,r=.0070,besi='besi',kayu='kayu_tombak',z=.052):      # lembing ringan yang digenggam di balik perisai
    for i in range(n): q=Kaku(); tombak_lengkap(q,bawah-.03*i,bawah+L-.03*i,mata,r,nm,besi=besi,kayu=kayu); x=x0+jarak*i; [S.tambah(n_,(np.asarray(m[0])+[x,0,float(zf(x,0.))-z-.004*i],)+tuple(m[1:])) for n_,m in q.hasil().items()]
def jala_gladiator(T,nm='jala',L=1.05,R=.085,bahan='jala_rami',timah='besi_gelap',n=14,r=.0016,genggam=.06,seed=3):
    """jala gladiator yang digenggam dan dibiarkan menjuntai: lipatan kain jaring dengan pemberat di tepi bawah"""
    rg=np.random.default_rng(seed); ph=np.linspace(0,2*np.pi,2*n+1); lp=lambda a,v:R*np.interp(v,[0,.06,.25,.7,1],[.14,.30,.72,1.,1.12])*(1+.42*np.sin(a*5+v*1.7)*np.clip(v*4,0,1)+.16*np.sin(a*9-v*3))
    def F(a,v): a,v=KET(a,v); q=lp(a,v); return np.stack([q*np.cos(a),genggam-.02-L*v*(1+.045*np.sin(a*3)),q*np.sin(a)*.72],-1)
    v=np.linspace(0,1,40)
    for i in range(2*n):
        for sg in(1,-1): a=ph[i]+sg*v*np.pi*(1.15); T.pipa(f'{nm}__{bahan}',F(a,v),r,ns=4)
    for k in range(2): e=ph[:-1] if k else ph[:-1]; z=np.linspace(0,2*np.pi,61)[:-1]; T.pipa(f'{nm}__{bahan}',F(z,0*z+(1. if k==0 else .985)),r*1.7,True,ns=5)
    for i in range(2*n): p=F(ph[i]+np.pi*1.15,1.); T.bola(f'{nm}__{timah}',p-[0,.008,0],.0075,(.85,1.3,.85),1)
    T.pipa(f'{nm}__{bahan}',np.array([[0,genggam+.02,0],[0,.02,0],[0,-.03,0],[0,-.07,0]]),np.array([.012,.0135,.0135,.014]),ns=10); [T.pipa(f'{nm}__{bahan}',np.stack([.0145*np.cos(t),y+0*t,.0145*np.sin(t)],1),.0020,True,ns=4) for y in(genggam+.006,-.050,-.058) for t in[np.linspace(0,2*np.pi,17)[:-1]]]
    return genggam-.02-L
