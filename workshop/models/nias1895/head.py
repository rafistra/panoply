# helm berdahan logam, kumis logam, kalung kalabubu -> kepala.npy, kalung.npy
from toolkit import *
m=irisan(-.34,.16,('dT',)); F=m.dT; lo,h=m.g.lo,m.g.h; KU=Kulit(F,lo,h); K=Kaku(); I=lambda q:q
# ================= mangkuk helm: tepi sempit yang sedikit melebar =================
YR=.045; CZ=-.010; a=np.linspace(0,2*np.pi,97); D=lambda a:np.stack([np.sin(a),0*a,np.cos(a)],-1)
ys=np.linspace(YR-.004,.120,14); R0=np.array([radius(F,lo,h,np.broadcast_to([0,y,CZ],(97,3)),D(a),.16) for y in ys]); rx=max(R0[:,24].max(),R0[:,72].max())+.0085; rz=max(R0[:,0].max(),R0[:,48].max())+.0085; print('setengah garis tengah helm',round(rx,4),round(rz,4)); TOP=.147
t=np.linspace(0,1,22); prof=lambda t:(np.cos(t*np.pi/2)**.62,YR+(TOP-YR)*np.sin(t*np.pi/2)**.92)
def S(a,t,o=0.): a,t=np.broadcast_arrays(np.asarray(a,float),np.asarray(t,float)); r,y=prof(np.clip(t,0,.9999)); return np.stack([(rx+o)*r*np.sin(a),y+o*np.sin(t*np.pi/2),CZ+(rz+o)*r*np.cos(a)],-1)
luar=lambda Q:Q-np.array([0,.04,CZ])
K.lembar('kabuto_mangkuk__besi_helm',S,a,np.r_[np.linspace(0,.9,18),.96,.995],0.,.0016,luar,tepi=False)
K.lembar('kabuto_lapis__rotan',S,a,np.r_[np.linspace(0,.9,14),.96,.995],-.0042,.0030,luar,tepi=False)
def tepi(a,v): a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); return np.stack([(rx+.0008+.017*v)*np.sin(a),YR+.002-.010*np.clip(v,0,2)**1.3,CZ+(rz+.0008+.017*v)*np.cos(a)],-1)
K.lembar('kabuto_mangkuk__besi_helm',tepi,a,np.linspace(0,1,5),0.,.0014,lambda q:0*q+[0,1.,0]); K.pipa('kabuto_mangkuk__besi_helm',tepi(a[:-1],1.),.0021,True,ns=8); K.pipa('kabuto_mangkuk__timah_helm',S(a[:-1],.06,.0022),.0022,True,ns=6)
for i in range(16): paku(K,'kabuto_mangkuk__timah_helm',S(i*2*np.pi/16,.12,.0014),luar(S(i*2*np.pi/16,.12)),.0032,.0020)
# ================= dahan tengah: batang condong ke belakang, daun lancip berselang =================
P0=S(0.,.56,.0); s=np.linspace(0,1,40); LB=.375; th=W(18)+W(20)*s; sb=np.cumsum(np.stack([0*s,np.cos(th),-np.sin(th)],1),0)*LB/40+P0+[0,-.004,.0]; K.pipa('kabuto_dahan__batang',sb,np.interp(s,[0,1],[.0046,.0020]),ns=8)
def pasang(p,x_,y_): x_=u_(x_); y_=u_(np.asarray(y_)-x_*(np.asarray(y_)@x_)); z_=np.cross(x_,y_); return lambda q:p+np.asarray(q)@np.stack([x_,y_,z_])
for i in range(9):
    f=.14+.80*i/9; j=int(f*39); tg=u_(sb[min(j+1,39)]-sb[j]); L_=.078*(1-.42*f)*np.interp(i,[0,1,2],[.72,.9,1]); b=.038*(1-.35*f)
    for sg in(1,-1):      # daun segitiga dengan ujung melengkung ke atas
        x_=np.array([sg,0,0])*.92+tg*.38; u=np.linspace(0,1,9); up=b*(1-u)**.8+.010*u**2.4; dn=.010*u**2.4-.004*np.sin(np.pi*u); pts=np.stack([np.r_[u*L_,u[::-1][1:]*L_],np.r_[dn,up[::-1][1:]]],1); keping(K,'kabuto_dahan__timah_helm',pts,-.0006,.0006,pasang(sb[max(j-(1 if sg<0 else 0)*2,0)],x_,tg),.0003)
