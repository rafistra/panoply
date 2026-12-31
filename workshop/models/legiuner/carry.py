# sabuk berpelat dengan apron, pugio, gladius pada selempang, pilum, dan scutum (ruang sendiri) -> bawaan.npy, perisai.npy
from toolkit import *
from scipy.interpolate import RegularGridInterpolator as RG
K=Kaku(); q=np.load(SINI+'permukaan.npz'); RT=q['RT']; YS_,AL=q['YS'],q['AL']; CZ=-.015; luar=lambda Q:(Q-[0,0,CZ])*[1,0,1]; _f=RG((YS_,AL),RT,bounds_error=False,fill_value=None); rr=lambda t,y:_f(np.stack(np.broadcast_arrays(np.clip(y,YS_[0],YS_[-1]),np.mod(np.asarray(t,float),2*np.pi)),-1)).reshape(np.broadcast(t,y).shape)
bj=np.load(SINI+'luar_atas.npz'); lo,h=bj['lo'],float(bj['h']); BD=np.minimum(bj['bdn'],.2); ZR=muat('zirah.npy'); KN=muat('kain.npy')
# ================= sabuk berpelat kuningan =================
YB=-.607; WB=.0215
R0=np.max([rr(AL,y) for y in(YB-WB,YB,YB+WB)],0)+.0078
def Sb(t,v,o=0.): t,v=np.broadcast_arrays(np.asarray(t,float),np.asarray(v,float)); r=np.interp(np.mod(t,2*np.pi),AL,R0)+o; return np.stack([r*np.sin(t),YB+WB*v,CZ+r*np.cos(t)],-1)
K.lembar('sabuk__kulit_sabuk',Sb,np.linspace(0,2*np.pi,97),np.linspace(-1,1,4),0.,.0030,luar); kel=np.trapezoid(R0,AL); n=20; SK=lambda a,b:Sb(a,b/WB)
ta=np.linspace(0,2*np.pi,n+1)[:-1]+np.pi/n; tg=1.02   # letak gantungan pugio
for t in ta:
    if min(t,2*np.pi-t)<.20: continue
    ke=di_atas(SK,t,0.,.0030,luar); w=kel/n*.80; keping(K,'sabuk__kuningan',bulatkan(w,.0385,.002,2),0.,.0013,ke,.0006); [K.pipa('sabuk__kuningan',ke(np.vstack([c,c[:1]])),.0007,ns=4) for c in(np.column_stack([bulatkan(w*.80,.027,.002,2),np.full(8,.0014)]),)]; a=np.linspace(0,2*np.pi,17); K.pipa('sabuk__kuningan',ke(np.stack([.0068*np.cos(a),.0068*np.sin(a),0*a+.0014],1)),.0008,ns=4); P_=ke(np.array([[x*w*.44,y*.0155,.0013] for x in(-1,1) for y in(-1,1)])); paku(K,'sabuk__kuningan',P_,luar(P_),.0019,.0012)
