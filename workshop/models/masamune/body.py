# suneate, haidate, badan zirah lima pelat, kusazuri, tali pinggang -> badan.npy
from toolkit import *
QA,QB,QK=[np.load(SINI+f'luar_{n}.npz') for n in('atas','bawah','kaki')]; h=.004
jb,la=QA['jb'],QA['lo']; hk,ky,lb=QB['hk'],QB['ky'],QB['lo']; kl=N.gaussian_filter(np.minimum(hk,ky),1.2)
K=Kaku(); g1=lambda a,s=2.5,**q:N.gaussian_filter1d(a,s,mode=q.get('mode','nearest'))
from scipy.interpolate import RegularGridInterpolator as RG
def tabel(x,y,T): f=RG((x,y),T,bounds_error=False,fill_value=None); return lambda a,b_:f(np.stack(np.broadcast_arrays(np.asarray(a,float),np.asarray(b_,float)),-1)).reshape(np.broadcast(a,b_).shape)
Fsemua=lambda p:np.minimum(sampel(jb,la,h,p),sampel(hk,lb,h,p))
class S3: pass
def rad(c,d,r1,F,lo,r0=0.,n=200): return radius(F,lo,h,c,d,r1,r0,n)
# ================= suneate (kiri, dicerminkan) =================
KK=Kaku(); A0,K0=J['ankle'],J['knee']
def poros(y): t=(np.asarray(y,float)-A0[1])/(K0[1]-A0[1]); return np.stack([A0[0]+(K0[0]-A0[0])*t,np.asarray(y,float),A0[2]+(K0[2]-A0[2])*t-.006],-1)
arah=lambda p:np.stack([np.sin(p),0*p,np.cos(p)],-1)          # 0 = depan, + = luar
ys=np.linspace(-1.555,-1.02,68); ps=np.linspace(-np.pi,np.pi,73); Yg,Pg=np.meshgrid(ys,ps,indexing='ij'); RL=rad(poros(Yg),arah(Pg),.16,kl,lb); RL=N.gaussian_filter(RL,(2.,2.),mode=('nearest','wrap')); Tl=tabel(ys,ps,RL)
yb,yt=-1.532,-1.176
RS=N.gaussian_filter(np.maximum(RL,N.uniform_filter1d(RL,9,axis=0,mode='nearest')),(3,3),mode=('nearest','wrap')); Tsu=tabel(ys,ps,RS)
def Ssu(p,y,t=.0085): p,y=np.broadcast_arrays(np.asarray(p,float),np.asarray(y,float)); r=Tsu(y,p)+t+.0035*np.exp(-(p/.10)**2); return poros(y)+arah(p)*r[...,None]
rl=lambda Q:Q-poros(Q[...,1])
W=np.radians
for a,b_ in((-92,-1),(1,112)):   # dua pelat tegak, bertemu di rusuk depan
    us=np.linspace(W(a),W(b_),15); vs=np.linspace(yt,yb,14); KK.lembar('suneate__lak',Ssu,us,vs,0.,.0026,rl); A_,V_=tepian(Ssu,us,vs); q,_=tata(Ssu,A_,V_,.0016,rl); KK.pipa('suneate__tepi_lak',q,.0021,True,ns=6)
for y in np.linspace(yt-.03,yb+.03,6):
    for s_ in(-1,1): q,_=tata(Ssu,s_*W(6.5),y,.0032,rl); KK.bola('suneate__tali_nila',q,.0038,(1,1,1),0)
    q,_=tata(Ssu,np.linspace(-W(6.5),W(6.5),5),y,.0036,rl); KK.pipa('suneate__tali_nila',q,.0017,ns=5)
# tateage: pelindung lutut menyatu, dua cembungan, sayap luar melebar
yk=lambda u_a:-1.082+.012*np.cos(u_a*2*np.pi)*(1)-.016*np.clip(np.abs(u_a)-.55,0,1)
def Sta(a,v):
    a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); p=W(10)+a*W(88); y0=yt-.004; y=y0+(yk(a)-y0)*v; r=Tsu(y,p)*0+np.maximum(Tsu(np.full(y.shape,yt),p),Tl(y,p)+.004*v)+.0105+.012*np.sin(np.pi*np.clip(v*.9,0,1))*np.abs(np.sin(a*np.pi*.98))**.8+.006*v**2*np.clip(a,0,1)+.004*v; return poros(y)+arah(p)*r[...,None]
