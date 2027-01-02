# Legiuner di Dura-Europos tahun 256: baju rantai bertepi perunggu, helm bertulang silang, spatha, scutum bergambar dari Menara 19
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/roman/kit.py').read(),'roman/kit.py','exec'))
Z=Zirah('duraeuropos'); K=Z.K
Z.bahan('besi','besi_tempa','besi_gelap','besi_terang','perunggu','perunggu_terang','linen','linen_cawat','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','kayu_gagang','kayu','kayu_perisai','tali_pegangan','tepi_perisai','kulit','tepi_sepatu','kuningan','tulang_gagang','gelap','rantai',rantai_kuning='rantai #b08a48',wol_celana='wol_halus #5d4a3c',wol_tunik='wol_halus #e4dcc6',ungu='pita #5d2c52',kulit_bot='kulit #432d1f',sabuk_merah='kulit #86392a',selempang_='kulit #8a2f26',sarung_merah='kulit #6e2420',kulit_mentah='kulit #c8ad80',muka=dict(jenis='ubin',peta='shield.jpg',kasar=.6))
Z.sepatu_tali('bot','kulit_bot',tinggi=.120)
Z.celana('celana','wol_celana',gombrong=.0)
Z.tunika(hem=-1.095,lengan=.505,lengan_prof=[(0,.005),(.20,.008),(.38,.006),(.505,.003)],tepi='ungu',tepi_w=.040,tepi_di=('lengan',))
Z.clavi('tunik__wol_tunik','ungu',x=.088,w=.030)
Z.hamata('rantai',hem=-.780,lengan=.170,tepi='rantai_kuning',tepi_w=.012,tepi_di=('hem','lengan','leher'))
Z.cingulum('sabuk','sabuk_merah','perunggu_terang',y=-.605,w=.0200,n=0,tali=0,ring=True); [ekor_sabuk(Z,'sabuk','sabuk_merah',sg*9,sg*62,-.605,sag=.055,w=.0115) for sg in(1,-1)]
LB=.695; KP=Kaku(); g=sarung_pedang(KP,LB,[(0,.0330),(.25,.0290),(.9,.0265),(1,.0240)],kulit='sarung_merah',logam='perunggu_terang',gelang=(.09,.27),ujung=.016,mulut=.022,nm='pedang',pang=3.,gelang_h=.005,cincin=False); bubut(KP,'pedang__perunggu_terang',[-.0125,-.0120,-.0070,0,.0070,.0120,.0125],[.0003,.020,.0300,.0312,.0300,.020,.0003],32,R=np.stack([[1.,0,0],[0,0,1.],[0,-1.,0]],1),T=[0,LB+.020,0]); e=np.linspace(-1,1,13); KP.isi('pedang__perunggu',[Sj.pita(np.stack([0*e,.180+.090*e,.0120+.0050*np.sqrt(np.clip(1-e**8,0,1))],1),np.repeat([[1.,0,0]],13,0),.0030,.0055)])
gagang_sarung(KP,'pedang__kayu_gagang',GP=0.062); palang_pedang(KP,'pedang__kayu_gagang',.014,L=.040,h=.0110,t=.0150); bonggol(KP,'pedang__kayu_gagang',-.058,'bola',r=.0235)
Z.telamon(KP,g,w=.0400,nm_tali='selempang',bahan='selempang_',pit=(70,78),yaw=(-8,0)); c,n_=titik_tali(Z,'selempang__',-.340); cakram_di(K,'selempang__perunggu_terang',c,n_,.0350)
lg='perunggu_terang'; H=helm_galea(Z,'besi_terang',lg,jenis='polos',leher=.060,turun=.088,alis=False,bos=False,silang=False,jambul_duduk=None,Yt=.172,pipi=PIPI_LEBAR,panjang=.140,dahi=False,rusuk=2,miring=.42); H.palang_silang('besi',w=.0075,f0=.12,teb=.0120,nm='rusuk'); H.dahi_penahan(lg,f=.085,lebar=.050,sudut=78,naik=.10)
T=Kaku(); b_=hasta(T,L=2.10,mata=.20,r=.0110)
c=Cat(.86,1.06,'#a2332a',px=1300); hitam,kuning,abu,putih,merah,hijau='#1f1a18','#cf9f3c','#8f918c','#ece6d4','#a2332a','#4f6f3c'; X_,Y_=.290,.295
R_=lambda d,w:c.poli([(-X_+d,-Y_+d),(X_-d,-Y_+d),(X_-d,Y_-d),(-X_+d,Y_-d)],w); Gk=lambda d,w,t:c.garis([(-X_+d,-Y_+d),(X_-d,-Y_+d),(X_-d,Y_-d),(-X_+d,Y_-d),(-X_+d,-Y_+d)],w,t)
def keliling(d,jarak):      # titik-titik di sepanjang pita persegi, dengan arah jalan dan arah ke luar
    a,b=X_-d,Y_-d; o=[]
    for (x0,y0),(x1,y1),n_ in(((-a,-b),(a,-b),(0,-1)),((a,-b),(a,b),(1,0)),((a,b),(-a,b),(0,1)),((-a,b),(-a,-b),(-1,0))): L=np.hypot(x1-x0,y1-y0); m=int(round(L/jarak)); o+=[(np.array([x0+(x1-x0)*(i+.5)/m,y0+(y1-y0)*(i+.5)/m]),np.array([x1-x0,y1-y0])/L,np.array(n_,float)) for i in range(m)]
    return o
