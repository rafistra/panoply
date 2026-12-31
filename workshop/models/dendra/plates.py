# pelat perunggu: badan depan dan belakang, tiga pasang pelat rok, pelindung bahu, pelat dada kecil, pelat lengan atas, kerah tinggi, pelindung lengan, pelindung betis -> pelat.npy
from toolkit import *
from scipy.interpolate import RegularGridInterpolator as RG
K=Kaku(); q=np.load(SINI+'luar_atas.npz'); lo,h=q['lo'],float(q['h']); CZ=-.015; TB=.0012; luar=lambda Q:(Q-[0,0,CZ])*[1,0,1]; SB=2.55
wrap=lambda t:np.mod(np.asarray(t,float)+np.pi,2*np.pi)-np.pi
# ================= permukaan badan: tabung lonjong yang selalu lebih besar daripada tuniknya =================
bd=np.minimum(q['bdn'],.2); r_=tabel_(bd,lo,h,CZ,-.98,-.14,3.,3.); YS_=np.linspace(-.98,-.14,120); AL=np.linspace(0,2*np.pi,145); RT=r_(AL[None],YS_[:,None])
ax_=lambda y:np.interp(y,[-1.04,-.86,-.72,-.60,-.50,-.36,-.25],[.204,.194,.180,.166,.160,.166,.150]); az_=lambda y:np.interp(y,[-1.04,-.86,-.72,-.60,-.50,-.36,-.25],[.160,.152,.143,.130,.121,.125,.105])
lon=lambda t,a,b,p:(np.abs(np.sin(t)/a)**p+np.abs(np.cos(t)/b)**p)**(-1/p)
RT=np.maximum(RT+.004,lon(AL[None],ax_(YS_)[:,None],az_(YS_)[:,None],SB)*np.where(YS_>-.25,.0,1.)[:,None]); RT=N.gaussian_filter(np.concatenate([RT[:,:-1]]*3,1),(3.,2.5),mode='nearest')[:,144:289]; _f=RG((YS_,AL),RT,bounds_error=False,fill_value=None)
def rr(t,y): t,y=np.broadcast_arrays(np.asarray(t,float),np.asarray(y,float)); r=_f(np.stack([np.clip(y,YS_[0],YS_[-1]),np.mod(t,2*np.pi)],-1)).reshape(t.shape); return np.where(y<YS_[0]+.02,np.maximum(r,lon(t,ax_(y),az_(y),SB)),r)
def S(t,y): t,y=np.broadcast_arrays(np.asarray(t,float),np.asarray(y,float)); r=rr(t,y); return np.stack([r*np.sin(t),y,CZ+r*np.cos(t)],-1)
# ================= satu pelat: F(a,b) memetakan bujur sangkar -1..1 ke permukaan; tepinya digulung, diberi lubang jahitan dan kelim kulit =================
def pelat(kk,nm,F,off,rujuk,nu=25,nv=21,sudut=(.05,.05),pk=10,lubang=.016,masuk=.0068,kelim=True,gulung=0.,teb=TB,jns='perunggu'):
    G=lambda a,b:F(a*(1-sudut[0]*np.abs(b)**pk),b*(1-sudut[1]*np.abs(a)**pk)); c_=lambda n:np.sin(np.linspace(-np.pi/2,np.pi/2,n))*.35+np.linspace(-1,1,n)*.65; kk.lembar(f'{nm}__{jns}',G,c_(nu),c_(nv),off,teb,rujuk)
    n=60; e=np.linspace(-1,1,n); A=np.concatenate([e,0*e[1:]+1,e[::-1][1:],0*e[1:-1]-1]); B_=np.concatenate([0*e-1,e[1:],0*e[1:]+1,e[::-1][1:-1]]); Pt=G(A,B_); nn=normal(G,np.clip(A,-.998,.998),np.clip(B_,-.998,.998)); nn=nn*np.sign((nn*rujuk(Pt)).sum(-1,keepdims=True)); of=(off(B_)[:,None] if callable(off) else off)
    L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(np.vstack([Pt,Pt[:1]]),axis=0),axis=1))]); m=int(L[-1]/.0085); s_=np.linspace(0,L[-1],m+1)[:-1]; cl=lambda V:np.stack([np.interp(s_,L,np.append(V[...,i],V[0,i])) for i in range(3)],1); pe=cl(Pt+nn*of)
    if kelim: kk.pipa(f'{nm}__kelim',pe-cl(nn)*.0004,.0016,True,ns=6)
    if gulung: kk.pipa(f'{nm}__{jns}',pe+cl(nn)*teb*.5,gulung,True,ns=6)
    if lubang:
        La=np.linalg.norm(G(np.array(1.),B_)-G(np.array(-1.),B_),axis=1)/2; Lb=np.linalg.norm(G(A,np.array(1.))-G(A,np.array(-1.)),axis=1)/2; a2=np.clip(A,-(1-masuk/La),1-masuk/La); b2=np.clip(B_,-(1-masuk/Lb),1-masuk/Lb); Q=G(a2,b2); L2=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(np.vstack([Q,Q[:1]]),axis=0),axis=1))]); s2=np.linspace(0,L2[-1],int(L2[-1]/lubang)+1)[:-1]; j=np.clip(np.searchsorted(L2,s2),0,len(Q)-1); n2=normal(G,a2,b2); n2=n2*np.sign((n2*rujuk(Q)).sum(-1,keepdims=True)); p=(Q+n2*(of+teb+.00015))[j]; n_=n2[j]
        u=u_(np.cross(n_,[.31,.87,.38])); w=np.cross(n_,u); a6=np.arange(6)*np.pi/3; V=p[:,None]+.00125*(np.cos(a6)[None,:,None]*u[:,None]+np.sin(a6)[None,:,None]*w[:,None]); f=np.array([[0,1,2],[0,2,3],[0,3,4],[0,4,5]]); fc=np.cross(V[0,1]-V[0,0],V[0,2]-V[0,0])@n_[0]; f=f if fc>0 else f[:,::-1]; kk.tambah(f'{nm}__lubang',(V.reshape(-1,3),np.repeat(n_,6,0),(np.arange(len(p))[:,None,None]*6+f[None]).reshape(-1,3)))
    return G
