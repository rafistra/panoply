# sabuk, pedang bercincin dalam sarung, tombak, dan perisai besar Valsgärde 8 (ruang sendiri) -> bawaan.npy, perisai.npy
from toolkit import *
W=np.radians; K=Kaku(); q=np.load(SINI+'luar_atas.npz'); lo,h=q['lo'],float(q['h']); CZ=-.015; YS=-.590; mrk=lambda S,ct,m:m if ((m[0].reshape(S.shape)-ct)*m[1].reshape(S.shape))[1:-1].sum()>0 else (m[0],-m[1],m[2][:,::-1])
def balok(kk,nm,y,w,t,pang=3.,z=0.,x=0.,uv=None,nn=24):      # balok berpenampang superelips sepanjang y, ujungnya tertutup
    a=np.linspace(0,2*np.pi,nn+1)[:-1]; y,w,t,x,z=[np.broadcast_to(np.asarray(v,float),np.shape(y)).astype(float) for v in(y,w,t,x,z)]; sq=lambda v:np.sign(v)*np.abs(v)**(2/pang); S=np.stack([x[:,None]+w[:,None]*sq(np.cos(a)),np.repeat(y[:,None],nn,1),z[:,None]+t[:,None]*sq(np.sin(a))],-1); S=np.concatenate([0*S[:1]+S[:1].mean(1,keepdims=True),S,0*S[-1:]+S[-1:].mean(1,keepdims=True)]); m=mrk(S,S.mean(1,keepdims=True),kisi(S,True)); kk.tambah(nm,m[:3]+((uv(m[0]),) if uv else ()))
