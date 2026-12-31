# pedang kilic (ruang sendiri, sumbu gagang = y) dan sarungnya di pinggul kiri -> pedang.npy, bawaan.npy
from toolkit import *
K=Kaku(); q=np.load(SINI+'luar_atas.npz'); lo,h=q['lo'],float(q['h']); CZ=-.012; YS=-.672; luar=lambda Q:(Q-[0,0,CZ])*[1,0,1]
# ================= bilah 81,7 cm: lengkung ringan, sepertiga ujung bermata dua =================
KP=Kaku(); LB,GP,RC=.817,.048,1.90; YB=GP+.012
def garis(s): s=np.asarray(s,float); a=s/RC; return np.stack([-RC*(1-np.cos(a)),YB+RC*np.sin(a),0*a],-1),np.stack([np.cos(a),np.sin(a),0*a],-1)
s=np.r_[np.linspace(-.006,.62,24),np.linspace(.62,LB,20)[1:]]; c,nx=garis(s); t=np.clip(s/LB,0,1); w=np.interp(t,[0,.45,.74,.82,1],[.0170,.0155,.0150,.0160,.0150]); uj=np.clip((t-.86)/.14,0,1); mata=w-(2*w-.0012)*uj**2.2*.92; pung=-w+.0016*uj; tb=.0029*(1-.42*t); u=np.linspace(0,1,9); lt=ss((t-.74)/.05)
for s_ in(1,-1):
    X=pung[:,None]+(mata-pung)[:,None]*u; pa=np.interp(u,[0,.12,.30,.42,.70,1],[1,1.02,.74,.80,.55,.03]); pb=np.interp(u,[0,.12,.30,.5,.75,1],[.06,.45,.80,.9,.55,.03]); pr=pa*(1-lt[:,None])+pb*lt[:,None]; S=c[:,None]+nx[:,None]*X[...,None]+np.array([0,0,1.])*(s_*tb[:,None]*pr*np.clip((mata-pung)[:,None]/.010,.05,1))[...,None]; m=kisi(S); KP.tambah('pedang__baja',m[:3] if m[1][:,2].sum()*s_>0 else (m[0],-m[1],m[2][:,::-1]))
S=np.stack([c+nx*pung[:,None]+np.array([0,0,1.])*(z_*tb*np.where(lt>.5,.06,1.)*np.clip((mata-pung)/.010,.05,1))[:,None] for z_ in(-1,1)],1); m=kisi(S); KP.tambah('pedang__baja',m[:3] if (m[1].reshape(S.shape)*nx[:,None]).sum()<0 else (m[0],-m[1],m[2][:,::-1]))
# gagang kayu bersegi dilapis kulit hitam, ujungnya menekuk ke arah mata bilah; palang panjang berujung bulat
y=np.linspace(-GP-.022,GP,37); v=np.clip((y+GP)/(2*GP),0,1); tek=.0165*ss((-.012-y)/.052)**1.3; balok(KP,'pedang__kulit_hitam',y,.0098+.0016*np.sin(np.pi*v)+.0050*ss((-.040-y)/.020)-.0065*ss((-.064-y)/.006),.0086+.0014*np.sin(np.pi*v)-.0040*ss((-.064-y)/.006),2.6,x=tek,nn=16)
balok(KP,'pedang__baja',np.array([-GP-.0232,-GP-.0226,-GP-.0190,-GP-.0184]),np.array([.0070,.0098,.0128,.0126]),np.array([.0040,.0070,.0092,.0092]),2.6,x=float(tek[0]),nn=16)
for y0 in(-.030,.012): x0=float(np.interp(y0,y,tek)); [paku(KP,'pedang__baja',np.array([[x0,y0,s_*.0098]]),[0,0,s_],.0036,.0018) for s_ in(1,-1)]
x=np.linspace(-.0775,.0775,41); a_=np.abs(x)/.0775; ujb=np.clip((a_-.80)/.10,0,1)*np.sqrt(np.clip(1-np.clip((a_-.90)/.10,0,1)**2,.02,1)); balok(KP,'pedang__baja',x,.0042+.0050*np.exp(-(x/.014)**2)+.0044*ujb-.0036*np.clip((a_-.97)/.03,0,1),.0042+.0060*np.exp(-(x/.016)**2)+.0042*ujb-.0036*np.clip((a_-.97)/.03,0,1),2.2,nn=14,ke=lambda Q:np.stack([Q[...,1],GP+.0040-Q[...,0],Q[...,2]],-1))
for s_ in(1,-1):
    for sy in(1,-1): t2=np.linspace(0,1,12); pp=np.stack([np.interp(t2,[0,.35,.75,1],[.0085,.0080,.0052,.0006]),GP+.004+sy*.030*t2],1); P_=np.concatenate([pp,(pp*[-1,1])[::-1]]); keping(KP,'pedang__baja',P_,.0012 if sy>0 else .0080,.0052 if sy>0 else .0112,lambda Q,s_=s_:np.stack([Q[:,0],Q[:,1],s_*Q[:,2]],1))