us=np.linspace(-1,1,27); vs=np.linspace(0,1,11); KK.lembar('suneate__lak',Sta,us,vs,0.,.0026,rl); A_,V_=tepian(Sta,us,vs); q,_=tata(Sta,A_,V_,.0016,rl); KK.pipa('suneate__tepi_lak',q,.0022,True,ns=6)
q,_=tata(Sta,0*vs,vs,.0030,rl); KK.pipa('suneate__tepi_lak',q[1:-1],.0016,ns=5)
# kulit di sisi dalam betis bawah (abumi-zuri) dan tali kain
us=np.linspace(W(-138),W(-88),8); vs=np.linspace(-1.385,-1.520,6); KK.lembar('suneate__kulit_asap',Ssu,us,vs,-.0045,.0032,rl)
us=np.linspace(W(-150),W(150),30); 
for y in(-1.207,-1.498):
    p=np.linspace(-np.pi,np.pi,61); q=Ssu(p,y+.004*np.cos(p),.0085)-arah(p)*(.0050*np.clip((np.abs(p)-W(100))/W(20),0,1))[:,None]+arah(p)*.0044; KK.isi('suneate__tali_hitam',[Sj.pita(q,[0,1,0],.0022,.0085)]); c,n=q[31],arah(np.array(p[31])); simpul(KK,'suneate__tali_hitam',c+n*.001,n,[0,1,0],.030,.0034,.8,5)
# tali waraji: dari sela ibu jari melewati punggung kaki, lalu dua lilitan pergelangan
tb,lk=QK['tb'],QK['lo']; at_t=lambda p:np.minimum(sampel(tb,lk,h,p),sampel(ky,lb,h,p)); 
class BT(Benda):
    def __init__(s,f): s.at=f
bt=BT(at_t); L_=[[.189,-1.612,.128],[.196,-1.585,.095],[.176,-1.590,.040],[.160,-1.612,-.005]],[[.189,-1.612,.128],[.196,-1.585,.095],[.226,-1.592,.040],[.240,-1.612,-.005]]
for Pt in L_: KK.pipa('waraji__jerami',bt.rebah(Pt,.0030,26,False),.0036,ns=6)
for y,ty in((-1.572,.018),(-1.588,.045)):
    p=np.linspace(-np.pi,np.pi,49)[:-1]; c=np.stack([.198+0*p,y+ty*(-np.cos(p))*-.5,-.030+0*p],1); r=radius(np.minimum(tb,.2),lk,h,c,arah(p),.12,.0,120); r2=radius(ky,lb,h,c,arah(p),.12,.0,120); r=g1(np.maximum(r,r2),1.2,mode='wrap'); KK.pipa('waraji__jerami',c+arah(p)*(r+.0026)[:,None],.0036,True,ns=6)
for x,z in((.150,.045),(.246,.040),(.154,-.055),(.238,-.055)):   # telinga jerami di sisi alas
    q=bt.rebah([[x,-1.640,z],[x*.97+.006,-1.606,z+.006],[.198+(x-.198)*.72,-1.580,z*.5]],.0030,12,False); q[0]=[x,-1.640,z]; KK.pipa('waraji__jerami',q,.0032,ns=5)
def dua(KK):
    for n,L in KK.Z.items():
        for m in L: K.Z.setdefault(n,[]).extend([m,(m[0]*mir,m[1]*mir,np.asarray(m[2])[:,::-1],m[3],m[4])])