def putar(m,R,T=0.): return (np.asarray(m[0])@R.T+T,np.asarray(m[1])@R.T)+tuple(m[2:])
# ================= sabuk =================
def ring(y,off,n=145): a=np.linspace(0,2*np.pi,n); d=np.stack([np.sin(a),0*a,np.cos(a)],-1); c=np.array([0,y,CZ]); r=radius(np.minimum(q['bz'],.2),lo,h,np.broadcast_to(c,d.shape),d,.42); r[-1]=r[0]; r=np.r_[np.maximum(N.gaussian_filter1d(r[:-1],3,mode='wrap'),r[:-1]-.001),0]; r[-1]=r[0]; return a,r+off
RR=[ring(YS+.0125*v,.0014) for v in np.linspace(-1,1,5)]; A0=RR[0][0]; R0=np.max([r for _,r in RR],0)
def Sb(t,v,o=0.): t,v=np.broadcast_arrays(np.asarray(t,float),np.asarray(v,float)); r=np.interp(np.mod(t,2*np.pi),A0,R0)+o; return np.stack([r*np.sin(t),YS+.0125*v+0*t,CZ+r*np.cos(t)],-1)
luar=lambda Q:(Q-[0,0,CZ])*[1,0,1]; K.lembar('sabuk__kulit_sabuk',Sb,np.linspace(0,2*np.pi,121),np.linspace(-1,1,5),0.,.0034,luar); K.lembar('sabuk__kulit_sabuk',lambda t,v:Sb(t,v,.0036),np.linspace(-W(26),W(2),15),np.linspace(-.94,.94,5),0.,.0028,luar)
p=np.array([Sb(a,b_,.0072) for a,b_ in((.10,-1.12),(.10,0),(.10,1.12),(.05,1.42),(-.045,1.30),(-.045,0),(-.045,-1.30),(.05,-1.42))]); K.pipa('sabuk__emas',Cs(np.arange(9),np.vstack([p,p[:1]]),bc_type='periodic')(np.linspace(0,8,41)[:-1]),.0026,True,ns=8); K.pipa('sabuk__emas',np.array([Sb(a,0,o) for a,o in((-.052,.0112),(.02,.0100),(.108,.0106))]),.0019,ns=7)
K.lembar('sabuk__emas',lambda t,v:Sb(t,v,.0036),np.linspace(.085,.24,7),np.linspace(-.90,.90,4),0.,.0024,luar); [K.bola('sabuk__emas',Sb(t,v,.0062),.0021,(1,1,.8),1) for t in(.13,.215) for v in(-.55,.55)]
# ujung sabuk menjuntai dari gesper, melipat di belakang sabuk
def jatuh(t,y0,y1,off,n=16): y=np.linspace(y0,y1,n); d=np.array([np.sin(t),0,np.cos(t)]); p=np.stack([np.sin(t)*.05+0*y,y,CZ+np.cos(t)*.05+0*y],1); r=radius(np.minimum(q['bz'],.2),lo,h,p,np.broadcast_to(d,p.shape),.34); r=N.maximum_filter1d(r,3); return p+d*(r+off)[:,None]
t0=-W(26); p=np.concatenate([[Sb(t0,.2,.0078),Sb(t0-.02,-1.05,.0076)],jatuh(t0-.03,YS-.030,-.795,.0040,14)]); p=N.gaussian_filter1d(p,.7,axis=0,mode='nearest'); x_=np.array([np.cos(t0),0,-np.sin(t0)]); K.isi('sabuk__kulit_sabuk',[Sj.pita(p,np.repeat(x_[None],len(p),0),.0026,.0112)]); e=p[-4:]; K.isi('sabuk__emas',[Sj.pita(e+[0,-.002,0],np.repeat(x_[None],4,0),.0044,.0120)])
p=np.array([Sb(t0+a,b_,o_) for a,b_,o_ in((-.10,0,.0042),(-.088,1.2,.0050),(.088,1.2,.0050),(.10,0,.0090),(.088,-1.2,.0090),(-.088,-1.2,.0080))])
# ================= pedang bercincin: pangkal rendah, cincin ganda, palang berlapis, leher gagang berbentuk mahkota =================
KP=Kaku(); LB,GP=.755,.043; YB=GP+.024; f=lambda t:.0262*(1-.16*t)*np.where(t>.90,np.sqrt(np.clip((1-t)/.10,0,1)),1); em='pedang__emas'; sq=lambda v,p:np.sign(v)*np.abs(v)**(2/p)
def pelat(nm,y,L,tb,pang=2.6,nn=28):      # pelat mendatar berujung bulat: y tinggi tiap lapis, L setengah panjang, tb setengah tebal
    a=np.linspace(0,2*np.pi,nn+1)[:-1]; y,L,tb=[np.asarray(v,float) for v in np.broadcast_arrays(np.asarray(y,float),L,tb)]; S=np.stack([L[:,None]*sq(np.cos(a),pang),np.repeat(y[:,None],nn,1),tb[:,None]*sq(np.sin(a),pang)],-1); S=np.concatenate([0*S[:1]+S[:1].mean(1,keepdims=True),S,0*S[-1:]+S[-1:].mean(1,keepdims=True)]); KP.tambah(nm,mrk(S,S.mean(1,keepdims=True),kisi(S,True))[:3])
def palang(y0,L,tb):      # dua pelat berlapis emas mengapit lapisan tanduk
    r_=lambda y,t:(np.array([y,y+.0004,y+t/2,y+t-.0004,y+t]),np.array([L-.0012,L,L+.0004,L,L-.0012]),np.array([tb-.0012,tb,tb+.0004,tb,tb-.0012])); pelat(em,*r_(y0,.0040)); pelat('pedang__tanduk',np.array([y0+.0036,y0+.0104]),L-.0016,tb-.0014); pelat(em,*r_(y0+.0100,.0040))
    for x in(-.80,-.27,.27,.80): 
        for s_ in(1,-1): KP.pipa(em,np.array([[x*L*.97,y0+.003,s_*(tb*(1-abs(x)**2.6)**(1/2.6)+.0002)],[x*L*.97,y0+.011,s_*(tb*(1-abs(x)**2.6)**(1/2.6)+.0002)]]),.0011,ns=6)
