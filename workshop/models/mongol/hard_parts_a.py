# zirah lamelar, pelindung bahu, sabuk, helm -> kaku_a.npy, zirah_s.npz
from my_tools import *
k=Kaku(); Md=np.load(D_+'medan.npz'); lo,h_=Md['lo'],float(Md['h']); fB,fD=Md['badan'],np.maximum(Md['deel'],Md['kq'])
ats=lambda F,p:N.map_coordinates(F,((np.asarray(p,float)-lo)/h_).reshape(-1,3).T,order=1,mode='constant',cval=.2).reshape(np.asarray(p).shape[:-1])
CZ=-.020; Y0,PIT,NB=-.232,.0600,17; YB=Y0-NB*PIT; rng=np.random.default_rng(5)
# ================= permukaan zirah: jari-jari r(sudut, tinggi) di atas deel =================
ys=np.linspace(-.140,YB-.03,120); tG=np.radians(np.arange(0,360,2.5)); rs=np.arange(.02,.42,.002); R=np.zeros((len(tG),len(ys)))
for i,t in enumerate(tG):
    p=np.stack([np.repeat((rs*np.sin(t))[None],len(ys),0),np.repeat(ys[:,None],len(rs),1),np.repeat((CZ+rs*np.cos(t))[None],len(ys),0)],-1); f=ats(fB,p); R[i]=np.where((f<0).any(1),rs[len(rs)-1-np.argmax((f<0)[:,::-1],1)],.05)
ax=np.interp(-ys,[.14,.45,.62,.80],[.168,.168,.215,.5]); sup=1/((np.abs(np.sin(tG))[:,None]/ax[None])**2.6+(np.abs(np.cos(tG))[:,None]/.40)**2.6)**(1/2.6); R=np.minimum(R,np.maximum(sup,np.where(ys<-.80,1,0)))
from scipy.spatial import ConvexHull as CH
for j,y in enumerate(ys):     # lamelar kaku menjembatani cekungan: selubung cembung tiap ketinggian
    P_=np.stack([R[:,j]*np.sin(tG),R[:,j]*np.cos(tG)],1); q=P_[CH(P_).vertices]; q=np.vstack([q,q[:1]]); a=np.stack([np.sin(tG),np.cos(tG)],1)
    d=q[1:]-q[:-1]; n_=np.stack([d[:,1],-d[:,0]],1); n_/=np.linalg.norm(n_,axis=1)[:,None]+1e-12; c=(n_*q[:-1]).sum(1); n_=np.where(c[:,None]<0,-n_,n_); c=np.abs(c); dn=a@n_.T; R[:,j]=np.where(dn>1e-6,c[None]/np.maximum(dn,1e-6),9).min(1)
