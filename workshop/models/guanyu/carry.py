# sabuk berkait perunggu, pita ungu dan cap, pedang bergagang cincin (環首刀, 111,5 cm), tombak (矛, 2,6 m) -> bawaan.npy
from toolkit import *
W=np.radians; K=Kaku(); q=np.load(SINI+'luar_zirah.npz'); lo,h=q['lo'],float(q['h']); KB=Kulit(q['bz'],lo,h); D=muat('badan.npy'); CZ=-.015; OS=.0098; YS=-.588
def balok(kk,nm,y,w,t,pang=3.,z=0.):      # balok berpenampang superelips sepanjang y, ujungnya tertutup
    a=np.linspace(0,2*np.pi,25)[:-1]; y,w,t=[np.broadcast_to(np.asarray(v,float),np.shape(y)).astype(float) for v in(y,w,t)]; sq=lambda v:np.sign(v)*np.abs(v)**(2/pang); S=np.stack([w[:,None]*sq(np.cos(a)),np.repeat(y[:,None],24,1),z+t[:,None]*sq(np.sin(a))],-1); S=np.concatenate([0*S[:1]+S[:1].mean(1,keepdims=True),S,0*S[-1:]+S[-1:].mean(1,keepdims=True)]); m=kisi(S,True); ct=S.mean(1,keepdims=True); m=m if ((m[0].reshape(S.shape)-ct)*m[1].reshape(S.shape))[1:-1].sum()>0 else (m[0],-m[1],m[2][:,::-1]); kk.tambah(nm,m)
def ring(y,off,n=145): a=np.linspace(0,2*np.pi,n); d=np.stack([np.sin(a),0*a,np.cos(a)],-1); c=np.array([0,y,CZ]); p=c+d*radius(q['bz'],lo,h,np.broadcast_to(c,d.shape),d,.42)[:,None]; r=np.linalg.norm((p-c)[:,[0,2]],axis=1); r=np.maximum(N.gaussian_filter1d(r,3,mode='wrap'),r-.001)+off; return a,r
A0,R0=ring(YS,OS)
def Sb(t,v,o=0.): t,v=np.broadcast_arrays(np.asarray(t,float),np.asarray(v,float)); r=np.interp(np.mod(t,2*np.pi),A0,R0)+o; return np.stack([r*np.sin(t),YS+.0155*v+0*t,CZ+r*np.cos(t)],-1)
luar=lambda Q:(Q-[0,0,CZ])*[1,0,1]; TT=np.linspace(0,2*np.pi,121); K.lembar('sabuk__kulit_sabuk',Sb,TT,np.linspace(-1,1,5),0.,.0036,luar)
S2=lambda t,v:Sb(t,v,.0038+.0*t); K.lembar('sabuk__kulit_sabuk',S2,np.linspace(-W(28),W(9),17),np.linspace(-.96,.96,5),0.,.0030,luar)      # ujung sabuk menindih
# kait sabuk perunggu: batang melengkung, kepala kait, dan kancing di belakang
c=Sb(0.,0.,.0100); s=np.linspace(-.046,.040,22); t=(s-s[0])/(s[-1]-s[0]); z=lambda x:np.array([Sb(np.arcsin(np.clip(a/.13,-1,1)),0.)[2] for a in np.atleast_1d(x)])
P_=np.stack([s,YS+0*s,z(s)+.0100+.0042*np.sin(np.pi*t)],1); K.pipa('sabuk__perunggu',P_,np.interp(t,[0,.12,.45,.8,1],[.0066,.0092,.0060,.0040,.0034]),ns=12); e=P_[-1]; K.pipa('sabuk__perunggu',np.array([e,e+[.005,0,.001],e+[.007,0,-.0020],e+[.003,0,-.0050]]),[.0034,.0034,.0036,.0040],ns=10); K.bola('sabuk__perunggu',P_[0]+[0,0,.001],.0088,(1,1,.8),2); K.bola('sabuk__perunggu',P_[9]-[0,0,.0062],.0085,(1,1,.5),1)
for t in W(np.array([40,70,105,140,180,220,255,290,320])): K.bola('sabuk__perunggu',Sb(t,0.,.0040),.0050,(1,1,.9),1)
# pita ungu dan cap emas di pinggang kanan pemakai
t0=-W(40); rg=lambda x,y:None
def jatuh(t,y0,y1,off,n=16): y=np.linspace(y0,y1,n); p=np.array([[np.sin(t)*.05,b,CZ+np.cos(t)*.05] for b in y]); d=np.array([np.sin(t),0,np.cos(t)]); r=radius(q['bz'],lo,h,p,np.broadcast_to(d,p.shape),.34); r=np.maximum.accumulate(r); return p+d*(r+off)[:,None]
for i,(dt,y1,of) in enumerate(((-.055,-.840,.0125),(.055,-.872,.0110),(0,-.790,.0160))):
    p=jatuh(t0+dt,YS+.012,y1,of,20); p[:2]=np.array([Sb(t0+dt,-.2,.0055),Sb(t0+dt,-1.05,.0060)])+0; p=N.gaussian_filter1d(p,.8,axis=0,mode='nearest'); x=np.array([np.cos(t0),0,-np.sin(t0)]); L_=np.repeat(x[None],len(p),0)+.12*np.sin(np.linspace(0,5,len(p))+i)[:,None]*np.array([np.sin(t0),0,np.cos(t0)]); K.isi('sabuk__pita_ungu',[Sj.pita(p,L_,.0018,.0150 if i<2 else .0110)])
