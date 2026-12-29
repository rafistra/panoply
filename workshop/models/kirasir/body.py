"""gorget, pelat punggung, pelat dada dengan bekas uji tembak, tali bahu, sabuk pinggang, culet"""
from toolkit import *
k=Kaku(); LG=lambda p:(p-[0,0,-.03])*[1,0,1]
# ---- gorget: pelat atas dada/punggung sebagai medan tinggi, lalu kerah tegak dua bilah ----
AZ=np.linspace(-np.pi,np.pi,73)[:-1]; rg=np.linspace(.050,.165,40); yy=np.arange(-.10,-.42,-.002); Hh=np.zeros((72,40)); cz=-.030
for i,a in enumerate(AZ):
    for j,r in enumerate(rg):
        f=hD(np.stack([0*yy+r*np.sin(a),yy,0*yy+cz+r*np.cos(a)],1)); w=np.where(f<=0)[0]; Hh[i,j]=yy[w[0]] if len(w) else -.42
_ok=np.abs(AZ)>R_(9); Hh=np.stack([np.interp(AZ,AZ[_ok],Hh[_ok,j]) for j in range(40)],1)
Hh=N.gaussian_filter(N.grey_closing(np.pad(Hh,((8,8),(0,0)),mode='wrap'),(5,3)),(1.6,1.2),mode='nearest')[8:-8]; sH=Rb(np.concatenate([AZ-2*np.pi,AZ,AZ+2*np.pi]),rg,np.concatenate([Hh]*3),s=0)
CV=lambda y:np.stack([0*np.asarray(y,float),np.asarray(y,float),0*np.asarray(y,float)+cz],-1); OV=lambda y:np.broadcast_to([0,0,1.],np.shape(y)+(3,)); QV=lambda y:np.broadcast_to([1.,0,0],np.shape(y)+(3,))
NK=Ukur(hD,CV,OV,QV,AZ,np.linspace(-.215,-.140,24),.16,.03,tutup=(9,5),hal=(3,2),keliling=True,jarak=.0045); rn=np.stack([np.interp(AZ,AZ[_ok],NK.R[_ok,j]) for j in range(24)],1)[:,14:].max(1); rn=np.clip(N.gaussian_filter1d(rn,2.5,mode='wrap'),.0715-.004*np.cos(AZ),.092); print('jari kerah',rn.min().round(3),rn.max().round(3)); rn=N.gaussian_filter1d(rn,2,mode='wrap'); 
def cembung(r):
    P_=np.stack([r*np.sin(AZ),r*np.cos(AZ)],1); h=P_[__import__('scipy.spatial',fromlist=['x']).ConvexHull(P_).vertices]; ed=np.roll(h,-1,0)-h; o=np.empty(len(AZ))
    for i,t in enumerate(AZ):
        d=np.array([np.sin(t),np.cos(t)]); det=d[0]*-ed[:,1]+d[1]*ed[:,0]; det=np.where(abs(det)<1e-12,1e-12,det); s_=(h[:,0]*-ed[:,1]+h[:,1]*ed[:,0])/det; w=(d[0]*h[:,1]-d[1]*h[:,0])/det; ok=(w>=-1e-6)&(w<=1+1e-6)&(s_>0); o[i]=s_[ok].max()
    return o
print('depan',rn[::6].round(3)); rn=N.gaussian_filter1d(np.maximum(cembung(rn),.074),3.,mode='wrap')+.001
rk=lambda a:np.interp((np.asarray(a)+np.pi)%(2*np.pi)-np.pi,np.r_[AZ,np.pi],np.r_[rn,rn[0]])
ytop=lambda a:-.157+.003*(1-np.cos(a))/2; ykb=lambda a:sH.ev((np.asarray(a)+np.pi)%(2*np.pi)-np.pi,rk(a)+.006)+.006
def Skr(a,b,m=0.):
    a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); y=ytop(a)+(ykb(a)-ytop(a))*b; r=rk(a)+.0035*b*b+.0035*sm((.12-b)/.12)+m; return np.stack([r*np.sin(a),y,cz+r*np.cos(a)],-1)
ux=np.linspace(-np.pi,np.pi,57)
for b0,b1,o in((0,.56,.0),(.44,1.04,.0022)):
    S=lambda a,b,b0=b0,b1=b1:Skr(a,b0+(b1-b0)*np.asarray(b)); pelat(k,'gorget__besi',S,ux,np.linspace(0,1,7),o,.0015,LG,'' if b0==0 else 'c',.0010); 
    for a in(-90,90,-35,35,150,-150): paku(k,'gorget__tepi',S,R_(a),.22 if b0 else .80,o+.0015,LG,.0026)