iw=np.searchsorted(-ys,.56); R[:,iw:]=np.maximum.accumulate(R[:,iw:],axis=1); R=np.maximum(R,N.grey_closing(np.pad(R,((0,0),(20,20)),mode='edge'),(1,25))[:,20:-20])
R0=R.copy(); R=N.gaussian_filter(R,(2.0,3.),mode=('wrap','nearest')); R=np.maximum(R,R0-.0015)+.0045
_f=Rb(np.concatenate([tG-2*np.pi,tG,tG+2*np.pi]),-ys,np.concatenate([R]*3),kx=3,ky=3,s=0)
def Sc(t,y,o=0.): t,y=np.broadcast_arrays(np.asarray(t,float),np.asarray(y,float)); r=_f.ev(np.mod(t+np.pi,2*np.pi)-np.pi,-np.clip(y,ys[-1],ys[0]))+o; return np.stack([r*np.sin(t),y+0*r,CZ+r*np.cos(t)],-1)
def nC(t,y): e=2e-3; n=np.cross(Sc(t+e,y)-Sc(t-e,y),Sc(t,y+e)-Sc(t,y-e)); s=np.sign((n*(Sc(t,y)-[0,0,CZ])*[1,0,1]).sum(-1)); return u_(n*np.where(s==0,1,s)[...,None])
luar=lambda Q:(Q-[0,0,CZ])*[1,0,1]
rad=lambda t,y:np.linalg.norm(Sc(t,y)[...,[0,2]]-[0,CZ],axis=-1)
print('jari-jari dada',rad(0,-.35).round(3),'pinggang samping',rad(np.pi/2,-.56).round(3),'kelim depan/samping/belakang',[rad(t,YB).round(3) for t in(0,np.pi/2,np.pi)])
gD=lambda y:.0045+.058*hl((-.80-y)/.55)**1.2                 # setengah celah depan (terbuka di bawah selangkangan)
gB=lambda y:.0010+.060*hl((-.72-y)/.60)**1.2                 # setengah celah belakang
tD=lambda y:np.arcsin(np.clip(gD(y)/rad(0*np.asarray(y),y),0,.9)); tB=lambda y:np.arcsin(np.clip(gB(y)/rad(0*np.asarray(y)+np.pi,y),0,.9))
YL=Y0-3*PIT                                                     # dasar lubang lengan
AF=[W(38),W(43),W(47)]; AK=[W(36),W(40),W(44),W(47)]            # batas depan dan belakang tiap baris di atas lubang lengan
LEB=.0205
def baris(kk,t0,t1,yt,yb,ragam,oT=.0125,oB=.0050):
    ym=(yt+yb)/2; tt=np.linspace(t0,t1,160); q=Sc(tt,ym); s=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]); n=max(1,int(round(s[-1]/LEB))); w=s[-1]/n; c=(np.arange(n)+.5)*w
    U=np.interp(np.clip(c[:,None]+w*.55*_a4[None],0,s[-1]),s,tt); V=np.repeat((yt-(yt-yb)*_t3)[None,:,None],n,0)*np.ones(4); V=V-_j4*(1-_t3)[None,:,None]; sisik(kk,'zirah__lamelar',Sc,nC,U,V,oT,oB,ragam,rng=rng); return n
import my_tools as alatku; _a4,_t3,_j4=alatku._A,alatku._T,alatku._jatuh
NN=0; MERAH={2,5,8,11,14}
for r in range(-1,NB):
    yt=Y0-r*PIT+.0165; yb=Y0-(r+1)*PIT; ym=(yt+yb)/2; rg=1 if r in MERAH else 0
    for sg in(1,-1):
        if r==-1: NN+=baris(k,np.pi-sg*0+(-1 if sg>0 else 1)*AK[0],np.pi+(-1 if sg>0 else 1)*float(tB(ym)),yt,yb,rg)
        elif r<3:
            a,b=sg*float(tD(ym)),sg*AF[r]; NN+=baris(k,min(a,b),max(a,b),yt,yb,rg); a,b=np.pi-sg*AK[r+1],np.pi-sg*float(tB(ym)); NN+=baris(k,min(a,b),max(a,b),yt,yb,rg)
        else: a,b=sg*float(tD(ym)),sg*(np.pi-float(tB(ym))); NN+=baris(k,min(a,b),max(a,b),yt,yb,rg)
print('lempeng badan dan rok',NN,'baris',NB+1)
# lapisan kulit di dalam
AT=lambda y:np.where(y<YL,np.pi/2,np.interp(-y,-np.array([Y0,Y0-PIT,Y0-2*PIT,YL]),[AF[0],AF[0],AF[1],AF[2]]))
def alas(t0,t1,ya,yb_,nu,nv):
    v_=np.linspace(0,1,nv); y=ya+(yb_-ya)*v_; a=np.array([t0(q) for q in y]); b=np.array([t1(q) for q in y]); U=a[None]+(b-a)[None]*np.linspace(0,1,nu)[:,None]; G=Sc(U,np.repeat(y[None],nu,0),.0030); m=kisi(G); m=m if (m[1]*luar(m[0])).sum()>0 else (m[0],-m[1],m[2][:,::-1]); k.tambah('zirah__lapisan',m)