dua(KK)
# medan sesudah suneate, untuk haidate
D=K.hasil()
# ================= haidate =================
KH=Kaku(); fz=N.gaussian_filter(hk,1.5)
yv=np.linspace(-.655,-1.150,64); av=np.linspace(0,1,49); V_,A_=np.meshgrid(yv,av,indexing='ij'); e=ss((-.74-yv)/.16)[:,None]; cx=(poros(yv)[:,0]*.0+.108+(.151-.108)*np.clip((-.725-yv)/.414,0,1))[:,None]*e; cz=-.030; a0=W(3)*(1-e)+W(-40)*e; a1=W(84)*(1-e)+W(104)*e; ag=a0+(a1-a0)*A_; Cg=np.stack([np.broadcast_to(cx,V_.shape),V_,0*V_+cz],-1); RH=rad(Cg,arah(ag),.34,fz,lb,0.,240)
# lutut: di atas tateage
BS=cKDTree(np.concatenate([titik_permukaan(D[n][0],D[n][2],.004) for n in('suneate__lak',)])[:])
PH=Cg+arah(ag)*RH[...,None]; 
for _ in range(1): RH=np.maximum(RH,N.gaussian_filter(RH,(5,4),mode='nearest'))
RH=np.maximum.accumulate(RH-.0004*np.arange(64)[:,None]*0,axis=0)*.35+RH*.65; RH=N.gaussian_filter(RH+.004,(2.5,2),mode='nearest')
for it in range(30):   # menjauh dari pelindung lutut
    PH=Cg+arah(ag)*RH[...,None]; d,i=BS.query(PH); dl=np.maximum(0,.011-d)*(V_<-1.03); 
    if dl.max()<1e-4: break
    RH=RH+N.gaussian_filter(dl,(2.5,2.5),mode='nearest')*1.4
PH=Cg+arah(ag)*RH[...,None]; Tp=[tabel(-yv,av,PH[...,i]) for i in range(3)]
YH0,YH1=-.655,-1.135
def Sh(a,v): a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); y=YH0+(YH1-YH0)*v; return np.stack([f(-y,a*.5+.5) for f in Tp],-1)
rh=lambda Q:Q-np.array([.10,0,-.03])*[1,1,1]*1.; rh=lambda Q:(Q-np.stack([0*Q[...,0]+.09,Q[...,1],0*Q[...,0]-.04],-1))
us=np.linspace(-1,1,25); KH.lembar('haidate__kain_hitam',Sh,us,np.linspace(0,1,20),0.,.0030,rh)
A_,V_=tepian(Sh,np.linspace(-1,1,25),np.linspace(.40,1,16)); q,_=tata(Sh,A_[24:-1] if False else A_,V_,.0020,rh); KH.pipa('haidate__kulit_asap',q,.0030,True,ns=6)
Hh=np.linspace(.42,.985,7)
for i in range(6):   # enam tingkat papan rakit (ikada)
    a,b_=Hh[i],Hh[i+1]; vs=np.linspace(a,b_+.004,4); KH.lembar('haidate__ikada',Sh,np.linspace(-.965,.965,25),vs,lambda V,a=a,b_=b_:.0034+.0030*(1-np.clip((V-a)/(b_-a),0,1)),.0018,rh,uv=lambda U,V,a=a,b_=b_:np.stack([(U/.965+1)/2*11,1-np.clip((V-a)/(b_-a),0,1)],-1))
