# ikat kepala, topeng (menpo) dengan pelindung leher, kabuto 62 pelat, bulan sabit -> kepala.npy
from toolkit import *
from scipy.interpolate import RegularGridInterpolator as RG
W=np.radians; g1=lambda a,s=2.,**q:N.gaussian_filter1d(a,s,mode=q.get('mode','nearest'))
def tabel(x,y,T): f=RG((x,y),T,bounds_error=False,fill_value=None); return lambda a,b_:f(np.stack(np.broadcast_arrays(np.asarray(a,float),np.asarray(b_,float)),-1)).reshape(np.broadcast(a,b_).shape)
h=.0025
if not os.path.exists(SINI+'kepala_medan.npz'):
    with antre():
        g=Grid([-.14,-.24,-.17],[.14,.17,.17],h); fc=v[Fb]; sel=((fc.max(1)>g.lo-.05)&(fc.min(1)<np.array([.14,.17,.17])+.05)).all(1); e0=bertanda(g,trimesh.Trimesh(v,Fb[sel],process=False)); np.savez(SINI+'kepala_medan.npz',e0=e0.astype(np.float32),lo=g.lo)
q=np.load(SINI+'kepala_medan.npz'); g=Grid(q['lo'],[.14,.17,.17],h); e0=q['e0']; X,Y,Z=g.X,g.Y,g.Z; lo=g.lo; aX=np.abs(X); K=Kaku()
arah=lambda p:np.stack([np.sin(p),0*p,np.cos(p)],-1)
# ================= hachimaki =================
kp=g.S(g.tutup(np.maximum(e0,-.06-Y),.05,.004,1),.003); tg=.058-.10*np.clip(.02-Z,0,.14)*.55   # pita miring turun ke belakang
rng=np.random.default_rng(2); nz=g.S(rng.standard_normal(g.n).astype(np.float32),.010); nz/=nz.std(); hb=kp-.0046-.0011*np.sin((Y-tg)*420+1.2*nz)
jala(g,'hachimaki__kain_gading',mx(hb,-(hb+.0085),np.abs(Y-tg)-.0205),3000)
bk=np.array([0,.058-.10*.13*.55,0]); r=radius(kp,lo,h,np.array([0,bk[1],-.02]),np.array([0,0,-1.]),.14,0,200); c=np.array([0,bk[1],-.02-float(r)-.008]); K.bola('hachimaki__kain_gading',c,.0085,(1.2,1,.7),2)
kpg=lambda p:sampel(kp,lo,h,p)
for sg in(1,-1):
    P0=[c+[sg*.004,-.004,-.001],c+[sg*.016,-.022,.000],c+[sg*.022,-.050,.012]]; p=Cs([0,1,2],np.array(P0))(np.linspace(0,2,12)); d=kpg(p); p[:,2]-=np.clip(.004-d,0,.05); K.isi('hachimaki__kain_gading',[Sj.pita(p,[1,.1,0],.0022,np.float64(.0085))])
# ================= menpo: topeng besi =================
fb_=g.S(g.tutup(np.maximum(e0,Y-.04),.012,.003,1),.0030); D_=np.minimum(fb_,e0+.0015)
lh=.0088+.0052*np.clip((-.008-Y)/.036,0,1.1); hid=np.sqrt((X/lh)**2+((Y+.031)/.028)**2+((Z-.106)/.031)**2); hid=(hid-1)*lh        # hidung tegas
hid2=np.sqrt((aX-.0118)**2+(Y+.049)**2*1.2+(Z-.114)**2)-.0072; ns_=np.minimum(hid,hid2)
sm=lambda a,b_,k_:(lambda t:b_*(1-t)+a*t-k_*t*(1-t))(np.clip(.5+.5*(b_-a)/k_,0,1))
mk=D_-.0062
pip=.0050*np.exp(-((aX-.052)/.017)**2-((Y+.052)/.016)**2)*(Z>0)      # tulang pipi
lip=np.sqrt((X/.031)**2+((Y+.0800)/.0125)**2); bib=.0046*np.exp(-((lip-1.33)/.24)**2)*(Z>.05)
ker=.0024*np.sin((Y+.02)*2*np.pi/.0125+aX*30)*np.exp(-((aX-.050)/.020)**2-((Y+.088)/.022)**2)*(Z>0)   # kerut pipi bawah
dag=.0055*np.exp(-(X/.020)**2-((Y+.112)/.012)**2)*(Z>.03)
mk=mk-pip-bib-ker-dag; mk=sm(mk,ns_-.0035,.007); mk=g.S(mk.astype(np.float32),.0018)
gf=Grid([-.10,-.135,-.004],[.10,.010,.152],.0014); mf=g.ke(mk,gf); X,Y,Z=gf.X,gf.Y,gf.Z; aX=np.abs(X); lf=np.sqrt((X/.031)**2+((Y+.0800)/.0125)**2)
ym=np.where(aX<.014,-.004,-.004-.028*ss((aX-.010)/.020)); ym=np.where(aX>.034,-.032+.020*ss((aX-.050)/.028),ym); bat=mx(Y-ym,-.128-Y,.004-Z,-(Y+.150-.62*np.clip(.09-Z,0,.2)))
topeng=mx(mf,-(mf+.0042),bat,np.where(Z>.05,(1-lf)*.0125,-1.)); jala(gf,'menpo__lak',topeng,8600); X,Y,Z=g.X,g.Y,g.Z; aX=np.abs(X)
np.savez(SINI+'menpo_medan.npz',mk=mk.astype(np.float32),lo=lo)
mkf=lambda p:sampel(mk,lo,h,p)
class BM(Benda):
    def __init__(s,f): s.at=f
