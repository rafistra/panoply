# pedang melengkung di pinggul kiri dengan gagang ke belakang, tabung panah kulit pipih di pinggul kanan, busur besar bertelinga panjang (ruang sendiri: gagang di titik nol, y = panjang, z = menjauhi pemanah) -> bawaan.npy, busur.npy
from toolkit import *
K=Kaku(); rng=np.random.default_rng(12); YS=-.560; pi=np.pi; KU='kuningan'
KH=Kaku(); LS=.800; w_,t_=.0235,.0095; lk=lambda Q:np.stack([Q[...,0]+.062*(np.clip(-Q[...,1],0,2)/LS)**2+.010*np.clip(Q[...,1]/.15,0,2)**2,Q[...,1],Q[...,2]],-1)      # sarung melengkung ke sisi punggung
def batang(nm,y,w,t,pang=3.4,k=KH,nn=18,ke=lk): balok(k,nm,np.asarray(y,float),w,t,pang,nn=nn,ke=ke)
y=np.linspace(-LS,0,18); batang('pedang__kulit_hijau',y,np.interp(y,[-LS,-LS*.3,0],[.0190,.0225,.0235]),t_)
def gelang(y0,y1,w0,w1): batang('pedang__'+KU,[y0-.0005,y0,(y0+y1)/2,y1,y1+.0005],np.linspace(w0,w1,5)+.0014,t_+.0014)
gelang(-LS-.002,-LS+.085,.0188,.0206); gelang(-.050,-.001,.0232,.0236); SG=(-.130,-.335)
for y0 in SG: gelang(y0-.017,y0+.017,.0228,.0230); c=lk(np.array([[w_+.0085,y0,0.]]))[0]; t=np.linspace(0,2*pi,17)[:-1]; KH.pipa('pedang__'+KU,c+np.stack([.0085*np.cos(t),.0085*np.sin(t),0*t],1),.0019,True,ns=6)
batang('pedang__'+KU,[.0005,.0015,.0065,.0075],[.030,.0325,.0325,.030],[.0235,.0255,.0255,.0235],2.)      # pelindung tangan berbentuk cakram
batang('pedang__'+KU,[.0075,.0085,.020,.021],.0150,.0105,2.6); y=np.linspace(.021,.128,44); batang('pedang__tali_biru',y,.0140+.0006*np.sin(y*880),.0098+.0006*np.sin(y*880),2.6); batang('pedang__'+KU,[.128,.129,.146,.149],[.0150,.0160,.0155,.0110],[.0108,.0116,.0112,.0080],2.6)
# tabung panah pipih: badan, saku depan, lis, hiasan bundar, tujuh anak panah panjang
KQ=Kaku(); n0=lambda Q:Q; y=np.linspace(-.265,0,10); wt=np.interp(y,[-.265,-.18,0],[.050,.066,.088]); batang('tabung__kulit_hitam',y,wt,np.interp(y,[-.265,0],[.0120,.0200]),4.5,KQ,28,n0)
y=np.linspace(-.262,-.085,8); batang('tabung__kulit_hitam',y,np.interp(y,[-.265,-.18,0],[.046,.060,.082])+.002,.0100,4.5,KQ,24,lambda Q:Q+[0,0,.0190])
for y0,w0,t0 in((-.006,.0875,.0205),(-.258,.0515,.0130)): batang('tabung__'+KU if y0>-.1 else 'tabung__kulit_hitam',[y0-.006,y0-.005,y0+.005,y0+.006],w0+.0014,t0+.0012,4.5,KQ,28,n0)
for x,y0,r in((0,-.160,.0190),(-.050,-.112,.0085),(.050,-.112,.0085)): t=np.linspace(0,2*pi,25)[:-1]; balok(KQ,'tabung__'+KU,np.array([.0280,.0290,.0315,.0325]),np.array([r,r,r*.72,r*.45]),np.array([r,r,r*.72,r*.45]),2.,nn=20,ke=lambda Q,x=x,y0=y0:np.stack([x+Q[...,0],y0-Q[...,2],Q[...,1]],-1))
for x in(-.060,.060): t=np.linspace(0,2*pi,15)[:-1]; KQ.pipa('tabung__'+KU,np.stack([x+.0085*np.cos(t),-.022+.0085*np.sin(t),0*t-.0235],1),.0018,True,ns=6)
for i in range(7):
    x0=-.057+.019*i; d=u_(np.array([x0*1.1,1.,(-1)**i*.030])); L=.640+rng.uniform(-.020,.020); p=np.array([x0,-.004,(-1)**i*.0060]); e=p+d*L; KQ.pipa('tabung__kayu',np.array([p-d*.05,p+d*L*.5,e]),.0042,ns=7); KQ.pipa('tabung__tali_merah',np.array([e-d*.018,e-d*.002]),.0050,ns=7); KQ.pipa('tabung__tali_merah',np.array([e-d*.305,e-d*.285]),.0047,ns=6); a0=rng.uniform(0,2); u1=u_(np.cross(d,[.2,0,1.])); u2=np.cross(d,u1)
    for k in range(3): fi=a0+k*2*pi/3; r_=u1*np.cos(fi)+u2*np.sin(fi); n_=np.cross(d,r_); keping(KQ,'tabung__bulu',np.array([[-.280,.0038],[-.024,.0038],[-.024,.0120],[-.050,.0165],[-.220,.0150]]),-.0005,.0005,lambda Q,e=e,d=d,r_=r_,n_=n_:e+Q[:,:1]*d+Q[:,1:2]*r_+Q[:,2:]*n_,.0001)