palang(GP+.0050,.0480,.0135); palang(-GP-.0190,.0385,.0125)
yp=-GP-.0186; pelat(em,np.array([yp,yp-.0012,yp-.0060,yp-.0110,yp-.0150,yp-.0175,yp-.0182]),np.array([.0245,.0250,.0222,.0150,.0088,.0060,.0035]),np.array([.0098,.0102,.0094,.0078,.0062,.0046,.0026]),2.4)      # pangkal seperti atap rendah
for s_ in(1,-1): KP.pipa(em,np.array([[s_*.0305,yp-.0008,0],[s_*.0305,yp+.0004,0]]),.0040,ns=10); KP.bola(em,[s_*.0305,yp-.0014,0],.0042,(1,.75,1),2)
a=np.linspace(0,2*np.pi,25)[:-1]; c1=np.array([.0235,yp-.0110,0]); KP.pipa(em,c1+np.stack([.0082*np.cos(a),.0082*np.sin(a),0*a],1),.0031,True,ns=10); c2=c1+[.0088,-.0036,0]; KP.pipa(em,c2+np.stack([.0078*np.cos(a)*.6,.0078*np.sin(a),.0078*np.cos(a)*.8],1),.0031,True,ns=10)      # dua cincin yang saling mengait di pangkal
def leher(y0,arah):      # leher gagang: kerah berhias dengan tepi seperti mahkota lima lekuk
    n_=48; t=np.linspace(0,2*np.pi,n_+1); v=np.linspace(0,1,4); hh=.0130+.0048*np.abs(np.cos(2.5*t)); H_=v[:,None]*hh[None]; w=.0172-.0040*v**.7; d_=.0118-.0022*v**.7
    for o,sg in((0.,1),(-.0009,-1)): S=np.stack([(w[:,None]+o)*np.cos(t),y0+arah*H_,(d_[:,None]+o)*np.sin(t)],-1); m=kisi(S); KP.tambah(em,m[:3] if (m[1]*(m[0]*[1,0,1])).sum()*sg>0 else (m[0],-m[1],m[2][:,::-1]))
    KP.pipa(em,np.stack([(w[-1]+.0002)*np.cos(t[:-1]),y0+arah*hh[:-1],(d_[-1]+.0002)*np.sin(t[:-1])],1),.0009,True,ns=5); KP.pipa(em,np.stack([(w[0]+.0002)*np.cos(t[:-1]),0*t[:-1]+y0+arah*.0012,(d_[0]+.0002)*np.sin(t[:-1])],1),.0014,True,ns=6)
