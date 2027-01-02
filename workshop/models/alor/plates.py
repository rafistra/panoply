# zirah kulit Alor: pelat punggung berdaun, dua pelat sisi, kerah berkauri, pelat dada bertaring, dan panah di sabuk -> pelat.npy
from toolkit import *
K=Kaku(); q=np.load(SINI+'luar.npz'); lo,h=q['lo'],float(q['h']); CZ=-.012; F=np.minimum(np.minimum(q['sb'],q['dT']),.2); luar=lambda Q:(Q-[0,0,CZ])*[1,0,1]; rng=np.random.default_rng(6); ur=lambda v:np.asarray(v,float); TB=.0060
f_=tabel_(F,lo,h,CZ,-.80,-.17,7,8); OF=.0090; T_=lambda a,y,o=0.:np.stack([(f_(a,y)+OF+o)*np.sin(a),0*a+y,CZ+(f_(a,y)+OF+o)*np.cos(a)],-1)
uvk=lambda a,b:np.stack([a/.55,b/.55],-1)
# ================= pelat punggung yang menjulang seperti daun =================
YB,YA=-.762,.135; yv=np.array([YB,-.215,-.185,-.160,-.140,-.110,-.070,-.030,.010,.050,.085,.105,.118,YA]); wv=np.array([.100,.100,.090,.062,.052,.056,.068,.074,.074,.064,.040,.018,.013,.011]); from scipy.interpolate import PchipInterpolator as PI; LW=PI(yv,wv)
ys=np.linspace(YB,-.20,60); zc=CZ-(f_(np.full(60,np.pi),ys)+OF); zc=-N.gaussian_filter1d(N.maximum_filter1d(-zc,9),5,mode='nearest'); ZA=min(zc[-14:].min(),-.150)-.004; print('punggung z',zc.round(3)[::12],'daun z',round(ZA,3))
def Sb(u,y,o=0.):
    u,y=np.broadcast_arrays(ur(u),ur(y)); s=u*LW(np.clip(y,YB,YA)); yc=np.clip(y,YB,-.20); r=f_(np.full(y.shape,np.pi),yc)+OF; A=T_(np.pi-s/r,yc,o); RL=.20; zz=ZA-.030*np.clip((y+.10)/.23,0,1)**1.5; B=np.stack([RL*np.sin(s/RL),y,zz+RL*(1-np.cos(s/RL))-o],-1); k=ss((y+.330)/.130)[...,None]; A[...,1]=y; return A*(1-k)+B*k
yy=np.r_[np.linspace(YB,-.24,28),np.linspace(-.225,YA,34)]; K.lembar('zirah__kulit',lambda u,y:Sb(u,y),np.linspace(-1,1,15),yy,0.,TB,lambda Q:0*Q+[0,0,-1.],uv=lambda u,y:uvk(ur(u)*.10+.2,-ur(y)))
# ================= dua pelat sisi, dijahit rotan ke pelat punggung =================
Ay=lambda y:np.pi-.100/(f_(np.full(np.shape(y),np.pi),y)+OF)-.010; A0=float(Ay(np.array(-.45))); A1=W(74); print('sudut sambungan',round(np.degrees(A0)))
def atas(a): return np.interp(a,[A1,A1+W(6),A1+W(8),W(98),W(122),W(138),np.pi],[-.330,-.330,-.385,-.392,-.378,-.348,-.335])      # tonjolan di sudut depan, cekung di ketiak, naik di belakang lengan
for sg in(1,-1):
    f=lambda u,v,sg=sg:(lambda a,y:T_(A1+(Ay(y)-A1)*ur(u),y)*[sg,1,1])(A1+(A0-A1)*ur(u),YB+.004*np.sin(ur(u)*6.3)+(atas(A1+(A0-A1)*ur(u))-YB)*ur(v)); us=np.unique(np.r_[np.linspace(0,1,27),(W(6)/(A0-A1)),(W(8)/(A0-A1))]); K.lembar('zirah__kulit',f,us,np.linspace(0,1,24),0.,TB,luar,uv=lambda u,v:uvk(ur(u)*.18+.35,-ur(v)*.40+.3))
    for y in np.arange(YB+.012,-.352,.0115):      # jahitan menyilang
        for d in(1,-1): t=np.linspace(-1,1,5); a=float(Ay(np.array(y)))+.005+t*d*.050; p=T_(a,y+t*.0062,TB+.0009+.0012*(1-t**2))*[sg,1,1]; K.pipa('zirah__jahitan',p,.00125,ns=5)
