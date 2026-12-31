# szyszak: tempurung setengah bola, jambul baja, pet dengan pelindung hidung yang bisa digeser, pelindung pipi berlubang hati, pelindung tengkuk lima bilah, lapisan dalam, tali dagu -> kepala.npy
from fluting import *
K=Kaku(); W=np.radians; ab=np.abs; pi_=np.pi; YT,Y0,CZ=.142,.030,-.002; wr=lambda t:np.mod(np.asarray(t,float)+pi_,2*pi_)-pi_; HTI=np.array([(0,-.95),(.42,-.42),(.80,.02),(.84,.42),(.58,.66),(.26,.62),(0,.34),(-.26,.62),(-.58,.66),(-.84,.42),(-.80,.02),(-.42,-.42)])
def lonjong(t,ax,af,ab_,p=2.1): s,c=ab(np.sin(t)),np.cos(t); return ((s/ax)**p+(ab(c)/np.where(c>0,af,ab_))**p)**(-1/p)
Re=lambda t:lonjong(t,.1020,.1200,.1215); rh=lambda Q:Q-[0,.02,CZ]
def Sk(t,f,o=0.):      # f 0 tepi bawah .. pi/2 puncak
    t,f=np.broadcast_arrays(np.asarray(t,float),np.asarray(f,float)); r=Re(t)*np.cos(f)**.92; p=np.stack([r*np.sin(t),Y0+(YT-Y0)*np.sin(f),CZ+r*np.cos(t)],-1); n=u_(np.stack([np.sin(t)*np.cos(f),np.sin(f)*.95,np.cos(t)*np.cos(f)],-1)); return p+n*(np.asarray(o)[...,None] if np.ndim(o) else o)
def lathe(nm,F,us,vs,puncak=False):
    U,V=np.meshgrid(us,vs,indexing='ij'); S=F(U,V); m=kisi(S); m=m if (m[1].reshape(S.shape)*rh(S)).sum()>0 else (m[0],-m[1],m[2][:,::-1]); n=m[1].reshape(S.shape); n[0]=n[-1]=u_(n[0]+n[-1]); K.tambah(nm,(m[0],n.reshape(-1,3),m[2]))
T=np.linspace(-pi_,pi_,81); lathe('kabuto_tempurung__baja',Sk,T,np.r_[-.10,np.linspace(0,pi_/2-1e-3,17)]); K.pipa('kabuto_tempurung__baja',Sk(T[:-1],-.10),.0014,True,ns=5)
def pita(nm,F,s,w,off=.0010,mut=True):      # jalur kuningan berpola: F(s,v) v=-1..1
    v=np.linspace(-1,1,4); S=F(s[:,None],v[None]); m=kisi(S); m=m if (m[1].reshape(S.shape)*rh(S)).sum()>0 else (m[0],-m[1],m[2][:,::-1]); l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(S[:,1],axis=0),axis=1))]; K.tambah(f'{nm}__emas_pola',(m[0],m[1],m[2],(np.stack([np.repeat(l[:,None],4,1),np.broadcast_to(v*w,(len(s),4))],-1)/.040).reshape(-1,2)))
    for j in(0,3): K.pipa(f'{nm}__emas',jarak_(S[:,j],.011)(S[:,j]),.0011,ns=5)
    if mut: L_=S[:,1]*.5+S[:,2]*.5; L_=jarak_(L_,.0098)(L_); mutiara_(K,f'{nm}__emas',L_,rh(L_),.0021,.0016)
pita('kabuto_tempurung',lambda s,v:Sk(s,-.035+.062*v,.0012),np.linspace(-W(262)/2,W(262)/2,61)+pi_,.006)
for t0 in(W(62),W(118),-W(62),-W(118)):      # mawar kuningan persegi di sisi tempurung
    ke=di_atas(lambda a,b:Sk(a,b),t0,.52,.0002,rh,pi_/4); f=np.linspace(0,2*pi_,33)[:-1]; rm=.0135*(1+.14*np.cos(4*f)+.06*np.cos(8*f)); keping(K,'kabuto_tempurung__emas',np.stack([rm*np.cos(f),rm*np.sin(f)],1),0,.0014,ke,.0008); p=ke(np.array([[0,0,.0014],[0,0,.0024]])); paku(K,'kabuto_tempurung__emas',p[:1],p[1]-p[0],.0055,.0040)
