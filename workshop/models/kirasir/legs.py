"""pelat paha panjang (tasset) sampai lutut dengan pelat lutut, dan taji bot. Kaki kiri; kanan dicerminkan"""
from toolkit import *
k=Kaku(); yy=np.array([-.54,-.66,-.80,-.85,-.95,-1.05,-1.139,-1.20,-1.30,-1.40]); cx,cz=pch(yy[::-1],np.array([.092,.096,.100,.104,.120,.133,.149,.166,.180,.185])[::-1]),pch(yy[::-1],np.array([-.022,-.024,-.026,-.024,-.020,-.021,-.030,-.046,-.054,-.049])[::-1])
C=lambda y:np.stack([cx(y),np.asarray(y,float),cz(y)],-1); O=lambda y:np.broadcast_to([0,0,1.],np.shape(y)+(3,)); Q=lambda y:np.broadcast_to([1.,0,0],np.shape(y)+(3,)); luar=lambda p:p-C(p[...,1])
TH=np.linspace(-np.pi,np.pi,73)[:-1]; yq=np.linspace(-1.27,-.575,88); Bp=benda([m[:3] for m in muat('punggung')[0].values()],(-.05,-.76,-.26),(.32,-.50,.10),.003)
at0=gabung(hH,hC); atq=lambda p:np.where((p[...,0]<.007)|((p[...,0]>.212)&(p[...,1]>-.86)),.2,np.minimum(at0(p),np.where(p[...,1]>-.75,Bp(p),.2)))
U=Ukur(atq,C,O,Q,TH,yq,.26,.03,tutup=(13,7),hal=(2.5,2.5),keliling=True,jarak=.0060); R=U.R.copy()
def cembung(r):
    P_=np.stack([r*np.sin(TH),r*np.cos(TH)],1); h=P_[__import__('scipy.spatial',fromlist=['x']).ConvexHull(P_).vertices]; ed=np.roll(h,-1,0)-h; o=np.empty(len(TH))
    for i,t in enumerate(TH):
        d=np.array([np.sin(t),np.cos(t)]); det=d[0]*-ed[:,1]+d[1]*ed[:,0]; det=np.where(abs(det)<1e-12,1e-12,det); s_=(h[:,0]*-ed[:,1]+h[:,1]*ed[:,0])/det; w=(d[0]*h[:,1]-d[1]*h[:,0])/det; ok=(w>=-1e-6)&(w<=1+1e-6)&(s_>0); o[i]=s_[ok].max()
    return o
R=np.stack([cembung(R[:,j]) for j in range(len(yq))],1); R=np.maximum(R,np.maximum.accumulate(R[:,::-1],1)[:,::-1]*(.985-.55*np.clip(-.95-yq,0,1))*0); R=N.gaussian_filter(R,(1.6,3.),mode=('wrap','nearest')); f=atq(C(yq)[None]+(np.sin(TH)[:,None,None]*[1.,0,0]+np.cos(TH)[:,None,None]*[0,0,1.])*R[...,None]); R=R+N.gaussian_filter(np.maximum(.0045-f,0)*(np.abs(f)<.03),(1.5,1.5),mode=('wrap','nearest'))*1.2
U.R=R; U.sp=Rb(np.concatenate([TH-2*np.pi,TH,TH+2*np.pi]),yq,np.concatenate([R]*3),s=0); print('r paha',R[:,::12].min(0).round(3),R[:,::12].max(0).round(3))
Ai=pch([-1.12,-.95,-.80,-.70,-.60],R_(np.array([-70,-68,-60,-50,-40]))); Ao=pch([-1.12,-.95,-.80,-.70,-.60],R_(np.array([104,107,108,106,96])))
def bilah(y0,y1,melengkung=.008,tamb=None,cus=.007):
    def S(a,b):
        a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); y=y0+(y1-y0)*b; g=Ai(y)+(Ao(y)-Ai(y))*(a+1)/2; y=y+cus*np.exp(-np.abs(g-R_(12))/.16)*(1-b)-melengkung*(1-np.cos(np.clip(g-R_(12),-1.5,1.5)))*.6; e=.0046*gau(g-R_(12),.10); return U(g,y,e+.0036*(1-b)+(0 if tamb is None else tamb(g,b)))
    return S
