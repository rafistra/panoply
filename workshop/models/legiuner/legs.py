# celana selutut dan sandal caligae -> kaki.npy
from toolkit import *
K=Kaku(); KN=Kain()
with antre():
    m=irisan(yF-.02,-.60); g=m.g; X,Y,Z,dT,no=m.X,m.Y,m.Z,m.dT,m.no; del m; aX=np.abs(X)
    q=np.load(SINI+'luar_atas.npz'); jk=q['jk']; jr=np.full(g.n,-.2,F4); a0=int(round((g.lo[1]-q['lo'][1])/.004)); b0=max(-a0,0); nn=min(g.n[1]-b0,jk.shape[1]-(a0+b0)); jr[:,b0:b0+nn]=jk[:,a0+b0:a0+b0+nn]; jr[Y<-1.046]=-.2
    kk=np.minimum(g.S(g.tutup(dT,.030,.006,2,True),.006),dT+.004); sis=np.arctan2(aX-J['knee'][0],Z-J['knee'][2]); kc=g.S(kk,.004); kaki=kc-.0075-.0045*bump(Y,yK-.02,yC,.06,.10)*(1+.6*np.sin(sis*7+no)); kaki=np.maximum(g.S(kaki,.004),.0035-aX-.10*ss((Y-(yC-.130))/.03)); kaki=np.maximum(kaki,jr+.0085)
    KB=yK-.052; KN.buat(g,'celana__wol_celana',mx(kaki,-(kaki+.0060),Y+.70,KB-Y),5200); KN.buat(g,'celana__pinggir_celana',mx(kaki-.0012,-(kaki+.0068),np.abs(Y-KB-.004)-.0046,.0-aX-1),1300)
    m=irisan(yF-.03,yA+.20,('dT',)); F_=m.dT; C=Kulit(np.minimum(m.g.S(F_,.002),.2),m.g.lo,m.g.h); g2=m.g
    # sol: garis tepi telapak kaki yang ditutup, tiga lapis kulit
    j0=int(round((yF-g2.lo[1])/g2.h)); al=F_[:,j0:j0+8].min(1); al=N.gaussian_filter(np.minimum(al,.1),1.6)-.0050; al3=np.repeat(al[:,None,:],g2.n[1],1); h_=np.abs(g2.Y-(yF-.0018))-.0045; KN.buat(g2,'caligae__sol',np.maximum(al3,h_),3000)
for n,m in KN.o.items(): K.tambah(n,m)
# upper terbuka: tumit tertutup, pita kulit dari tepi sol ke ikatan di punggung kaki, dan tiga lilitan di mata kaki. Kaki kiri dibuat, kanan dicerminkan
v_=MANEKIN['manekin'][0]; k=(v_[:,0]>0)&(v_[:,1]<yF+.05); c=v_[k][:,[0,2]]; w_,e=np.linalg.eigh(np.cov(c.T)); d=e[:,1]*np.sign(e[1,1]); t_=np.array([d[1],-d[0]]); S_=c@d; T_=c@t_; s0,s1=S_.min(),S_.max(); L=s1-s0; print('kaki cm',round(L*100,1),'arah',d)
def tepi(s,sg): j=np.abs(S_-s)<.010; return (T_[j].max() if sg>0 else T_[j].min())
tengah=lambda s:(tepi(s,1)+tepi(s,-1))/2; dunia_=lambda s,t,y:np.array([d[0]*s+t_[0]*t,y,d[1]*s+t_[1]*t])
def atas(s,t): # titik kulit paling atas pada (s,t)
    y=np.linspace(yA+.045,yF,160); p=np.stack([dunia_(s,t,a) for a in y]); f=C.at(p); i=np.argmax(f<=0); return y[i]
sa=np.linspace(s0+L*.47,s0+L*.86,7); PK=[]; KK=Kaku(); of=.0022
def tali(P_,lebar,off=of,teb=.0022,n=22,nm='caligae__kulit_sandal'):
    p=Cs(np.linspace(0,1,len(P_)),np.array(P_))(np.linspace(0,1,n)); p=C.tempel(p,off); p[1:-1]=(p[:-2]+2*p[1:-1]+p[2:])/4; p=C.tempel(p,off); nn=C.n(p); tg=u_(np.gradient(p,axis=0)); lb=u_(np.cross(nn,tg)); KK.isi(nm,[Sj.pita(p,lb,teb,lebar)]); return p
for i,s in enumerate(sa):
    tc=tengah(s); yt=atas(s,tc+.002); PK.append(np.array([s,tc+.002,yt]))
    for sg in(1,-1):
        e=tepi(s-.012,sg); w=tepi(s,sg)-tc; tali([dunia_(s-.014,e*1.0+sg*.0015,yF+.0035),dunia_(s-.010,tc+w*1.02,yF+.018),dunia_(s-.004,tc+w*.62,max(atas(s,tc+w*.62),yF+.022)),dunia_(s,tc+.002+sg*.006,atas(s,tc+.002+sg*.006))],.0042)
        if i<6: # sambungan memanjang di tengah sisi, membentuk jaring
            s2=sa[i+1]; e2=tepi(s2,sg)-tengah(s2); tali([dunia_(s-.004,tc+w*.66,atas(s,tc+w*.66)),dunia_(s2-.004,tengah(s2)+e2*.66,atas(s2,tengah(s2)+e2*.66))],.0030,off=.0018,n=9)
