# ikat kepala tipis dan helm kuningan bentuk burgonet: jambul, pet, pelindung tengkuk, pelindung pipi, bulu -> kepala.npy
from toolkit import *
m=irisan(-.20,.16,('dT','no')); g=m.g; F=m.dT; lo,h=g.lo,g.h; K=Kaku(); K_=Kain(); CZ=-.012; X,Y,Z=g.X,g.Y,g.Z
an=np.arctan2(X,Z+.01); hd=np.minimum(g.S(g.tutup(F,.030,.004,2,True),.005),F+.003); v=(Y-(.050+.12*Z))/.024; tb=.0022+.0030*np.sqrt(np.clip(1-v**2,0,1))+.0010*np.abs(np.sin((v*1.8+.25*np.sin(an*2))*np.pi)); kl=hd-.0022-.0006*np.sin(X*170+3*np.sin(Z*30)); ik=np.where(np.abs(v)<1,hd-tb,.2); kn=np.minimum(ik,np.where(v>0,kl,.2)); K_.buat(g,'ikat__kain_kepala',mx(kn,-(hd+.0040),-1.-v)*1.+0*Y,8000)
Fh=np.minimum(kn,F).astype(F4); a=np.linspace(0,2*np.pi,97); D=lambda a:np.stack([np.sin(a),0*a,np.cos(a)],-1); YR=.046
R0=np.array([radius(Fh,lo,h,np.broadcast_to([0,y,CZ],(97,3)),D(a),.17) for y in np.linspace(YR-.004,.130,16)]); rx=max(R0[:,24].max(),R0[:,72].max())+.0065; rz=max(R0[:,0].max(),R0[:,48].max())+.0065; tp=[y for y in np.arange(.10,.16,.001) if sampel(Fh,lo,h,np.array([[0,y,CZ]]))[0]<0]; TOP=(max(tp) if tp else .13)+.020; print('helm',round(rx,4),round(rz,4),round(TOP,4))
prof=lambda t:(np.cos(t*np.pi/2)**.66,YR+(TOP-YR)*np.sin(t*np.pi/2)**.95)
def S(a,t,o=0.): a,t=np.broadcast_arrays(np.asarray(a,float),np.asarray(t,float)); r,y=prof(np.clip(t,0,.9999)); return np.stack([(rx+o)*r*np.sin(a),y+o*np.sin(np.clip(t,0,1)*np.pi/2),CZ+(rz+o)*r*np.cos(a)],-1)
luar=lambda Q:Q-np.array([0,.04,CZ]); at=lambda y:0*y+[0,1.,0]
ur=lambda t:np.asarray(t,float); U0=lambda a,t:np.stack([ur(a)/(2*np.pi)*6,ur(t)/.20],-1)
K.lembar('kabuto_mangkuk__kuningan',S,a,np.r_[np.linspace(.17,.9,17),.96,.995],0.,.0015,luar,tepi=False); K.lembar('kabuto_mangkuk__kuningan_ukir',S,a,np.linspace(0,.18,5),.0002,.0017,luar,uv=lambda a,t:np.stack([ur(a)/(2*np.pi)*4,np.clip(ur(t)/.18,0,1)],-1),tepi=False); K.lembar('kabuto_mangkuk__lapis_helm',S,a,np.r_[np.linspace(0,.9,14),.96,.995],-.0010,.0008,lambda Q:-luar(Q),tepi=False)
tali=lambda p,r,tutup=False,nm='kabuto_mangkuk__kuningan':utas(K,nm,p,r,pilin=.016,n=2,ns=5,tutup=tutup)
tali(S(a[:-1],.185,.0026),.0026,True); tali(S(a[:-1],.006,.0026),.0026,True)
# ================= jambul tinggi dari dahi ke tengkuk =================
w=np.linspace(0,1,61); sd=lambda w:np.where(w<.5,.20+(1-.20)*np.clip(w/.5,0,1),1-(1-.20)*np.clip((w-.5)/.5,0,1)); th=np.linspace(-1,1,61); yb,zb=YR+(TOP-YR)*np.sin(np.linspace(.20*np.pi/2,np.pi-.20*np.pi/2,61))**.95,CZ+rz*np.sign(np.cos(np.linspace(.20*np.pi/2,np.pi-.20*np.pi/2,61)))*np.abs(np.cos(np.linspace(.20*np.pi/2,np.pi-.20*np.pi/2,61)))**.66; s=np.r_[0,np.cumsum(np.hypot(np.diff(yb),np.diff(zb)))]; s/=s[-1]; C=np.stack([0*w,np.interp(w,s,yb),np.interp(w,s,zb)],1); C[:,1:]=N.gaussian_filter1d(C[:,1:],2,axis=0,mode='nearest'); tg=u_(np.gradient(C,axis=0)); nr=np.stack([0*w,-tg[:,2],tg[:,1]],1); nr=nr*np.sign((nr*(C-[0,.04,CZ])).sum(1))[:,None]
HC=.060*np.clip(np.sin(np.pi*(w*.94+.03)),0,1)**.62*(1-.12*w); f=lambda A,i:np.stack([np.interp(i,w,A[:,k]) for k in range(3)],-1); HF=lambda i:np.interp(i,w,HC)
def Jb(i,q,sg=1): i,q=np.broadcast_arrays(np.asarray(i,float),np.asarray(q,float)); return f(C,i)+f(nr,i)*(HF(i)*q-.0025*(1-q))[...,None]+np.array([sg,0,0])*(.0024+.0165*np.clip(1-q,0,1)**1.8*np.clip(HF(i)/.02,.25,1))[...,None]
for sg in(1,-1):
    K.lembar('kabuto_jambul__kuningan_ukir',lambda i,q,sg=sg:Jb(i,q,sg),w,np.linspace(.10,.97,8),0.,.0012,lambda Q,sg=sg:0*Q+[sg,.0,0],uv=lambda i,q:np.stack([ur(i)*2.6,1-ur(q)],-1)); tali(Jb(w,.08,sg)+[sg*.0016,0,0],.0022,nm='kabuto_jambul__kuningan')
