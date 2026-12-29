"""badan zirah: punggung, dada, plackart, fauld, culet, tasset, sandaran tombak"""
from toolkit import *
k=Kaku(); Bk=muat('kaki')[0]; at0=gabung(hD,hR,hK)
C=lambda y:np.stack([0*np.asarray(y,float),np.asarray(y,float),0*np.asarray(y,float)-.02],-1); O=lambda y:np.broadcast_to([0,0,1.],np.shape(y)+(3,)); Q=lambda y:np.broadcast_to([1.,0,0],np.shape(y)+(3,)); luar=lambda p:(p-[0,0,-.02])*[1,0,1]
Y_=np.array([-.80,-.75,-.70,-.65,-.60,-.563,-.53,-.48,-.42,-.35,-.28,-.235,-.205])
FZ=pch(Y_,[.170,.164,.154,.140,.123,.115,.127,.150,.158,.146,.112,.082,.066]); BZ=pch(Y_,[.165,.166,.162,.147,.129,.121,.124,.134,.143,.147,.142,.128,.112]); AXs=pch(Y_,[.208,.205,.196,.180,.160,.149,.152,.165,.177,.175,.168,.160,.150])
def dasar(a,y): s,c=np.abs(np.sin(a)),np.abs(np.cos(a)); z=np.where(np.cos(a)>=0,FZ(y),BZ(y)); n=2.25; return 1/((s/AXs(y))**n+(c/z)**n)**(1/n)
TH=np.linspace(-np.pi,np.pi,97)[:-1]; ys=np.linspace(-.83,-.20,84)
def atb(p): f=at0(p); return np.where(np.abs(p[...,0])>AXs(p[...,1])+.012,.2,f)     # lengan dan bahu tidak ikut diukur
U0=Ukur(atb,C,O,Q,TH,ys,.26,.03,tutup=(9,5),hal=(3,2.5),keliling=True,jarak=.0060,dasar=dasar)
d=U0.r(TH[:,None],ys[None])-dasar(*np.meshgrid(TH,ys,indexing='ij')); print('lebih dari bentuk dasar mm: maks',(d.max()*1000).round(1),'di',np.degrees(TH[d.max(1).argmax()]).round(),ys[d.max(0).argmax()].round(2)); f=atb(U0(TH[:,None],ys[None],-.0015)); print('celah terkecil ke kain mm',(f.min()*1000).round(1))
xsud=lambda x,y,b=False:_xs(x,y,b)
def _xs(x,y,b):   # sudut pada x tertentu
    t=R_(np.linspace(0,88,177)); q=np.abs(U0((np.pi-t) if b else t,np.asarray(float(y))+0*t)[:,0]); return np.interp(x,q,t)
YL=np.linspace(-.42,-.205,20)
# ---- pelat dada atas ----
arx=pch([-.47,-.42,-.38,-.34,-.30,-.26,-.222],[.176,.166,.146,.130,.118,.112,.108]); AF=[_xs(arx(y),y,0) for y in np.linspace(-.47,-.215,30)]; af=lambda y:np.interp(y,np.linspace(-.47,-.215,30),g1(np.array(AF),1.2))
neck=lambda a:-.230+.030*np.clip(np.abs(a)/R_(50),0,1.)**2.2
def Sd(a,b):   # a -1..1, b 0 (leher) .. 1 (bawah)
    a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); y=-.226-.214*b; t=a*af(y); y=np.where(True,neck(t)+(-.440-neck(t))*b,y); t=a*af(y); return U0(t,y,.0018*gau(t,.08)*sm(b*4)+.0045*sm((.07-b)/.07)*0)
