# rambut pendek, cawat, gulungan pinggang, lidah depan, tali leher dan tali silang, anting -> kain.npy, luar.npz
from toolkit import *
K_=Kain(); buat=K_.buat; K=Kaku()
with antre():
    # ================= rambut pendek yang disisir ke belakang, garis rambut tegas =================
    m=irisan(-.10,.16,('dT','no')); g0=m.g; d=m.dT; k0=np.minimum(g0.S(g0.tutup(d,.012,.004,2,True),.004),d+.001).astype(F4); g=Grid([-.112,-.090,-.130],[.112,.150,.122],.002); T_=lambda q:N.map_coordinates(q,np.stack([(g.X-g0.lo[0])/.004,(g.Y-g0.lo[1])/.004,(g.Z-g0.lo[2])/.004]),order=1,mode='nearest').astype(F4); kh,no=T_(k0),T_(m.no); X,Y,Z=g.X,g.Y,g.Z; aa=np.abs(np.arctan2(X,Z+.01))
    garis=np.interp(aa,[0,.45,.85,1.05,1.25,1.38,1.50,1.75,1.95,2.15,2.45,np.pi],[.066,.064,.054,.034,.018,.018,.034,.036,.016,-.020,-.046,-.056]).astype(F4); t=Y-garis+.0008*no; fi=np.arctan2(X,-(Z-.03)+.35*(Y-.05)); hl=.0009*np.abs(np.sin(X*330+1.2*no))*ss(t/.008); kr=kh-.0010-.0036*ss(t/.010)+hl
    buat(g,'rambut__rambut',mx(kr,-(kr+.0052),-t),12000)
    # ================= cawat =================
    m=irisan(-1.24,-.05); g=m.g; X,Y,Z,dT,no=m.X,m.Y,m.Z,m.dT,m.no; aX=np.abs(X); ang=np.arctan2(X,Z+.01); hp=np.minimum(g.S(g.tutup(dT,.035,.004,2,True),.005),dT+.004)
    lb=np.interp(Y,[-.845,-.80,-.74,-.655],[.024,.038,.072,.120]).astype(F4); cw=hp-.0068-.0014*np.sin(X*140+2*np.sin(Y*30))*ss((-.68-Y)/.05)-.0010*no; pt=np.abs(Y+.640)-.030; buat(g,'cawat__kain_cawat',mx(cw,-(cw+.0062),mn(pt,mx(aX-lb,Y+.62)),-.850-Y),6500)
    # gulungan tebal di pinggang
    yg=-.628+.008*np.sin(ang*2+.5); dy=(Y-yg)/.040; tb=.0175*np.sqrt(np.clip(1-dy**2,0,1)); gl=hp-.0050-tb-.0022*np.sin(Y*210+2.4*np.sin(ang*3)+1.2*no)*np.clip(1-dy**2,0,1); buat(g,'gulungan__kain_cawat',mx(gl,-(hp-.0030),np.abs(dy)-.96),7000)
    np.savez(SINI+'luar.npz',hp=np.minimum(hp,.2).astype(F4),gl=np.minimum(np.where(np.abs(dy)<1,gl,.2),.2).astype(F4),d=np.minimum(np.minimum(dT,m.dA),.2).astype(F4),dT=np.minimum(dT,.2).astype(F4),lo=g.lo,h=g.h)
q=np.load(SINI+'luar.npz'); lo,h=q['lo'],float(q['h']); D=q['d']; FG=q['hp']-.0095
# ================= lidah kain sempit di depan dan belakang =================
def muka(s_,x,y): return float(radius(FG,lo,h,np.array([x,y,-.03]),np.array([0,0,float(s_)]),.32))
for s_,le,w0 in((1,.400,.050),(-1,.300,.044)):
    YP=np.linspace(-.632,-.632-le,30); Zm=np.array([max(muka(s_,x,y) for x in(-.05,-.02,.02,.05)) for y in YP]); k0=3; Zm[k0:]=np.maximum(np.maximum.accumulate(Zm[k0:]),Zm[k0]-.010); Zm=N.gaussian_filter1d(Zm,1.2,mode='nearest'); zf=lambda y:np.interp(-np.asarray(y),-YP,Zm)
    def Sl(a,v,s_=s_,le=le,w0=w0,zf=zf): y=-.632-le*v; w=w0*(.80+.20*ss(v/.3)); return np.stack([a*w,y,-.03+s_*(zf(y)+.0036+.0036*np.cos(a*np.pi*2.5)*np.clip(v*4,.2,1)+.004*v)],-1)
    K.lembar('lidah__kain_lidah',Sl,np.linspace(-1,1,33),np.linspace(0,1,37),0.,.0018,lambda Q,s_=s_:0*Q+[0,0,s_],uv=lambda a,v:np.stack([a*.5+.5,v],-1))
