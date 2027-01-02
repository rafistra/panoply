# Kapten perang Asante, Kumasi, Mei 1817, menurut gambar dan uraian Bowdich (1819); saksi kedua Dupuis (1824)
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/africa/kit.py').read(),'africa/kit.py','exec'))
Z=Zirah('asante'); K=Z.K
Z.bahan('besi','besi_gelap','kuningan','emas','tali_kulit',celana='katun #e6ddc8',bot='kulit #5c2024',rompi='wol #8c2a22',rantai_besi='besi #6d757c',j_kuning='kulit #c09a3e',j_biru='kulit #6a8fa8',j_biru2='kulit #2f4a72',j_ungu='kulit #5e3e66',j_hijau='kulit #3f6444',j_merah='kulit #96342a',j_putih='kulit #d8ceb4',j_perak='perak #a9a79f',sabuk_hitam='kulit #2a211d',bulat_merah='polos #9c2f27',kain_garis=dict(jenis='ubin',peta='cloth.jpg',kasar=.95,dua=True),ekor_putih='rambut #ded6c4',ekor_hitam='rambut #25201d',ekor_coklat='rambut #9a6c42',macan='bulu_pendek #b08644',kayu_busur='kayu #6a4426',kopiah='kulit #33241b',bulu_elang='polos #8a6446',bulu_elang2='polos #2a2322',bulu_elang3='polos #b3906a',cowrie='polos #e6dcc4',kertas='linen #e2d9c0',tinta='polos #3a2f28',kantong='kulit #5e1f22',panah_abu='polos #77726a',pita_merah='wol #a5322a',sutra='sutra #9a2130',rambut_kepala='polos #17110e')
Z.celana('celana','celana',bawah=-1.060,prof=((-.66,.012),(-.80,.024),(-.95,.034),(-1.02,.030),(-1.05,.014),(-1.07,.006)),gombrong=.014,lipat=.011,n=12000)
Z.selubung_kaki('bot','bot',atas=-.985,bawah=-1.600,tebal=.0062,naik=.0030); Z.sepatu('bot','bot',tinggi=.120,sol='bot',tebal=.0050,lancip=0)
Tb,ke_,_=Z.di_anggota('betis',-.980,-1.560,.0075); K2=Kaku(); rg=np.random.default_rng(3); wr=('ekor_putih','j_merah','j_hijau','j_kuning')
for i in range(12):      # suwir kulit warna-warni dari bibir atas bot
    a=-np.pi+2*np.pi*(i+.5)/12; L=rg.uniform(.22,.29); e=np.linspace(0,1,12); c=Tb(a+.05*np.sin(e*4+i),.012+L*e,.004+.006*np.sin(e*3)); n=u_(Tb.luar(c)); K2.isi(f'bot__{wr[i%4] if i%4 else "j_putih"}',[Sj.pita(c,u_(np.cross(np.gradient(c,axis=0),n)),.0016,.0090)])