p=np.array([Sb(t0+a,b_,o_) for a,b_,o_ in((-.12,0,.0040),(-.06,1.2,.0060),(.06,1.2,.0060),(.12,0,.0040),(.06,-1.2,.0065),(-.06,-1.2,.0065))]); K.pipa('sabuk__pita_ungu',p,.0052,True,ns=7)
n_=np.array([np.sin(t0),0,np.cos(t0)]); x=np.array([np.cos(t0),0,-np.sin(t0)]); c=jatuh(t0,YS-.02,-.806,.0215,12)[-1]; R=np.stack([x,[0,1,0],n_],1); KC=Kaku(); balok(KC,'sabuk__emas',np.array([-.0055,-.0045,.0045,.0055]),np.array([.0108,.0118,.0118,.0108]),np.array([.0108,.0118,.0118,.0108]),8.)
for n,m in KC.hasil().items(): K.tambah(n,(m[0]@R.T+c,m[1]@R.T,m[2]))
K.bola('sabuk__emas',c+np.array([0,.0095,0]),.0078,(1.0,.62,1.2),2); K.bola('sabuk__emas',c+np.array([0,.0105,0])+n_*.0095,.0032,(1,1,1),1); K.pipa('sabuk__pita_ungu',np.array([c+[0,.008,0],c+[0,.0160,0]+n_*-.002,jatuh(t0,YS-.02,-.785,.0165,12)[-1]]),.0026,ns=6)
# ================= pedang lurus bergagang cincin =================
KP=Kaku(); LB_,LG=.905,.165; PJ=LB_+LG+.045      # bilah, gagang, cincin: seluruhnya 111,5 cm
balok(KP,'golok__lak_hitam',np.r_[-.002,0,.010,np.linspace(.05,LB_-.02,8),LB_+.010,LB_+.018],np.r_[.0190,.0205,.0205,np.full(8,.0196),.0186,.0150],np.r_[.0095,.0110,.0110,np.full(8,.0104),.0096,.0070],2.6)      # sarung kayu berlak
for y0,y1,b in((.0,.030,'perunggu'),(LB_-.030,LB_+.0195,'perunggu')): balok(KP,'golok__'+b,np.array([y0,y0+.0012,y1-.0012,y1]),np.array([.0204,.0216,.0214,.0200])-(.0010 if y0>.5 else 0),np.array([.0108,.0121,.0119,.0106]),2.6)
for y in(.095,.260): balok(KP,'golok__lak_merah',np.array([y-.007,y-.006,y+.006,y+.007]),np.array([.0196,.0212,.0212,.0196]),np.array([.0104,.0120,.0120,.0104]),2.6)
balok(KP,'golok__besi_gelap',np.array([-.004,-.0035,-.0005,0.]),np.array([.0150,.0165,.0165,.0150]),np.array([.0070,.0085,.0085,.0070]),2.6)
yg=np.linspace(-LG,-.004,60); balok(KP,'golok__benang',yg,.0132+.0007*np.sin(yg*2*np.pi/.0052),.0080+.0007*np.sin(yg*2*np.pi/.0052),2.4)
a=np.linspace(0,2*np.pi,33)[:-1]; KP.pipa('golok__besi_gelap',np.stack([.0225*np.cos(a),-LG-.0205+.0205*np.sin(a),0*a],-1),.0045,True,ns=9)
balok(KP,'golok__perunggu',np.array([.130,.131,.199,.200]),np.array([.0070,.0085,.0085,.0070]),np.array([.0018,.0030,.0030,.0018]),4.,.0190)
for y in(.133,.197): balok(KP,'golok__perunggu',np.array([y-.004,y-.0035,y+.0035,y+.004]),np.full(4,.0080),np.full(4,.0055),4.,.0140)      # pengait sarung (璏) tempat sabuk lewat
G=KP.hasil(); A=np.concatenate([titik_permukaan(m[0],m[2],.006) for m in G.values()]); kn=muat('kain.npy'); tahan=np.concatenate([titik_permukaan(X[n][0],X[n][2],.006) for X in(D,kn) for n in X if n.startswith(('zirah','jubah','celana','pembebat','sepatu'))]); ln=(tahan[:,0]>.21)&(tahan[:,1]>-.86)&(tahan[:,1]<-.2); kt=cKDTree(tahan[(tahan[:,0]>0)&~ln]); best=None
v=MANEKIN['manekin'][0]; v2=np.concatenate([v[(v[:,0]>.20)&(v[:,1]<-.25)],kn['jubah__kain_jubah'][0][kn['jubah__kain_jubah'][0][:,0]>.21],MANEKIN['tangan'][0][MANEKIN['tangan'][0][:,0]>0]]); v2=v2[v2[:,1]>-1.0]; f1=u_(P['hand']-P['elbow']); pr=(v2-P['elbow'])@f1; Rs,Rk_=sumbu([0,0,1],16),sumbu([0,0,1],-8); bw=np.clip(pr/.04+.5,0,1)[:,None]; u0=v2-P['elbow']; u0=(u0@Rk_.T*bw+u0*(1-bw)+P['elbow']-P['shoulder'])@Rs.T+P['shoulder']; ka=cKDTree(u0)
for yaw in(-12,-6,0,6):
    for pit in(42,50,56,62,68):
        dr=np.array([np.sin(W(yaw))*np.cos(W(pit)),-np.sin(W(pit)),-np.cos(W(yaw))*np.cos(W(pit))]); up=u_(np.array([0,1.,0])-dr*dr[1]); R=np.stack([up,dr,np.cross(up,dr)],1)
        for zz in(-.03,.0,.03):
            for x in np.arange(.150,.300,.004):
                T_=np.array([x,YS,zz])-R@np.array([0,.165,0]); Q=A@R.T+T_; d,_=kt.query(Q,distance_upper_bound=.05)
                if d.min()>.0045: break
            else: continue
            dl=np.minimum(ka.query(Q,distance_upper_bound=.2)[0],.2).min(); low=Q[:,1].min(); n_=x+max(0,.010-dl)*25+max(0,yF+.10-low)*5+abs(pit-56)*.0008+abs(zz)*.1+abs(yaw)*.0006
            if best is None or n_<best[0]: best=(n_,yaw,pit,zz,x,R,T_,dl,low)