utas(K,'kabuto_jambul__kuningan',f(C,w)+nr*(HC*.99+.0006)[:,None],.0042,pilin=.018,n=2,ns=6)
# ================= pet runcing di depan dan pelindung tengkuk =================
def bibir(a,v,L,turun,naik=0.): a,v,L=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float),np.asarray(L,float)); return np.stack([(rx+.0010+L*v)*np.sin(a),YR+.003-turun*np.clip(v,0,2)**1.25*(L/.06)+naik*np.clip(v,0,2)**2,CZ+(rz+.0010+L*v)*np.cos(a)],-1)
def sayap(nm,a0,a1,Lf,turun,n=41):
    ar=np.linspace(a0,a1,n); Q=lambda a,v:bibir(a,v,Lf(a),turun); K.lembar(nm,Q,ar,np.linspace(0,1,9),0.,.0016,at); tali(Q(ar,1.),.0024,nm=nm)
sayap('kabuto_pet__kuningan',-W(64),W(64),lambda a:.012+.072*np.clip(1-np.abs(a)/W(64),0,1)**.80,.020); sayap('kabuto_tengkuk__kuningan',W(82),W(278),lambda a:.014+.050*np.clip(1-np.abs(np.asarray(a)-np.pi)/W(98),0,1)**.70,.040)
# ================= pelindung pipi berengsel =================
ys=np.linspace(-.100,.050,51); Fd=g.S(g.tutup(F,.030,.004,2,True),.004); al=np.linspace(W(50),W(112),25); Rp=np.array([radius(Fd.astype(F4),lo,h,np.broadcast_to([0,y,CZ],(25,3)),D(al),.17) for y in ys]); Rp=N.gaussian_filter(N.maximum_filter(Rp,(5,5)),(3,2),mode='nearest'); from scipy.interpolate import RegularGridInterpolator as RG; rf=RG((ys,al),Rp,bounds_error=False,fill_value=None)
def Pp(b,v,sg):      # b: -1 depan .. 1 belakang
    b,v=np.broadcast_arrays(np.asarray(b,float),np.asarray(v,float)); lb=W(27)*np.interp(v,[0,.12,.5,.85,1],[.62,.80,1.,.72,.40]); aa=W(78)+b*lb-W(5)*v; y=YR-.006-(.098-.010*b**2)*v-.0022*np.abs(np.sin(b*np.pi*2.5))*np.clip(v*5-4,0,1); r=np.maximum(rf(np.stack([y,aa],-1).reshape(-1,2)).reshape(y.shape)+.0055,(np.interp(v,[0,.35],[1,0]))*(rx+.0035)); return np.stack([sg*r*np.sin(aa),y,CZ+r*np.cos(aa)],-1)