ua=np.concatenate([np.linspace(-1,-.45,7),np.linspace(-.45,.05,11)[1:],np.linspace(.05,1,14)[1:]]); u2=np.linspace(-1,1,80)
ye=np.linspace(-.600,-1.052,15); SS=[]
for i in range(14):
    y0,y1=ye[i]+(.006 if i else 0),ye[i+1]-.0045; S=bilah(y0,y1); SS.append(S); pelat(k,'paha__besi',S,ua,np.linspace(0,1,4),0.,.0017,luar,'ab',.0012,'paha__tepi')
    p=S(u2,0*u2)+nrm(S,u2,0*u2+.02,luar)*.0012; k.pipa('paha__tepi',renggang(p,.004),.0011,False,5)
    paku(k,'paha__tepi',S,[-.93,.93],[.45,.45],.0017,luar,.0027)
    if i in(4,9): paku(k,'paha__tepi',S,[-.45,.45],[.45,.45],.0017,luar,.0024)
# kait dan pasak putar di bilah kesepuluh: bagian bawah bisa dilepas
for a in(-.62,.72):
    q=SS[9](np.array(a),np.array(.5)); n=nrm(SS[9],np.array([a]),np.array([.5]),luar)[0]; kepala(k,'paha__tepi',q+n*.0017,n,.0042,.7,10); s_=u_(np.cross([0,1.,0],n)); k.pipa('paha__tepi',np.stack([q+n*.0052+s_*x+[0,y_,0] for x,y_ in((-.007,.001),(0,0),(.007,-.001))]),.0016,False,6)
# lutut: bilah atas, kop bulat dengan sayap luar, bilah bawah lancip
S=bilah(-1.050,-1.088,.004); pelat(k,'paha__besi',S,ua,np.linspace(0,1,5),0.,.0017,luar,'cab',.0012,'paha__tepi'); paku(k,'paha__tepi',S,[-.93,.93],[.5,.5],.0017,luar,.0028)
yk=-1.133; tw=R_([-74,-50,0,45,75,100,122]); hu=pch(tw,[.020,.036,.056,.044,.040,.040,.014]); hd=pch(tw,[.020,.034,.050,.040,.038,.036,.012])
def Sp(a,b):
    a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); y=yk+np.where(b>0,hu(a),hd(a))*b; w=sm((a-R_(55))/R_(55)); return U(a,y,.0055+.0230*np.sqrt(np.clip(1-b*b*.94,0,1))*gau(a-.10,.62)+.0060*gau(a-.12,.09)*(1-b*b*.5)+w*(.0125+.004*b*b))