R_(0,abu); [Gk(d,putih,.003) for d in(.006,.014)]; R_(.020,kuning); R_(.030,hitam); R_(.057,kuning); R_(.079,hitam); R_(.099,kuning); R_(.110,hitam); R_(.125,abu); [Gk(d,putih,.003) for d in(.133,.150)]; R_(.165,merah)
for i,(p,t,n_) in enumerate(keliling(.0435,.0270)):      # palmet dan daun
    w=(hijau,kuning,merah)[i%3]; [c.poli([p-n_*.011,p+t*s_*.006-n_*.002,p+t*s_*.009+n_*.010,p+t*s_*.002+n_*.003],w) for s_ in(1,-1)]; c.poli([p-n_*.011,p+t*.003,p+n_*.0125,p-t*.003],w)
for p,t,n_ in keliling(.089,.0200): e=np.linspace(-1,1,15); c.garis([p+t*x*.0105+n_*.0062*np.sin(x*np.pi) for x in e],putih,.0040); c.bulat(p+t*.0105,.0028,merah); c.bulat(p-t*.0105,.0028,merah)
for d,r in((.0435,.0125),(.089,.0095)):
    for sx in(1,-1):
        for sy in(1,-1): q=np.array([sx*(X_-d),sy*(Y_-d)]); [c.bulat(q+r*.62*np.array([np.cos(a),np.sin(a)]),r*.48,'#c24a38') for a in np.arange(4)*np.pi/2+np.pi/4]; c.bulat(q,r*.34,kuning)
for p,t,n_ in keliling(-.016,.0580):
    e=np.linspace(0,1,15)
    if abs(n_[0])>0: c.garis([p+t*(.0090*(1-.75*x)*np.cos(x*7)+.010)+n_*(.0090*(1-.75*x)*np.sin(x*7)) for x in e],kuning,.0030); c.garis([p-t*.026,p-t*.010-n_*.006,p+t*.019],kuning,.0026)
for sx in(1,-1):
    for sy in(1,-1): [c.garis([np.array([sx*(X_+.030+a),sy*(Y_+.030+b)])+.0125*(1-.8*x)*np.array([np.cos(x*8+h),np.sin(x*8+h)]) for x in np.linspace(0,1,15)],kuning,.0034) for a,b,h in((-.014,-.014,0),(.014,-.014,1.6),(-.014,.014,3.1),(.014,.014,4.7))]
ck,ct='#d9ab45','#8a4a25'; ya=.405      # elang di atas bola
c.sayap((.012,ya-.018),ck,L=.100,arah=1,atas=1,n=5,sela=ct); c.sayap((-.012,ya-.018),ck,L=.100,arah=-1,atas=1,n=5,sela=ct); c.poli([(-.017,ya+.006),(0,ya+.026),(.017,ya+.006),(.011,ya-.028),(-.011,ya-.028)],ck,ct,.002); c.poli([(-.011,ya-.028),(.011,ya-.028),(.015,ya-.048),(-.015,ya-.048)],ck,ct,.002); c.bulat((.004,ya+.034),.0105,ck,ct,.002); c.poli([(.012,ya+.040),(.024,ya+.033),(.013,ya+.030)],ct); c.daun((0,ya+.050),.013,hijau,n=10,lb=.006,pj=.012,buka=20); c.bulat((0,ya-.058),.011,ck,ct,.002)
for sg in(1,-1):      # Victoria terbang membawa karangan daun
    x0=sg*.205; Pt=lambda L:[(x0+sg*a,ya-.012+b) for a,b in L]; c.sayap((x0+sg*.014,ya+.020),'#c08c3a',L=.072,arah=sg,atas=1,n=4,sela=ct,sk=.9); c.poli(Pt([(-.012,.036),(.014,.038),(.016,.008),(.046,-.040),(.066,-.066),(.030,-.060),(.004,-.052),(-.012,-.004)]),ck,ct,.0025); [c.garis(Pt([(.004+.006*i,.006),(.020+.012*i,-.052)]),ct,.0020) for i in range(3)]; c.bulat((x0,ya+.040),.0125,ck,ct,.002); c.garis(Pt([(-.010,.030),(-.042,.040),(-.066,.056)]),ck,.0080); c.daun((x0-sg*.078,ya+.050),.0135,hijau,n=10,lb=.006,pj=.012,buka=20)
