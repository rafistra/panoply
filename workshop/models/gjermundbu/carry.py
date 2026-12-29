# sabuk, pedang Petersen tipe S dalam sarung, kapak di sabuk, tombak, dan perisai bundar (ruang sendiri) -> bawaan.npy, perisai.npy
from toolkit import *
W=np.radians; K=Kaku(); q=np.load(SINI+'luar_atas.npz'); lo,h=q['lo'],float(q['h']); CZ=-.015; YS=-.590; mrk=lambda S,ct,m:m if ((m[0].reshape(S.shape)-ct)*m[1].reshape(S.shape))[1:-1].sum()>0 else (m[0],-m[1],m[2][:,::-1])
def balok(kk,nm,y,w,t,pang=3.,z=0.,x=0.,uv=None,nn=24):      # balok berpenampang superelips sepanjang y, ujungnya tertutup
    a=np.linspace(0,2*np.pi,nn+1)[:-1]; y,w,t,x,z=[np.broadcast_to(np.asarray(v,float),np.shape(y)).astype(float) for v in(y,w,t,x,z)]; sq=lambda v:np.sign(v)*np.abs(v)**(2/pang); S=np.stack([x[:,None]+w[:,None]*sq(np.cos(a)),np.repeat(y[:,None],nn,1),z[:,None]+t[:,None]*sq(np.sin(a))],-1); S=np.concatenate([0*S[:1]+S[:1].mean(1,keepdims=True),S,0*S[-1:]+S[-1:].mean(1,keepdims=True)]); m=mrk(S,S.mean(1,keepdims=True),kisi(S,True)); kk.tambah(nm,m[:3]+((uv(m[0]),) if uv else ()))