bm=BM(mkf)
# tepi bergulung sepanjang garis atas dan bibir
def dikulit(P_,j,n=40,it=16):   # kurva ditempel ke topeng
    p=Cs(np.arange(len(P_)),np.array(P_,float))(np.linspace(0,len(P_)-1,n))
    for _ in range(it): p=p+bm.grad(p)*(j-mkf(p))[:,None]*.8
    return p
xs=np.linspace(0,.079,30); yt=np.where(xs<.014,-.0045,-.0045-.028*ss((xs-.010)/.020)); yt=np.where(xs>.034,-.0325+.020*ss((xs-.050)/.028),yt); 
zt=np.array([.17-np.argmax(sampel(mk,lo,h,np.stack([0*np.arange(160)+x,0*np.arange(160)+y,.17-np.arange(160)*.001],1))<0)*.001 for x,y in zip(xs,yt)]); L=np.stack([xs,yt,zt],1); L=np.concatenate([L[::-1]*[-1,1,1],L[1:]]); L=g1(L,1.2,axis=0) if False else N.gaussian_filter1d(L,1.0,axis=0); K.pipa('menpo__tepi_lak',L,.0021,ns=6)
t=np.linspace(0,2*np.pi,33)[:-1]; p=np.stack([.0315*np.cos(t),-.0800+.0132*np.sin(t),0*t+.12],1); p[:,2]=[.17-np.argmax(sampel(mk,lo,h,np.stack([0*np.arange(160)+x,0*np.arange(160)+y,.17-np.arange(160)*.001],1))<0)*.001 for x,y in p[:,:2]]; p[:,2]=g1(p[:,2],2.,mode='wrap')-.0005; K.pipa('menpo__lak_merah',p,.0024,True,ns=6)
for sg in(1,-1):   # pasak hidung (hidung bisa dilepas) dan kait tali di pipi
    q=dikulit([[sg*.021,-.020,.098]]*2,.002,2)[0]; K.bola('menpo__besi_gelap',q,.0030,(1,1,1),1); q=dikulit([[sg*.070,-.070,.050]]*2,.001,2)[0]; n=bm.grad(q[None])[0]; K.pipa('menpo__tepi_lak',np.array([q,q+n*.007,q+n*.009+[0,-.004,0],q+n*.009+[0,-.010,0]]),[.0030,.0028,.0026,.0022],ns=6)
# kumis dan jenggot sabut palem
rg=np.random.default_rng(7)
def helai(p0,d,L,tk,r=.00085):
    n=5; t=np.linspace(0,1,n); g_=np.array([0,-1.,0]); p=p0+np.outer(t*L,d)+np.outer(t**2*L*tk,g_); q=mkf(p); p=p+bm.grad(p)*np.clip(.0022-q,0,.03)[:,None]*(t>.01)[:,None]; K.isi('menpo__sabut',pipa(p,np.linspace(r,r*.35,n),False,3))