K0_=KH.Z; dua(KH)
# tali pinggang haidate
def keliling(F,lo,y,off,n=121,s=1.5,c=(0,-.02)): p=np.linspace(-np.pi,np.pi,n)[:-1]; C=np.stack([0*p+c[0],0*p+y,0*p+c[1]],1); r=g1(radius(F,lo,h,C,arah(p),.30,0,200),s,mode='wrap'); return p,C+arah(p)*(r+off)[:,None]
p,q=keliling(np.minimum(sampel(jb,la,h,np.stack(np.meshgrid(*[lb[i]+np.arange(hk.shape[i])*h for i in range(3)],indexing='ij'),-1)) if False else hk,hk),lb,-.650,.0030); q=np.vstack([q,q[:1]]); K.isi('haidate__kain_hitam',[Sj.pita(q,[0,1,0],.0030,.0170)])
simpul(K,'haidate__tali_hitam',q[60]+[0,.002,.003],[0,0,1],[0,1,0],.030,.0036,.8,5)
# ================= badan zirah =================
dT=irisan(-.80,-.15,('dT',)); ft,lt=N.gaussian_filter(dT.dT,.8)-.0085,dT.g.lo.copy(); del dT
yo=np.linspace(-.20,-.64,45); th=np.linspace(0,2*np.pi,73)[:-1]; YY,TT=np.meshgrid(yo,th,indexing='ij'); C=np.stack([0*YY,YY,0*YY-.02],-1); R1=np.maximum(radius(ft,lt,h,C,arah(TT),.24,0,200),radius(hk,lb,h,C,arah(TT),.24,0,200)*(YY<-.52))
zf=np.max([R1[:,int(round(t/5))%72]*np.cos(W(t)) for t in(-25,-15,-5,0,5,15,25)],0); zb=np.max([R1[:,int(round((180+t)/5))%72]*np.cos(W(t)) for t in(-30,-20,-10,0,10,20,30)],0); xs=np.max([R1[:,int(round((90+t)/5))%72]*np.cos(W(t)) for t in(-15,-5,0,5,15)],0)
i4=(yo<-.40); xs=np.where(i4,xs,xs[i4][0]); print('sisi',xs[::6].round(3),'depan',zf[::6].round(3),'belakang',zb[::6].round(3))
hull=lambda y,z,s:g1(np.maximum(z,np.interp(-y,-y,z)),s)
AX=g1(np.maximum(xs+.016,.160),4); ZF=g1(np.maximum(zf+.015,(zf.max()+.013)*np.clip(1-(yo+.44)*1.05,0,1)*np.clip(1+(yo+.44)*.35,0,1)),3); ZB=g1(np.maximum(zb+.019,(zb.max()+.010)*np.clip(1-(yo+.36)*.75,0,1)*np.clip(1+(yo+.36)*.55,0,1)),3); print('AX',AX[::6].round(3),'ZF',ZF[::6].round(3),'ZB',ZB[::6].round(3))
fx,fzd,fb=[lambda y,q=q:np.interp(-np.asarray(y,float),-yo,q) for q in(AX,ZF,ZB)]
YB_=-.606
def Sdo(t,y,tam=0.):
    t,y=np.broadcast_arrays(np.asarray(t,float),np.asarray(y,float)); s,c=np.sin(t),np.cos(t); z=np.where(c>=0,fzd(y),fb(y)); n=2.7; r=1/((np.abs(s)/fx(y))**n+(np.abs(c)/z)**n)**(1/n)+tam+.007*ss((-.584-y)/.022); return np.stack([r*s,y,-.02+r*c],-1)
def sudut(x,y,dep=True):   # sudut tempat permukaan berada pada jarak x dari tengah
    t=np.linspace(0,np.pi/2,120); y=np.atleast_1d(y); o=[]
    for yy,xx in zip(y,np.broadcast_to(x,y.shape)): q=Sdo(t if dep else np.pi-t,yy)[:,0]; o.append(np.interp(xx,q,t))
    return np.array(o)
yy=np.linspace(-.22,-.62,41); tf=sudut(np.interp(-yy,[.30,.36,.45,.606],[.160,.153,.138,.116]),yy); tk=sudut(np.interp(-yy,[.22,.36,.606],[.134,.138,.112]),yy,False); TF=lambda y:np.interp(-np.asarray(y,float),-yy,tf); TK=lambda y:np.pi-np.interp(-np.asarray(y,float),-yy,tk)
cp=np.array([0,-.45,-.02]); rd=lambda Q:(Q-cp)*[1,0,1]
def pelat(nm,ta,tb_,ya,off,nu,nv,teb=.0028):
    def S(a,v): a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); y0=ya(a); y=y0+(YB_-y0)*v; A,B=ta(y),tb_(y); return Sdo(A+(B-A)*(a+1)/2,y)
    us=np.linspace(-1,1,nu); vs=np.linspace(0,1,nv)**1.0; K.lembar(nm+'__lak',S,us,vs,off,teb,rd); A_,V_=tepian(S,us,vs); q,_=tata(S,A_,V_,off+teb*.6,rd); K.pipa(nm+'__tepi_lak',q,.0023,True,ns=6); return S
