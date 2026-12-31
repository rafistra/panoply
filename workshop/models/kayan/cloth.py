# rambut, cawat kulit kayu, rompi berlapis, dan mantel kulit bermotif macan dahan -> kain.npy, luar.npz
from toolkit import *
K_=Kain(); buat=K_.buat; K=Kaku()
with antre():
    m=irisan(-.40,.16,('dT','no')); ml,mh=m.g.lo,m.g.h; g=Grid([-.115,-.230,-.150],[.115,.150,.122],.0025); G=np.stack([g.X,g.Y,g.Z],-1); dT=sampel(m.dT,ml,mh,G).astype(F4); no=sampel(m.no,ml,mh,G,0.).astype(F4); X,Y,Z=g.X,g.Y,g.Z; aa=np.abs(np.arctan2(X,Z+.01))
    # rambut: poni lurus pendek, pelipis pendek, belakang sampai pangkal leher
    kh=np.minimum(g.S(g.tutup(dT,.020,.004,2,True),.004),dT+.001); garis=np.interp(aa,[0,.75,.88,1.05,1.25,1.38,1.50,1.75,1.95,2.10,2.35,np.pi],[.040,.044,.046,.034,.022,.022,.036,.038,.010,-.120,-.150,-.160]).astype(F4); t=Y-garis+.0010*no-.0012*np.abs(np.sin(X*150)); hl=.0011*np.abs(np.sin(np.arctan2(X,-(Z-.03)+.35*(Y-.05))*24+no)); kr=kh-.0010-.0044*ss(t/.010)+hl; buat(g,'rambut__rambut',mx(kr,-(kr+.0056),-t),12000)
    m=irisan(-1.26,.16); g=m.g; X,Y,Z,dT,dA,no=m.X,m.Y,m.Z,m.dT,m.dA,m.no; del m; aX=np.abs(X); ang=np.arctan2(X,Z+.01)
    # ================= cawat =================
    hp=np.minimum(g.S(g.tutup(dT,.035,.004,2,True),.005),dT+.004); lb=np.interp(Y,[-.845,-.80,-.74,-.655],[.024,.038,.075,.125]).astype(F4); cw=hp-.0068-.0014*np.sin(X*140+2*np.sin(Y*30))*ss((-.68-Y)/.05)-.0010*no; v=(Y+.655)/.045; gl=hp-.0060-.0055*np.sqrt(np.clip(1-v**2,0,1))-.0020*np.abs(np.sin(Y*150+1.5*np.sin(ang*3))); gl=np.where(np.abs(v)<1,gl,.2); buat(g,'cawat__kulit_kayu',mx(np.minimum(cw,gl),-(cw+.0062),mn(np.abs(Y+.655)-.045,mx(aX-lb,Y+.62)),-.850-Y),9000)
    # ================= rompi berlapis, tebal, terbuka di depan =================
    d1=np.maximum(np.minimum(dT,gl),Y+.120); bas=g.S(g.tutup(d1,.120,.008,2,True),.012); rk=g.S(g.tutup(d1,.200,.014,2,True),.014); w=ss((-.42-Y)/.20); bd=(bas-.0125)*(1-w)+(rk-.0140)*w-.014*np.clip((-.45-Y)/.35,0,1); bd=jatuh_kain(g,g.S(bd.astype(F4),.006),-.55); dl=g.S(np.minimum(dA,.2),.006); bh=g.S(np.minimum(bd,g.S(g.tutup(np.minimum(bd+.004,dl-.004),.080,.006,2,True),.008)-.010),.004); wb=ss((Y+.33)/.05); bd=(bd*(1-wb)+bh*wb).astype(F4); bd=np.minimum(bd,d1-.0085).astype(F4); del rk,bas,w,bh
    f1=u_(P['elbow']-P['shoulder']); s1=(aX-P['shoulder'][0])*f1[0]+(Y-P['shoulder'][1])*f1[1]+(Z-P['shoulder'][2])*f1[2]; rho=np.sqrt(np.maximum((aX-P['shoulder'][0])**2+(Y-P['shoulder'][1])**2+(Z-P['shoulder'][2])**2-s1**2,0)).astype(F4)      # lubang lengan: tabung di sekeliling lengan
    nx=np.gradient(bd,g.h,axis=0); sk=np.sqrt(np.clip(1-nx**2,.10,1)); lk=np.where(Y>-.360,(aX-.200-.012*ss((Y+.30)/.07))/sk,-.05); lk=np.where(aX<.10,-.05,mx(lk,mn(Y+.390,.070-rho,s1-.012))).astype(F4)
    YK=-.755; blk=Y-(-.128-.10*np.clip(Z,-.09,.0)); bka=np.where(Z>0,np.interp(Y,[-.76,-.36,-.24,-.12],[.020,.024,.050,.072])-aX,-.05); ct=mx(blk,lk,bka,YK-Y).astype(F4); TB=np.clip(np.sqrt(sum(d*d for d in np.gradient(bd,g.h))),1,1.7).astype(F4)
    buat(g,'rompi__kain_tindas',mx(bd,-(bd+.0095*TB),ct),20000,lambda c:np.stack([np.arctan2(c[:,0],c[:,2]+.01)/(2*np.pi)*8,-c[:,1]/.128],1),8); buat(g,'rompi__tepi_merah',mx(bd-.0020,-(bd+.0110*TB),ct-.0020,-(ct+.0270)),22000); blkg=np.where(Z<-.02,-.05,.05).astype(F4)
    for y0,t,nm in((YK+.052,.016,'garis_biru'),(YK+.032,.0050,'garis_kuning')): buat(g,'rompi__'+nm,mx(bd-.0022,-(bd+.0026),np.abs(Y-y0)-t,blkg,ct+.026),5000)
    # ================= mantel kulit: lubang leher, lidah depan bentuk U, panel belakang panjang =================
    U=np.minimum(np.minimum(bd,dl-.0045),np.maximum(hp,Y+.62)); mt=g.S(g.tutup(U.astype(F4),.180,.012,2,True),.012); mt=np.minimum(mt,U+.002); bl=np.where(Z<0,jatuh_kain(g,mt.copy(),-.55),mt); mt=g.S(bl.astype(F4),.006)-.0085-.0030*np.sin(ang*9+no)*ss((-.60-Y)/.20); mt=np.minimum(mt,U-.0062).astype(F4)
    nx=np.gradient(mt,g.h,axis=0); sk=np.sqrt(np.clip(1-nx**2,.12,1)); wf=np.interp(Y,[-.470,-.455,-.43,-.36,-.26,-.17],[.030,.058,.078,.098,.150,.195]); wbk=np.interp(Y,[-.95,-.45,-.25,-.17],[.150,.172,.190,.195]); wd=np.where(Z>.0,wf*ss((Z)/.05)+.195*(1-ss(Z/.05)),wbk); tp=(aX-wd)/sk; bwd=np.where(Z>.0,-.4785-.004*np.cos(X*30)-Y,-(Y+.930)+.012*np.abs(np.sin(X*46))*0); ekor=mx(aX-.045*np.clip((Y+1.020)/.095,0,1),-1.020-Y); bwd=np.where(Z<0,mn(bwd,ekor),bwd); samp=np.where((np.abs(Z)<.02)&(Y<-.40),.05,-.05)
    leher=np.where(Z>.0,.062*np.sqrt(np.clip((Y+.258)/.075,0,1))-aX-.03*(Y<-.258),-.05)      # lubang leher: datar di belakang, bentuk U di depan
    cm=mx(tp,bwd,samp,leher,Y+.166).astype(F4); TB=np.clip(np.sqrt(sum(d*d for d in np.gradient(mt,g.h))),1,1.7).astype(F4)
    def uvm(c):      # satu lembar kulit: pola menerus dari punggung, lewat bahu, ke dada
        b=np.clip((np.abs(c[:,0])/.008).astype(int),0,40); R=np.full(41,-9.); np.maximum.at(R,b,c[:,1]); zr=np.zeros(41)
        for i in range(41):
            if (b==i).any(): j=np.flatnonzero(b==i); zr[i]=c[j[np.argmax(c[j,1])],2]
            else: R[i],zr[i]=R[i-1],zr[i-1]
        R=N.gaussian_filter1d(R,1.5,mode='nearest'); zr=N.gaussian_filter1d(zr,1.5,mode='nearest'); x=np.abs(c[:,0])/.008-.5; k=np.arange(41); d=np.maximum(np.interp(x,k,R)-c[:,1],0)
        return np.stack([c[:,0]/.44+.5,.30+np.where(c[:,2]>np.interp(x,k,zr),-1,1)*d/1.12],1)
    buat(g,'mantel__kulit_macan',mx(mt,-(mt+.0050*TB),cm),17000,uvm); buat(g,'mantel__tepi_merah',mx(mt-.0018,-(mt+.0064*TB),cm-.0018,-(cm+.0150),np.where(Z<0,-.905-Y,-.05).astype(F4)),14000)
    np.savez(SINI+'luar.npz',gl=np.minimum(np.minimum(hp-.0062*0,gl),.2).astype(F4),bd=np.minimum(np.where((ct<.004),bd,.2),.2).astype(F4),bp=np.minimum(bd,.2).astype(F4),mt=np.minimum(mt,.2).astype(F4),cm=np.clip(cm,-.2,.2).astype(F4),d=np.minimum(dT,.2).astype(F4),lo=g.lo,h=g.h)