W_=np.radians; kotak=lambda c,wt,y0,y1:(lambda a,b:S(c+wt*a,(y0+y1)/2+(y1-y0)/2*b))
# ================= badan: pelat depan dan belakang, berengsel di kiri dan diikat di kanan =================
OB=.0015; YB0,YB1=-.592,-.196
def badan(c,yk):      # lengkung lubang lengan: tepi atas turun ke bawah ketiak
    def F(a,b):
        t=W_(88.6)*a; y1=np.interp(np.abs(a),[0,.30,.52,.66,.80,1],[yk-.012,yk,YB1,-.272,-.354,-.398]); y1=y1-.012*ss((np.abs(a)-.45)/.2)*(np.sin(t+c)<0); return S(c+t,YB0+(y1-YB0)*(b+1)/2)
    return F
pelat(K,'badan',badan(0.,-.206),OB,luar,41,33,(.0,.0),gulung=.0013); pelat(K,'badan',badan(np.pi,-.164),OB,luar,41,33,(.0,.0),gulung=.0013)
for y0 in(-.420,-.545):      # dua engsel di sisi kiri pemakai
    p=lambda x,y:S(np.pi/2+x/.165,y)+u_(luar(S(np.pi/2+x/.165,y)))*(OB+TB); 
    for s_ in(1,-1):
        ke=di_atas(S,np.pi/2+s_*.012/.165,y0,OB+TB,luar); keping(K,'badan__perunggu_tua',bulatkan(.018,.030,.003,3),0.,.0014,ke,.0004); P_=ke(np.array([[s_*.003,v,.0014] for v in(-.009,.009)])); paku(K,'badan__perunggu_tua',P_,luar(P_),.0026,.0016)
    K.pipa('badan__perunggu_tua',np.array([p(0,y0+v)+[.0012,0,0] for v in np.linspace(-.016,.016,5)]),.0032,ns=8)
