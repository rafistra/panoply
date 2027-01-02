# Raja dari makam kapal Sutton Hoo, Suffolk, sekitar 625: helm bertopeng, pelat bergambar, gesper emas, kancing bahu, tas, pedang garnet, perisai burung dan naga
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/europe/early.py').read(),'europe/early.py','exec'))
Z=Zirah('suttonhoo'); K=Z.K
Z.bahan('rantai','besi','besi_gelap','kulit_sabuk','tali_kulit','kulit_sarung','kulit_sepatu','tepi_sepatu','sol','kayu_tombak','papan','tepi_perisai','tali_pegangan','gagang','kulit_muda','rambut_kepala','linen',emas='emas #d9a83f',emas_polos='polos #d6a747',timah='logam_kilap #b9bbbd',besi_helm='logam #6f7177',perunggu_sepuh='perunggu_terang #cf9d48',perak='emas #cfcdc6',garnet='polos #7c0f18',wol_tunik='wol #7d2a22',pita_tenun='pita #c8a04a',wol_celana='wol #5b4a38',wol_lilitan='wol #8a6f4a',kirab_kulit='kulit #5a3822',kirab_tepi='kulit #3c2415',muka='kulit #7c1d1c',kulit_tas='kulit #7a4f2c'); Z.BH['garnet'].update(kasar=.14); Z.BH['emas_polos'].update(logam=1,kasar=.26); Z.BH['emas'].update(kasar=.24); Z.BH['rantai']['ubin']=.028
# ================= gambar ukiran =================
def gb_helm():
    A=Atlas(Z,'foils',1024,TIMAH_); uv={}; k=9.
    P=Ukir(50,41,k,TIMAH_); P.bingkai(w=.8,m=1.,jarak=.8); s=.118; P.gores([(16,39),(35,22)],.45,.8); P.gores([(34,39),(15,22)],.45,.8); prajurit_menari(P,1.2,2.0,s); prajurit_menari(P,48.8,2.0,s,-1); uv['menari']=A.panel(0,0,P)
    P=Ukir(50,41,k,TIMAH_); P.bingkai(w=.8,m=1.,jarak=.8); penunggang(P,2.6,2.6,.1205); uv['kuda']=A.panel(460,0,P)
    P=Ukir(50,41,k,TIMAH_); P.bingkai(w=.8,m=1.,jarak=.8); naga_anyam(P); uv['naga']=A.panel(0,380,P)
    P=Ukir(60,13,8,TIMAH_); P.tangga(1,1.2,59,1.2,w=.9,jarak=.8); P.tangga(1,11.8,59,11.8,w=.9,jarak=.8); P.jalin(1.5,2.9,57,7.2,20,2,tb=.74); uv['pita']=A.panel(460,380,P)
    P=Ukir(60,14,8,BESI_); P.alas(.25)      # jambul: besi gelap bertatah kawat perak
    for x in np.arange(-6,64,1.5): P.gores([(x,0),(x+5,7),(x,14)],.26,.5); 
    Wm=np.isfinite(P.h)&(P.h>.33); P.cat(Wm,PERAK_,1.,.28); uv['perak']=A.panel(460,500,P)
    P=Ukir(40,40,8,TIMAH_); uv['polos']=A.panel(460,630,P); return A.simpan('lembaran',kuat=1.),uv
AH,UV=gb_helm()
def gb_topeng():      # topeng 166 x 150 mm: pita anyam sempit menjari dari hidung dan mulut, dua pita mendatar setinggi hidung
    A=Atlas(Z,'mask',1024,TIMAH_); P=Ukir(166,150,6.1,TIMAH_); cx=83
    def pita(p0,p1,w=8.,n=6):      # satu lajur anyaman di antara dua garis bertangga
        p0,p1=np.array(p0,float),np.array(p1,float); d=p1-p0; L=np.hypot(*d); d/=L; q=np.array([-d[1],d[0]]); m=lambda u,v:p0+d*u+q*v
        for v in(-w/2,w/2): a,b=m(0,v),m(L,v); P.tangga(*a,*b,w=.75,jarak=.95,H=.7)
        nx=max(4,int(round(L/(w*.36)/2))*2)
        for g,u in anyaman(nx,2,L/nx,(w-2.6)/2,{},0,-(w-2.6)/2,1):
            G=np.array([m(a,b) for a,b in g])
            if not u: P.gores(G,.66,.75,sela=.01,alur=(0,))
        for g,u in anyaman(nx,2,L/nx,(w-2.6)/2,{},0,-(w-2.6)/2,1):
            G=np.array([m(a,b) for a,b in g]); c=G.mean(0)
            if u: P.gores(c+(G-c)*.9,.66,1.,sela=.3,ujung=False,alur=(0,))
    for sg in(1,-1):
        for xa,xb in((19,17),(31,28),(43,40),(55,51),(67,60),(77,68)): pita((cx+sg*xa,39 if xa<70 else 14),(cx+sg*xb,60),8.2)
        pita((cx+sg*12,66),(cx+sg*74,63),7.4); pita((cx+sg*17,76),(cx+sg*70,73),7.4)
        for xa,xb,yb in((6,4,147),(17,13,145),(28,22,140),(39,31,132),(50,41,120),(60,51,106)): pita((cx+sg*xa,84 if xa>28 else 98),(cx+sg*xb,yb),8.2)
    uv=A.panel(5,5,P); A.simpan('topeng_ukir'); return uv