t=np.linspace(-np.pi,np.pi,49)[:-1]; K2.pipa('bot__tali_kulit',Tb(t,0*t+.012,.0025),.0032,True,ns=6); K2.pipa('bot__tali_kulit',Tb(t,0*t+.515,.0025),.0030,True,ns=6)
for i in range(7): a=-1.35+.45*i; p=Tb(np.array([a]),np.array([.518]),.0050)[0]; n=u_(Tb.luar(p[None]))[0]; s=np.cross([0,1.,0],n); K2.pipa('bot__kuningan',np.array([p+n*.004,p+n*.006+[0,-.012,0],p+n*.008+[0,-.030,0]]),np.array([.0026,.0062,.0115]),ns=10)
e=np.linspace(0,1,7)
for i in range(70): a0=1.45+.10*rg.normal(); q=Tb(np.array([a0]),np.array([.040]),.009)[0]; n=u_(Tb.luar(q[None]))[0]; L=.43*rg.uniform(.75,1.05); K2.pipa('bot__ekor_putih' if rg.random()<.7 else 'bot__ekor_hitam',q+np.stack([0*e,-L*e,0*e],1)+n*(.004+.022*np.sin(e*2.2)*rg.uniform(.3,1))[:,None]+np.array([0,0,1.])*(.016*rg.normal()*e)[:,None],.0016*np.array([1,1.1,1.1,1,.8,.6,.3]),ns=3)
q=Tb(np.array([1.45]),np.array([.034]),.010)[0]; K2.bola('bot__tali_kulit',q,.0115,(1,1.3,1),2); Z.pasang_anggota(K2,None)
# rompi jimat
Z.baju('rompi','rompi',hem=-.655,lengan=0.,tebal=.0070,longgar=.0025,kibar=.006,lipat=.001,leher=-.160,dekolte=.110,leher_lebar=.030,kerut=0,tepi='j_merah',tepi_w=.005,tepi_di=('leher','lengan')); jb=('j_kuning','j_biru','j_merah','j_biru2','j_kuning','j_ungu','j_hijau','j_putih','j_perak'); D_={}; rg=np.random.default_rng(11); k=0
for j,y in enumerate(np.arange(-.208,-.560,-.0465)):
    for a in np.arange(-180+(j%2)*9.5,180,19):
        a2=a+rg.normal(0,1.2); dp=np.abs((a2+180)%360-180); 
        if 62<dp<112 and y>-.36: continue
        if dp<38 and y>-.235-.0*dp: continue
        if 150<dp and y>-.200: continue
        k+=1; b=jb[int(rg.integers(0,9))]; w=(.0205,.0225,.0190,.0270)[k%4]; h=.0205 if k%4<3 else .0165; D_.setdefault(b,[]).append((a2,y+rg.normal(0,.003),w,h,(42+rg.normal(0,6)) if k%5 else rg.normal(0,8)))
for b,L_ in D_.items(): Z.jimat('rompi',b,L_,tb=.0085,tepi='j_putih' if b in('j_biru2','j_ungu','j_hijau','j_merah') else 'j_merah')
U=np.minimum(Z.B,.2)
def di(tt,y,o=0.): d=np.array([np.sin(W(tt)),0,np.cos(W(tt))]); return np.array([0,y,Z.CZ])+d*(float(radius(U,Z.lo,Z.h,np.array([[0,y,Z.CZ]]),d[None],.42)[0])+o),d
for tt,y in((-26,-.300),(20,-.346),(-8,-.440),(34,-.470),(-38,-.505),(170,-.33),(196,-.45)):      # kerang dan bungkus bundar
    p,n=di(tt,y,.0105); paku(K,'rompi__j_kuning',p[None],n[None],.0200,.0060); K.bola('rompi__j_hijau',p+n*.0045,.0110,(1,1,1),1)
