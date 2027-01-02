# topi rotan kerucut, ban kepala bergaris, bilah lukis, papan jambul yang condong ke belakang, dan bulu ayam -> kepala.npy
from toolkit import *
K=Kaku(); m=irisan(-.20,.16,('dT','no')); g=m.g; F=m.dT; lo,h=g.lo,g.h; CZ=-.012; a=np.linspace(0,2*np.pi,97); D=lambda a:np.stack([np.sin(a),0*a,np.cos(a)],-1); YR=.046; MIR=W(-7)      # sedikit menunduk ke depan
Rm=sumbu([1,0,0],7); pv=np.array([0,YR,CZ]); ub=lambda Q:(np.asarray(Q)-pv)@Rm.T+pv; balik=lambda Q:(Q-pv)@Rm+pv
R0=np.array([radius(F,lo,h,ub(np.broadcast_to([0,y,CZ],(97,3))),D(a)@Rm.T,.17) for y in np.linspace(YR-.004,.125,14)]); r0=np.nanmax(np.where(np.isfinite(R0),R0,0),1); print('jari kepala',np.round(r0[:6],3))
yk=np.linspace(YR-.004,.125,14); HT=.205; rx=.128      # kerucut tumpul: jari-jari bawah 12,8 cm, tinggi 20,5 cm
prof_r=lambda s:np.interp(s,[0,.12,.45,.75,.92,1.],[1.,.93,.70,.47,.33,.0]); prof_y=lambda s:YR+HT*np.interp(s,[0,.12,.45,.75,.92,1.],[0,.12,.50,.82,.985,1.]); kb=np.interp(yk,prof_y(np.linspace(0,1,40)),prof_r(np.linspace(0,1,40)))*rx; print('longgar mm',np.round((kb-r0)*1000)[:14])
def S(a,s,o=0.): a,s=np.broadcast_arrays(np.asarray(a,float),np.asarray(s,float)); r=prof_r(s)*rx+o; return ub(np.stack([r*np.sin(a),prof_y(s)+o*.4,CZ+r*np.cos(a)*1.04],-1))
luar=lambda Q:Q-np.array([0,.03,CZ]); s=np.r_[np.linspace(0,.92,24),.96,.995]; ur=lambda q:np.asarray(q,float); uv=lambda a,s:np.stack([ur(a)/(2*np.pi)*3,ur(s)*1.],-1)
K.lembar('kabuto_topi__rotan_topi',S,a,s,0.,.0030,luar,uv=uv,tepi=False)
def tepi(a,q): a,q=np.broadcast_arrays(np.asarray(a,float),np.asarray(q,float)); r=rx-.004+.024*q; return ub(np.stack([r*np.sin(a),YR+.004-.006*q,CZ+r*1.04*np.cos(a)],-1))
K.lembar('kabuto_topi__rotan_topi',tepi,a,np.linspace(0,1,4),0.,.0032,lambda Q:0*Q+[0,1.,0],uv=lambda a,q:np.stack([ur(a)/(2*np.pi)*3,.02+.10*ur(q)],-1)); e=a[:-1]; utas(K,'kabuto_topi__tepi_topi',tepi(e,1.0)+[0,.0015,0],.0042,pilin=.016,n=2,ns=5,tutup=True)
# ban kepala bergaris di bawah pinggiran: menempel ke kepala, tersambung ke pinggiran topi
rb=float(np.nanmax(r0[:2]))+.0045; rb=max(rb,.098)
def ban(a,q): a,q=np.broadcast_arrays(np.asarray(a,float),np.asarray(q,float)); r=rb+(rx-.004-rb)*np.clip(q,0,1)**3; return ub(np.stack([r*np.sin(a),YR-.030+.034*q,CZ+r*1.04*np.cos(a)],-1))
K.lembar('kabuto_topi__ban_topi',ban,a,np.linspace(0,1,9),0.,.0030,luar,uv=lambda a,q:np.stack([ur(a)/(2*np.pi)*5,1-ur(q)],-1))
# bilah lukis di kiri dan kanan
for sg in(1,-1):
    f=lambda u,v,sg=sg:S(sg*W(90)+ur(u)*.0125/np.maximum(prof_r(.02+.90*ur(v))*rx,.03),.02+.90*ur(v),.0036); K.lembar('kabuto_bilah__bilah',f,np.linspace(-1,1,5),np.linspace(0,1,25),0.,.0022,luar,uv=lambda u,v:np.stack([ur(u)*.5+.5,1-ur(v)],-1))
