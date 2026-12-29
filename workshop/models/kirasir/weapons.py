"""pedang bergagang keranjang sederhana, sarung dengan tali gantung, sepasang pistol roda"""
from toolkit import *
def batang(k_,nm,p,w,hw,ht,pang=2.4,nj=12,tutup=True):   # batang menyusuri p, w arah lebar
    p=np.asarray(p,float); n=len(p); hw,ht=[np.broadcast_to(np.asarray(q,float),(n,)) for q in(hw,ht)]; t=u_(np.gradient(p,axis=0)); w=np.broadcast_to(np.asarray(w,float),p.shape); w=u_(w-t*(w*t).sum(1,keepdims=True)); h=np.cross(t,w); a=np.arange(nj)*2*np.pi/nj; c,s=np.cos(a),np.sin(a); c=np.sign(c)*abs(c)**(2/pang); s=np.sign(s)*abs(s)**(2/pang); S=p[:,None]+w[:,None]*(hw[:,None]*c)[...,None]+h[:,None]*(ht[:,None]*s)[...,None]; m=kisi(S,True); r=np.repeat(p,nj,0); k_.tambah(nm,m if ((m[0]-r)*m[1]).sum()>0 else (m[0],-m[1],m[2][:,::-1]))
    if tutup:
        for e,sg in((0,-1),(-1,1)): q=np.vstack([S[e],S[e].mean(0)]); j=np.arange(nj); f=np.stack([j,(j+1)%nj,np.full(nj,nj)],1); fn=np.cross(q[f[0,1]]-q[f[0,0]],q[f[0,2]]-q[f[0,0]]); d=t[e]*sg; k_.tambah(nm,(q,np.tile(d,(nj+1,1)),f if fn@d>0 else f[:,::-1]))
Y1=np.array([0,1.,0]); Z1=np.array([0,0,1.]); X1=np.array([1.,0,0]); lengk=lambda Pt,n:Cs(np.arange(len(Pt)),np.array(Pt,float))(np.linspace(0,len(Pt)-1,n))
# ---- pedang: titik nol di tengah genggaman, bilah ke +Y, mata bilah searah Z ----
k=Kaku(); yb=np.array([.050,.060,.30,.60,.86,.945,.975,.985]); wb=np.array([.0165,.0165,.0152,.0135,.0112,.0085,.0042,.0004]); tbk=np.array([.0030,.0030,.0026,.0021,.0016,.0012,.0008,.0003]); G=[]
for y,w,t in zip(yb,wb,tbk): f=.35 if y<.31 else 1.; G.append([[t*0,y,w],[t*.85,y,w*.45],[t*f,y,0],[t*.85,y,-w*.45],[0,y,-w],[-t*.85,y,-w*.45],[-t*f,y,0],[-t*.85,y,w*.45]])
G=np.array(G); 
for i in range(8):   # bidang rata, tepi tajam
    j=(i+1)%8; m=kisi(np.stack([G[:,i],G[:,j]],1)); c=(G[:,i]+G[:,j])/2; d=np.repeat(c*[1,0,1],2,0); k.tambah('pedang__bilah',m if (m[1]*d).sum()>0 else (m[0],-m[1],m[2][:,::-1]))