_,yaw,pit,zz,x,Rt,Tt,dl,low=best; print('golok yaw',yaw,'miring',pit,'z',zz,'x',round(x,3),'jarak lengan mm',round(dl*1000,1),'ujung y',round(low,3))
for n,m in G.items(): K.tambah(n,(m[0]@Rt.T+Tt,m[1]@Rt.T,m[2]))
bl=np.concatenate([D['zirah__sisik'][0]]); 
for y in(.136,.194):          # dua tali kulit dari pengait ke sabuk
    p1=Rt@np.array([.0215,y,0])+Tt; t_=np.arctan2(p1[0],p1[2]-CZ); p0=Sb(t_,-.3,.0050); p2=Sb(t_,1.,.0050); mid=(p0+p1)/2+u_(luar(p1))*.004; K.pipa('golok__tali_kulit',Cs([0,1,2],np.array([p0,mid,p1]))(np.linspace(0,2,12)),.0032,ns=6)
    a=np.linspace(0,2*np.pi,21)[:-1]; K.pipa('golok__tali_kulit',np.stack([.0212*np.cos(a),y+0*a,.0170*np.sin(a)],-1)@Rt.T+Tt,.0028,True,ns=6); K.bola('golok__tali_kulit',p0,.0052,(1,1,1),1)
