"""pelat kaki: sabaton, greave, cuisse, poleyn"""
from toolkit import *
k=Kaku(); at0=gabung(hH,hS)
# garis pusat kaki (irisan mendatar), v = y
yy=np.array([-.80,-.85,-.95,-1.05,-1.139,-1.20,-1.30,-1.40,-1.50,-1.573,-1.62]); xx=np.array([.100,.104,.122,.135,.149,.166,.180,.185,.197,.202,.203]); zz=np.array([-.026,-.024,-.020,-.021,-.032,-.048,-.054,-.049,-.044,-.034,-.030])
cx,cz=Cs(yy,xx) if False else pch(yy[::-1],xx[::-1]),pch(yy[::-1],zz[::-1]); C=lambda y:np.stack([cx(y),np.asarray(y,float),cz(y)],-1); O=lambda y:np.broadcast_to([0,0,1.],np.shape(y)+(3,)); Q=lambda y:np.broadcast_to([1.,0,0],np.shape(y)+(3,))
luar=lambda p:p-C(p[...,1])
TH=np.linspace(-np.pi,np.pi,73)[:-1]
# ---- sabaton: rantai di punggung kaki (dari kain) sudah termasuk di hS bila ada; topi jari dari pelat ----
yS=yF+.004; fx=pch([-.12,-.06,-.02,.03,.08,.12,.15,.175,.195,.214,.23],[.200,.201,.204,.206,.205,.204,.203,.201,.199,.196,.195])
Cf=lambda z:np.stack([fx(z),0*np.asarray(z,float)+yS,np.asarray(z,float)],-1); Of=lambda z:np.broadcast_to([0,1.,0],np.shape(z)+(3,)); Qf=lambda z:np.broadcast_to([1.,0,0],np.shape(z)+(3,))
FT=Ukur(hS,Cf,Of,Qf,R_(np.linspace(-92,92,41)),np.linspace(.05,.2125,42),.12,.002,tutup=(5,5),hal=(1.6,1.6),jarak=.0052)
lf=lambda p:p-Cf(p[...,2])
zu=[.050,.078,.104,.128,.2195]
for i in range(4):   # tiga bilah melintang lalu topi jari lancip
    z0,z1=zu[i],zu[i+1]+(.009 if i<3 else 0)
    def S(a,b,z0=z0,z1=z1,i=i):
        a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); z=z0+(z1-z0)*b+.007*np.cos(a)**2*(b-.5)*(i<3); p=FT(a,z,.0040*gau(a,.16)*np.clip((z-.05)/.05,0,1)*np.clip((.21-z)/.03,0,1)); c=Cf(z); f=np.sqrt(np.clip(1-np.clip((b-.62)/.38,0,1)**2,.0009,1)) if i==3 else 1.+0*b; return c+(p-c)*f[...,None]
    pelat(k,'sabaton__baja',S,R_(np.linspace(-90,90,19)),np.linspace(0,1,5 if i<3 else 14),.0012*(3-i),.0015,lf,'c' if i==3 else 'd',.0013)
    for s in(1,-1): paku(k,'sabaton__kuningan',S,R_(s*74),.8 if i<3 else .12,.0012*(3-i)+.0015,lf,.0026)
GR=Ukur(gabung(hH,hS),C,O,Q,TH,np.linspace(-1.61,-1.17,80),.12,.02,tutup=(9,9),hal=(3,3.2),keliling=True,jarak=.0036)
print('greave r',GR.R.min().round(3),GR.R.max().round(3))
# ---- greave: depan dan belakang, engsel di sisi luar, gesper di sisi dalam ----
bw=lambda a:-1.548-.052*np.clip((1-np.cos(a))/2,0,1)**.55; at_=lambda a:-1.198-.018*np.clip((1-np.cos(a))/2,0,1)
rz=lambda a,y:.0045*sm((np.asarray(y)*-1-1.50)/.07)*0+.0035*gau(a,.10)*sm((-1.21-np.asarray(y))/.06)*sm((np.asarray(y)+1.56)/.06)
def Sg(a,b): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); w=(a+np.pi)%(2*np.pi)-np.pi; y=at_(w)+(bw(w)-at_(w))*b; fl=.0065*sm((b-.90)/.10)+.003*sm((.06-b)/.06); return GR(a,y,rz(w,y)+fl)
vs=np.concatenate([np.linspace(0,.08,3),np.linspace(.08,.88,17)[1:],np.linspace(.88,1,6)[1:]])
pelat(k,'greave__baja',Sg,R_(np.linspace(-96,96,29)),vs,.0022,.0017,luar,'cdab',.0017)
pelat(k,'greave__baja',Sg,R_(np.linspace(88,272,25)),vs,0.,.0017,luar,'cd',.0017)
for b in(.17,.80):   # engsel luar dan tali gesper dalam
    p=Sg(np.array(R_(94)),np.array(b)); n=nrm(Sg,np.array([R_(94.)]),np.array([b]),luar)[0]
    for sg in(-1,1):
        Se=lambda u,v,sg=sg:Sg(R_(95.5+sg*(1.5+9*u)),b+.016*v*(1-.35*np.asarray(u))); pelat(k,'greave__baja',Se,np.linspace(0,1,5),np.linspace(-1,1,5),.0040,.0010,luar)
        paku(k,'greave__kuningan',Se,.68,0,.0050,luar,.0024)
    e=np.linspace(-1,1,4); q=Sg(R_(95.5+0*e),b+.017*e)+n*.0050; k.pipa('greave__baja',q,.0022,False,7)
    aa=R_(np.linspace(-70,-122,16)); q=Sg(aa,b+0*aa); nn=nrm(Sg,aa,b+0*aa,luar); h=.0042+.0016*sm((aa-R_(-100))/.08); tali(k,'greave__tali',q+nn*(h+.0012)[:,None],nn,.0078,.0024); paku(k,'greave__kuningan',Sg,R_(-73),b,.0068,luar,.0030); paku(k,'greave__kuningan',Sg,R_(-119),b,.0055,luar,.0030)
    gesper(k,'greave__kuningan',q[7]+nn[7]*.0085,nn[7],q[9]-q[5],.0105,.0072)