kt=cKDTree(np.concatenate([titik_permukaan(m[0],m[2],.008) for f in('jaket.npy','rok.npy','lidah.npy','sabuk.npy','bahu.npy') for n,m in muat(f).items()])); sb=muat('sabuk.npy')['sabuk__kulit_hitam'][0]; BJ=np.concatenate([muat('kain.npy')['jubah__kain_jubah'][0],muat('bahu.npy')['bahu__kain_kuning'][0]])
at_=dict(tali='tali_hitam',rs=.0205)
gantungkan(K,KH.hasil(),'pedang',1,arah_pedang((165,175,185),(14,22,30,38)),[tuple(lk(np.array([[w_+.0150,y0,0.]]))[0]) for y0 in SG],.100,24,(-.14,-.10,-.06,-.02),lk(np.array([[w_,SG[0],0.]]))[0],sb,YS,kt,lengan_siaga('ki',BJ),**at_)
gantungkan(K,KQ.hasil(),'tabung',-1,arah_tabung((34,42,50),(75,95,115)),[(x,-.014,-.0235) for x in(-.060,.060)],.075,42,(-.03,-.07,-.11,-.15),np.zeros(3),sb,YS,kt,lengan_siaga('ka',BJ),**at_)
o={n:m[:3] for n,m in K.hasil().items()}; simpan('bawaan.npy',o); jumlah(o)
# ================= busur Manchu terpasang tali =================
KB=Kaku(); yb=np.array([0,.055,.15,.28,.40,.50,.56,.62,.70,.765]); zb=np.array([0,.002,.014,.004,-.044,-.108,-.132,-.134,-.112,-.084]); s=np.linspace(0,1,72); L=np.concatenate([[0],np.cumsum(np.hypot(np.diff(yb),np.diff(zb)))]); fy,fz=Cs(L/L[-1],yb),Cs(L/L[-1],zb)
def dahan(nm,sg,s,w,z0,z1,nn=8):
    p=np.stack([0*s,sg*fy(s),fz(s)],1); T_=u_(np.stack([0*s,sg*fy(s,1),fz(s,1)],1)); n_=np.stack([0*s,-T_[:,2],T_[:,1]],1); n_=n_*np.sign(n_[:,2:3]+1e-9); a=np.linspace(0,2*pi,nn*2+1)[:-1]; sq=lambda v:np.sign(v)*np.abs(v)**(2/3.2); S=p[:,None]+np.array([1.,0,0])*(w[:,None]*sq(np.cos(a)))[...,None]+n_[:,None]*(((z0+z1)/2)[:,None]+((z1-z0)/2)[:,None]*sq(np.sin(a)))[...,None]; S=np.concatenate([0*S[:1]+S[:1].mean(1,keepdims=True),S,0*S[-1:]+S[-1:].mean(1,keepdims=True)]); KB.tambah(nm,mrk(S,S.mean(1,keepdims=True),kisi(S,True))[:3]); return p,n_
UJ=[]
for sg in(1,-1):
    w=np.interp(s,[0,.08,.20,.45,.66,.74,1],[.0135,.0140,.0215,.0225,.0170,.0105,.0075]); tb=np.interp(s,[0,.08,.2,.66,.74,1],[.0125,.0115,.0075,.0070,.0095,.0075]); k=s<.72; dahan('busur__tanduk',sg,s[k],w[k],-tb[k],0*s[k]); p,n_=dahan('busur__kulit_kayu',sg,s,w*.99,np.where(s<.70,-.0002,-tb*.9),tb*.62); i=int(np.argmin(np.abs(s-.955))); j=int(np.argmin(np.abs(s-.715)))
    a=np.linspace(0,2*pi,13)[:-1]; KB.pipa('busur__tali_merah',p[i]+np.outer(np.cos(a)*(w[i]+.0014),[1,0,0])+np.outer(np.sin(a)*(tb[i]*.8+.0014),n_[i]),.0018,True,ns=6)
    t_bridge=.030; balok(KB,'busur__tanduk',np.array([0,.001,t_bridge-.001,t_bridge]),np.array([.0100,.0105,.0075,.0070]),np.array([.0140,.0145,.0085,.0080]),3.,nn=14,ke=lambda Q,p=p,n_=n_,j=j,sg=sg:p[j]-n_[j]*(tb[j]*.7)+Q[...,:1]*[1,0,0]-Q[...,1:2]*n_[j]+Q[...,2:]*np.cross([1,0,0],n_[j]))      # jembatan tali
    UJ.append(np.array([p[i]-n_[i]*(tb[i]*.9+.0018),p[j]-n_[j]*(tb[j]*.7+t_bridge+.0016)]))
KB.pipa('busur__senar',np.concatenate([UJ[0],UJ[1][::-1]]),.0019,ns=6); z_=UJ[0][1][2]; KB.pipa('busur__tali_merah',np.array([[0,-.045,z_],[0,.045,z_]]),.0028,ns=6)
y=np.linspace(-.060,.060,31); balok(KB,'busur__tanduk',y,.0150-.002*np.clip((np.abs(y)-.050)/.010,0,1),.0150-.003*np.clip((np.abs(y)-.050)/.010,0,1),2.2,z=-.002,nn=16)
o={n:m[:3] for n,m in KB.hasil().items()}; simpan('busur.npy',o); jumlah(o); al=np.concatenate([m[0] for m in o.values()]); print('busur cm',round(np.ptp(al[:,1])*100,1),'tali ke gagang cm',round(-z_*100,1))
