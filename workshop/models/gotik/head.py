# sallet berekor dengan setengah visor, lapisan dalam, tali dagu, dan pelindung dagu (bevor) -> kepala.npy
from fluting import *
K=Kaku(); W=np.radians; YT,Y0=.140,.022; wr=lambda t:np.mod(np.asarray(t,float)+np.pi,2*np.pi)-np.pi; ab=np.abs
def lonjong(t,ax,af,ab_,p=2.15): s,c=ab(np.sin(t)),np.cos(t); return ((s/ax)**p+(ab(c)/np.where(c>0,af,ab_))**p)**(-1/p)
Re=lambda t:lonjong(t,.1035,.119,.122); ekor=lambda t:.160*np.exp(-((np.pi-ab(wr(t)))/.43)**2)+.010*np.exp(-((np.pi-ab(wr(t)))/1.0)**2)
YR=lambda t:np.interp(ab(wr(t)),W([0,50,66,84,110,140,165,180]),[.030,.030,.006,-.046,-.056,-.070,-.084,-.090])
def rs(t,y): t,y=np.broadcast_arrays(np.asarray(t,float),np.asarray(y,float)); u=np.clip((y-Y0)/(YT-Y0),0,1); d=np.clip((Y0-y)/(Y0+.090),0,1.2); return Re(t)*(1-u**2.1)**(1/2.1)+ekor(t)*d**1.45+.004*d
def titik_(t,r,y): return np.stack([r*np.sin(t),y,r*np.cos(t)],-1)
rh=lambda Q:Q-np.stack([0*Q[...,0],np.minimum(Q[...,1],0)*0+0*Q[...,0],0*Q[...,0]],-1)
def Skull(o):
    def F(a,b):      # a: keliling penuh, b=1 puncak
        a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); t=np.pi*a; s=(1-b)/2; f=np.clip(s/.58,0,1)*np.pi/2; g=np.clip((s-.58)/.42,0,1); yr=YR(t); u=np.cos(f); y=np.where(s<.58,Y0+(YT-Y0)*u,Y0+(np.minimum(yr,Y0-.004)-Y0)*g); r=np.where(s<.58,Re(t)*np.sin(f)**1.0*(np.clip(1-u**2.1,0,1)**(1/2.1)/np.maximum(np.sin(f),1e-6)),rs(t,y)); d=r*ab(np.sin(t)); r=r+.0050*np.exp(-d/.011)*ss(r/.03); y=y+.0046*np.exp(-d/.012)*u; return titik_(t,r,y)*(1+o/np.maximum(np.linalg.norm(titik_(t,r,y),axis=-1),.05))[...,None]
    return F
