# rompi lembaran logam (öröba): lajur tegak dari kelim depan lewat bahu sampai kelim belakang, lajur samping, bahu yang melebar dan naik -> rompi.npy
from toolkit import *
from scipy.interpolate import RegularGridInterpolator as RG, PchipInterpolator as PC
K=Kaku(); q=np.load(SINI+'luar_atas.npz'); lo,h=q['lo'],float(q['h']); F=np.minimum(q['jk'],.2); F[:,:int((-.40-lo[1])/h)]=np.minimum(q['bdn'],.2)[:,:int((-.40-lo[1])/h)]; KU=Kulit(F,lo,h); CZ=-.012; TB=.0009; W=np.radians
YB=[-.735,-.66,-.58,-.50,-.42]; ax=PC(YB,[.272,.250,.230,.213,.200]); azf=PC(YB,[.214,.194,.176,.164,.157]); azb=PC(YB,[.206,.190,.174,.163,.156]); pg=2.25
def tab(t,y): r=(np.abs(np.sin(t)/ax(y))**pg+np.abs(np.cos(t)/np.where(np.cos(t)>0,azf(y),azb(y)))**pg)**(-1/pg); return np.stack([r*np.sin(t),y+0*r,CZ+r*np.cos(t)],-1)
T0,TA,TB_=W(27),W(65),W(115); lr=lambda a,p,q:p+(q-p)*a
A=np.linspace(0,1,31); cols=[]; yy=np.linspace(-.05,-.30,251); xr=lr(A,.078,.298); YT=np.array([yy[np.argmax(KU.at(np.stack([0*yy+x,yy,0*yy-.034],-1))<.0088)] for x in xr]); k_=int(.42*30); YT[k_:]=lr(ss(np.linspace(0,1,31-k_)),YT[k_],-.112); YT=N.gaussian_filter1d(YT,1.6,mode='nearest'); print('igir bahu',YT[::5].round(3))
for a in A:
    td,tb=lr(a,T0,TA),lr(a,np.pi,TB_); yh=-.735+.012*(1-a)
    d=[tab(td,np.array(max(y,yh))) for y in YB]; b=[tab(tb,np.array(y)) for y in YB[::-1]]
    tg=[[lr(a,.080,.226),-.310,lr(a**1.4,.142,.112)],[lr(a,.074,.276),-.205-.012*(1-a),lr(a**1.3,.082,.075)],[lr(a,.078,.298),np.interp(a,A,YT),lr(a,-.030,-.044)],[lr(a,.052,.284),-.196+.022*a,lr(a,-.108,-.128)],[lr(a,.0,.232),-.300,lr(a**1.3,-.146,-.136)]]
    p=np.array(d+tg+b); l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1)**.6)]; u=np.concatenate([np.linspace(l[0],l[4],15)[:-1],np.linspace(l[4],l[10],33)[:-1],np.linspace(l[10],l[14],15)]); cols.append(PC(l,p)(u))
G=np.stack(cols); print('jarak terkecil sebelum didorong mm',round(KU.at(G).min()*1000,1)); G0=G.copy()
for _ in range(12):
    d=np.maximum(.0085-KU.at(G),0)[...,None]*KU.n(G); d=np.stack([N.gaussian_filter(N.maximum_filter(np.abs(d[...,i]),(3,3)),(1.6,1.6),mode='nearest')*np.sign(N.gaussian_filter(d[...,i],(2,2),mode='nearest')) for i in range(3)],-1); d[0,-20:,0]=0; G=G+d*.8
