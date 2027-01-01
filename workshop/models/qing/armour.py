# zirah kain berpaku Panji Kuning Berpinggir: jaket tanpa lengan (衣), rok dua lembar (裳), pelindung bahu, pelindung ketiak, lidah depan dan lidah kiri -> jaket.npy, rok.npy, bahu.npy, lidah.npy, sabuk.npy
from toolkit import *
pi=np.pi; KN,MR,PK='kain_kuning','kain_lis','paku_putih'; YJ=-.800; atr=dict(bahan=KN,lis=MR,bahan_paku=PK)
R=Rompi(jarak=.0085,leher=lambda z:-.140-.30*z,XB=.168,pinggang=.002,bawah=-.475,kembang=lambda Y:.0190*ss((-.56-Y)/.13)); KZ=Kulit(np.minimum(R.zr,.2),R.lo,R.h)
g=R.g; zb=np.where(g.Y>R.YL-.007,R.zr,R.bz); X,Y,Z=g.X,g.Y,g.Z; lim=np.where(Y>R.YL-.015,np.abs(X)-R.XB,-.2)
with antre():
    R.alas('jaket__'+KN,YJ,9000,.0070)
# paku jaket
K=Kaku(); n_=0; DS=.0365; A=np.linspace(-pi,pi,145); Fc=lambda a,y:R.cincin(np.asarray(y,float)+0*np.asarray(a),np.asarray(a,float)+0*np.asarray(y)); Nc=arah_luar(Fc,lambda Q:(Q-[0,0,R.CZ])*[1,0,1]); relief_(K,'jaket__'+MR,Fc,Nc,A,np.linspace(YJ,YJ+.032,5),-.0004,.0026); tepi_pipa(K,'jaket__'+MR,Fc(A[:-1],YJ-.001)-Nc(A[:-1],YJ)*.0030,.0052,halus=.8)
relief_(K,'jaket__'+MR,lambda a,b:R.F(0,a,b),lambda a,b:R.N(0,a,b),np.linspace(-.026,.026,7)/R.LK,np.linspace(YJ-R.YL+.002,R.ba(0,0.)-.002,44),-.0004,.0026)
d=np.stack([np.sin(A),-.30*np.cos(A),np.cos(A)],-1); G=[]      # pinggir leher
for e in np.linspace(0,.030,5): c=np.array([0,R.LEH(R.CZ)-e,R.CZ]); G.append(c+d*radius(R.zr,R.lo,R.h,np.broadcast_to(c,d.shape),d,.20)[:,None])
FL=dari_tabel(A,np.linspace(0,1,5),N.gaussian_filter(np.stack(G,1),(1,0,0),mode='nearest')); NL=arah_luar(FL,lambda Q:Q-np.array([0,R.LEH(R.CZ)-.06,R.CZ])); relief_(K,'jaket__'+MR,FL,NL,A,np.linspace(0,1,5),-.0004,.0026); tepi_pipa(K,'jaket__'+MR,FL(A[:-1],0.)-NL(A[:-1],0.)*.0030,.0048,halus=.8)
for k in(0,1):
    for j,s in enumerate(np.arange(YJ-R.YL+.050,.30,.0315)):
        c=np.arange(-3.5,3.5,DS/R.LK)+(.5*DS/R.LK if j%2 else 0); ok=s<R.ba(k,c)-.046; ok&=(s<-.012)|(np.abs(c)<R.XT-.62)
        if k==0: ok&=np.abs(c)*R.LK>.046
        ok&=~((np.abs(np.abs(c)-3.5)<1.35)&(s>-.190)); c=c[ok]
        if len(c): paku(K,'jaket__'+PK,R.F(k,c,0*c+s)-R.N(k,c,0*c+s)*.0004,R.N(k,c,0*c+s),.0046,.0026); n_+=len(c)
s=np.linspace(YJ-R.YL+.004,R.ba(0,0.)-.004,36); K.pipa('jaket__tali_hitam',di_permukaan(lambda a,b:R.F(0,a,b),lambda a,b:R.N(0,a,b),0*s,s,.0022),.0013,ns=5)
for s0 in np.linspace(-.330,R.ba(0,0.)-.020,6): p=R.F(0,np.array(0.),np.array(s0)); nn_=R.N(0,np.array(0.),np.array(s0)); K.bola('jaket__kuningan',p+nn_*.0060,.0062,(1,1,.9),1); K.pipa('jaket__tali_hitam',np.array([p+nn_*.0034+[-.020,0,0],p+nn_*.0050,p+nn_*.0034+[.020,0,0]]),.0017,ns=5)
o={n:m[:3] for n,m in K.hasil().items()}
for n,m in lapis.items(): o[n]=sambung([o[n],m[:3]]) if n in o else m[:3]
print('paku jaket',n_); simpan('jaket.npy',o); jumlah(o)
# ================= rok dua lembar: terbuka di depan dan belakang =================
K=Kaku(); q=np.load(SINI+'luar_atas.npz'); qb=np.load(SINI+'luar_bawah.npz'); qk=np.load(SINI+'luar_kaki.npz'); lo,h=q['lo'],float(q['h']); Y1=-1.435; n=q['bdn'].shape
loB=np.array([lo[0],lo[1]-np.ceil(max(lo[1]-(Y1-.03),0)/h)*h,lo[2]]); FB=np.full((n[0],int(round((-.58-loB[1])/h)),n[2]),.2,F4)
def campur(F_,A_,l_):
    i=np.rint((l_-loB)/h).astype(int); j=np.maximum(-i,0); i=np.maximum(i,0); m=[min(A_.shape[k]-j[k],F_.shape[k]-i[k]) for k in range(3)]
    if min(m)>0: w=tuple(slice(i[k],i[k]+m[k]) for k in range(3)); F_[w]=np.minimum(F_[w],A_[tuple(slice(j[k],j[k]+m[k]) for k in range(3))])