ud=np.sin(np.linspace(-1,1,37)*np.pi/2)*.5+np.linspace(-1,1,37)*.5
pelat(k,'dada__baja',Sd,ud,np.linspace(0,1,18),0.,.0021,luar,'c',.0042); pelat(Kaku(),'x',Sd,ud,np.linspace(0,1,4),0.,.002,luar)
yp=lambda t:-.405+.030*np.cos(np.clip(t,-1.5,1.5))**2+.078*np.exp(-(np.abs(t)/.21)**1.15)*np.clip(1.6-np.abs(t),0,1)
for s in(-1,1): b=np.linspace(0,.95,60); p=Sd(s+0*b,b); b=b[p[:,1]>yp(np.arctan2(p[:,0],p[:,2]+.02))-.003]; p=Sd(s+0*b,b)+nrm(Sd,s*.999+0*b,b,luar)*.0012; q=renggang(p); k.pipa('dada__baja',q,np.where(np.arange(len(q))>=len(q)-3,.0022,.0036),False,7)
# ---- plackart: perut, naik lancip ke tengah ----
yb=lambda t:-.571+.004*np.cos(t)
def Spk(a,b): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); t=a*R_(91); y=yp(t)+(yb(t)-yp(t))*b; return U0(t,y,.0022*gau(t,.07)+.0035*sm((b-.93)/.07))
up=np.concatenate([np.linspace(-1,-.12,14),np.linspace(-.12,.12,9)[1:-1],np.linspace(.12,1,14)]); vp=np.concatenate([np.linspace(0,.9,16),np.linspace(.9,1,5)[1:]])
upk=np.concatenate([np.linspace(-1,-.34,9),np.linspace(-.34,.34,25)[1:-1],np.linspace(.34,1,9)]); pelat(k,'dada__baja',Spk,upk,vp,.0026,.0021,luar,'cd',.0017)
# ---- punggung: tiga bilah, puncaknya sampai tengkuk ----
bx=pch([-.47,-.42,-.38,-.34,-.30,-.26,-.21],[.170,.162,.150,.142,.136,.128,.116]); AB=[_xs(bx(y),y,1) for y in np.linspace(-.47,-.205,30)]; ab=lambda y:np.interp(y,np.linspace(-.47,-.205,30),g1(np.array(AB),1.2)); BU=lambda t:np.pi-t
def Sb1(a,b): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); y=-.208-.212*b; t=a*ab(y); y=-.208+.0*t+(-.208*0-.212-.030*gau(t,.30))*b; t=a*ab(y); return U0(BU(t),y,.0015*gau(t,.07))
pelat(k,'dada__baja',Sb1,ud,np.linspace(0,1,16),.0052,.0019,luar,'c',.0036); b=np.linspace(0,1,26)
for s in(-1,1): p=Sb1(s+0*b,b)+nrm(Sb1,s*.999+0*b,b,luar)*.0062; k.pipa('dada__baja',renggang(p),.0032,False,7)
p=Sb1(ud,1+0*ud)+nrm(Sb1,ud,1+0*ud,luar)*.0062; k.pipa('dada__baja',renggang(p),.0015,False,6)
for y0,y1,c0,o in((-.392,-.500,.020,.0026),(-.478,-.571,.012,0.)):
    def Sb2(a,b,y0=y0,y1=y1,c0=c0): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); t=a*np.minimum(R_(91),1.6); y=y0+(y1-y0-c0*gau(t,.30))*b; return U0(BU(t),y,.0015*gau(t,.07)+(.0035*sm((b-.88)/.12) if y1<-.55 else 0))
    pelat(k,'dada__baja',Sb2,np.linspace(-1,1,33),np.linspace(0,1,10),o,.0019,luar,'d',.0016)
    for s in(-1,1): paku(k,'dada__kuningan',Sb2,[s*.93,s*.60],[.12,.12],o+.0019,luar,.0030)