G=np.stack([N.gaussian_filter(G[...,i],(1.,1.2),mode='nearest') for i in range(3)],-1); G[:, 0],G[:,-1]=G0[:,0],G0[:,-1]; G[0,-19:,0]=0; print('sesudah',round(KU.at(G).min()*1000,1),'digeser terjauh mm',round(np.linalg.norm(G-G0,axis=-1).max()*1000,1))
sv=np.linspace(0,1,G.shape[1]); f=RG((A,sv),G,bounds_error=False,fill_value=None); S=lambda a,s:f(np.stack(np.broadcast_arrays(np.asarray(a,float),np.asarray(s,float)),-1)).reshape(np.broadcast(a,s).shape+(3,))
C=np.array([.0,-.42,CZ]); rj=lambda Q:(Q-np.where(Q[...,1:2]>-.30,[.10,-.42,CZ],[0,0,CZ]+Q*[0,1,0]))
H=Kaku(); NL=5; e=np.linspace(0,1,NL+1); ss_=np.linspace(0,1,58)
for i in range(NL): H.lembar('rompi__seng_kuning',S,np.linspace(e[i],e[i+1],5),ss_,0.,TB,rj)
def nrm(a,s): a,s=np.broadcast_arrays(np.asarray(a,float),np.asarray(s,float)); n=normal(S,np.clip(a,.002,.998),np.clip(s,.002,.998)); return n*np.sign((n*rj(S(a,s))).sum(-1,keepdims=True))
def garis(a,s,r,off=TB,nm='rompi__seng_hitam',ns=6): p=S(a,s)+nrm(a,s)*off; H.pipa(nm,p,r,ns=ns); return p
s2=np.linspace(0,1,80)
for x in e[1:-1]: garis(x+0*s2,s2,.0030)
garis(0*s2,s2,.0046,TB*.5); garis(0*s2+1,s2,.0052,TB*.5)
LT=lambda a,b:S(.915+.085*a,b); H.lembar('rompi__seng_hitam',LT,np.linspace(0,1,3),np.linspace(.235,.765,40),TB+.0004,TB,rj)      # pita gelap di bibir bahu
for v in(0.,1.): a=np.linspace(0,1,24); garis(a,0*a+v,.0046,TB*.5)
# ================= lajur samping di bawah lengan =================
yt=lambda t:-.420-.034*np.sin(np.clip((t-TA)/(TB_-TA),0,1)*np.pi)**.8; SS_=lambda t,b:(lambda t,b:tab(t,-.735+(yt(t)+.735)*b))(*np.broadcast_arrays(np.asarray(t,float),np.asarray(b,float))); rs=lambda Q:(Q-[0,0,CZ])*[1,0,1]; te=np.linspace(TA,TB_,6)
for i in range(5): H.lembar('rompi__seng_kuning',SS_,np.linspace(te[i],te[i+1],5),np.linspace(0,1,16),0.,TB,rs)
for t in te: b=np.linspace(0,1,24); p=SS_(t,b); H.pipa('rompi__seng_hitam',p+u_(rs(p))*TB,.0030,ns=6)
t=np.linspace(TA,TB_,30)
for b,r in((0.,.0046),(1.,.0052)): p=SS_(t,b); H.pipa('rompi__seng_hitam',p+u_(rs(p))*TB*.5,r,ns=6)
# lapisan gelap di sisi dalam
H.lembar('rompi__lapis_gelap',S,np.linspace(.004,.996,17),np.linspace(.003,.997,50),-.0012,.0008,rj); H.lembar('rompi__lapis_gelap',SS_,np.linspace(TA,TB_,15),np.linspace(.004,.996,14),-.0012,.0008,rs)
for n,L in H.Z.items(): K.isi(n,L); K.isi(n,cermin(L))
# ================= deret gigi kecil di garis tengah punggung =================
sb=np.linspace(.70,.985,15); pc=S(0.*sb,sb); print('punggung tengah',pc[[0,-1]].round(3))
for s_ in sb:
    p=S(np.array(0.),np.array(s_)); d=u_(S(np.array(0.),np.array(min(s_+.01,1)))-S(np.array(0.),np.array(s_-.01))); o=u_(np.array([0,d[2],-d[1]])); o=o*np.sign(-o[2]); L=np.array([[-.010,0],[.011,0],[.0095,.0075],[.0025,.0160],[-.0085,.0235],[-.0060,.0120]]); keping(K,'gigi__seng_hitam',L,-.0007,.0007,lambda q,p=p,d=d,o=o:p+o*TB+q[...,:1]*d+q[...,1:2]*o+q[...,2:]*[1.,0,0],.0002)
# ================= dua pelat bulat yang berdiri di tengkuk, bertumpuk di tengah =================
aw=np.concatenate([titik_permukaan(m[0],m[2],.004) for m in K.hasil().values()]); aw=aw[(aw[:,2]<-.05)&(aw[:,1]>-.30)&(np.abs(aw[:,0])<.16)]; tr=cKDTree(aw[:,:2]); RT=.079; dl=.0
for s,lb in((-1,0.),(1,.0024)):
    cx,cy=s*.052,-.158; zf=lambda x,y,g=0.:-.150-.16*(y+.24)-.55*np.maximum(y+.20,0)**2+1.7*x**2-g; r=np.linspace(.001,1,9)*RT; t=np.linspace(0,2*np.pi,41); X,Y=cx+r[:,None]*np.cos(t),cy+r[:,None]*np.sin(t); d,i=tr.query(np.stack([X,Y],-1).reshape(-1,2),distance_upper_bound=.004); k=np.isfinite(d); g=max(0,float((zf(X,Y).ravel()[k]-aw[i[k],2]).max())+.0030)+lb; print('pelat tengkuk mundur mm',round(g*1000,1))
    F_=lambda a,b,cx=cx,g=g:(lambda x,y:np.stack([x,y,zf(x,y,g)],-1))(cx+a*RT*np.cos(b),cy+a*RT*np.sin(b)); bl=lambda Q:0*Q+[0,0,-1.]; K.lembar('tengkuk__seng_kuning',F_,np.linspace(.001,1,7),t,0.,TB,bl); q_=F_(np.ones(40),t[:-1]); K.pipa('tengkuk__seng_hitam',q_-[0,0,TB*.5],.0040,True,ns=6); K.pipa('tengkuk__seng_hitam',F_(np.full(40,.62),t[:-1])-[0,0,TB],.0020,True,ns=5); K.lembar('tengkuk__lapis_gelap',F_,np.linspace(.001,.995,5),t[::2],-.0010,.0006,bl)
    for b in((-1.9,-1.2) if s>0 else(-1.95,-1.25)): q_=F_(np.array([.80]),np.array([b])); paku(K,'tengkuk__seng_hitam',q_-[0,0,TB],[0,0,-1.],.0042,.0024)
o=K.hasil(); o={n:m[:3] for n,m in o.items()}; a=np.concatenate([m[0] for m in o.values()]); print('rompi lebar, tinggi, dalam cm',(np.ptp(a,axis=0)*100).round(1)); simpan('rompi.npy',o); jumlah(o)
