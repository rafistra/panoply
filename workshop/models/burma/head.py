# topi dalam berlidah penutup telinga dan helm bermenara -> kepala.npy
from toolkit import *
K_=Kain(); K=Kaku(); ur=lambda v:np.asarray(v,float); luar=lambda Q:Q-np.array([0,.05,-.012])
with antre():
    m=irisan(-.42,.16,('dT','no')); d,no=m.dT,m.no; ml,mh=m.g.lo,m.g.h; g=Grid([-.150,-.180,-.170],[.150,.158,.150],.0028); X,Y,Z=g.X,g.Y,g.Z; dT=sampel(d,ml,mh,np.stack([X,Y,Z],-1)).astype(F4); aa=np.abs(np.arctan2(X,Z+.01)).astype(F4)
    cap=np.minimum(g.S(g.tutup(dT,.030,.004,2,True),.005),dT-.0010); c1=(cap-.0052).astype(F4); y0=.046+.10*np.clip(Z,-.1,.12)*.4; TB=np.clip(np.sqrt(sum(t*t for t in np.gradient(c1,g.h))),1,1.6); sh=lambda a,b:mx(c1-a,-(c1+b*TB))
    K_.buat(g,'kabuto_dalam__beludru_merah',mx(sh(0,.0044),(y0-Y).astype(F4)),7000); K_.buat(g,'kabuto_dalam__payet',mx(sh(.0016,.0030),np.abs(Y-y0-.006).astype(F4)-.0062),3500,lambda c:np.stack([np.arctan2(c[:,0],c[:,2]+.01)/(2*np.pi)*5,-c[:,1]/.12],1),5)
    # dua lidah di tiap sisi: satu menutup telinga, satu menutup tengkuk; ujungnya menggulung ke depan
    def lid(a0,w,yb,k): t=np.clip((y0-Y)/(y0-yb),0,1); c=a0-k*t**3; hw=w*(.86+.22*np.sin(np.pi*np.clip(t*1.1,0,1)))*(1-.55*ss((t-.80)/.2))+.035*np.abs(np.sin(t*7)); return mx((np.abs(aa-c)-hw)*.095,yb-Y,Y-y0).astype(F4)
    L=np.minimum(lid(1.50,.36,-.088,.34),lid(2.45,.44,-.112,.20)); L=g.S(L,.003); K_.buat(g,'kabuto_dalam__tepi_hijau',mx(sh(0,.0044),L),4500); K_.buat(g,'kabuto_dalam__payet',mx(sh(.0016,.0030),L+.0065),4500,lambda c:np.stack([np.arctan2(c[:,0],c[:,2]+.01)/(2*np.pi)*5,-c[:,1]/.12],1),5)
# ================= helm: pinggiran lebar, mangkuk lonceng, dan menara =================
hv=np.vstack([np.asarray(MANEKIN['manekin'][0]),np.asarray(K_.o['kabuto_dalam__beludru_merah'][0])]); YR=.062; V=hv[hv[:,1]>YR-.004]; CZ=float((V[:,2].max()+V[:,2].min())/2); rx=np.abs(V[:,0]).max()+.004; rz=np.abs(V[:,2]-CZ).max()+.004; TOP=V[:,1].max(); print('helm',round(rx,4),round(rz,4),'puncak kepala',round(TOP,4),'z',round(CZ,4)); an=np.linspace(0,2*np.pi,73)
def cincin(r,y,rs=1.): return lambda a:np.stack([(rx-.0+r)*np.sin(a),0*a+y,CZ+(rz*(1-ss((y-YR)/.10)*.0)+r)*np.cos(a)],-1)
pr=np.array([[0,0],[.10,.034],[.30,.060],[.55,.082],[.78,.098],[.92,.107],[1.,.113]]); HT=.112      # mangkuk: bagian -> tinggi
def S(a,t): a,t=np.broadcast_arrays(ur(a),ur(t)); r=np.interp(t,[0,.2,.45,.7,.88,1.],[1,.97,.88,.67,.40,.13]); y=YR+HT*np.interp(t,[0,.2,.45,.7,.88,1.],[0,.24,.55,.82,.96,1.05]); return np.stack([rx*r*np.sin(a),y,CZ+rz*r*np.cos(a)],-1)
t=np.linspace(0,1,16); kr=(np.hypot(V[:,0]/rx,(V[:,2]-CZ)/rz)-np.interp(V[:,1],YR+HT*np.interp(t,[0,.2,.45,.7,.88,1.],[0,.24,.55,.82,.96,1.05]),np.interp(t,[0,.2,.45,.7,.88,1.],[1,.97,.88,.67,.40,.13]))).max(); print('tembus (negatif = aman)',round(float(kr),3)); K.lembar('kabuto_helm__emas_pernis',S,an,t,0.,.0026,luar,tepi=False)
def tp(a,v): a,v=np.broadcast_arrays(ur(a),ur(v)); return np.stack([(rx-.002+.100*v)*np.sin(a),YR+.001-.030*np.clip(v,0,None)**1.15+.008*v**4,CZ+(rz-.002+.092*v)*np.cos(a)],-1)
K.lembar('kabuto_helm__emas_pernis',tp,an,np.linspace(0,1,13),0.,.0030,lambda Q:0*Q+[0,1.,0]); e=an[:-1]; K.pipa('kabuto_helm__emas',tp(e,1.),.0030,True,ns=8)
for t0,r in((.02,.0032),(.30,.0022),(.80,.0022)): K.pipa('kabuto_helm__emas',S(e,t0)+luar(S(e,t0))*[.02,0,.02],r,True,ns=6)
# lingkaran bunga kecil, lalu dua belas daun tegak
for j in range(20):
    b=2*np.pi*j/20; p=S(b,.10); n=u_(luar(p)*[1,.0,1]); K.bola('kabuto_helm__'+('permata' if j%2 else 'permata_hijau'),p+n*.0050,.0050,(1,1,1),1); [K.bola('kabuto_helm__emas',p+n*.0035+np.array([0,.0072*np.sin(q_),0])+np.cross([0,1.,0],n)*.0072*np.cos(q_),.0034,(1,1,1),0) for q_ in np.arange(5)*2*np.pi/5+.3]