def ikat(p,q,n_,nm='badan__tali_kulit',r=.0015): m=(p+q)/2; K.pipa(nm,Cs(np.arange(5),np.array([p-n_*.0010,p*.8+m*.2+n_*.0022,m+n_*.0030,q*.8+m*.2+n_*.0022,q-n_*.0010]))(np.linspace(0,4,13)),r,ns=6)
for y0 in(-.395,-.470,-.545):      # tali pengikat di sisi kanan
    c=-np.pi/2; P_=lambda x,y:S(c+x/.165,y)+u_(luar(S(c+x/.165,y)))*(OB+TB); n_=u_(luar(S(c,y0))); ikat(P_(-.013,y0),P_(.013,y0),n_); simpul(K,'badan__tali_kulit',P_(0,y0)+n_*.0042,n_,[0,1,0],.020,.0013); K.pipa('badan__perunggu_tua',np.array([P_(.017+.004*np.cos(a),y0+.006*np.sin(a))+n_*(.0008+.0035*max(np.cos(a),0)) for a in np.linspace(0,2*np.pi,13)[:-1]]),.0012,True,ns=6)
# ================= rok: tiga pelat di depan dan tiga di belakang, tiap pelat bawah berada di luar pelat di atasnya =================
YR=[(-.722,-.564),(-.872,-.696),(-1.032,-.846)]; OR=[OB+.0052*(i+1) for i in range(3)]
for i,(y0,y1) in enumerate(YR):
    for c in(0.,np.pi):
        L_=W_([79,80,81][i]); pelat(K,'rok',kotak(c,L_,y0,y1),OR[i],luar,41,15,(.045,.05),6)
        for x in(-.60,-.02,.02,.60):      # tali gantungan pendek lewat lubang berpasangan
            t=c+L_*x; yb=y1-.012; atas=(OR[i-1] if i else OB)+TB; n_=u_(luar(S(t,yb))); a,b=S(t,yb)+n_*(OR[i]+TB),S(t,y1+.013); b=b+u_(luar(b))*atas; ikat(a,b,n_,'rok__tali_kulit',.0014)
# ================= bahu: tutup berkubah dengan sayap di dada dan punggung. Koordinat: x dan sudut keliling sumbu kiri-kanan =================
AL2=W_(np.linspace(-112,112,113)); XS=np.linspace(.0,.300,61); YQ,ZQ=-.430,-.022; J_=np.minimum(q['jk'],.2); X_,A_=np.meshgrid(XS,AL2,indexing='ij'); D=np.stack([0*A_,np.cos(A_),np.sin(A_)],-1); C0=np.stack([X_,0*X_+YQ,0*X_+ZQ],-1); R0=radius(J_,lo,h,C0,D,.34)
def r_plat(X,A):      # jari-jari permukaan badan zirah di bidang x tetap
    y=np.linspace(0,.33,120); P_=np.stack([X[...,None]+0*y,YQ+np.cos(A)[...,None]*y,ZQ+np.sin(A)[...,None]*y],-1); t=np.arctan2(P_[...,0],P_[...,2]-CZ); d=np.hypot(P_[...,0],P_[...,2]-CZ)-rr(t,P_[...,1])-OB-TB; ok=(d<0)&(P_[...,1]<np.where(np.abs(X[...,None])<.12,-.20,-.30)); return np.where(ok.any(-1),y[ok.shape[-1]-1-np.argmax(ok[...,::-1],-1)],0)
