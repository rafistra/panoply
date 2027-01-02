# Prajurit zeni serbu Soviet sekitar 1943 dengan pelindung dada baja SN-42, helm SSh-40, dan PPSh-41
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/eastern/kit.py').read(),'eastern/kit.py','exec'))
Z=Zirah('sn42'); K=Z.K
Z.bahan('besi','besi_gelap','besi_tempa','linen','sol','kulit_sabuk','tali_kulit',bot_hitam='kulit #201d1d',baja_hijau=dict(jenis='anyam',tekstur='steel',ubin=.15,kuat=.35,warna='#56603f',logam=.25,kasar=.62,dua=True),cat_helm=dict(jenis='anyam',tekstur='steel',ubin=.15,kuat=.35,warna='#4a5336',logam=.25,kasar=.62,dua=True),kanvas='linen #8d8058',katun='linen #7c7048',kayu_popor=dict(jenis='polos',warna='#7a4a26',kasar=.48),baja_hitam=dict(jenis='polos',warna='#2b2c30',logam=.85,kasar=.42),samaran=dict(jenis='ubin',peta='camo.jpg',kasar=.93,dua=True),kantong='linen #6c6442')
import os; AS=os.path.join(os.getcwd(),'assets/site/armours',Z.id)+'/'; os.makedirs(AS,exist_ok=True)

rg=np.random.default_rng(42); im=kanvas(640,640,'#8b8a58')
for i in range(15):
    cx,cy=rg.uniform(0,1,2); r=rg.uniform(.06,.115); a=np.linspace(0,2*np.pi,60)[:-1]; rr=r*(1+.38*np.sin(a*3+rg.uniform(0,6))+.26*np.sin(a*5+rg.uniform(0,6))+.14*np.sin(a*8+rg.uniform(0,6)))
    for ox in(-1,0,1):
        for oy in(-1,0,1):
            if -.25<cx+ox<1.25 and -.25<cy+oy<1.25: poli(im,np.stack([cx+ox+rr*np.cos(a)*1.25,cy+oy+rr*np.sin(a)],1).tolist(),'#5d4029')
simpan_cat(im,AS+'camo.jpg',aus=.25)
def cetak(nm): m=Z.J[nm]; V=np.asarray(m[0]); uv=np.stack([(V[:,0]*.80+V[:,2]*.62)/.62+.10*np.sin(V[:,1]*9),V[:,1]/.62+.08*np.sin(V[:,0]*11)],1); Z.J[nm]=tuple(m[:3])+(uv,)+tuple(m[4:])
Z.celana('celana','samaran',bawah=-1.42,prof=((-.72,.014),(-.95,.026),(-1.10,.026),(-1.24,.018),(-1.42,.003)),gombrong=.006); cetak('celana__samaran')
Z.sepatu('bot','bot_hitam',tinggi=.270,tepi='bot_hitam',longgar=.003)
Z.baju('samaran','samaran',hem=-.860,lengan=ALL-.008,tebal=.0060,longgar=.008,lengan_prof=[(0,.008),(.25,.014),(.42,.010),(ALL,.001)],kibar=.022,lipat=.018,leher=-.100,ikat=-.600,cekik=.010); cetak('samaran__samaran')
Z.sabuk('sabuk','kulit_sabuk',y=-.640,w=.0200,logam='besi_tempa',ujung=0)
def kantong(t,w,h,d_,nm='sabuk',bundar_=False):
    p=Z.Sb(W(t),0.,.0)+[0,-.030,0]; n_=u_(p*[1,0,1]-[0,0,Z.CZ]); R_=np.stack([np.cross([0,1.,0],n_),[0,1.,0],n_],1); q=Kaku(); y=np.linspace(-1,1,13); q.loft(f'{nm}__kantong',y*h,0.,w*(np.sqrt(np.clip(1-y**2,.02,1)) if bundar_ else 1-.06*np.abs(y)**4),d_*(1-.10*np.abs(y)**6),nj=20,pang=5.); q.isi(f'{nm}__kanvas',[Sj.pita(np.array([[0,h*.95,d_*.3],[0,h*.7,d_+.001],[0,-h*.1,d_+.0016]]),np.repeat([[1.,0,0]],3,0),.0018,w*.5 if bundar_ else w*.95)]); q.bola(f'{nm}__besi_tempa',[0,-h*.0,d_+.0030],.0048,(1,1,.6),1); [K.tambah(n,(np.asarray(m[0])@R_.T+p+n_*(d_+.004),np.asarray(m[1])@R_.T)+tuple(m[2:])) for n,m in q.hasil().items()]