G=KP.hasil(); al=np.concatenate([m[0] for m in G.values()]); print('pedang cm',round((garis(LB)[0][1]-al[:,1].min())*100,1)); simpan('pedang.npy',{n:m[:3] for n,m in G.items()})
# ================= sarung kayu berlapis kulit hitam, dua gelang bercincin, ujung baja =================
KS=Kaku()
def badan(nm,s0,s1,n,tw,tt,pang=2.4,nn=20):
    s=np.linspace(s0,s1,n); c,nx=garis(s); f=np.clip((LB+.018-s)/.060,0,1); w=(np.interp(s,[0,LB*.8,LB],[.0205,.0188,.0180])+tw)*np.sqrt(np.clip(1-(1-f)**2.2*.93,.05,1)); tz=(.0088-.0020*np.clip(s/LB,0,1)+tt)*np.sqrt(np.clip(1-(1-f)**2.2*.75,.05,1)); a=np.linspace(0,2*np.pi,nn+1)[:-1]; sq=lambda v:np.sign(v)*np.abs(v)**(2/pang); S=c[:,None]+nx[:,None]*(w[:,None]*sq(np.cos(a)))[...,None]+np.array([0,0,1.])*(tz[:,None]*sq(np.sin(a)))[...,None]; S=np.concatenate([0*S[:1]+S[:1].mean(1,keepdims=True),S,0*S[-1:]+S[-1:].mean(1,keepdims=True)]); KS.tambah(nm,mrk(S,S.mean(1,keepdims=True),kisi(S,True))[:3])
badan('sarung__kulit_hitam',.002,LB+.014,46,0,0); badan('sarung__baja',.0,.030,6,.0012,.0012); badan('sarung__baja',LB-.105,LB+.0155,18,.0012,.0012); badan('sarung__lubang',-.0006,.0004,3,-.0040,-.0034)
SG=(.110,.330)
for s0 in SG:
    badan('sarung__baja',s0-.0120,s0+.0120,5,.0014,.0014); [badan('sarung__baja',s0+d-.0012,s0+d+.0012,3,.0026,.0026) for d in(-.0105,.0105)]; c0,n0=garis(s0); w=np.linspace(0,2*np.pi,15)[:-1]; o0=c0-n0*(.0205+.0068); T_=np.array([-n0[1],n0[0],0]); KS.pipa('sarung__baja',o0+np.outer(np.cos(w)*.0072,n0)+np.outer(np.sin(w)*.0072,T_),.0015,True,ns=6)