ke=di_atas(SK,0.,0.,.0030,luar); keping(K,'sabuk__kuningan',bulatkan(.026,.040,.002,2)+[.022,0],0.,.0013,ke,.0006); b=np.linspace(-np.pi/2,np.pi/2,15); K.pipa('sabuk__kuningan',ke(np.concatenate([[[.009,-.017,.002]],np.stack([.004-.021*np.cos(b),.0185*np.sin(b),0*b+.0032],1),[[.009,.017,.002]]])),.0022,ns=7); K.pipa('sabuk__kuningan',ke(np.array([[.009,y,.0026] for y in(-.018,0,.018)])),.0022,ns=7); K.pipa('sabuk__kuningan',ke(np.array([[.009,0,.0035],[-.004,0,.0050],[-.0175,0,.0048]])),.0014,ns=6)
K.lembar('sabuk__kulit_sabuk',lambda t,v:Sb(t,v*.84,.0032),np.linspace(-.33,.03,12),np.linspace(-1,1,4),0.,.0024,luar)
# apron: empat tali kulit berpaku dengan bandul daun
ys=np.linspace(YB-.010,-.885,24)
for i,x in enumerate((-.039,-.013,.013,.039)):
    P_=np.stack([x+0*ys,ys,0*ys],1); r=radius(BD,lo,h,P_*[1,1,0]+[0,0,.02],np.broadcast_to([0,0,1.],P_.shape),.30); z=.02+r+.0030; zb=Sb(np.arctan2(x,.13),0.)[2]-.0006; zz=np.maximum(z,np.where(ys>YB-WB-.004,zb,-1)); zz=N.gaussian_filter1d(np.maximum.accumulate(np.maximum(zz,zb-.0022*np.clip((YB-WB-ys)/.03,0,1))),1.6,mode='nearest'); zz=np.where(ys>YB-WB-.002,np.minimum(zz,zb),zz); P_[:,2]=zz; P_[:,0]+=x*.22*np.clip((YB-ys)/.28,0,1); K.isi('apron__kulit_sabuk',[Sj.pita(P_,np.repeat([[1.,0,0]],len(ys),0),.0022,.0078)]); nn=u_(np.stack([0*ys,np.gradient(zz)/np.maximum(-np.gradient(ys),1e-6),1+0*ys],1))
    for k_ in range(3,22,2): paku(K,'apron__kuningan',P_[k_]+nn[k_]*.0011,nn[k_],.0054,.0022)
    e=P_[-1]; fr=lambda Q,e=e,nn=nn:e+np.asarray(Q)[:,:1]*[1.,0,0]+np.asarray(Q)[:,1:2]*np.cross(nn[-1],[1.,0,0])+np.asarray(Q)[:,2:]*nn[-1]; keping(K,'apron__kuningan',bulatkan(.0185,.020,.002,2)+[0,.006],-.0022,.0024,fr,.0004); a=np.linspace(0,2*np.pi,21)[:-1]; keping(K,'apron__kuningan',np.stack([.0105*np.sin(a)*(1-.35*np.cos(a)),-.0185-.0150*np.cos(a)],1),-.0012,.0010,fr,.0004); K.pipa('apron__kuningan',fr(np.array([[.0,-.0025,.0005],[0,-.0060,.0012]])),.0016,ns=6)
# ================= pugio di pinggul kiri =================
KD=Kaku(); daun=PC=None; from scipy.interpolate import PchipInterpolator as PC
ls=PC([0,.03,.09,.16,.21,.245,.262],[.0295,.0262,.0245,.0285,.0215,.0085,.0042]); yv=np.linspace(0,.262,34)
balok(KD,'pugio__kulit_sarung',-yv[::-1],ls(yv[::-1])-.0016,.0058-.0018*yv[::-1]/.262,2.6,nn=20)
for s_ in(1,-1): KD.pipa('pugio__besi_gelap',np.stack([s_*(ls(yv)-.0006),-yv,0*yv+.0008],1),.0030,ns=7)
for z in(.0058,): KD.pipa('pugio__besi_gelap',np.array([[0,-.012,z],[0,-.12,z-.0006],[0,-.235,z-.0016]]),.0016,ns=6)
for y0 in(-.004,-.105): balok(KD,'pugio__besi_gelap',y0+np.array([-.0085,-.0080,.0080,.0085]),float(ls(-y0))+np.array([.0004,.0018,.0018,.0004]),np.array([.0062,.0074,.0074,.0062]),2.6,nn=20)
KD.bola('pugio__besi_gelap',[0,-.268,0],.0068,(1,1,.9),1)
for y0 in(-.004,-.105):
    for s_ in(1,-1): a=np.linspace(0,2*np.pi,17)[:-1]; c=np.array([s_*(float(ls(-y0))+.0072),y0,0]); KD.pipa('pugio__besi_gelap',c+np.stack([.0066*np.cos(a),.0066*np.sin(a),0*a],1),.0015,True,ns=6)