for sg in(1,-1):
    for i in range(80):
        x=rg.uniform(.004,.036); y=-.0635-.0004+rg.normal()*.0022-.10*max(0,x-.02); p0=dikulit([[sg*x,y,.12]]*2,-.0005,2)[0]; n=bm.grad(p0[None])[0]; d=u_(np.array([sg*(1.0+.4*rg.normal()*.4),-.10+.22*rg.normal(),0])+n*rg.uniform(.35,.75)); helai(p0,d,rg.uniform(.022,.036),rg.uniform(.25,.60))
    for i in range(16):
        p0=dikulit([[sg*rg.uniform(0,.009),-.1035+rg.normal()*.0015,.11]]*2,-.0005,2)[0]; n=bm.grad(p0[None])[0]; helai(p0,u_(np.array([sg*rg.uniform(-.2,.5),-.7,0])+n*.8),rg.uniform(.016,.030),.25)
# tare: tiga tingkat pelindung leher, tepi bawah bergelombang
YT0,YT1=-.112,-.196
def Str(a,v): a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); t=a*W(94); y=YT0+(YT1-YT0)*v-.010*np.cos(t)*(1-.3*v); return np.stack([(.079+.030*v)*np.sin(t),y,-.004+(.083+.036*v)*np.cos(t)],-1)
rt=lambda Q:(Q-np.array([0,0,-.004]))*[1,0,1]
tirai(K,'menpo',Str,np.linspace(0,1,4),rt,nu=29,kolom=np.linspace(-.72,.72,7),tindih=.16,mimi=.955,silang=1,teb=.0020,tumpuk=.0046,rm=.0024,rt=.0018,ujung_bawah=lambda A:.085*np.abs(np.sin(A*np.pi*2.5))**.7)
_tp=lapis['menpo__lak']; _k=(_tp[0][:,1]<-.085)&(((_tp[1])*rt(_tp[0])).sum(1)>0); _kt=cKDTree(_tp[0][_k])
for a in np.linspace(-.70,.70,8):   # tali penggantung leher ke tepi bawah topeng
    q1,_=tata(Str,a,.07,.0075,rt); q0=_tp[0][_k][_kt.query(q1+[0,.006,0])[1]]; n0=_tp[1][_k][_kt.query(q1+[0,.006,0])[1]]; n0=n0/np.linalg.norm(n0); K.pipa('menpo__tali_nila',np.array([q1,(q0+q1)/2+(n0+u_(rt(q1)))*.0022,q0+n0*.0012]),.0020,ns=5)
# tali topeng ke belakang kepala
hr=g.S(np.minimum(kp,D_),.003); hrf=lambda p:sampel(hr,lo,h,p); bh=BM(hrf)
for y0,yb in((-.0225,-.012),):
    for sg in(1,-1): 
        a=np.array([sg*.0775,-.066,.020]); PT=[a,[sg*.090,-.052,-.030],[sg*.066,-.046,-.085],[0,-.046,-.115]]; K.pipa('menpo__tali_hitam',bh.rebah(PT,.0040,36,False),.0036,ns=6)
c=bh.rebah([[0,-.046,-.115]]*2,.0050,8,False)[3]; simpul(K,'menpo__tali_hitam',c,[0,0,-1],[0,1,0],.020,.0028,.8,6)
# ================= kabuto =================
C=np.array([0,.044,-.006]); ax,ay,azf,azb=.1065,.132,.123,.127     # rujukan 22,7 x 26,0 cm, tinggi 13 (diperbesar sedikit)
def Bw(t,f,o=0.):
    t,f=np.broadcast_arrays(np.asarray(t,float),np.asarray(f,float)); H_=np.sin(f); r=(1-H_**2.35)**(1/2.05); az=np.where(np.cos(t)>0,azf,azb); return np.stack([(ax*r+o*np.cos(f)**.5)*np.sin(t),C[1]+(ay+o)*H_+.006*(1-np.cos(t))/2*H_,C[2]+(az*r+o*np.cos(f)**.5)*np.cos(t)-.004*H_],-1)