for i in range(16): p,n=di(-60+i*8+rg.normal(0,2),-.245-.30*rg.random(),.0105); K.pipa('rompi__kuningan',np.array([p,p+[0,-.008,0]+n*.002,p+[0,-.021,0]+n*.003]),np.array([.0022,.0045,.0078]),ns=9)
# sabuk peluru, lonceng segitiga, kain bergaris
Z.sabuk('sabuk','sabuk_hitam',y=-.612,w=.0450,tebal=.0060,ujung=0)
for tt in np.arange(0,2*np.pi,2*np.pi/10): p=Z.Sb(tt,.10,.0058); n=u_(Z.Sb(tt,.1,.02)-Z.Sb(tt,.1,0.)); paku(K,'sabuk__bulat_merah',p[None],n[None],.0235,.0110)
for tt in np.arange(.08,2*np.pi,2*np.pi/30): p=Z.Sb(tt,-.94,.0062); n=u_(Z.Sb(tt,.1,.02)-Z.Sb(tt,.1,0.)); K.pipa('sabuk__kuningan',np.array([p+[0,.003,0],p+[0,-.010,0]+n*.002,p+[0,-.030,0]+n*.005]),np.array([.0024,.0056,.0110]),ns=9)
im=kanvas(260,560,(26,24,30)); d=ImageDraw.Draw(im); W_,H_=im.size; [d.rectangle([W_*(x-.035),0,W_*(x+.035),H_],fill=(112,152,180)) for x in(.14,.38,.62,.86)]; simpan_cat(im,AS(Z)+'cloth.jpg',aus=.12,seed=3); uv_=lambda a,v:np.stack([np.asarray(a)*.5+.5,np.asarray(v)],-1)
Z.celemek('kain_pinggul','kain_garis',y0=-.560,y1=-.915,t0=58,lebar=lambda v:.072+.010*v,tebal=.0040,ruang=.0110,lipat=.008,nl=3,uv=uv_)
# empat rantai besi dari sabuk ke bibir bot
U2=np.minimum(Z.B,Z.L)
for tt,xk in((-26,-.155),(-9,-.085),(9,.085),(26,.155)):
    p0=Z.Sb(W(tt),-.7,.010); e=np.linspace(0,1,40); c=p0+(np.array([xk,-.985,p0[2]+.01])-p0)*e[:,None]; d_=np.stack([c[:,0]*.5,0*e,1+0*e],1); d_=u_(d_); o=np.stack([c[:,0]*0+c[:,0]*.6,c[:,1],0*e+Z.CZ],1); r=radius(U2,Z.lo,Z.h,o,d_,.4); c=o+d_*(N.gaussian_filter1d(N.maximum_filter1d(r,7),3,mode='nearest')+.0060)[:,None]; c[0]=p0; L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))]; n=int(L[-1]/.0105); s=np.linspace(0,L[-1],n); q=np.stack([np.interp(s,L,c[:,i]) for i in range(3)],1); tg=u_(np.gradient(q,axis=0)); th=np.linspace(0,2*np.pi,11)[:-1]
    for i in range(n): a1=u_(np.cross(tg[i],[0,0,1.])); b1=np.cross(tg[i],a1); w=a1 if i%2 else b1; K.pipa('rantai__rantai_besi',q[i]+.0080*np.cos(th)[:,None]*tg[i]+.0050*np.sin(th)[:,None]*w,.0015,True,ns=5)
# busur kecil dan ekor macan di punggung, bonggol di belakang bahu
zp=lambda x,y,o:Z.CZ-float(radius(U2,Z.lo,Z.h,np.array([[x,y,Z.CZ]]),np.array([[0,0,-1.]]),.4)[0])-o; e=np.linspace(0,1,40); xs=-.150+.300*e; ys=-.150-.470*e; zb=min(zp(x,y,.016) for x,y in zip(xs[6:-6:4],ys[6:-6:4])); lg=.075*(1-(2*e-1)**2); nx,ny=.843,.538; c=np.stack([xs+nx*lg-.030,ys+ny*lg-.020,0*xs+zb],1); batang_busur(K,'busur__kayu_busur',c,np.interp(e,[0,.5,1],[.0045,.0125,.0045]),np.interp(e,[0,.5,1],[.0045,.0105,.0045])); K.pipa('busur__tali_kulit',np.array([c[1],(c[1]+c[-2])/2,c[-2]]),.0014,ns=5)
for i in(6,13,20,27,33): K.pipa('busur__j_merah' if i%2 else 'busur__j_kuning',c[i-1:i+2],.0150,ns=9)
for i,tt in enumerate((4,10,17,23,30)): K.pipa(f'busur__{jb[i]}',np.array([c[tt],c[tt]+[0,-.022,-.004],c[tt]+[0,-.050,-.003]]),np.array([.0060,.0125,.0100]),ns=8)
Z.tali_badan('busur','tali_kulit',[(-.095,-.170,-.075),(-.100,-.140,.0),(-.085,-.175,.075),(-.030,-.300,.130)],w=.010,teb=.0030,off=.0120); Z.tali_badan('busur','tali_kulit',[(-.095,-.170,-.075),(-.090,-.230,-.110)],w=.010,teb=.0030,off=.0120)
for i,(x0,L) in enumerate(((-.030,.70),(.012,.64),(.050,.72))):
    e2=np.linspace(0,1,44); q=np.stack([x0+.012*np.sin(e2*4+i),-.250-L*e2,0*e2],1); q[:,2]=N.gaussian_filter1d(np.array([zp(x,y,.022) for x,y in zip(q[:,0],q[:,1])]),4,mode='nearest')-.004*i; K.pipa('busur__macan',q,np.interp(e2,[0,.05,.85,1],[.0070,.0120,.0110,.0030]),ns=9); [K.pipa('busur__ekor_hitam',q[j:j+2],np.interp(e2[j],[0,.05,.85,1],[.0074,.0124,.0114,.0060]),ns=9) for j in range(3,43,5)]
