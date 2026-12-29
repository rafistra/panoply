"""armet: batok, penguat dahi, dua pelat pipi, ekor tengkuk, rondel, visor, wrapper, lapik"""
from toolkit import *
k=Kaku(); YE=.030; AXb=.1035
# ---- permukaan berkutub di telinga: u sudut di bidang tengah (0 depan, 90 atas, 180 belakang), w menyamping -90..90 ----
ru=pch(R_([-40,-9,20,45,70,90,115,140,165,180,200]),[.128,.1255,.1235,.1225,.1230,.1235,.1240,.1245,.1245,.1230,.1230])
def Bt(u,w,t=0.,lunas=.0062):
    u,w=np.broadcast_arrays(np.asarray(u,float),np.asarray(w,float)); s,c=np.sin(w),np.cos(w); R=ru(u)+t; ke=lunas*np.exp(-np.abs(s)*AXb/.019)*sm((u-R_(-12))/.5)*sm((R_(196)-u)/.4); r=(R+ke)*np.abs(c)**.93
    return np.stack([(AXb+t)*s,YE+r*np.sin(u),r*np.cos(u)],-1)
lu=lambda p:p-np.array([0,YE-.005,0]); w_=np.concatenate([np.linspace(-87,-24,11),np.linspace(-24,24,13)[1:-1],np.linspace(24,87,11)]); w_=R_(np.sort(np.r_[w_,0.]) if 0 not in w_ else w_)
bawah_u=lambda w:R_(-9+6.5*np.clip(np.abs(w)/R_(84),0,1)**3)
S1=lambda a,w:Bt(bawah_u(w)+(R_(184)-bawah_u(w))*np.asarray(a),w); pelat(k,'kabuto_batok__baja',S1,np.linspace(0,1,32),w_,0.,.0020,lu,'',.0014)
p=S1(0*w_,w_); k.pipa('kabuto_batok__baja',p[1:-1]+u_(lu(p[1:-1]))*.0036,np.interp(np.abs(w_[1:-1]),R_([0,62,84]),[.0028,.0026,.0010]),False,8)
# penguat dahi dengan tepi belakang berlekuk
ur=pch(R_([0,10,24,36,50,62,74,87]),[68,56,50,54,74,108,122,126]); Sr=lambda a,w:Bt(bawah_u(w)+R_(1.5)+(R_(ur(np.abs(w)))-bawah_u(w)-R_(1.5))*np.asarray(a),w,.0,.0066); pelat(k,'kabuto_batok__baja',Sr,np.linspace(0,1,18),w_,.0022,.0017,lu,'b',.0012); paku(k,'kabuto_batok__baja',Sr,[.93,.93,.55,.55],R_([58,-58,42,-42]),.0040,lu,.0030)
# ---- pelat pipi: irisan mendatar ----
yv=[-.160,-.146,-.132,-.118,-.105,-.080,-.040,0,.030,.050]; ca=pch(yv,[.103,.090,.0775,.0745,.0765,.084,.0955,.1035,.1055,.1045]); cf=pch(yv,[.111,.106,.107,.107,.114,.121,.124,.1255,.127,.124]); cb=pch(yv,[.100,.092,.086,.085,.089,.098,.111,.120,.1245,.1225])
def Pi(t,y,o=0.):
    t,y=np.broadcast_arrays(np.asarray(t,float),np.asarray(y,float)); s,c=np.sin(t),np.cos(t); a=ca(y)+o; z=np.where(c>0,cf(y),cb(y))+o; r=1/np.sqrt((s/a)**2+(c/z)**2); r=r+.004*np.exp(-np.abs(t)/.10)*sm((-.03-y)/.05)*sm((y+.125)/.03); return np.stack([r*s,y,r*c],-1)