rk=lambda Q:Q-C-[0,.02,0]
NP=62; fr=np.array([0,.30,.58,.74,.86]); hg=np.array([.0002,.0004,.0008,.0030,.0030]); tp=(np.arange(NP)[:,None]+fr[None]).ravel()*2*np.pi/NP+W(180/NP)*0-.80*2*np.pi/NP; hr_=np.tile(hg,NP); fs_=np.concatenate([np.linspace(W(1.5),W(60),8),W(np.array([66,71,75,78.5,81.5]))])
fd=np.clip((W(83)-fs_)/W(9),0,1)**.7; G=Bw(tp[:,None],fs_[None]); e_=1e-3; nn=u_(np.cross(Bw(tp[:,None]+e_,fs_[None])-Bw(tp[:,None]-e_,fs_[None]),Bw(tp[:,None],fs_[None]+e_)-Bw(tp[:,None],fs_[None]-e_))); nn*=np.sign((nn*rk(G)).sum(-1,keepdims=True)); G2=G+nn*(hr_[:,None]*fd[None])[...,None]
def tutupkan(G,rj): G=np.concatenate([G,G[:1]]); m=kisi(G); n=m[1].reshape(G.shape).copy(); n[0]=n[-1]=u_(n[0]+n[-1]); s=np.sign((n*rj(G)).sum()); return (m[0],n.reshape(-1,3)*s,m[2] if s>0 else m[2][:,::-1])
K.tambah('kabuto_batok__lak',tutupkan(G2,rk)); t6=np.linspace(0,2*np.pi,49)[:-1]; Gd=Bw(t6[:,None],np.linspace(0,W(81.5),12)[None],-.0035); K.tambah('kabuto_batok__lak',tutupkan(Gd,lambda Q:-rk(Q)))
a=np.linspace(0,2*np.pi,29)[:-1]; K.pipa('kabuto_batok__tepi_lak',Bw(a,0*a+W(81.5),-.0010),.0026,True,ns=6)      # lubang puncak polos, tanpa hiasan
# ikat pinggang batok (koshimaki)
def SK(a,v): a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); return Bw(a,0*a,0.)*[1,0,1]+np.stack([np.sin(a)*.0014,C[1]+.017-.034*v,np.cos(a)*.0014],-1)
a=np.linspace(0,2*np.pi,61); K.lembar('kabuto_batok__lak',SK,a,np.linspace(0,1,4),.0008,.0024,lambda Q:(Q-C)*[1,0,1]); 
for v_ in(0,1.): q=SK(a[:-1],v_)*1.; q=q+u_((q-C)*[1,0,1])*.0022; K.pipa('kabuto_batok__tepi_lak',q,.0020,True,ns=5)
# empat lubang angin dan empat paku (shiten-byo)
for t in(W(45),W(135),W(225),W(315)):
    p,p2=Bw(t,W(30),.0040),Bw(t,W(41),.0040); K.bola('kabuto_batok__lak',p2,.0058,(1,1,1),2); n=u_(rk(p)); e1=u_(np.cross(n,[0,1,0])); e2=np.cross(n,e1); s=np.linspace(0,2*np.pi,17)[:-1]; K.pipa('kabuto_batok__besi_gelap',p+.0036*(np.cos(s)[:,None]*e1+np.sin(s)[:,None]*e2),.0013,True,ns=5)
# ---- mabizashi ----
def Sv(a,v): a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); t=a*W(70); q=Bw(t,0*t,.0030); d=u_(np.stack([np.sin(t)*.80,-.72+0*t,np.cos(t)],-1)); return q+[0,.002,0]+d*(v*(.050*np.cos(a*1.30)**.55))[...,None]+np.stack([0*t,.006*np.sin(np.pi*v),0*t],-1)
rv=lambda Q:np.array([0,1,.4])+0*Q; us=np.linspace(-1,1,33); vs=np.linspace(0,1,7); K.lembar('kabuto_visor__lak',Sv,us,vs,0.,.0026,rv); q,_=tata(Sv,us,us*0+1.,.0013,rv); K.pipa('kabuto_visor__tepi_lak',q,.0026,ns=6); q,_=tata(Sv,us,us*0+.03,.0020,rv); K.pipa('kabuto_visor__tepi_lak',q,.0022,ns=5)
for a in(-.72,-.36,.36,.72): q,_=tata(Sv,a,.16,.0030,rv); K.bola('kabuto_visor__lak',q,.0036,(1,1,1),1)
# tiang penyangga hiasan depan (haraidate)
zf=lambda y:Bw(0.,np.arcsin(np.clip((y-C[1])/ay,0,.99)))[2]
pt=np.array([Sv(0.,.62)+[0,.003,0],Sv(0.,.25)+[0,.006,0],[0,.070,zf(.070)+.0075],[0,.105,.1165],[0,.140,.1245]]); pt=Cs(range(5),pt)(np.linspace(0,4,18)); K.isi('kabuto_visor__lak',[Sj.pita(pt,[1,0,0],.0034,.0058)]); K.isi('kabuto_visor__emas',[Sj.pita(pt[9:15]+[0,0,.0032],[1,0,0],.0016,.0034)]); K.bola('kabuto_visor__besi_gelap',pt[4]+[0,.001,.003],.0030,(1,1,1),1)
# ---- shikoro empat tingkat ----
TS=W(62)
def Sk(a,v):
    a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); t=np.pi+a*(np.pi-TS+W(5)*v); e=np.sin(np.clip(v,0,1.12)/1.12*np.pi/2)**.95; y=C[1]-.004-.128*v-.014*v*(1-np.cos(t))/2; rx=ax+.006+(.196-ax-.006)*e; rf=azf+.004+(.158-azf)*e; rb=azb+.006+(.192-azb)*e; rz=np.where(np.cos(t)>0,rf,rb); return np.stack([rx*np.sin(t),y,C[2]+rz*np.cos(t)],-1)