u=np.linspace(0,2*np.pi,25)[:-1]; r_=.018*(1+.30*np.cos(5*u)); keping(K,'kabuto_dahan__timah_helm',np.stack([r_*np.cos(u),.014+r_*np.sin(u)],1),-.0006,.0006,pasang(sb[-1],[1.,0,0],sb[-1]-sb[-3]),.0003)
# ================= dua lempeng samping bergerigi dengan gulungan di ujung =================
for sg in(1,-1):
    A=sg*W(50); p=S(A,.10,.0012); up=u_(np.array([sg*.34,1.,-.10])); x_=u_(np.cross(up,[0,0,1.])*1.)*-sg*-1
    x_=np.array([sg,0,0.]); H_=.205; n=11; tepi_l=[]; y=np.linspace(0,H_,60); l0=-.016-.007*np.sin(np.pi*y/H_); 
    for k in range(n): y0=.012+(H_-.030)*k/n; dy=(H_-.030)/n; w=.044*(1-.30*k/n); tepi_l+= [[.004,y0],[w*.70,y0+dy*.28],[w,y0+dy*.92],[w*.62,y0+dy*.72],[.007,y0+dy*.80]]
    pts=np.array([[-.016,0],[.004,0]]+tepi_l+[[.010,H_-.014]]); g=np.linspace(-.6,3.6,14); gul=np.stack([.004+.016*np.cos(g),H_+.004+.016*np.sin(g)],1); kiri=np.stack([l0[::-6]+.0,y[::-6]],1); keping(K,'kabuto_samping__timah_helm',np.concatenate([pts,gul,kiri[1:-1]]),0.,.0013,pasang(p,x_,up),.0003); paku(K,'kabuto_samping__timah_helm',S(A,.17,.0020),luar(S(A,.17)),.0036,.0022)
    keping(K,'kabuto_samping__timah_helm',np.array([[-.016,-.016],[.010,-.016],[.010,.010],[-.016,.010]]),-.0004,.0012,pasang(p+up*.004,x_,up),.0003)
# ================= dua cabang seperti tanduk, dua tangkai berumbai =================
for sg in(1,-1):
    B0=S(sg*W(24),.40,-.001); c=Cs([0,.3,.65,1],np.array([[0,0,0],[sg*.022,.075,-.012],[sg*.060,.150,-.050],[sg*.072,.262,-.120]]))(np.linspace(0,1,26))+B0; K.pipa('kabuto_cabang__tanduk',c,np.interp(np.linspace(0,1,26),[0,.6,1],[.0056,.0044,.0012]),ns=8); c2=c[11]+np.outer(np.linspace(0,1,9),[sg*.040,.036,.030])+np.outer(np.linspace(0,1,9)**2,[0,.022,0]); K.pipa('kabuto_cabang__tanduk',c2,np.linspace(.0040,.0010,9),ns=7); K.bola('kabuto_cabang__tanduk',B0,.0078,(1,1,1),1)
    T0=S(sg*W(118),.36,-.001); s=np.linspace(0,1,31); c=Cs([0,.4,.8,1],np.array([[0,0,0],[sg*.040,.110,-.050],[sg*.085,.165,-.120],[sg*.100,.150,-.155]]))(s)+T0; K.pipa('kabuto_tangkai__tangkai',c,.0030,ns=7); K.bola('kabuto_tangkai__tangkai',T0,.0062,(1,1,1),1)
    for i in range(2,30,3): K.pipa('kabuto_tangkai__benang_pucat',c[i-1:i+1],.0035,ns=7)
    e=c[-1]; K.bola('kabuto_tangkai__benang_pucat',e,.0062,(1,1.2,1),1); rng=np.random.default_rng(4+sg)
    for i in range(18): w=rng.uniform(0,2*np.pi); r=.0065*np.sqrt(rng.uniform()); q=np.linspace(0,1,6); K.pipa('kabuto_tangkai__rumbai',e+np.stack([r*np.cos(w)*(1+q*.9),-.004-q*(.118+.012*rng.uniform()),r*np.sin(w)*(1+q*.9)],1),np.interp(q,[0,.7,1],[.0020,.0019,.0008]),ns=4)
# dua kelopak ukir di dahi
for sg in(1,-1):
    A=sg*W(20); p=S(A,.07,.0036); n=u_(luar(p)*[1,.1,1]); u=np.linspace(0,2*np.pi,41)[:-1]; r_=.0175*(1+.22*np.cos(7*u)); keping(K,'kabuto_mangkuk__timah_helm',np.stack([r_*np.cos(u)*1.15,r_*np.sin(u)*.9],1),-.0030,.0010,pasang(p,np.cross([0,1.,0],n),[0,1.,0]),.0003); K.bola('kabuto_mangkuk__timah_helm',p+n*.0014,.0050,(1,1,1),1)