for j in range(12):
    b=2*np.pi*(j+.5)/12; B0=S(b,.17); n=u_(luar(B0)*[1,0,1]); B0=B0+n*.0045; tg=np.cross([0,1.,0],n); ax=u_(np.array([0,1.,0])+n*.02); w=lambda v:np.interp(v,[0,.15,.35,.6,.72,.80,.9,1],[.0050,.0105,.0130,.0070,.0030,.0052,.0032,.0004]); Sf=lambda u,v,s=1.,o_=0.:(lambda u,v:B0+(v*.074*(s if s==1 else .62)+(0 if s==1 else .008))[...,None]*ax+(u*w(v*(1 if s==1 else .62))*s)[...,None]*tg+(o_+.0020*(1-u**2))[...,None]*n)(*np.broadcast_arrays(ur(u),ur(v)))
    K.lembar('kabuto_helm__emas',Sf,np.linspace(-1,1,5),np.linspace(0,1,12),0.,.0018,lambda Q,n=n:0*Q+n); K.lembar('kabuto_helm__permata',lambda u,v:Sf(u,v,.55,.0014),np.linspace(-1,1,3),np.linspace(.02,.98,7),0.,.0012,lambda Q,n=n:0*Q+n)
# menara: batang bubut, untaian daun kecil, dan panji mungil
Y0=YR+HT*1.05-.004; hs=np.array([0,.006,.012,.020,.030,.040,.060,.080,.092,.098,.104,.110,.120,.235,.240]); rs=np.array([.0170,.0190,.0165,.0110,.0125,.0100,.0072,.0055,.0062,.0095,.0095,.0060,.0034,.0018,.0003])*1.; bubut(K,'kabuto_helm__emas',hs,rs,18,np.eye(3),np.array([0,Y0,CZ]))
for i,yy in enumerate(np.linspace(.128,.190,5)):
    R=.0165-.0020*i; K.pipa('kabuto_helm__emas',np.array([0,Y0+yy,CZ])+np.stack([.0046*np.cos(e[::9]),0*e[::9],.0046*np.sin(e[::9])],1),.0012,True,ns=5)
    for j in range(4):
        b=j*np.pi/2+i*.4; dd=np.array([np.cos(b),0,np.sin(b)]); c=np.array([0,Y0+yy,CZ])+np.stack([dd*x+np.array([0,y,0]) for x,y in((.002,0),(R*.55,.0035),(R*.9,-.0005),(R,-.0060))]); K.pipa('kabuto_helm__emas',c,np.array([.0012,.0015,.0022,.0004]),ns=5)
pj=lambda u,v:(lambda u,v:np.stack([.0015+.040*v,Y0+.207+.0085*u*(1-.75*v)+.005*np.sin(v*5),CZ+.003*np.sin(v*6)],-1))(*np.broadcast_arrays(ur(u),ur(v))); K.lembar('kabuto_helm__emas',pj,np.linspace(-1,1,5),np.linspace(0,1,13),0.,.0012,lambda Q:0*Q+[0,0,1.])
o={n:m_[:3] for n,m_ in K.hasil().items()}; o.update({n:(m_ if n.endswith('__payet') else m_[:3]) for n,m_ in K_.o.items()}); al=np.concatenate([np.asarray(m[0]) for n,m in o.items() if 'helm' in n]); print('helm tinggi cm',round(np.ptp(al[:,1])*100,1),'lebar',round(np.ptp(al[:,0])*100,1)); simpan('kepala.npy',o); jumlah(o)