q=np.load(SINI+'luar.npz'); lo,h=q['lo'],float(q['h']); rng=np.random.default_rng(5); ur=lambda v:np.asarray(v,float)
# ================= ujung cawat depan dan belakang =================
FG=q['gl']-.0060
def muka(s_,x,y): return float(radius(FG,lo,h,np.array([x,y,-.03]),np.array([0,0,float(s_)]),.32))
for s_,le,w0 in((1,.430,.088),(-1,.330,.080)):
    Y0=-.690; YP=np.linspace(Y0,Y0-le,30); Zm=np.array([max(muka(s_,x,y) for x in(-.08,-.03,.03,.08)) for y in YP]); k0=3; Zm[k0:]=np.maximum(np.maximum.accumulate(Zm[k0:]),Zm[k0]-.010); Zm=N.gaussian_filter1d(Zm,1.2,mode='nearest'); zf=lambda y,Zm=Zm,YP=YP:np.interp(-np.asarray(y),-YP,Zm)
    def Sl(a,v,s_=s_,le=le,w0=w0,zf=zf): y=Y0-le*v; w=w0*(.84+.16*ss(v/.3)); return np.stack([a*w,y,-.03+s_*(zf(y)+.0050+.0055*np.cos(a*np.pi*3)*np.clip(v*4,.2,1)-.020*a**2*(1-v)+.004*v)],-1)
    K.lembar('cawat__kulit_kayu',Sl,np.linspace(-1,1,41),np.linspace(0,1,33),0.,.0020,lambda Q,s_=s_:0*Q+[0,0,s_])