# ================= jambul baja di garis tengah =================
g=np.linspace(W(40),W(164),45); mid=lambda a:Sk(np.where(a<pi_/2,0.,pi_),np.where(a<pi_/2,a,pi_-a)); s=(g-g[0])/(g[-1]-g[0]); tg=.043*np.sin(pi_*s**.86)**.62; pm=mid(g); nm_=u_(np.stack([0*g,np.sin(g),np.cos(g)],1)); luar_=pm+nm_*(tg[:,None]+.0010)
for sx in(1,-1):
    v=np.array([-.06,.12,.45,.8,1.]); S=pm[:,None]+(luar_-pm)[:,None]*v[:,None]+np.array([sx,0,0])*(.0052*np.exp(-np.clip(v,0,1)/.10)+.0011)[:,None]; m=kisi(S); k=m[1][:,0].sum()*sx>0; K.tambah('kabuto_jambul__baja',m[:3] if k else (m[0],-m[1],m[2][:,::-1]))
    v=np.linspace(0,1,3); S=luar_[:,None]-nm_[:,None]*(v*.0085)[:,None]+np.array([sx,0,0])*.0017; m=kisi(S); k=m[1][:,0].sum()*sx>0; m=m if k else (m[0],-m[1],m[2][:,::-1]); l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(luar_,axis=0),axis=1))]; K.tambah('kabuto_jambul__emas_pola',(m[0],m[1],m[2],(np.stack([np.repeat(l[:,None],3,1),np.broadcast_to(v*.0085,(45,3))],-1)/.040).reshape(-1,2))); L_=S[:,1]; L_=jarak_(L_,.0105)(L_)[1:-1]; mutiara_(K,'kabuto_jambul__emas',L_,[[sx,0,0]],.0020,.0015); [paku(K,'kabuto_jambul__emas',(pm[i]+nm_[i]*.0055+[sx*.0040,0,0])[None],[[sx,.2,0]],.0030,.0022) for i in(3,13,23,33,41)]
K.pipa('kabuto_jambul__emas',jarak_(luar_,.010)(luar_),.0021,ns=6)
# ================= pet dan pelindung hidung =================
WP=W(74)
def Fp(a,b):      # b=-1 pangkal, b=1 ujung
    a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); t=WP*a; v=(b+1)/2; p=Sk(t,-.02,.0016); L_=.060*np.clip(1-ab(a)**2.6,0,1)**.62+.004; d=np.stack([np.sin(t)*.55,-.10+0*t,np.cos(t*.55)],-1); q=p+u_(d)*(L_*v)[...,None]; q[...,1]+=.006*v*(1-v)*2-.006*ab(a)**2*v; return q