leher(GP+.0048,-1); leher(-GP-.0048,1)
y=np.linspace(-GP-.0045,GP+.0045,58); balok(KP,'pedang__gagang',y,.0124-.0012*(y/GP)**2+.0005*np.sin(y*2*np.pi/.0045),.0090+.0005*np.sin(y*2*np.pi/.0045),2.3,nn=16)
y=np.r_[np.linspace(YB-.006,YB+LB*.90,22),YB+LB*(1-.10*np.linspace(1,0,11)[1:]**1.5)]; t=np.clip((y-YB)/LB,0,1); w=np.maximum(f(t),.0004); u=np.linspace(-1,1,17); tb=.0026*(1-.35*t); z=tb[:,None]*((1-abs(u)**2.8)[None]-.30*np.exp(-(u/.45)**4)[None]*np.clip((.90-t)/.06,0,1)[:,None])*np.clip(w/.008,0,1)[:,None]
for s_ in(1,-1): S=np.stack([w[:,None]*u,np.repeat(y[:,None],17,1),s_*z],-1); m=kisi(S); KP.tambah('pedang__baja',m[:3] if m[1][:,2].sum()*s_>0 else (m[0],-m[1],m[2][:,::-1]))
y=np.linspace(YB+.001,YB+LB+.014,38); F=lambda y:np.where(y>YB+LB*.92,np.maximum(f(.92)*np.sqrt(np.clip((YB+LB+.016-y)/(LB*.08+.016),0,1)),.006),f(np.clip((y-YB)/LB,0,1)))+.0040; Gt=lambda y:.0080-.0018*(y-YB)/LB; balok(KP,'sarung__kulit_sarung',y,F(y),Gt(y),2.3)
yu=np.linspace(y[-1]-.055,y[-1]+.003,12); balok(KP,'sarung__emas',yu,np.r_[F(yu[:-1])+.0014,.004],np.r_[Gt(yu[:-1])+.0014,.003],2.3); balok(KP,'sarung__emas',YB+np.array([.0005,.0010,.0275,.0280]),F(YB+.01)+np.array([.0004,.0016,.0016,.0004]),Gt(YB)+np.array([.0004,.0016,.0016,.0004]),2.3); [balok(KP,'sarung__emas',YB+k_+np.array([-.0011,-.0004,.0004,.0011]),F(YB+.01)+np.array([.0014,.0026,.0026,.0014]),Gt(YB)+np.array([.0014,.0026,.0026,.0014]),2.3) for k_ in(.003,.0143,.0256)]
YG=(YB+.050,YB+.190)
for y0 in YG: balok(KP,'sarung__tali_kulit',y0+np.array([-.0105,-.0098,.0098,.0105]),F(y0)+np.array([.0004,.0022,.0022,.0004]),Gt(y0)+np.array([.0004,.0022,.0022,.0004]),2.3)
print('pedang cm',round((max(m[0][:,1].max() for n,m in KP.hasil().items() if 'baja' in n)-min(m[0][:,1].min() for m in KP.hasil().values()))*100,1))
G=KP.hasil(); A=np.concatenate([titik_permukaan(m[0],m[2],.006) for n,m in G.items() if 'baja' not in n]); kn=muat('kain.npy'); X=np.concatenate([titik_permukaan(m[0],m[2],.006) for n,m in kn.items()]); ln=(X[:,0]>.215)&(X[:,1]>-.86); kt=cKDTree(X[(X[:,0]>0)&~ln]); best=None
v=MANEKIN['manekin'][0]; v2=np.concatenate([v[(v[:,0]>.20)&(v[:,1]<-.25)],kn['mantel__wol_mantel'][0],kn['mantel__pita_tenun'][0],MANEKIN['tangan'][0]]); v2=v2[(v2[:,0]>.215)&(v2[:,1]>-1.0)]; f1=u_(P['hand']-P['elbow']); pr=(v2-P['elbow'])@f1; Rs,Rk_=sumbu([0,0,1],16),sumbu([0,0,1],-8); bw=np.clip(pr/.04+.5,0,1)[:,None]; u0=v2-P['elbow']; u0=(u0@Rk_.T*bw+u0*(1-bw)+P['elbow']-P['shoulder'])@Rs.T+P['shoulder']; ka=cKDTree(u0)
for yaw in(-12,-6,0,6):
    for pit in(50,58,66,72):
        dr=np.array([np.sin(W(yaw))*np.cos(W(pit)),-np.sin(W(pit)),-np.cos(W(yaw))*np.cos(W(pit))]); up=u_(np.array([0,1.,0])-dr*dr[1]); R=np.stack([up,dr,np.cross(up,dr)],1)
        for zz in(-.02,.01,.04):
            for x in np.arange(.150,.300,.004):
                T_=np.array([x,YS-.012,zz])-R@np.array([0,YB+.030,0]); Q=A@R.T+T_; d,_=kt.query(Q,distance_upper_bound=.05)
                if d.min()>.0040: break
            else: continue
            dl=np.minimum(ka.query(Q,distance_upper_bound=.2)[0],.2).min(); low=Q[:,1].min(); n_=x+max(0,.010-dl)*25+max(0,yF+.10-low)*5+abs(pit-60)*.0008+abs(zz-.01)*.1+abs(yaw)*.0006
            if best is None or n_<best[0]: best=(n_,yaw,pit,zz,x,R,T_,dl,low)
_,yaw,pit,zz,x,Rt,Tt,dl,low=best; print('pedang yaw',yaw,'miring',pit,'z',zz,'x',round(x,3),'jarak lengan mm',round(dl*1000,1),'ujung y',round(low,3))
for n,m in G.items(): K.tambah(n,putar(m,Rt,Tt))
for y0,dt in zip(YG,(.0,.0)):      # dua tali kulit pipih dari sarung ke sabuk
    p1=Rt@np.array([F(y0)+.0024,y0,0])+Tt; t_=np.arctan2(p1[0],p1[2]-CZ); p0,p00=Sb(t_,.75,.0052),Sb(t_,-1.0,.0056); mid=(p00+p1)/2+u_(luar(p1))*.0045; c=Cs(range(4),np.array([p0,p00,mid,p1]))(np.linspace(0,3,16)); lb=np.repeat(np.array([[np.cos(t_),0,-np.sin(t_)]]),16,0); K.isi('sarung__tali_kulit',[Sj.pita(c,lb,.0024,.0075)]); K.bola('sarung__emas',Sb(t_,.2,.0074),.0034,(1,1,.9),1)