RP=r_plat(X_,A_); kub=np.interp(XS,[0,.07,.11,.15,.19,.225,.250,.268,.280,.300],[.262,.262,.262,.256,.242,.218,.188,.150,.110,.04])[:,None]; RX=np.maximum(np.maximum(R0+.007,RP+.0035),np.where(np.abs(A_)<W_(80),kub*(np.abs(np.cos(A_))**2.3+(np.abs(np.sin(A_))/.53)**2.3)**(-1/2.3),0)); RX=np.where(XS[:,None]>.262,np.minimum(RX,RX[XS<=.262][-1]),RX)
RX=N.gaussian_filter(N.maximum_filter(RX,(3,3)),(2.6,4.),mode='nearest'); RX=np.maximum(RX,np.maximum(R0+.005,RP+.003)*(XS[:,None]<.24)); RX=N.gaussian_filter(RX,(1.2,1.6),mode='nearest'); _g=RG((XS,AL2),RX,bounds_error=False,fill_value=None)
def Sx(x,a): x,a=np.broadcast_arrays(np.asarray(x,float),np.asarray(a,float)); r=_g(np.stack([np.clip(x,0,.300),np.clip(a,AL2[0],AL2[-1])],-1)).reshape(x.shape); return np.stack([x,YQ+r*np.cos(a),ZQ+r*np.sin(a)],-1)
rbh=lambda Q:Q-np.array([.07,YQ-.02,ZQ]); KI_=Kaku(); OBH=.0012
sd=W_([-100,-88,-74,-58,-40,-20,0,20,40,58,74,90,104]); xi=[.030,.024,.030,.044,.060,.074,.080,.074,.058,.042,.030,.022,.030]; xo=[.082,.128,.170,.206,.240,.262,.268,.262,.240,.206,.170,.126,.080]
from scipy.interpolate import PchipInterpolator as PC
_xi,_xo=PC(sd,xi),PC(sd,xo)
def Fb(a,b): f=(sd[0]+sd[-1])/2+(sd[-1]-sd[0])/2*b; x0,x1=_xi(f),_xo(f); return Sx((x0+x1)/2+(x1-x0)/2*a,f)
pelat(KI_,'bahu',Fb,OBH,rbh,29,61,(.10,.02),14,gulung=.0013)
# pelat dada kecil: segitiga sempit yang ujungnya menyembul di bawah sayap depan
def Ft(a,b): y=-.548+.170*(b+1)/2; w=.010+.036*(b+1)/2; return S((.086+w*a)/.150,y)
pelat(KI_,'dadakecil',Ft,OB+TB+.0004,luar,13,17,(.10,.03),8)
# pelat lengan atas: lembar melengkung di sisi luar lengan
f1=u_(P['elbow']-P['shoulder']); u1=u_(np.array([1.,0,0])-f1*f1[0]); v1=np.cross(f1,u1); v1=v1*np.sign(v1[2])
def tabung(F_,pus,arah,uu,vv,s0,s1,lebih,n=41):      # permukaan halus di sekeliling anggota badan
    s=np.linspace(s0,s1,n); a=np.linspace(0,2*np.pi,73); A2,S2=np.meshgrid(a,s); D=np.cos(A2)[...,None]*uu+np.sin(A2)[...,None]*vv; C=pus+S2[...,None]*arah; R=radius(F_,lo,h,C,D,.12); R=N.gaussian_filter(np.concatenate([N.maximum_filter(R,(3,3))[:,:-1]]*3,1),(4,3),mode='nearest')[:,72:145]+lebih; g=RG((s,a),R,bounds_error=False,fill_value=None); return lambda t,x:(pus+np.asarray(x)[...,None]*arah+(g(np.stack(np.broadcast_arrays(np.clip(x,s0,s1),np.mod(t,2*np.pi)),-1)).reshape(np.broadcast(t,x).shape))[...,None]*(np.cos(t)[...,None]*uu+np.sin(t)[...,None]*vv))
lg=np.minimum(q['lg'],.2); Sl=tabung(lg,P['shoulder'],f1,u1,v1,.03,.23,.0025); rl=lambda Q:Q-(P['shoulder']+((Q-P['shoulder'])@f1)[...,None]*f1)
pelat(KI_,'lenganatas',lambda a,b:Sl(W_(62)*a*(1-.10*b),.128+.076*b),.0,rl,19,15,(.10,.10),6)
for x in(-.5,.5): p=Sl(W_(62)*x*1.05,np.array(.060)); n_=u_(rl(p)); KI_.pipa('lenganatas__tali_kulit',np.array([p+n_*.0016,p+n_*.004-f1*.012,p+n_*.004-f1*.026]),.0014,ns=6)
for n in list(KI_.Z):
    L=KI_.Z[n]; n1,n2=n.split('__')
    if n1=='lenganatas': K.Z['lenganatas#ki__'+n2]=L; K.Z['lenganatas#ka__'+n2]=cermin(L)
    else: K.Z[n]=L+cermin(L)