# ================= titik di permukaan rompi dan mantel, dilihat dari depan atau belakang =================
def peta(F,arah,xs,ys): Xg,Yg=np.meshgrid(xs,ys,indexing='ij'); o=np.stack([Xg,Yg,0*Xg],-1).reshape(-1,3); r=radius(F,lo,h,o,np.broadcast_to([0,0,float(arah)],o.shape),.36).reshape(Xg.shape); r=np.where(np.isfinite(r),r,0); r=N.gaussian_filter(r,1.0,mode='nearest'); from scipy.interpolate import RegularGridInterpolator as RG; f=RG((xs,ys),r,bounds_error=False,fill_value=None); return lambda q:np.stack([q[...,0],q[...,1],arah*(f(q[...,:2])+q[...,2])],-1)
xs=np.linspace(-.19,.19,77); DR=peta(q['bp'],1,xs,np.linspace(-.75,-.20,111)); DM=peta(q['mt'],1,xs,np.linspace(-.50,-.17,67)); BM_=peta(q['mt'],-1,xs,np.linspace(-1.02,-.17,171))
def kancing(ke,nm,x,y,R,t=.0030):
    p=ke(np.array([[x,y,.0022]]))[0]; e=.006; a=u_(ke(np.array([[x+e,y,0]]))[0]-ke(np.array([[x-e,y,0]]))[0]); b=u_(ke(np.array([[x,y+e,0]]))[0]-ke(np.array([[x,y-e,0]]))[0]); n=u_(np.cross(a,b)); n=n*np.sign(n[2]*p[2]); M=np.stack([a,n,np.cross(a,n)],1); bubut(K,nm+'__kancing',np.array([-1.2,0,.7,1.,.8])*t,np.array([.97,1.,.9,.6,.02])*R,14,M,p); bubut(K,nm+'__pasak',np.array([.7,1.5,1.7])*t,np.array([.22,.20,.01])*R,7,M,p)
for sg in(1,-1): kancing(DR,'rompi',sg*.040,-.440,.0085)
wfx=lambda y:np.interp(y,[-.470,-.455,-.43,-.36,-.26,-.17],[.030,.058,.078,.098,.150,.195]); wbx=lambda y:np.interp(y,[-.95,-.45,-.25,-.17],[.150,.172,.190,.195])
for sg in(1,-1):
    for y in(-.245,-.330,-.420): kancing(DM,'mantel',sg*(float(wfx(y))-.009),y,.0080)
    for y in(-.260,-.390,-.520,-.650,-.780): kancing(BM_,'mantel',sg*(float(wbx(y))-.009),y,.0090)