rs=lambda Q:(Q-np.array([0,-.30,0])); tirai(K,'kabuto_shikoro',Sk,np.linspace(0,1,5),rs,nu=55,kolom=np.linspace(-.86,.86,13),tindih=.14,mimi=.975,silang=1,teb=.0024,tumpuk=.0052,rm=.0030)
# ---- fukigaeshi kecil: ujung bunga, lambang bunga plum tembus ----
for sg in(1,-1):
    E=Sk(-sg*1.0*1.0,np.array(.10)); E=np.array(E); mj=np.array([sg*.80,.10,.30]); mj=u_(mj); at_=u_(np.array([sg*.12,1,-.10])-mj*(np.array([sg*.12,1,-.10])@mj)); nr=np.cross(mj,at_); nr=nr*np.sign(nr[2])
    def Sf(a,v,E=E,mj=mj,at_=at_,nr=nr): a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); s=.042*v; w=(.0135+.0085*np.sin(np.clip(v,0,1)*np.pi*.62)); w=w*np.sqrt(np.clip(1-np.clip((v-.70)/.32,0,1)**2,0,1))+.0015; return E+nr[None]*0+mj*(s+.004*np.exp(-(a/.25)**2)*np.clip((v-.8)/.2,0,1))[...,None]+at_*(a*w-.004+.010*np.clip(v,0,None)**1.5)[...,None]+nr*(.004+.010*np.sin(np.clip(v*1.2,0,1)*np.pi/2))[...,None]
    rf=lambda Q,nr=nr:nr+0*Q; us=np.linspace(-1,1,11); vs=np.linspace(0,.985,12); K.lembar('kabuto_fukigaeshi__lak',Sf,us,vs,0.,.0024,rf); A_,V_=tepian(Sf,us,vs); q,_=tata(Sf,A_,V_,.0012,rf); K.pipa('kabuto_fukigaeshi__tepi_lak',q,.0018,True,ns=5)
    c,n=tata(Sf,0.,.62,.0026,rf); 
    for i in range(5): f=i*2*np.pi/5+np.pi/2; q=c+(np.cos(f)*mj+np.sin(f)*at_)*.0068; K.tambah('kabuto_fukigaeshi__perak',pindah(pipa(np.array([[0,0,-.0006],[0,0,.0009],[0,0,.0011]]),[.0043,.0043,.0001],ns=10),np.stack([mj,at_,nr*np.sign(np.cross(mj,at_)@nr)],1) if False else np.stack([np.cross(at_,nr),at_,nr],1),q)[0])
    K.bola('kabuto_fukigaeshi__perak',c,.0026,(1,1,1),1)