hy=np.array([.0055,.0075,.0140,.0155,.030,.045,.052,.058,.064,.071,.086,.098,.104,.112,.118,.121]); hw=np.array([.0290,.0300,.0290,.0125,.0115,.0125,.0165,.0185,.0165,.0125,.0115,.0130,.0215,.0235,.0190,.0080]); balok(KD,'pugio__besi_gelap',hy,hw,np.where(hw>.02,.0068,.0062),2.8,nn=22)
for y_,x in((.0105,.022),(.0105,-.022),(.058,0),(.111,.014),(.111,-.014)): paku(KD,'pugio__kuningan',np.array([[x,y_,.0066]]),[0,0,1.],.0030,.0022)
c=Sb(tg,0.,.0030); n_=u_(luar(c)); up=u_(np.array([0,1.,0])+.10*n_*0); xx=np.cross(up,n_); Rp=sumbu(n_,-7)@np.stack([xx,up,n_],1); GP_=KD.hasil(); AP=np.concatenate([titik_permukaan(m[0],m[2],.005) for m in GP_.values()])
kt=cKDTree(np.concatenate([titik_permukaan(m[0],m[2],.005) for n,m in(ZR|KN|K.hasil()).items() if not n.startswith(('fokal','bahu'))]))
for o_ in np.arange(.004,.09,.002):
    TP=c+n_*o_+[0,-.036,0]; d,_=kt.query(AP@Rp.T+TP,distance_upper_bound=.05); Q=AP@Rp.T+TP; 
    if d.min()>.0022 and (np.linalg.norm(luar(Q),axis=1)-np.interp(np.mod(np.arctan2(Q[:,0],Q[:,2]-CZ),2*np.pi),AL,R0)>.003)[np.abs(Q[:,1]-YB)<.03].all() and (radius(BD,lo,h,Q[::9]*[0,1,0]+[0,0,CZ],u_(luar(Q[::9])),.34)<np.linalg.norm(luar(Q[::9]),axis=1)-.001).all(): break
print('pugio jarak dari sabuk cm',round(o_*100,1))
for n,m in GP_.items(): K.tambah(n,putar(m,Rp,TP))
for s_ in(1,-1):
    p1=Rp@np.array([s_*(float(ls(.004))+.0072),-.004+.0060,0])+TP; t_=np.arctan2(p1[0],p1[2]-CZ); b0,b1=Sb(t_,-.2,.0040),Sb(t_,-1.10,.0044); p=Cs(range(4),np.array([Sb(t_,.75,.0040),b0,b1+(p1-b1)*.25,p1]))(np.linspace(0,3,14)); lb=np.repeat([[np.cos(t_),0,-np.sin(t_)]],14,0); K.isi('pugio__kulit_sabuk',[Sj.pita(p,lb,.0022,.0050)]); paku(K,'pugio__kuningan',Sb(t_,.15,.0052)[None],luar(b0)[None],.0065,.0030)