pelat(k,'paha__besi',Sp,R_(np.concatenate([np.linspace(-74,40,21),np.linspace(40,122,14)[1:]])),np.sin(np.linspace(-1,1,15)*np.pi/2),0.,.0019,luar,'semua',.0017,'paha__tepi'); paku(k,'paha__tepi',Sp,R_([-66,78]),[0,0],.0019,luar,.0036)
def Sl(a,b): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); g=R_(12)+a*R_(74)*(1-.10*b); y=-1.160-(.036+.052*np.exp(-np.abs(g-R_(12))/.42))*b; return U(g,y,.0032+.0048*gau(g-R_(12),.10)+.004*b*b)
pelat(k,'paha__besi',Sl,ua,np.linspace(0,1,8),0.,.0016,luar,'dab',.0014,'paha__tepi'); paku(k,'paha__tepi',Sl,np.linspace(-.85,.85,7),[.80]*7,.0016,luar,.0024)
# tali di belakang lutut
aa=np.linspace(R_(112),R_(360-68),34); y=-1.118; HT=Ukur(hH,C,O,Q,TH,np.linspace(y-.03,y+.03,7),.14,.02,tutup=(3,1),hal=(1.5,.8),keliling=True,jarak=.0028); r_=HT.r(aa,y+0*aa); w=np.minimum(sm(np.arange(34)/6),sm(np.arange(34)[::-1]/6)); ra=U.r(aa,y+0*aa)+np.where(aa<np.pi,.0205,.0135); r2=np.maximum(g1(r_*w+ra*(1-w),1.0),r_); q=C(y+0*aa)+np.stack([np.sin(aa),0*aa,np.cos(aa)],1)*r2[:,None]; nn=u_(luar(q)); tali(k,'paha__tali',q,nn,.0110,.0026); [kepala(k,'paha__tepi',q[e]+nn[e]*.0014,nn[e],.0032) for e in(1,-2)]; e=24; gesper(k,'paha__tepi',q[e]+nn[e]*.0022,nn[e],q[e+1]-q[e-1],.0135,.0090)
# dua tali gantung dari sayap pelat dada ke bilah teratas
Bd=benda([m[:3] for n,m in muat('badan')[0].items()],(-.02,-.70,-.02),(.24,-.50,.24),.003); at1=gabung(Bd,benda([m[:3] for m in k.hasil().values()],(-.02,-.75,-.10),(.30,-.55,.26),.003),hC)
for a in(-.42,.36):   # tali tertanam di bawah sayap pelat dada
    p0=SS[1](np.array(a),np.array(.5)); n=u_(luar(p0)); yy_=np.linspace(p0[1]-.014,p0[1]+.075,60); f=lambda o:Bd(p0+n*o+np.stack([0*yy_,yy_-p0[1],0*yy_],1)); y1=[y_ for y_,d in zip(yy_,f(.004)) if d<=.001 and y_>p0[1]]; y1=(y1[0] if y1 else p0[1]+.05)+.002
    y=np.linspace(p0[1]-.014,y1,26); at2=benda([m[:3] for n_,m in k.hasil().items() if 'besi' in n_],(-.02,-.75,-.10),(.30,-.55,.26),.003) if a<0 else at2; P_=[]
    for y_ in y: r=np.arange(.05,-.05,-.0006); f_=at2(np.stack([p0+n*x+[0,y_-p0[1],0] for x in r])); i=np.where(f_<=.0020)[0]; P_.append(r[i[0]] if len(i) else np.nan)
    d=np.array(P_); d=np.where(np.isnan(d),np.nanmax(d),d); d=np.maximum(g1(d,1.5),d); q=p0+n*d[:,None]+np.stack([0*y,y-p0[1],0*y],1); t_=np.gradient(q,axis=0); nn=u_(n-u_(t_)*(u_(t_)@n)[:,None]); tali(k,'paha__tali',q,nn,.0145,.0030); gesper(k,'paha__tepi',q[13]+nn[13]*.0022,nn[13],t_[13],.0155,.0100,.0016); kepala(k,'paha__tepi',q[2]+nn[2]*.0015,nn[2],.0036); kepala(k,'paha__tepi',q[5]+nn[5]*.0015,nn[5],.0022)
simpan('kaki',k)
# ---- taji beroda dan kulitnya ----
k=Kaku(); ytj=-1.548; Hs=hS; xa=.2015; hv=lambda a:np.stack([0*a+xa,0*a+ytj,0*a-.040],-1)
def ray(d,c,at=Hs,r1=.16,j=.0022):
    r=np.arange(r1,.0,-.0008); f=at(c+r[:,None]*d); return c+d*(r[np.where(f<=0)[0][0]]+j)
