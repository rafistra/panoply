# Bangsawan Britania sekitar 75 SM: helm bertanduk Waterloo Bridge, perisai Battersea, sarung Wittenham, torc besar
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/roman/kit.py').read(),'roman/kit.py','exec'))
Z=Zirah('britania'); K=Z.K
Z.bahan('besi','besi_tempa','besi_gelap','besi_terang','perunggu','perunggu_terang','linen','linen_cawat','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','kayu_gagang','kayu','kayu_perisai','tali_pegangan','tepi_perisai','kulit','tepi_sepatu','kuningan','tulang_gagang','gelap','rambut_kepala','emas_sepuh',kotak_celana=dict(jenis='ubin',peta='checks.jpg',kasar=.95),kotak_jubah=dict(jenis='ubin',peta='cloak.jpg',kasar=.95),wol_tunik='wol_halus #a5803f',pita_biru='pita #33507a',kulit_sepatu='kulit #5c3c26',kaca_merah='polos #a3201c',emas_torc='emas_sepuh #cf9f3e',perunggu_pol='perunggu_terang #c39a4a')
kotak_kain(Z,'checks.jpg','#2f4260',[(0,.50,'#cdbf9c'),(.47,.06,'#40536f')],n=6); kotak_kain(Z,'cloak.jpg','#6d8176',[(0,.50,'#54665f'),(.46,.08,'#3e5578')],n=4)
Z.celana('celana','kotak_celana',gombrong=.014); Z.motif_kain('celana__kotak_celana',skala=.30,halus=40)
Z.sepatu_tali('sepatu','kulit_sepatu',tinggi=.070)
Z.tunika(hem=-.960,lengan=.50,lengan_prof=[(0,.006),(.20,.010),(.38,.007),(.50,.004)],tepi='pita_biru',tepi_w=.018,tepi_di=('hem','lengan'))
Z.sabuk('sabuk','kulit_sabuk',y=-.600,w=.0200,ujung=0); p=np.asarray(Z.Sb(0.,0.,Z.sabuk_teb+.003)).reshape(3); a=np.linspace(0,2*np.pi,33)[:-1]; K.pipa('sabuk__perunggu_terang',p+np.stack([.0205*np.cos(a),.0205*np.sin(a),0*a],1),.0036,True,ns=8)
kalung_batang(Z,'kalung','emas_torc',y=-.160,r=.0100,condong=.040,celah=9.,pilin=.0022,kenop=.0010)
m=K.hasil()['kalung__emas_torc'][0]; m=np.asarray(m); dp=m[m[:,2]>np.quantile(m[:,2],.90)]
for sg in(1,-1):      # dua ujung cincin tebal
    k=dp[(dp[:,0]*sg>0)&(np.abs(dp[:,0])<.045)]; k=k if len(k) else dp[dp[:,0]*sg>0]; c=k[np.abs(k[:,0]).argsort()[:30]].mean(0)+[sg*.003,-.004,.004]; u=np.array([sg*.96,.10,-.25]); u=u_(u); v=u_(np.cross(u,[0,1.,0])); w=np.cross(u,v); Pq=c+(.0135*np.cos(a))[:,None]*v+(.0135*np.sin(a))[:,None]*w; K.pipa('kalung__emas_torc',Pq,.0078,True,ns=12); [K.pipa('kalung__emas_torc',Pq[i]+.0083*(np.cos(a[::3])[:,None]*u_(Pq[i]-c)+np.sin(a[::3])[:,None]*u),.0009,True,ns=4) for i in range(0,32,4)]