for sg in(1,-1):
    d=(lambda y:sg*float(tD(y))) ; b=(lambda y:sg*(np.pi-float(tB(y))))
    alas(d,b,YL+.002,YB-.004,40,24)
    for r in range(3): alas(d,lambda y,r=r:sg*AF[r],Y0-r*PIT,Y0-(r+1)*PIT+0*.002,14,4); 
    for r in range(4): alas(lambda y,r=r:sg*(np.pi-AK[r]),b,Y0+PIT-r*PIT,Y0-r*PIT,14,4)
alas(lambda y:-.10,lambda y:.10,Y0-.004,-.800,6,24)          # penutup di balik belahan dada
# ================= bis kulit di semua tepi =================
OA=.0085; Lp=lambda T,Yy:Sc(np.array(T),np.array(Yy),OA)
def tepi_(P,r=.0052,nm='zirah__bis'): P=np.array(P); k.pipa(nm,P,r,ns=7)
for sg in(1,-1):
    f=[(sg*float(tD(y)),y) for y in np.linspace(YB-.003,Y0+.012,46)]; f+=[(t,Y0+.014) for t in np.linspace(sg*float(tD(Y0)),sg*AF[0],10)[1:]]
    for r in range(3): f+=[(sg*AF[r],y) for y in np.linspace(Y0-r*PIT+(.012 if r==0 else 0),Y0-(r+1)*PIT,5)]
    f+=[(t,YL+.014*0) for t in np.linspace(sg*AF[2],sg*(np.pi-AK[3]),16)[1:-1]]
    for r in(3,2,1,0): f+=[(sg*(np.pi-AK[r]),y) for y in np.linspace(Y0-r*PIT,Y0-(r-1)*PIT+(.012 if r==0 else 0),5)]
    f+=[(t,Y0+PIT+.014) for t in np.linspace(sg*(np.pi-AK[0]),sg*(np.pi-.002),10)[1:]]
    tepi_(lembut(np.array([Lp(*q) for q in f]),.8))
    b=[(sg*(np.pi-float(tB(y))),y) for y in np.linspace(-.70,YB-.003,30)]+[(t,YB-.004) for t in np.linspace(sg*(np.pi-float(tB(YB))),sg*float(tD(YB)),50)[1:]]; tepi_(lembut(np.array([Lp(*q) for q in b]),.7))
tepi_([Lp(np.pi,y) for y in np.linspace(Y0+PIT+.012,-.71,26)],.0036)
# penutup dada: lidah kulit berpaku perunggu
for y in(-.262,-.330,-.398,-.466,-.534,-.675,-.740):
    S=lambda a,v_,y=y:Sc(a,y+.0100*v_,.0160); k.lembar('zirah__sabuk_kulit',S,np.linspace(-W(15),W(15),11),np.array([-1,-.4,.4,1.]),0.,.0028,luar)
    for t in(-W(11.5),W(11.5)): p=Sc(np.array(t),np.array(y),.0195); k.bola('zirah__perunggu',p,.0068,(1,1,.62),sub=1)
# ================= tali bahu kulit =================
Ps={}
def lintas(x,sg):   # garis di bidang x tetap, dari dada lewat bahu ke punggung
    th=lambda y,b:np.linspace(0,W(70),141)
    def zz(y,b): t=th(y,b); q=Sc((np.pi-t) if b else t,np.full(141,y),.0165); return float(np.interp(x,q[:,0],q[:,2]))
    dep=[[x,y,zz(y,0)] for y in np.linspace(Y0-.052,Y0+.004,6)]; bel=[[x,y,zz(y,1)] for y in np.linspace(Y0+PIT+.004,Y0+PIT-.052,6)]; c=np.array([-.300,CZ]); a0=np.arctan2(dep[-1][1]-c[0],dep[-1][2]-c[1]); a1=np.arctan2(bel[0][1]-c[0],bel[0][2]-c[1]); rr=np.arange(.02,.26,.0015); mid=[]
    for a in np.linspace(a0,a1,34)[1:-1]:
        p=np.stack([rr*0+x,c[0]+rr*np.sin(a),c[1]+rr*np.cos(a)],1); f=ats(fD,p); i=np.where(f<0)[0]; q=rr[i[-1]] if len(i) else .1; mid.append([x,c[0]+(q+.0045)*np.sin(a),c[1]+(q+.0045)*np.cos(a)])
    P=np.array(dep+mid+bel); s=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]); P=np.stack([np.interp(np.linspace(0,s[-1],60),s,P[:,i]) for i in range(3)],1); Q=P.copy()
    for _ in range(12):
        Q=lembut(Q,1.6); f=ats(fD,Q); g=np.stack([ats(fD,Q+e)-ats(fD,Q-e) for e in np.eye(3)*.004],-1); g=u_(g+1e-9); g[:,0]=0; Q=Q+g*np.clip(.0040-f,0,.01)[:,None]
        for i in np.r_[0:9,51:60]: Q[i]=P[i]*(.7 if 5<i<54 else 1)+Q[i]*(.3 if 5<i<54 else 0)
    return Q