campur(FB,q['bdn'],lo); campur(FB,qb['kaki'],qb['lo']); campur(FB,qk['sp'],qk['lo']); RK=Rok(FB,loB,h,Y1-.01,-.700,ruang=.0035,kembang=.030); print('keliling rok cm',round(RK.keliling(-.75)*100),round(RK.keliling(Y1)*100)); wr=.21; n_=0
for sg in(1,-1): n_+=lembar_paku(K,'rok',RK.F,RK.N,sg*.050,sg*(pi-.085),-.735,Y1,wr,1.,.0006,.0062,tepi=(0,1,1,1),lebar=.040,jarak=.0375,na=61,nv=33,boleh=lambda a,b:b<-.84,**atr)
print('paku rok',n_); o={n:m[:3] for n,m in K.hasil().items()}; simpan('rok.npy',o); jumlah(o)
# ================= lidah depan dan lidah kiri, di atas jaket dan rok =================
K=Kaku(); F2=np.full_like(FB,.2); campur(F2,FB-.0120,loB); yy=lo[1]+h*np.arange(n[1]); campur(F2,np.where(yy[None,:,None]>YJ-.006,R.bz-.0030,.2).astype(F4),lo); R2=Rok(F2,loB,h,-1.06,-.640,ruang=.0015)
def lidah(t0,ya,yb,ha,hb): 
    hw=lambda y:ha+(hb-ha)*(y-ya)/(yb-ya); F=lambda a,y:R2.F(t0+np.asarray(a)*hw(np.asarray(y,float))/.200,y); return F,arah_luar(F,lambda Q:(Q-[0,0,R2.CZ])*[1,0,1]),.5*(ha+hb)
n_=0
for t0,ya,yb,ha,hb in((0.,-.715,-.985,.078,.108),(pi/2,-.735,-.940,.070,.074)): F,Nn,w=lidah(t0,ya,yb,ha,hb); n_+=lembar_paku(K,'lidah',F,Nn,-1,1,ya,yb,w,1.,.0012,.0058,lebar=.026,jarak=.036,na=17,nv=17,**atr)
print('paku lidah',n_); o={n:m[:3] for n,m in K.hasil().items()}; simpan('lidah.npy',o); jumlah(o)
# ================= pelindung bahu dan ketiak =================
KA=Kaku(); B=Bahu(R,sudut=104,panjang=.330,mulai=-.004); cs=.98; n_=lembar_paku(KA,'bahu',B.F,B.N,-cs,cs,.002,.290,B.lebar/2,1.,.0080,.0062,lebar=.030,jarak=.0365,na=41,nv=23,**atr)
for c in(-.40,0,.40): 
    cc=np.array([c]*2); p=di_permukaan(B.F,B.N,cc,np.array([.016,.002]),.0160); e_=p[1]+u_(p[1]-p[0])*.020; e_=KZ.tempel(e_-[.004,0,0],.0030); KA.pipa('bahu__tali_hitam',np.stack([p[0],p[1],(p[1]+e_)/2+[0,.003,0],e_]),.0024,ns=6); KA.bola('bahu__kuningan',p[0],.0058,(1,1,1),1)
c=np.linspace(2.45,3.5,9); u=np.linspace(-1,1,17); s=np.linspace(-.165,-.004,12); G=np.concatenate([R.F(0,c[:,None],s[None]),R.F(1,c[::-1][1:,None],s[None])]); G=N.gaussian_filter(G,(1,1,0),mode='nearest'); F=dari_tabel(u,s,G); Nn=arah_luar(F,lambda Q:(Q-[.06,0,-.015])*[1,0,1]); n_+=lembar_paku(KA,'ketiak',F,Nn,-1,1,s[0],s[-1],1.05*R.LK,1.,.0030,.0052,lebar=.022,jarak=.034,na=17,nv=11,**atr)
B_={n:sambung([m[:3],tuple(cermin([m[:3]])[0])]) for n,m in KA.hasil().items()}; print('paku bahu',2*n_); simpan('bahu.npy',B_); jumlah(B_)
# ================= sabuk kulit dengan kait kuningan =================
K=Kaku(); YS=-.560; F=lambda a,y:R.cincin(np.asarray(y,float)+0*np.asarray(a),np.asarray(a,float)+0*np.asarray(y)); Nn=arah_luar(F,lambda Q:(Q-[0,0,R.CZ])*[1,0,1]); A=np.linspace(-pi,pi,121); relief_(K,'sabuk__kulit_hitam',F,Nn,A,np.linspace(YS-.016,YS+.016,5),.0050,.0030)
for y in(YS-.0150,YS+.0150): K.pipa('sabuk__kulit_hitam',di_permukaan(F,Nn,A[:-1],y,.0076),.0017,True,ns=5)
kt=lambda w,t_: np.stack([w*np.sign(np.cos(t_))*np.abs(np.cos(t_))**.6,.0175*np.sign(np.sin(t_))*np.abs(np.sin(t_))**.6],1)
for t0 in(-.16,.16): panel_(K,'sabuk__kuningan',F,Nn,np.array([t0,YS]),kt(.11,np.linspace(0,2*pi,25)[:-1]),.0086,.0022,nr=5,uv=False)
p=di_permukaan(F,Nn,np.linspace(-.10,.10,7),YS,.0125); K.pipa('sabuk__kuningan',p,.0036,ns=7)
o={n:m[:3] for n,m in K.hasil().items()}; simpan('sabuk.npy',o); jumlah(o)