# ================= kerah kulit dan tali kauri =================
KK=Kulit(np.minimum(q['d'],.2),lo,h); P_=np.array([[.050,-.150,-.128],[.074,-.158,-.085],[.086,-.172,-.030],[.078,-.198,.030],[.052,-.232,.075],[0,-.256,.102]]); s=np.linspace(0,5,50); C=np.stack([PI(np.arange(6),P_[:,i])(s) for i in range(3)],1); C=np.vstack([C,(C*[-1,1,1])[-2::-1]])
for _ in range(40):
    d=KK.at(C); C[1:-1]-=(KK.n(C)*(d-.0100)[:,None]*.5)[1:-1]; C[1:-1]=(C[:-2]+2*C[1:-1]+C[2:])/4
C-=KK.n(C)*np.minimum(KK.at(C)-.0085,0)[:,None]; K.pipa('kerah__tali',C,.0046,ns=8); nC=KK.n(C); tC=u_(np.gradient(C,axis=0)); bC=u_(np.cross(tC,nC)); bC*=np.sign(-bC[:,1:2]); i0=np.linspace(0,1,len(C))
fk=lambda A,i:np.stack([np.interp(i,i0,A[:,j]) for j in range(3)],-1)
def Kr(i,v): i,v=np.broadcast_arrays(ur(i),ur(v)); p=fk(C,i)-fk(bC,i)*(.026*v*np.clip(np.sin(np.pi*i),0,1)**.5)[...,None]; return p+KK.n(p.reshape(-1,3)).reshape(p.shape)*np.clip(.0075-KK.at(p.reshape(-1,3)),0,.03).reshape(p.shape[:-1])[...,None]
K.lembar('kerah__jalur_merah',Kr,np.linspace(.12,.88,61),np.linspace(0,1,6),0.,.0026,lambda Q:KK.n(Q.reshape(-1,3)).reshape(Q.shape))
def kauri(nm,p,n,t,r): n=u_(n); t=u_(np.asarray(t)-n*(np.asarray(t)@n)); M=np.stack([np.cross(t,n),n,t],1); a=trimesh.creation.icosphere(subdivisions=1); v=np.array(a.vertices); sk=np.array([.72,.52,1.05]); K.tambah(nm,((v*sk*r)@M.T+p,u_(v/sk)@M.T,np.array(a.faces)))
L_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]
for l in np.arange(.02,L_[-1]-.018,.0128): i=np.interp(l,L_,i0); p,n,b=fk(C,i),u_(fk(nC,i)),u_(fk(bC,i)); kauri('kerah__kerang',p+b*.0085+n*.0030,n,b+.25*rng.normal()*fk(tC,i),.0098)
# dua keping kulit persegi di atas bahu, terikat di pangkal daun
Fh=KK
for sg in(1,-1):
    p=np.array([sg*.118,-.150,-.085])
    for _ in range(8): p=p-Fh.n(p[None])[0]*(Fh.at(p[None])[0]-.0165)
    n=u_(Fh.n(p[None])[0]+[0,.25,-.25]); t=u_(np.array([sg*1.,-.35,0])-n*(np.array([sg*1.,-.35,0])@n)); M=np.stack([t,np.cross(n,t),n],1); keping(K,'zirah__kulit_tepi',bulatkan(.118,.098,.016),0.,.0052,lambda c,p=p,M=M:p+np.asarray(c)@M.T); e=p-t*.050+n*.0060; b=np.array([sg*.046,-.142,ZA+.002]); m_=.5*(e+b)+[0,.012,0]; K.pipa('zirah__tali',np.array([e+t*.010,e,m_,b]),.0020,ns=6)