lp=lambda p:p*[1,0,1]
buk=lambda y:R_(np.interp(y,[-.090,-.078,-.066,-.050,-.030,.060],[0,6,18,31,39,44])); buk_=lambda y:np.where(np.asarray(y)<-.0905,0,buk(y)); ybw=lambda t:-.1185-.006*np.cos(t); yat=lambda t:.036-.008*np.cos(t)
yvv=np.linspace(-.118,.05,60); bg=g1(buk(yvv),2.); bukh=lambda y:np.interp(y,yvv,bg)
for s,nm in((1,'kabuto_pipiki'),(-1,'kabuto_pipika')):
    def Sc(a,b,s=s):
        a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); t1=R_(173.5); y=-.122+(.046+.122)*b; t0=bukh(y)-(R_(3.5) if s<0 else R_(-.5))*(y<-.079); t=t0+(t1-t0)*a; y=-.122-.006*np.cos(t)+(yat(t)+.122+.006*np.cos(t))*b; return Pi(s*t,y,-.0066*sm((R_(84)-t)/R_(22))*sm((y-.004)/.016))
    o=.0024 if s>0 else .0040; av=np.concatenate([np.linspace(0,.15,5),np.linspace(.15,1,18)[1:]]); pelat(k,nm+'__baja',Sc,av,np.linspace(0,1,20),(lambda v_,o=o:0*v_+.0024),.0018,lp,'b',.0013)
    p=Sc(0*yvv,np.linspace(.0,1,60)); k.pipa(nm+'__baja',renggang(p+u_(lp(p))*.0034),.0016,False,6)
    p=Sc(np.linspace(.37,1,30),1+np.zeros(30)); k.pipa(nm+'__baja',renggang(p+u_(lp(p))*.0034),.0014,False,6)
    def Sn(a,b,s=s): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); t=R_(2)+a*R_(170); y=-.111-.006*np.cos(t)+(-.0375-.006*np.cos(t))*b; return Pi(s*t,y,.0012)
    pelat(k,nm+'__baja',Sn,np.linspace(0,1,22),np.linspace(0,1,6),.0030,.0015,lp,'cd',.0017); paku(k,nm+'__kuningan',Sn,[.06,.28,.50,.72,.94],[.30]*5,.0045,lp,.0042); paku(k,nm+'__baja',Sc,[.42,.49],[.80,.80],.0042,lp,.0030)
    # engsel kecil di bawah batok
# ekor batok di tengkuk
St=lambda a,b:Pi(np.pi+R_(11.5)*np.asarray(a),.036+(-.145-.036)*np.asarray(b),-.0004); pelat(k,'kabuto_batok__baja',St,np.linspace(-1,1,9),np.linspace(0,1,24),0.,.0018,lp,'d',.0015)
# ---- rondel di tengkuk ----
yr=-.088; zr=-float(cb(yr)); k.pipa('kabuto_rondel__baja',np.array([[0,yr,zr+.004],[0,yr,zr-.016],[0,yr,zr-.034]]),.0040,False,10); a=np.arange(48)*2*np.pi/48; rr=np.array([.0005,.006,.014,.026,.038,.0415,.0425,.0415,.038,.026,.012,.0005]); zz=np.array([-.0025,-.0022,-.0010,.0012,.0050,.0066,.0078,.0086,.0076,.0036,.0010,.0002]); G=np.stack([rr[:,None]*np.cos(a),yr+rr[:,None]*np.sin(a),zr-.0345+np.repeat(zz[:,None],48,1)*-1*-1-.0],-1); m=kisi(G,True); c=np.array([0,yr,zr-.0345+.003]); m=m if (m[1]*(m[0]-c)*[1,1,3]).sum()>0 else (m[0],-m[1],m[2][:,::-1]); k.tambah('kabuto_rondel__baja',m); kepala(k,'kabuto_rondel__kuningan',np.array([0,yr,zr-.0368]),np.array([0,0,-1.]),.0055,.5,10)
def cakram(k_,nm,c,s,r,t):   # cakram tipis bertepi bulat, menghadap samping
    a=np.arange(36)*2*np.pi/36; rr=np.array([1e-4,.55*r,.86*r,r,r,.86*r]); xx=np.array([t*1.15,t*1.05,t*.95,t*.45,0,-.0004]); G=np.stack([s*np.repeat(xx[:,None],36,1),rr[:,None]*np.cos(a),rr[:,None]*np.sin(a)],-1)+c; m=kisi(G,True); q=m[0]-c-np.array([s*t*.3,0,0]); k_.tambah(nm,m if (m[1]*q*[8,1,1]).sum()>0 else (m[0],-m[1],m[2][:,::-1]))