mantel(Z,bahan='kotak_jubah',y1=-1.36,geser=-66,lebar=58,bros='perunggu_terang',jenis='busur',ruang=.018,lipat=.020); Z.motif_kain('jubah__kotak_jubah',skala=.42,halus=40)
b='perunggu_pol'; H=Helm(Z,AX=.0960,AF=.1130,AB=.1160,Yb=.040,Yt=.200,pang=2.1,profil=[(0,1),(.12,.985),(.30,.92),(.50,.80),(.70,.64),(.86,.49),(.95,.36),(1,.04)]); H.kubah(b,gulung=.0024)
q=H.tahap('hias',17,(0,.02,.12))
for sg in(1,-1):      # tanduk kerucut berujung tombol
    f=.60; c=H(W(sg*90),f); d=u_(np.array([sg*.74,.66,0])); ux=u_(np.cross(d,[0,0,1.])); R=np.stack([ux,d,np.cross(ux,d)],1); L=.150; bubut(K,f'{q}__{b}',np.r_[-.030,np.linspace(-.026,L,14),L+.003,L+.006,L+.012,L+.018,L+.020],np.r_[.030,np.interp(np.linspace(0,1,14),[0,.12,.40,1],[.0500,.0440,.0300,.0062]),.0060,.0085,.0098,.0072,.0006],36,R=R,T=c); s=np.linspace(0,L*.95,26); r=np.interp((s+.026)/(L+.026),[0,.12,.40,1],[.0500,.0440,.0300,.0062]); [K.bola(f'{q}__{b}',c+d*s[i]+R[:,2]*(r[i]+.0004),.0017,(1,1,1),1) for i in range(1,26)]
    th=np.linspace(0,2*np.pi,49)[:-1]; Pq=[]
    for t in th: # pita berpaku mengelilingi pangkal
        o=c+.0525*(np.cos(t)*R[:,0]+np.sin(t)*R[:,2]); tt=np.arctan2(o[0],o[2]-H.CZ); fs=np.linspace(.05,.99,90); pp=H(tt,fs); Pq.append(pp[np.argmin(np.linalg.norm(pp-o-np.clip((pp-o)@d,-1,1)[:,None]*d,axis=1))])
    Pq=N.gaussian_filter1d(np.array(Pq),1.2,axis=0,mode='wrap'); n_=u_(Pq-[0,H.Yb+.06,H.CZ]); K.pipa(f'{q}__{b}',Pq+n_*.0010,.0034,True,ns=7); [K.bola(f'{q}__{b}',Pq[i]+n_[i]*.0038,.0021,(1,1,1),1) for i in range(0,48,1)]
    fb=np.linspace(.02,.34,20); K.pipa(f'{q}__{b}',H(W(sg*90)+0*fb,fb,.0008),.0034,ns=7); [K.bola(f'{q}__{b}',p_,.0021,(1,1,1),1) for p_ in H(W(sg*90)+0*fb,fb,.0040)[::1]]
    p_=H(W(sg*84),.035,.006); K.pipa(f'{q}__{b}',p_+np.stack([0*a,.0075*np.sin(a)-.006,.0075*np.cos(a)],1),.0015,True,ns=5)
for t0 in(0,180):      # sulur timbul dan tombol merah
    G=lambda x,y,o=0.,t0=t0:(lambda x,y,o:H(W(t0)+x/.108,np.clip(y/H.LP,0,.99),o))(*KET(x,y,o)); tb=[(0,.098),(.044,.052),(-.044,.052)]
    for x,y in tb: cc=G(x,y,.0010); nn=H.n(W(t0)+x/.108,y/H.LP); ux=u_(np.cross([0,1.,0],nn)); R=np.stack([ux,nn,np.cross(ux,nn)],1); bubut(K,f'{q}__{b}',[-.001,.0,.0030,.0034],[.0145,.0150,.0140,.0120],28,R=R,T=cc); bubut(K,f'{q}__kaca_merah',[.0005,.0036,.0052,.0060],[.0122,.0120,.0085,.0005],24,R=R,T=cc); [K.pipa(f'{q}__perunggu',cc+nn*.0062+np.array([[-1,0,0],[1,0,0]])[:,:1]*.0095*(ux*np.cos(w_)+np.cross(nn,ux)*np.sin(w_)),.0008,ns=4) for w_ in(W(45),W(-45))]
    e=np.linspace(0,1,30)
    for pts in(((-.066,.036),(-.050,.074),(-.018,.082),(-.012,.110)),((.016,.104),(.030,.080),(.060,.078),(.072,.040)),((-.030,.046),(-.008,.038),(.006,.060),(.030,.060)),((-.012,.094),(-.004,.070),(.010,.046),(.030,.040)),((-.060,.060),(-.072,.082),(-.056,.098),(-.040,.086))): C_=Cs(range(4),np.array(pts))(e*3); K.pipa(f'{q}__{b}',G(C_[:,0],C_[:,1],.0004),.0015*(1+1.5*np.exp(-((e-.33)/.10)**2)+1.1*np.exp(-((e-.95)/.07)**2)),ns=6)