YAd=lambda a:-.316+.030*ss((np.abs(a)-.60)/.22)
def YAs(a): return -.395-.024*np.cos(np.clip(a*.95,-1,1)*np.pi/2)**1.0+.012*0*a          # tepi ketiak
PD=pelat('do',lambda y:-TF(y),lambda y:TF(y),YAd,.0015,31,20)
PB=pelat('do',lambda y:TK(y),lambda y:2*np.pi-TK(y),lambda a:-.214-.004*(1-a**2),.0015,31,20)
PL=pelat('do',lambda y:TF(y)+.012,lambda y:TK(y)-.012,YAs,0.,23,14)
tr=lambda y:np.full(np.shape(y),W(94.)); tr2=lambda y:np.full(np.shape(y),W(82.))
PR1=pelat('do',lambda y:-tr(y),lambda y:-TF(y)-.012,lambda a:YAs((a-1)/2*1.0+0.),.0034,14,14)
PR2=pelat('do',lambda y:-TK(y)+.012,lambda y:-tr2(y),lambda a:YAs((a+1)/2),0.,14,14)
# garis lipat di dada (pelat atas), dan engsel di empat sambungan
q=Sdo(np.linspace(-1,1,31)*TF(-.346)*.985,-.346-.004*(1-np.linspace(-1,1,31)**2),.0044); K.pipa('do__tepi_lak',q,.0024,ns=6)
q=Sdo(np.pi+np.linspace(-1,1,31)*(np.pi-TK(-.268))*.985,-.268+0*np.linspace(-1,1,31),.0044); K.pipa('do__tepi_lak',q,.0024,ns=6)
for f_ in(TF,TK,lambda y:-TF(y),lambda y:-TK(y)):
    for y in(-.445,-.512,-.575):
        for j in(-1,0,1): s_=y+j*.0095+np.array([-.0042,.0042]); q=Sdo(f_(s_)+np.sign(f_(y))*.006,s_,.0040); K.pipa('do__tepi_lak',q,.0044,ns=8)
        for sg in(-1,1):
            for j in(-1,1): t=float(f_(y))+sg*.085; q=Sdo(t,y+j*.007,.0032+(.0034 if (-W(94)<t<-TF(y)) else .0015)); K.bola('do__besi_gelap',q,.0026,(1,1,1),0)
# tali penutup sisi kanan (hikiawase)
for y in(-.468,-.548):
    q=Sdo(-np.linspace(W(76),W(108),9),y+0*np.arange(9),.0078); K.pipa('do__tali_nila',q,.0026,ns=6)
    for t in(W(76),W(108)): K.bola('do__besi_gelap',Sdo(-t,y,.0060),.0048,(1,1,1),1)
c=Sdo(-W(84),-.468,.0085); simpul(K,'do__tali_nila',c,[-.97,0,.2],[0,1,0],.028,.0024,1.,6)
# ---- pelat bahu (watagami), daun gyoyo, sayap kohire ----
Fa=N.gaussian_filter(jb,1.); CW=np.array([-.300,-.020]); XT,XL=.106,.033; ph_=np.linspace(np.arctan2(-.036,fzd(-.336)),np.pi-np.arctan2(.066,fb(-.234)),44); bb_=np.linspace(-1,1,7)
P_,B_=np.meshgrid(ph_,bb_,indexing='ij'); C=np.stack([XT+XL*B_,0*P_+CW[0],0*P_+CW[1]],-1); R=radius(Fa,la,h,C,np.stack([0*P_,np.sin(P_),np.cos(P_)],-1),.24,.03,180); R=g1(R,1.2); al=R.mean(1); be=(R*bb_).sum(1)/(bb_**2).sum(); be=g1(be,2.5); al=g1(al+(R-al[:,None]-be[:,None]*bb_).max(1),1.6)+.0050
r0=np.hypot(.036,fzd(-.336))+.0075; r1=np.hypot(.066,fb(-.234))+.0062; hl=lambda t:t*t*(3-2*t); k0=hl(np.clip((ph_-ph_[0])/W(40),0,1)); k1=hl(np.clip((ph_[-1]-ph_)/W(34),0,1)); al=np.maximum(al,al*k0+r0*(1-k0)); al=np.maximum(al,al*k1+r1*(1-k1)); al=g1(al,1.4); be=be*k0*k1
def Sw(a,b,x=1.): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); r_=np.interp(a,ph_,al)+np.interp(a,ph_,be)*b; return np.stack([(XT+XL*b),CW[0]+r_*np.sin(a),CW[1]+r_*np.cos(a)],-1)
KW=Kaku(); rw=lambda Q:(Q-np.array([0,CW[0],CW[1]]))*[0,1,1]
# dua ruas berengsel
pm=W(118)
for a,b_ in((ph_[0],pm-.02),(pm+.02,ph_[-1])):
    us=np.linspace(a,b_,22 if a<1 else 13); vs=np.linspace(-1,1,6); KW.lembar('do__lak',Sw,us,vs,0.,.0030,rw); A_,V_=tepian(Sw,us,vs); q,_=tata(Sw,A_,V_,.0018,rw); KW.pipa('do__tepi_lak',q,.0022,True,ns=6)