for s in(-1,1): paku(k,'dada__kuningan',Sb1,[s*.88,s*.45],[.90,.90],.0071,luar,.0032)
# ---- tali samping dada-punggung dan tali bergesper di tengah ----
luar3=lambda q:luar(q)
for s in(-1,1):
    for y in(-.455,-.525):
        t=R_(np.linspace(72,112,18)); q=U0(s*t,y+0*t); n=nrm(U0,s*t,y+0*t,luar); h=.0070; tali(k,'dada__tali',q+n*h,n,.0095,.0026)
        if s<0: gesper(k,'dada__kuningan',q[6]+n[6]*(h+.0018),n[6],q[8]-q[4],.0125,.0088)
        for i in(1,16): kepala(k,'dada__kuningan',q[i]+n[i]*(h+.0012),n[i],.0034)
yy=np.linspace(-.248,-.352,22); q=U0(0*yy,yy); n=nrm(U0,0*yy+1e-4,yy,luar); h=np.interp(yy,[-.352,-.312,-.300,-.280,-.248],[.0092,.0098,.0092,.0056,.0046]); q=q+n*h[:,None]; tali(k,'dada__tali',q,n,.0120,.0028); kepala(k,'dada__kuningan',q[-2]+n[-2]*.0014,n[-2],.0044); kepala(k,'dada__kuningan',q[-4]+n[-4]*.0014,n[-4],.0030); kepala(k,'dada__kuningan',q[1]+n[1]*.0014,n[1],.0030)
i=6; gesper(k,'dada__kuningan',q[i]+n[i]*.0022,n[i],[0,1.,0],.0160,.0100,.0017); k.pipa('dada__kuningan',q[i-3]+n[i-3]*.0022+np.array([[-.0130,0,-.001],[0,0,.0006],[.0130,0,-.001]]),.0015)
# ---- fauld depan dan culet belakang ----
yt=np.array([-.560,-.606,-.652,-.698,-.744]); yd=np.array([-.614,-.660,-.706,-.752,-.800]); cusp=lambda t:.013*np.exp(-np.abs(t)/.075)+.006*gau(t,.5)
FL=[]
for i in range(5):
    def Sf(a,b,i=i): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); t=a*R_(92); y=yt[i]+cusp(t)*(i>0)*(1-b)+(yd[i]-yt[i])*b; return U0(t,y,.0018*gau(t,.06)*(i>0))
    FL.append(Sf); o=.0022*i-.0004+(0 if i else -.0006); pelat(k,'dada__baja',Sf,up if i else ud,np.linspace(0,1,5),o,.0017,luar,('c' if i else '')+('d' if i==4 else ''),.0015 if i<4 else .0015)
    for s in(-1,1): paku(k,'dada__kuningan',Sf,[s*.955,s*.40],[.30,.30],o+.0017,luar,.0028)
CUL=[]
for i,(y0,y1) in enumerate(((-.560,-.622),(-.608,-.676),(-.660,-.738))):
    def Sg(a,b,y0=y0,y1=y1,i=i): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); t=a*R_(92); y=y0+cusp(t)*(i>0)*(1-b)+(y1-y0)*b; return U0(BU(t),y,.0018*gau(t,.06)*(i>0))
    CUL.append(Sg); o=.0022*i-.0010+.0010*(i>0)+.0006; pelat(k,'dada__baja',Sg,up,np.linspace(0,1,6),o,.0017,luar,('c' if i else '')+('d' if i==2 else ''),.0015)
    for s in(-1,1): paku(k,'dada__kuningan',Sg,[s*.955,s*.40],[.30,.30],o+.0017,luar,.0028)
for s in(-1,1):   # engsel kiri dan tali kanan fauld: satu di tiap bilah, tidak melintasi tepi bilah
    for y,h in((-.584,.0050),(-.632,.0070),(-.677,.0092)):
        t=R_(np.linspace(80,103,12)); q=U0(s*t,y+0*t); n=nrm(U0,s*t,y+0*t,luar)
        if s>0:
            for w in(slice(0,6),slice(6,12)): tali(k,'dada__baja',q[w]+n[w]*(h-.0006),n[w],.0085,.0014)
            c=(q[5]+q[6])/2+n[5]*(h+.0006); k.pipa('dada__baja',c+np.array([[0,-.0100,0],[0,0,0],[0,.0100,0]]),.0030,False,8); [k.bola('dada__baja',c+[0,z_,0],.0030,sub=1) for z_ in(-.0100,.0100)]
        else: tali(k,'dada__tali',q+n*h,n,.0080,.0026); gesper(k,'dada__kuningan',q[4]+n[4]*(h+.002),n[4],q[5]-q[3],.0105,.0080)
        for i in(1,10): kepala(k,'dada__kuningan',q[i]+n[i]*(h+.0008),n[i],.0028)