UT=gb_topeng()
NIELO=(46,38,34)
def gb_emas():
    A=Atlas(Z,'gold',1024,EMAS_); uv={}
    # gesper besar 84 x 56 mm (pelatnya saja): anyaman hewan dengan isian nielo hitam
    P=Ukir(100,58,5.4,EMAS_); P.cat(np.ones(P.h.shape,bool),NIELO,1.,.5); P.jalin(3,3,94,52,16,10,tb=1.55,benih=5,putus=9); P.ular([(10,10),(26,5),(44,12),(60,6),(78,10),(92,20)],1.9); P.ular([(10,48),(26,53),(44,46),(60,52),(78,48),(92,38)],1.9); P.ular([(22,29),(36,20),(50,30),(64,38),(78,30)],1.9); P.Wn[P.h>.30]=EMAS_; P.Ks[P.h>.30]=.26; uv['gesper']=A.panel(0,0,P)
    P=Ukir(30,30,5.4,EMAS_); P.cat(np.ones(P.h.shape,bool),NIELO,1.,.5); P.jalin(4,4,22,22,6,6,tb=1.1); P.lingkar((15,15),13,1.1); P.Wn[P.h>.30]=EMAS_; uv['lidah']=A.panel(545,0,P)
    P=Ukir(90,12,5.,EMAS_); P.cat(np.ones(P.h.shape,bool),NIELO,1.,.5); P.jalin(0,1.5,90,9,18,2,tb=1.0); P.Wn[P.h>.30]=EMAS_; uv['gelang']=A.panel(0,800,P)
    # separuh kancing bahu 54 x 62 mm: bidang kotak sel bertangga merah biru, bingkai anyaman, ujung bulat berisi babi hutan
    P=Ukir(54,62,5.4,EMAS_); P.alas(.8); [P.sel(q,GARNET,.35) for q in([(8,13),(46,13),(46,48),(8,48)],)]
    for i in range(6):
        for j in range(6):
            c=np.array([8+(i+.5)*38/6,13+(j+.5)*35/6]); P.garis2([c+[-3.1,0],c+[0,-2.9],c+[3.1,0],c+[0,2.9],c+[-3.1,0]],.22,.85)
            if (i+j)%2==0: P.sel(c+np.array([(-.5,-1.5),(.5,-1.5),(.5,-.5),(1.5,-.5),(1.5,.5),(.5,.5),(.5,1.5),(-.5,1.5),(-.5,.5),(-1.5,.5),(-1.5,-.5),(-.5,-.5)])*1.05,BIRU,.4); P.cat(P.topeng(c+np.array([(-.5,-.5),(.5,-.5),(.5,.5),(-.5,.5)])*1.05),PUTIH,0,.2)
    for x0,y0,w,h,nx,ny in((2,2.5,50,9,12,2),(2,49.5,50,9,12,2),(1.5,13,6,35,2,8),(46.5,13,6,35,2,8)): m=P.topeng([(x0,y0),(x0+w,y0),(x0+w,y0+h),(x0,y0+h)]); P.h[m]=.2; P.cat(m,(120,22,22),0.,.2); P.jalin(x0,y0,w,h,nx,ny,tb=.75,H=.95)
    P.Wn[P.h>.62]=EMAS_; P.Lg[P.h>.62]=1; P.Ks[P.h>.62]=.26; uv['kancing']=A.panel(715,0,P)
    P=Ukir(54,40,5.4,EMAS_); a=np.linspace(0,np.pi,30); P.alas(.8); kb=np.stack([27-25*np.cos(a),38-35*np.sin(a)],1); P.sel(kb,GARNET,.35)
    for sg in(1,-1):
        T=lambda L:[(27+sg*x,y,w) for x,y,w in L]; P.kelompok([T([(19,26,2),(12,20,4.2),(5,22,3.8)]),T([(5,22,3.4),(1,28,2.4),(-4,34,1.2)]),T([(14,22,2),(15,30,1.5),(12,36,1.2)]),T([(7,24,1.8),(9,31,1.3),(13,37,1.1)])],H=.9,sela=.4); P.sel([(27+sg*x,y) for x,y in((11,17.5),(6,19),(7,24),(13,23))],BIRU,.5)
    for r in(.62,.42): P.garis2(np.stack([27-25*r*np.cos(a),20-16*r*np.sin(a)],1),.3,.85)
    P.garis2([(27,3),(27,20)],.3,.85); [P.sel([(27+sg*x,y) for x,y in((2,7),(7,8.5),(6,13),(2,12))],BIRU,.45) for sg in(1,-1)]
    P.Wn[P.h>.62]=EMAS_; P.Lg[P.h>.62]=1; P.Ks[P.h>.62]=.26; uv['ujung']=A.panel(715,345,P)
    # tutup tas 190 x 84 mm: bingkai garnet, tujuh lempeng di atas tulang paus
    P=Ukir(190,84,3.7,EMAS_); P.cat(np.ones(P.h.shape,bool),(214,204,178),0.,.55); P.h[:]=.15; gr=gr_tas(); d=u_(np.stack([-np.gradient(gr[:,1]),np.gradient(gr[:,0])],1)); dl=gr+d*6.; dl=dl if np.ptp(dl[:,0])<np.ptp(gr[:,0]) else gr-d*6.
    m=P.topeng(gr)&~P.topeng(dl); P.h[m]=.85; P.cat(m,EMAS_,1.,.26); L=np.r_[0,np.cumsum(np.hypot(*np.diff(gr,axis=0).T))]; x=np.arange(1,L[-1]-3,5.2); ti=lambda G,x:np.array([np.interp(x,L,G[:,i]) for i in(0,1)])
    for i,a in enumerate(x): q=[ti(gr,a)*.78+ti(dl,a)*.22,ti(gr,a+4.4)*.78+ti(dl,a+4.4)*.22,ti(gr,a+4.4)*.22+ti(dl,a+4.4)*.78,ti(gr,a)*.22+ti(dl,a)*.78]; P.sel(q,GARNET if i%5 else BIRU,.45)
    def lempeng_(p,warna=GARNET): m=P.topeng(p); P.h[m]=.85; P.cat(m,EMAS_,1.,.26); c=np.mean(p,0); P.sel(c+(np.asarray(p,float)-c)*.86,warna,.45)
    for sg in(1,-1):
        X=lambda L:[(95+sg*x,y) for x,y in L]; lempeng_(X([(38,13),(66,13),(69,20),(60,34),(44,34),(35,20)]))
        for j in range(3): P.garis2(X([(39+j*3,16+j*3.6),(65-j*3,16+j*3.6)]),.3,.95)
        for a in(42,47,52,57,62): P.garis2(X([(a,15),(52+(a-52)*.6,32)]),.28,.95)
        P.sel(X([(49,19),(55,19),(54,24),(50,24)]),BIRU,.5)
        # orang di antara dua binatang
        P_=lambda L,w=GARNET:lempeng_(X(L),w); P_([(47,43),(57,43),(58,50),(46,50)]); P_([(47,51),(57,51),(56,64),(48,64)]); P_([(46,64),(51,64),(50,74),(45,74)]); P_([(53,64),(58,64),(59,74),(54,74)]); [P.bulat(X([(52+e,46)])[0],1.,1.) for e in(-2,2)]
        for e in(1,-1): Y=lambda L:[(95+sg*(52+e*x),y) for x,y in L]; lempeng_(Y([(7,42),(13,40),(18,45),(18,60),(14,70),(9,72),(12,58),(11,50),(6,48)])); P.garis2(Y([(8,52),(6,56)]),.5,.95); P.bulat(Y([(12,44)])[0],1.1,1.)
        # burung pemangsa dan bebek
        lempeng_(X([(3,42),(12,39),(20,45),(22,56),(18,68),(10,74),(13,60),(9,52),(3,50)])); P.sel(X([(12,46),(17,50),(17,58),(13,56)]),BIRU,.5); P.garis2(X([(4,46),(2,52),(5,55)]),.8,.95); P.bulat(X([(8,45)])[0],1.2,1.); lempeng_(X([(3,58),(8,56),(10,64),(7,72),(3,72)])); P.bulat(X([(5,60)])[0],.9,1.)
        P.lingkar(X([(80,43)])[0],4.6,.5,.9); m=P.topeng([X([(80+4.3*np.cos(a),43+4.3*np.sin(a))])[0] for a in np.linspace(0,6.28,20)]); P.h[m]=.45; P.cat(m,GARNET,0,.14); P.lingkar(X([(80,43)])[0],2.,.4,.95)
    lempeng_([(95+x,y) for x,y in((-24,13),(24,13),(27,20),(18,35),(-18,35),(-27,20))]); P.jalin(75,15,40,18,10,4,tb=.95,H=1.); P.Wn[P.h>.66]=EMAS_; P.Lg[P.h>.66]=1; P.Ks[P.h>.66]=.26; uv['tas']=A.panel(0,345,P)
    # hiasan sabuk pedang 50 x 20 mm, kepala gagang, gelang gagang
    P=Ukir(50,20,5.,EMAS_); P.alas(.85); P.sel([(8,3),(42,3),(42,17),(8,17)],GARNET,.4)
    for i in range(8):
        for j in range(3): c=np.array([8+(i+.5)*34/8,3+(j+.5)*14/3]); P.garis2([c+[-2.1,0],c+[-.7,0],c+[-.7,-1.4],c+[.7,-1.4],c+[.7,0],c+[2.1,0]],.24,.9)
    [P.bulat((x,y),1.9,1.2) for x in(4,46) for y in(5,15)]; P.Wn[P.h>.66]=EMAS_; P.Lg[P.h>.66]=1; uv['keping']=A.panel(0,670,P)
    P=Ukir(50,24,5.,EMAS_); P.alas(.85); P.sel([(4,22),(46,22),(36,8),(30,3),(20,3),(14,8)],GARNET,.4)
    for i in range(-7,8): P.garis2([(25+i*5.4,22),(25+i*2.2,3)],.28,.9)
    for y in(7,11.5,16): P.garis2([(4,y),(46,y)],.28,.9)
    P.sel([(21,10),(29,10),(29,17),(21,17)],(150,26,30),.5); P.garis2([(21,13.5),(29,13.5)],.25,.9); P.h[~P.topeng([(2,23.6),(48,23.6),(37,6.5),(31,1),(19,1),(13,6.5)])]=.85; P.Wn[P.h>.66]=EMAS_; P.Lg[P.h>.66]=1; uv['pomel']=A.panel(260,670,P)
    P=Ukir(30,30,5.,EMAS_); uv['polos']=A.panel(520,670,P); A.simpan('ukir_emas',kuat=1.); return uv