# ---- cuisse: pelat depan dan sisi luar, terbuka di belakang ----
G1=Kaku(); [G1.tambah('x',tuple(m)) for m in []]
gz=k.hasil(); Bg=benda([gz['greave__baja']],(.05,-1.66,-.20),(.32,-1.10,.30)); CU=Ukur(gabung(hH,Bg),C,O,Q,TH,np.linspace(-1.27,-.79,86),.14,.02,tutup=(11,11),hal=(3.2,3.2),keliling=True,jarak=.0040)
top=lambda a:-.868+.060*sm((a+.6)/2.2)-.010*sm((-a-.3)/1.0)
def Sc(a,b): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); y=top(a)+(-1.098-top(a))*b; return CU(a,y,.0040*gau(a,.09)*sm((b-.05)/.2)*sm((1.05-b)/.2))
A0,A1=R_(-78),R_(118); ua=np.linspace(A0,A1,31)
pelat(k,'cuisse__baja',Sc,ua,np.linspace(.17,1,16),0.,.0018,luar,'ab',.0019)
pelat(k,'cuisse__baja',Sc,ua,np.linspace(0,.215,6),.0021,.0017,luar,'cdab',.0021)       # bilah paling atas
q=Sc(ua[2:-2],.20+0*ua[2:-2]); 
paku(k,'cuisse__kuningan',Sc,np.linspace(A0+.10,A1-.10,7),np.full(7,.030),.0038,luar,.0029); paku(k,'cuisse__kuningan',Sc,[A0+.09,A1-.09],[.19,.19],.0038,luar,.0034)
# pelat samping berengsel di sisi luar belakang (menutup pinggir paha)
Sh=lambda a,b:CU(a,-.850+(-1.075+.850)*np.asarray(b)-.03*np.clip((np.asarray(a)-A1)/.5,0,1)*(1-2*np.asarray(b)),.0)
pelat(k,'cuisse__baja',Sh,np.linspace(A1-.02,A1+R_(34),9),np.linspace(0,1,12),.0002,.0016,luar,'bcd',.0017)
for b in(.18,.80):
    e=np.linspace(-1,1,4); q=Sh(A1+0*e,b+.05*e); nn=nrm(Sh,A1+0*e,b+.05*e,luar); k.pipa('cuisse__baja',q+nn*.0042,.0022,False,7)
# ---- poleyn: bilah atas, kop lutut dengan sayap, dua bilah bawah ----
yk=-1.142
for y0,y1,o in((-1.078,-1.112,.0024),(-1.152,-1.205,.0024),(-1.192,-1.236,.0004)):
    S=lambda a,b,y0=y0,y1=y1:CU(a,y0+(y1-y0)*np.asarray(b)-.010*gau(a,.35)*(1 if y0<-1.15 else -1)*(np.asarray(b) if y0<-1.15 else 1-np.asarray(b)),.0045*gau(np.asarray(y0+(y1-y0)*np.asarray(b))-yk,.05)+.0035*gau(a,.11))
    pelat(k,'poleyn__baja',S,R_(np.linspace(-80,92,25)),np.linspace(0,1,5),o,.0016,luar,'d' if y0<-1.15 else 'c',.0016)
    for a in(-73,84): paku(k,'poleyn__kuningan',S,R_(a),.5,o+.0016,luar,.0030)