# ---- visor ----
pv=np.array([[.1325,-.0075],[.1420,-.0110],[.1500,-.0200],[.1940,-.0520],[.1980,-.0570],[.1900,-.0670],[.1560,-.1010],[.1430,-.1130]]); uu=np.arctan2(pv[:,1]-YE,pv[:,0]); Rr=np.hypot(pv[:,1]-YE,pv[:,0]); o_=np.argsort(uu); ug=np.linspace(uu.min(),uu.max(),200); ls=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(pv,axis=0),axis=1))]); ls/=ls[-1]
prof=np.stack([np.interp(np.linspace(0,1,240),ls,pv[:,i]) for i in(0,1)],1); prof=g1(prof,3.,0); prof[0],prof[-1]=pv[0],pv[-1]; pz,py=Pc(np.linspace(0,1,240),prof[:,0]),Pc(np.linspace(0,1,240),prof[:,1])
def Vs(b,w):   # b 0 = bibir atas (celah lihat), 1 = dagu
    b,w=np.broadcast_arrays(np.asarray(b,float),np.asarray(w,float)); aw_=np.abs(w); s,c=np.sin(aw_),np.cos(aw_); L=R_(87)
    zc,yc=pz(np.clip(b,0,1)),py(np.clip(b,0,1)); lancip=.36*np.exp(-((b-.55)/.33)**2)+.10; g_=(1-lancip)*c+lancip*(1-s); x=.1130*s*(1-.035*np.sin(np.clip(b,0,1)*np.pi)*np.sin(2*aw_)); 
    za,ya=zc,yc-YE
    kr=.15*sm((R_(90)-aw_)/R_(9)); f=g_; return np.stack([np.sign(w)*x,YE+ya*f,za*f],-1)
wv=R_(np.concatenate([np.linspace(-86,-18,20),np.linspace(-18,18,11)[1:-1],np.linspace(18,86,20)])); bv=np.unique(np.concatenate([np.linspace(0,1,26),[.5,.52,.54]])); lv=lambda p:p-np.array([0,-.03,.02]); pelat(k,'kabuto_visor__baja',Vs,bv,wv,.0010,.0019,lv,'b',.0016)
ww=R_(np.concatenate([np.linspace(-78,-18,16),np.linspace(-18,18,11)[1:-1],np.linspace(18,78,16)])); p=Vs(0*ww,ww); k.pipa('kabuto_visor__baja',p+[0,.0010,.0012],np.interp(np.abs(ww),R_([0,45,78]),[.0030,.0030,.0008]),False,8); p=Vs(0*wv,wv); k.pipa('kabuto_visor__baja',renggang(p+u_(lv(p))*.0014),.0016,False,6)
for s in(-1,1):   # poros
    c=np.array([s*.1160,YE+.001,.004]); k.pipa('kabuto_visor__baja',np.array([[s*.101,YE+.001,.004],[s*.1165,YE+.001,.004]]),.0080,False,12); cakram(k,'kabuto_visor__baja',c+[s*-.0012,0,0],s,.0185,.0034); kepala(k,'kabuto_visor__kuningan',c+[s*.0020,0,0],np.array([s,0,0.]),.0075,.45,16)