def gr_tas():      # garis luar tutup tas: bentuk ginjal, sisi atas lurus
    q=halus_garis([(6,4),(6,4),(184,4),(184,4),(188,22),(186,48),(172,72),(150,81),(128,76),(95,69),(62,76),(40,81),(18,72),(4,48),(2,22),(6,4)],8); return q
UE=gb_emas()
def gb_perisai():
    A=Atlas(Z,'shieldgold',1024,EMAS_); uv={}
    def latar(P,tb,nx,ny,x,y,w,h,benih=3,putus=6): P.cat(np.ones(P.h.shape,bool),(150,104,44),1.,.45); P.jalin(x,y,w,h,nx,ny,tb=tb,benih=benih,putus=putus); P.Wn[P.h>.30]=EMAS_; P.Ks[P.h>.30]=.25
    P=Ukir(410,56,2.45,EMAS_); latar(P,2.0,56,6,4,4,402,48,7,24); P.garis2([(2,20),(205,2.2),(408,20)],1.4); P.garis2([(2,36),(205,53.8),(408,36)],1.4); uv['palang']=A.panel(0,0,P)
    P=Ukir(110,40,4.4,EMAS_); latar(P,1.5,18,6,0,4,110,32,11,9); P.garis2([(0,2),(110,2)],1.,.9); P.garis2([(0,38),(110,38)],1.,.9); uv['flensa']=A.panel(0,145,P)
    P=Ukir(40,50,4.4,EMAS_); latar(P,1.4,6,8,4,4,32,42,5,3); P.bingkai(w=1.1,m=1.6,jarak=1.2); uv['kotak']=A.panel(490,145,P)
    P=Ukir(66,40,4.4,EMAS_); latar(P,1.3,12,2,0,26,66,11,3,0); P.cat(np.ones(P.h.shape,bool)&(np.mgrid[0:P.h.shape[0],0:P.h.shape[1]][0]/4.4<24),(38,40,46),1.,.28); P.kelompok([[(33,26,5),(33,16,3.4),(33,8,4.4),(33,2,2.2)]],H=1.); P.sel([(30,9),(32,7),(32,11)],GARNET,.9); P.sel([(36,9),(34,7),(34,11)],GARNET,.9); m=P.h>.45; P.Wn[m&(P.Lg>.5)]=EMAS_; uv['umbo']=A.panel(680,145,P)
    # burung 168 x 176 mm dan naga 240 x 74 mm: isi bidang; garis luarnya dipotong di benda
    P=Ukir(168,176,2.9,EMAS_); P.alas(.2); xy=lambda L:[(x*168,y*176) for x,y in L]
    P.kelompok([[(x,y,w) for (x,y),w in zip(xy([(.10,.44),(.16,.22),(.30,.08),(.46,.05)]),(7,12,14,10))]],H=.9,sela=.8)
    for q in(xy([(.44,.03),(.98,.02)]),xy([(.42,.22),(.96,.20)]),xy([(.42,.41),(.96,.44)])): P.garis2(q,1.3,1.)
    P.jalin(74,7,62,28,10,4,tb=1.7); P.jalin(74,42,62,28,10,4,tb=1.7); [P.garis2(xy([(.84,a),(.99,a+d)]),1.,.95) for a,d in((.05,-.02),(.10,0),(.15,.02),(.26,0),(.31,.02),(.36,.05))]
    P.kelompok([[(x,y,w) for (x,y),w in zip(xy([(.30,.30),(.44,.52),(.58,.60)]),(12,8,5))]],H=1.,sela=.9); P.garis2(xy([(.04,.48),(.16,.50),(.26,.56)]),1.6,1.); P.garis2(xy([(.05,.56),(.10,.74),(.22,.84)]),2.,1.); P.lingkar(xy([(.12,.61)])[0],6.5,1.3,1.); m=P.topeng([(.12*168+5*np.cos(a),.61*176+5*np.sin(a)) for a in np.linspace(0,6.28,20)]); P.h[m]=.6; P.cat(m,GARNET,0,.14); m=P.topeng([(.34*168+9*np.cos(a),.40*176+12*np.sin(a)) for a in np.linspace(0,6.28,24)]); P.h[m]=.5; P.cat(m,GARNET,0,.14); uv['burung']=A.panel(0,345,P)
    P=Ukir(240,74,2.1,EMAS_); P.alas(.2); P.Wn[:]=(196,150,70); P.jalin(62,24,140,26,22,4,tb=1.9); 
    for i,x in enumerate((70,112,154)): P.lingkar((x,20 if i%2 else 54),9,1.8,1.); P.lingkar((x+20,54 if i%2 else 20),9,1.8,1.)
    P.garis2([(6,36),(28,30),(50,26),(70,34)],2.2,1.); P.garis2([(6,42),(26,46),(46,52)],2.,1.); P.lingkar((44,36),6,1.4,1.); P.sel([(41,36),(44,33),(47,36),(44,39)],GARNET,.9); P.garis2([(206,37),(236,30)],1.6); P.garis2([(206,37),(236,46)],1.6); P.Wn[P.h>.75]=EMAS_; uv['naga']=A.panel(500,370,P)
    A.simpan('ukir_perisai'); return uv
UP=gb_perisai()

# ================= pakaian dan rantai =================
Z.celana('celana','wol_celana',bawah=-1.48,prof=((-.72,.008),(-.95,.012),(-1.10,.010),(-1.19,.004),(-1.55,.0015)))
lilitan(Z,'lilit','wol_lilitan',-1.180,gel=.058)
Z.sepatu('sepatu','kulit_sepatu',tinggi=.042,tepi='tepi_sepatu')
Z.baju('tunik','wol_tunik',hem=-1.09,lengan=ALL-.012,longgar=.003,lengan_prof=[(0,.004),(.25,.006),(.42,.004),(ALL,.0015)],kibar=.040,lipat=.022,n=11500,tepi='pita_tenun',tepi_w=.018,tepi_di=('hem','lengan'),ikat=-.590,leher=-.130)
Z.baju('rantai','rantai',hem=-.935,lengan=.215,tebal=.0050,longgar=.004,lengan_prof=[(0,.005),(.215,.008)],kibar=.030,lipat=.012,ikat=-.590,belah=[('depan',-.80),('belakang',-.80)],leher=-.140,n=17000)
# zirah kulit pendek yang dikancing di bahu
Z.baju('kirab','kirab_kulit',hem=-.655,lengan=.028,lengan_prof=[(0,.004),(.028,.006)],tebal=.0060,jarak=.0030,longgar=.002,kibar=.006,lipat=.001,leher=-.136,dekolte=.07,kerut=0,n=7000,tepi='kirab_tepi',tepi_w=.008,tepi_di=('leher','hem','lengan'))
H_=Z._lidah_bahu('kirab','kirab_tepi',x=.096,lebar=.034,y0=-.300,a0=31.,a1=155.,teb=.0030,naik=.0084,kaku=.35)
for sg,F0 in H_.items():
    K2=Kaku(); L_=float(np.linalg.norm(np.diff(F0(np.zeros(60),np.linspace(0,1,60)),axis=0),axis=1).sum()); e=lambda y:np.clip(.5+y/L_,0,1); lb=.0272/.034; lu=lambda Q:Q-np.array([sg*.06,-.34,-.03])
    for arah,a in((1,-1),(-1,1)):      # a=-1 paruh depan, +1 paruh belakang
        G=lambda u,v,o=0.,a=a:F0(np.asarray(u)*lb,e(a*(.0015+(np.asarray(v)+1)/2*.0385)),.0030+np.asarray(o))
        K2.lembar('emas',lambda u,v,G=G:G(u,v,0.),np.linspace(-1,1,9),np.linspace(-1,1,9),0.,.0022,lu); kulit_uv(K2,'ukir_emas',G,UE['kancing'],9,9,o=.0026)
        b=np.linspace(0,1,9); G2=lambda u,v,o=0.,a=a:F0(np.asarray(u)*lb*np.sqrt(np.clip(1-np.clip((np.asarray(v)+1)/2,0,1)**2.4,.004,1)),e(a*(.0400+(np.asarray(v)+1)/2*.0240)),.0030+np.asarray(o))
        K2.lembar('emas',lambda u,v,G2=G2:G2(u,v,0.),np.linspace(-1,1,9),np.linspace(-1,1,9),0.,.0022,lu); uj=UE['ujung']; kulit_uv(K2,'ukir_emas',G2,lambda u,v:uj(np.asarray(u)*np.sqrt(np.clip(1-np.clip((np.asarray(v)+1)/2,0,1)**2.4,.004,1)),np.asarray(v)),11,9,o=.0026)
    u=np.linspace(-1,1,13); K2.pipa('emas',F0(u*lb,0*u+.5,.0052),.0026,ns=7); K2.pipa('emas',F0(np.array([-1.22,-1.05])*lb,np.array([.5,.5]),.0056),.0020,ns=6)
    c=np.linspace(0,1,12); K2.pipa('emas',np.stack([F0(np.array(-1.2*lb-.10*np.sin(np.pi*q)),np.array(.5-.16*q),.0046) for q in c]),.0010,ns=4); ke_bahan(Z,K2,'kirab')
