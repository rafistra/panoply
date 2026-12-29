import sys; sys.path.insert(0,'/home/claude/zirah/bengkel'); import modelkit as bengkel; from modelkit import *
def gabung(A,B):
    o=dict(A)
    for n,m in B.items():
        if n in o: a=o[n]; o[n]=tuple(np.concatenate([a[i],m[i]]) for i in(0,1))+(np.concatenate([a[2],m[2]+len(a[0])]),)+tuple(None if len(a)<=i or len(m)<=i or a[i] is None or m[i] is None else np.concatenate([a[i],m[i]]) for i in(3,4))
        else: o[n]=m
    return o
L=np.load('/tmp/maja_kain.npy',allow_pickle=True).item()
for i in(1,2,3): L=gabung(L,np.load(f'/tmp/maja_k{i}.npy',allow_pickle=True).item())
# tubuh tanpa lengan + pakaian: dipakai supaya siku menghindari badan
with antre(): BD=Benda([(v,None,Fb[~aw])]+[L[n] for n in L if n.startswith(('kain','sabuk','zirah','warangka'))],h=.006); bengkel.at=BD.at
G=rancang(.0128); GT=G; I=np.eye(3); nol={}
# ---- perisai di lengan kiri: hasta lewat satu tali, tangan memegang tali kedua ----
zp=lambda r:-.040*(np.asarray(r)/.240)**2
setg(GT); PG=[.255,-.545,.272]; pk,El,wr=ik('ki',PG,[-.12,.93,.35],[[1,-.6,-.5],[1,-1,-.2],[.8,-.4,-1]]); aj_=u_(np.cross(u_(P['finger-1-3']-P['finger-1-1']),telap)); KI={**pk,**GT['ki'],'jari12_ki':sumbu(aj_,52),'jari13_ki':sumbu(aj_,48)}; R,T=dunia(KI); h_=ix['tangan_ki']; gw=R[h_]@(GT['CG']-pos[h_])+T[h_]
fd_=u_(wr-El); Xs=-fd_; luar_=u_(np.array([.60,.05,.80])); Zs=u_(luar_-Xs*(Xs@luar_)); Ys=np.cross(Zs,Xs); RS=np.stack([Xs,Ys,Zs],1); GX=-.150; TS=gw-RS@np.array([GX,0,0]); d_=RS.T@(wr-TS); TS=TS+RS@np.array([0,d_[1]*.5,max(d_[2],0)+.088]); lg=RS.T@(gw-TS); le=RS.T@(El-TS); lw=RS.T@(wr-TS); print('perisai hadap',Zs.round(2),'genggam',lg.round(3),'siku',le.round(3),'pergelangan',lw.round(3))
k=Kaku(); a=np.linspace(0,np.pi,30); xa=.055; w=(xa-lw[0])/(le[0]-lw[0]); la=lw+(le-lw)*w
bk=-.0095
for x_,ry,yy,dz in((xa,.047,la[1],-la[2]+zp(np.hypot(xa,la[1]))+bk+.0405),(GX,.066,lg[1],-lg[2]+zp(np.hypot(GX,lg[1]))+bk+.0055)):
    p=np.stack([np.full(30,x_),yy+ry*np.cos(a)*(1+.10*np.sin(a)),0*a],1); p[:,2]=zp(np.hypot(p[:,0],p[:,1]))+bk-dz*np.sin(a)**(.75 if x_>0 else .42)
    if x_>0: k.isi('perisai__kulit_tali',[Sj.pita(p,[1,0,0],.0036,.0140)])
    else: k.pipa('perisai__kulit_tali',Cs(np.linspace(0,1,30),p)(np.linspace(0,1,44)),np.interp(np.linspace(0,1,44),[0,.12,.25,.75,.88,1],[.0050,.0075,.0104,.0104,.0075,.0050]),ns=12)
    for s_ in(0,-1): c=p[s_]; k.bola('perisai__lilit',c+[0,0,-.0035],.0050,(1,1,.6)); k.bola('perisai__lilit',np.array([c[0],c[1],zp(np.hypot(c[0],c[1]))+.0015]),.0056,(1,1,.55),2)
L=gabung(L,k.hasil())
# rotan perisai butuh UV: jala perisai__rotan tidak ikut digabung
# ---- tombak di tangan kanan, tegak, pangkalnya di alas ----
setg(G); GTm=np.array([-.335,-.455,.165]); pr=u_(np.array([-.030,1.,-.035])); kk,El2,wr2=ik('ka',GTm,pr,[[-1,-.8,-.4],[-1,-.3,-1],[-.6,-1,-.6]]); KA={**kk,**G['ka']}; Rp,Tp=pegang('ka',G)
Rk,Tk=dunia(KA); h2=ix['tangan_ka']; Yw=Rk[h2]@Rp[:,1]; Pw=Rk[h2]@Tp+Tk[h2]; print('tombak: arah',Yw.round(3),'genggam',Pw.round(3),'pangkal',(Pw-Yw*1.235).round(3),'ujung',(Pw+Yw*.59).round(3))
# putar tombak supaya bidang bilah menghadap depan
ha=Rk[h2].T@np.array([0,0,1.]); z_=u_(ha-Rp[:,1]*(ha@Rp[:,1])); Rt=np.stack([np.cross(Rp[:,1],z_),Rp[:,1],z_],1)
geser=float(( (float(info['lantai'])-.016) -(Pw-Yw*1.235)[1])/Yw[1]); print('geser tombak mm',round(geser*1000)); Tt=Tp+Rp[:,1]*geser
# ---- lengan sedikit renggang supaya gelang dan kain tidak bersentuhan ----
sm_=lambda sd,d:{f'lengan_{sd}':sumbu([0,0,1],d if sd=='ki' else -d)}
SK,SA=sm_('ki',3),sm_('ka',3)
Q=json.load(open('/tmp/maja_keris.json')); RK,TKr=np.array(Q['R']),np.array(Q['T']); qk=quat(RK); f3=lambda p:[round(float(x),5) for x in p]
keluar=TKr-RK[:,1]*.37+np.array([0,0,-.16]); siap=TKr-RK[:,1]*.37
S={'urut':['cawat','kain','sabuk','zirah','perhiasan','ikat','jamang','keris','perisai','tombak']}
iK=8; iP=9; iT=10
gerak=[[{'t':0,'pose':nol},{'t':4,'pose':nol},{'t':4.4,'pose':SK},{'t':iP-1,'pose':SK},{'t':iP-.35,'pose':KI}],[{'t':0,'pose':nol},{'t':4,'pose':nol},{'t':4.4,'pose':SA},{'t':iT-1,'pose':SA},{'t':iT-.35,'pose':KA}]]
benda={'keris':[{'t':0,'q':qk,'p':f3(keluar)},{'t':iK-.62,'q':qk,'p':f3(keluar)},{'t':iK-.42,'q':qk,'p':f3(siap)},{'t':iK-.04,'q':qk,'p':f3(TKr)}],
 'perisai':[{'t':0,'tulang':'tangan_ki','q':quat(R[h_].T@RS),'p':f3(R[h_].T@(TS-T[h_]))}],
 'tombak':[{'t':0,'tulang':'tangan_ka','q':quat(Rt),'p':f3(Tt)}]}
bb={n:'tangan' for n in L if n.startswith(('perhiasangelang','perhiasankelat'))}
L={n:m if n.endswith(('__tenun','__sabuk','pamor','rotan')) else m[:3] for n,m in L.items()}
ekspor('majapahit',L,bb,{},gerak,benda)
if len(sys.argv)<2:
    for t in(8,9.2,10): cek_apung('majapahit',t)