# ================= tombak: ujung besi bersoket 32 cm, gagang kayu, seluruhnya 2,6 m =================
KS=Kaku(); LT,LM=2.60,.32; G1=LT-LM+.075; rg=.0128
def bubut(nm,y,r,ns=20): y,r=np.asarray(y,float),np.asarray(r,float); a=np.linspace(0,2*np.pi,ns+1); S=np.stack([r[:,None]*np.cos(a),np.repeat(y[:,None],ns+1,1),r[:,None]*np.sin(a)],-1); m=kisi(S); KS.tambah(nm,m if (m[1]*(m[0]*[1,0,1])).sum()>0 else (m[0],-m[1],m[2][:,::-1]))
bubut('tombak__lak_merah',np.linspace(.10,G1,30),np.full(30,rg)); y=[0,.0005,.020,.110,.118,.1185]; bubut('tombak__besi_gelap',y,[.0001,.0040,.0085,.0152,.0152,.0126]); ys0=LT-LM; bubut('tombak__besi_gelap',[ys0,ys0+.0005,ys0+.012,ys0+.0125,ys0+.070,ys0+.115,ys0+.120],[.0126,.0158,.0158,.0146,.0128,.0088,.0050])
t=np.r_[np.linspace(0,.85,26),np.linspace(.85,1,10)[1:]]; yb=ys0+.100; bl_=LT-yb; w=Cs(np.linspace(0,1,9),[.0065,.0125,.0168,.0178,.0168,.0148,.0118,.0072,.0002])(t); w=np.clip(w,.0002,1); th=.0062*np.clip(w/.0150,.03,1)**.6; u=np.linspace(-1,1,15)
for sisi in(1,-1): zc=sisi*(th[:,None]*(.12+.88*(1-np.abs(u))**.8)*(np.abs(u)<.999)); S=np.stack([w[:,None]*u,np.repeat((yb+bl_*t)[:,None],15,1),zc],-1); m=kisi(S); KS.tambah('tombak__baja',m if m[1][:,2].sum()*sisi>0 else (m[0],-m[1],m[2][:,::-1]))
rng=np.random.default_rng(6); yr=ys0-.004; bubut('tombak__benang',np.linspace(yr-.030,yr+.002,22),rg+.0022+.0009*np.sin(np.linspace(0,12*np.pi,22)))
for i in range(120):          # rumbai bulu putih di pangkal ujung tombak
    a=rng.uniform(0,2*np.pi); L=rng.uniform(.085,.125); w_=np.linspace(0,1,6); r0=rg+.0010; e=np.array([np.cos(a),0,np.sin(a)]); P_=np.array([0,yr-.006,0])+e*(r0+.020*np.sin(np.pi*np.minimum(w_*1.1,1))*rng.uniform(.5,1.2)+.007*w_)[:,None]+np.stack([0*w_,.004*np.sin(np.pi*w_)-L*w_**1.25,0*w_],1); KS.pipa('tombak__bulu_putih',P_,np.interp(w_,[0,.25,.8,1],[.0020,.0030,.0022,.0004]),ns=3)
o={n:m[:3] for n,m in K.hasil().items()}|{n:m[:3] for n,m in KS.hasil().items()}; simpan('bawaan.npy',o); jumlah(o)