# ================= belahan paruh enggang di ujung lidah depan =================
def sabit(c0,c1,c2,w0,w1,tb):      # belahan melengkung yang meruncing, muka cembung
    c0,c1,c2=[np.array(c,float) for c in(c0,c1,c2)]; c=lambda v:(1-v)[...,None]**2*c0+(2*v*(1-v))[...,None]*c1+v[...,None]**2*c2; d=lambda v:u_(2*(1-v)[...,None]*(c1-c0)+2*v[...,None]*(c2-c1)); w=lambda v:np.interp(v,[0,.25,.7,.95,1],[w0,w1,w1*.62,w1*.16,.0008])
    def F_(v,s): v,s=np.broadcast_arrays(ur(v),ur(s)); D_=d(v); return DM(np.concatenate([c(v)+np.stack([-D_[...,1],D_[...,0]],-1)*(w(v)*s)[...,None],(.0012+tb*(1-s**2)*np.interp(v,[0,.8,1],[1,.8,.3]))[...,None]],-1))
    K.lembar('mantel__paruh',F_,np.linspace(0,1,17),np.linspace(-1,1,9),0.,.0010,lambda Q:0*Q+[0,0,1.])
for sg in(1,-1):
    for (a_,b_,c_),w0,w1,z in((((.050,-.462),(.066,-.405),(.128,-.352)),.010,.0100,.0080),(((.018,-.462),(.040,-.425),(.010,-.392)),.013,.0135,.0065)): sabit(*[(sg*p[0],p[1]) for p in(a_,b_,c_)],w0,w1,z)
# ================= bulu enggang di punggung mantel: dua baris, empat lajur =================
wv=lambda v:np.interp(v,[0,.04,.14,.5,.82,.95,1],[.06,.30,.72,1.,.96,.62,.12])
for br,(y0,L,z0) in enumerate(((-.460,.250,.0030),(-.245,.250,.0075))):
    for j,xc in enumerate((-.114,-.038,.038,.114)):
        xc=xc*(1-.05*br); mir=rng.uniform(-.05,.05); L_=L*rng.uniform(.94,1.05); w0=.0345
        f=lambda v,u,xc=xc,y0=y0,L_=L_,mir=mir,z0=z0:BM_(np.stack([xc+u*w0*wv(v)+mir*v*L_,y0-L_*v,z0+.0085*v-.0030*u**2+.0012*np.sin(v*9+xc*40)],-1))
        for nm,a,b in(('bulu_putih',0,.36),('bulu_hitam',.36,.62),('bulu_putih',.62,1.)): K.lembar('bulu__'+nm,lambda v,u,f=f:f(ur(v),ur(u)),np.linspace(a,b,8),np.linspace(-1,1,7),0.,.0008,lambda Q:0*Q+[0,0,-1.],tepi=False)
        s=np.linspace(-.03,.97,16); K.pipa('bulu__tangkai',f(s,0*s)+[0,0,-.0016],np.interp(s,[0,1],[.0019,.0007]),ns=5)