q,_=tata(Sw,pm,np.linspace(-.95,.95,7),.0030,rw); KW.pipa('do__tepi_lak',q,.0042,ns=7)
# sambungan depan: tali nila dan kancing ke pelat dada
z_=lambda x,y,o=0.:Sdo(sudut(np.array([x]),np.array([y]))[0],y,o)
for dx in(-.012,.012):
    a=z_(XT+dx,-.366,.0062); q,_=tata(Sw,ph_[0]+W(9),dx/XL,.0055,rw); KW.pipa('do__tali_nila',np.array([q+[0,0,-.003],q+[0,0,.0006],(q+a)/2+[0,0,.0030],a]),.0028,ns=5)
simpul(KW,'do__tali_nila',z_(XT,-.366,.0075),[.25,0,1],[0,1,0],.021,.0026,.9,6); 
# kohire: sayap bahu kecil berengsel di pelat bahu
kt=np.load(SINI+'kote_medan.npz'); ar,lr=kt['ar'],kt['lo']; Fk=lambda p:np.minimum(sampel(ar,lr,.003,p)-.024,sampel(jb,la,h,p)-.002)
def Skb(a,b,ang=None):
    a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); w=.078*(1-.10*b)*np.sqrt(np.clip(1-np.clip((b-.55)/.62,0,1)**2.4,0,1)); return .1430+.112*b,-.030+a*w
ag_=np.linspace(-1,1,17); bg=np.linspace(0,1,12); Ag,Bg=np.meshgrid(ag_,bg,indexing='ij'); xg,zg=Skb(Ag,Bg); yr=np.linspace(-.12,-.34,111); pt=np.stack([np.repeat(xg[...,None],111,-1),np.broadcast_to(yr,xg.shape+(111,)),np.repeat(zg[...,None],111,-1)],-1); fk=Fk(pt); i=np.argmax(fk<=0,-1); yg=yr[i]; yg=np.where((fk<=0).any(-1),yg,-.33)
sw=np.array([Sw(np.arctan2(np.interp(z,Sw(ph_,1.)[::-1,2],Sw(ph_,1.)[::-1,1])-CW[0],z-CW[1]),1.)[1] for z in np.linspace(-.115,.055,9)]); ys_=np.interp(zg,np.linspace(-.115,.055,9),sw); lin=ys_[:,:1]+0*Bg; lin=lin[:,:1].mean()+.55*(N.gaussian_filter1d(lin,3,axis=0,mode='nearest')-lin[:,:1].mean())
for sl in np.arange(.05,.60,.01)[::-1]:
    ygl=lin+.0045-sl*.112*Bg-.010*np.abs(Ag)**2*Bg+.004*Bg**3
    if (ygl-yg)[(Bg>.12)].min()>.0065: break