yg=np.linspace(-.060,.048,37); rg=.0138+.0012*np.cos((yg+.006)/.054*1.45); lil=1+.045*np.cos(np.arange(37)*np.pi); batang(k,'pedang__kawat',np.stack([0*yg,yg,0*yg],1),Z1,rg*1.10*lil,rg*.90*lil,2.,10)
for y in(-.060,.047): t=np.arange(14)*2*np.pi/14; pilin(k,'pedang__tepi',np.stack([np.cos(t)*.0125,0*t+y,np.sin(t)*.0150],1),.0019,True,.0025,.007)
a=np.linspace(-1,1,9); batang(k,'pedang__besi',np.stack([0*a,-.0875+.0235*a,0*a],1),Z1,.0195*np.sqrt(1-a*a*.93),.0195*np.sqrt(1-a*a*.93),2.,12); kepala(k,'pedang__tepi',np.array([0,-.1105,0]),-Y1,.0045,.8,8)
batang(k,'pedang__besi',np.array([[0,.048,0],[0,.056,0],[0,.064,0]]),Z1,[.0150,.0170,.0140],[.0095,.0105,.0085],3.,10)
qf=lengk([[0,.057,.012],[0,.058,.050],[0,.050,.084],[0,.040,.100]],16); qb=lengk([[0,.057,-.012],[0,.058,-.055],[0,.066,-.088],[0,.077,-.102]],16)
for q in(qf,qb): k.pipa('pedang__besi',q,np.linspace(.0052,.0038,16),False,7); k.bola('pedang__tepi',q[-1],.0070)
k.pipa('pedang__besi',lengk([[0,.056,.022],[0,.040,.056],[0,-.004,.066],[0,-.050,.050],[0,-.080,.0175]],24),np.r_[np.linspace(.0040,.0034,12),np.linspace(.0034,.0038,12)],False,7); k.bola('pedang__tepi',[0,-.004,.0665],.0055)
for s in(1,-1):
    k.pipa('pedang__besi',lengk([[0,.060,.016],[s*.024,.066,.020],[s*.044,.072,.004],[s*.030,.068,-.016],[0,.060,-.014]],20),.0036,False,7); k.bola('pedang__tepi',[s*.0445,.072,.004],.0052)
    k.pipa('pedang__besi',lengk([[0,.062,.010],[s*.010,.086,.026],[s*.034,.098,.010],[s*.012,.090,-.018],[0,.062,-.010]],20),.0030,False,7)
k.pipa('pedang__besi',lengk([[.040,.070,.010],[.036,.044,.034],[.018,.012,.052],[0,-.004,.064]],16),.0030,False,7)
simpan('pedang',k)
# ---- sarung: kerangka sama dengan pedang ----
k=Kaku(); ys=np.array([.066,.10,.40,.75,.94,.990,1.002]); batang(k,'sarung__kulit',np.stack([0*ys,ys,0*ys],1),Z1,[.0195,.0195,.0180,.0155,.0130,.0085,.003],[.0062,.0062,.0056,.0050,.0045,.0040,.002],2.6,10)
yu=np.array([.915,.960,.996,1.008]); batang(k,'sarung__besi',np.stack([0*yu,yu,0*yu],1),Z1,[.0150,.0138,.0085,.0030],[.0060,.0056,.0048,.0025],2.4,10); k.bola('sarung__tepi',[0,1.012,0],.0056)
yu=np.array([.064,.092]); batang(k,'sarung__besi',np.stack([0*yu,yu,0*yu],1),Z1,.0210,.0078,2.6,10)
for y in(.105,.190):
    yu=np.array([y,y+.011]); batang(k,'sarung__besi',np.stack([0*yu,yu,0*yu],1),Z1,.0208,.0076,2.6,10)
    for s in(1,-1): t=np.arange(12)*2*np.pi/12; k.pipa('sarung__tepi',np.array([0,y+.0055,s*.0265])+np.stack([0*t,np.cos(t)*.0068,np.sin(t)*.0068],1),.0014,True,5)
simpan('sarung',k)
# letak sarung di pinggul kiri: sedekat mungkin ke pelat paha tanpa menembus
kj=[m[:3] for f in('kaki','badan','punggung') for m in muat(f)[0].values()]; B_=benda(kj+[tuple(m[:3]) for m in np.load(D+'kain_a.npy',allow_pickle=True).item().values()],(-.02,-1.70,-.62),(.46,-.45,.30),.005)
def letak(mulut,dr,miring):
    d=u_(np.array(dr,float)); w=u_(np.array(miring,float)-d*(np.array(miring,float)@d)); R=np.stack([np.cross(d,w),d,w],1); return R
R=letak(None,[.045,-.78,-.62],[0,.62,-.78]); yy_=np.linspace(.066,.70,40); loc=np.concatenate([np.stack([sx*.0085+0*yy_,yy_,sz*.021+0*yy_],1) for sx in(-1,0,1) for sz in(-1,0,1)]); hil=np.concatenate([m[0] for m in muat('pedang')[0].values()]); hil=hil[hil[:,1]<.11]
base=np.array([0,-.560,.070]); x=.16
while x<.33:
    p=(np.concatenate([loc,hil]))@R.T+base+[x,0,0]; 
    if B_.at(p).min()>.0045: break
    x+=.002