json.dump(dict(R=Rt.tolist(),T=Tt.tolist()),open(SINI+'placement.json','w'))
# ================= tombak: ujung 41 cm berbilah panjang, seluruhnya 2,3 m =================
KS=Kaku(); LT,LM=2.30,.41; rg=.0130; ys0=LT-LM
def bubut(nm,y,r,ns=20,uv=False): y,r=np.asarray(y,float),np.asarray(r,float); a=np.linspace(0,2*np.pi,ns+1); S=np.stack([r[:,None]*np.cos(a),np.repeat(y[:,None],ns+1,1),r[:,None]*np.sin(a)],-1); m=kisi(S); m=m if (m[1]*(m[0]*[1,0,1])).sum()>0 else (m[0],-m[1],m[2][:,::-1]); KS.tambah(nm,m[:3]+((np.stack([m[0][:,1]/.6,np.repeat(np.abs(a[None]/np.pi-1),len(y),0).ravel()*.35+.1],1),) if uv else ()))
bubut('tombak__kayu',np.r_[0,.0005,.004,np.linspace(.03,ys0+.06,30)],np.r_[.0005,.0105,rg-.0008,np.full(30,rg)],uv=True); bubut('tombak__besi',[ys0,ys0+.0005,ys0+.010,ys0+.0105,ys0+.060,ys0+.120,ys0+.130],[rg-.0004,.0156,.0156,.0148,.0126,.0086,.0050])
t=np.r_[np.linspace(0,.85,26),np.linspace(.85,1,10)[1:]]; yb=ys0+.105; bl=LT-yb; w=np.clip(Cs(np.linspace(0,1,9),[.0062,.0130,.0190,.0212,.0206,.0184,.0148,.0092,.0002])(t),.0002,1); th=.0058*np.clip(w/.0150,.03,1)**.6; u=np.linspace(-1,1,15)
for s_ in(1,-1): S=np.stack([w[:,None]*u,np.repeat((yb+bl*t)[:,None],15,1),s_*(th[:,None]*(.12+.88*(1-np.abs(u))**.85)*(np.abs(u)<.999))],-1); m=kisi(S); KS.tambah('tombak__baja',m[:3] if m[1][:,2].sum()*s_>0 else (m[0],-m[1],m[2][:,::-1]))
for a in(0,np.pi): KS.bola('tombak__besi',[.0140*np.cos(a),ys0+.030,.0140*np.sin(a)],.0030,(1,1,1),1)
o=K.hasil()|KS.hasil(); simpan('bawaan.npy',o); jumlah(o)
# ================= perisai 2 Valsgärde 8, garis tengah 110 cm: titik nol di tengah muka depan, Y sepanjang pegangan, Z keluar =================
KH=Kaku(); RP=.550; teb=lambda r:np.interp(r,[0,.12,.40,RP],[.0072,.0072,.0062,.0052]); a=np.linspace(0,2*np.pi,97); rr=np.r_[.0560,.075,np.linspace(.11,RP,12)]; U,V_=np.meshgrid(rr,a,indexing='ij'); X_,Y_=U*np.sin(V_),U*np.cos(V_); uv=np.stack([.5+X_/(2*RP),.5-Y_/(2*RP)],-1).reshape(-1,2); arah=lambda m,s_:m[:3] if m[1][:,2].sum()*s_>0 else (m[0],-m[1],m[2][:,::-1])
KH.tambah('perisai__muka',arah(kisi(np.stack([X_,Y_,0*U],-1)),1)+(uv,)); KH.tambah('perisai__papan',arah(kisi(np.stack([X_,Y_,-teb(U)],-1)),-1)+(uv,))
S=np.stack([np.stack([.056*np.sin(a),.056*np.cos(a),0*a+z_],-1) for z_ in(0,-.0072)]); m=kisi(S); sg=(m[1][:,:2]*m[0][:,:2]).sum()<0; KH.tambah('perisai__papan',(m[0],m[1] if sg else -m[1],m[2] if sg else m[2][:,::-1],np.stack([.5+m[0][:,0]/(2*RP),.5-m[0][:,1]/(2*RP)],1)))
pr=np.array([[-.0085,.0003],[-.0080,.0014],[-.001,.0018],[.0016,.0006],[.0024,-.0026],[.0016,-.0058],[-.001,-.0070],[-.0080,-.0066],[-.0085,-.0054]]); S=np.stack([np.stack([(RP+x_)*np.sin(a),(RP+x_)*np.cos(a),0*a+z_],-1) for x_,z_ in pr],1); ct=np.stack([(RP-.003)*np.sin(a),(RP-.003)*np.cos(a),0*a-.0026],-1)[:,None]; m=kisi(S); KH.tambah('perisai__besi',m[:3] if ((m[0].reshape(S.shape)-ct)*m[1].reshape(S.shape)).sum()>0 else (m[0],-m[1],m[2][:,::-1]))
ZT=lambda r:-teb(r)
def kepala_paku(nm,x,y,z,r,sk=.5,nn=8):      # kubah ringan yang menghadap ke luar (ke belakang bila z di balik papan)
    d_=1 if z>-.003 else -1; q=np.linspace(0,np.pi/2,3 if r<.006 else 5); t_=np.arange(nn+1)*2*np.pi/nn; S=np.stack([np.stack([x+r*np.cos(e)*np.cos(t_),y+r*np.cos(e)*np.sin(t_),0*t_+z+d_*r*sk*np.sin(e)],-1) for e in np.minimum(q,1.5)]); KH.tambah(nm,arah(kisi(S),d_))