q_=[dunia_(a,b,y) for a,b,y in PK]; ank=np.array([J['ankle'][0],0,J['ankle'][2]]); depan=[q_[0]+[0,.022,-.010],q_[0]+[0,.046,-.012],q_[0]+[0,.070,-.012]]
# tali ikat bersilang di atas punggung kaki
for sg in(1,-1):
    Z_=[p+np.array([t_[0],0,t_[1]])*(sg*(.0065 if i%2 else -.0065)) for i,p in enumerate(q_[::-1])]; p=C.tempel(Cs(np.arange(len(Z_)),np.array(Z_))(np.linspace(0,len(Z_)-1,50)),.0058); KK.pipa('caligae__tali_kulit',p,.0016,ns=6)
# tumit tertutup: lembar kulit dari tepi sol sampai atas mata kaki
def Sh(a,v):
    a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); sh=np.shape(a); y=yF-.001+(yA+.030-yF-.012*np.cos(a*1.2))*v; R=np.linspace(.12,.0,110); cx=ank[0]-d[0]*.012,ank[2]-d[1]*.012; dr=np.stack([-d[0]*np.cos(a)+t_[0]*np.sin(a),0*a,-d[1]*np.cos(a)+t_[1]*np.sin(a)],-1); cc=np.stack([0*a+cx[0],y,0*a+cx[1]],-1); return cc+dr*(radius(C.F,C.lo,C.h,cc,dr,.14)+0.)[...,None]
A_=np.linspace(-1.75,1.75,31); V_=np.linspace(0,1,13); G=Sh(A_[:,None],V_[None]); rr_=np.linalg.norm((G-np.stack([0*A_+ank[0]-d[0]*.012]*13,1)[...,None]*[1,0,0])*[1,0,1],axis=-1); G=np.stack([N.gaussian_filter(G[...,i],(1.4,1.2),mode='nearest') for i in range(3)],-1); from scipy.interpolate import RegularGridInterpolator as RG
G[:3]=G[:3]; G[:,:3]=G[:,3:4]*[1,0,1]+G[:,:3]*[0,1,0]
fg=[RG((A_,V_),G[...,i]) for i in range(3)]; Sg=lambda a,v:np.stack([f(np.stack(np.broadcast_arrays(np.clip(a,-1.75,1.75),np.clip(v,0,1)),-1)) for f in fg],-1)
KK.isi('caligae__kulit_sandal',lembar(Sg,np.linspace(-1.62,1.62,33),np.linspace(0,1,11),.0022,.0022,lambda P_:P_-[ank[0],0,ank[2]]-[0,0,0]))
# pita serong dari tepi sol ke depan mata kaki
for sg in(1,-1):
    for a,b in((.30,.004),(.40,-.002)): s=s0+L*a; e=tepi(s,sg); tali([dunia_(s,e+sg*.001,yF+.0035),dunia_(s+.010,e*.6+tengah(s)*.4+sg*.012,yF+.045),dunia_(ank[2]+.034+b,tengah(ank[2]+.03)+sg*.018,yA+.012+.0*b),dunia_(ank[2]+.036,tengah(ank[2]+.03)+sg*.004,yA+.024)],.0042)
# lilitan mata kaki
for i,y in enumerate((yA+.030,yA+.056,yA+.082)):
    a=np.linspace(0,2*np.pi,41)[:-1]; dr=np.stack([np.sin(a),0*a,np.cos(a)],-1); cc=np.broadcast_to([ank[0],y,ank[2]],dr.shape)+np.stack([0*a,.006*np.cos(a),0*a],1); r=radius(C.F,C.lo,C.h,cc,dr,.12); r=N.gaussian_filter1d(np.maximum(r,N.gaussian_filter1d(r,2,mode='wrap')),1.2,mode='wrap'); p=cc+dr*(r+.0034)[:,None]; p=np.vstack([p,p[:2]]); KK.isi('caligae__kulit_sandal',[Sj.pita(p,np.repeat([[0,1.,0]],len(p),0),.0022,.0046)])
for sg in(-1,1): # pita tegak yang menghubungkan lilitan
    for az in(.95,2.2): y=np.linspace(yA+.004,yA+.084,9); dr=np.array([np.sin(sg*az),0,np.cos(sg*az)]); cc=np.stack([0*y+ank[0],y,0*y+ank[2]],1); r=radius(C.F,C.lo,C.h,cc,np.broadcast_to(dr,cc.shape),.12); r=N.maximum_filter1d(r,3); p=cc+dr*(r+.0024)[:,None]; KK.isi('caligae__kulit_sandal',[Sj.pita(p,np.repeat([np.cross(dr,[0,1.,0])],9,0),.0020,.0042)])
p=np.array([q_[0]+[0,.002,.0],depan[0],depan[1],depan[2]]); p=C.tempel(Cs(range(4),p)(np.linspace(0,3,14)),.0036); KK.pipa('caligae__tali_kulit',p,.0024,ns=6); simpul(KK,'caligae__tali_kulit',C.tempel(depan[2],.0062),C.n(np.array(depan[2])),[0,1,0],.020,.0014)
for n,L_ in KK.Z.items(): K.isi(n,L_); K.isi(n,cermin(L_))
# paku sol besi
rng=np.random.default_rng(4)
for s in np.arange(s0+.012,s1-.008,.0145):
    for t in np.arange(tepi(s,-1)+.008,tepi(s,1)-.006,.0140):
        if L*.36<s-s0<L*.55 and abs(t-tengah(s))<.012: continue
        p=dunia_(s,t,yF-.0061); [paku(K,'caligae__besi_paku',(p*[x,1,1])[None],[0,-1,0],.0042,.0012) for x in(1,-1)]
simpan('kaki.npy',K.hasil()); jumlah(K.hasil())