ruj=lambda Q:np.broadcast_to([0,1.,.1],Q.shape); Gp=pelat(K,'kabuto_pet',Fp,ruj,0.,None,45,11,tepi=None); a=np.linspace(-1,1,60); p=Gp(a,0*a+1); K.pipa('kabuto_pet__emas',jarak_(p,.009)(p),.0021,ns=6); pita('kabuto_pet',lambda s,v:Sk(s,.030+.052*v,.0028),np.linspace(-WP,WP,41),.0055)
for t0 in(-W(66),-W(24),W(24),W(66)): p=Sk(np.array(t0),.030,.0032); paku(K,'kabuto_pet__emas',p[None],rh(p),.0044,.0034)
z0=Fp(np.array(0.),np.array(-.50))[2]; yb=lambda y:np.interp(y,[-.075,-.02,.02,.12],[z0+.016,z0+.006,z0,z0-.003]); y=np.linspace(-.022,.118,22); hz=np.stack([0*y,y,yb(y)],1); K.isi('kabuto_hidung__baja',[Sj.pita(hz,np.repeat([[1.,0,0]],22,0),.0030,.0110)])
dn=np.array([(0,.030),(.0055,.030),(.0060,.012),(.0125,.0075),(.0195,.0135),(.0285,.0080),(.0320,-.004),(.0275,-.0165),(.0195,-.0220),(.0190,-.0330),(.0125,-.0450),(.0045,-.0520),(0,-.0600)]); dn=np.vstack([dn,(dn*[-1,1])[::-1][1:-1]]); C=np.array([0,-.044,0]); ke=lambda q:np.stack([q[...,0],C[1]+q[...,1],yb(C[1]+q[...,1])+.0045-q[...,0]**2/.055+q[...,2]],-1)
# daun hidung: jaring halus supaya melengkung mengikuti wajah
yy=np.linspace(-.060,.030,31); lw=np.interp(yy,dn[:13][::-1,1],dn[:13][::-1,0]); vq=np.linspace(-1,1,9); Q=np.stack([lw[:,None]*vq,np.repeat(yy[:,None],9,1),0*lw[:,None]*vq],-1)
for z,s in((.0011,1),(-.0011,-1)): S=ke(Q+[0,0,z]); m=kisi(S); k=m[1][:,2].sum()*s>0; K.tambah('kabuto_hidung__baja',m[:3] if k else (m[0],-m[1],m[2][:,::-1]))
e=np.vstack([Q[:,0],Q[::-1,-1]]); K.pipa('kabuto_hidung__baja',ke(e),.0013,True,ns=5); K.pipa('kabuto_hidung__baja_gelap',ke(np.array([[0,v,.0014] for v in np.linspace(.024,-.050,9)])),.0010,ns=4)
pb=np.array([0,.047,yb(.047)]); n=np.array([0,.25,1.]); keping(K,'kabuto_hidung__besi',bulatkan(.022,.016,.003,4),-.002,.0030,lambda q:pb+np.asarray(q)@np.array([[1.,0,0],[0,1.,0],[0,0,1.]])+[0,0,.0010],.0006); K.pipa('kabuto_hidung__besi',np.array([pb+[0,0,.002],pb+[0,.001,.016]]),.0026,ns=7); [K.bola('kabuto_hidung__besi',pb+[s*.0062,.001,.0145],.0052,(1.2,1,.42),1) for s in(1,-1)]; [K.pipa('kabuto_hidung__besi',np.array([[s*.0095,.047,.112],[s*.0095,.047,yb(.047)+.001]]),.0024,ns=6) for s in(1,-1)]      # sekrup kupu-kupu dan penahan ke kubah
K.bola('kabuto_hidung__emas',[0,.120,yb(.120)],.0050,sub=1)
# ================= pelindung pipi: daun baja berlubang hati, menggantung pada tali kulit =================
def Fc(a,b):      # b=1 atas, a -1 depan .. 1 belakang (kiri pemakai)
    a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); y=-.046+.062*b; v=(1-b)/2; hw=np.interp(v,[0,.12,.40,.70,.88,1],[.030,.040,.043,.034,.021,.007]); zc=np.interp(v,[0,.5,1],[-.006,.004,.026]); z=zc-a*hw; zz=np.clip((z-CZ)/.125,-1,1); x=.0965*np.sqrt(np.clip(1-zz**2,.02,1))-.010*v-.010*v**2; return np.stack([x+.004,y,z],-1)