p=Skr(AZ,0*AZ)+u_(LG(Skr(AZ,0*AZ)))*.0008; pilin(k,'gorget__tepi',p,.0022,True,.0016)
ro=lambda a:.128+.010*np.cos(2*np.asarray(a))*-1+.004*np.cos(a)
def Spl(a,b): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); r=rk(a)+.0045+(ro(a)-rk(a)-.0045)*b; w=(a+np.pi)%(2*np.pi)-np.pi; return np.stack([r*np.sin(a),sH.ev(w,r)+.0048,cz+r*np.cos(a)],-1)
lup=lambda p:np.broadcast_to([0,1.,0],np.shape(p))+.5*LG(p)*5
pelat(k,'gorget__besi',Spl,ux,np.linspace(0,1,11),0.,.0016,lup,'d',.0014); paku(k,'gorget__tepi',Spl,R_(np.array([-150,-120,-60,-30,30,60,120,150])),[.14]*8,.0016,lup,.0028)
yh=np.linspace(0,1,6); q=Skr(R_(-92)+0*yh,yh*.97)+[-.0038,0,0]; k.pipa('gorget__tepi',q[1:-1],.0024,False,7)   # engsel di satu sisi
nl=Skr(np.array(R_(92.)),np.array(.5)); kepala(k,'gorget__tepi',nl+[.0042,0,0],np.array([1.,0,0]),.0050,.7,10)  # pasak berkepala di sisi lain
Bg=benda([m[:3] for m in k.hasil().values()],(-.17,-.36,-.21),(.17,-.10,.16),.0025); hG=lambda p:Bg(p)
simpan('gorget',k)
# ---- badan ----
k=Kaku(); at0=gabung(hC,hG)
C=lambda y:np.stack([0*np.asarray(y,float),np.asarray(y,float),0*np.asarray(y,float)-.02],-1); O,Q=OV,QV; luar=lambda p:(p-[0,0,-.02])*[1,0,1]
Y_=np.array([-.80,-.70,-.66,-.62,-.585,-.563,-.53,-.48,-.42,-.35,-.30,-.26,-.235,-.205])
FZ=pch(Y_,[.186,.186,.184,.181,.178,.177,.177,.177,.173,.158,.137,.112,.094,.075]); BZ=pch(Y_,[.172,.168,.160,.148,.134,.130,.131,.138,.146,.150,.150,.147,.138,.120]); AXs=pch(Y_,[.222,.206,.196,.181,.166,.160,.160,.170,.180,.178,.174,.170,.165,.155])
def dasar(a,y): s,c=np.abs(np.sin(a)),np.abs(np.cos(a)); z=np.where(np.cos(a)>=0,FZ(y),BZ(y)); n=2.15; return 1/((s/AXs(y))**n+(c/z)**n)**(1/n)
TH=np.linspace(-np.pi,np.pi,97)[:-1]; ys=np.linspace(-.74,-.20,72)
def atb(p): f=at0(p); return np.where(np.abs(p[...,0])>AXs(p[...,1])+.014,.2,f)
U0=Ukur(atb,C,O,Q,TH,ys,.26,.03,tutup=(9,5),hal=(3,2.5),keliling=True,jarak=.0055,dasar=dasar)
d=U0.r(TH[:,None],ys[None])-dasar(*np.meshgrid(TH,ys,indexing='ij')); print('lebih dari dasar mm',(d.max()*1000).round(1),np.degrees(TH[d.max(1).argmax()]).round(),ys[d.max(0).argmax()].round(2)); f=atb(U0(TH[:,None],ys[None],-.0012)); print('celah terkecil mm',(f.min()*1000).round(1))
def _xs(x,y,b): t=R_(np.linspace(0,88,177)); q=np.abs(U0((np.pi-t) if b else t,np.asarray(float(y))+0*t)[:,0]); return np.interp(x,q,t)
def sudut(tab,b):
    yl=np.linspace(-.47,-.205,34); A=g1(np.array([_xs(tab(y),y,b) for y in yl]),1.2); return lambda y:np.interp(y,yl,A)+(R_(92)-np.interp(y,yl,A))*sm((-.405-np.asarray(y))/.085)