c=Vs(np.array(.62),np.array(R_(-26.))); n=nrm(Vs,np.array([.62]),np.array([R_(-26.)]),lv)[0]; k.pipa('kabuto_visor__baja',np.stack([c+n*.001,c+n*.020+[0,-.004,0]]),np.array([.0024,.0018]),False,8); k.bola('kabuto_visor__baja',c+n*.021+[0,-.0042,0],.0038,sub=2)
# ---- wrapper: pelat tambahan muka bawah sampai atas dada ----
yw=[-.235,-.200,-.165,-.140,-.122,-.105,-.080,-.050,-.020,.01]; wa_=pch(yw,[.126,.118,.107,.0965,.0935,.0965,.1035,.1115,.1165,.118]); wf=pch(yw,[.137,.133,.130,.132,.140,.153,.177,.194,.198,.198])
def Wr(t,y,o=0.):
    t,y=np.broadcast_arrays(np.asarray(t,float),np.asarray(y,float)); s,c=np.abs(np.sin(t)),np.abs(np.cos(t)); a=wa_(y)+o; z=np.where(np.cos(t)>0,wf(y),wa_(y)*1.02)+o; r=1/np.sqrt((s/a)**2+(c/z)**2); l=.42*sm((y+.150)/.045)*(np.cos(t)>0); r2=1/(s/a+c/z); r=r*(1-l)+np.minimum(r,r2*1.10)*l; r=r+.0030*np.exp(-np.abs(t)/.09); return np.stack([r*np.sin(t),y,r*np.cos(t)],-1)
ytp=lambda t:-.079+.050*sm((np.abs(t)-.35)/1.15); A_=R_(101)
def Sw1(a,b): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); t=a*A_*(1-.03*(2*b-1)**6); y1=-.139-.004*np.cos(t); return Wr(t,ytp(t)+(y1-ytp(t))*b)
ua=np.concatenate([np.linspace(-1,-.16,13),np.linspace(-.16,.16,9)[1:-1],np.linspace(.16,1,13)]); pelat(k,'kabuto_wrapper__baja',Sw1,ua,np.linspace(0,1,12),0.,.0021,lp,'cab',.0021)
def Sw2(a,b): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); t=a*R_(84); y0=-.131-.004*np.cos(t); y1=-.158-.072*np.cos(np.clip(t*1.07,-1.57,1.57))**1.5; return Wr(t,y0+(y1-y0)*b,.0002)
pelat(k,'kabuto_wrapper__baja',Sw2,ua,np.linspace(0,1,11),.0023,.0018,lp,'cabd',.0019); paku(k,'kabuto_wrapper__kuningan',Sw2,[-.80,-.4,.4,.80],[.13]*4,.0041,lp,.0038); paku(k,'kabuto_wrapper__kuningan',Sw1,[-.92,-.92,.92,.92],[.24,.80,.24,.80],.0021,lp,.0034)
for y in(-.052,-.106):   # tali wrapper melingkari tengkuk
    t=np.linspace(A_*.93,2*np.pi-A_*.93,60); yy=y+(yr+.012*np.sign(y+.08)-y)*np.sin((t-t[0])/(t[-1]-t[0])*np.pi)**2; q0=Pi(t,yy,.0092); q1_=Wr(t,yy,.0002); r0,r1=np.linalg.norm(q0*[1,0,1],axis=1),np.linalg.norm(q1_*[1,0,1],axis=1); d_=np.minimum(t-t[0],t[-1]-t); rw=np.where(d_<A_*.09,r1-.0014,r0); r_=g1(np.where(d_<A_*.075,r1-.0014,r0),2.2); q=np.stack([r_*np.sin(t),yy,r_*np.cos(t)],1); n=u_(q*[1,0,1]); tali(k,'kabuto_wrapper__tali',q,n,.0085,.0026); e=48; gesper(k,'kabuto_wrapper__kuningan',q[e]+n[e]*.0020,n[e],q[e+1]-q[e-1],.0118,.0085); 
# ---- lapik linen berisi di dalam batok ----
Lk=lambda u,w:Bt(u,w,-.0075+.0016*np.abs(np.sin(np.asarray(w)*8))-.0,0.)*[1,1,1]; pelat(k,'kabuto_lapik__linen',Lk,np.linspace(R_(2),R_(186),18),R_(np.linspace(-86,86,33)),-.003,.0035,lu,'',.001); p=Lk(R_(2)+0*w_,w_); k.pipa('kabuto_lapik__linen',p,.0040)
simpan('helm',k)