# ================= sabuk bergesper besar =================
Z.sabuk('sabuk','kulit_sabuk',y=-.592,w=.0240,tebal=.0036,ujung=0)
R0=float(np.linalg.norm((Z.Sb(0.,0.)-[0,0,Z.CZ])*[1,0,1])); Fs=lambda x,y,o=0.:Z.Sb(-np.asarray(x)/R0,np.clip(np.asarray(y)/.024,-1.35,1.35),Z.sabuk_teb+.0006+np.asarray(o))      # x ke kanan pemakai
gb=halus_garis([(-.006,-.024),(-.006,-.024),(.012,-.028),(.030,-.0265),(.046,-.0235),(.060,-.0215),(.070,-.0200),(.078,-.0215),(.084,-.0130),(.0935,-.0060),(.096,0),(.0935,.0060),(.084,.0130),(.078,.0215),(.070,.0200),(.060,.0215),(.046,.0235),(.030,.0265),(.012,.028),(-.006,.024),(-.006,.024)],6)
keping_uv(K,'sabuk__ukir_emas',gb,lambda x,y,o=0.:Fs(x,y,np.asarray(o)+.0010),lambda x,y:UE['gesper']((np.asarray(x)-.045)/.051,np.asarray(y)/.029),teb=.0060,h=.005,luar=Z.luar,rim='sabuk__emas',rr=.0013)
a=np.linspace(0,2*np.pi,41); li=np.stack([-.0165+.0190*np.cos(a),.0255*np.sin(a)],1); gunduk(K,'sabuk__emas',Fs(li[:,0],li[:,1],.0012),Z.luar(Fs(li[:,0],li[:,1],0.)),.0066,.0062,nj=9,tutup=False)
K.pipa('sabuk__emas',Fs(np.array([.004,-.012,-.030,-.0385]),np.zeros(4),np.array([.0105,.0110,.0100,.0062])),np.array([.0045,.0042,.0034,.0020]),ns=8)
def kubah_(K,nm,p,n,r,h,ring=True,nm2=None): u=u_(np.cross([0,1.,.01],n)); R=np.stack([u,n,np.cross(u,n)],1); e=np.linspace(0,np.pi/2,5); bubut(K,nm,np.r_[-.001,np.sin(e)*h],np.r_[r,np.maximum(np.cos(e)*r,.0002)],16,R=R,T=p); ring and K.pipa(nm2 or nm,p+r*1.12*(np.cos(np.linspace(0,2*np.pi,17)[:-1])[:,None]*u+np.sin(np.linspace(0,2*np.pi,17)[:-1])[:,None]*np.cross(u,n)),r*.14,True,ns=4)
def di_sabuk(x,y,o): p=Fs(np.array([x]),np.array([y]),o)[0]; return p,u_(Z.luar(p))
p,n=di_sabuk(.0135,0.,.0068); u=u_(np.cross([0,1.,0],n)); keping_uv(K,'sabuk__ukir_emas',[(.0135*np.cos(q),.0135*np.sin(q)) for q in np.linspace(0,2*np.pi,25)[:-1]],lambda x,y,o=0.:p-np.asarray(x)[...,None]*u+np.asarray(y)[...,None]*np.array([0,1.,0])+np.asarray(o+0*x)[...,None]*n,lambda x,y:UE['lidah'](np.asarray(x)/.0150,np.asarray(y)/.0150),teb=.0030,h=.005,luar=lambda Q:0*Q+n,rim='sabuk__emas',rr=.0012)
for x,y in((.0300,.0200),(.0300,-.0200),(.0800,0.)): p,n=di_sabuk(x,y,.0066); kubah_(K,'sabuk__emas',p,n,.0068,.0062)
# ================= pedang: gagang emas bertatah garnet, sabuk sendiri dengan hiasan persegi =================
Z.tambah_medan(('sabuk',))
Z.sabuk('pedang','kulit_sabuk',y=-.668,w=.0115,tebal=.0030,ujung=0,miring=.022)
R1=.170
for i,t in enumerate((-.62,-.27,.02,.34,1.02,2.3)):
    F=lambda a,b,o=0.,t=t:Z.Sb(t-np.asarray(a)*.0250/R1,np.asarray(b)*.86,Z.sabuk_teb+np.asarray(o)); K.lembar('pedang__emas',F,np.linspace(-1,1,7),np.linspace(-1,1,5),.0004,.0026,Z.luar); kulit_uv(K,'pedang__ukir_emas',F,UE['keping'],7,5,o=.0034)