K.bola('busur__emas',[.060,-.118,zp(.060,-.160,.006)],.0230,(.8,1.35,.8),3); K.pipa('busur__tali_kulit',np.array([[.060,-.140,zp(.060,-.160,.006)],[.058,-.220,zp(.058,-.220,.008)],[.050,-.330,zp(.050,-.330,.010)]]),np.array([.0095,.0120,.0100]),ns=9); K.bola('busur__kayu_busur',[-.064,-.124,zp(-.064,-.160,.006)],.0190,(.85,1.2,.85),3); K.pipa('busur__tali_kulit',np.array([[-.064,-.140,zp(-.064,-.160,.006)],[-.062,-.220,zp(-.062,-.220,.008)],[-.056,-.320,zp(-.056,-.320,.010)]]),np.array([.0085,.0105,.0090]),ns=9)
# ekor kuda di kedua lengan
for bn in('hasta_',):
    T_,ke_,_=Z.di_anggota('hasta',.005,.240,.0012); K2=Kaku(); t=np.linspace(-np.pi,np.pi,37)[:-1]; [K2.pipa('ekor_lengan__ekor_putih',T_(t,0*t+x,.0006),.0022,True,ns=6) for x in(.020,.028,.215,.222)]
    bw=min(np.linspace(-np.pi,np.pi,73)[:-1],key=lambda a:T_(np.array([a]),np.array([.10]),0.)[0][1])
    for x,b,dz in((.024,'ekor_coklat',-.010),(.060,'ekor_putih',.006),(.218,'ekor_hitam',0.)):
        p=T_(np.array([bw]),np.array([x]),.0040)[0]; K2.bola(f'ekor_lengan__{b}',p+[0,-.014,0],.0085,(1,1.5,1),2); K2.pipa('ekor_lengan__ekor_putih',np.array([p+[0,.004,0],p+[0,-.010,0]]),.0024,ns=6)
        for i in range(52): L=.31*rg.uniform(.75,1.05); f=rg.uniform(0,6.283); w=.016*np.sqrt(rg.random()); e3=np.linspace(0,1,7); K2.pipa(f'ekor_lengan__{b}',p+np.stack([w*np.cos(f)*np.sin(e3*2.4)+.006*np.sin(e3*5+f),-.014-L*e3,w*np.sin(f)*np.sin(e3*2.4)+dz*e3],1),.0015*np.array([1.2,1.3,1.3,1.2,1,.7,.3]),ns=3)
    Z.pasang_anggota(K2,bn)
# topi perang: kopiah, tanduk domba emas, dua rumpun besar bulu elang, tali dagu kerang
H=Helm(Z,AX=.0960,AF=.1090,AB=.1130,Yb=.036,Yt=.150,pang=2.15,rim=lambda t:.016*np.cos(t)-.006); H.kubah('kopiah',teb=.0034,nu=97,nv=25,nm='kopiah',gulung=.0024,lapis='kopiah'); q=H.tahap('tanduk',8,(0,.06,.10)); p0=H(0.,.10,.004); keping(K,f'{q}__emas',bulatkan(.040,.040,.006),-.002,.0034,lambda Q:p0+Q,.0014); K.pipa(f'{q}__emas',p0+np.array([[-.012,.012,.005],[.012,-.012,.005]]),.0016,ns=5); K.pipa(f'{q}__emas',p0+np.array([[.012,.012,.005],[-.012,-.012,.005]]),.0016,ns=5); e=np.linspace(0,1,44)
for sg in(1,-1):
    a=-1.1+e*6.6; R0=.034*(1-.62*e); cx,cy=.078,.022; c=np.stack([sg*(cx+R0*np.sin(a)*1.0),cy+R0*np.cos(a),.004-.040*e],1); c=np.vstack([np.array([[sg*.014,-.002,0],[sg*.030,.010,.001]]),c]); K.pipa(f'{q}__emas',p0+c,np.r_[.0095,.0105,.0110*(1-.62*e)]*(1+.05*np.sin(np.arange(46)*1.6)),ns=10)