XB=np.linspace(-1,1,7)
for sg in(1,-1):
    G=np.stack([lintas(.086+.023*b,1) for b in XB],1); G=N.gaussian_filter1d(G,.9,axis=1,mode='nearest'); G=G*[sg,1,1]; Ps[sg]=G; ii=Rg((np.arange(60.),XB),G)
    Sw=lambda a,b,ii=ii:ii(np.stack(np.broadcast_arrays(np.clip(np.asarray(a,float),0,59),np.clip(np.asarray(b,float),-1,1)),-1)); rj=lambda Q:Q-[0,-.33,CZ]*np.array([0,1,1])-Q*[1,0,0]
    us,vs=np.linspace(.5,58.5,48),np.linspace(-.99,.99,5); k.lembar('zirah__sabuk_kulit',Sw,us,vs,0.,.0042,rj)
    P=np.concatenate([G[:,0],G[-1,1:-1],G[::-1,-1],G[0,1:-1][::-1]]); n_=u_(rj(P)); k.pipa('zirah__bis',P+n_*.0021,.0030,True,ns=7)
    for i in(4,55): p=G[i,3]; k.bola('zirah__perunggu',p+u_(rj(p[None]))[0]*.0045,.0085,(1,1,.65),sub=1)
# ================= pelindung bahu persegi =================
S0,E0=J['shoulder'].copy(),J['elbow'].copy(); L1=np.linalg.norm(E0-S0); a1=(E0-S0)/L1; o1=u_(np.array([1.,0,0])-a1*a1[0]); q1=np.cross(a1,o1); q1=q1*np.sign(q1[2]); HW,DP=.128,.060; vv=np.linspace(-.36,1.0,40); bet=np.linspace(-1,1,33); rx=np.arange(-.02,.16,.0015); XC=np.zeros(40)
for j,vj in enumerate(vv):
    for b in bet[np.abs(bet)<.75]:
        p=S0+a1*vj*L1+q1*b*HW+o1*rx[:,None]; f=ats(fD,p); i=np.where(f<0)[0]
        if len(i): XC[j]=max(XC[j],rx[i[-1]]+DP*abs(b)**2.2)
XC=np.maximum(XC,.03); ji=np.where(vv>-.02)[0]; XC[ji]=np.maximum(XC[ji],XC[ji].max()*.90); XC=np.maximum(N.grey_closing(np.pad(XC,8,mode='edge'),9)[8:-8],XC); XC=np.maximum(g1(XC,2.),XC-.002)+.0045; print('bahu jarak dari poros',XC[::6].round(3))
def Slab(a,v_): a,v_=np.broadcast_arrays(np.asarray(a,float),np.asarray(v_,float)); return S0+a1*(v_*L1)[...,None]+q1*(a*HW)[...,None]+o1*(np.interp(v_,vv,XC)-DP*np.abs(a)**2.2)[...,None]
def nS(a,v_): e=3e-3; n=np.cross(Slab(a+e,v_)-Slab(a-e,v_),Slab(a,v_+e)-Slab(a,v_-e)); return u_(n*np.where((n@o1)<0,-1,1)[...,None])
V0,V1=-.30,.86; nr=5; dv=(V1-V0)/nr; rb=np.random.default_rng(9); BH={}
kb=Kaku(); nb_=0
for r in range(nr):
    vt=V0+r*dv-.0165/L1; vb=V0+(r+1)*dv; n=13; c=(np.arange(n)+.5)/n*2-1; w=2/n; U=np.clip(c[:,None]+w*.55*_a4[None],-1,1); V=np.repeat((vt+(vb-vt)*_t3)[None,:,None],n,0)*np.ones(4)+_j4*(1-_t3)[None,:,None]/L1; sisik(kb,'bahu_ki__lamelar',Slab,nS,U,V,.0125,.0050,1 if r==2 else 0,rng=rb); nb_+=n