def putar(m,R,T=0.): return (np.asarray(m[0])@R.T+T,np.asarray(m[1])@R.T)+tuple(m[2:])
# ================= sabuk =================
def ring(y,off,n=145): a=np.linspace(0,2*np.pi,n); d=np.stack([np.sin(a),0*a,np.cos(a)],-1); c=np.array([0,y,CZ]); r=radius(np.minimum(q['bz'],.2),lo,h,np.broadcast_to(c,d.shape),d,.42); r[-1]=r[0]; r=np.r_[np.maximum(N.gaussian_filter1d(r[:-1],3,mode='wrap'),r[:-1]-.001),0]; r[-1]=r[0]; return a,r+off
RR=[ring(YS+.0125*v,.0014) for v in np.linspace(-1,1,5)]; A0=RR[0][0]; R0=np.max([r for _,r in RR],0)
def Sb(t,v,o=0.): t,v=np.broadcast_arrays(np.asarray(t,float),np.asarray(v,float)); r=np.interp(np.mod(t,2*np.pi),A0,R0)+o; return np.stack([r*np.sin(t),YS+.0125*v+0*t,CZ+r*np.cos(t)],-1)
luar=lambda Q:(Q-[0,0,CZ])*[1,0,1]; K.lembar('sabuk__kulit_sabuk',Sb,np.linspace(0,2*np.pi,121),np.linspace(-1,1,5),0.,.0034,luar); K.lembar('sabuk__kulit_sabuk',lambda t,v:Sb(t,v,.0036),np.linspace(-W(26),W(2),15),np.linspace(-.94,.94,5),0.,.0028,luar)
p=np.array([Sb(a,b_,.0072) for a,b_ in((.10,-1.12),(.10,0),(.10,1.12),(.05,1.42),(-.045,1.30),(-.045,0),(-.045,-1.30),(.05,-1.42))]); K.pipa('sabuk__perunggu',Cs(np.arange(9),np.vstack([p,p[:1]]),bc_type='periodic')(np.linspace(0,8,41)[:-1]),.0026,True,ns=8); K.pipa('sabuk__perunggu',np.array([Sb(a,0,o) for a,o in((-.052,.0112),(.02,.0100),(.108,.0106))]),.0019,ns=7)
K.lembar('sabuk__perunggu',lambda t,v:Sb(t,v,.0036),np.linspace(.085,.24,7),np.linspace(-.90,.90,4),0.,.0024,luar); [K.bola('sabuk__perunggu',Sb(t,v,.0062),.0021,(1,1,.8),1) for t in(.13,.215) for v in(-.55,.55)]
# ujung sabuk menjuntai dari gesper, melipat di belakang sabuk
def jatuh(t,y0,y1,off,n=16): y=np.linspace(y0,y1,n); d=np.array([np.sin(t),0,np.cos(t)]); p=np.stack([np.sin(t)*.05+0*y,y,CZ+np.cos(t)*.05+0*y],1); r=radius(np.minimum(q['bz'],.2),lo,h,p,np.broadcast_to(d,p.shape),.34); r=N.maximum_filter1d(r,3); return p+d*(r+off)[:,None]
t0=-W(26); p=np.concatenate([[Sb(t0,.2,.0078),Sb(t0-.02,-1.05,.0076)],jatuh(t0-.03,YS-.030,-.795,.0040,14)]); p=N.gaussian_filter1d(p,.7,axis=0,mode='nearest'); x_=np.array([np.cos(t0),0,-np.sin(t0)]); K.isi('sabuk__kulit_sabuk',[Sj.pita(p,np.repeat(x_[None],len(p),0),.0026,.0112)]); e=p[-4:]; K.isi('sabuk__perunggu',[Sj.pita(e+[0,-.002,0],np.repeat(x_[None],4,0),.0044,.0120)])
p=np.array([Sb(t0+a,b_,o_) for a,b_,o_ in((-.10,0,.0042),(-.088,1.2,.0050),(.088,1.2,.0050),(.10,0,.0090),(.088,-1.2,.0090),(-.088,-1.2,.0080))])
# ================= pedang tipe S =================
KP=Kaku(); LB,GP=.780,.046; YB=GP+.026; f=lambda t:.0278*(1-.30*t)*np.where(t>.88,np.sqrt(np.clip((1-t)/.12,0,1)),1); ps='pedang__perak'
def palang(y0,hh,L,tb): # palang memanjang di sumbu X, melebar ke kedua ujung, muka cembung
    x=np.linspace(-1,1,25); e=np.sqrt(np.clip((1-np.abs(x))/.10,0,1)); e=np.clip(e,.0,1); hy=hh*(.86+.20*x**2)*(.62+.38*e); hz=tb*(1-.42*x**2)*(.55+.45*e); a=np.linspace(0,2*np.pi,25)[:-1]; sq=lambda v:np.sign(v)*np.abs(v)**(2/2.7); S=np.stack([np.repeat((x*L)[:,None],24,1),y0+hy[:,None]*sq(np.cos(a)),hz[:,None]*sq(np.sin(a))],-1); S=np.concatenate([0*S[:1]+S[:1].mean(1,keepdims=True),S,0*S[-1:]+S[-1:].mean(1,keepdims=True)]); m=mrk(S,S.mean(1,keepdims=True),kisi(S,True)); KP.tambah(ps,m[:3]+(np.stack([.5+m[0][:,0]/L*.5*(L/.0575),.5-(m[0][:,1]-y0)/hh*.46],1),))
palang(GP+.013,.0130,.0575,.0118); palang(-GP-.0115,.0115,.0440,.0118)
for c,r,mr in((0,(.0178,.0222,.0112),0),(.0258,(.0118,.0140,.0092),-20),(-.0258,(.0118,.0140,.0092),20)):      # tiga cuping
    k_=Kaku(); k_.bola('x',np.zeros(3),1.,(1,1,1),3); m=k_.hasil()['x']; n=m[1]/np.array(r); n/=np.linalg.norm(n,axis=1,keepdims=True); v=m[0]*np.array(r); m=putar((v,n,m[2]),sumbu([0,0,1],mr),[c,-GP-.0215-r[1]*.86,0]); KP.tambah(ps,m[:3]+(np.stack([.5+m[0][:,0]/.0575*.5,.5-(m[0][:,1]+GP+.036)/.05],1),))