H.pita_busur(b,-62,62,.0,.30,teb=.0012,o=.0010,nm='dahi',urut=20,bentuk=lambda u:np.sqrt(np.clip(1-np.abs(u)**2.2,0,1)),tepi=b); H.tali_dagu('tali_kulit')
KP=Kaku(); LB=.79; g=sarung_pedang(KP,LB,[(0,.0250),(.7,.0235),(.95,.0180),(1,.0080)],kulit='perunggu_terang',logam='perunggu',gelang=(.10,),ujung=.060,nm='pedang',gelang_h=.006,mulut=.010); gagang_sarung(KP,'pedang__kayu_gagang',GP=0.088); palang_pedang(KP,'pedang__perunggu',.012,L=.026,h=.0050,t=.0100,turun=-.008); bonggol(KP,'pedang__kayu_gagang',-.085,'bola',r=.0190)
for y in np.arange(.060,.72,.0085): w_=np.interp(y/LB,[0,.7,.95,1],[.0250,.0235,.0180,.0080])*.72; [KP.pipa('pedang__perunggu',np.array([[-w_,.020+y,z],[w_,.020+y,z]]),.0011,ns=4) for z in(.0078,)] if y>.12 else None
[KP.pipa('pedang__perunggu',np.array([[sg*np.interp(y/LB,[0,.7,.95,1],[.0250,.0235,.0180,.0080])*.74,.020+y,.0078] for y in np.linspace(.115,.72,20)]),.0012,ns=5) for sg in(1,-1)]
Z.gantung(KP,g,sisi=-1,pit=(68,76),yaw=(-8,0),zz=(-.03,.01,.04))
T=Kaku(); b_=hasta(T,L=2.20,mata=.28,bentuk=((0,.14,.24,.44,.78,1),(.0092,.0095,.0210,.0255,.0140,.0006)))
S=Kaku(); SP=scutum(.357,.777,.0,'persegi',w=lambda v:.955+.045*np.abs(v)**2-.30*np.clip((np.abs(v)-.86)/.14,0,1)**2.4,p=6.); qp=perisai_siap(S,SP,muka=b,dalam='kayu_perisai',tepi=b,genggam=.046,TK=.010); F=titik_muka(SP); pr=f'perisai__{b}'
def tombol(x,y,r,o=.002): bubut(S,pr,[-.001,0,.0040,.0042],np.array([1.,1.,.92,.78])*r,22,R=np.stack([[1.,0,0],[0,0,1.],np.cross([1.,0,0],[0,0,1.])],1),T=F(x,y,o)); bubut(S,'perisai__kaca_merah',[.0008,.0044,.0064,.0070],np.array([.80,.78,.50,.02])*r,20,R=np.stack([[1.,0,0],[0,0,1.],np.cross([1.,0,0],[0,0,1.])],1),T=F(x,y,o)); [S.pipa('perisai__perunggu',F(np.array([x-.62*r*np.cos(w_),x+.62*r*np.cos(w_)]),np.array([y-.62*r*np.sin(w_),y+.62*r*np.sin(w_)]),o+.0072),.0007,ns=4) for w_ in(0.,W(90))]
def cincin(x,y,r,w_,o=.001): S.pipa(pr,F(x+r*np.cos(a2),y+r*np.sin(a2),o),w_,True,ns=7)
a2=np.linspace(0,2*np.pi,73)[:-1]
def bundaran(yc,R,kub,besar):
    cincin(0,yc,R,.0042); cincin(0,yc,R*.93,.0018); Rm=np.stack([[1.,0,0],[0,0,1.],np.cross([1.,0,0],[0,0,1.])],1); bubut(S,pr,np.array([0,.06,.20,.24,.55,.62,.80,.80])*kub*.9,np.array([1.,.96,.90,.74,.62,.44,.30,.02])*kub,44,R=Rm,T=F(0,yc,0.)); tombol(0,yc,.0125 if besar else .0100,kub*.72)
    if besar:
        for sg in(1,-1):
            for sx in(1,-1): x,y=sx*.046,yc+sg*.092; cincin(x,y,.033,.0036,.0016); th=np.linspace(W(20),W(330),30); S.pipa(pr,F(x+sx*.006*0+.018*np.cos(th)*sx,y+.018*np.sin(th)*sg,.0016),.0018+.0026*np.sin(np.linspace(0,np.pi,30)),ns=7); tombol(x,y,.0105)
            for sy in(1,-1): x,y=sg*.104,yc+sy*.030; th=np.linspace(W(-90),W(235),26); S.pipa(pr,F(x+.020*np.cos(th)*sg,y+.020*np.sin(th)*sy,.0016),.0020+.0016*np.sin(np.linspace(0,np.pi,26)),ns=7); tombol(x,y,.0095); e=np.linspace(0,1,12); S.pipa(pr,F(sg*(.060+.050*e),yc+sy*(.004+.044*np.sin(e*2.2)*.6),.0012),.0022*(1.2-e*.6),ns=6)
    else:
        for k in range(2): e=np.linspace(-1,1,41); s_=1 if k else -1; X=.056*np.sin(e*np.pi)*.92; Y=.066*e; c_,si=np.cos(k*np.pi/2),np.sin(k*np.pi/2); S.pipa(pr,F(X*c_-Y*si,yc+X*si+Y*c_,.0012),.0020+.0016*np.cos(e*np.pi/2),ns=6)
        tombol(0,yc+.058*np.sign(yc),.0095); [tombol(sg*.058,yc,.0095) for sg in(1,-1)]