# ================= gladius tipe Pompeii =================
KG=Kaku(); LB_,GP=.500,.043; yb=GP+.020; bl=.0245
def balokg(nm,y,w,t,p=2.4,nn=20,**k): balok(KG,nm,np.asarray(y,float),w,t,p,nn=nn,**k)
bubut(KG,'gladius__kayu_gagang',[-GP-.0560,-GP-.0555,-GP-.0480,-GP-.0360,-GP-.0220,-GP-.0085,-GP-.0030,-GP-.0005],[.0006,.0110,.0205,.0250,.0245,.0165,.0110,.0100],ns=20); KG.bola('gladius__kuningan',[0,-GP-.0575,0],.0055,(1,.8,1),1)
y=np.linspace(-GP-.001,GP+.001,45); f=(y/GP+1)*2; w=.0125+.0022*np.abs(np.sin(f*np.pi))**.7; balokg('gladius__tulang',y,w,w*.86,2.2,18)
balokg('gladius__kayu_gagang',GP+np.array([.0005,.0015,.0060,.0130,.0175,.0182]),np.array([.0300,.0335,.0370,.0365,.0325,.0300]),np.array([.0135,.0165,.0190,.0185,.0165,.0145]),2.4,24); balokg('gladius__kuningan',GP+np.array([.0180,.0184,.0208,.0212]),np.array([.0305,.0318,.0318,.0305]),np.array([.0130,.0142,.0142,.0130]),2.6,24)
sy=np.linspace(yb+.002,yb+LB_+.012,40); u=np.clip((sy-(yb+LB_-.085))/.097,0,1); F=(bl+.0042)*(1-u**1.25)+.0045*u; Gt=.0092-.0022*u; balokg('gladius__kulit_sarung',sy,F,Gt,2.6)
Ff=lambda y:np.interp(y,sy,F); Gf=lambda y:np.interp(y,sy,Gt)
def gelang(y0,y1,o=.0016,nm='gladius__kuningan'): balokg(nm,np.array([y0,y0+.0005,y1-.0005,y1]),Ff(np.array([y0,y0,y1,y1]))+np.array([.0004,o,o,.0004]),Gf(np.array([y0,y0,y1,y1]))+np.array([.0004,o,o,.0004]),2.6)
gelang(yb+.002,yb+.060,.0014); [gelang(yb+a-.002,yb+a+.002,.0026) for a in(.008,.056,.150,.158,.178,.186)]; gelang(yb+.148,yb+.188,.0013)
# ujung sarung: rangka V dengan tombol
yc=np.linspace(yb+LB_-.105,sy[-1],20)
for s_ in(1,-1): KG.pipa('gladius__kuningan',np.stack([s_*(Ff(yc)+.0004),yc,0*yc],1),.0034,ns=8)
KG.bola('gladius__kuningan',[0,sy[-1]+.008,0],.0085,(1,1.05,1),2); a=np.linspace(0,1,9)
for z_ in(1,-1): keping(KG,'gladius__kuningan',np.array([[-.0180,yb+LB_-.082],[-.009,yb+LB_-.090],[0,yb+LB_-.072],[.009,yb+LB_-.090],[.0180,yb+LB_-.082],[.004,yb+LB_+.006],[-.004,yb+LB_+.006]]),0.,.0014,lambda Q,z_=z_:Q*[1,1,0]+np.stack([0*Q[:,0],0*Q[:,0],z_*(Gf(Q[:,1])*(1-np.abs(Q[:,0]/np.maximum(Ff(Q[:,1]),.004))**2.6*.5)+Q[:,2]-.0004)],1),.0004)
# pelat leher bergambar daun, dan empat cincin gantungan
for a in(.018,.032,.046): KG.pipa('gladius__kuningan',np.array([[x,yb+a+.004*np.sin((x/.02+1)*np.pi*2),Gf(yb+a)+.0012-(abs(x)/.03)**2.6*.004] for x in np.linspace(-.021,.021,17)]),.0011,ns=5)
CG_=[]
for a in(.153,.183):
    for s_ in(1,-1): b=np.linspace(0,2*np.pi,17)[:-1]; c=np.array([s_*(Ff(yb+a)+.0085),yb+a,0]); CG_.append(c); KG.pipa('gladius__kuningan',c+np.stack([.0075*np.cos(b),.0075*np.sin(b),0*b],1),.0017,True,ns=6)
G=KG.hasil(); A=np.concatenate([titik_permukaan(m[0],m[2],.006) for m in G.values()]); print('gladius cm',round(np.ptp(A[:,1])*100,1))
kt=cKDTree(np.concatenate([titik_permukaan(m[0],m[2],.006) for n,m in(ZR|KN|K.hasil()).items() if not n.startswith('fokal')]))
v=np.concatenate([MANEKIN['manekin'][0],KN['tunik__wol_tunik'][0],MANEKIN['tangan'][0]]); v=v[(v[:,0]>.215)&(v[:,1]>-1.0)]; f1=u_(P['hand']-P['elbow']); bw=np.clip((v-P['elbow'])@f1/.04+.5,0,1)[:,None]; u0=v-P['elbow']; Rs,Rk=sumbu([0,0,1],16),sumbu([0,0,1],-8); u0=(u0@Rk.T*bw+u0*(1-bw)+P['elbow']-P['shoulder'])@Rs.T+P['shoulder']; ka=cKDTree(u0*[-1,1,1]); best=None
for th in np.radians([-62,-72,-82,-92,-102]):
    for lean in(0,6,12):
        for fw in(0,-8,-16):
            n_=np.array([np.sin(th),0,np.cos(th)]); tg_=np.array([np.cos(th),0,-np.sin(th)]); dr=u_(np.array([0,-1.,0])+n_*np.sin(W(lean))+tg_*np.sin(W(fw))); xx=u_(tg_-dr*(tg_@dr)); R=np.stack([xx,dr,np.cross(xx,dr)],1); c=np.array([0,YB+.030,CZ])
            for o_ in np.arange(.150,.27,.004):
                T_=c+n_*o_-R@np.array([0,yb,0]); Q=A@R.T+T_
                if kt.query(Q,distance_upper_bound=.04)[0].min()>.0026: break
            else: continue
            dl=min(ka.query(Q,distance_upper_bound=.1)[0].min(),.1); s_=o_+max(0,.012-dl)*30+abs(np.degrees(th)+82)*.0006+lean*.001+abs(fw)*.0008
            if best is None or s_<best[0]: best=(s_,th,lean,fw,o_,R,T_,dl)