for s_ in(1,-1): a=np.linspace(-1.3,1.3,17); KP.pipa('pedang__perak_polos',np.stack([s_*(.0162-.0012*np.cos(a)+0*a),-GP-.0365-.0125*0+.0135*np.sin(a*0)-.0*a+.0,.0092*np.sin(a)],1)+np.stack([0*a,-.004*np.cos(a),0*a],1),.0013,ns=6)      # kawat perak di sela cuping
y=np.linspace(-GP,GP,58); balok(KP,'pedang__gagang',y,.0132-.0016*(y/GP)**2+.0006*np.sin(y*2*np.pi/.0048),.0092+.0006*np.sin(y*2*np.pi/.0048),2.3,nn=16)
y=np.r_[np.linspace(YB-.004,YB+LB*.88,22),YB+LB*(1-.12*np.linspace(1,0,11)[1:]**1.5)]; t=np.clip((y-YB)/LB,0,1); w=np.maximum(f(t),.0004); u=np.linspace(-1,1,17); tb=.0024*(1-.45*t); z=tb[:,None]*((1-abs(u)**2.8)[None]-.45*np.exp(-(u/.34)**4)[None]*np.clip((.86-t)/.08,0,1)[:,None])*np.clip(w/.008,0,1)[:,None]
for s_ in(1,-1): S=np.stack([w[:,None]*u,np.repeat(y[:,None],17,1),s_*z],-1); m=kisi(S); KP.tambah('pedang__baja',m[:3] if m[1][:,2].sum()*s_>0 else (m[0],-m[1],m[2][:,::-1]))
y=np.linspace(YB+.001,YB+LB+.014,38); F=lambda y:np.where(y>YB+LB*.90,np.maximum(f(.90)*np.sqrt(np.clip((YB+LB+.016-y)/(LB*.1+.016),0,1)),.006),f(np.clip((y-YB)/LB,0,1)))+.0040; Gt=lambda y:.0078-.0022*(y-YB)/LB; balok(KP,'sarung__kulit_sarung',y,F(y),Gt(y),2.3)
yu=np.linspace(y[-1]-.070,y[-1]+.003,12); balok(KP,'sarung__perunggu',yu,np.r_[F(yu[:-1])+.0014,.004],np.r_[Gt(yu[:-1])+.0014,.003],2.3); balok(KP,'sarung__perunggu',YB+np.array([.0005,.0010,.0225,.0230]),F(YB+.01)+np.array([.0004,.0016,.0016,.0004]),Gt(YB)+np.array([.0004,.0016,.0016,.0004]),2.3)
YG=(YB+.045,YB+.190)
for y0 in YG: balok(KP,'sarung__tali_kulit',y0+np.array([-.0105,-.0098,.0098,.0105]),F(y0)+np.array([.0004,.0022,.0022,.0004]),Gt(y0)+np.array([.0004,.0022,.0022,.0004]),2.3)
print('pedang cm',round((max(m[0][:,1].max() for n,m in KP.hasil().items() if 'baja' in n)-min(m[0][:,1].min() for m in KP.hasil().values()))*100,1))
G=KP.hasil(); A=np.concatenate([titik_permukaan(m[0],m[2],.006) for n,m in G.items() if 'baja' not in n]); kn=muat('kain.npy'); X=np.concatenate([titik_permukaan(m[0],m[2],.006) for n,m in kn.items()]); ln=(X[:,0]>.215)&(X[:,1]>-.86); kt=cKDTree(X[(X[:,0]>0)&~ln]); best=None
v=MANEKIN['manekin'][0]; v2=np.concatenate([v[(v[:,0]>.20)&(v[:,1]<-.25)],kn['lenganr__rantai'][0],kn['tunik__wol_tunik'][0],MANEKIN['tangan'][0]]); v2=v2[(v2[:,0]>.215)&(v2[:,1]>-1.0)]; f1=u_(P['hand']-P['elbow']); pr=(v2-P['elbow'])@f1; Rs,Rk_=sumbu([0,0,1],16),sumbu([0,0,1],-8); bw=np.clip(pr/.04+.5,0,1)[:,None]; u0=v2-P['elbow']; u0=(u0@Rk_.T*bw+u0*(1-bw)+P['elbow']-P['shoulder'])@Rs.T+P['shoulder']; ka=cKDTree(u0)
for yaw in(-12,-6,0,6):
    for pit in(50,58,66,72):
        dr=np.array([np.sin(W(yaw))*np.cos(W(pit)),-np.sin(W(pit)),-np.cos(W(yaw))*np.cos(W(pit))]); up=u_(np.array([0,1.,0])-dr*dr[1]); R=np.stack([up,dr,np.cross(up,dr)],1)
        for zz in(-.02,.01,.04):
            for x in np.arange(.150,.300,.004):
                T_=np.array([x,YS-.012,zz])-R@np.array([0,YB+.030,0]); Q=A@R.T+T_; d,_=kt.query(Q,distance_upper_bound=.05)
                if d.min()>.0040: break
            else: continue
            dl=np.minimum(ka.query(Q,distance_upper_bound=.2)[0],.2).min(); low=Q[:,1].min(); n_=x+max(0,.010-dl)*25+max(0,yF+.10-low)*5+abs(pit-60)*.0008+abs(zz-.01)*.1+abs(yaw)*.0006
            if best is None or n_<best[0]: best=(n_,yaw,pit,zz,x,R,T_,dl,low)