angkat=np.maximum(0,yg+.0065-ygl)[:,1:].max(1); angkat=(angkat+angkat[::-1])/2; tp_=np.maximum(0,angkat[[0,1,-2,-1]].mean()); tp_=max(tp_,.013); lk_=max(0,((angkat-tp_)/(1-ag_**2+1e-6))[2:-2].max()); angkat=tp_+lk_*(1-ag_**2); print("lengkung",tp_,lk_); ygl=lin+.0045-.14*.112*Bg-.010*np.abs(Ag)**2*Bg+angkat[:,None]*(1-(1-Bg)**7); print('kohire landai',round(float(sl),2),'sisa mm',round(float((ygl-yg)[Bg>.12].min()*1000),1)); Tk=tabel(ag_,bg,ygl)
def Sk(a,b): x,z=Skb(a,b); return np.stack([x,Tk(a,b),z],-1)
rk=lambda Q:np.array([0,1.,0])+0*Q; us=np.linspace(-1,1,17); vs=np.concatenate([np.linspace(0,.6,6)[:-1],np.linspace(.6,1,8)]); KW.lembar('do__lak',Sk,us,vs,0.,.0026,rk); A_,V_=tepian(Sk,us,vs); q,_=tata(Sk,A_,V_,.0014,rk); KW.pipa('do__tepi_lak',q,.0022,True,ns=6)
for a in(-.55,.55):   # engsel kohire
    q=np.stack([Sk(a+s,.0)+[-.004,.0025,0] for s in(-.16,.16)]); KW.pipa('do__tepi_lak',np.array([q[0],q.mean(0),q[1]]),.0046,ns=8)
    for b_ in(.10,): K_=Sk(a,b_); KW.bola('do__tali_nila',K_+[0,.004,0],.0044,(1.2,.7,1.2),1)
dua(KW)
# ================= rok kusazuri: 9 panel x 6 tingkat =================
Dh=K.hasil(); Hp=np.concatenate([titik_permukaan(Dh[n][0],Dh[n][2],.006) for n in Dh if n.startswith('haidate')]); tq=np.arctan2(Hp[:,0],Hp[:,2]+.02); rq=np.hypot(Hp[:,0],Hp[:,2]+.02)
gr=np.linspace(-.62,-1.0,58); grid=np.zeros((58,72)); iy=np.round((gr[0]-Hp[:,1])/(gr[0]-gr[1])).astype(int); it=np.round((tq%(2*np.pi))/W(5)).astype(int)%72; ok=(iy>=0)&(iy<58); np.maximum.at(grid,(iy[ok],it[ok]),rq[ok])
YY,TT=np.meshgrid(gr,np.arange(72)*W(5),indexing='ij'); grid=np.maximum(grid,radius(hk,lb,h,np.stack([0*YY,YY,0*YY-.02],-1),arah(TT),.32,0,200)); grid=N.maximum_filter(grid,(2,3),mode=('nearest','wrap')); Tg=tabel(-gr,np.arange(73)*W(5),np.concatenate([grid,grid[:,:1]],1))
Y0,Y1=-.655,-.955; PN=[]
for j in range(9):
    tc=W(40*j); d=np.array([np.sin(tc),0,np.cos(tc)]); t=np.array([np.cos(tc),0,-np.sin(tc)]); lb0,lb1=.0610,.0705
    aa=np.linspace(-1,1,9); base=Sdo(tc+aa*W(17.5),-.6055+0*aa,.004); r0=np.hypot(base[:,0],base[:,2]+.02)
    # lebar mendatar tetap: titik pada garis singgung, sedikit melengkung
    mid=Sdo(tc,-.6055,0.); o0=float((mid-[0,0,-.02])@d)+.0045; vv=np.linspace(0,1,31); butuh=np.zeros(31)
    for i,v_ in enumerate(vv):   # jarak keluar yang diperlukan supaya bebas dari paha dan haidate
        w=lb0+(lb1-lb0)*v_; o=np.linspace(.10,.34,240)
        for a_ in np.linspace(-1,1,9): oo=o-.0105*abs(a_)**2.2; r=np.hypot(oo,a_*w); need=Tg(0*o+(Y0-(Y1-Y0)*-v_)*-1,(tc+np.arctan2(a_*w,oo))%(2*np.pi)); k_=np.where(r>need+.0055)[0]; butuh[i]=max(butuh[i],o[k_[0]] if len(k_) else .34)
    pt=[(0.,o0)]; i=0      # selubung cembung: panel jatuh lurus dari titik paling menonjol
    while i<30: sl=[(max(butuh[q],o0+.03*vv[q])-pt[-1][1])/(vv[q]-pt[-1][0]) for q in range(i+1,31)]; q=int(np.argmax(sl))+i+1; pt.append((vv[q],max(butuh[q],o0+.03*vv[q]) if sl[q-i-1]>0 else pt[-1][1])); i=q
    ot=np.interp(vv,*np.array(pt).T); ot=np.maximum(g1(ot,1.5),ot)
    def S(a,v,d=d,t=t,ot=ot): a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); y=Y0+(Y1-Y0)*v; w=lb0+(lb1-lb0)*v; o=np.interp(v,vv,ot)-.0105*np.abs(a)**2.2; return np.array([0,0,-.02])+d*o[...,None]+t*(a*w)[...,None]+np.array([0,1.,0])*y[...,None]
    PN.append(S); rr=lambda Q,d=d:d+0*Q; tirai(K,'do',S,np.linspace(0,1,7),rr,nu=9,kolom=(-.46,0,.46),tindih=.12,mimi=.92,silang=2,teb=.0022,tumpuk=.0052,rm=.0030)
    for a in(-.92,-.35,.35,.92):   # yurugi: tali penggantung dari tepi badan zirah
        t0=tc+a*W(14.5); q0=Sdo(t0,-.594,.0050); q1,_=tata(S,a,.030,.0095,rr); q=np.array([q0,Sdo(t0,-.606,.0065),(q0+q1)/2*[1,1,1]+d*.0035-[0,.004,0],q1]); K.pipa('do__tali_moegi' if abs(a)>.5 else 'do__tali_nila',q,.0030,ns=6); K.bola('do__tali_nila',q0,.0044,(1,1,1),0)
    print('panel',j,'keluar mm',(ot[[0,10,20,30]]*1000).round())