T=base+[x,0,0]; print('letak sarung',T.round(3),'jarak mm',(B_.at(p).min()*1000).round(1)); q0=Ro.from_matrix(R).as_quat()
# tali gantung: dari sabuk pinggang ke cincin sarung (di ruang badan)
k=Kaku(); u=np.load(D+'tmp/badan_u.npz'); TH,ysb=u['TH'],u['ys']; sp=Rb(np.concatenate([TH-2*np.pi,TH,TH+2*np.pi]),ysb,np.concatenate([u['U0']]*3),s=0)
Bb=benda(kj+[(m[0]@R.T+T,m[1],m[2]) for m in muat('sarung')[0].values()],(-.02,-.95,-.36),(.42,-.45,.26),.004)
def pasang(a,y,ring,l=.0125):
    r=float(sp.ev(a,y))+.0125; P0_=np.array([r*np.sin(a),y,-.02+r*np.cos(a)]); P1_=np.array(ring)@R.T+T; n=18; s=np.linspace(0,1,n)[:,None]; p=P0_*(1-s)+P1_*s+np.array([0,-.018,0])*np.sin(np.pi*s)
    for _ in range(25):
        f=Bb.at(p); p[1:-1]+=(Bb.grad(p)*np.maximum(.0035-f,0)[:,None]*.8)[1:-1]; p[1:-1]=(p[1:-1]*2+p[:-2]+p[2:])/4
    nn=Bb.grad(p); nn=g1(nn,2.,0); t_=u_(np.gradient(p,axis=0)); nn=u_(nn-t_*(nn*t_).sum(1,keepdims=True)); tali(k,'gantungan__tali',p,nn,l,.0026); kepala(k,'gantungan__tepi',p[1]+nn[1]*.0014,nn[1],.0032); kepala(k,'gantungan__tepi',p[-3]+nn[-3]*.0014,nn[-3],.0026); gesper(k,'gantungan__tepi',p[6]+nn[6]*.0020,nn[6],t_[6],l*1.05,.0085)