aa=np.linspace(R_(72),R_(288),40); q=np.array([ray(np.array([np.sin(a),0,np.cos(a)]),np.array([xa,ytj+.004*np.cos(a),-.040])) for a in aa]); q=g1(q,1.5,0); q=q+u_((q-[xa,ytj,-.04])*[1,0,1])*.0006; k.pipa('taji__tepi',q,.0030,False,8); [k.bola('taji__tepi',q[i],.0052) for i in(0,-1)]
tm=q[20]; ln=np.stack([tm+[0,.0,.0],tm+[0,.004,-.014],tm+[0,.002,-.030],tm+[0,-.006,-.046]]); k.pipa('taji__tepi',Cs(np.arange(4),ln)(np.linspace(0,3,14)),np.linspace(.0040,.0028,14),False,8); rc=ln[-1]+[0,-.004,-.007]
for s in(-1,1): k.pipa('taji__tepi',np.stack([ln[-1]+[s*.0034,.003,.004],rc+[s*.0036,0,0]]),.0019,False,6)
k.pipa('taji__tepi',np.stack([rc-[.006,0,0],rc+[.006,0,0]]),.0016,False,6)
for i in range(8): t=i*np.pi/4; d=np.array([0,np.cos(t),np.sin(t)]); k.pipa('taji__tepi',np.stack([rc+d*.001,rc+d*.008,rc+d*.0175]),[.0022,.0020,.0003],False,5)
def lingkar(Pt,l,n=36): p=rebah(Hs,Pt,.0024,n); nn=grad(Hs,p); tali(k,'taji__tali',p,nn,l,.0026); return p,nn
A,B=q[0],q[-1]; zt=.052; atas=ray(np.array([0,1.,.25])/np.hypot(1,.25),np.array([xa,-1.60,.030]),r1=.14); lingkar([A,A*.5+atas*.5+[.012,.004,0],atas,B*.5+atas*.5+[-.012,.004,0],B],.0110)
bw=[A,A+[0,-.045,.022],A+[-.004,-.087,.030]]; lingkar([A,A+[.003,-.035,.018],[A[0]-.004,yF+.004,A[2]+.034]],.0100,14); lingkar([B,B+[-.003,-.035,.018],[B[0]+.004,yF+.004,B[2]+.034]],.0100,14)
# kulit lebar di punggung kaki
def Sk(a,b): a,b=np.asarray(a,float),np.asarray(b,float); a,b=np.broadcast_arrays(a,b); w=.034*(1-.35*a*a); c=atas+[0,-.012,.020]; d=u_(np.array([0,-.62,.78])); P_=c+np.stack([a*.040,0*a,0*a],-1)+d*(b*w)[...,None]; sh=P_.shape; P2=P_.reshape(-1,3).copy(); 
_g=np.linspace(-1,1,13); Pk=np.zeros((13,9,3)); up=u_(np.array([0,.80,.60]))
for i,a in enumerate(_g):
    for j,b in enumerate(np.linspace(-1,1,9)):
        w=.030*(1-.45*a*a); c=atas+[a*.040,-.006,.010]+u_(np.array([0,-.60,.80]))*b*w; d=u_(up+np.array([a*.9,0,0])); r=np.arange(.05,-.07,-.0008); f=Hs(c+r[:,None]*d); m=np.where(f<=0)[0]; Pk[i,j]=c+d*(r[m[0]]+.0052)
Pk=N.gaussian_filter(Pk,(1.,1.,0),mode='nearest'); m=kisi(Pk); sg=np.sign((m[1]@up).sum()); k.tambah('taji__tali',m if sg>0 else (m[0],-m[1],m[2][:,::-1])); rim=np.concatenate([Pk[:,0],Pk[-1,1:],Pk[::-1,-1][1:],Pk[0,::-1][1:-1]]); k.pipa('taji__tali',rata(rim,.005,True),.0014,True,5); cc=Pk[6,4]; kepala(k,'taji__tepi',cc,up,.0050,.6,10)
simpan('taji',k)