for i in range(16):      # penjepit yang memegang tepi besi
    t=(i+.5)/16*2*np.pi; c=np.array([np.sin(t),np.cos(t),0]); tt_=np.array([np.cos(t),-np.sin(t),0]); q_=[(-.0210,.0006),(-.0205,.0019),(-.008,.0026),(.0018,.0022),(.0034,-.0026),(.0018,-.0074),(-.008,-.0078),(-.0205,-.0072),(-.0210,-.0058)]; S=np.stack([[c*(RP+x_)+tt_*w_+[0,0,z_] for x_,z_ in q_] for w_ in(-.0085,-.0083,.0083,.0085)]); m=kisi(S); ct=(c*(RP-.006)+[0,0,-.0026]); KH.tambah('perisai__besi',m[:3] if ((m[0]-ct)*m[1]).sum()>0 else (m[0],-m[1],m[2][:,::-1])); kepala_paku('perisai__kuningan',*(c*(RP-.0145))[:2],.0024,.0026)
# dua belas hiasan mendatar: belah ketupat besi di tengah, lengan besi, dan pelat perunggu di kedua ujung; letaknya dari foto pajangan museum
px=lambda x,y:((x-477)/424*RP,(575-y)/424*RP)
def lempeng2(nm,pts,z0,z1):      # pelat datar dari titik tepi (cembung atau tidak terlalu cekung) berputar, tepinya miring
    p=np.asarray(pts,float); ar=np.sum(p[:,0]*np.roll(p[:,1],-1)-np.roll(p[:,0],-1)*p[:,1]); p=p if ar>0 else p[::-1]; n=len(p); e=np.roll(p,-1,0)-p; nn=u_(np.stack([e[:,1],-e[:,0]],1)); nv=u_(nn+np.roll(nn,1,0)); q=p-nv*.0006
    f=telinga(q); A=np.column_stack([q,np.full(n,z1)]); KH.tambah(nm,(A,np.tile([0,0,1.],(n,1)),f)); 
    for i in range(n): j=(i+1)%n; Q=np.array([[*p[i],z0],[*p[j],z0],[*q[j],z1],[*q[i],z1]]); nr=u_(np.array([nn[i,0],nn[i,1],.45])); f2=np.array([[0,1,2],[0,2,3]]); f2=f2 if np.cross(Q[1]-Q[0],Q[2]-Q[0])@nr>0 else f2[:,::-1]; KH.tambah(nm,(Q,np.tile(nr,(4,1)),f2))
