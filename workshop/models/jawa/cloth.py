# celana bergaris, baju dalam putih, jaket bergaris, dan kain batik -> kain.npy, luar.npz
from toolkit import *
K_=Kain(); buat=K_.buat; K=Kaku(); ur=lambda v:np.asarray(v,float)
with antre():
    # ================= celana ketat sampai mata kaki =================
    m=irisan(-1.62,-.58,('dT','no')); g=m.g; X,Y,Z,dT,no=m.X,m.Y,m.Z,m.dT,m.no; aX=np.abs(X); kc=g.S(np.minimum(g.S(g.tutup(dT,.040,.005,2,True),.006),dT+.008),.005); wq=ss((-.95-Y)/.15)*ss((Y+1.52)/.10); cx=np.interp(Y,[-1.573,-1.139,-.725],[.203,.151,.120]); ak=np.arctan2(aX-cx,Z+.033); kl=kc-.0056-.0040*wq*(1+.2*no)-.0012*np.sin(Y*2*np.pi/.045+1.5*np.sin(ak)+no)*ss((-1.36-Y)/.08); kl=np.minimum(np.maximum(g.S(kl.astype(F4),.003),.0030-aX-.10*ss((Y-(yC-.090))/.03)),dT-.0042).astype(F4)
    buat(g,'celana__lurik',mx(kl,-(kl+.0052),Y+.640,-1.545-Y),16000,lambda c:np.stack([np.arctan2(np.abs(c[:,0])-np.interp(c[:,1],[-1.573,-1.139,-.725],[.203,.151,.120]),c[:,2]+.033)/(2*np.pi)*5,-c[:,1]/.20],1),5); klS=np.minimum(kl,.2); gl_=g
    m=irisan(-1.26,.16); g=m.g; X,Y,Z,dT,dA,no=m.X,m.Y,m.Z,m.dT,m.dA,m.no; del m; aX=np.abs(X); ang=np.arctan2(X,Z+.01); kl=sampel(klS,gl_.lo,gl_.h,np.stack([X,Y,Z],-1),.2).astype(F4); del klS
    # ================= baju dalam putih berkerah pendek =================
    d1=np.maximum(np.minimum(dT,kl),Y+.098); kt=np.minimum(g.S(g.tutup(d1,.050,.004,2,True),.008),d1+.001)-.0042; ds=np.minimum(kt,dA-.0034); kt=np.where(Y>-.36,np.minimum(g.S(ds.astype(F4),.004),ds+.0008),kt).astype(F4); _f=u_(P['elbow']-P['shoulder']); _s=(aX-P['shoulder'][0])*_f[0]+(Y-P['shoulder'][1])*_f[1]+(Z-P['shoulder'][2])*_f[2]; rho=np.sqrt(np.maximum((aX-P['shoulder'][0])**2+(Y-P['shoulder'][1])**2+(Z-P['shoulder'][2])**2-_s**2,0)).astype(F4)
    kt=np.minimum(g.S(kt,.004),d1-.0040).astype(F4); lk=mx(aX-.196,mn(Y+.388,.070-rho,_s-.012)).astype(F4); TB=np.clip(np.sqrt(sum(d*d for d in np.gradient(kt,g.h))),1,1.8); buat(g,'kotan__kain_putih',mx(kt,-(kt+.0060*TB),Y-(-.112-.10*np.clip(Z,-.08,.05)),lk,-.700-Y),20000); buat(g,'kotan__kain_putih',mx(kt-.0016,-(kt+.0030),aX-.012,np.where(Z>0,-.05,.05).astype(F4),Y+.130,-.690-Y),2500)
    # ================= jaket ketat berlengan panjang =================
    U=np.minimum(kt,d1); bas=g.S(g.tutup(U,.070,.005,2,True),.010); f1=u_(P['elbow']-P['shoulder']); f2=u_(P['hand']-P['elbow']); L1=np.linalg.norm(P['elbow']-P['shoulder']); s1=(aX-P['shoulder'][0])*f1[0]+(Y-P['shoulder'][1])*f1[1]+(Z-P['shoulder'][2])*f1[2]; s2=(aX-P['elbow'][0])*f2[0]+(Y-P['elbow'][1])*f2[1]+(Z-P['elbow'][2])*f2[2]
    bdn=np.minimum(bas-.0072,U-.0050); bdn=jatuh_kain(g,g.S(bdn.astype(F4),.005),-.62); bdn=np.minimum(bdn,U-.0044).astype(F4); lg=g.S(dA,.005)-.0082-.0024*bump(s2,-.25,.16,.10,.10)-.0012*np.sin(s2*2*np.pi/.030+1.3*np.sin(ang*3)+no)*ss((s2+.02)/.06)-.0008*(1+np.sin(Y*66+1.5*no)); lg=np.where(aX>.12,lg,.2).astype(F4)
    b2=np.where((Y<-.36)&(aX>.10),np.maximum(bdn,.005-lg),bdn); kh=np.clip(.5+.5*(lg-b2)/.012,0,1); jk=lg*(1-kh)+b2*kh-.012*kh*(1-kh); jk=np.where(Y<-.45,np.minimum(b2,lg),jk); jk=np.minimum(g.S(jk.astype(F4),.0035),jk+.0015).astype(F4)
    HB=-.700; vw=lambda y:np.interp(y,[-.60,-.545,-.40,-.25,-.16,-.10],[.001,.004,.028,.056,.066,.068]); V=np.where(Z>0,vw(Y)-aX,-.05).astype(F4); blk=Y-(-.118+.13*np.clip(-Z,-.05,.06)); lim=np.where((aX>.17)&(lg<bdn+.010),s2-.224,-.05); TB=np.clip(np.sqrt(sum(d*d for d in np.gradient(jk,g.h))),1,1.8); kulit_=mx(jk,-(jk+.0050*TB),blk,HB-Y,V,lim).astype(F4); lgn=mn(s1-.012,b2-lg,.5*(aX-.10)).astype(F4)      # positif di lengan
    buat(g,'baju__lurik',mx(kulit_,lgn),15000,lambda c:np.stack([np.arctan2(c[:,0],c[:,2]+.01)/(2*np.pi)*9,-c[:,1]/.20],1),9)
    def uvl(c): a=np.abs(c[:,0]); s1=(a-P['shoulder'][0])*f1[0]+(c[:,1]-P['shoulder'][1])*f1[1]+(c[:,2]-P['shoulder'][2])*f1[2]; s2=(a-P['elbow'][0])*f2[0]+(c[:,1]-P['elbow'][1])*f2[1]+(c[:,2]-P['elbow'][2])*f2[2]; k=ss((s1-L1+.05)/.10); return np.stack([(s1*(1-k)+(L1+s2)*k)/.106,(c[:,2]+c[:,1]*.3)/.20],1)
    buat(g,'baju__lurik',mx(kulit_,-lgn),15000,uvl); pl=lambda t,*a:buat(g,'baju__tepi_jaket',mx(jk-.0012,-(jk+.0034*TB),HB-Y,*a),t)
    pl(6000,np.where(Z>0,mx(V+.0004,-(V+.0110)),1.).astype(F4),blk+.0006); pl(1800,blk+.0006,-(blk+.009),V); pl(1200,(.212-s2).astype(F4),(s2-.2255).astype(F4),(.17-aX).astype(F4),(lg-bdn-.010).astype(F4))
    # ================= kain batik: rok berlipat sampai bawah lutut =================
    U=np.minimum(np.minimum(np.where(Y>HB,bdn-.0004,.2),kl),dT); rk=g.S(g.tutup(U.astype(F4),.200,.014,2,True),.012); rk=jatuh_kain(g,rk.copy(),-.80); bw=np.clip((-.62-Y)/.60,0,1); lp=np.abs(np.sin(ang*6+.6*no+.4))**.8; dpn=ss((np.cos(ang-.35)-.30)/.5); kb=rk-.0062-.030*bw-.016*bw*lp*(.35+.65*dpn)-.0050*np.abs(np.sin(ang*11+1.))*ss((-.66-Y)/.08)*dpn; kb=np.minimum(g.S(kb.astype(F4),.004),U-.0056).astype(F4)
    YB=-1.205+.022*np.cos(ang-.2)-.012*np.sin(ang*2); TB=np.clip(np.sqrt(sum(d*d for d in np.gradient(kb,g.h))),1,1.9).astype(F4); uvb=lambda c:np.stack([np.arctan2(c[:,0],c[:,2]+.01)/(2*np.pi)*4,-c[:,1]/.33],1); buat(g,'kain__batik',mx(kb,-(kb+.0052*TB),Y+.560,YB-Y),22000,uvb,4)
    np.savez(SINI+'luar.npz',jk=np.minimum(jk,.2).astype(F4),bd=np.minimum(bdn,.2).astype(F4),kb=np.minimum(kb,.2).astype(F4),kt=np.minimum(kt,.2).astype(F4),lo=g.lo,h=g.h)