G=Slab(np.linspace(-1,1,20)[:,None],np.linspace(V0-.01,V1,14)[None]); G=G+nS(np.linspace(-1,1,20)[:,None],np.linspace(V0-.01,V1,14)[None])*.0030; m=kisi(G); m=m if (m[1]@o1).sum()>0 else (m[0],-m[1],m[2][:,::-1]); kb.tambah('bahu_ki__lapisan',m)
t_=np.linspace(-1,1,14); v_=np.linspace(V0-.055,V1+.012,14); q=[(a,V0-.055) for a in t_]+[(1,b) for b in v_[1:]]+[(a,V1+.012) for a in t_[::-1][1:]]+[(-1,b) for b in v_[::-1][1:-1]]; q=np.array(q); P=Slab(q[:,0],q[:,1])+nS(q[:,0],q[:,1])*.0085; kb.pipa('bahu_ki__bis',P,.0056,True,ns=7); print('lempeng bahu',nb_*2)
for a,i,b in((.42,24,.9),(-.42,38,.9)):     # dua tali kulit dari tepi atas ke tali bahu
    A=Slab(np.array(a),np.array(V0-.02)); A=A+nS(np.array(a),np.array(V0-.02))*.0165; A0=Slab(np.array(a),np.array(V0+.10))+nS(np.array(a),np.array(V0+.10))*.0165; B=Ps[1][i,-1 if b>0 else 0]; B=B+[0,.0062,0]; Bi=Ps[1][i,3]+[0,.0068,0]; n_=26; s=np.linspace(0,1,n_)[:,None]; p=A+(B-A)*s
    for _ in range(30):
        f=ats(fD,p); g=u_(np.stack([ats(fD,p+e)-ats(fD,p-e) for e in np.eye(3)*.004],-1)+1e-9); q=p+g*np.clip(.0060-f,0,.01)[:,None]; q[1:-1]=.5*q[1:-1]+.25*(q[2:]+q[:-2]); q[0],q[-1]=A,B; p=q
    f=ats(fD,p); g=u_(np.stack([ats(fD,p+e)-ats(fD,p-e) for e in np.eye(3)*.004],-1)+1e-9); p=p+g*np.clip(.0050-f,0,.01)[:,None]; p=np.vstack([A0,p,Bi]); g=np.vstack([o1,g,[0,1,0]]); g[1]=u_(o1+g[1]); g[-2]=u_(g[-2]+[0,1.,0]); pita_(kb,'bahu_ki__sabuk_kulit',p,g,.0030,.0085); kb.bola('bahu_ki__perunggu',A0+o1*.0016,.0062,(1,1,1),sub=1); kb.bola('bahu_ki__perunggu',Bi+[0,.0016,0],.0058,(1,.7,1),sub=1)