# ================= anting cincin tebal =================
v_=np.asarray(MANEKIN['manekin'][0]); s=(v_[:,1]>-.075)&(v_[:,1]<.03)&(v_[:,0]>0); e_=v_[s]; tl=e_[e_[:,0]>e_[:,0].max()-.020]; lb=tl[tl[:,1]<tl[:,1].min()+.008].mean(0)
for sg in(1,-1): c=lb*[sg,1,1]+[sg*.003,-.0150,0]; w=np.linspace(0,2*np.pi,25)[:-1]; K.pipa('anting__anting_timah',c+np.stack([.004*np.sin(w)*sg,.0200*np.cos(w),.0200*np.sin(w)],1),.0034,True,ns=9)
# ================= sabuk anyam, sarung, dan pedang malat di sisi kiri =================
al=np.linspace(0,2*np.pi,97)[:-1]; YS=lambda a:-.640-.022*np.sin(a); Fr=np.minimum(q['bp'],.2); dr=np.stack([np.sin(al),0*al,np.cos(al)],-1); r=radius(Fr,lo,h,np.stack([0*al,YS(al),0*al-.012],-1),dr,.36); r=N.gaussian_filter1d(np.maximum(r,N.gaussian_filter1d(r,4,mode='wrap')),2,mode='wrap')+.0036
sb=np.stack([r*np.sin(al),YS(al),-.012+r*np.cos(al)],1); utas(K,'pedang__sabuk_anyam',sb,.0062,pilin=.022,n=3,ns=6,tutup=True)
i=int(np.argmin(np.abs(al-W(78)))); P0=sb[i]; dn=u_(np.array([.10,-.86,-.50])); kl=u_(np.array([1.,.08,.10])-dn*(np.array([1.,.08,.10])@dn)); lt=np.cross(kl,dn); M=np.stack([lt,-dn,kl],1); T0=P0+kl*.0175-dn*.020      # sumbu y sarung menunjuk ke gagang
ke=lambda c:T0+np.asarray(c)@M.T
def ks(nm,y,w,t,pang=3.,z=0.,x=0.,nn=18): balok(K,nm,np.asarray(y,float),w,t,pang,z,x,nn=nn,ke=ke)
y=np.linspace(-.560,.060,24); ks('pedang__kayu_sarung',y,np.interp(y,[-.56,-.52,0,.06],[.013,.021,.027,.029]),.0100,3.2)
for k_ in range(9): e=np.linspace(0,1,40); yy=.045-.24*e; K.pipa('pedang__ukiran',ke(np.stack([(.012+.004*(k_%3))*np.sin(e*22+k_*.7),yy-.0*k_,.0100+.0016*np.cos(e*22+k_)],1)),.0013,ns=4) if k_<3 else None
for yy in(.040,-.075,-.260,-.440,-.525): a=np.linspace(0,2*np.pi,21)[:-1]; w=float(np.interp(yy,[-.56,-.52,0,.06],[.013,.021,.027,.029])); [K.pipa('pedang__serat_gelap',ke(np.stack([(w+.0016)*np.sign(np.cos(a))*np.abs(np.cos(a))**.62,0*a+yy+d,.0116*np.sign(np.sin(a))*np.abs(np.sin(a))**.62],1)),.0018,True,ns=5) for d in(-.004,0,.004)]
K.pipa('pedang__sabuk_anyam',np.array([sb[i-3]+[.002,.004,0],ke(np.array([-.030,.034,.004])),ke(np.array([0,.040,.0135])),ke(np.array([.030,.036,.004])),sb[(i+3)%96]+[.002,.004,0]]),.0042,ns=7)
ks('pedang__serat_gelap',np.linspace(.062,.150,10),.0125,.0110,2.2); [K.pipa('pedang__serat_gelap',ke(np.stack([.0128*np.cos(a_),0*a_+yy,.0113*np.sin(a_)],1)),.0015,True,ns=5) for a_ in[np.linspace(0,2*np.pi,17)[:-1]] for yy in np.arange(.068,.148,.0045)]
# gagang bercabang seperti huruf T miring, dari gading
def cab(p,rr): K.pipa('pedang__gading',ke(np.array(p,float)),np.array(rr,float),ns=10)
cab([[0,.142,0],[0,.165,0],[-.004,.186,0],[-.022,.206,0],[-.040,.222,0]],[.0135,.0150,.0160,.0130,.0085]); cab([[0,.172,0],[.018,.186,0],[.040,.196,0],[.060,.198,0]],[.0130,.0135,.0110,.0070])
for c,R in(((-.030,.216,0),.0130),((-.043,.226,0),.0095),((.046,.198,0),.0125),((.062,.199,0),.0090),((-.014,.198,.010),.0085),((.020,.190,.010),.0080)): K.bola('pedang__gading',ke(np.array(c)),R,(1,.8,1),1)
for c,d0 in(((-.046,.230,0),(-.6,.6,.2)),((.066,.200,0),(.8,.2,.2))):
    B0=ke(np.array(c)); d_=u_(np.array(d0)@M.T)
    for j in range(60):
        e_=rng.normal(0,.22,3); L=rng.uniform(.060,.095); v=np.linspace(0,1,7)[:,None]; ar=u_(d_+e_)*(1-v)+u_(np.array([0,-1.,.12])+.35*e_)*v; p_=B0+rng.normal(0,.0016,3)+np.r_[np.zeros((1,3)),np.cumsum(.5*(ar[1:]+ar[:-1]),0)]*L/6; K.pipa('pedang__'+('rambut_merah' if j%5==0 else 'rambut_jumbai'),p_,np.linspace(.0013,.0004,7),ns=3)
o=K_.o; [o.__setitem__(n,sambung([o[n][:3],m_[:3]]) if n in o else m_[:3]) for n,m_ in K.hasil().items()]; simpan('kain.npy',o); jumlah(o)