def telinga(p):      # segitiga dari poligon sederhana berlawanan arah jarum jam (potong telinga)
    I=list(range(len(p))); o=[]; kr=lambda a,b,c:(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    while len(I)>3:
        for k in range(len(I)):
            a_,b_,c_=I[k-1],I[k],I[(k+1)%len(I)]
            if kr(p[a_],p[b_],p[c_])<=1e-12: continue
            if any(kr(p[a_],p[b_],p[i])>=0 and kr(p[b_],p[c_],p[i])>=0 and kr(p[c_],p[a_],p[i])>=0 for i in I if i not in(a_,b_,c_)): continue
            o.append([a_,b_,c_]); I.pop(k); break
        else: break
    return np.array(o+[I])
for x,y,hl in((355,288,106),(620,290,98),(492,367,177),(325,468,128),(662,468,120),(242,574,142),(740,568,130),(330,678,127),(662,670,115),(500,777,176),(373,863,108),(637,850,98)):
    cx,cy=px(x,y); L=hl/424*RP; b=.0225 if L<.19 else .0270; k=.030 if L<.19 else .040; w=.0062
    lempeng2('perisai__besi',[(cx-L,cy-w),(cx-k*1.5,cy-w),(cx-k*.45,cy-b*.80),(cx,cy-b),(cx+k*.45,cy-b*.80),(cx+k*1.5,cy-w),(cx+L,cy-w),(cx+L,cy+w),(cx+k*1.5,cy+w),(cx+k*.45,cy+b*.80),(cx,cy+b),(cx-k*.45,cy+b*.80),(cx-k*1.5,cy+w),(cx-L,cy+w)],-.0004,.0016)
    for s_ in(1,-1):
        x0,x1=sorted((cx+s_*k*1.75,cx+s_*(L-.003))); lempeng2('perisai__emas',[(x0,cy-w*.74),(x1,cy-w*.74),(x1,cy+w*.74),(x0,cy+w*.74)],.0014,.0026); [kepala_paku('perisai__kuningan',xx,cy,.0026,.0021) for xx in(x0+.006,x1-.006)]
        lempeng2('perisai__muka_gelap',[(cx+s_*k*.42,cy-b*.42),(cx+s_*k*1.28,cy),(cx+s_*k*.42,cy+b*.42)],.0012,.0019)      # lubang tembus di sisi belah ketupat
    kepala_paku('perisai__emas',cx,cy,.0012,.0092 if L<.19 else .0105,.42,16); a_=np.linspace(0,2*np.pi,17)[:-1]; KH.pipa('perisai__emas',np.stack([cx+.0125*np.cos(a_),cy+.0125*np.sin(a_),0*a_+.0020],1),.0011,True,ns=5)
# lima belas hiasan tepi berlubang tembus: jalinan silang di dalam bingkai, letaknya dari foto yang sama
for x,y in((415,190),(570,188),(712,250),(812,378),(862,523),(854,677),(790,823),(662,917),(509,970),(347,950),(210,848),(118,710),(90,541),(148,380),(262,250)):
    cx,cy=px(x,y); t=np.arctan2(cx,cy); e=np.array([np.sin(t),np.cos(t)]); tg=np.array([e[1],-e[0]]); r0=RP-.0085-.070; Pp=lambda a_,b_,z=.0012:np.array([*(e*(r0+.070*b_)+tg*(.0190-.0030*b_)*a_),z]); gr=[[(-1,0),(-1,1),(1,1),(1,0)]]; KH.pipa('perisai__besi',np.concatenate([np.linspace(Pp(*p),Pp(*q_),3)[:-1] for p,q_ in(((-1,0),(-1,1)),((-1,1),(1,1)),((1,1),(1,0)),((1,0),(-1,0)))]),.0023,True,ns=6)
    v=np.linspace(0,1,17); [KH.pipa('perisai__besi',np.array([Pp(s_*.86*np.sin(2*np.pi*1.5*b_),b_,.0013+.0009*s_*np.cos(3*2*np.pi*b_/2*1.)) for b_ in v]),.0019,ns=4) for s_ in(1,-1)]; [kepala_paku('perisai__kuningan',*Pp(a_,b_)[:2],.0030,.0024) for a_ in(-1,1) for b_ in(.04,.96)]
# tonjolan: garis tengah 16 cm, flensa berpelat perunggu dengan empat paku bulat, cakram di puncak
prof=np.array([[.0800,.0002],[.0795,.0022],[.0600,.0028],[.0588,.0042],[.0572,.0200],[.0560,.0270],[.0520,.0350],[.0430,.0455],[.0300,.0545],[.0190,.0585],[.0120,.0600],[.0004,.0602]]); a2=np.linspace(0,2*np.pi,61)
for of,s_ in((0,1),(.0018,-1)): S=np.stack([np.stack([max(r_-of,.0003)*np.sin(a2),max(r_-of,.0003)*np.cos(a2),0*a2+z_-(of*.8 if i>2 else of*1.1)],-1) for i,(r_,z_) in enumerate(prof)]); m=kisi(S); KH.tambah('perisai__besi',arah(m,s_))
S=np.stack([np.stack([r_*np.sin(a2),r_*np.cos(a2),0*a2+z_],-1) for r_,z_ in((.0790,.0020),(.0784,.0032),(.0630,.0036),(.0624,.0026))]); KH.tambah('perisai__emas',arah(kisi(S),1))
for i in range(4): t=i*np.pi/2+np.pi/4; kepala_paku('perisai__emas',.0705*np.sin(t),.0705*np.cos(t),.0032,.0090,.48,16); kepala_paku('perisai__besi',.0705*np.sin(t),.0705*np.cos(t),-.0078,.0036)
S=np.stack([np.stack([r_*np.sin(a2),r_*np.cos(a2),0*a2+z_],-1) for r_,z_ in((.0205,.0572),(.0212,.0590),(.0206,.0612),(.0175,.0618),(.0168,.0606),(.0060,.0610),(.0050,.0634),(.0004,.0640))]); KH.tambah('perisai__emas',arah(kisi(S),1))
for i in range(3): t=np.linspace(0,2.3,14)+i*2*np.pi/3; r_=np.linspace(.0050,.0150,14); KH.pipa('perisai__emas',np.stack([r_*np.sin(t),r_*np.cos(t),0*t+.0614],1),np.linspace(.0020,.0011,14),ns=6)      # motif tiga lengan berputar
for i in range(4): t=i*np.pi/2; KH.pipa('perisai__emas',np.array([[r_*np.sin(t),r_*np.cos(t),np.interp(-r_,-prof[:,0],prof[:,1])+.0006] for r_ in(.020,.026,.032,.038,.043)]),.0021,ns=6)
# pegangan: kayu berlapis perunggu, memanjang, ujungnya kepala hewan
LH=.235; y=np.linspace(-LH,LH,45); g=np.clip(1-(np.abs(y)-.050)/.02,0,1); g=g*g*(3-2*g); wd=.0165-.0035*g-.0050*np.clip((np.abs(y)-.12)/.10,0,1); td=.0105+.0020*g-.0045*np.clip((np.abs(y)-.12)/.10,0,1); zb=-.0066-td+.0012*(1-g)-.0030*g; balok(KH,'perisai__kayu',y,wd,td,2.4,z=zb,uv=lambda v:np.stack([v[:,1]/.6,np.abs(np.arctan2(v[:,2]+.02,v[:,0]))/np.pi*.3+.15],1),nn=16)
for s_ in(1,-1):
    k_=(y*s_>.075); yy=y[k_]; o_=np.argsort(yy); yy=yy[o_]; balok(KH,'perisai__emas',yy,(wd[k_])[o_]*.62,.0014,2.6,z=(zb[k_]-td[k_])[o_]-.0004,nn=10)
    ye=np.array([0,.006,.018,.030,.040,.050,.056])+LH-.004; balok(KH,'perisai__emas',ye*s_ if s_>0 else (ye*s_)[::-1],(lambda v:v if s_>0 else v[::-1])(np.array([.0105,.0135,.0150,.0120,.0080,.0085,.0040])),(lambda v:v if s_>0 else v[::-1])(np.array([.0055,.0068,.0070,.0058,.0045,.0040,.0020])),2.3,z=-.0105)
    for sx in(1,-1): KH.bola('perisai__emas',[sx*.0085,s_*(LH+.012),-.0166],.0036,(1,1,.8),1)
    for y_ in(.105,.185): zk=float(np.interp(y_,y,zb-td)); kepala_paku('perisai__besi',0,s_*y_,.0004,.0062,.36); kepala_paku('perisai__kuningan',0,s_*y_,zk-.0016,.0042,.5)
o=KH.hasil(); simpan('perisai.npy',o); jumlah(o)
