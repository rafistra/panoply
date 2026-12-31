# celana pendek, ikat pinggang berlapis, dan baju serat kaku bertepi merah dengan cakram kerang -> kain.npy, luar.npz
from toolkit import *
K_=Kain(); buat=K_.buat; K=Kaku()
with antre():
    m=irisan(-1.26,.16); g=m.g; X,Y,Z,dT,dA,no=m.X,m.Y,m.Z,m.dT,m.dA,m.no; del m; aX=np.abs(X); ang=np.arctan2(X,Z+.01)
    # ================= celana pendek longgar sampai lutut =================
    kc=g.S(np.minimum(g.S(g.tutup(dT,.045,.006,2,True),.008),dT+.010),.005); wq=ss((-.82-Y)/.12); kl=kc-.0060-.0150*wq*(1+.12*no)-.0026*np.sin(np.arctan2(aX-J['knee'][0],Z-J['knee'][2])*6+no)*wq; kl=np.minimum(np.maximum(g.S(kl.astype(F4),.003),.0035-aX-.10*ss((Y-(yC-.110))/.03)),dT-.0040).astype(F4)
    YB=-1.120; buat(g,'celana__kain_celana',mx(kl,-(kl+.0058),Y+.640,YB+.008*np.cos(ang*2)-Y),11000)
    # ================= ikat pinggang: kain lebar berkerut mendatar =================
    hp=np.minimum(g.S(g.tutup(np.minimum(dT,kl),.150,.012,2,True),.010),kl+.002); v=(Y+.660)/.070; it=hp-.0050-.0062*np.sqrt(np.clip(1-v**2,0,1))-.0034*np.abs(np.sin(v*7.2+.35*np.sin(ang*2)+.25*np.sin(ang*5+1)+.4*no))**.8; buat(g,'ikat__kain_ikat',mx(it,-(hp-.0005),np.abs(v)-1),9000)
    # ================= baju serat: kaku, tanpa lengan, bahu menonjol, terbuka di depan =================
    d1=np.maximum(np.minimum(np.minimum(dT,kl),np.where(np.abs(v)<1,it,.2)),Y+.120); bas=g.S(g.tutup(d1,.120,.008,2,True),.012); rk=g.S(g.tutup(d1,.200,.014,2,True),.014); w=ss((-.42-Y)/.20); bd=(bas-.0110)*(1-w)+(rk-.0130)*w-.012*np.clip((-.45-Y)/.40,0,1); bd=jatuh_kain(g,g.S(bd.astype(F4),.006),-.55)
    dl=g.S(np.minimum(dA,.2),.006); bh=g.S(np.minimum(bd,g.S(g.tutup(np.minimum(bd+.004,dl-.004),.080,.006,2,True),.008)-.010),.004); wb=ss((Y+.33)/.05); bd=(bd*(1-wb)+bh*wb).astype(F4); bd=np.minimum(bd,d1-.0068).astype(F4); del rk,bas,w,bh
    XA=.186+.022*ss((Y+.30)/.07); lk=np.where(Y>-.360,aX-XA,-.05)      # bahu menonjol keluar
    f1=u_(P['elbow']-P['shoulder']); s1=(aX-P['shoulder'][0])*f1[0]+(Y-P['shoulder'][1])*f1[1]+(Z-P['shoulder'][2])*f1[2]; rho=np.sqrt(np.maximum((aX-P['shoulder'][0])**2+(Y-P['shoulder'][1])**2+(Z-P['shoulder'][2])**2-s1**2,0)).astype(F4)      # lubang lengan: tabung di sekeliling lengan
    nx=np.gradient(bd,g.h,axis=0); lk=np.where(lk>-.5*g.h,lk,lk/np.sqrt(np.clip(1-nx**2,.10,1))); lk=np.where(aX<.10,-.05,mx(lk,mn(Y+.388,.070-rho,s1-.012))).astype(F4)      # jarak sepanjang permukaan, supaya tepi merah sama lebar
    blk=Y-(-.128-.10*np.clip(Z,-.09,.0)); buka_=np.where(Z>0,np.interp(Y,[-.80,-.36,-.24,-.12],[.026,.034,.068,.082])-aX,-.05); kr=X>0
    YK,YL1,YL2,YP=-.735,-.575,-.700,-.800; bwh=np.where(Z>.015,np.where(kr,np.where(X<.088,YL1-Y,YL2-Y),YK-Y),YP-Y); samping=np.where((np.abs(Z-.015)<.09)&(Y<-.60),.0040-np.abs(Z-.015),-.05)
    ct=mx(blk,lk,buka_,bwh,samping).astype(F4); TB=np.clip(np.sqrt(sum(d*d for d in np.gradient(bd,g.h))),1,1.7).astype(F4); buat(g,'baju__serat',mx(bd,-(bd+.0080*TB),ct),20000); buat(g,'baju__kain_merah',mx(bd-.0022,-(bd+.0098*TB),ct-.0022,-(ct+.0110)),20000)
    # bidang bulu gelap di punggung atas dan ban kulit di tepi bawah punggung
    if1=mx(np.where(Z<-.02,-.05,.05),aX-.115,Y+.185,-.405-Y,ct+.012); buat(g,'baju__bulu_gelap',mx(bd-.0046,-(bd-.0004),if1.astype(F4)),7000)
    sg=np.abs(np.sin(ang*9.2)); buat(g,'baju__kulit_ban',mx(bd-.0040+.0030*(sg<.10),-(bd+.0085*TB),Y-(YP+.036),YP-.018-Y,(Z+.012).astype(F4)),6000)
    Fb=np.minimum(bd,.2).astype(F4); np.savez(SINI+'luar.npz',jk=Fb,kl=np.minimum(kl,.2).astype(F4),lo=g.lo,h=g.h)