# ---- tasset: ring luar di atas paha dan rok rantai ----
cs=[tuple(m) for n,m in Bk.items() if n.startswith('cuisse__baja')]; cs=[(m[0],m[1],m[2]) for m in cs]; cs+=[(m[0]*[-1,1,1],m[1]*[-1,1,1],m[2][:,::-1]) for m in cs]; Bc=benda(cs,(-.34,-1.30,-.24),(.34,-.74,.24))
yq=np.linspace(-1.10,-.76,48); atq=gabung(hR,hH,Bc); lim=lambda p:np.where(np.abs(p[...,0])>.235,.2,atq(p)); U1=Ukur(lim,C,O,Q,TH,yq,.30,.04,tutup=(17,5),hal=(3,3),keliling=True,jarak=.0055)
rl=U0.r(TH,-.797+0*TH); R1=U1.R.copy()
def cembung(r):   # jadikan irisan mendatar cembung, seperti pelat yang membentang di depan dua paha
    P_=np.stack([r*np.sin(TH),r*np.cos(TH)],1); from_=__import__('scipy.spatial',fromlist=['x']).ConvexHull(P_).vertices; h=P_[from_]; ed=np.roll(h,-1,0)-h; o=np.empty(len(TH))
    for i,t in enumerate(TH):
        d=np.array([np.sin(t),np.cos(t)]); det=d[0]*-ed[:,1]+d[1]*ed[:,0]; det=np.where(abs(det)<1e-12,1e-12,det); s_=(h[:,0]*-ed[:,1]+h[:,1]*ed[:,0])/det; u__=(d[0]*h[:,1]-d[1]*h[:,0])/det; ok=(u__>=-1e-6)&(u__<=1+1e-6)&(s_>0); o[i]=s_[ok].max()
    return o
R1=np.stack([cembung(R1[:,j]) for j in range(len(yq))],1); w=sm((yq+.90)/.08); R1=np.maximum(R1,(rl[:,None]-.0015)*w+R1*(1-w)); r80=R1[:,-1:]; R1=np.maximum(R1,np.maximum.accumulate(R1[:,::-1],1)[:,::-1]*(1-.35*np.clip(-.80-yq,0,1))); R1=N.gaussian_filter(R1,(1.5,2.),mode=('wrap','nearest')); U1.R=R1; U1.sp=Rb(np.concatenate([TH-2*np.pi,TH,TH+2*np.pi]),yq,np.concatenate([R1]*3),s=0)
def tasset(tc,lebar,y0,y1,nm,ujung=.55,tl=(-.52,.52),punggungan=.007,n=19,at_=None):
    def Sx(a,b):
        a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); w=(1+.06*sm(b*2.5))*np.where(b>ujung,np.sqrt(np.clip(1-(np.clip((b-ujung)/(1-ujung),0,1)*.985)**2.2,0,1)),1.); t=tc+a*lebar*w; y=y0+(y1-y0)*b-.004*(1-a*a)*(1-b); return U1(t,y,punggungan*gau(a*w,.16)*sm(b/.15)*sm((1.05-b)/.25)+.0025*(a*w)**2*0+.004*sm((b-.8)/.2))
    v_=np.concatenate([np.linspace(0,ujung,10),ujung+(1-ujung)*np.sin(np.linspace(0,1,12)[1:]*np.pi/2)]); pelat(k,nm+'__baja',Sx,np.linspace(-1,1,n),v_,0.,.0019,luar,'semua',.0022)
    for a in tl:   # tali gantung dari bilah fauld ke gesper di tasset
        t=tc+a*lebar; yy=np.linspace(-.772 if at_ is None else at_,y0-.062,20); q=np.stack([U0(np.array(t),np.array(y)) if y>-.797 else U1(np.array(t),np.array(y)) for y in yy]); nn=u_(luar(q)); ro=np.linalg.norm(luar(q),axis=1); of=np.interp(yy,[y0-.07,y0-.006,-.809,-.795,-.76],[.0042,.0044,.0152,.0152,.0128] if at_ is None else [.0042,.0044,.0090,.0092,.0090]); r2=g1(ro+of,1.); q=C(yy)+nn*r2[:,None]; n3=nn; tali(k,nm+'__tali',q,n3,.0085,.0027); kepala(k,nm+'__kuningan',q[1]+n3[1]*.0014,n3[1],.0038); e=14; gesper(k,nm+'__kuningan',q[e]+n3[e]*.0020,n3[e],[0,1.,0],.0118,.0085); kepala(k,nm+'__kuningan',q[18]+n3[18]*.0008,n3[18],.0020)
    return Sx