af=sudut(pch([-.47,-.42,-.38,-.34,-.30,-.26,-.215],[.176,.160,.142,.128,.118,.112,.106]),0); ab=sudut(pch([-.47,-.42,-.38,-.34,-.30,-.26,-.21],[.172,.160,.148,.141,.136,.130,.118]),1)
leh=lambda t:-.246+.036*np.clip(np.abs(t)/R_(52),0,1.)**2.0; bwh=lambda t:-.574-.052*np.clip(1-np.abs(t)/R_(92),0,1)**1.7
td,yd_=R_(17.),-.405
def Sd(a,b):
    a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); y=-.246-.345*b; t=a*af(y)
    for _ in range(3): y=leh(t)+(bwh(t)-leh(t))*b; t=a*af(y)
    d=np.hypot((t-td)*.19,y-yd_); return U0(t,y,.0095*np.exp(-np.abs(t)/.085)*sm((b-.02)/.15)*sm((1.02-b)/.10)+.0110*sm((b-.955)/.045)-.0052*np.exp(-(d/.0085)**2)+.0009*np.exp(-((d-.0135)/.004)**2))
ud=np.concatenate([np.linspace(-1,-.12,17),np.linspace(-.12,.12,13)[1:-1],np.linspace(.12,1,17)]); g_=lambda x:np.interp(yd_,[-.60,-.235],[1,0])
ad=td/af(yd_); bd_=(leh(td)-yd_)/(leh(td)-bwh(td)); print('letak bekas peluru a,b',ad,bd_)
ud=rapat(ud,ad,.085,15); vd=rapat(np.concatenate([np.linspace(0,.94,24),np.linspace(.94,1,5)[1:]]),bd_,.045,13)
pelat(k,'dada__besi',Sd,ud,vd,.0024,.0026,luar,'',.0030)
def tepian(k_,S,U,V_,h,r,pil=True,nm='dada__tepi'):
    p=S(U,V_)+nrm(S,U,V_,luar)*h; (pilin(k_,nm,p,r) if pil else k_.pipa(nm,renggang(p),r,False,7))
u2=np.linspace(-1,1,90); b2=np.linspace(0,.975,70)
p=Sd(u2,0*u2)+nrm(Sd,u2,0*u2+.004,luar)*.0036; pilin(k,'dada__tepi',p,.0036,False,.0024,.0095)
for s in(-1,1): b_=b2[Sd(s+0*b2,b2)[:,1]>-.485]; p=Sd(s+0*b_,b_)+nrm(Sd,s*.997+0*b_,b_,luar)*.0036; pilin(k,'dada__tepi',p,.0034,False,.0024,.0095)
p=Sd(u2,1+0*u2)+nrm(Sd,u2,.995+0*u2,luar)*.0036; k.pipa('dada__tepi',renggang(p),.0017,False,6)
# punggung
Bb_=lambda t:np.pi-t; bwb=lambda t:-.574-.010*np.cos(t)
def Sb(a,b):
    a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); y=-.214-.365*b; t=a*ab(y); t=a*ab(-.214+(bwb(t)+.214)*b); y=-.214+(bwb(t)+.214)*b; return U0(Bb_(t),y,.0030*gau(t,.10)*sm(b*5)+.0100*sm((b-.955)/.045))