LB=.715; lb=[(0,.0290),(.5,.0280),(.86,.0250),(.95,.0165),(1,.0008)]; KP=Kaku(); g=sarung_pedang(KP,LB,lb,logam='emas',gelang=(.085,),nm='pedang',ujung=.030,mulut=.016,gelang_h=.008)
for z in(1,-1): kubah_(KP,'pedang__emas',np.array([0,.150,z*.0098]),np.array([0,0,float(z)]),.0125,.0060); K0_=KP; KP.pipa('pedang__garnet',np.stack([.0090*np.cos(np.linspace(0,6.283,17)[:-1]),.150+.0090*np.sin(np.linspace(0,6.283,17)[:-1]),0*np.arange(16)+z*.0142],1),.0018,True,ns=5)
balok(KP,'pedang__emas',np.array([.002,.003,.013,.014]),np.array([.0400,.0425,.0425,.0400]),np.array([.0125,.0145,.0145,.0125]),3.); gagang_pedang(KP,'pedang__gagang',GP=.044,w=.0140,t=.0098,lilit=0)
for y in(-.028,.026): balok(KP,'pedang__emas',y+np.array([-.010,-.0095,.0095,.010]),np.array([.0140,.0158,.0158,.0140]),np.array([.0100,.0118,.0118,.0100]),2.3); Q_=lambda a,b,o,y=y:np.stack([(.0160+o)*np.sign(np.cos(np.pi*a))*np.abs(np.cos(np.pi*a))**.87,y+.0088*b+0*a,(.0120+o)*np.sign(np.sin(np.pi*a))*np.abs(np.sin(np.pi*a))**.87],-1); kulit_uv(KP,'pedang__ukir_emas',Q_,lambda a,b:UE['gelang'](np.asarray(a)*.98,b),33,3,o=.0002)
balok(KP,'pedang__emas',np.array([-.056,-.055,-.046,-.045]),np.array([.0285,.0305,.0305,.0285]),np.array([.0120,.0138,.0138,.0120]),3.)
pm=[(-.0230,-.056),(.0230,-.056),(.0155,-.0690),(.0070,-.0770),(-.0070,-.0770),(-.0155,-.0690)]
for z in(1,-1): keping_uv(KP,'pedang__ukir_emas',pm,lambda x,y,o=0.,z=z:np.stack([np.asarray(x),np.asarray(y)+0.*np.asarray(x),z*(.0108-.0045*np.clip((-.056-np.asarray(y))/.021,0,1)+np.asarray(o))],-1),lambda x,y,z=z:UE['pomel'](np.asarray(x)/.0250,-(np.asarray(y)+.0665)/.0120),teb=.0008,h=.004,luar=lambda Q,z=z:0*Q+[0,0,z])
balok(KP,'pedang__emas',-.056-np.array([0,.0030,.0130,.0205,.0213]),np.array([.0232,.0225,.0160,.0074,.0060]),np.array([.0106,.0102,.0078,.0062,.0050]),3.)
Z.gantung(KP,g,sisi=1,logam='emas',pit=(62,68,74)); Z.tambah_medan(('pedang',))
# ================= tas di sabuk, kanan depan =================
cT,uT,vT,nT_=datar_di(Z,-38,-.760,-.655,.190,.004); g0=gr_tas(); ms=lambda q:np.stack([-(q[:,0]-95)/1000,(42-q[:,1])/1000],1); FT=lambda x,y,o=0.:cT+np.asarray(x)[...,None]*uT+(np.asarray(y)+.010)[...,None]*vT+(np.asarray(o)+0*np.asarray(x))[...,None]*nT_
KT=Kaku(); kotak_pipih(KT,'tas',[(-.088,.036),(.088,.036),(.096,-.010),(.092,-.062),(.060,-.092),(-.060,-.092),(-.092,-.062),(-.096,-.010)],.0170,bahan='kulit_tas',pinggir='kirab_tepi')
for nm,m in KT.hasil().items(): V=np.asarray(m[0]); Nn=np.asarray(m[1]); K.tambah(nm,(cT+V[:,:1]*uT+(V[:,1:2]+.010)*vT+(V[:,2:]+.0185)*nT_,Nn[:,:1]*uT+Nn[:,1:2]*vT+Nn[:,2:]*nT_,m[2]))
keping_uv(K,'tas__ukir_emas',ms(g0)[::3],lambda x,y,o=0.:FT(x,y,.0345+np.asarray(o)),lambda x,y:UE['tas'](-np.asarray(x)/.095,np.asarray(y)/.042),teb=.0042,h=.006,luar=lambda Q:0*Q+nT_,rim='tas__emas',rr=.0014)
for x in(-.055,0.,.055):
    p1=FT(x,.041,.0365); a_=np.arctan2(p1[0],p1[2]-Z.CZ); Zs=Z.Sb
    U_=np.minimum(Z.B,.2); d=np.array([np.sin(a_),0,np.cos(a_)]); q=[FT(x,.030,.0400),FT(x,.046,.0385)]
    for y in np.linspace(p1[1]+.012,-.566,7): r=float(np.max(radius(U_,Z.lo,Z.h,np.array([[0,y+k,Z.CZ] for k in(-.006,0,.006)]),np.repeat(d[None],3,0),.40))); q.append(np.array([0,y,Z.CZ])+d*(r+.0026))
    q=np.array(q); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]; c=N.gaussian_filter1d(np.stack([np.interp(np.linspace(0,L[-1],30),L,q[:,i]) for i in range(3)],1),1.2,axis=0,mode='nearest'); K.isi('tas__tali_kulit',[Sj.pita(c,np.repeat(u_(np.cross([0,1.,0],d))[None],30,0),.0022,.0070)]); bl=c[-1]-d*.0120; K.isi('tas__tali_kulit',[Sj.pita(np.array([c[-1],c[-1]+[0,.006,0]-d*.006,bl]),np.repeat(u_(np.cross([0,1.,0],d))[None],3,0),.0022,.0070)])
    keping_uv(K,'tas__emas',[(x-.011,.032),(x+.011,.032),(x+.011,.050),(x-.011,.050)],lambda a,b,o=0.:FT(a,b,.0388+np.asarray(o)),lambda x,y:np.stack([0*x,0*y],-1),teb=.0016,h=.008,luar=lambda Q:0*Q+nT_)
# ================= helm =================
Z.rambut(janggut=True,n=3000); ringan(K,'janggut__rambut',.5)
H=Helm(Z,AX=.1075,AF=.1255,AB=.1225,CZ=0.,Yb=.013,Yt=.158,pang=2.1,profil=[(0,1),(.20,.985),(.42,.915),(.62,.79),(.78,.62),(.90,.41),(.97,.21),(1,.03)])
H.kubah('timah',teb=.0016,lapis='kulit_muda'); FT_=lambda a,b,c,d:permukaan_helm(H,W(a),W(b),c,d); qp=H.tahap('pelat',30,[0,.07,.05]); qa=H.tahap('alur',28,[0,.09,.07])
def pasang(F,uv,nu=11,nv=9,o=.0020): kulit_uv(K,f'{qp}__lembaran',F,uv,nu,nv,o=o)
for sg in(1,-1):
    X=lambda a,b:(a,b) if sg>0 else (-b,-a)
    pasang(FT_(*X(8,45),.135,.455),UV['menari'])
    for a,b in((48,79),(82,112),(115,145),(148,175)): pasang(FT_(*X(a,b),.125,.455),UV['kuda']); pasang(FT_(*X(a,b),.036,.098),UV['pita'],13,3)
    for a,b,j in((50,89,'naga'),(93,133,'kuda'),(137,172,'naga')): pasang(FT_(*X(a,b),.515,.80),UV[j])
    for a in(46.5,80.5,113.5,146.5): alur_helm(H,qa,'timah',[W(sg*a)]*2,[.02,.455],paku_='timah')
    for a in(47.5,91,135): alur_helm(H,qa,'timah',[W(sg*a)]*2,[.50,.93],paku_='timah')
    alur_helm(H,qa,'timah',np.radians(np.linspace(sg*7,sg*176,40)),.482,paku_='timah',m=45); alur_helm(H,qa,'timah',np.radians(np.linspace(sg*8,sg*176,12)),.112,n=2,m=45); alur_helm(H,qa,'timah',np.radians(np.linspace(sg*48,sg*176,30)),.018,paku_='timah',m=33); alur_helm(H,qa,'timah',np.radians(np.linspace(sg*47.5,sg*172,30)),.825,n=2,m=33)
# jambul besi bertatah perak, diapit pita sepuhan, dengan kepala naga di kedua ujung
q=H.tahap('jambul',12,[0,.17,0]); t,f=H.garis_puncak(0.,.03,121); P_=H(t,f,.0016); n0=H.n(t,f); n0[:,0]=0; n0=u_(N.gaussian_filter1d(n0,3,axis=0,mode='nearest')); i0=int(np.argmax(P_[:,1]>.080)); i1=int(np.flatnonzero(P_[:,1]>.030)[-1])
for a,b in zip(np.linspace(i0,i1,7)[:-1],np.linspace(i0,i1,7)[1:]):
    a,b=int(a),int(b); e=np.arange(a,b+1); gunduk(K,f'{q}__lembaran',P_[e],n0[e],.0088,.0125*np.interp(e,[i0,i0+25,i1-25,i1],[.80,1.,1.,.80]),uv=lambda a,b:UV['perak'](b,np.asarray(a)),tutup=False)
for sg in(1,-1): tt,ff=H.garis_puncak(sg*.0145,.15,81); k=slice(4,78); gunduk(K,f'{q}__perunggu_sepuh',H(tt,ff,.0016)[k],H.n(tt,ff)[k],.0040,.0024,nj=7); p=H(tt,ff,.0036)[8:76:9]; paku(K,f'{q}__besi_gelap',p,H.n(tt,ff)[8:76:9],.0022,.0018)
def kepala_naga(nm,p,n,w=.0105,h=.0110,mata_=.30):      # dari tengkuk (awal garis) ke moncong
    m=len(p); e=np.linspace(0,1,m); f_=gunduk(K,f'{nm}__perunggu_sepuh',p,n,w*np.interp(e,[0,.10,.28,.45,.62,.82,.94,1],[.80,.92,1.,.74,.60,.72,.62,.30]),h*np.interp(e,[0,.10,.30,.45,.70,.90,1],[1.,1.08,1.15,.90,.75,.70,.35])); i=int(mata_*m); t_=u_(p[i+1]-p[i]); s_=np.cross(t_,n[i])
    for sg in(1,-1): K.bola(f'{nm}__garnet',f_(i)+s_*sg*w*.52-n[i]*h*.20,.0024,(1,1,1),1); K.pipa(f'{nm}__perak',np.array([f_(j)+s_*sg*w*.50*c-n[j]*h*.05 for j,c in((1,.9),(int(.18*m),.9),(int(.45*m),.25),(int(.9*m),.45))]),.0010,ns=5)