tw=R_([-88,-60,0,38,60,84,106,122,132]); hu=pch(tw,[.028,.037,.050,.042,.044,.060,.061,.044,.014]); hd=pch(tw,[.027,.036,.049,.041,.042,.053,.050,.034,.012])
def Sp(a,b):
    a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); y=yk+np.where(b>0,hu(a),hd(a))*b; bl=.0115+.0165*np.sqrt(np.clip(1-b*b*.92,0,1))*gau(a,.95)+.0045*gau(a,.10)*(1-b*b)+.004*gau(b,.10)*gau(a,.7)
    w=sm((a-R_(50))/R_(70)); bl=bl+w*(.026+.004*b*b)-.008*gau(b,.30)*w; yr=y; return CU(a,yr,bl)*[1,0,1]+np.stack([0*y,y,0*y],-1)
pelat(k,'poleyn__baja',Sp,R_(np.concatenate([np.linspace(-88,40,23),np.linspace(40,132,18)[1:]])),np.sin(np.linspace(-1,1,17)*np.pi/2),0.,.0018,luar,'semua',.0019)
for a,b in((-80,0),(48,.72),(48,-.72)): paku(k,'poleyn__kuningan',Sp,R_(a),b,.0018,luar,.0036)
for a in(48,-62):      # pasak sendi: menyambung kop lutut ke bilah atas dan bawah
    for b in(.72,-.72): q=Sp(np.array(R_(a)),np.array(b)); k.pipa('poleyn__baja',np.stack([CU(np.array(R_(a)),np.array(q[1]),.0010),q]),.0026,False,7); a!=48 and paku(k,'poleyn__kuningan',Sp,R_(a),b,.0018,luar,.0032)
# ---- tali di belakang paha dan lutut ----
for y,a0,a1,nm in((-.945,A1+R_(28),R_(360-72),'cuisse'),(-1.045,A1+R_(28),R_(360-72),'cuisse'),(-1.150,R_(88),R_(360-80),'poleyn')):
    aa=np.linspace(a0,a1,34); q=CU(aa,y+0*aa); 
    HT=Ukur(hH,C,O,Q,TH,np.linspace(y-.03,y+.03,7),.14,.02,tutup=(3,1),hal=(1.5,.8),keliling=True,jarak=.0030 if nm=='cuisse' else .0052); r_=HT.r(aa,y+0*aa); w=np.minimum(sm(np.arange(34)/7),sm(np.arange(34)[::-1]/7)); ra=CU.r(aa,y+0*aa)+.0034; r2=g1(r_*w+ra*(1-w),1.0); r2=np.maximum(r2,r_); q=C(y+0*aa)+np.stack([np.sin(aa),0*aa,np.cos(aa)],1)*r2[:,None]; nn=luar(q); tali(k,nm+'__tali',q,u_(nn),.0095,.0026)
    for e in(1,-2): kepala(k,nm+'__kuningan',q[e]+u_(nn[e])*.0014,u_(nn[e]),.0034)
    e=26; gesper(k,nm+'__kuningan',q[e]+u_(nn[e])*.0022,u_(nn[e]),q[e+1]-q[e-1],.0125,.0085)
# tali sabaton melingkari tumit, menyambung dua sisi rantai
q=rebah(hS,[[.170,-1.606,-.050],[.178,-1.610,-.085],[.200,-1.612,-.112],[.222,-1.610,-.085],[.230,-1.606,-.050]],.0021,26); _p=q; n=grad(hS,q); q=np.concatenate([q,]); tali(k,'sabaton__tali',q,n,.0068,.0026); gesper(k,'sabaton__kuningan',q[19]+n[19]*.0020,n[19],q[20]-q[18],.0098,.0068); [kepala(k,'sabaton__kuningan',q[i]+n[i]*.0014,n[i],.0026) for i in(1,24)]
# tali pengikat hose ke doblet: simpul kecil di sekeliling pinggul
hH2=hH
for t in np.radians([14,40,66,95,125,158]):
    d=np.array([np.sin(t),0,np.cos(t)]); y=yH+.034; r=np.arange(.26,.03,-.0008); f=hH2(np.array([0,y,-.01])+r[:,None]*d); c=np.array([0,y,-.01])+d*r[np.where(f<=0)[0][0]]; n=grad(hH2,c); s_=u_(np.cross([0,1.,0],n)); up_=np.cross(n,s_)
    L=lambda P:np.stack([c+s_*a+up_*b for a,b in P]); 
    for s1 in(1,-1): k.pipa('simpul__linen',rebah(hH2,list(L([(0,0),(s1*.009,.006),(s1*.015,.002),(s1*.009,-.003),(0,0)])),.0012,14),.0010,False,5); k.pipa('simpul__linen',rebah(hH2,list(L([(0,0),(s1*.004,-.010),(s1*.006,-.024)])),.0012,8),.0010,False,5)
    k.bola('simpul__linen',c+n*.0016,.0026)
Z=simpan('kaki',k); 