k2=Kaku(); vb=np.concatenate([np.linspace(0,.94,20),np.linspace(.94,1,5)[1:]]); pelat(k2,'punggung__besi',Sb,np.linspace(-1,1,41),vb,0.,.0020,luar,'',.0030)
p=Sb(u2,0*u2)+nrm(Sb,u2,0*u2+.004,luar)*.0012; pilin(k2,'punggung__tepi',p,.0032,False,.0024,.0095)
for s in(-1,1): b_=b2[Sb(s+0*b2,b2)[:,1]>-.485]; p=Sb(s+0*b_,b_)+nrm(Sb,s*.997+0*b_,b_,luar)*.0012; pilin(k2,'punggung__tepi',p,.0030,False,.0024,.0095)
p=Sb(u2,1+0*u2)+nrm(Sb,u2,.995+0*u2,luar)*.0012; k2.pipa('punggung__tepi',renggang(p),.0016,False,6)
# sabuk pinggang kulit dari pelat punggung, digesper di depan
t=np.linspace(-np.pi,np.pi,121)[:-1]; yb=-.548-.014*np.clip(np.cos(t),0,1)**2; dpn=sm((np.cos(t)+.12)/.24); h=.0030+.0042*dpn+.0085*np.exp(-np.abs(t)/.085)*0
q=U0(t,yb,0.0)+nrm(U0,t,yb,luar)*h[:,None]; q=q+u_(luar(q))*(.0095*np.exp(-np.abs(t)/.085))[:,None]*.95; n=u_(luar(q)); i0_=30; q2=np.concatenate([q[i0_:],q[:i0_+2]]); n2=np.concatenate([n[i0_:],n[:i0_+2]]); q2=q2+n2*np.where(np.arange(len(q2))<3,-.0005,0)[:,None]; tali(k,'dada__tali',q2,n2,.0165,.0030)
i=np.argmin(abs(t-R_(-13))); gesper(k,'dada__tepi',q[i]+n[i]*.0024,n[i],q[i+1]-q[i-1],.0160,.0125,.0018); [kepala(k,'dada__tepi',q[j]+n[j]*.0016,n[j],.0030) for j in(np.argmin(abs(t-R_(-19))),np.argmin(abs(t-R_(9))),np.argmin(abs(t-R_(14))))]
# tali bahu: kulit berlapis bilah baja, dari punggung ke kait di dada
Bst=benda([m[:3] for m in list(k.hasil().values())+list(k2.hasil().values())],(-.17,-.44,-.24),(.17,-.12,.22),.003); atS=gabung(hD,hG,Bst); yc0=np.array([-.300,-.020]); bb=np.linspace(-1,1,7); xsb=.106; wsb=.0140; P1=np.linspace(np.arctan2(-.300-yc0[0],.115),np.pi-np.arctan2(-.270-yc0[0],.125),64)
for s in(1,-1):
    X=s*(xsb+wsb*bb); R=np.zeros((64,7)); rr=np.arange(.24,.03,-.001)
    for i,ph in enumerate(P1):
        for j_,x in enumerate(X): f=atS(np.stack([rr*0+x,yc0[0]+rr*np.sin(ph),yc0[1]+rr*np.cos(ph)],1)); hh=np.where(f<.0006)[0]; R[i,j_]=rr[hh[0]] if len(hh) else .03
    R=N.grey_closing(np.pad(R,((6,6),(3,3)),mode='edge'),(9,3))[6:-6,3:-3]; Hs=N.gaussian_filter(R,(1.6,1.2),mode='nearest'); R=Hs+N.gaussian_filter(N.maximum_filter(np.maximum(R-Hs,0),3),1.2)+.0020; sp_=Rb(P1,bb,R,s=0,ky=3)
    def Sw(a,b,s=s,sp_=sp_): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); r=sp_.ev(a,b); return np.stack([s*(xsb+wsb*b),yc0[0]+r*np.sin(a),yc0[1]+r*np.cos(a)],-1)
    lw=lambda p:(p-[0,yc0[0],yc0[1]])*[0,1,1]; pelat(k,'dada__tali',Sw,P1,np.linspace(-1,1,5),0.,.0024,lw,'',.001)
    for i0 in range(12,60,6): S=lambda a,b,i0=i0:Sw(P1[i0]+(P1[i0+3]-P1[i0])*np.asarray(a)*1.55,np.asarray(b)*.86); pelat(k,'dada__besi',S,np.linspace(0,1,5),np.linspace(-1,1,5),.0026,.0011,lw,'',.001); [paku(k,'dada__tepi',S,[.5],[b_],.0037,lw,.0019) for b_ in(-.7,.7)]
    a=P1[2]; q=Sw(np.array(a),np.array(0.)); n=u_(lw(q)); T_=u_(Sw(np.array(a+.02),np.array(0.))-q); gesper(k,'dada__tepi',Sw(np.array(P1[7]),np.array(0.))+n*.0046,n,T_,.0165,.0105,.0017); kepala(k,'dada__tepi',q+n*.0024,n,.0046,.6,10)
# culet: empat bilah menggantung di bawah pelat punggung
cusp=lambda t:.010*np.exp(-np.abs(t)/.09)
for i,(y0,y1) in enumerate(((-.580,-.626),(-.614,-.658),(-.646,-.690),(-.678,-.727))):
    def Sg(a,b,y0=y0,y1=y1,i=i): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); t=a*R_(80-2*i); y=y0+cusp(t)*(i>0)*(1-b)+(y1-y0)*b; return U0(Bb_(t),y,.0070*(1-i/6)+.0030*(1-b)+.0015*gau(t,.06))
    pelat(k2,'punggung__besi',Sg,np.linspace(-1,1,29),np.linspace(0,1,5),0.,.0016,luar,'cab',.0011,'punggung__tepi'); [paku(k2,'punggung__tepi',Sg,[a],[.30],.0016,luar,.0026) for a in(-.95,-.5,.5,.95)]
    if i==3: p=Sg(u2,1+0*u2)+nrm(Sg,u2,.99+0*u2,luar)*.0010; pilin(k2,'punggung__tepi',p,.0024,False,.0018,.007)
simpan('badan',k); simpan('punggung',k2); np.savez(D+'tmp/badan_u.npz',U0=U0.R,TH=TH,ys=ys)