for sg in(1,-1):
    Q=lambda b,v,sg=sg:Pp(b,v,sg); K.lembar('kabuto_pipi__kuningan_ukir',Q,np.linspace(-1,1,21),np.linspace(0,1,17),0.,.0014,lambda q:(q-[0,0,CZ])*[1,0,1],uv=lambda b,v:np.stack([ur(v)*.62,ur(b)*.5+.5],-1)); e=np.linspace(-1,1,21); vv=np.linspace(0,1,17); tepi_=np.concatenate([Q(e,0.)[:-1],Q(1.,vv)[:-1],Q(e[::-1],1.)[:-1],Q(-1.,vv[::-1])[:-1]]); K.pipa('kabuto_pipi__kuningan',tepi_+u_((tepi_-[0,0,CZ])*[1,0,1])*.0007,.0018,True,ns=6)
    for b in(-.45,.45): p=(Q(b,0.)+bibir((W(78)+b*W(13)),0.,.01,0.)*[sg,1,1])/2; K.pipa('kabuto_pipi__kuningan',np.stack([p+[0,-.007,0],p+[sg*.0034,0,0],p+[0,.007,0]]),.0030,ns=7)      # engsel
# ================= tabung bulu di kiri depan dan bulu merah =================
A=W(40); p=S(A,.42,.0010); n=u_(luar(p)*[1,.2,1]); ax=u_(np.array([.30,1.,-.22])); T0=p+n*.0085-ax*.022; K.pipa('kabuto_mangkuk__kuningan',T0+np.outer(np.linspace(0,1,7),ax)*.056,[.0040,.0062,.0066,.0066,.0066,.0072,.0074],ns=12); K.pipa('kabuto_mangkuk__kuningan',np.stack([p-n*.0015,p+n*.0060]),.0055,ns=8)
T1=T0+ax*.050; rng=np.random.default_rng(5)
for i in range(26):
    ph=rng.uniform(0,2*np.pi); rr=np.sqrt(rng.uniform())*.0045; L=rng.uniform(.30,.44); q=np.linspace(0,1,12); sp=np.array([np.cos(ph),0,np.sin(ph)]); c=T1+sp*rr+np.outer(q,ax)*L*.92+np.outer(q**2,sp)*rng.uniform(.03,.085)+np.outer(q**2.2,[.03,-.075,-.150])*L/.42; tn=u_(np.gradient(c,axis=0)); sd_=u_(np.cross(tn,sp+[.01,.2,.02])); wd=np.interp(q,[0,.12,.45,.85,1],[.0010,.0040,.0085,.0060,.0008])*rng.uniform(.8,1.15); nn=np.cross(sd_,tn)
    J_=lambda i_,v,c=c,sd_=sd_,wd=wd,nn=nn:(lambda I,vv:np.stack([np.interp(I,np.arange(12),(c)[:,k]) for k in range(3)],-1)+np.stack([np.interp(I,np.arange(12),sd_[:,k]) for k in range(3)],-1)*(np.interp(I,np.arange(12),wd)*vv)[...,None]-np.stack([np.interp(I,np.arange(12),nn[:,k]) for k in range(3)],-1)*(np.interp(I,np.arange(12),wd)*.35*vv**2)[...,None])(*np.broadcast_arrays(np.asarray(i_,float),np.asarray(v,float)))
    K.lembar('kabuto_bulu__bulu',J_,np.arange(12.),np.linspace(-1,1,5),0.,.0006,lambda Q,nn=nn:0*Q+nn[5],tepi=False)
o=K.hasil(); o={n_:(m_[:4] if n_.endswith('__kuningan_ukir') else m_[:3]) for n_,m_ in o.items()}; o|={n_:m_[:3] for n_,m_ in K_.o.items()}
hl=np.concatenate([titik_permukaan(m_[0],m_[2],.004) for n_,m_ in o.items() if n_.startswith('kabuto')]); print('helm ke kepala paling dekat mm',round(sampel(F,lo,h,hl[hl[:,1]>-.19]).min()*1000,1)); simpan('kepala.npy',o); jumlah(o)