# ================= kumis logam di bibir atas, ditahan dua tali ke belakang kepala =================
ym=-.0630; zf=lambda x,y:np.array([float(radius(F,lo,h,np.array([xx,yy,-.02]),np.array([0,0,1.]),.18)) for xx,yy in zip(np.atleast_1d(x),np.broadcast_to(y,np.shape(np.atleast_1d(x))))])-.02
s=np.linspace(-1,1,49); x=.088*np.sin(s*1.25)/np.sin(1.25); y=ym+.068*np.abs(s)**2.6; z0=float(zf(0.,ym)[0]); print('bibir z',round(z0,4)); z=z0+.0042-.030*np.abs(s)**1.5+.030*np.clip(np.abs(s)-.55,0,1); dalam=zf(np.clip(x,-.07,.07),y); z=np.maximum(z,np.where(np.abs(x)<.066,dalam+.0036,-1)); z=N.gaussian_filter1d(z,1.6,mode='nearest'); c=np.stack([x,y,z],1); w=np.interp(np.abs(s),[0,.5,.85,1],[.0066,.0062,.0044,.0008]); tg=u_(np.gradient(c,axis=0)); n=u_(np.stack([.55*np.sin(s*1.3),0*s,np.cos(s*.9)],1)); b=u_(np.cross(n,tg)); b=b*np.sign(b[:,1:2]+1e-9)
def Sk(i,v): i,v=np.broadcast_arrays(np.asarray(i,float),np.asarray(v,float)); f=lambda A:np.stack([np.interp(i,np.arange(49),A[:,k]) for k in range(3)],-1); return f(c)+f(b)*(np.interp(i,np.arange(49),w)*v)[...,None]
K.lembar('kumis__timah_helm',Sk,np.arange(49.),np.linspace(-1,1,5),0.,.0016,lambda Q:Q*[.4,0,1]+[0,0,.2])
for sg in(1,-1):      # tali menyusuri pipi, di bawah telinga, sampai tengkuk
    j=24+sg*11; P_=np.array([c[j]-[0,0,.001],[sg*.066,-.050,.045],[sg*.078,-.046,.004],[sg*.074,-.052,-.040],[sg*.045,-.060,-.080],[0,-.064,-.096]]); p=Cs(range(6),P_)(np.linspace(0,5,46)); q=KU.tempel(p,.0024); k=np.clip(np.arange(46)/5,0,1)[:,None]; p=p*(1-k)+q*k; p[1:-1]=(p[:-2]+2*p[1:-1]+p[2:])/4; K.pipa('kumis__tali_kumis',p,.0021,ns=6)
simpan('kepala.npy',{n:m[:3] for n,m in K.hasil().items()}); jumlah(K.hasil())
# ================= kalabubu: cincin gelap tebal dan cincin lebih kecil, terletak di leher baju dan rompi =================
KL=Kaku(); q=np.load(SINI+'luar_atas.npz'); V=muat('rompi.npy'); A=np.concatenate([titik_permukaan(m[0],m[2],.004) for n,m in V.items()]); kt=cKDTree(A); Ft=np.minimum(q['jk'],.2)
def cincin(nm,rd,dl,r0,r1,yb,yd,n=72):      # cincin kaku yang datar; tinggi belakang yb dan depan yd dicari sampai terletak di leher rompi
    f=np.linspace(0,2*np.pi,n+1)[:-1]; w=(1+np.cos(f))/2; r=r0+(r1-r0)*w
    best=None
    for mr in np.arange(.070,.150,.010):      # kemiringan seperti di foto; tiap calon diturunkan sampai menyentuh leher rompi
        for dz in(-.012,0.,.012,.024):
            bt=0.
            for turun in np.arange(-.03,-.22,-.001):
                p=np.stack([rd*np.sin(f),turun-mr*w,dz+dl*np.cos(f)],1); d=np.minimum(np.minimum(sampel(Ft,q['lo'],float(q['h']),p),sampel(F,lo,h,p)),kt.query(p)[0])-r-.0004
                if d.min()<0: break
                bt=turun; dd=d
            if bt<0:
                n_=bt-.25*dd[w<.1].min()*-1-.15*mr+.5*abs(dz)*.2
                if best is None or n_<best[0]: best=(n_,mr,dz,bt,p*1,dd)
    _,mr,dz,yb,_,d=best; yd=yb-mr; p=np.stack([rd*np.sin(f),yb-mr*w,dz+dl*np.cos(f)],1); dp,bl=d[w>.5].min(),d[w<.1].min()
    print(nm,'jarak depan dan belakang mm',round(dp*1000,2),round(bl*1000,2),'tinggi',round(yb,3),round(yd,3)); return p,r
p,r=cincin('besar',.099,.110,.0070,.0135,-.150,-.262); KL.pipa('kalung__tempurung',p,r,True,ns=14)
for i in range(0,72,2): t=u_(p[(i+1)%72]-p[i-1]); e=u_(np.cross(t,[0,1.,.1])); g=np.cross(t,e); f=np.linspace(0,2*np.pi,15)[:-1]; KL.pipa('kalung__alur',p[i]+np.outer(np.cos(f)*(r[i]+.0001),e)+np.outer(np.sin(f)*(r[i]+.0001),g),.0007,True,ns=4)
p2,r2=cincin('kecil',.083,.094,.0045,.0062,-.128,-.222); KL.pipa('kalung__kuningan',p2,r2,True,ns=10)
simpan('kalung.npy',{n:m[:3] for n,m in KL.hasil().items()}); jumlah(KL.hasil())