# ---- lapisan dalam dan tali dagu ----
Gl=Bw(t6[:,None],np.linspace(W(2),W(80),12)[None],-.0062); K.tambah('kabuto_dalam__rami_putih',tutupkan(Gl,lambda Q:-rk(Q))); Gl2=Bw(t6[:,None],np.linspace(W(2),W(80),12)[None],-.0042); K.tambah('kabuto_dalam__rami_putih',tutupkan(Gl2,rk)); a=t6; K.pipa('kabuto_dalam__rami_putih',Bw(a,W(2.),-.0052),.0024,True,ns=5)
mu=np.minimum(mk,hr); mu=g.S(mu,.002); muf=lambda p:sampel(mu,lo,h,p); bu_=BM(muf)
KD=np.array([[.0985,.046,.000],[.0945,.010,.012],[.0890,-.045,.030],[.060,-.106,.052],[.0,-.137,.080]]); KD=np.concatenate([KD,KD[-2::-1]*[-1,1,1]]); p=Cs(range(9),KD)(np.linspace(0,8,80)); 
for _ in range(14): d=muf(p); p=p+bu_.grad(p)*np.clip(.0062-d,-.004,.03)[:,None]*(np.abs(p[:,:1])<.092)*.8; p[1:-1]=(p[1:-1]*2+p[:-2]+p[2:])/4
K.pipa('kabuto_dalam__tali_hitam',p,.0056,ns=8); c=p[40]; simpul(K,'kabuto_dalam__tali_hitam',c+[0,.001,.005],[0,-.15,1],[0,1,0],.026,.0046,.75,7)
# ---- maedate: bulan sabit emas. ujung panjang di kiri pemakai (+X), ujung pendek di kanan ----
kf=.001135; PX_=np.array([62,100,130,200,260,315,368,440,520,600,700,780,835.]); PY_=np.array([152,186,207,240,255,260,258,245,220,184,133,84,50.]); XB=(PX_-368)*kf; YA=(260-PY_)*kf; tebal=np.array([5,14,21,31,35,37,36.5,35,32,28,21.5,14,5])*kf; ybawah=.139; zc=.1300   # tepi bawah diukur dari foto depan museum: lebar mangkuk helm = 180 px
xb=np.linspace(XB[0],XB[-1],64); from scipy.interpolate import UnivariateSpline as Us; yb=Us(XB,YA,s=13*.0018**2)(xb); w=np.interp(xb,XB,tebal); w=g1(w,2.5); T=u_(np.stack([np.gradient(xb),np.gradient(yb)],1)); Nn=np.stack([-T[:,1],T[:,0]],1); b0=np.stack([xb,yb+ybawah],1); c=np.stack([b0,b0+Nn*(w*.5)[:,None],b0+Nn*w[:,None]],1)
zz=lambda x:zc-.028*(np.abs(x)/.40)**2
F_=np.concatenate([c,zz(c[...,:1])],-1); dn=np.array([0,0,1.])
qn=np.linspace(0,1,7); F_=np.stack([np.concatenate([b0+Nn*(w*u_a)[:,None],(zz(b0[:,:1]+Nn[:,:1]*(w*u_a)[:,None])+.0022*np.sin(np.pi*u_a)*(w[:,None]/.035))],1) for u_a in qn],1)
for sg in(1,-1):
    G_=F_+dn*(.0017*sg) if sg>0 else F_*1.-dn*.0017; m=kisi(G_); m=m if (m[1]@dn).sum()*sg>0 else (m[0],-m[1],m[2][:,::-1]); K.tambah('kabuto_maedate__emas_daun',m)
kel=np.concatenate([F_[:,0],F_[-1,1:],F_[::-1,-1][1:],F_[0,::-1][1:-1]]); K.pipa('kabuto_maedate__emas_daun',kel,.0019,True,ns=6)
i0=int(np.argmin(np.abs(xb))); m_=F_[i0,3]; K.isi('kabuto_maedate__besi_gelap',[Sj.pita(np.array([m_+[0,.012,-.0025],m_+[0,.004,-.0075],m_+[0,-.010,-.0085],m_+[0,-.020,-.0045]]),[1,0,0],.0020,.0075)]); print('bulan sabit lebar cm',round((kel[:,0].max()-kel[:,0].min())*100,1),'tiang ke bulan mm',np.round((m_-pt[-1])*1000,1))
D={n:m for n,m in K.hasil().items()}; 
for n,m in lapis.items(): D[n]=tuple(np.concatenate([np.asarray(m[i]),D[n][i]]) if n in D and i<2 else (np.concatenate([np.asarray(m[2]),D[n][2]+len(m[0])]) if n in D and i==2 else np.asarray(m[i])) for i in range(3)) if n in D else m
simpan('kepala.npy',D); jumlah(D)