q=np.load(SINI+'luar.npz'); lo,h=q['lo'],float(q['h'])
from scipy.interpolate import RegularGridInterpolator as RG
def depan(F,xs,ys,hal=1.): Xg,Yg=np.meshgrid(xs,ys,indexing='ij'); o=np.stack([Xg,Yg,0*Xg],-1).reshape(-1,3); r=radius(F,lo,h,o,np.broadcast_to([0,0,1.],o.shape),.36).reshape(Xg.shape); r=N.gaussian_filter(np.where(np.isfinite(r),r,0),hal,mode='nearest'); f=RG((xs,ys),r,bounds_error=False,fill_value=None); return lambda c:np.stack([c[...,0],c[...,1],f(c[...,:2]).reshape(c.shape[:-1])+c[...,2]],-1)
DJ=depan(q['jk'],np.linspace(-.14,.14,57),np.linspace(-.64,-.12,105)); DK=depan(q['kt'],np.linspace(-.05,.05,21),np.linspace(-.68,-.11,115))
kc=lambda nm,ke,x,y,R,t:(lambda p,p2,p3:(lambda n,a:bubut(K,nm,np.array([-.8,0,.6,1.,1.05])*t,np.array([.85,1.,.86,.45,.02])*R,12,np.stack([a,n,np.cross(a,n)],1),p))(u_(np.cross(p2-p,p3-p)),u_(p2-p)))(ke(np.array([x,y,.0012])),ke(np.array([x+.006,y,.0012])),ke(np.array([x,y+.006,.0012])))
for y in np.linspace(-.146,-.545,14): kc('kotan__kancing_kecil',DK,0.,y,.0048,.0040)
for y in np.linspace(-.185,-.550,10): kc('baju__emas',DJ,-(float(vw(y))+.0065),y,.0062,.0062)
for y in np.linspace(-.205,-.430,5): x=float(vw(y))+.004; e=np.linspace(0,1,13); K.pipa('baju__gelung',DJ(np.concatenate([np.stack([x+.040*e,y+.0050+0*e,.0022+.0016*np.sin(np.pi*e)],1),np.stack([x+.040-.040*e,y-.0050+0*e,.0022+.0016*np.sin(np.pi*e)],1)])),.0026,True,ns=6)
# ================= ujung kain yang menjuntai lebih rendah di depan kiri =================
xs=np.linspace(-.20,.24,89); FD=depan(q['kb'],xs,np.linspace(-1.19,-.62,100),2.); YA,YZ=-.690,-1.400
def Uj(a,v): a,v=np.broadcast_arrays(ur(a),ur(v)); y=YA+(YZ-YA)*v*(1-.30*np.clip(-a,0,1)**1.2-.16*np.clip(a,0,1)); x=.050+.012*v+a*(.040+.062*np.sin(np.pi*np.clip(v*.62+.02,0,1))); yc=np.maximum(y,-1.175); p=FD(np.stack([x,yc,.0060+.0120*np.cos(a*np.pi*2.2+.5)*np.clip(v*2.5,.12,1)+.010*np.clip(v*2.5,0,1)],-1)); p[...,1]=y; p[...,2]+=.10*(y-yc); return p
K.lembar('kain__batik',Uj,np.linspace(-1,1,45),np.linspace(0,1,61),0.,.0020,lambda Q:0*Q+[0,0,1.],uv=lambda a,v:np.stack([ur(a)*.35+.3,ur(v)*2.1],-1))
o=K_.o
for n,m_ in K.hasil().items(): m_=m_[:4] if n.endswith(('__batik','__lurik')) else m_[:3]; o[n]=sambung([o[n],m_]) if n in o else m_
simpan('kain.npy',o); jumlah(o)