def kulit_(F,nm,na,nb,balik=False):
    a=np.linspace(-1,1,na); a=a-.10*np.sin(2*np.pi*a)/np.pi*0; b=np.r_[np.linspace(1,-.16,nb),np.linspace(-.16,-1,nb//2+3)[1:]]; b[0]=1-1e-4; A,B=np.meshgrid(a,b,indexing='ij'); S=F(A,B); m=kisi(S); sg=(m[1]*(m[0]-[0,-.02,0])).sum()>0; m=m if sg else (m[0],-m[1],m[2][:,::-1]); n=m[1].reshape(S.shape); n[0]=n[-1]=u_(n[0]+n[-1]); K.tambah(nm,(m[0],n.reshape(-1,3),m[2]))
kulit_(Skull(0.),'kabuto_tempurung__baja',89,17)
a=np.linspace(-1,1,181); rim=Skull(0.)(a,0*a-1); tr=np.pi*a; nr=u_(rim*[1,.0,1]); n2=np.stack([np.sin(tr),0*tr,np.cos(tr)],1); K.pipa('kabuto_tempurung__baja',jarak_(rim,.010)(rim)[:-1],.0016,True,ns=5)
e=np.r_[a[a>.44],a[a<-.44]+2]; p=Skull(0.)(e,0*e-1); pu=Skull(0.)(e,0*e-.93); n=u_(np.cross(np.gradient(p,axis=0),pu-p)); n=n*np.sign((n*(p-[0,-.02,-.05])).sum(1,keepdims=True)); tepi_emas(K,'kabuto_tempurung',p+n*.0006,n,pu-p,r=.0029,jambul=.0060)
for v in np.linspace(.40,.985,12):      # paku lapisan dengan kepala kuningan
    for s in(1,-1): Q=Skull(0.)(np.array([s*v,s*v+.002,s*v]),np.array([-.18,-.18,-.17])); n=u_(np.cross(Q[1]-Q[0],Q[2]-Q[0])); n=n*np.sign(n@(Q[0]*[1,0,1])); paku(K,'kabuto_tempurung__emas',Q[:1],n,.0030,.0022)
# ================= visor setengah: dua sisi menyatu di samping, satu celah mata =================
WV=W(100); AS=.40; yt=lambda a:.066-.022*ab(a)**1.6+.008*np.exp(-ab(a)/.10); yb=lambda a:-.054+.046*ab(a)**2.4-.010*np.exp(-ab(a)/.12)
moncong=lambda t,y:.0165*np.exp(-(wr(t)/.62)**2)*np.exp(-((y+.022)/.050)**2)+.0050*np.exp(-ab(t)/.05)*ss((.075-y)/.03)
RV=lambda t,y:rs(t,np.maximum(y,-.012))+.0055+moncong(t,y)
bk=lambda a,g:g*np.clip(1-(ab(a)/AS)**6,0,1)**.5
def Fv(y0,y1,bibir=0.): 
    def F(a,b): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); t=WV*a; ya,yz=y0(a),y1(a); y=ya+(yz-ya)*(b+1)/2; return titik_(t,RV(t,y)+(bibir*np.exp(-(1+b)/.10)*np.clip(1-(ab(a)/AS)**6,0,1) if bibir else 0),y)
    return F
tg=lambda a:-.001+.018*np.clip((ab(a)-AS)/(1-AS),0,1)**1.3
usv=np.sort(np.r_[rapat(41,.2),-AS,AS,-.98*AS,.98*AS,-.94*AS,.94*AS]); GA=pelat(K,'kabuto_visor',Fv(lambda a:tg(a)+bk(a,.0042),yt,.0030),rh,0.,None,sd=(.03,.0),pk=6,us=usv,nv=15,sisi='ak'); GB=pelat(K,'kabuto_visor',Fv(yb,lambda a:tg(a)-bk(a,.0042)),rh,0.,None,sd=(.03,.0),pk=6,us=usv,nv=17,sisi='bk')
for s in(1,-1): v=np.linspace(-1,1,24); L_=GA(0*v+s,v); K.pipa('kabuto_visor__baja',np.vstack([GB(0*v+s,v),L_[1:]]),.0010,ns=4)
x=np.linspace(-AS,AS,60); [K.pipa('kabuto_visor__baja',jarak_(G(x,0*x+b),.008)(G(x,0*x+b)),.0009,ns=4) for G,b in((GA,-1),(GB,1))]
tepi_pelat(K,'kabuto_visor',GA,rh,'atas',r=.0028,jambul=.0060); tepi_pelat(K,'kabuto_visor',GB,rh,'bawah',r=.0026,jambul=.0054)
v=np.linspace(-.86,.86,15); paku_garis(K,'kabuto_visor',GB,rh,v,0*v-.52,.0030,.0022)
for s in(1,-1):      # poros berhias mawar
    t0,y0=s*W(90),.018; P0=titik_(np.array(t0),RV(np.array(t0),np.array(y0)),np.array(y0)); nx=u_(P0*[1,0,1]); ux=np.array([0,1.,0]); wx=np.cross(nx,ux); ke=lambda q:P0+np.asarray(q)[...,:1]*wx+np.asarray(q)[...,1:2]*ux+np.asarray(q)[...,2:]*nx; f=np.linspace(0,2*np.pi,49)[:-1]; rm=.0135+.0022*np.cos(8*f); keping(K,'kabuto_visor__emas',np.stack([rm*np.cos(f),rm*np.sin(f)],1),-.0040,.0016,ke,.0005); paku(K,'kabuto_visor__baja',P0[None]+nx*.0014,nx[None],.0062,.0050)
# ================= lapisan dalam dan tali =================
F0=Skull(-.0085)
def Fl(a,b): b=np.asarray(b,float); return F0(a,b*.93+.07)
kulit_(Fl,'kabuto_dalam__lapis',45,9)
vk=np.asarray(MANEKIN['manekin'][0]); vk=vk[(ab(vk[:,0])<.10)&(vk[:,1]>-.17)&(vk[:,1]<.09)]
def rk(t,y,l=.012,o=0.): d=np.array([np.sin(t),0,np.cos(t)]); w=vk[ab(vk[:,1]-y)<l]-[0,0,o]; r=np.hypot(w[:,0],w[:,2]); g=ab(wr(np.arctan2(w[:,0],w[:,2])-t))<.20; return r[g].max() if g.any() else .06
s=np.linspace(-1,1,41); ty=s*W(88); pt=[]
for q in s: th=q*np.pi*.5; y=-.118+.070*ab(q)**1.5; z=.028+.010*(1-ab(q)); r_=vk[(ab(vk[:,1]-y)<.010)&(ab(vk[:,2]-z)<.016)]; pt.append([np.sin(th)*.068,y,z])
pt=np.array(pt); K.isi('kabuto_tali__kulit',[Sj.pita(pt,np.repeat([[0,0,1.]],41,0),.0020,.0120)])
# ================= pelindung dagu =================
pb=np.load(SINI+'luar_badan.npz'); CZ=float(pb['CZ']); YB=np.linspace(-.36,-.03,111); AB=np.linspace(-np.pi,np.pi,121); A_,Y_=np.meshgrid(AB,YB); yk=[-.36,-.26,-.200,-.170,-.145,-.115,-.080,-.045]
df=PC(yk,[.095,.092,.098,.106,.117,.136,.1415,.1395])(YB)[:,None]; ds=PC(yk,[.09,.086,.084,.081,.081,.086,.0915,.0945])(YB)[:,None]; r1=lonjong(A_,ds,df,ds,2.0); r2=RG((pb['YS'],pb['AL']),pb['R'],bounds_error=False,fill_value=None)(np.stack([np.clip(Y_,pb['YS'][0],-.150),np.mod(A_,2*np.pi)],-1))+.0055; r2=np.where(Y_>-.19,r2-.5*np.clip(Y_+.19,0,.1),r2); kk=.010; hh=np.clip(.5+.5*(r1-r2)/kk,0,1); RB=r2+(r1-r2)*hh+kk*hh*(1-hh); RB=N.gaussian_filter(RB,(2.2,2.5),mode='nearest'); _b=RG((YB,AB),RB,bounds_error=False,fill_value=None)
def Sb(t,y): t,y=np.broadcast_arrays(np.asarray(t,float),np.asarray(y,float)); r=_b(np.stack([np.clip(y,YB[0],YB[-1]),wr(t)],-1)).reshape(t.shape); return np.stack([r*np.sin(t),y,CZ+r*np.cos(t)],-1)
rb=lambda Q:(Q-[0,0,CZ])*[1,0,1]; Fb=lambda w,y0,y1:(lambda a,b:(lambda a,b:Sb(w(a,b)*a,y0(a)+(y1(a)-y0(a))*(b+1)/2))(*np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)))); lun=lambda a,k=.0055:k*np.exp(-ab(a)/.05)
ybw=lambda a:-.300+.112*ab(a)**.80; G2=pelat(K,'dagu',Fb(lambda a,b:W(78),ybw,lambda a:-.134+0*a),rb,.0004,lambda a,b:lun(a)*ss((b+1)/.25)+.0022*alur((b+1)/2*3.2+ab(a)*1.6,.8)*ss((ab(a)-.10)/.1)*ss((.95-ab(a))/.1)*ss((1-ab(b))/.25),49,29); tepi_pelat(K,'dagu',G2,rb,'bawah',r=.0029,jambul=.0060)
yd0=lambda a:-.156+.016*ab(a)**1.5+.0050*np.exp(-ab(ab(a)-.42)/.03)-.005*np.exp(-ab(a)/.05); yd1=lambda a:-.044-.034*np.clip((ab(a)-.45)/.55,0,1)**1.2; G1=pelat(K,'dagu',Fb(lambda a,b:W(106),yd0,yd1),rb,.0030,lambda a,b:lun(a,.0065),53,23,(.02,.02),8,tepi=.0016); tepi_pelat(K,'dagu',G1,rb,'bawah',r=.0024,jambul=.0048)
paku_garis(K,'dagu',G1,rb,np.array([-.80,-.66,.66,.80]),np.full(4,-.72))
ke=di_atas(Sb,0.,-.262,.0060,rb); keping(K,'dagu__baja_gelap',bulatkan(.016,.026,.003,4),0,.0022,ke,.0006); paku(K,'dagu__baja',ke(np.array([[0,0,.0022]])),[[0,.2,1.]],.0062,.0060)
t=np.linspace(W(100),W(260),35); p=[]
for q in t: rr_=max(rk(wr(q),-.104,.016,CZ)+.0030,.050); p.append([rr_*np.sin(q),-.104,CZ+rr_*np.cos(q)])
p=N.gaussian_filter1d(np.array(p),1.5,axis=0,mode='nearest'); 
for i,q in((0,t[0]),(-1,t[-1])): p[i]=Sb(np.array(wr(q)),np.array(-.104))+u_(rb(Sb(np.array(wr(q)),np.array(-.104))))*(-.0010)
p[1]=(p[0]+p[2])/2; p[-2]=(p[-1]+p[-3])/2; K.isi('dagu__kulit',[Sj.pita(p,np.repeat([[0,1.,0]],35,0),.0022,.0090)]); i=8; n=u_(rb(p[i])); wd=u_(np.cross([0,1.,0],n)); q4=bulatkan(.017,.023,.004,4); K.pipa('dagu__emas',p[i]+n*.0026+q4[:,:1]*wd+q4[:,1:2]*[0,1.,0],.0015,True,ns=6)
o=K.hasil(); simpan('kepala.npy',{n:m[:3] for n,m in o.items()}); jumlah(o)
al=np.concatenate([m[0] for n,m in o.items() if 'kabuto_t' in n or 'visor' in n]); print('sallet cm',((al.max(0)-al.min(0))*100).round(1))
for y in(.10,.06,.02,-.02,-.05,-.08,-.11,-.13): print(y,'jarak kepala ke pelat mm',[round((( (rs(W(g),y) if y>-.02 else 0) if y>.0 else float(np.linalg.norm((Sb(W(g),np.array(y))-[0,0,CZ])*[1,0,1])))-rk(W(g),y,.010,0. if y>0 else CZ))*1000) for g in(0,45,90)])