for n_,L in kb.Z.items(): k.isi(n_,L); k.isi(n_.replace('_ki','_ka'),cermin(L))
# ================= sabuk kulit berhias =================
YS=-.604; OS=.0172; Sb=lambda t,v_:Sc(t,YS+.0170*v_,OS); k.lembar('sabuk__sabuk_kulit',Sb,np.linspace(0,2*np.pi,121),np.linspace(-1,1,4),0.,.0034,luar)
def keping(t,y=YS,s=(.0125,.0135),off=OS+.0034):   # hiasan sabuk perunggu persegi berlekuk
    c=Sc(np.array(t),np.array(y),off); n=nC(np.array(t),np.array(y)); n=u_(n*[1,0,1]); e2=np.array([0,1.,0]); e1=np.cross(e2,n); a=np.arange(24)*2*np.pi/24; c_,s_=np.cos(a),np.sin(a); sq=lambda x:np.sign(x)*np.abs(x)**.55; q=np.array([1,.97,.72,.55,.30,0]); z=np.array([-.001,.0026,.0032,.0020,.0046,.0050]); G=c+(q[:,None]*sq(c_)*s[0])[...,None]*e1+(q[:,None]*sq(s_)*s[1])[...,None]*e2+z[:,None,None]*n; m=kisi(G,True); m=m if (m[1]@n).sum()>0 else (m[0],-m[1],m[2][:,::-1]); k.tambah('sabuk__perunggu',m)
for t in W(np.arange(20,350,20.)): keping(t)
c=Sc(np.array(0.),np.array(YS),OS+.0055); q=np.array([[np.cos(a)*.021,np.sin(a)*.0235] for a in np.linspace(0,2*np.pi,25)[:-1]]); k.pipa('sabuk__perunggu',np.stack([c[0]+q[:,0],c[1]+q[:,1],c[2]+0*q[:,0]],1),.0030,True); k.pipa('sabuk__perunggu',np.array([[c[0],c[1]+.022,c[2]+.001],[c[0],c[1],c[2]+.0028],[c[0],c[1]-.022,c[2]+.001]]),.0022)
t0=W(9.); yy=np.linspace(YS-.012,YS-.235,20); p=np.array([Sc(np.array(t0+.01*np.sin(i/4)),np.array(y),OS+.0070) for i,y in enumerate(yy)]); pita_(k,'sabuk__sabuk_kulit',p,nC(np.full(20,t0),yy),.0030,.0105); keping(t0,YS-.236,(.0125,.016),OS+.0060); [keping(t0,YS-y,(.0070,.0070),OS+.0084) for y in(.07,.12,.17)]
np.savez(D_+'zirah_s.npz',R=R,tG=tG,ys=ys,XC=XC,vv=vv)
# ================= helm =================
AX,AZ,YR,HB,HC=.1115,.1275,.014,.040,.150; PZ=.000
pr_q=np.array([0,.15,.30,.45,.60,.72,.82,.90,.96,1.]); pr_r=np.array([1,.980,.930,.850,.725,.590,.450,.315,.215,.150]); pr=Cs(pr_q,pr_r)
def Bh(t,s,o=0.): t,s=np.broadcast_arrays(np.asarray(t,float),np.asarray(s,float)); q=np.clip(s-1,0,1); r=np.where(s<=1,1+.010*(1-s),pr(q)); y=YR+np.where(s<=1,s*HB,HB+q*HC); return np.stack([(AX*r+o)*np.sin(t),y,(AZ*r+o)*np.cos(t)+PZ],-1)
def cang(S,sg=1): m=kisi(S,True); c=np.array([0,YR+.04,0]); return m if ((m[0]-c)*m[1]).sum()*sg>0 else (m[0],-m[1],m[2][:,::-1])
t=np.linspace(0,2*np.pi,121)[:-1]; s=np.linspace(.98,2,24); k.tambah('kabuto_kubah__baja',cang(Bh(t[None],s[:,None]))); k.tambah('kabuto_kubah__lapisan',cang(Bh(t[None,::3],s[::3,None],-.0022),-1))
for i in range(4):          # empat bilah kubah: tiap sambungan ditutup lajur baja berpaku
    tc=np.pi/4+i*np.pi/2; S=lambda a,q,tc=tc:Bh(tc+a*(.095+.030*(1-q)+.018*np.cos(q*8*np.pi)*(1-q))/np.maximum(pr(q),.20)**.55,1+q,.0004); k.lembar('kabuto_kubah__baja_gelap',S,np.linspace(-1,1,7),np.linspace(.0,.985,40),0.,.0022,lambda Q:Q-[0,YR+.03,0])
    for q in np.linspace(.07,.90,8):
        for a in(-.62,.62): p=S(np.array(a),np.array(q)); k.bola('kabuto_kubah__perunggu',p+u_(p-[0,YR+.03,0])*.0020,.0033,(1,1,1),sub=0)