# ================= tali pilin: satu lingkar di leher, dua lingkar silang dari bahu ke pinggang =================
Kk=Kulit(D,lo,h); KT=Kulit(q['dT'],lo,h); R0=.0165
def lingkar(P_,n,r,naik=None,ul=60):
    p=Cs(np.arange(len(P_)+1),np.vstack([P_,P_[:1]]),bc_type='periodic')(np.linspace(0,len(P_),n+1)[:-1]); of=np.full(n,r+.0008)
    for i in range(ul):
        d=Kk.at(p); p=p-Kk.n(p)*(np.minimum(d-of,.02) if naik is None else d-of-naik(p))[:,None]*.6
        for _ in range(2): p=(np.roll(p,1,0)+2*p+np.roll(p,-1,0))/4
    k=np.maximum(of-Kk.at(p),0); p=p+Kk.n(p)*k[:,None]; return p
S1=np.array([[.105,-.205,-.030],[.085,-.290,.085],[.0,-.385,.115],[-.090,-.475,.100],[-.160,-.530,.0],[-.105,-.480,-.125],[.0,-.375,-.150],[.090,-.265,-.130]]); A=lingkar(S1,150,R0*.92)
ta=cKDTree(A)
def di_luar(p): d=ta.query(p)[0]; return (2.02*R0*.92)*ss((.052-d)/.030)
B=lingkar(S1*[-1,1,1],150,R0*.92,di_luar); print('silang mm',round(ta.query(B)[0].min()*1000,1),'butuh',round(2*R0*.92*1000,1))
utas(K,'silang__tali_serat',A,R0*.92,tutup=True); utas(K,'silang__tali_serat',B,R0*.92,tutup=True); tb=cKDTree(np.vstack([A,B]))
S2=np.array([[0,-.330,.120],[.062,-.245,.080],[.088,-.170,.0],[.060,-.140,-.078],[0,-.135,-.105],[-.060,-.140,-.078],[-.088,-.170,.0],[-.062,-.245,.080]]); C=lingkar(S2,130,R0,lambda p:(2.0*R0)*ss((.050-tb.query(p)[0])/.030)); print('leher ke silang mm',round(tb.query(C)[0].min()*1000,1))
utas(K,'tali__tali_serat',C,R0,pilin=.080,tutup=True)
j=C[:,1].argmin(); c=C[j]; n=Kk.n(c[None])[0]; [K.pipa('tali__serat_gelap',c+np.array([d,0,0])+np.outer(np.cos(e),[0,1.,0])*(R0+.0032)+np.outer(np.sin(e),n)*(R0+.0032),.0030,True,ns=6) for d in(-.007,0,.007) for e in [np.linspace(0,2*np.pi,19)[:-1]]]      # ikatan di ujung bawah
e=np.linspace(0,1,14); p=c+np.outer(e,[0,-.135,0])+n*.004; 
for i in range(3): p=p-Kk.n(p)*(Kk.at(p)-np.maximum(R0*.8+.001+(2*R0)*ss((.045-tb.query(p)[0])/.03),0))[:,None]*.9
p=N.gaussian_filter1d(p,1.2,axis=0,mode='nearest'); utas(K,'tali__tali_serat',p,R0*.78,pilin=.060); K.bola('tali__serat_gelap',p[-1]+[0,.004,0],R0*.80,(1,.7,1),1); rng=np.random.default_rng(2)
for i in range(16): w=rng.uniform(0,2*np.pi); r=.010*np.sqrt(rng.uniform()); K.pipa('tali__tali_serat',p[-1]+np.array([[r*np.cos(w)*a,-.040*b,r*np.sin(w)*a] for a,b in((.8,0),(1.1,.5),(1.3,1+.2*rng.uniform()))]),[.0022,.0022,.0010],ns=4)
# ================= anting berat di cuping telinga =================
v_=np.asarray(MANEKIN['manekin'][0]); s=(v_[:,1]>-.075)&(v_[:,1]<.03)&(v_[:,0]>0); e_=v_[s]; tl=e_[e_[:,0]>e_[:,0].max()-.020]; lb=tl[tl[:,1]<tl[:,1].min()+.008].mean(0); print('cuping',lb.round(4))
for sg in(1,-1):
    c=lb*[sg,1,1]+[sg*.001,.0035,0]; w=np.linspace(0,2*np.pi,21)[:-1]; K.pipa('anting__perunggu',c+np.stack([.0065*np.sin(w)*sg*.55,-.0060+.0085*np.cos(w),.0040*np.sin(w)],1),.0016,True,ns=7); K.loft('anting__perunggu',np.linspace(c[1]-.040,c[1]-.0125,9),c[0],[.0008,.0040,.0062,.0070,.0062,.0044,.0030,.0036,.0014],[.0008,.0040,.0062,.0070,.0062,.0044,.0030,.0036,.0014],nj=12,z=c[2])
for n,m_ in K.hasil().items(): K_.o[n]=m_[:4] if n.endswith('__kain_lidah') else m_[:3]
simpan('kain.npy',K_.o); jumlah(K_.o)