# ================= cakram kerang, dipasang pada permukaan baju =================
lo,h=g.lo,g.h; Fs=g.S(Fb,.006)
def muka_(x,y,arah):      # titik dan arah luar permukaan baju di (x,y), dilihat dari depan (1), belakang (-1), atau samping
    o=np.array([x,y,0.]) if abs(arah)==1 else np.array([0,y,x]); d=np.array([0,0,float(arah)]) if abs(arah)==1 else np.array([np.sign(arah),0,0.]); r=float(radius(Fs,lo,h,o[None],d[None],.36)[0]); p=o+d*r; e=.012; n=u_(np.array([sampel(Fs,lo,h,(p+e*q)[None])[0]-sampel(Fs,lo,h,(p-e*q)[None])[0] for q in np.eye(3)])); return p,n
rng=np.random.default_rng(7)
def cakram(x,y,arah,R=.0290):
    p,n=muka_(x,y,arah); a=u_(np.cross(n,[0,1.,0])); M=np.stack([a,n,np.cross(a,n)],1); R=R*rng.uniform(.94,1.05); D=.0050
    bubut(K,'baju__kerang',[-.0065,.0010,.0030,.0036,.0030,.0036,.0040,.0034],np.array([.96,1.,.96,.80,.60,.54,.30,.02])*R,20,M,p+n*D); bubut(K,'baju__kerang',[.0020,.0052,.0060,.0060],np.array([.36,.35,.30,.01])*R,14,M,p+n*D); bubut(K,'baju__pasak',[.0040,.0098,.0112,.0114],np.array([.17,.16,.10,.004])*R,9,M,p+n*D)
for y,X_ in((-.345,(-.105,)),(-.405,(-.072,-.132)),(-.468,(-.066,-.1255,-.176)),(-.530,(-.066,-.1255,-.178)),(-.592,(-.066,-.1255,-.180)),(-.654,(-.068,-.1275,-.182)),(-.352,(.100,)),(-.413,(.076,)),(-.442,(.134,)),(-.474,(.074,)),(-.503,(.132,)),(-.535,(.073,))): [cakram(x,y,1) for x in X_]
for y in(-.565,-.628): [cakram(x,y,1) for x in(.1225,.176)]
cakram(.176,-.478,1)
for sg_ in(2,-2):
    for y in(-.440,-.505,-.570): cakram(-.040,y,sg_,.027)
cakram(0,-.300,-1,.034)
# helai bulu pendek di punggung atas, rebah ke bawah
n_=620; bx,by=rng.uniform(-.112,.112,n_),rng.uniform(-.385,-.190,n_); o_b=np.stack([bx,by,0*bx],1); d_b=np.broadcast_to([0,0,-1.],o_b.shape); r_b=radius(Fs,lo,h,o_b,d_b,.36)
for x,y,r in zip(bx,by,r_b):
    jr=np.hypot(x,y+.300)
    if jr<.037: continue
    p=np.array([x,y,-r]); s_=rng.normal(0,.25); L=rng.uniform(.020,.034) if y<-.300 or jr>.070 else .008+.35*max(jr-.040,0); K.pipa('baju__bulu_gelap',p+np.array([[0,0,-.0030],[s_*L*.5,-L*.5,-.0085],[s_*L,-L,-.0050]]),[.0017,.0015,.0004],ns=3)
# jahitan rotan kuning di sepanjang tepi merah dan sambungan pinggang
def jahit(P2,arah=1,d=.0016):
    P2=np.asarray(P2,float); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P2,axis=0),axis=1))]
    for a in np.arange(.008,s[-1]-.012,.0165):
        q=np.stack([np.interp([a,a+.009],s,P2[:,i]) for i in(0,1)],1); A=[muka_(*c,arah) for c in q]; K.pipa('baju__benang_rotan',np.array([A[0][0]-A[0][1]*.0004,.5*(A[0][0]+A[1][0])+A[0][1]*(.0022+d*.7),A[1][0]-A[1][1]*.0004]),.00095,ns=5)
bk=lambda y:np.interp(y,[-.80,-.36,-.24,-.12],[.026,.034,.068,.082])+.0060; yy=np.linspace(-.24,-.725,30); jahit(np.stack([-bk(yy),yy],1)); jahit([[-.034,-.7285],[-.175,-.7285]]); yy=np.linspace(-.24,-.565,24); jahit(np.stack([bk(yy),yy],1)); jahit([[.034,-.5685],[.090,-.5685],[.0945,-.690]]); jahit([[.098,-.6935],[.180,-.6935]])
for x in np.r_[np.arange(-.165,-.045,.021),np.arange(.055,.17,.021)]: jahit([[x-.008,-.6235 if x<0 else -.5985],[x+.010,-.6225 if x<0 else -.5975]])
o=K_.o; [o.__setitem__(n,sambung([o[n][:3],m_[:3]]) if n in o else m_[:3]) for n,m_ in K.hasil().items()]; simpan('kain.npy',o); jumlah(o)