ut=np.append(t,2*np.pi); s5=np.linspace(0,1,5); G=Bh(ut[None],s5[:,None],.0034); m=kisi(G); m=m if ((m[0]-[0,YR,0])*m[1]*[1,0,1]).sum()>0 else (m[0],-m[1],m[2][:,::-1]); k.tambah('kabuto_pita__pita',(*m,np.stack([np.repeat((ut/(2*np.pi)*5)[None],5,0),np.repeat(1-s5[:,None],121,1)],-1).reshape(-1,2)))
k.tambah('kabuto_pita__lapisan',cang(Bh(t[None],np.linspace(0,1,3)[:,None],-.0012),-1))
for q in(0.,1.): k.pipa('kabuto_pita__perunggu',Bh(t[::2],q,.0024),.0032,True)
# pinggiran depan yang mendongak
def Vz(a,q): a,q=np.broadcast_arrays(np.asarray(a,float),np.asarray(q,float)); t=a*W(56); w=.032*np.cos(a*np.pi/2)**.55; p=Bh(t,.10+0*t,.0036); n=np.stack([np.sin(t),0*t,np.cos(t)],-1); return p+n*(w*q)[...,None]+np.array([0,1.,0])*(w*(.12*q+.75*q**2))[...,None]
k.lembar('kabuto_pet__baja_gelap',Vz,np.linspace(-.985,.985,41),np.linspace(0,1,8),0.,.0020,lambda Q:np.array([0,1.,0])+0*Q); a=np.linspace(-.985,.985,41); k.pipa('kabuto_pet__perunggu',Vz(a,1.)+[0,.0010,0],.0026)
for a in np.linspace(-.85,.85,7): p=Vz(np.array(a),np.array(.0)); k.bola('kabuto_pet__perunggu',p+[0,.006,0],.0034,sub=1)
# puncak: cakram, tabung, dan jambul bulu kuda
YT=YR+HB+HC; m_=putar_bubut(np.array([.0330,.0335,.0250,.0150,.0105,.0088,.0084,.0105,.0105,.0086,.0084,.0105,.0105,.0088,.0100,.0116,.0098,.0]),YT+np.array([-.0165,-.0125,-.0050,.0020,.0090,.0170,.0280,.0295,.0335,.0350,.0560,.0575,.0615,.0630,.0780,.0810,.0830,.0830]),28); k.isi('kabuto_jambul__perunggu',m_)
rg=np.random.default_rng(3); pk=np.array([0,YT+.080,0])
k.pipa('kabuto_jambul__tali_merah',np.array([[0,YT+.0795,0],[0,YT+.094,0]]),[.0088,.0080],ns=12)
for i in range(130):     # helai: naik dari tabung lalu jatuh ke segala arah, lebih banyak ke belakang
    a=rg.uniform(0,2*np.pi); d=np.array([np.sin(a)*.8,0,np.cos(a)*.8-.35]); L=rg.uniform(.10,.15); na=rg.uniform(.55,1.25); w=np.linspace(0,1,9); r0=rg.uniform(0,.006); q=pk+np.array([np.sin(a),0,np.cos(a)])*r0; p=q+np.stack([d[0]*L*(.50*w**1.4),L*(.80*na*w-1.02*w**2.3),d[2]*L*(.50*w**1.4)],1)
    rr=np.hypot(p[:,0]/AX,p[:,2]/AZ); k.pipa('kabuto_jambul__bulu_kuda',p,np.interp(w,[0,.2,.8,1],[.0020,.0030,.0022,.0004]),ns=4)
np.save(D_+'kaku_a.npy',np.array([k.hasil(),dict(Ps=Ps)],dtype=object),allow_pickle=True)
print({n:len(m[2]) for n,m in k.hasil().items()},'total',sum(len(m[2]) for m in k.hasil().values()))