_,yaw,pit,zz,x,Rt,Tt,dl,low=best; print('pedang yaw',yaw,'miring',pit,'z',zz,'x',round(x,3),'jarak lengan mm',round(dl*1000,1),'ujung y',round(low,3))
for n,m in G.items(): K.tambah(n,putar(m,Rt,Tt))
for y0,dt in zip(YG,(.0,.0)):      # dua tali kulit pipih dari sarung ke sabuk
    p1=Rt@np.array([F(y0)+.0024,y0,0])+Tt; t_=np.arctan2(p1[0],p1[2]-CZ); p0,p00=Sb(t_,.75,.0052),Sb(t_,-1.0,.0056); mid=(p00+p1)/2+u_(luar(p1))*.0045; c=Cs(range(4),np.array([p0,p00,mid,p1]))(np.linspace(0,3,16)); lb=np.repeat(np.array([[np.cos(t_),0,-np.sin(t_)]]),16,0); K.isi('sarung__tali_kulit',[Sj.pita(c,lb,.0024,.0075)]); K.bola('sarung__perunggu',Sb(t_,.2,.0074),.0034,(1,1,.9),1)
json.dump(dict(R=Rt.tolist(),T=Tt.tolist()),open(SINI+'placement.json','w'))
# ================= kapak: mata lebar 15 cm, gagang 64 cm, terselip pada gelung kulit di pinggang kanan belakang =================
KK=Kaku(); s=np.r_[-.024,-.0235,np.linspace(-.021,.020,8),np.linspace(.030,.140,16),.1435]; ya=np.interp(s,[-.024,-.02,.02,.045,.075,.105,.130,.1435],[.014,.0165,.0175,.0190,.0290,.0470,.0680,.0800]); yb_=np.interp(s,[-.024,-.02,.02,.045,.075,.105,.130,.1435],[-.014,-.0165,-.0175,-.0190,-.0260,-.0400,-.0570,-.0670]); ya,yb_=[N.gaussian_filter1d(v,1.1) for v in(ya,yb_)]; tz=np.interp(s,[-.024,-.021,0,.018,.034,.060,.125,.1435],[.0100,.0125,.0155,.0130,.0052,.0026,.0016,.0002]); u=np.linspace(-1,1,13); lk_=.014*np.clip((s-.06)/.083,0,1)[:,None]**2*(1-u**2)
L_=[]
for s_ in(1,-1): S=np.stack([s[:,None]+lk_,(ya+yb_)[:,None]/2+(ya-yb_)[:,None]/2*u,s_*tz[:,None]*np.clip((1-np.abs(u)**8),0,1)**.5],-1); m=kisi(S); L_.append(m[:3] if m[1][:,2].sum()*s_>0 else (m[0],-m[1],m[2][:,::-1]))
for m in L_: KK.tambah('kapak__besi',m)
hf=np.linspace(-.60,.040,26); balok(KK,'kapak__kayu',hf,.0145+.0015*(np.abs(hf+.28)/.32)**2+.0020*np.clip((-.52-hf)/.08,0,1),.0112+.0010*np.clip((-.52-hf)/.08,0,1),2.2,uv=lambda v:np.stack([v[:,1]/.6,np.abs(np.arctan2(v[:,2],v[:,0]))/np.pi*.3+.1],1),nn=14)
GK=KK.hasil(); AK=np.concatenate([titik_permukaan(m[0],m[2],.006) for m in GK.values()]); sb_=K.hasil()['sabuk__kulit_sabuk']; X2=np.concatenate([X[X[:,0]<.10],titik_permukaan(sb_[0],sb_[2],.004)]); kt=cKDTree(X2[X2[:,0]>-.225]); best=None
for tk,yw in[(a_,b_) for a_ in(-172,-164,-156,-148,-140) for b_ in(0,12,24)]:
    a=W(tk); e=np.array([np.sin(a),0,np.cos(a)]); tg_=np.array([-np.cos(a),0,np.sin(a)]); tg_=tg_*np.sign(tg_[0]); tg_=u_(tg_*np.cos(W(yw))-e*np.sin(W(yw)))
    for mr in(0,3,6,9,12,15,18):
        dn=np.array([0,-1.,0])*np.cos(W(mr))+e*np.sin(W(mr)); zx=np.cross(tg_,-dn); R=np.stack([tg_,-dn,zx],1)
        for r in np.arange(.09,.30,.003):
            T_=np.array([0,YS+.062,CZ])+e*r; d=kt.query(AK@R.T+T_,distance_upper_bound=.05)[0]
            if d.min()>.0022: break
        else: continue
        rt=(AK@R.T+T_); n_=r+np.tan(W(mr))*.062+mr*.0004+abs(tk+150)*.0003+np.hypot(rt[:,0],rt[:,2]-CZ).max()*.15
        if best is None or n_<best[0]: best=(n_,tk,mr,r,R,T_,d.min(),yw)