e=np.arange(i0+2,np.argmax(P_[:,1]>.029)-1,-1); kepala_naga(q,P_[e],n0[e]); e=np.arange(i1-2,np.flatnonzero(P_[:,1]>.016)[-1]+1); len(e)>4 and kepala_naga(q,N.gaussian_filter1d(np.stack([np.interp(np.linspace(0,1,24),np.linspace(0,1,len(e)),P_[e][:,i]) for i in range(3)],1),1,axis=0,mode='nearest'),np.repeat(n0[e].mean(0)[None],24,0))
# alis perunggu bertatah kawat perak, sebaris garnet, dan kepala babi hutan
q=H.tahap('alis',14,[0,.02,.15]); tg=np.linspace(0,1.2,400); xg=H(tg,0*tg+.03,.0016)[:,0]; tx=lambda x:np.interp(x,xg,tg); LPf=lambda y:(np.asarray(y)-H.Yb)/H.LP
hb=lambda u:.0205*np.interp(u,[0,.06,.18,.36,.58,.80,1.],[.52,.72,.92,1.,.80,.52,.30]); xb=lambda u:.0100+.0700*np.asarray(u); yb=lambda u:.0150+.0050*np.sin(np.pi*np.clip(np.asarray(u),0,1))**.8-.002*np.asarray(u)
def Fa(u,v,o=0.): u,v=np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float)); return H(tx(xb(u)),LPf(yb(u)+.0032+hb(u)*v),.0016+np.asarray(o)+.0092*np.sin(np.pi*np.clip(v*.90+.10,0,1))**.62*np.interp(u,[0,.2,1],[.85,1,.55]))
K2=Kaku(); u=np.linspace(0,1,41); v=np.linspace(0,1,9); K2.lembar('perunggu_sepuh',Fa,u,v,-.0012,.0014,H.luar)
for x in np.linspace(.015,.985,44): K2.pipa('perak',Fa(x+0*v[:9:2],v[:9:2]*.98,.0004),.00062,ns=3)
p=H(tx(xb(u)),LPf(yb(u)),.0030); n=H.n(tx(xb(u)),LPf(yb(u))); gunduk(K2,'garnet',p,n,.0023,.0022,pang=5.,nj=7); gunduk(K2,'perunggu_sepuh',p-n*.0016,n,.0038,.0022,pang=6.,nj=7)
for i in np.linspace(1,39,26).astype(int): s_=u_(np.cross(u_(p[i+1]-p[i-1]),n[i])); K2.pipa('emas',np.array([p[i]-s_*.0026+n[i]*.0024,p[i]+s_*.0026+n[i]*.0024]),.00045,ns=4)
x=np.linspace(.0790,.0965,14); y=np.linspace(.0165,.0150,14); p=H(tx(np.minimum(x,.1)),LPf(y),.0020); gunduk(K2,'perunggu_sepuh',p,H.n(tx(x),LPf(y)),.0070*np.interp(np.linspace(0,1,14),[0,.3,.55,.9,1],[.7,1,.75,.62,.3]),.0080*np.interp(np.linspace(0,1,14),[0,.3,.6,.9,1],[.8,1,.72,.6,.3]))
for dy in(.0042,-.0042): K2.bola('perunggu_sepuh',H(tx(np.array(.0835)),LPf(np.array(.0163+dy)),.0085),.0022,(1,1,1),1)
for n_,m in K2.hasil().items(): K.tambah(f'{q}__{n_}',m); K.tambah(f'{q}__{n_}',cermin([m])[0])
# topeng: satu lembar besi berlapis anyaman, lubang mata setengah bundar di bawah alis
q=H.tahap('topeng',16,[0,-.02,.17]); zg=H(tg,0*tg,0.); z0=lambda x:np.interp(np.abs(x),zg[:,0],zg[:,2])
Fm=lambda x,y,o=0.:(lambda x,y,o:(lambda xx,d:np.stack([x+d[...,0]*o,y,z0(x)-.0035-.010*np.clip((-.02-y)/.115,0,1)**1.5+d[...,1]*o],-1))(x,u_(np.stack([x/.0118,z0(x)/.0156],-1))))(*np.broadcast_arrays(np.asarray(x,float),np.asarray(y,float),np.asarray(o,float)))
sb=[(0,-.1365),(.016,-.1335),(.034,-.1200),(.050,-.0950),(.0630,-.0620),(.0715,-.0300),(.0760,0),(.0790,.0165),(.0790,.0165),(.0695,.0165),(.0695,.0165),(.0688,.0050),(.0630,-.0100),(.0520,-.0195),(.0395,-.0225),(.0270,-.0190),(.0165,-.0105),(.0122,.0020),(.0115,.0165),(.0115,.0165)]
g=halus_garis(sb,5); g=np.vstack([g,g[::-1][:-1]*[-1,1]]); keping_uv(K,f'{q}__topeng_ukir',g,lambda x,y,o=0.:Fm(x,y,o),lambda x,y:UT(np.asarray(x)/.083,(np.asarray(y)+.059)/.075),teb=.0018,h=.0055,luar=lambda Q:Q*[1,0,1],rim=f'{q}__perunggu_sepuh',rr=.0016)
# hidung berongga, kumis, dan bibir
q=H.tahap('hidung',13,[0,-.01,.20]); y=np.linspace(.0240,-.0500,40); e=np.linspace(0,1,40); p=Fm(0*y,y,.0008); p[:,2]=np.maximum(p[:,2],H(0*y,LPf(np.maximum(y,H.Yb)),.0008)[:,2]*(y>H.Yb)); nz=np.array([0,0,1.]); hh=np.interp(e,[0,.15,.5,.85,1],[.0090,.0115,.0165,.0235,.0230]); wh=np.interp(e,[0,.3,.75,.9,1],[.0098,.0102,.0135,.0165,.0160]); fn=gunduk(K,f'{q}__perunggu_sepuh',p,nz,wh,hh,pang=2.5,nj=13); gunduk(K,f'{q}__lembaran',p[2:38]+nz*(hh[2:38]-.0004)[:,None],nz,.0036,.0012,nj=5,uv=lambda a,b:UV['perak'](b,a))
for i in range(6,38,2):
    a=np.linspace(W(16),W(60),6); sq=lambda v:np.abs(v)**(2/2.5)
    for sg in(1,-1): K.pipa(f'{q}__perunggu_sepuh',np.stack([sg*wh[i]*sq(np.cos(a))*1.01,p[i,1]+.0035*np.linspace(-1,.6,6),p[i,2]+hh[i]*sq(np.sin(a))*1.01],1),.0008,ns=4)