yl=-.410; kl='#dcc063'; L_=lambda P:[(x,yl+y) for x,y in P]      # singa berjalan ke kiri di antara dua roset
c.poli(L_([(-.060,.030),(-.010,.036),(.050,.032),(.082,.026),(.090,.000),(.080,-.016),(.050,-.006),(-.020,-.012),(-.062,-.014)]),kl,ct,.0025); [c.poli(L_([(x,-.004),(x+.022,-.004),(x+.016+d,-.040),(x+.018+d,-.062),(x-.004+d,-.062),(x+.000+d,-.040)]),kl,ct,.0025) for x,d in((-.066,-.016),(-.040,.010),(.050,-.010),(.066,.014))]; c.bulat((-.078,yl+.030),.034,'#b97d34',ct,.002); [c.poli([(-.078+.030*np.cos(a-.2),yl+.030+.030*np.sin(a-.2)),(-.078+.045*np.cos(a),yl+.030+.045*np.sin(a)),(-.078+.030*np.cos(a+.2),yl+.030+.030*np.sin(a+.2))],'#b97d34') for a in np.arange(14)*2*np.pi/14]; c.bulat((-.078,yl+.028),.020,kl); [c.bulat((-.078+s_*.008,yl+.034),.0030,hitam) for s_ in(1,-1)]; c.poli(L_([(-.083,.026),(-.073,.026),(-.078,.018)]),ct); c.garis(L_([(-.086,.013),(-.078,.016),(-.070,.013)]),ct,.0024); c.garis(L_([(.088,.016),(.112,.030),(.118,.056),(.106,.066)]),kl,.0070); c.bulat((.106,yl+.066),.008,'#b97d34')
for sg in(1,-1): q=np.array([sg*.205,yl]); [c.poli([q+.010*np.array([np.cos(a-.5),np.sin(a-.5)]),q+.034*np.array([np.cos(a-.24),np.sin(a-.24)]),q+.041*np.array([np.cos(a),np.sin(a)]),q+.034*np.array([np.cos(a+.24),np.sin(a+.24)]),q+.010*np.array([np.cos(a+.5),np.sin(a+.5)])],kuning) for a in np.arange(8)*np.pi/4]; [c.bulat(q+.036*np.array([np.cos(a),np.sin(a)]),.0062,'#3e5f86') for a in np.arange(8)*np.pi/4]; c.bulat(q,.0085,merah)
c.bingkai(.014,.012,'#dfc455'); c.simpan(AS(Z)+'shield.jpg')
S=Kaku(); SP=scutum(.66,1.06,.230,'persegi',w=None); qp=perisai_siap(S,SP,muka='muka',dalam='kayu_perisai',tepi='kulit_mentah',TK=.0060); umbo(S,SP,'perunggu',r=.060,h=.056,kotak=(.090,.110),paku_=4)
F=titik_muka(SP); xe=.315
for sx in(1,-1):
    for sy in(1,-1): U,V_=np.linspace(0,1,7),np.linspace(0,1,7); S.lembar('perisai__kulit_mentah',lambda a,b,sx=sx,sy=sy:(lambda a,b:F(sx*(xe-.040*a),sy*(.520-.040*b),.0008))(*KET(a,b)),U,V_,0.,.0014,lambda Q:0*Q+[0,0,1.])
Z.selesai(['bot','celana','tunik','rantai','sabuk','selempang','helm','pedang','tombak','perisai'],'pedang',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0110,titik=(-.40,-.52,.215),lantai=b_),perisai=qp)