def Slk(p,v): p,v=np.broadcast_arrays(np.asarray(p,float),np.asarray(v,float)); a_=Sdo(p,-.598+0*p,-.0012); return a_-np.array([0,1.,0])*(v*.064)[...,None]+u_((a_-[0,0,-.02])*[1,0,1])*(.004*v)[...,None]
K.lembar('do__kulit_asap',Slk,np.linspace(-np.pi,np.pi,49),np.linspace(0,1,3),0.,.0020,lambda Q:(Q-[0,0,-.02])*[1,0,1])
# ================= selempang (uwa-obi) dan tali biru =================
for y in(-.5635,-.5765): p=np.linspace(-np.pi,np.pi,131); tambang(K,'obi__tali_biru',Sdo(p,y+0*p,.0092),.0062,.030,5)
TB_=-36.; c=Sdo(W(TB_),-.569,.0165); K.bola('obi__tali_biru',c,.0115,(1.1,1,1.),2); dp=np.array([np.sin(W(TB_)),0,np.cos(W(TB_))]); tp_=np.array([dp[2],0,-dp[0]]); S=PN[8]; o_=np.array([0,0,-.02]); z0=float((c-o_)@dp); x0=float((c-o_)@tp_); ke=lambda x,y,z:o_+np.outer(x+x0,tp_)+np.outer(y,[0,1,0])+np.outer(z,dp)   # simpul di kanan depan, seperti pada foto
for sg in(1,-1):
    t=np.linspace(0,1,40); x=sg*np.sin(np.pi*t)*.056; tambang(K,'obi__tali_biru',ke(x,c[1]+np.sin(2*np.pi*t)*.015-np.sin(np.pi*t)*.008,z0+.003+.004*np.sin(np.pi*t)-1.6*x**2),.0053,.024,5)
    t=np.linspace(0,1,22); x=sg*t*.030; y=c[1]-t**1.05*.112; z=np.full(22,z0+.003)
    for i in range(22):
        if y[i]<-.640: q=S(np.array(np.clip((x[i]+x0)/.066,-1,1)),np.array(max((Y0-y[i])/(Y0-Y1),0))); z[i]=max(z[i],(q-o_)@dp+.0145)
    z=g1(np.maximum.accumulate(z),1.5); L=ke(x,y,z); tambang(K,'obi__tali_biru',L,.0050,.024,5); K.bola('obi__tali_biru',L[-1],.0085,(1,1.2,1),1)
D=K.hasil(); simpan('badan.npy',D); jumlah(D)
np.savez(SINI+'do_tabel.npz',yo=yo,AX=AX,ZF=ZF,ZB=ZB)