# ================= pelat dada panjang, jalur merah, taring babi, dan tiga kerang =================
YD,YE=-.262,-.800; yd=np.linspace(YE,YD,60); zd=CZ+f_(np.zeros(60),np.clip(yd,-.80,-.20)); zd=N.gaussian_filter1d(N.maximum_filter1d(zd,13),6,mode='nearest')+.0110; zd=np.maximum(zd,np.interp(yd,[YE,YD],[zd.max()-.004,zd[-1]])); zd=N.gaussian_filter1d(zd,4,mode='nearest')
def Sd(u,v,o=0.): u,v=np.broadcast_arrays(ur(u),ur(v)); y=YD+(YE-YD)*v; w=np.interp(v,[0,.10,.30,.75,.94,1],[.034,.054,.066,.056,.047,.030]); return np.stack([u*w,y+.018*v**6,np.interp(y,yd,zd)-.012*u**2+.070*np.clip((v-.60)/.40,0,1)**2.2+o],-1)
dp=lambda Q:0*Q+[0,0,1.]; K.lembar('dada__kulit_dada',Sd,np.linspace(-1,1,17),np.linspace(0,1,45),0.,TB,dp); K.lembar('dada__jalur_merah',lambda u,v:Sd(ur(u)*.22,v),np.linspace(-1,1,5),np.linspace(.01,.95,44),TB+.0002,.0016,dp)
K.pipa('kerah__tali',np.array([Sd(-.35,.02)+[0,0,.004],C[len(C)//2]+[-.018,-.004,.006],C[len(C)//2]+[0,.004,.008],C[len(C)//2]+[.018,-.004,.006],Sd(.35,.02)+[0,0,.004]]),.0032,ns=7)
for i in range(5):
    v=.085+.046*i
    for sg in(1,-1): e=np.linspace(0,1,15); a=e*W(150); R=.034+.002*i; x=.014+R*np.sin(a*.80)*1.35; y=-R*(1-np.cos(a))*.62+.010; p=Sd(0.,v)+np.stack([sg*x,y,.0112-.55*np.clip(x-.03,0,.1)**1.0*.35],1); K.pipa('dada__taring',p,np.interp(e,[0,.15,.6,1],[.0052,.0060,.0048,.0010]),ns=8)
    K.pipa('dada__tali',np.array([Sd(0.,v)+[-.017,.010,.0118],Sd(0.,v)+[0,.0105,.0150],Sd(0.,v)+[.017,.010,.0118]]),.0018,ns=5)
for x,v in((-.021,.945),(.021,.945),(0,.985)): p=Sd(0.,v)+[x,.004,TB+.0165]; kauri('dada__kerang',p,[0,-.3,1.],[x*8,1,.3],.0265)
# ================= panah gelagah, terselip di antara sabuk dan badan di sisi kanan =================
Fs=np.minimum(q['sb'],.2); n_=9
for i in range(n_):
    a=-W(33+4.6*i); r=float(f_(np.mod(a,2*np.pi),-.62)); P0=np.array([(r-.0015)*np.sin(a),-.640+.006*(i%3),CZ+(r-.0015)*np.cos(a)]); d=u_(np.array([-.11-.050*i,1.,.050-.016*abs(i-3)+.012*(i%2)])); P1=P0+d*.80
    P0=P0+[0,0,0]; M=.5*(P0+P1); K.pipa('panah__gelagah',np.linspace(P0,P0+d*.62,3),.0036,ns=7); K.pipa('panah__kayu_panah',np.array([P0+d*.612,P0+d*.66,P0+d*.76,P0+d*.80]),[.0030,.0040,.0030,.0005],ns=7); K.pipa('panah__tali',np.array([P0+d*(.600+.003*j)+np.zeros(3) for j in range(6)]),.0042,ns=7)
    for j in range(3): K.pipa('panah__kayu_panah',np.array([P0+d*(.690+.022*j),P0+d*(.682+.022*j)+u_(np.cross(d,[0,0,1.]))*.0075]),[.0024,.0004],ns=5)
o={n:(m if n.endswith('__kulit') else m[:3]) for n,m in K.hasil().items()}; simpan('pelat.npy',o); jumlah(o)