q=H.tahap('bulu',5,(0,.25,0)); rg=np.random.default_rng(7)
for sg in(1,-1):
    for i in range(46):
        f=rg.uniform(0,1); a=sg*(.10+1.15*f); B0=H(sg*(.95+.5*rg.random()),.55+.2*rg.random(),-.002); d0=u_(np.array([np.sin(a),np.cos(a)*1.05,-.10+.30*rg.normal()])); d1=u_(np.array([np.sin(a)*1.0+sg*.55,-.25-.55*f,.05+.35*rg.normal()])); bulu(K,[f'{q}__bulu_elang2',f'{q}__{("bulu_elang","bulu_elang3")[i%2]}'],B0,d0,d1,.44*rg.uniform(.72,1.05),.026,13,bagian=((0,.38),(.36,1)),na=3)
q=H.tahap('tali',20,(0,-.06,.04)); e=np.linspace(-1,1,29); c=np.stack([.080*np.sin(e*1.35)/np.sin(1.35),-.112+.150*np.abs(e)**2.2,.052-.050*np.abs(e)**1.6],1); KH=Z.permukaan_kepala(); c=KH.tempel(c,.0052,6); K.pipa(f'{q}__tali_kulit',c,.0022,ns=6); [K.bola(f'{q}__cowrie',c[i]+KH.n(c[i][None])[0]*.0026,.0056,(.9,1.2,.9),1) for i in range(1,28)]
# rantai besi dari bibir dengan selembar tulisan
pm=np.array([0,-.072,0.]); zm=float(radius(KH.F,Z.lo,Z.h,np.array([[0,-.0705,0.]]),np.array([[0,0,1.]]),.2)[0]); p0=np.array([0,-.0710,zm+.0015]); L_=.54; s=np.arange(0,L_,.0120); yy=p0[1]-s; rz=np.array([float(radius(np.minimum(Z.B,Z.L),Z.lo,Z.h,np.array([[0,y,Z.CZ]]),np.array([[0,0,1.]]),.4)[0])+Z.CZ for y in yy]); zc=N.gaussian_filter1d(np.maximum(N.maximum_filter1d(rz,5)+.008,np.interp(s,[0,.10],[p0[2],0.])),2.,mode='nearest'); zc=np.maximum(zc,rz+.006); q=np.stack([0*s-.004*np.sin(s*9),yy,zc],1); tg=u_(np.gradient(q,axis=0)); th=np.linspace(0,2*np.pi,13)[:-1]
for i in range(len(q)): a1=np.array([1.,0,0]); b1=np.cross(tg[i],a1); w=a1 if i%2 else b1; K.pipa('rantai_mulut__rantai_besi',q[i]+.0092*np.cos(th)[:,None]*tg[i]+.0058*np.sin(th)[:,None]*w,.0017,True,ns=6)
pk=q[-1]+[0,-.052,.004]; keping(K,'rantai_mulut__kertas',bulatkan(.070,.090,.004),-.0010,.0010,lambda Q:pk+Q,.0006); [K.pipa('rantai_mulut__tinta',pk+np.stack([np.linspace(-.026,.026,14),0*np.arange(14)+.030-.012*i+.0016*np.sin(np.arange(14)*2.1+i),0*np.arange(14)+.0013],1),.0009,ns=4) for i in range(6)]
# kantong anak panah kecil di pergelangan kanan, cincin tidak dibuat di jari polos
T_,ke_,_=Z.di_anggota('hasta',.150,.245,.0012); K2=Kaku(); t=np.linspace(-np.pi,np.pi,37)[:-1]; K2.pipa('kantong_panah__pita_merah',T_(t,0*t+.040,.0010),.0030,True,ns=6); bw=min(np.linspace(-np.pi,np.pi,73)[:-1],key=lambda a:T_(np.array([a]),np.array([.04]),0.)[0][1]); p=T_(np.array([bw]),np.array([.040]),.004)[0]+[0,-.085,0]; K2.pipa('kantong_panah__pita_merah',np.array([p+[0,.085,0],p+[0,.03,0]]),.0026,ns=6); y=np.array([.0,-.004,-.08,-.18,-.27,-.295,-.300]); K2.pipa('kantong_panah__kantong',p+np.stack([0*y,y,0*y],1),np.array([.0300,.0330,.0310,.0240,.0150,.0080,.0006]),ns=18); K2.pipa('kantong_panah__j_kuning',p+np.array([[0,-.004,0],[0,-.016,0]]),.0345,ns=18)
for i in range(11): a=i*2.4; r=.006+.016*np.sqrt(i/11); K2.pipa('kantong_panah__panah_abu',np.array([p+[r*np.cos(a)*.8,-.03,r*np.sin(a)*.8],p+[r*np.cos(a),.032,r*np.sin(a)],p+[r*np.cos(a)*1.3,.062,r*np.sin(a)*1.3]]),np.array([.0030,.0030,.0006]),ns=5)
for i in range(5): a=i*1.25; c=p+np.stack([.033*np.cos(a)+.008*np.sin(np.linspace(0,3,8)),-.01-.13*np.linspace(0,1,8),.033*np.sin(a)+.006*np.linspace(0,1,8)],1); K2.isi(f'kantong_panah__{("j_biru","pita_merah","j_kuning","j_putih","j_hijau")[i]}',[Sj.pita(c,np.repeat([[-np.sin(a),0,np.cos(a)]],8,0),.0014,.0080)])
Z.pasang_anggota(K2,'hasta_','kanan')
# tombak kecil berbalut kain merah di tangan kiri
B=Kaku(); y=np.linspace(-.560,.440,90); B.pipa('tombak__pita_merah',np.stack([0*y,y,0*y],1),.0105+.0028*np.abs(np.sin((y+.56)*np.pi/.070)),ns=12); B.loft('tombak__emas',[-.572,-.570,-.556,-.554],0.,[.0100,.0135,.0135,.0110],[.0100,.0135,.0135,.0110],nj=14); B.pipa('tombak__besi',np.array([[0,.43,0],[0,.470,0]]),np.array([.0085,.0050]),ns=9); e=np.linspace(0,1,16); w=np.interp(e,[0,.30,.60,1],[.0045,.0165,.0130,.0005]); keping(B,'tombak__besi',[(a,.462+.100*b) for a,b in zip(w,e)]+[(-a,.462+.100*b) for a,b in zip(w[::-1],e[::-1])],-.0018,.0018,lambda Q:Q,.0012); rg=np.random.default_rng(2)
for y0,a0 in((.400,0.),(.330,2.1),(.260,4.2)):
    p=np.array([.0135*np.cos(a0),y0,.0135*np.sin(a0)]); B.bola('tombak__sutra',p+[.004*np.cos(a0),-.006,.004*np.sin(a0)],.0095,(1,1.1,1),2)
    for i in range(60): f=rg.uniform(0,6.283); w=.013*np.sqrt(rg.random()); B.pipa('tombak__sutra',np.array([p+[.004*np.cos(a0),-.006,.004*np.sin(a0)],p+[.010*np.cos(a0)+w*np.cos(f),-.035,.010*np.sin(a0)+w*np.sin(f)],p+[.010*np.cos(a0)+w*.9*np.cos(f),-.070*rg.uniform(.9,1.05),.010*np.sin(a0)+w*.9*np.sin(f)]]),np.array([.0016,.0018,.0009]),ns=3)
Z.rambut_keriting(tebal=.0060,tinggi=.001,ikal=.0014,n=7000); Z.ikut=dict(rambut='helm')
Z.selesai(['celana','bot','rompi','sabuk','rantai','kain_pinggul','busur','ekor_lengan','helm','rantai_mulut','kantong_panah','tombak'],'helm',kiri=dict(K=B,grup='tombak',nama='tombak',r=.0115,titik=(.40,-.52,.24),poros=(.05,1,.10)))