for s in(-1,1): tasset(s*R_(34),R_(26),-.790,-1.035,'dada',.50)
for s in(-1,1): tasset(s*R_(88),R_(19),-.790,-.950,'dada',.35,(0,),.004,13)
# ---- sandaran tombak di dada kanan: batang baja mendatar menjorok ke depan, ujungnya naik, diikat dua kait dan pasak ----
def batang(k_,nm,p,w,hw,ht,pang=3.,nj=14):   # batang berpenampang persegi membulat menyusuri p, w = arah lebar
    p=np.asarray(p,float); t=u_(np.gradient(p,axis=0)); w=np.broadcast_to(np.asarray(w,float),p.shape); w=u_(w-t*(w*t).sum(1,keepdims=True)); h=np.cross(t,w); a=np.arange(nj)*2*np.pi/nj; c,s=np.cos(a),np.sin(a); c=np.sign(c)*abs(c)**(2/pang); s=np.sign(s)*abs(s)**(2/pang); S=p[:,None]+w[:,None]*(hw[:,None]*c)[...,None]+h[:,None]*(ht[:,None]*s)[...,None]; m=kisi(S,True); r=np.repeat(p,nj,0); k_.tambah(nm,m if ((m[0]-r)*m[1]).sum()>0 else (m[0],-m[1],m[2][:,::-1]))
t0,y0=R_(-45),-.348; c=U0(np.array(t0),np.array(y0)); n=nrm(U0,np.array([t0]),np.array([y0]),luar)[0]; ma=u_(n*.55+np.array([.05,0,1.])*.70); ma=u_(ma*[1,0,1]); up_=np.array([0,1.,0]); sd=np.cross(up_,ma)
Sl=lambda a,b:U0(t0+np.asarray(a)*.095,y0+np.asarray(b)*.034); pelat(k,'dada__baja',Sl,np.linspace(-1,1,7),np.linspace(-1,1,7),.0020,.0028,luar,'semua',.0015); [paku(k,'dada__kuningan',Sl,[a],[b],.0048,luar,.0034) for a in(-.68,.68) for b in(-.76,.76)]
e=np.linspace(0,1,24); arm=c+n*.0030+ma*(.092*e)[:,None]+up_*(-.004*np.sin(np.pi*e)+.020*np.clip((e-.62)/.38,0,1)**2)[:,None]+sd*(-.010*np.sin(np.pi*e*.9))[:,None]
hw=np.interp(e,[0,.06,.20,.45,.75,.93,1],[.0150,.0155,.0125,.0120,.0150,.0165,.0150]); ht=np.interp(e,[0,.15,.6,.92,1],[.0100,.0085,.0062,.0052,.0030]); batang(k,'dada__baja',arm,sd,hw,ht)
k.pipa('dada__baja',arm[-2]+sd*np.linspace(-.0160,.0160,7)[:,None]+up_*(.0008-.0022*np.linspace(-1,1,7)**2)[:,None],.0046,False,10); [k.bola('dada__baja',arm[-2]+sd*x-up_*.0014,.0046) for x in(-.0160,.0160)]
for b_ in(-.0125,.0125):   # dua kait yang menjepit pangkal batang
    q=arm[2]+sd*b_*0+up_*b_; k.pipa('dada__baja',np.stack([c+sd*-.0185+up_*b_+n*.003,c+sd*-.0185+up_*b_+ma*.012,c+sd*.0185+up_*b_+ma*.012,c+sd*.0185+up_*b_+n*.003]),.0024,False,7)