G=KS.hasil(); A=np.concatenate([titik_permukaan(m[0],m[2],.007) for m in G.values()])
B_=muat('kain.npy')|muat('pelat.npy')|muat('kaki.npy'); X=np.concatenate([titik_permukaan(m[0],m[2],.007) for n,m in B_.items() if n.startswith(('jubah','baju','pelat','sabuk','celana','sepatu','betis','dizcek','lutut'))]); X=np.concatenate([X]); ln=(X[:,0]>.215)&(X[:,1]>-.86)&(X[:,1]<-.2); kt=cKDTree(X[(X[:,0]>0)&~ln]); best=None
v2=np.concatenate([MANEKIN['tangan'][0]]+[m[0] for n,m in muat('lengan.npy').items() if n.endswith('#ki')]+[B_['lenganr__rantai'][0]]); v2=v2[v2[:,0]>.15]; f1=u_(P['hand']-P['elbow']); pr=(v2-P['elbow'])@f1; Rs,Rk_=sumbu([0,0,1],18),sumbu([0,0,1],-8); bw=np.clip(pr/.04+.5,0,1)[:,None]; u0=v2-P['elbow']; u0=(u0@Rk_.T*bw+u0*(1-bw)+P['elbow']-P['shoulder'])@Rs.T+P['shoulder']; ka=cKDTree(u0)
for yaw in(-16,-8,0,8):
    for pit in(38,46,54,62):
        dr=np.array([np.sin(W(yaw))*np.cos(W(pit)),-np.sin(W(pit)),-np.cos(W(yaw))*np.cos(W(pit))]); up=u_(np.array([0,1.,0])-dr*dr[1]); R=np.stack([-up,dr,np.cross(-up,dr)],1)
        for zz in(0.,.03,.06):
            for x in np.arange(.150,.340,.005):
                T_=np.array([x,YS-.055,zz])-R@garis(SG[0])[0]; Q=A@R.T+T_; d,_=kt.query(Q,distance_upper_bound=.05)
                if d.min()>.0035: break
            else: continue
            dl=np.minimum(ka.query(Q,distance_upper_bound=.2)[0],.2).min(); low=Q[:,1].min(); n_=x+max(0,.012-dl)*25+max(0,yF+.10-low)*5+abs(pit-50)*.0006+abs(zz-.03)*.1+abs(yaw)*.0004
            if best is None or n_<best[0]: best=(n_,yaw,pit,zz,x,R,T_,dl,low)
_,yaw,pit,zz,x,Rt,Tt,dl,low=best; print('sarung yaw',yaw,'miring',pit,'z',zz,'x',round(x,3),'jarak lengan mm',round(dl*1000,1),'ujung y',round(low,3))
for n,m in G.items(): K.tambah(n,putar(m,Rt,Tt))
F=np.minimum(q['bz'],.2); rs=tabel_(F,lo,h,CZ,-.76,-.58,3,3)
def Sb(t,v,o=0.): t,v=np.broadcast_arrays(np.asarray(t,float),np.asarray(v,float)); y=YS+.0125*v; r=rs(t,np.full(np.shape(y),YS))+o; return np.stack([r*np.sin(t),y,CZ+r*np.cos(t)],-1)
for s0 in SG:      # dua tali gantungan dari sabuk ke gelang sarung
    c0,n0=garis(s0); p1=Rt@(c0-n0*(.0205+.0138))+Tt; t_=np.arctan2(p1[0],p1[2]-CZ); p0,pb,p00=Sb(t_,.75,.0098),Sb(t_,-.4,.0100),Sb(t_,-1.4,.0088); mid=(p00+p1)/2+u_(luar(p1))*.0040; c=Cs(range(5),np.array([p0,pb,p00,mid,p1]))(np.linspace(0,4,24))
    for _ in range(30): f_=sampel(F,lo,h,c); kr=np.maximum(.0042-f_,0)*(np.arange(24)>9); c=c+u_(luar(c))*(N.gaussian_filter1d(kr,1.2)*.9)[:,None]
    print('  tali ke rantai mm',round(float(sampel(F,lo,h,c)[10:].min())*1000,1),'panjang cm',round(np.linalg.norm(np.diff(c,axis=0),axis=1).sum()*100)); lb=np.repeat(np.array([[np.cos(t_),0,-np.sin(t_)]]),24,0); K.isi('sarung__tali_kulit',[Sj.pita(c,lb,.0022,.0058)]); paku(K,'sarung__baja',Sb(t_,.50,.0112),luar(Sb(t_,.5)),.0042,.0022)
o={n:m[:3] for n,m in K.hasil().items()}; simpan('bawaan.npy',o); jumlah(o)