c=Fb(0.,-.02); c=c*[-1,1,1]; K.pipa('bahu__perunggu_tua',np.array([c+[0,.0080+.0062*np.sin(a),.0062*np.cos(a)] for a in np.linspace(0,2*np.pi,17)[:-1]]),.0013,True,ns=6)      # cincin 12 mm di puncak bahu kanan
# ================= kerah tinggi =================
T_=np.linspace(0,2*np.pi,145); XR=np.concatenate([np.linspace(0,.30,151)]); 
def y_bawah():      # tinggi permukaan bahu dan badan di garis bawah kerah
    o=[]
    for t in T_:
        r=np.linspace(.100,.150,30); x,z=r*np.sin(t),CZ+.004+r*np.cos(t); yy=np.linspace(-.05,-.34,146); X2,Y2=np.meshgrid(np.abs(x),yy); Z2=np.broadcast_to(z,X2.shape); rA=np.hypot(Y2-YQ,Z2-ZQ); a=np.arctan2(Z2-ZQ,Y2-YQ); rs=_g(np.stack([X2,np.clip(a,AL2[0],AL2[-1])],-1))+OBH+TB; mask=(X2>_xi(np.clip(a,sd[0],sd[-1]))-.004)&(rA<rs); th=np.arctan2(x,z-CZ); rb=rr(np.broadcast_to(th,X2.shape),Y2)+OB+TB; mask|=(np.hypot(X2,Z2-CZ)<rb)&(Y2<-.20); mask|=sampel(J_,lo,h,np.stack([X2,Y2,Z2],-1))<0; o.append([yy[np.argmax(mask[:,j])] if mask[:,j].any() else -.34 for j in range(30)])
    return np.array(o)
YH=y_bawah(); cc=CZ+.004; RK=np.linspace(.100,.150,30); at_=np.abs(wrap(T_)); yb=np.interp(at_,W_([0,14,30,55,90,130,180]),[-.262,-.246,-.212,-.176,-.160,-.172,-.198]); r_b=np.zeros(145)
for i in range(145): ok=np.flatnonzero(YH[i]<yb[i]-.0015); r_b[i]=RK[ok[0]] if len(ok) else .150
print('kerah: jari-jari bawah',r_b[::12].round(3),'tinggi permukaan di .120',YH[::12,12].round(3))
r_b=np.maximum(r_b,lon(T_,.112,.122,2.2)); r_b=N.gaussian_filter1d(N.maximum_filter1d(r_b,7,mode='wrap'),4,mode='wrap'); yt=np.interp(at_,W_([0,40,90,180]),[-.112,-.098,-.082,-.078]); r_t=lon(T_,.129,.137,2.2); r_n=lon(T_,.111,.120,2.2)
yb=N.gaussian_filter1d(yb,2,mode='wrap'); fT=lambda V:(lambda t:np.interp(np.mod(t,2*np.pi),T_,V)); fb,ft,frb,frt,frn=map(fT,(yb,yt,r_b,r_t,r_n))
def Sk(t,v):
    t,v=np.broadcast_arrays(np.asarray(t,float),np.asarray(v,float)); y=fb(t)+(ft(t)-fb(t))*v; r=np.where(v<.55,frb(t)+(frn(t)-frb(t))*ss(v/.55),frn(t)+(frt(t)-frn(t))*np.clip((v-.55)/.45,0,1)**1.7); return np.stack([r*np.sin(t),y,cc+r*np.cos(t)],-1)