s_,th,lean,fw,o_,Rg,Tg,dl=best; print('gladius sudut',np.degrees(th).round(),'miring',lean,fw,'jarak cm',round(o_*100,1),'jarak lengan mm',round(dl*1000,1))
for n,m in G.items(): K.tambah(n,putar(m,Rg,Tg))
json.dump(dict(gladius=dict(R=Rg.tolist(),T=Tg.tolist()),pugio=dict(R=Rp.tolist(),T=TP.tolist())),open(SINI+'placement.json','w'))
# selempang pedang: dari bahu kiri ke pinggul kanan, di depan dan di belakang, menempel di atas pelat
L_=[m[:3] for n,m in(ZR|KN).items() if n.startswith(('lingkar__besi','dada__besi','bahu#ki__besi','bahu1#ki','bahu#ka__besi'))]; Bd=Benda(L_,h=.005,lo=(-.26,-.76,-.26),hi=(.26,.02,.26)); cc=[Rg@c+Tg for c in CG_]; cc.sort(key=lambda p:p[2]); bk,dp=(cc[0]+cc[1])/2,(cc[2]+cc[3])/2
hl=lambda z_,zk,y5,z5:[[.093 if z_>0 else .124,-.17,.075*zk],[.055 if z_>0 else .094,-.26,.130*zk],[-.02 if z_>0 else .010,-.36,.140*zk],[-.10,-.47,.122*zk],[-.155,y5,z5]]
pt=np.array(hl(1,1.,-.56,.075)[::-1]+[[.106,-.095,-.020]]+hl(-1,-1.36,-.56,-.105)); p=Cs(np.arange(11),pt)(np.linspace(0,10,121)); dl_=u_(p-np.stack([p[:,0]*.55,np.minimum(p[:,1],-.20)-.05,0*p[:,0]+CZ],1)); w_=np.arange(.12,-.10,-.002)      # dijatuhkan dari luar ke permukaan paling luar
for i in range(len(p)): Q_=p[i]+dl_[i]*w_[:,None]; p[i]=Q_[np.argmax(Bd.at(Q_)<.0075)]
p=N.gaussian_filter1d(p,2.5,axis=0,mode='nearest'); p=Bd.rebah(list(p[::3]),.0070,121,False); e=np.linspace(0,1,9)[1:,None]; ld=lambda a0,uj:a0*(1-e)+uj*e+u_(luar(a0))*(.012*np.sin(np.pi*e))
p=np.vstack([ld(p[0],dp)[::-1],p[2:-2],ld(p[-1],bk)]); p=N.gaussian_filter1d(p,1.4,axis=0,mode='nearest'); n_=len(p); nn=np.where(((np.arange(n_)>10)&(np.arange(n_)<n_-10))[:,None],Bd.grad(p),u_(luar(p))); nn=u_(N.gaussian_filter1d(nn,5,axis=0,mode='nearest')); tgp=u_(np.gradient(p,axis=0)); K.isi('selempang__kulit_sabuk',[Sj.pita(p,u_(np.cross(nn,tgp)),.0024,.0095)])
for i in range(14,n_-12,7): paku(K,'selempang__kuningan',p[i]+nn[i]*.0012,nn[i],.0050,.0022)
# ================= pilum: 2 m, tangkai besi 60 cm =================
KP=Kaku(); LW=1.36; rg=.0125
bubut(KP,'pilum__besi',[0,.0005,.030,.060,.075],[.0006,.0040,.0110,.0142,.0142]); bubut(KP,'pilum__kayu',np.r_[.070,np.linspace(.08,LW-.10,20)],np.full(21,rg)); balok(KP,'pilum__kayu',np.array([LW-.115,LW-.100,LW-.060,LW,LW+.030,LW+.034]),np.array([.0125,.0165,.0230,.0230,.0190,.0150]),np.array([.0125,.0150,.0190,.0190,.0165,.0130]),6.,nn=16); [paku(KP,'pilum__besi',np.array([[0,y_,s_*.0190]]),[0,0,s_],.0042,.0026) for y_ in(LW-.045,LW-.015) for s_ in(1,-1)]
balok(KP,'pilum__besi',np.array([LW+.026,LW+.030,LW+.046,LW+.050]),np.array([.0150,.0185,.0150,.0070]),np.array([.0130,.0165,.0135,.0070]),6.,nn=16); y=np.linspace(LW+.045,1.955,14); bubut(KP,'pilum__besi',y,np.linspace(.0052,.0036,14),ns=8); balok(KP,'pilum__baja',np.array([1.945,1.952,1.960,2.010,2.0185]),np.array([.0036,.0060,.0068,.0022,.0004]),np.array([.0036,.0060,.0068,.0022,.0004]),2.,nn=4)
o=K.hasil()|KP.hasil(); simpan('bawaan.npy',o); jumlah(o)
# ================= scutum: 100 x 65 cm pada tali busur, papan lapis 6 mm. Y ke atas, Z ke luar, titik nol di tengah muka =================
KS=Kaku(); RS=.360; HW,HH=.325,.500; TE=.0060; am=np.arcsin(HW/RS)
def Sp(a,y,o=0.): a,y=np.broadcast_arrays(np.asarray(a,float),np.asarray(y,float)); r=RS+np.asarray(o); return np.stack([r*np.sin(a),y,r*np.cos(a)-RS],-1)
a=np.r_[np.linspace(-am,am,41)]; y=np.linspace(-HH,HH,23); U,V=np.meshgrid(a,y,indexing='ij'); rb=.100; rad=np.hypot(RS*U,V); uv=np.stack([.5+U/(2*am),.5-V/(2*HH)],-1).reshape(-1,2); arah=lambda m,s_:m[:3] if m[1][:,2].sum()*s_>0 else (m[0],-m[1],m[2][:,::-1])
KS.tambah('perisai__muka',arah(kisi(Sp(U,V)),1)+(uv,))
# papan belakang berlubang di balik umbo: kisi keliling dari lubang ke tepi persegi
th=np.linspace(0,2*np.pi,97); k=np.linspace(0,1,14)**1.0; R1=np.minimum(RS*am/np.maximum(np.abs(np.sin(th)),1e-9),HH/np.maximum(np.abs(np.cos(th)),1e-9)); RR=.0555+(R1-.0555)*k[:,None]; m=arah(kisi(Sp(RR*np.sin(th)/RS,RR*np.cos(th),-TE)),-1); KS.tambah('perisai__papan',m+(np.stack([.5+np.arcsin(np.clip(m[0][:,0]/(RS-TE),-1,1))/(2*am),.5-m[0][:,1]/(2*HH)],1),))
S_=np.stack([Sp(.0555*np.sin(th)/RS,.0555*np.cos(th),o) for o in(0.,-TE)]); m=kisi(S_); s_=(m[1][:,:2]*m[0][:,:2]).sum()<0; KS.tambah('perisai__papan',(m[0],m[1] if s_ else -m[1],m[2] if s_ else m[2][:,::-1],np.full((len(m[0]),2),.4)))
S_=np.stack([Sp(RR[-1]*np.sin(th)/RS,RR[-1]*np.cos(th),o) for o in(0.,-TE)]); m=kisi(S_); s_=(m[1][:,:2]*m[0][:,:2]).sum()>0; KS.tambah('perisai__papan',(m[0],m[1] if s_ else -m[1],m[2] if s_ else m[2][:,::-1],np.full((len(m[0]),2),.4)))
# bingkai kuningan: penampang U mengelilingi tepi
kl=np.concatenate([np.stack([np.linspace(-am,am,37),np.full(37,HH)],1),np.stack([np.full(27,am),np.linspace(HH,-HH,27)],1)[1:],np.stack([np.linspace(am,-am,37),np.full(37,-HH)],1)[1:],np.stack([np.full(27,-am),np.linspace(-HH,HH,27)],1)[1:-1]]); kd=np.concatenate([np.repeat([[0,1.]],37,0),np.repeat([[1.,0]],26,0),np.repeat([[0,-1.]],36,0),np.repeat([[-1.,0]],25,0)]); kd=u_(N.gaussian_filter1d(kd,.8,axis=0,mode='wrap')); pr=[(-.0085,.0005),(-.0080,.0017),(-.0005,.0019),(.0018,.0002),(.0022,-.003),(.0018,-.0062),(-.0005,-.0079),(-.0080,-.0077),(-.0085,-.0065)]
S_=np.stack([Sp((RS*kl[:,0]+kd[:,0]*x)/RS,kl[:,1]+kd[:,1]*x,z) for x,z in pr],1); S_=np.vstack([S_,S_[:1]]); ct=Sp(kl[:,0]-kd[:,0]*.004/RS,kl[:,1]-kd[:,1]*.004,-.003)[:,None]; ct=np.vstack([ct,ct[:1]]); m=kisi(S_); KS.tambah('perisai__kuningan',m[:3] if ((m[0].reshape(S_.shape)-ct)*m[1].reshape(S_.shape)).sum()>0 else (m[0],-m[1],m[2][:,::-1]))
for i in range(0,len(kl),6): c=Sp(kl[i,0]-kd[i,0]*.0050/RS,kl[i,1]-kd[i,1]*.0050,.0017); paku(KS,'perisai__kuningan',c,[np.sin(kl[i,0]),0,np.cos(kl[i,0])],.0028,.0016)
# umbo: pelat persegi dengan kubah di tengah
bx,by=.100,.120; gx,gy=np.meshgrid(np.linspace(-1,1,33),np.linspace(-1,1,37),indexing='ij'); X_,Y_=gx*bx,gy*by; rd=np.hypot(X_,Y_); dm=np.where(rd<.0595,.0595*np.sqrt(np.clip(1-(rd/.0595)**2.4,0,1)),0); dm=dm+.0022*np.exp(-((rd-.0655)/.0030)**2)+.0016*np.exp(-((np.maximum(np.abs(gx)*bx-bx,np.abs(gy)*by-by)+.0075)/.0020)**2)
for o,s_ in((.0014,1),(.0002,-1)): KS.tambah('perisai__umbo',arah(kisi(Sp(X_/RS,Y_,np.where(rd<.0595,dm+o,np.maximum(dm+o,o)) if s_>0 else np.where(rd<.0575,np.maximum(dm-.0012,o),o))),s_))
[paku(KS,'perisai__umbo',Sp(x*.088/RS,y_*.108,.0016)[None],[np.sin(x*.088/RS),0,1.],.0048,.0030) for x in(-1,1) for y_ in(-1,0,1)]
# pegangan mendatar dan tiga bilah penguat di sisi belakang
x=np.linspace(-.150,.150,31); g=np.clip(1-(np.abs(x)-.045)/.02,0,1); g=g*g*(3-2*g); yy=x; zc=np.sqrt(np.maximum((RS-TE)**2-x**2,0))-RS; zt=float(np.sqrt((RS-TE)**2-.0555**2)-RS); balok(KS,'perisai__kayu',x,.0135-.0015*g,.0080+.0030*g,2.4,z=(zc-.0074)*(1-g)+(zt-.0125)*g,nn=14,ke=lambda P_:np.stack([P_[...,1],P_[...,0],P_[...,2]],-1),uv=lambda v:np.stack([v[:,1]/.6,np.abs(np.arctan2(v[:,2]+.02,v[:,0]))/np.pi*.3+.15],1)); [paku(KS,'perisai__kuningan',np.array([[s_*.125,0,float(np.interp(.125,x,zc))-.0150]]),[0,0,-1.],.0050,.0022) for s_ in(1,-1)]
for y_ in(-.36,.36): aa=np.linspace(-am*.93,am*.93,31); KS.isi('perisai__kayu',[tuple(m[:3])+(np.stack([m[0][:,0]/.6,m[0][:,1]*2],1),) for m in lembar(lambda a_,v:Sp(a_,y_+v*.016),aa,np.linspace(-1,1,3),-TE-.0050,.0050,lambda Q:Q-[0,0,-RS])])
o=KS.hasil(); simpan('perisai.npy',o); jumlah(o)