for sg in(1,-1): kubah_(K,f'{q}__perunggu_sepuh',Fm(np.array(sg*.0195),np.array(-.047),.002),nz,.0034,.0030,ring=False)
def Fk(a,b,o=0.): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); v=np.clip((1-b)/2,1e-6,1.2); w=.0150+.0150*v**.75; return Fm(a*w,-.0490-.0225*v+.0045*np.abs(a)**2*v,.0015+(.0165-.0060*v)*np.sqrt(np.clip(1-np.abs(a)**2.4,0,1))+np.asarray(o))
K.lembar(f'{q}__perunggu_sepuh',Fk,np.linspace(-1,1,25),np.linspace(-1,1,7),0.,.0016,lambda Q:0*Q+nz)
for a in np.linspace(-.90,.90,17): b=np.linspace(.9,-.98,7); K.pipa(f'{q}__{"perak" if abs(a)<.99 else "emas"}',Fk(a+0*b,b,.0018),.00065,ns=4)
a=np.linspace(-1,1,25); lip=Fm(.0225*a,-.0705-.0135*(1-a**2)**.7,.0012); gunduk(K,f'{q}__perunggu_sepuh',lip,nz,.0036,.0040,nj=7); keping_uv(K,f'{q}__besi_gelap',[(x,y) for x,y in zip(.0205*a,-.0705-.0115*(1-a**2)**.7)]+[(.0205,-.0650),(-.0205,-.0650)],lambda x,y,o=0.:Fm(x,y,.0006+np.asarray(o)),lambda x,y:np.stack([0*x,0*y],-1),teb=.0008,h=.006,luar=lambda Q:0*Q+nz)
# pelindung pipi besar
q=H.tahap('pipi',24,[0,-.15,.02]); K2=Kaku(); sx=lambda z:H.AX*np.clip(1-(np.abs(z)/np.where(z>0,H.AF,H.AB))**2.1,.02,1)**(1/2.1)
def Fp(a,b,o=0.): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); v=np.clip((1-b)/2,1e-6,1.2); zf=np.interp(v,[0,.30,.60,.80,.92,1],[.0800,.0790,.0760,.0700,.0620,.0490]); zb=np.interp(v,[0,.25,.45,.65,.82,.93,1],[-.0480,-.0480,-.0400,-.0220,.0010,.0160,.0300]); z=(zf+zb)/2-a*(zf-zb)/2; g=1-.30*np.clip((v-.45)/.55,0,1)**1.8; x=(sx(z)+.0040)*g; nx=u_(np.stack([x/.0115,z/.0157],-1)); o=np.asarray(o)+0*a; return np.stack([x+nx[...,0]*o,.0090-.176*v+.002*a*0,z+nx[...,1]*o],-1)
lu=lambda Q:Q*[1,0,.6]; G=pelat_tepi(K2,'x',Fp,0.,lu,'timah',nu=19,nv=25,sudut=(.0,.0),teb=.0016,gulung=.0020,jns_gulung='perunggu_sepuh')
for a0,a1,b0,b1,j in((-.86,.86,.50,.94,'naga'),(-.86,.86,-.08,.40,'menari'),(-.80,.80,-.50,-.18,'naga'),(-.72,.72,-.88,-.58,'naga')): kulit_uv(K2,'x__lembaran',potongan(Fp,a0,a1,b0,b1),UV[j],11,11,o=.0019)
for b0 in(.45,-.13,-.54):
    a=np.linspace(-.95,.95,15); alur_(K2,'x__timah',Fp(a,0*a+b0,.0017),lu(Fp(a,0*a+b0,0.)))
    a=np.array([-.88,-.3,.3,.88]); paku(K2,'x__timah',Fp(a,0*a+b0,.0030),lu(Fp(a,0*a+b0,0.)),.0030,.0022)
for sg in(1,-1): b=np.linspace(.96,-.93,21); alur_(K2,'x__timah',Fp(sg*.915+0*b,b,.0017),lu(Fp(sg*.915+0*b,b,0.)),.0024,2)
for zz in(.045,-.020):      # engsel kulit dari tepi kubah
    k=H(np.array(np.arctan2(sx(np.array(zz)),zz)),np.array(.045),.0030); a=-(zz-.016)/.064; p=Fp(np.array(a),np.array(.90),.0030); m_=(k+p)/2+[.0020,0,0]; K2.isi('x__kulit',[Sj.pita(Cs(range(3),np.array([k,m_,p]))(np.linspace(0,2,9)),np.repeat([[0,0,1.]],9,0),.0022,.0080)]); paku(K2,'x__timah',np.array([k+[.0014,0,0],p+[.0014,0,0]]),[[1.,0,0]],.0028,.0020)
Z.bahan('kulit')
for n_,m in K2.hasil().items(): m=m[:4]; K.tambah(n_.replace('x__',q+'__'),m); K.tambah(n_.replace('x__',q+'__'),cermin([m])[0])
# pelindung tengkuk melebar seperti kipas
q=H.tahap('tengkuk',26,[0,-.06,-.14]); WT=W(62)
def Ft(a,b,o=0.): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); v=np.clip((1-b)/2,1e-6,1.2); t=np.pi+WT*a*(1+.05*v); r=H.Re(t)+.0035+np.asarray(o)+.060*v**1.35; return np.stack([r*np.sin(t),.0135-.126*v+.010*v*np.abs(a)**2,r*np.cos(t)],-1)
lu=lambda Q:Q*[1,0,1]+[0,.03,0]; pelat_tepi(K,q,Ft,0.,lu,'timah',nu=37,nv=17,sudut=(.0,.0),teb=.0016,gulung=.0020,jns_gulung='perunggu_sepuh')
kol=[(-.97,-.80),(-.78,-.44),(-.42,-.27),(-.25,.25),(.27,.42),(.44,.78),(.80,.97)]
for i,(a0,a1) in enumerate(kol):
    if i%2==0:
        for b0,b1 in((-.94,-.02),(.02,.94)): kulit_uv(K,f'{q}__lembaran',potongan(Ft,a0,a1,b0,b1),lambda a,b:UV['pita'](b,a),5,9,o=.0019)
    else:
        for b0,b1 in((-.94,-.34),(-.31,.30),(.33,.94)): kulit_uv(K,f'{q}__lembaran',potongan(Ft,a0,a1,b0,b1),UV['naga'],9,7,o=.0019)
for a in(-.79,-.43,-.26,.26,.43,.79): b=np.linspace(-.95,.95,13); K.pipa(f'{q}__timah',Ft(a+0*b,b,.0022),.0013,ns=5); paku(K,f'{q}__timah',Ft(np.array([a,a,a]),np.array([-.85,0,.85]),.0030),lu(Ft(np.array([a,a,a]),np.array([-.85,0,.85]),0.)),.0030,.0022)
for t_ in(W(150),W(210)): p=np.array([H(t_,.045,.0030),H(t_,.0,.0046),Ft((t_-np.pi)/WT,.84,.0032)]); K.isi(f'{q}__kulit',[Sj.pita(p,np.repeat([[np.cos(t_),0,-np.sin(t_)]],3,0),.0022,.0080)])
H.tali_dagu(z=.020)
# ================= tombak dan perisai =================
T=Kaku(); tombak_lengkap(T,-1.10,1.00,.30,.0125,'tombak',bentuk=((0,.16,.30,.46,.84,1),(.0080,.0088,.0140,.0200,.0115,.0006)),besi='baja'); Z.bahan('baja')
S=Kaku(); RS=.457; cb=.030; dl,bl=perisai_lingkar(S,RS,cb,TK=.009,tepi='perunggu_sepuh',rt=.0048,paku_pegang=False); papan_hemat(S,RS,cb,.009); zf=lambda r:-cb*(np.asarray(r)/RS)**2; lz=lambda Q:0*Q+[0,0,1.]; Fz=lambda x,y,o=0.:(lambda x,y,o:np.stack([x,y,zf(np.hypot(x,y))+o],-1))(*np.broadcast_arrays(np.asarray(x,float),np.asarray(y,float),np.asarray(o,float)))
def tempel(garis,c,rot,uv,w,h,teb=.0022,hh=.012,rim=True,nm='perisai__ukir_perisai'):      # garis dalam meter di sekitar titik nol, diputar rot derajat, dipasang di c
    cr,sr=np.cos(W(rot)),np.sin(W(rot)); F=lambda x,y,o=0.:Fz(c[0]+np.asarray(x)*cr-np.asarray(y)*sr,c[1]+np.asarray(x)*sr+np.asarray(y)*cr,.0008+np.asarray(o)); keping_uv(S,nm,garis,F,lambda x,y:uv(np.asarray(x)/(w/2),np.asarray(y)/(h/2)),teb=teb,h=hh,luar=lz,rim='perisai__perunggu_sepuh' if rim else None,rr=.0011); return F
