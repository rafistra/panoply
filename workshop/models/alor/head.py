# pita kepala manik, tabung rambut berlilit rotan merah, sisir berjumbai, dan bulu ayam -> kepala.npy
from toolkit import *
m=irisan(-.10,.16,('dT','no')); g=m.g; X,Y,Z=g.X,g.Y,g.Z; K_=Kain(); K=Kaku(); rng=np.random.default_rng(9)
kp=np.minimum(g.S(g.tutup(m.dT,.030,.004,2,True),.005),m.dT+.001); v=(Y-(.052+.16*Z))/.0235; pt=kp-.0078-.0012*np.sqrt(np.clip(1-v**2,0,1)); K_.buat(g,'pita__pita_manik',mx(pt,-(kp-.0010),np.abs(v)-1),7000,lambda c:np.stack([np.arctan2(c[:,0],c[:,2]+.01)/(2*np.pi)*9,.5-(c[:,1]-(.052+.16*c[:,2]))/.047],1),9)
# tabung pelepah di puncak belakang kepala
ax=u_(np.array([0,.80,-.60])); e1=np.array([1.,0,0]); e2=np.cross(ax,e1); B0=np.array([0,.090,-.062]); LT=.165; a=np.linspace(0,2*np.pi,41); tt=lambda a,l,r:B0+(np.asarray(l,float)[...,None])*ax+(r*np.cos(a))[...,None]*e1+(r*np.sin(a))[...,None]*e2
rr=lambda l:.0400-.0050*np.clip(l/LT,0,1); S=lambda a,v:tt(a,v*LT,rr(v*LT)); lr=lambda Q:Q-(B0+((Q-B0)@ax)[...,None]*ax); K.lembar('tabung__tabung',S,a,np.linspace(0,1,9),0.,.0028,lr); K.lembar('tabung__rambut',lambda a,q:tt(a,0*q+LT-.006,rr(LT)*q),a,np.linspace(.02,1,5),0.,.0012,lambda Q:0*Q+ax)
s=np.linspace(0,1,170); w=s*2*np.pi*8; K.pipa('tabung__lilitan',tt(w,.045+s*(LT-.055),rr(.045+s*(LT-.055))+.0036),.0024,ns=6)
for l in(.034,.040,LT-.004): K.pipa('tabung__lilitan',tt(a[:-1],0*a[:-1]+l,rr(l)+.0036),.0024,True,ns=6)
for i in range(110):      # rambut menyembul dari ujung tabung
    r=.032*np.sqrt(rng.uniform()); f=rng.uniform(0,2*np.pi); p0=B0+ax*(LT-.008)+r*np.cos(f)*e1+r*np.sin(f)*e2; d=u_(ax+(np.cos(f)*e1+np.sin(f)*e2)*r/.032*1.1+rng.normal(0,.15,3)); L=rng.uniform(.035,.060); K.pipa('tabung__rambut',np.array([p0,p0+d*L*.5,p0+d*L+[0,-.010*r/.032,0]]),[.0024,.0022,.0008],ns=4)
# sisir bambu dengan jumbai rambut kambing putih, terselip di pangkal tabung sebelah kiri
sd=u_(np.array([.62,.76,-.18])); P=np.array([.030,.098,-.030]); wd=u_(np.cross(sd,[0,0,1.])); nd=np.cross(sd,wd); ke=lambda c:P+np.asarray(c)[...,:1]*wd+np.asarray(c)[...,1:2]*sd+np.asarray(c)[...,2:]*nd; keping(K,'sisir__bambu',[[-.017,.0],[.017,.0],[.012,.110],[.006,.170],[-.006,.170],[-.012,.110]],-.0018,.0018,ke)
for i in range(4): y=.050+.018*i; K.pipa('sisir__lilitan',ke(np.array([[-.016,y,.0024],[.016,y,.0024],[.016,y,-.0024],[-.016,y,-.0024]])),.0012,True,ns=5)
for i in range(64): f=rng.uniform(0,2*np.pi); d=u_(sd+.55*(np.cos(f)*wd+np.sin(f)*nd)*rng.uniform(.2,1)); p0=P+sd*.166+rng.normal(0,.0022,3); L=rng.uniform(.060,.095); K.pipa('sisir__jumbai',np.array([p0,p0+d*L*.5,p0+d*L+[0,-.022,0]]),[.0012,.0014,.0005],ns=4)
# bulu ayam jago hitam dan putih di sekeliling pangkal tabung
for i in range(12): f=np.sign(i-5.5)*(.34+.66*(abs(i-5.5)-.5)/5); B=B0+ax*.030+e1*.038*np.sin(f*2.2)-e2*.030*np.cos(f*2.2)*0+np.array([0,0,-.030*np.cos(f*2.2)]); bulu(K,'bulu__'+('bulu_putih' if i%4==1 else 'bulu_hitam'),B,u_([np.sin(f*2.0)*1.1,1.,-.55]),u_([np.sin(f*2.0)*1.6,-.35,-.75]),rng.uniform(.15,.21),.0085,13)
o={n:m_[:3] for n,m_ in K.hasil().items()}; o.update(K_.o); simpan('kepala.npy',o); jumlah(o)
