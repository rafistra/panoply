# pelindung betis tiga bagian (Met 36.25.457) dan dizcek: rantai berpelat dari paha sampai bawah lutut (Royal Armouries XXVIA.194) -> kaki.npy
from toolkit import *
from scipy.interpolate import RegularGridInterpolator as RG
A=Kaku(); q=np.load(SINI+'luar_kaki.npz'); lo,h=q['lo'],float(q['h']); xg=lo[0]+h*np.arange(q['sp'].shape[0]); F=np.where(np.broadcast_to(xg[:,None,None]>.002,q['sp'].shape),q['sp'],.2).astype(F4)
HP,KN,AN=[np.array(J[k],float) for k in('upper-leg','knee','ankle')]; ys=np.arange(-1.580,-.770,.006); al=np.linspace(-np.pi,np.pi,121); Cx=N.gaussian_filter1d(np.interp(ys,[AN[1],KN[1],HP[1]],[AN[0],KN[0],HP[0]-.022]),4,mode='nearest'); Cz=np.interp(ys,[AN[1],KN[1],HP[1]],[AN[2],KN[2],HP[2]])
Dr=np.stack([np.sin(al),0*al,np.cos(al)],-1); R=np.array([radius(F,lo,h,np.broadcast_to([a,y,b],Dr.shape),Dr,.17) for a,y,b in zip(Cx,ys,Cz)])[:,:-1]; R3=np.concatenate([R]*3,1); R3=N.maximum_filter(R3,(3,3)); S3=N.gaussian_filter(R3,(2.5,2.5),mode='nearest'); S3+=np.minimum(np.maximum(R3-S3,0),.004); S3=N.gaussian_filter(S3,(1.5,1.5),mode='nearest'); n=R.shape[1]; fr=RG((ys,al),S3[:,n:2*n+1],bounds_error=False,fill_value=None)
cx=lambda y:np.interp(y,ys,Cx); cz=lambda y:np.interp(y,ys,Cz)
def S(t,y,o=0.): t,y=np.broadcast_arrays(np.asarray(t,float),np.asarray(y,float)); r=fr(np.stack([np.clip(y,ys[0],ys[-1]),np.mod(t+np.pi,2*np.pi)-np.pi],-1)).reshape(t.shape)+o; return np.stack([cx(y)+r*np.sin(t),y,cz(y)+r*np.cos(t)],-1)
jr=lambda y:float(np.interp(y,ys,S3[:,n:2*n+1].mean(1))); luar=lambda Q:np.stack([Q[...,0]-cx(Q[...,1]),0*Q[...,1],Q[...,2]-cz(Q[...,1])],-1); print('jari-jari betis, lutut, paha mm',[round(jr(y)*1000) for y in(-1.5,-1.3,-1.14,-.95,-.82)])
def tepi(nm,G,r,o,us=33,vs=25):
    a,b=np.linspace(-1,1,us)[:-1],np.linspace(0,1,vs)[:-1]; P_=np.concatenate([G(a,0*a),G(0*b+1,b),G(-a,0*a+1),G(0*b-1,1-b)]); A.pipa(nm,P_+u_(luar(P_))*o,r,True,ns=6)
# ================= pelindung betis =================
YA,YB=-1.178,-1.572; O1,T1=.0014,.0013
hw=lambda b:np.interp(b,[0,.12,.45,.80,.93,1.],[.046,.054,.050,.038,.040,.030])      # setengah lebar pelat tengah
def Gt(a,b): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); y=YA+(YB-YA)*b+.016*b**6*np.abs(a)**2-.010*(1-b)**6*np.abs(a)**2; r=np.interp(y,ys,S3[:,n+45:n+76].mean(1)); return S(a*hw(b)/r,y)
A.lembar('betis__pelat_kaki',Gt,np.linspace(-1,1,17),np.linspace(0,1,31),O1,T1,luar,uv=lambda a,b:np.stack([.5+.5*a,1-b],-1)); tepi('betis__pelat_polos',Gt,.0015,O1+T1*.6)
def Gs(sg):
    def G(a,b): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); y=-1.205-.270*b; r=np.interp(y,ys,S3[:,n+45:n+76].mean(1)); c=np.interp((YA-y)/(YA-YB),[0,1],[0,1]); return S(sg*(hw(c)+.026+.0145)/r+a*.0145*(1-.35*np.abs(2*b-1)**6)/r,y)
    return G
for sg in(1,-1):
    A.lembar('betis__pelat_polos',Gs(sg),np.linspace(-1,1,6),np.linspace(0,1,21),O1,T1,luar); tepi('betis__pelat_polos',Gs(sg),.0012,O1+T1*.6,9,21)
    def Gr(a,b,sg=sg): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); y=-1.212-.256*b; r=np.interp(y,ys,S3[:,n+45:n+76].mean(1)); c=(YA-y)/(YA-YB); s0,s1=hw(c)-.004,hw(c)+.031; return S(sg*(s0+(s1-s0)*(a*.5+.5))/r,y)
    A.lembar('betis__rantai',Gr,np.linspace(-1,1,6),np.linspace(0,1,21),.0002,.0013,luar)