pal=lambda L,h:[(-L/2,-h*.15),(0,-h/2),(L/2,-h*.15),(L/2,h*.15),(0,h/2),(-L/2,h*.15)]
n3=np.array([0,0,1.])
for y in(.213,-.222): tempel(pal(.410,.054),(0,y),0,UP['palang'],.410,.056); kubah_(S,'perisai__perunggu_sepuh',Fz(0.,y,.0028),n3,.0195,.0130,nm2='perisai__besi_gelap')
tempel(pal(.190,.026),(0,-.333),0,lambda a,b:UP['palang'](np.asarray(a)*.46,np.asarray(b)*.46),.190,.026); kubah_(S,'perisai__perunggu_sepuh',Fz(0.,-.333,.0028),n3,.0095,.0080,nm2='perisai__besi_gelap')
for x in(.067,-.067): kubah_(S,'perisai__perunggu_sepuh',Fz(x,.313,.0006),n3,.0215,.0150,nm2='perisai__perunggu_sepuh')
for k in range(12):
    a=W(30*k); c=(RS-.030)*np.array([np.sin(a),np.cos(a)]); tempel([(-.0185,-.0235),(.0185,-.0235),(.0185,.0235),(-.0185,.0235)],c,-30*k,UP['kotak'],.040,.050)
    a=W(30*k+15+(1.5 if k%2 else -1.5)); d=np.array([np.sin(a),np.cos(a)]); r=np.linspace(RS+.002,RS-.047,16); p=Fz(d[0]*r,d[1]*r,.0006); e=np.linspace(0,1,16); gunduk(S,'perisai__perunggu_sepuh',p,n3,.0075*np.interp(e,[0,.25,.45,.65,.85,1],[.75,.95,.55,.95,.60,.25]),.0062*np.interp(e,[0,.25,.45,.65,.9,1],[1.1,1,.7,1,.6,.3]),nj=8); [S.bola('perisai__garnet',Fz(d[0]*r[10]+sg*d[1]*.0036,d[1]*r[10]-sg*d[0]*.0036,.0058),.0015,(1,1,1),1) for sg in(1,-1)]
bu=halus_garis([(-.070,.004),(-.066,.040),(-.046,.066),(-.018,.082),(.010,.085),(.010,.085),(.080,.082),(.080,.082),(.070,.056),(.083,.036),(.083,.036),(.072,.020),(.080,-.004),(.080,-.004),(.050,.004),(.016,.010),(.014,.004),(.020,-.006),(.030,-.020),(.018,-.034),(.000,-.022),(-.016,-.004),(-.030,.010),(-.042,.010),(-.038,-.010),(-.038,-.010),(-.022,-.022),(-.034,-.034),(-.050,-.050),(-.052,-.066),(-.040,-.070),(-.036,-.060),(-.030,-.052),(-.024,-.066),(-.034,-.082),(-.054,-.084),(-.070,-.068),(-.078,-.036),(-.076,-.012)],5)
tempel(bu,(.246,.002),0,UP['burung'],.168,.176); F=Fz; a=np.linspace(0,5.5*np.pi,50); rr=np.linspace(.0230,.004,50); S.pipa('perisai__perunggu_sepuh',Fz(.264+rr*np.cos(a),-.038+rr*np.sin(a),.0030),.0026,ns=6)
na_=halus_garis([(-.118,.012),(-.118,.012),(-.098,.010),(-.082,.022),(-.060,.022),(-.046,.014),(-.034,.022),(-.018,.018),(-.006,.026),(.010,.020),(.024,.024),(.040,.016),(.056,.019),(.072,.010),(.092,.006),(.116,.013),(.116,.013),(.100,.000),(.116,-.011),(.116,-.011),(.092,-.007),(.072,-.014),(.056,-.022),(.040,-.018),(.024,-.027),(.008,-.022),(-.008,-.028),(-.022,-.022),(-.040,-.026),(-.054,-.018),(-.070,-.014),(-.090,-.006),(-.112,-.014),(-.112,-.014),(-.098,.002),(-.118,.012)],4)
tempel(na_,(-.246,.006),-46,UP['naga'],.240,.074)
# tonjolan besi berkepala binatang, pinggiran berukir dengan lima kubah
ru=.072; rf=.104; a=np.linspace(0,2*np.pi,97)
bubut(S,'perisai__perunggu_sepuh',np.array([-.002,.0030,.0046,.0046,.0030]),np.array([rf*1.0,rf*1.0,rf*.97,ru*.9,ru*.88]),72,R=np.array([[1.,0,0],[0,0,-1.],[0,1.,0]]))
for k in range(5):
    a0=2*np.pi*k/5; G=lambda u,v,o=0.,a0=a0:(lambda t,r,o:np.stack([r*np.sin(t),r*np.cos(t),.0046+o],-1))(*np.broadcast_arrays(a0+(np.asarray(u)+1)*np.pi/5,(ru+rf)/2+np.asarray(v)*(rf-ru)*.46,np.asarray(o))); kulit_uv(S,'perisai__ukir_perisai',G,UP['flensa'],17,4,o=.0003); t=a0+np.pi/5; kubah_(S,'perisai__perunggu_sepuh',np.array([.0885*np.sin(t),.0885*np.cos(t),.0046]),n3,.0155,.0115,nm2='perisai__besi_gelap')
pr=np.array([(1.,.0046),(1.,.030),(.965,.0345),(.90,.044),(.74,.056),(.50,.064),(.26,.067)]); Pz=lambda v:(np.interp(v,np.linspace(0,1,7),pr[:,0])*ru,np.interp(v,np.linspace(0,1,7),pr[:,1]))
bubut(S,'perisai__besi_gelap',pr[:,1][::-1],pr[:,0][::-1]*ru,64,R=np.array([[1.,0,0],[0,0,-1.],[0,1.,0]])); bubut(S,'perisai__perunggu_sepuh',np.array([.066,.069,.0700,.0840,.0850,.0905,.0910,.0905])[::-1],np.array([.024,.024,.0100,.0085,.0205,.0205,.019,.0002])[::-1],40,R=np.array([[1.,0,0],[0,0,-1.],[0,1.,0]])); bubut(S,'perisai__garnet',np.array([.0912,.0900]),np.array([.0002,.0120]),24,R=np.array([[1.,0,0],[0,0,-1.],[0,1.,0]]))
for k in range(7):
    a0=2*np.pi*k/7; G=lambda u,v,o=0.,a0=a0:(lambda t,q,o:(lambda r,z:np.stack([(r+o)*np.sin(t),(r+o)*np.cos(t),z+o*.6],-1))(*Pz(q)))(*np.broadcast_arrays(a0+np.asarray(u)*np.pi/7,.03+(np.asarray(v)+1)/2*.30,np.asarray(o))); kulit_uv(S,'perisai__ukir_perisai',G,lambda a,b:UP['umbo'](a,-1+(np.asarray(b)+1)*.34),9,5,o=.0006)
    for r0,r1,sg in((.930,.48,0),(.27,.70,.5)):
        t=a0+2*np.pi/7*sg; q=np.linspace(0,1,14); r=(r0+(r1-r0)*q)*ru; z=np.interp(-r,-pr[1:,0]*ru,pr[1:,1]); d=np.array([np.sin(t),np.cos(t)]); p=np.stack([d[0]*r,d[1]*r,z],1); tt=np.gradient(p,axis=0); nn=u_(np.cross(np.array([d[1],-d[0],0.]),tt)); nn*=np.sign(nn[:,2:]); gunduk(S,'perisai__perunggu_sepuh',p,nn,.0072*np.interp(q,[0,.3,.6,1],[.8,1.,.7,.3]),.0036,nj=7); [S.bola('perisai__garnet',p[5]+nn[5]*.0034+np.array([d[1],-d[0],0.])*sg2*.0030,.0013,(1,1,1),1) for sg2 in(1,-1)]
hitung(Z,40,T=T,S=S); Z.ikut=dict(janggut='helm')
Z.selesai(['celana','lilit','sepatu','tunik','rantai','kirab','sabuk','pedang','tas','helm','tombak','perisai'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0125,titik=(-.41,-.52,.215),lantai=-1.112),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=[0,0,-.046],r=.0098))
