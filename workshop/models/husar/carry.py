# pedang lengkung Hungaria-Polandia (ruang sendiri: sumbu gagang = y, bilah ke atas, mata ke +x, titik nol di tempat tangan kanan) -> pedang.npy; sabuk dan sarung pedang di pinggul kiri -> sarung.npy
from fluting import *
K=Kaku(); YG=.056; LB=.820; SG=.078; lk=lambda s:-SG*(s/LB)**2; ts=lambda s:u_(np.stack([-2*SG*s/LB**2,0*s+1,0*s],-1))
s=np.r_[np.linspace(0,.62,20),np.linspace(.62,LB,22)[1:]]; t=s/LB; w=np.interp(t,[0,.5,.74,.79,.92,1],[.0172,.0155,.0150,.0172,.0145,.0100])*np.sqrt(np.clip(1-np.clip((t-.88)/.12,0,1)**2.1,.0006,1)); tb=np.interp(t,[0,.6,.78,1],[.0034,.0026,.0020,.0010]); T_=ts(s); X_=np.stack([T_[:,1],-T_[:,0],0*s],-1); c=np.stack([lk(s),YG+s,0*s],-1)
u=np.array([-1,-.93,-.80,-.62,-.44,-.26,-.10,.40,1.]); pr=np.array([.70,1.,1.,.55,.95,.55,.95,.62,.03])
for z in(1,-1): S=c[:,None]+X_[:,None]*(w[:,None]*u)[...,None]+np.array([0,0,z])*(tb[:,None]*pr)[...,None]; m=kisi(S); K.tambah('pedang__bilah',m[:3] if m[1][:,2].sum()*z>0 else (m[0],-m[1],m[2][:,::-1]))
q=c-X_*w[:,None]; K.isi('pedang__bilah',[Sj.pita(q,np.repeat([[0,0,1.]],len(s),0),.0006,2*(tb*.70)[:,None])])
# palang tangan panjang dan lurus dengan lidah di tengah
x=np.linspace(-.105,.105,31); r=.0042+.0030*np.exp(-(x/.016)**2)+.0022*(ab_:=np.abs(x)/.105)**6; K.pipa('pedang__besi',np.stack([x,YG-.006+.004*ab_**2,0*x],1),r,ns=9); [K.bola('pedang__besi',[e*.106,YG-.002,0],.0072,(1,1,.9),1) for e in(1,-1)]
for z in(1,-1): keping(K,'pedang__besi',np.array([(-.0045,-.034),(0,-.040),(.0045,-.034),(.0060,-.006),(.0060,.004),(.0045,.030),(0,.038),(-.0045,.030),(-.0060,.004),(-.0060,-.006)]),.0050,.0078,lambda q,z=z:np.stack([q[...,0],YG-.006+q[...,1],z*q[...,2]],-1),.0008)
# gagang berlapis kulit hitam yang menunduk ke depan di ujungnya, dengan topi buah gagang
YK=-.066; y=np.linspace(YK,YG-.010,34); f=(y-YK)/(YG-.010-YK); xg=.012*np.clip(1-f/.55,0,1)**1.8; K.loft('pedang__kulit_hitam',y,xg,.0125+.0024*np.sin(np.pi*np.clip(f*1.05,0,1))+.0003*np.cos((y-YK)*2*np.pi/.0080),(.0125+.0014*np.sin(np.pi*f))*.80,16)
yy=np.linspace(-.024,.010,12); K.loft('pedang__besi',YK+yy,.012+.012*np.clip(-yy/.024,-.4,1),.0160*np.sqrt(np.clip(1-np.clip((-yy-.006)/.018,0,1)**2.4,.02,1)),.0128*np.sqrt(np.clip(1-np.clip((-yy-.006)/.018,0,1)**2.4,.02,1)),16)
G=K.hasil(); al=np.concatenate([m[0] for m in G.values()]); print('pedang cm',round((al[:,1].max()-al[:,1].min())*100,1)); simpan('pedang.npy',{n:m[:3] for n,m in G.items()}); jumlah(G)
# ================= sabuk =================
K=Kaku(); q=np.load(SINI+'luar_rantai.npz'); rt,lo,h=q['rb'],q['lo'],float(q['h']); a=np.linspace(0,2*np.pi,97); yb=lambda a:-.722-.006*np.cos(a)-.012*ss(np.sin(a)); D=np.stack([np.sin(a),0*a,np.cos(a)],1); cz=np.array([0,0,-.012]); r=np.maximum.reduce([radius(rt,lo,h,cz+np.stack([0*a,yb(a)+d,0*a],1),D,.30) for d in(-.012,0,.012)]); r=np.maximum(N.gaussian_filter1d(N.maximum_filter1d(r[:-1],7,mode='wrap'),2.5,mode='wrap'),r[:-1]-.001); r=np.r_[r,r[0]]+.0026; pB=lambda t,o=0.:(lambda rr,t:np.stack([rr*np.sin(t),yb(t),-.012+rr*np.cos(t)],-1))(np.interp(np.mod(t,2*np.pi),a,r)+o,np.asarray(t,float)); K.isi('sabuk__kulit_hitam',[Sj.pita(pB(a),np.repeat([[0,1.,0]],97,0),.0030,.0250)])
n0=np.array([0,0,1.]); P0=pB(np.array(0.)); q4=bulatkan(.040,.036,.006,5); K.pipa('sabuk__emas',P0+n0*.0030+np.c_[q4,0*q4[:,0]],.0024,True,ns=7); K.pipa('sabuk__emas',P0+n0*.0036+np.array([[-.019,0,0],[.020,0,0]]),.0018,ns=6)
for t in np.radians([22,40,58,142,162,182,202,222,300,318,336]):
    ke=di_atas(lambda a,b:pB(a)+np.stack([0*a,b,0*a],-1),t,0.,.0016); f=np.linspace(0,2*np.pi,25)[:-1]; rm=.0098*(1+.13*np.cos(4*f)); keping(K,'sabuk__emas',np.stack([rm*np.cos(f),rm*np.sin(f)],1),0,.0013,ke,.0007); p=ke(np.array([[0,0,.0013],[0,0,.0023]])); paku(K,'sabuk__emas',p[:1],p[1]-p[0],.0040,.0028)