kantong(-112,.078,.082,.026,bundar_=True); kantong(112,.040,.050,.022); kantong(138,.040,.050,.022)
T=TabungBadan(np.minimum(Z.B,.2),Z.lo,Z.h,Z.CZ,-.86,-.150,.010,None,None,halus=(4.,4.)); Y0=-.560
LW=lambda y:np.interp(y,[-.60,-.545,-.47,-.40,-.34,-.28,-.22,-.15],[.150,.172,.180,.168,.146,.132,.124,.112])
def F(a,b): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); yt=np.interp(a,[-1,-.80,-.55,-.30,0,.25,.42,.58,.75,.88,1],[-.275,-.248,-.236,-.236,-.240,-.226,-.200,-.172,-.156,-.158,-.185]); yb=Y0-.008*(1-a**2); y=yb+(yt-yb)*(b+1)/2; x=a*(LW(y)-.018*np.clip(a,0,1)**4*np.exp(-((y+.33)/.06)**2)); r0=.150; t=np.arcsin(np.clip(x/.205,-.97,.97)); r=T.r(t,np.clip(y,-.60,-.19)); z=r*np.cos(t)+.010*np.clip(np.cos(t*1.3),0,1)*np.exp(-((y+.42)/.12)**2)-np.clip(y+.215,0,1)**1.5*3.2*np.clip(a,0,1); k=np.clip(r*np.sin(t),-.5,.5); return np.stack([x*.35+k*.65,y,T.CZ+z],-1)
G=pelat_tepi(K,'zirah',F,0.,T.luar,'baja_hijau',nu=57,nv=41,sudut=(.06,.06),teb=.0022,gulung=.0026)
T2=TabungBadan(np.minimum(Z.B,.2),Z.lo,Z.h,Z.CZ,-.86,-.50,.0065,None,None,halus=(4.,4.)); 
def F2(a,b): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); v=(1-b)/2; y=-.545-.225*v; w=np.interp(v,[0,.15,.45,.70,.88,1],[.132,.142,.140,.110,.066,.040]); x=a*w; t=np.arcsin(np.clip(x/.20,-.97,.97)); r=T2.r(t,y); return np.stack([x*.35+.65*r*np.sin(t),y,T2.CZ+r*np.cos(t)+.004*(1-a**2)],-1)
G2=pelat_tepi(K,'zirah',F2,0.,T2.luar,'baja_hijau',nu=33,nv=25,sudut=(.10,.14),teb=.0022,gulung=.0024)
lr=lambda q:u_(T.luar(q)); ps=lambda a,b,o:(lambda q:q+lr(q)*o)(G(np.asarray(a,float),np.asarray(b,float)))
a=np.linspace(-.93,.93,33); K.isi('zirah__kanvas',[Sj.pita(np.stack([G2(x,.66)+u_(T2.luar(G2(np.array([x]),np.array([.66]))))[0]*.0036 for x in a*.96]),np.repeat([[0,1.,0]],33,0),.0018,.0170)])
for x in(-.50,.50): p=np.concatenate([ps([x*.82]*3,[-.72,-.82,-.90],.0040),G2(np.array([x]*3),np.array([.60,.40,.22]))+u_(T2.luar(G2(np.array([x]*3),np.array([.60,.40,.22]))))*.0050]); K.isi('zirah__katun',[Sj.pita(p,np.repeat([[1.,0,0]],len(p),0),.0022,.0140)]); [paku(K,'zirah__baja_hijau',q[None]+lr(q[None])*.0012+[[d,0,0]],lr(q[None]),.0042,.0026) for q in(p[0],p[-1]) for d in(-.0065,.0065)]
for x,y in((-.34,.02),(-.24,.02),(.24,.02),(.34,.02),(0,-.66)): q=ps([x],[y],.0022); paku(K,'zirah__baja_hijau',q,lr(q),.0060,.0030)
q=ps([0,0,0],[-.84,-.93,-.99],.0040); K.pipa('zirah__besi_tempa',q,.0034,ns=7); K.pipa('zirah__besi_tempa',q[1]+np.array([[-.012,0,.001],[.012,0,.001]]),.0024,ns=6)
a=np.linspace(-.92,.97,45); p=G(a,0*a+1); K.pipa('zirah__katun',p-lr(p)*.0060+[0,.002,0],.0085*np.interp(a,[-.92,-.8,.8,.97],[.4,1,1,.4]),ns=10)
pL=G(np.array([.80]),np.array([.97]))[0]; pR=G(np.array([-.97]),np.array([-.86]))[0]; pQ=G(np.array([.97]),np.array([-.86]))[0]; pU=G(np.array([-.86]),np.array([.90]))[0]
Z.tali_badan('zirah','katun',[pL-[0,0,.004],[.105,-.140,-.03],[.060,-.300,-.13],[-.060,-.470,-.13],[-.165,-.545,-.02],pR-[0,0,.006]],w=.0190,teb=.0026,n=90); Z.tali_badan('zirah','katun',[pU-[0,0,.004],[-.110,-.145,-.03],[-.060,-.300,-.13],[.060,-.470,-.13],[.165,-.545,-.02],pQ-[0,0,.006]],w=.0190,teb=.0026,off=.0042,n=90)
Z.tudung('tudung','samaran',rb=.150,atas=-.094,muka=((0,.3),(.01,.01)),tebal=.0080,n=9000); cetak('tudung__samaran')
H=Helm(Z,AX=.1120,AF=.1280,AB=.1300,Yb=.022,Yt=.170,profil=[(0,1),(.18,.985),(.40,.905),(.62,.745),(.82,.50),(.95,.24),(1,.04)],rim=lambda t:.006*np.clip(np.cos(t),0,1)**2)
H.kubah('cat_helm',gulung=0); H.pinggiran('cat_helm',lebar=lambda t:.007+.016*np.clip(np.cos(t),0,1)**4+.003*np.clip(-np.cos(t),0,1),turun=lambda t,v:(1.5-1.0*np.clip(np.cos(t),0,1)**3)*v,gulung=.0016,nv=7); a=W(np.array([30,90,150,210,270,330.])); paku(K,'kabuto_kubah__cat_helm',H(a,.16+0*a,.0014),H.n(a,.16+0*a),.0052,.0024); H.tali_dagu('kanvas')
T_=Kaku(); LG=1.
T_.loft('ppsh__kayu_popor',[-.345,-.340,-.28,-.20,-.13,-.075,-.045,.02,.10,.155],[.060,.060,.050,.034,.014,.002,0,.004,.008,.006],[.046,.049,.046,.036,.024,.0190,.0190,.022,.024,.018],[.0165,.0185,.0190,.0185,.0165,.0155,.0155,.0190,.0200,.0170],nj=18,pang=2.8); xl=-.016
tongkat(T_,'ppsh',.0,.27,.0165,bahan='baja_hitam'); T_.loft('ppsh__baja_hitam',[-.050,-.046,.22,.235,.250,.475,.505,.507],xl,[.012,.0165,.0165,.0165,.0160,.0160,.0100,.0040],[.0125,.0170,.0170,.0170,.0150,.0150,.0100,.0040],nj=16,pang=3.)
for y in np.arange(.275,.46,.042): [T_.loft('ppsh__besi_gelap',[y,y+.004,y+.024,y+.028],xl,[.0040,.0062,.0062,.0040],[.0158,.0158,.0158,.0158],nj=10)]
T_.loft('ppsh__baja_hitam',[.145,.150,.195,.200],.030,[.030,.032,.032,.030],[.0160,.0175,.0175,.0160],nj=12,pang=4.); a_=np.array([[1.,0,0],[0,0,1.],[0,-1.,0]]).T; bubut(T_,'ppsh__baja_hitam',[-.0265,-.0260,-.0220,.0220,.0260,.0265],[.0004,.066,.072,.072,.066,.0004],44,R=a_,T=np.array([.088,.172,0])); [T_.pipa('ppsh__besi_gelap',np.array([.088,.172,sg*.0268])+r*np.stack([np.cos(np.linspace(0,2*np.pi,33)[:-1]),np.sin(np.linspace(0,2*np.pi,33)[:-1]),0*np.linspace(0,1,32)],1),.0014,True,ns=5) for sg in(1,-1) for r in(.050,.026)]
T_.pipa('ppsh__baja_hitam',np.array([[.018,-.030,0],[.046,-.020,0],[.050,.020,0],[.046,.060,0],[.022,.068,0]]),.0030,ns=6); T_.pipa('ppsh__baja_hitam',np.array([[.016,.012,0],[.030,.008,0],[.040,.014,0]]),.0028,ns=6); T_.loft('ppsh__baja_hitam',[.055,.060,.072,.076],xl-.022,[.006,.009,.009,.004],[.007,.008,.008,.006],nj=8); T_.loft('ppsh__baja_hitam',[.455,.458,.466,.468],xl-.020,[.006,.011,.010,.004],.0022,nj=8)
Z.ikut=dict(tudung='samaran'); pr=u_(np.array([.80,.52,.30])); gk=np.array([-.175,-.520,.245]); mt=np.array([.25,-1.,.25])
Z.selesai(['celana','bot','samaran','sabuk','zirah','helm','ppsh'],'helm',kanan=dict(K=T_,grup='ppsh',nama='ppsh',r=.0165,titik=gk.tolist(),poros=pr.tolist(),mata=mt.tolist(),dua_tangan=dict(r=.0165,nama='ppsh_kiri',titik=(gk+pr*.30).tolist(),poros=pr.tolist())))