bundaran(0.,.145,.055,True); [bundaran(sg*.262,.0875,.0275,False) for sg in(1,-1)]
for sg in(1,-1):      # kepala binatang bergaya di antara bundaran
    y=sg*.160; [tombol(sx*.0115,y,.0070) for sx in(1,-1)]; [S.pipa(pr,F(sx*(.022+.012*np.cos(th)),y+sg*(.010+.012*np.sin(th)),.0014),.0022,ns=6) for sx in(1,-1) for th in[np.linspace(W(-150),W(150),18)]]
wv=lambda v:SP(np.array([1.]),np.array([v]))[0][0]; [paku(S,pr,F(np.array([sx*.160]),np.array([y]),.0008),np.array([[0,0,1.]]),.0042,.0030) for sx in(1,-1) for y in np.linspace(-.33,.33,10)]
Z.rambut(janggut=False,nm='rambut',tebal=.0060); rambut_panjang(Z,y0=-.005,y1=-.215,n=34,sisi=84,awal=.15,naik=.002)
e=np.linspace(0,1,9)
Z.ikut=dict(rambut='helm')
Z.selesai(['celana','sepatu','tunik','sabuk','kalung','jubah','helm','pedang','tombak','perisai'],'pedang',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0125,titik=(-.40,-.52,.215),lantai=b_),perisai=qp)