pasang(R_(48),-.555,[0,.1105,.0265]); pasang(R_(96),-.545,[0,.1105,-.0265]); pasang(R_(118),-.545,[0,.1955,-.0265])
simpan('gantungan',k); json.dump({'q':q0.tolist(),'p':T.tolist()},open(D+'placement.json','w'))
# ---- pistol roda: sumbu Y = poros genggam, laras condong ke +Z ----
k=Kaku(); ph=R_(30); bx=np.array([0,np.cos(ph),np.sin(ph)]); tx=np.array([0,np.sin(ph),-np.cos(ph)]); ky=np.array([-1.,0,0])   # tx atas pistol, ky sisi kanan pistol (tempat kunci)
A0=np.array([0,.052,.004]); s_=lambda s,h=0.,l=0.:A0+bx*s+tx*h+ky*l
gp=np.concatenate([np.stack([[0,y,0] for y in np.linspace(-.066,.030,9)]),[A0+[0,.004,.002],s_(.03,-.001),s_(.06,-.002),s_(.11,-.004),s_(.17,-.006),s_(.24,-.0065),s_(.30,-.0065),s_(.345,-.0062)]]); hw=[.0125,.0128,.0130,.0132,.0135,.0138,.0142,.0148,.0155,.0168,.0175,.0170,.0150,.0128,.0115,.0110,.0105]; ht=[.0125,.0130,.0135,.0140,.0145,.0150,.0155,.0162,.0172,.0185,.0190,.0175,.0140,.0115,.0100,.0092,.0085]; batang(k,'pistol__kayu',gp,X1,hw,ht,2.4,12)
a=np.linspace(-1,1,11); r=.0265*np.sqrt(np.clip(1-a*a*.97,0,1)); batang(k,'pistol__kayu',np.stack([0*a,-.0870+.0250*a,0*a],1),X1,r,r,2.,14); kepala(k,'pistol__tepi',np.array([0,-.1115,0]),-Y1,.0095,.45,12); t=np.arange(20)*2*np.pi/20; k.pipa('pistol__tepi',np.stack([np.cos(t)*.0268,0*t-.0870,np.sin(t)*.0268],1),.0010,True,5); t=np.arange(16)*2*np.pi/16; k.pipa('pistol__tepi',np.stack([np.cos(t)*.0150,0*t-.0630,np.sin(t)*.0150],1),.0016,True,6)
yl=np.array([.030,.036,.150,.152,.300,.436,.440,.452,.456]); rl=[.0112,.0122,.0112,.0100,.0092,.0086,.0104,.0104,.0092]; batang(k,'pistol__besi',np.stack([s_(y,.0070) for y in yl]),X1,rl,rl,2.,12); batang(k,'pistol__dalam',np.stack([s_(.4558,.0070),s_(.4566,.0070)]),X1,.0062,.0062,2.,10); kepala(k,'pistol__tepi',s_(.445,.0172),tx,.0018,.9,6)
k.pipa('pistol__kayu',np.stack([s_(.12,-.0205),s_(.36,-.0165),s_(.40,-.0165)]),.0030,False,6); k.bola('pistol__tepi',s_(.402,-.0165),.0042); [k.pipa('pistol__tepi',np.stack([s_(y,-.0100+h,l) for h,l in((.004,.0115),(-.004,.0088),(-.0108,0),(-.004,-.0088),(.004,-.0115))]),.0014,False,5) for y in(.20,.335)]
# pelat kunci, roda, anjing penjepit pirit, mangkuk mesiu
ln=np.stack([s_(x,h,.0168) for x,h in((-.028,-.004),(0,-.004),(.05,-.004),(.10,-.004),(.128,-.002))]); batang(k,'pistol__besi',ln,tx,[.0050,.0130,.0145,.0120,.0030],.0022,3.,10)
c=s_(.060,-.006,.0190); th=np.arange(20)*2*np.pi/20; L=[(.0185,-.001),(.0185,.0042),(.0160,.0058),(.0090,.0062),(.0002,.0066)]; G=np.stack([c+ky*z+(bx*np.cos(th)[:,None]+tx*np.sin(th)[:,None])*r for r,z in L]); m=kisi(G,True); k.tambah('pistol__tepi',m if (m[1]@ky).sum()>0 else (m[0],-m[1],m[2][:,::-1])); batang(k,'pistol__besi',np.stack([c+ky*.006,c+ky*.0115]),bx,.0034,.0034,6.,8)
k.pipa('pistol__besi',lengk([s_(.112,-.004,.0205),s_(.118,.012,.0215),s_(.104,.026,.0200),s_(.086,.028,.0160)],14),np.linspace(.0040,.0030,14),False,7); batang(k,'pistol__besi',np.stack([s_(.090,.028,.0150),s_(.078,.021,.0130),s_(.070,.0165,.0125)]),ky,[.0048,.0055,.0050],[.0040,.0046,.0040],3.,8); k.bola('pistol__dalam',s_(.068,.0145,.0125),.0046); kepala(k,'pistol__tepi',s_(.112,-.004,.0190),ky,.0058,.6,10)
batang(k,'pistol__besi',np.stack([s_(.046,.0070,.0150),s_(.074,.0070,.0150)]),ky,.0060,.0052,3.,8)
# pelatuk dan pelindungnya
k.pipa('pistol__tepi',lengk([s_(-.012,-.0155),s_(.002,-.036),s_(.032,-.046),s_(.066,-.038),s_(.088,-.0180)],20),.0022,False,6); k.pipa('pistol__tepi',lengk([s_(.040,-.0165),s_(.036,-.028),s_(.040,-.038)],8),.0018,False,6)
k.pipa('pistol__tepi',np.stack([s_(-.010,.0135,-.0125),s_(.10,.0060,-.0185),s_(.20,.0010,-.0130)]) if False else np.stack([s_(.02,.0030,-.0178),s_(.10,.0030,-.0178)]),.0016,False,5)
simpan('pistol',k)