for y0 in(-1.262,-1.418):      # tali bergesper di belakang betis
    r=float(np.interp(y0,ys,S3[:,n+45:n+76].mean(1))); t0=(float(hw((YA-y0)/(YA-YB)))+.048)/r; A.lembar('betis__tali_kulit',lambda t,v:S(t,y0+v*.0075,.0030*ss((t0+.05-np.abs(np.mod(t,2*np.pi)-np.pi-0.)*0-np.minimum(np.mod(t,2*np.pi),2*np.pi-np.mod(t,2*np.pi)))/.10)),np.linspace(t0-.12,2*np.pi-t0+.12,31),np.linspace(-1,1,3),.0012,.0022,luar)
    for t in(t0-.06,-t0+.06): p=S(np.array([t]),np.array([y0]),.0066); paku(A,'betis__tembaga',p,luar(p),.0028,.0014)
    tb=np.pi-.75; p=np.array([S(tb+a,y0+b,.0046) for a,b in((-.15,-.0108),(-.15,.0108),(.17,.0108),(.17,-.0108))]); p=np.concatenate([np.linspace(p[i],p[(i+1)%4],4)[:-1] for i in range(4)]); A.pipa('betis__besi',p,.0015,True,ns=6); A.pipa('betis__besi',np.array([S(tb+a,y0,o) for a,o in((-.15,.0046),(.02,.0052),(.19,.0054))]),.0012,ns=5)
# ================= dizcek: lembar rantai, ujung segitiga di depan betis =================
YT=-.815; YL=-1.139
off=lambda y:.0014+.0034*ss((-1.150-np.asarray(y))/.030)
tl=lambda y:np.interp(y,[-1.23,-1.139,-1.0,-.82],[1.75,1.85,2.15,2.22]); td=lambda y:np.interp(y,[-1.23,-1.139,-1.02,-.92,-.82],[1.75,1.80,1.90,1.45,.72])
def Mr(a,b):
    a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); bw=-1.222-.150*np.clip(1-np.abs(a)/.50,0,1)**1.0; y=YT+(bw-YT)*b; t=np.where(a>0,a*tl(y),a*td(y)); return S(t,y)+u_(luar(S(t,y)))*off(y)[...,None]
A.lembar('dizcek__rantai',Mr,np.linspace(-1,1,39),np.linspace(0,1,43),0.,.0036,luar); OP=.0014+.0036+.0004; NP=0
def keping_(t0,y0,y1,w,nm='dizcek__pelat_polos',naik=.0018):
    ya=y0+.0055; Sx=lambda a,b:(lambda a,b:S(t0+a*w/jr((y0+y1)/2)*(1-.10*np.abs(2*b-1)**8),ya+(y1-ya)*b))(*np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float))); A.lembar(nm,Sx,np.linspace(-1,1,5),np.linspace(0,1,4),lambda b:OP+naik*(1-b),.0013,luar)
PH=.62; TOP={0:-.826,1:-.830,2:-.838,3:-.850,-1:-.836,-2:-.880,-3:-.955}
for k in range(-3,4):
    e=np.linspace(TOP[k],-1.052,int(round((-1.052-TOP[k])/-.0245))+1)
    for i in range(len(e)-1): r=jr((e[i]+e[i+1])/2); keping_(k*PH,e[i],e[i+1],min(.0235,r*PH/2-.0055)*(1. if k else 1.12)); NP+=1
    if k in(0,3,-3): t,y=k*PH,e[0]-.010; p=S(np.array([t]),np.array([y]),OP+.0030); paku(A,'dizcek__tembaga',p,luar(p),.0045,.0024)
print('pelat paha per kaki',NP)
# cangkang lutut: tiga pelat cembung, pelat tengah menindih yang di atas dan di bawah
kub=lambda t,y:.0150*np.exp(-((y-YL-.004)/.042)**2)*np.clip(np.cos(t*.95),0,1)**1.3
def Lt(y0,y1,w,pj=0.): return lambda a,b:(lambda a,b:(lambda t,y:S(t,y,kub(t,y)))(a*w/.066*(1-.16*np.abs(2*b-1)**4-pj*b),y0+(y1-y0)*b+.0*a))(*np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)))
OK_=.0060
for G,o in((Lt(YL+.078,YL+.034,.055),OK_),(Lt(YL-.036,YL-.080,.052),OK_)): A.lembar('lutut__pelat_polos',G,np.linspace(-1,1,17),np.linspace(0,1,7),o,.0013,luar); tepi('lutut__pelat_polos',G,.0013,o+.0008,17,7)
G=Lt(YL+.050,YL-.050,.064); A.lembar('lutut__lutut',G,np.linspace(-1,1,21),np.linspace(0,1,17),OK_+.0017,.0015,luar,uv=lambda a,b:np.stack([.5+.5*a,1-b],-1)); tepi('lutut__emas',G,.0015,OK_+.0025,21,17)
p=G(np.array([0.]),np.array([.5])); paku(A,'lutut__emas',p+u_(luar(p))*(OK_+.0030),luar(p),.0085,.0036)
for a,b_ in((-.86,.5),(.86,.5),(-.55,.05),(.55,.05),(-.55,.95),(.55,.95)): p=G(np.array([a]),np.array([b_])); paku(A,'lutut__emas',p+u_(luar(p))*(OK_+.0030),luar(p),.0034,.0018)
for y0 in(-1.105,-1.185): A.lembar('dizcek__tali_kulit',lambda t,v:S(t,y0+v*.0075),np.linspace(1.62,2*np.pi-1.58,25),np.linspace(-1,1,3),lambda v:.0016+0*v,.0022,luar)
o={}
for nm,m in A.hasil().items(): m=m[:4] if nm.endswith(('__pelat_kaki','__lutut')) else m[:3]; o[nm]=sambung([m,cermin([m])[0]])
simpan('kaki.npy',o); jumlah(o)