rc=lambda Q:Q*[1,0,0]+[0,0,0]; Kc=Kaku(); KP=K; K=Kc
G=pelat(Kc,'kabuto_pipi',Fc,rc,0.,None,21,29,tepi=None); A_,B_=garis_tepi(G,40); p=G(A_,B_); k=np.r_[True,np.linalg.norm(np.diff(p,axis=0),axis=1)>1e-4]; p=p[k]; Kc.pipa('kabuto_pipi__emas',jarak_(np.vstack([p,p[:1]]),.010)(np.vstack([p,p[:1]]))[:-1],.0020,True,ns=5); cen=np.array([0,-.046,.004]); q=p+(cen-p)*[0,1,1]*(.0055/np.linalg.norm((p-cen)[:,1:],axis=1,keepdims=True)); q[:,0]=p[:,0]+.0014; q=jarak_(q,.0105)(q); mutiara_(Kc,'kabuto_pipi__emas',q,[[1.,0,0]],.0021,.0017)
ke2=di_atas(lambda a,b:G(a,b),.0,.10,.0004,rc); keping(Kc,'kabuto_pipi__lubang',HTI*.0125*[1,1.05],0,.0006,ke2,.0001); e=np.c_[HTI*.0132*[1,1.05],np.full(12,.0008)]; e=np.vstack([e,e[:1]]); Kc.pipa('kabuto_pipi__baja',ke2(jarak_(e,.004)(e))[:-1],.0009,True,ns=4)
for z in(.014,-.022): p=np.array([[.0925+(.001 if j else 0),y,z] for j,y in enumerate((.034,.026,.018,.008))]); p[:,0]=[Sk(np.arctan2(1.,(z-CZ)/.10),(.0),-.0030)[0],Sk(np.arctan2(1.,(z-CZ)/.10),(.0),-.0030)[0],G(np.array(0.),np.array(.95))[0]-.0012,G(np.array(0.),np.array(.85))[0]-.0016]; Kc.isi('kabuto_pipi__kulit',[Sj.pita(p,np.repeat([[0,0,1.]],4,0),.0020,.0100)]); a0=(-.006-z)/.036; p=G(np.array(a0),np.array(.86)); paku(Kc,'kabuto_pipi__emas',(p+[.0006,0,0])[None],[[1.,0,0]],.0034,.0026)
K=KP
for n,m in Kc.hasil().items(): K.tambah(n,m[:3]); K.tambah(n,cermin([m])[0][:3])
# ================= pelindung tengkuk: lima bilah =================
WN=W(66)
for i in range(5):
    y1=.026-.0265*i; F=lambda a,b,i=i,y1=y1:(lambda a,b:(lambda t,v,k:np.stack([(Re(t)*np.sin(t))*(1+.05*k),y1-.034*v-.010*k*(1-ab(a)**2)*0-.006*(1-ab(a)**2),CZ+(Re(t)+.0040+.0011*i+.044*k**1.35*(1-.45*ab(a)**2))*np.cos(t)],-1))(pi_+WN*a,(1-b)/2,(i+(1-b)/2)/5.))(*np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)))
    G=pelat(K,'kabuto_tengkuk',F,rh,-.0012*(0),lambda a,b:.0028*np.exp(-ab(a)/.05),37,6,(.0,.0),tepi=.0011); a=np.array([-.90,-.48,.48,.90]); paku_garis(K,'kabuto_tengkuk',G,rh,a,0*a+.45,.0034,.0026)
    if i==4:
        s=np.linspace(-1,1,45); p=G(s,0*s-1); K.pipa('kabuto_tengkuk__emas',jarak_(p,.011)(p),.0022,ns=5); q=G(s,0*s-.62); q=q+u_(rh(q))*.0006; q=jarak_(q,.0105)(q); mutiara_(K,'kabuto_tengkuk__emas',q,rh(q),.0021,.0017)
# ================= lapisan dalam dan tali dagu =================
lathe('kabuto_dalam__lapis',lambda t,f:Sk(t,f*.94-.06,-.0060),np.linspace(-pi_,pi_,41),np.linspace(0,pi_/2-1e-3,8))
vk=np.asarray(MANEKIN['manekin'][0]); s=np.linspace(-1,1,41); pt=[]
for q in s: th=q*pi_*.5; pt.append([np.sin(th)*.0800,-.118+.058*ab(q)**1.5,.030-.006*(1-ab(q))])
pt=np.array(pt); K.isi('kabuto_tali__kulit',[Sj.pita(pt,np.repeat([[0,0,1.]],41,0),.0020,.0110)])
o=K.hasil(); simpan('kepala.npy',{n:(m if n.endswith('pola') else m[:3]) for n,m in o.items()}); jumlah(o); al=np.concatenate([m[0] for m in o.values()]); print('szyszak cm',((al.max(0)-al.min(0))*100).round(1)); vk=vk[(vk[:,1]>.0)&(ab(vk[:,0])<.12)]; f=np.arcsin(np.clip((vk[:,1]-Y0)/(YT-Y0),-1,1)); t=np.arctan2(vk[:,0],vk[:,2]-CZ); k=vk[:,1]>Y0; d=np.hypot(vk[:,0],vk[:,2]-CZ); print('ruang kepala mm min',((Re(t)*np.cos(f)**.92-d)[k].min()*1000).round(1))