# ================= sarung pedang: kulit hitam, tiga perlengkapan kuningan, menggantung miring ke belakang =================
jk=np.minimum(np.load(SINI+'luar_atas.npz')['bdn'],rt); kk=np.load(SINI+'luar_kaki.npz'); A0=np.array([0,-.770,.045]); dr=u_(np.array([0,-.80,-.60])); eg=np.array([0,-.60,.80])      # eg: arah mata bilah (ke bawah depan)
LS=.860; s=np.linspace(0,LS,60); cy=A0+dr*s[:,None]-eg*(SG*(s/LB)**2)[:,None]; bt=np.zeros(60)
for off in(-.022,0,.022):
    O=cy+eg*off; O=O*[0,1,1]; b1=radius(jk,lo,h,O,np.broadcast_to([1.,0,0],O.shape),.34); b2=radius(kk['sp'],kk['lo'],float(kk['h']),O,np.broadcast_to([1.,0,0],O.shape),.34); bt=np.maximum(bt,np.maximum(np.where(O[:,1]>-1.10,b1,0),b2))
bt[~np.isfinite(bt)]=0; kr=np.linspace(-.25,.25,101); x0=[(bt+.0175-k*s).max() for k in kr]; j=int(np.argmin([x+k*LS*.5 for x,k in zip(x0,kr)])); xs=x0[j]+kr[j]*s; cy[:,0]=xs; print('sarung x',xs[0].round(3),xs[-1].round(3))
Ts=u_(np.gradient(cy,axis=0)); Es=u_(eg-Ts*(Ts@eg)[:,None]); Ns=np.cross(Ts,Es); Ns=Ns*np.sign(Ns[:,:1]); th=np.linspace(0,2*np.pi,19)
def tabung(nm,i0,i1,wd,tk,tutup=True):
    S=cy[i0:i1,None]+(np.cos(th)*np.reshape(wd,(-1,1)))[...,None]*Es[i0:i1,None]+(np.sign(np.sin(th))*np.abs(np.sin(th))**.9*np.reshape(tk,(-1,1)))[...,None]*Ns[i0:i1,None]; 
    if tutup: S=np.concatenate([S[:1]*0+cy[i0],S,S[:1]*0+cy[i1-1]])
    m=mrk(S,S.mean(1,keepdims=True),kisi(S,True)) if False else kisi(S,True); c=S.mean(1,keepdims=True); m=m if ((m[0].reshape(S.shape)-c)*m[1].reshape(S.shape))[2:-2].sum()>0 else (m[0],-m[1],m[2][:,::-1]); K.tambah(nm,m[:3])
wd=np.interp(s,[0,.5,.72,LS],[.0215,.0195,.0200,.0120]); tk=np.interp(s,[0,LS],[.0092,.0060]); tabung('sabuk__kulit_hitam',0,60,wd,tk)
for i0,i1,ex in((0,5,.0016),(11,14,.0018),(26,29,.0018),(49,60,.0014)): tabung('sabuk__emas',i0,i1,wd[i0:i1]+ex,tk[i0:i1]+ex); [K.pipa('sabuk__emas',cy[i]+np.cos(th[:-1])[:,None]*(wd[i]+ex)*Es[i]+np.sin(th[:-1])[:,None]*(tk[i]+ex)*Ns[i],.0016,True,ns=5) for i in(i0+(i0==0),i1-1) if i<59]
for i,t1 in((12,np.radians(72)),(27,np.radians(101))):      # gelang gantungan dan tali ke sabuk
    p=cy[i]-Es[i]*(wd[i]+.0085); aa=np.linspace(0,2*np.pi,19)[:-1]; K.pipa('sabuk__emas',p+.0085*(np.cos(aa)[:,None]*Es[i]+np.sin(aa)[:,None]*Ts[i]),.0017,True,ns=6); e=pB(np.array(t1),.0030); p1=p-Es[i]*.0085; mid=(p1+e)/2+[.012,-.010,0]; L=Cs([0,.5,1],np.array([p1,mid,e]))(np.linspace(0,1,15)); wx=np.repeat(u_(np.cross(e-p1,[1.,0,0]))[None],15,0); K.isi('sabuk__kulit_hitam',[Sj.pita(L,wx,.0026,.0130)]); paku(K,'sabuk__emas',np.array([L[-1]+[.0016,0,0],L[1]+[.0016,0,0]]),[[1.,0,0]],.0042,.0030)
o=K.hasil(); simpan('sarung.npy',{n:m[:3] for n,m in o.items()}); jumlah(o)