us=np.linspace(-np.pi,np.pi,97); K.lembar('leher__perunggu',Sk,us,np.linspace(0,1,17),0.,TB,luar)
for v,r in((1.,.0021),(0.,.0015)): e=Sk(us[:-1],v); K.pipa('leher__perunggu',e+u_(luar(e))*TB*.5,r,True,ns=7)
e=Sk(us[:-1],0.); K.pipa('leher__kelim',e-[0,.0014,0],.0016,True,ns=6); KL=Kaku()
for v in(.045,.94): t=np.linspace(-np.pi,np.pi,49)[:-1]; P_=Sk(t,v); n_=normal(Sk,t,np.full(48,v)); n_=n_*np.sign((n_*luar(P_)).sum(1,keepdims=True)); [K.isi('leher__lubang',[(p+n*(TB+.00015)+.00125*(np.cos(np.arange(6)*np.pi/3)[:,None]*u_(np.cross(n,[0,1.,0]))+np.sin(np.arange(6)*np.pi/3)[:,None]*np.cross(n,u_(np.cross(n,[0,1.,0])))),np.tile(n,(6,1)),np.array([[0,1,2],[0,2,3],[0,3,4],[0,4,5]])[:,::1])]) for p,n in zip(P_,n_)]
# ================= pelindung lengan bawah (kanan saja) =================
f2=u_(P['hand']-P['elbow']); u2=u_(np.array([1.,0,0])-f2*f2[0]); v2=np.cross(f2,u2); v2=v2*np.sign(v2[2]); dA=np.minimum(irisan(-1.12,.02,('dA',)).dA,.2); Sf=tabung(dA,P['elbow'],f2,u2,v2,.0,.27,.0038); rf=lambda Q:Q-(P['elbow']+((Q-P['elbow'])@f2)[...,None]*f2); KA=Kaku()
pelat(KA,'lengan',lambda a,b:Sf(-.25+W_(104)*a,.118+.098*b),.0,rf,27,19,(.06,.06),8,gulung=.0013)
for x in(.050,.118,.186):      # tali pengikat di sisi dalam
    a=np.linspace(-.25+W_(96),-.25+W_(264),15); p=Sf(a,np.full(15,x)); p=p+u_(rf(p))*np.interp(np.arange(15),[0,2,12,14],[.0024,-.0006,-.0006,.0024])[:,None]; KA.pipa('lengan__tali_kulit',p,.0017,ns=6); i=7; simpul(KA,'lengan__tali_kulit',p[i]+u_(rf(p[i]))*.0016,u_(rf(p[i])),f2,.018,.0012)
for n,L in KA.Z.items(): K.isi(n,cermin(L))
# ================= pelindung betis: dua lembar melengkung di depan tulang kering =================
b=np.load(SINI+'luar_kaki.npz'); lb,hb=b['lo'],float(b['h']); Bl=np.minimum(b['bal'],.2); KN_,AN=P['knee'] if 'knee' in P else np.array(J['knee']),np.array(J['ankle']); f3=u_(AN-KN_); u3=u_(np.array([0,0,1.])-f3*f3[2]); v3=np.cross(f3,u3); v3=v3*np.sign(v3[0]); lo_l,h_l=lo,h; lo,h=lb,hb; Sg=tabung(Bl,KN_,f3,u3,v3,.06,.40,.0022); lo,h=lo_l,h_l; rg=lambda Q:Q-(KN_+((Q-KN_)@f3)[...,None]*f3); KB_=Kaku()
pelat(KB_,'betis',lambda a,b:Sg(W_(86-10*b)*a,.222+.142*b),.0,rg,27,25,(.10,.08),6,gulung=.0013)
for x in(.130,.215,.305):
    e0=W_(82); a=np.linspace(e0,2*np.pi-e0,21); p=Sg(a,np.full(21,x)); p=p+u_(rg(p))*np.interp(np.arange(21),[0,2,18,20],[.0024,.0004,.0004,.0024])[:,None]; KB_.pipa('betis__tali_kulit',p,.0019,ns=6); simpul(KB_,'betis__tali_kulit',p[10]+u_(rg(p[10]))*.0018,u_(rg(p[10])),f3,.022,.0013)
for n,L in KB_.Z.items(): K.isi(n,L); K.isi(n,cermin(L))
simpan('pelat.npy',K.hasil()); jumlah(K.hasil())