k.pipa('dada__kuningan',np.stack([c+ma*.0145+up_*-.0220,c+ma*.0145+up_*.0220]),.0021,False,7); kepala(k,'dada__kuningan',c+ma*.0145+up_*.0220,up_,.0040)
# ---- tali baja bahu: dari punggung lewat bahu ke dada, diukur di atas pelat yang sudah ada ----
Bst=benda([m[:3] for m in k.hasil().values()],(-.17,-.44,-.24),(.17,-.12,.22),.003); atS=gabung(hD,hK,Bst); yc0=np.array([-.300,-.020]); bb=np.linspace(-1,1,7); xsb=.086; wsb=.019; P1=np.linspace(np.arctan2(-.264-yc0[0],.105),np.pi-np.arctan2(-.255-yc0[0],.125),50)
for s in(1,-1):
    X=s*(xsb+wsb*bb); R=np.zeros((50,7)); rr=np.arange(.24,.03,-.001)
    for i,ph in enumerate(P1):
        for j_,x in enumerate(X): f=atS(np.stack([rr*0+x,yc0[0]+rr*np.sin(ph),yc0[1]+rr*np.cos(ph)],1)); h=np.where(f<.0006)[0]; R[i,j_]=rr[h[0]] if len(h) else .03
    R=N.grey_closing(np.pad(R,((6,6),(3,3)),mode='edge'),(9,3))[6:-6,3:-3]; H=N.gaussian_filter(R,(1.6,1.2),mode='nearest'); R=H+N.gaussian_filter(N.maximum_filter(np.maximum(R-H,0),3),1.2)+.0022; print('tali baja bahu',s,R[::7,3].round(3)); sp_=Rb(P1,bb,R,s=0,ky=3)
    def Sw(a,b,s=s,sp_=sp_): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); r=sp_.ev(a,b); return np.stack([s*(xsb+wsb*b),yc0[0]+r*np.sin(a),yc0[1]+r*np.cos(a)],-1)
    lw=lambda p:(p-[0,yc0[0],yc0[1]])*[0,1,1]; pelat(k,'dada__baja',Sw,P1[13:],np.linspace(-1,1,5),0.,.0018,lw,'semua',.0015); a=P1[:19]; q=Sw(a,0*a); nn=u_(np.cross(np.gradient(q,axis=0),[1.,0,0])); nn=nn*np.sign((nn*lw(q)).sum(1,keepdims=True)); h=.0014+.0034*sm((np.arange(19)-9)/4.); tali(k,'dada__tali',q+nn*h[:,None],nn,.0100,.0028); gesper(k,'dada__kuningan',q[6]+nn[6]*.0036,nn[6],q[7]-q[5],.0130,.0090); kepala(k,'dada__kuningan',q[1]+nn[1]*.0026,nn[1],.0036); kepala(k,'dada__kuningan',q[17]+nn[17]*.0062,nn[17],.0032); paku(k,'dada__kuningan',Sw,[P1[-4],P1[-4]],[-.5,.5],.0018,lw,.0032)
simpan('badan',k); np.savez('/tmp/milan/badan_u.npz',U0=U0.R,TH=TH,ys=ys,U1=U1.R,yq=yq)