# dudukan kulit di puncak dan papan jambul condong 45 derajat ke belakang
def tutup_(a,q): a,q=np.broadcast_arrays(np.asarray(a,float),np.asarray(q,float)); s=np.interp(q,[0,1],[.80,.999]); return S(a,s,.0048)
K.lembar('kabuto_jambul__papan_polos',tutup_,a,np.linspace(0,1,8),0.,.0026,luar)
P0=S(0.,.97)*[0,1,1]+[0,.002,0]; ar=W(47); T_=np.array([0,np.cos(ar),-np.sin(ar)]); N_=np.array([0,np.sin(ar),np.cos(ar)]); PJ=.300; PB=.0260
papan=lambda q:P0+q[...,:1]*[1,0,0]+(q[...,1:2]-.022)*T_+q[...,2:]*N_; pts=lambda q:papan(np.asarray(q,float))
K.lembar('kabuto_jambul__papan',lambda u,v:P0+(ur(u)*PB)[...,None]*[1,0,0]+(ur(v)*PJ-.022)[...,None]*T_,np.linspace(-1,1,5),np.linspace(0,1,13),.0035,.0010,lambda Q:0*Q+N_,uv=lambda u,v:np.stack([ur(u)*.5+.5,1-ur(v)],-1),tepi=False); keping(K,'kabuto_jambul__papan_polos',[[-PB,0],[PB,0],[PB,PJ],[-PB,PJ]],-.0035,.0036,pts)
# ================= bulu ayam di balik papan =================
rng=np.random.default_rng(4)
def bulu(nm,B0,d0,d1,le,lb,n=11):      # satu helai: mulai searah d0 lalu melengkung ke d1
    v=np.linspace(0,1,n); d=u_(np.outer(1-v**.9,d0)+np.outer(v**.9,d1)); C=B0+np.cumsum(np.r_[[0*B0],.5*(d[1:]+d[:-1])],0)*le/(n-1); sd=u_(np.cross(d,[.2,.1,1.])+1e-6); w=lb*np.interp(v,[0,.12,.45,.8,1],[.15,.8,1.,.75,.05]); f=lambda i,q:np.stack([np.interp(i,v,C[:,k]) for k in range(3)],-1)+(np.interp(i,v,w)*ur(q))[...,None]*np.stack([np.interp(i,v,sd[:,k]) for k in range(3)],-1); nn=u_(np.cross(sd,d))[n//2]; K.lembar(nm,f,v,np.linspace(-1,1,4),0.,.0006,lambda Q:0*Q+nn,tepi=False)
for i in range(46):
    q=.06+.92*(i/45); x=rng.uniform(-.020,.020); B0=papan(np.array([x,q*PJ,-.0030])); sg=np.sign(x+1e-9); d0=u_(-N_*.9+T_*rng.uniform(.2,.8)+[sg*rng.uniform(.1,.7),0,0]); d1=u_(np.array([sg*rng.uniform(.1,.7),-rng.uniform(.3,1.),-rng.uniform(.2,.8)])); bulu('kabuto_bulu__'+rng.choice(['bulu_hitam','bulu_cokelat','bulu_cokelat','bulu_putih'],p=[.42,.28,.18,.12]),B0,d0,d1,rng.uniform(.055,.105),rng.uniform(.0045,.0080))
for i in range(9): x=(i-4)*.0052; B0=papan(np.array([x,PJ-.012,-.0032])); bulu('kabuto_bulu__'+('bulu_putih' if i%3==0 else 'bulu_hitam'),B0,u_(T_-.25*N_+[x*8,0,0]),u_(T_*.7+[x*30,-.35,-.5]),.085+.02*(i%2),.0075)
o={n:(q if n.endswith(('rotan_topi','ban_topi','__papan','__bilah')) else q[:3]) for n,q in K.hasil().items()}; simpan('kepala.npy',o); jumlah(o)