_,tk,mr,r,RK,TK,d,yw=best; print('kapak sudut',tk,'putar',yw,'miring',mr,'r',round(r,3),'jarak mm',round(d*1000,1))
for n,m in GK.items(): K.tambah(n,putar(m,RK,TK))
a=W(tk); hy=(YS-TK[1])/RK[1,1]; c=RK@np.array([0,hy,0])+TK; t_=np.arctan2(c[0],c[2]-CZ); e=np.array([np.sin(t_),0,np.cos(t_)]); tg_=np.array([np.cos(t_),0,-np.sin(t_)]); d_=float((c-Sb(t_,0,.0050))@e); print('gagang kapak ke sabuk mm',round(d_*1000,1)); th=np.linspace(-1.35,1.35,15); bs=[Sb(t_+x,0,.0052) for x in(-.30,-.24,.24,.30)]; g_=np.vstack([bs[:2],[c+tg_*.0190*np.sin(x)+e*.0158*np.cos(x) for x in th],bs[2:]])
L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(g_,axis=0),axis=1))]; g_=np.stack([np.interp(np.linspace(0,L[-1],34),L,g_[:,k]) for k in range(3)],1); K.isi('kapak__tali_kulit',[Sj.pita(N.gaussian_filter1d(g_,.8,axis=0,mode='nearest'),np.repeat([[0,1.,0]],34,0),.0026,.0100)]); [K.bola('kapak__perunggu',Sb(t_+x,0,.0078),.0036,(1,1,.9),1) for x in(-.27,.27)]
# ================= tombak: ujung 38 cm bersayap ramping, seluruhnya 2,4 m =================
KS=Kaku(); LT,LM=2.40,.38; rg=.0130; ys0=LT-LM
def bubut(nm,y,r,ns=20,uv=False): y,r=np.asarray(y,float),np.asarray(r,float); a=np.linspace(0,2*np.pi,ns+1); S=np.stack([r[:,None]*np.cos(a),np.repeat(y[:,None],ns+1,1),r[:,None]*np.sin(a)],-1); m=kisi(S); m=m if (m[1]*(m[0]*[1,0,1])).sum()>0 else (m[0],-m[1],m[2][:,::-1]); KS.tambah(nm,m[:3]+((np.stack([m[0][:,1]/.6,np.repeat(np.abs(a[None]/np.pi-1),len(y),0).ravel()*.35+.1],1),) if uv else ()))
bubut('tombak__kayu',np.r_[0,.0005,.004,np.linspace(.03,ys0+.06,30)],np.r_[.0005,.0105,rg-.0008,np.full(30,rg)],uv=True); bubut('tombak__besi',[ys0,ys0+.0005,ys0+.010,ys0+.0105,ys0+.060,ys0+.120,ys0+.130],[rg-.0004,.0156,.0156,.0148,.0126,.0086,.0050])
t=np.r_[np.linspace(0,.85,26),np.linspace(.85,1,10)[1:]]; yb=ys0+.105; bl=LT-yb; w=np.clip(Cs(np.linspace(0,1,9),[.0070,.0150,.0205,.0215,.0200,.0172,.0134,.0082,.0002])(t),.0002,1); th=.0058*np.clip(w/.0150,.03,1)**.6; u=np.linspace(-1,1,15)
for s_ in(1,-1): S=np.stack([w[:,None]*u,np.repeat((yb+bl*t)[:,None],15,1),s_*(th[:,None]*(.12+.88*(1-np.abs(u))**.85)*(np.abs(u)<.999))],-1); m=kisi(S); KS.tambah('tombak__baja',m[:3] if m[1][:,2].sum()*s_>0 else (m[0],-m[1],m[2][:,::-1]))
for a in(0,np.pi): KS.bola('tombak__besi',[.0140*np.cos(a),ys0+.030,.0140*np.sin(a)],.0030,(1,1,1),1)
o=K.hasil()|KS.hasil(); simpan('bawaan.npy',o); jumlah(o)
# ================= perisai bundar 86 cm: titik nol di tengah muka depan, Y sepanjang pegangan, Z keluar =================
KH=Kaku(); RP=.430; teb=lambda r:np.interp(r,[0,.10,.30,RP],[.0085,.0085,.0065,.0045]); a=np.linspace(0,2*np.pi,73); rr=np.r_[.0540,.070,np.linspace(.10,RP,12)]; U,V_=np.meshgrid(rr,a,indexing='ij'); X_,Y_=U*np.sin(V_),U*np.cos(V_); uv=np.stack([.5+X_/(2*RP),.5-Y_/(2*RP)],-1).reshape(-1,2); arah=lambda m,s_:m[:3] if m[1][:,2].sum()*s_>0 else (m[0],-m[1],m[2][:,::-1])
KH.tambah('perisai__muka',arah(kisi(np.stack([X_,Y_,0*U],-1)),1)+(uv,)); KH.tambah('perisai__papan',arah(kisi(np.stack([X_,Y_,-teb(U)],-1)),-1)+(uv,))
S=np.stack([np.stack([.054*np.sin(a),.054*np.cos(a),0*a+z_],-1) for z_ in(0,-.0085)]); m=kisi(S); KH.tambah('perisai__papan',(m[0],m[1] if (m[1][:,:2]*m[0][:,:2]).sum()<0 else -m[1],m[2] if (m[1][:,:2]*m[0][:,:2]).sum()<0 else m[2][:,::-1],np.stack([.5+m[0][:,0]/(2*RP),.5-m[0][:,1]/(2*RP)],1)))
pr=np.array([[-.016,.0003],[-.0155,.0018],[-.003,.0022],[.0022,.0008],[.0034,-.0022],[.0022,-.0054],[-.003,-.0068],[-.0155,-.0066],[-.016,-.0050]]); S=np.stack([np.stack([(RP+x_)*np.sin(a),(RP+x_)*np.cos(a),0*a+z_],-1) for x_,z_ in pr],1); ct=np.stack([(RP-.003)*np.sin(a),(RP-.003)*np.cos(a),0*a-.0023],-1)[:,None]; m=kisi(S); KH.tambah('perisai__kulit_tepi',m[:3] if ((m[0].reshape(S.shape)-ct)*m[1].reshape(S.shape)).sum()>0 else (m[0],-m[1],m[2][:,::-1]))
for i in range(90):      # tali kulit yang mengikat tepi lewat lubang-lubang
    t=i/90*2*np.pi; c=np.array([np.sin(t),np.cos(t),0]); tt_=np.array([np.cos(t),-np.sin(t),0])
    for z_,s_ in((.0020,1),(-.0068,-1)): p=np.array([c*(RP-.0125)-tt_*.0065,c*(RP-.0125)-tt_*.003+[0,0,s_*.0009],c*(RP-.0125)+tt_*.003+[0,0,s_*.0009],c*(RP-.0125)+tt_*.0065]); p[:,2]+=z_-s_*.0004; KH.pipa('perisai__benang',p,.0011,ns=4)
prof=np.array([[.0795,.0002],[.0790,.0022],[.0600,.0026],[.0590,.0040],[.0580,.0140],[.0565,.0230],[.0510,.0400],[.0410,.0540],[.0270,.0640],[.0120,.0690],[.0004,.0705]]); a2=np.linspace(0,2*np.pi,49)
for of,s_ in((0,1),(.0018,-1)): S=np.stack([np.stack([max(r_-of,.0003)*np.sin(a2),max(r_-of,.0003)*np.cos(a2),0*a2+z_-(of*.8 if i>2 else of*1.1)],-1) for i,(r_,z_) in enumerate(prof)]); m=kisi(S); KH.tambah('perisai__besi',arah(m,s_))
for i in range(6): t=i*np.pi/3+.30; x_,y_=.0695*np.sin(t),.0695*np.cos(t); KH.bola('perisai__besi',[x_,y_,.0036],.0042,(1,1,.65),1); KH.bola('perisai__besi',[x_,y_,-.0090],.0036,(1,1,.5),1)
LH=.195; y=np.linspace(-LH,LH,41); g=np.clip(1-(np.abs(y)-.050)/.02,0,1); g=g*g*(3-2*g); wd=.0165-.0035*g-.004*np.clip((np.abs(y)-.12)/.075,0,1); td=.0105+.0020*g-.0040*np.clip((np.abs(y)-.12)/.075,0,1); balok(KH,'perisai__kayu',y,wd,td,2.4,z=-.0080-td+.0012*(1-g)-.0030*g,uv=lambda v:np.stack([v[:,1]/.6,np.abs(np.arctan2(v[:,2]+.02,v[:,0]))/np.pi*.3+.15],1),nn=16)
for y_ in(-.175,-.115,.115,.175): zk=float(np.interp(y_,y,-.0080-2*td+.0012)); KH.bola('perisai__besi',[0,y_,.0008],.0052,(1,1,.40),1); KH.bola('perisai__besi',[0,y_,zk],.0042,(1,1,.45),1)
o=KH.hasil(); simpan('perisai.npy',o); jumlah(o)
