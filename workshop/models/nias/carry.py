# sabuk tembaga, kalung kalabubu, pedang tolögu dengan bola jimat, gelang, anting -> bawaan.npy; perisai baluse dan tombak toho (ruang sendiri) -> perisai.npy, tombak.npy
from toolkit import *
K=Kaku(); q=np.load(SINI+'luar_atas.npz'); lo,h=q['lo'],float(q['h']); bdn=np.minimum(q['bdn'],.2).astype(F4); jk=np.minimum(q['jk'],.2).astype(F4)
# ================= sabuk pelat tembaga, 98 x 4,5 cm, di bawah rompi =================
SB=TabungBadan(bdn,lo,h,-.012,-.640,-.470,ruang=.0040,halus=(6.,4.)); n=13; YS=-.535; e=np.linspace(0,2*np.pi,n+1); kl=np.linalg.norm(np.diff(SB(np.linspace(0,2*np.pi,200),YS),axis=0),axis=1).sum(); print('keliling sabuk cm',round(kl*100,1))
for i in range(n):
    a0,a1=e[i]+.012,e[i+1]-.012; F=lambda a,b,a0=a0,a1=a1:SB((a0+a1)/2+(a1-a0)/2*a-np.pi/n,YS+.0225*b); pelat_tepi(K,'sabuk',F,.0004,SB.luar,'tembaga',nu=9,nv=5,teb=.0012,gulung=.0012)
    for y in(-.012,.012): P_=SB(np.linspace(e[i]-.034,e[i]+.034,7)-np.pi/n,YS+y,.0028); K.pipa('sabuk__tembaga',P_,.0011,ns=5)
    for y in(-.012,.012): c=SB(np.array([(a0+a1)/2-np.pi/n]),YS+y,.0016); paku(K,'sabuk__tembaga',c,u_(SB.luar(c)),.0036,.0018)
# ================= kalabubu: cakram tempurung, garis tengah dalam 23,2 cm, menebal ke depan =================
ri=.116; rt=lambda a:np.interp(np.abs(a),[0,.5,2.6,np.pi],[.0240,.0232,.0110,.0095]); Rm_=lambda a:ri+rt(a)
A=MANEKIN['manekin']; pk=titik_permukaan(A[0],A[2],.004); pk=pk[(pk[:,1]<-.02)&(pk[:,1]>-.36)&(np.abs(pk[:,0])<.22)]; o=muat('kain.npy')|muat('rompi.npy'); aw=np.concatenate([pk]+[titik_permukaan(m[0],m[2],.004) for n_,m in o.items() if n_.startswith(('jaket','rompi','tengkuk'))]); aw=aw[(aw[:,1]>-.36)&(np.abs(aw[:,0])<.22)]
best=None
for tl in np.arange(8,46,3.):
    R=sumbu([1,0,0],tl); L0=aw@R
    for tz in np.arange(-.03,.035,.008):
        lo_,hi=-.45,.05      # letak y terendah yang tidak menembus apa pun
        for _ in range(14):
            y=(lo_+hi)/2; L=L0-np.array([0,y,tz])@R; a=np.arctan2(L[:,0],L[:,2]); d=np.hypot(np.hypot(L[:,0],L[:,2])-Rm_(a),L[:,1])-rt(a); dalam=((np.hypot(L[:,0],L[:,2])<ri)&(np.abs(L[:,1])<.004)).any(); ok=d.min()>.0006
            # kalung diturunkan dari atas: cari batas teratas yang menyentuh
            lo_,hi=(lo_,y) if ok else (y,hi)
        a=np.linspace(-np.pi,np.pi,60); w=rt(a)**2; pus=hi+((np.stack([Rm_(a)*np.sin(a),0*a,Rm_(a)*np.cos(a)],1)@R.T)[:,1]*w).sum()/w.sum()
        if best is None or pus<best[0]: best=(pus,tl,tz,hi)
pus,tl,tz,ty=best; RK=sumbu([1,0,0],tl); TK_=np.array([0,ty,tz]); L=(aw-TK_)@RK; a=np.arctan2(L[:,0],L[:,2]); d=np.hypot(np.hypot(L[:,0],L[:,2])-Rm_(a),L[:,1])-rt(a); print('kalabubu miring',tl,'letak',TK_.round(3),'jarak terkecil mm',round(d.min()*1000,1),'depan',(RK@[0,0,Rm_(0)]+TK_).round(3),'belakang',(RK@[0,0,-Rm_(np.pi)]+TK_).round(3))
ng=230; a=np.linspace(-np.pi+.06,np.pi-.06,ng*3); g=np.tile([.945,1.,1.],ng); m_=np.linspace(0,2*np.pi,13); C=np.stack([Rm_(a)*np.sin(a),0*a,Rm_(a)*np.cos(a)],1); ke=np.stack([np.sin(a),0*a,np.cos(a)],1); S=C[:,None]+(rt(a)*g)[:,None,None]*(np.cos(m_)[None,:,None]*ke[:,None]+np.sin(m_)[None,:,None]*np.array([0,1.,0])); m=mrk(S,C[:,None],kisi(S)); K.tambah('kalabubu__tempurung',putar(m[:3],RK,TK_))
a=np.linspace(np.pi-.10,np.pi+.10,9); p=np.stack([(ri+.0095)*np.sin(a),0*a,(ri+.0095)*np.cos(a)],1); K.pipa('kalabubu__kuningan',p@RK.T+TK_,np.array([.0060,.0104,.0104,.0096,.0096,.0096,.0104,.0104,.0060]),ns=12)
# ================= pedang: panjang 69,6 cm. Ruang pedang: y sepanjang bilah, mulut sarung di y=0, gagang ke atas, z ke depan =================
G=Kaku(); LS=.545; y=np.r_[0,-.001,np.linspace(-.006,-.49,30),-.515,-.532,-.542,-.545]; kx=lambda y:.010*np.clip(-y/LS,0,1)**2; w=np.interp(-y,[0,.05,.35,.49,.525,.545],[.0205,.0215,.0262,.0265,.0200,.0040]); w[[0]]=.017; t=np.interp(-y,[0,.05,.49,.53,.545],[.0118,.0112,.0095,.0075,.0020]); t[0]=.0085; balok(G,'pedang__kayu_gelap',y,w,t,pang=2.8,x=kx(y),nn=22)
wl=lambda s:(np.interp(-s,[0,.05,.35,.49,.525,.545],[.0205,.0215,.0262,.0265,.0200,.0040]),np.interp(-s,[0,.05,.49,.53,.545],[.0118,.0112,.0095,.0075,.0020])); an=np.linspace(0,2*np.pi,25)[:-1]; sp=lambda v:np.sign(v)*np.abs(v)**(2/2.8)
def cincin(s,lb,off=.0009,nm='pedang__kuningan'):      # pita kuningan melingkari sarung
    ys=np.array([s-lb/2,s-lb/2,s,s+lb/2,s+lb/2]); o_=np.array([-.0004,off*.8,off,off*.8,-.0004]); w_,t_=wl(ys); S=np.stack([kx(ys)[:,None]+(w_+o_)[:,None]*sp(np.cos(an)),np.repeat(ys[:,None],24,1),(t_+o_)[:,None]*sp(np.sin(an))],-1); m=mrk(np.concatenate([S,S[:,:1]],1),np.stack([kx(ys),ys,0*ys],1)[:,None],kisi(S,True)) if 0 else kisi(np.concatenate([S,S[:,:1]],1)); c=np.stack([kx(ys),ys,0*ys],1); m=m if ((m[0].reshape(5,25,3)-c[:,None])*m[1].reshape(5,25,3)).sum()>0 else (m[0],-m[1],m[2][:,::-1]); G.tambah(nm,m[:3])
for i in range(14): cincin(-.012-.0385*i,.0085)
# gagang: pangkal kuningan, genggaman kayu, kepala lasara bermulut terbuka menghadap +x
bubut(G,'pedang__kuningan',[.0005,.001,.004,.016,.030,.034,.035],[.004,.0150,.0168,.0150,.0128,.0136,.008],16); balok(G,'pedang__kayu_gelap',np.linspace(.034,.090,9),np.interp(np.linspace(.034,.090,9),[.034,.06,.09],[.0118,.0130,.0142]),np.interp(np.linspace(.034,.090,9),[.034,.06,.09],[.0105,.0112,.0125]),nn=16)
kr=lambda T_,r_,nm='pedang__kayu_gelap',ns=10:G.pipa(nm,Cs(np.arange(len(T_)),np.array(T_,float))(np.linspace(0,len(T_)-1,17)),np.interp(np.linspace(0,1,17),np.linspace(0,1,len(r_)),r_),ns=ns)
kr([[0,.080,0],[-.003,.104,0],[.004,.126,0],[.026,.139,0],[.052,.141,0],[.066,.150,0]],[.0140,.0160,.0168,.0120,.0085,.0030]); kr([[0,.086,0],[.014,.100,0],[.034,.104,0],[.052,.112,0]],[.0125,.0100,.0072,.0030]); kr([[-.010,.108,0],[-.020,.128,0],[-.018,.146,0],[-.004,.151,0]],[.0070,.0060,.0045,.0016],ns=7)
for z in(1,-1):
    G.bola('pedang__kuningan',[.010,.131,z*.0135],.0042,(1,1,.7),1); G.pipa('pedang__kayu_gelap',np.array([[-.002,.120,z*.012],[-.012,.128,z*.018],[-.022,.126,z*.016]]),np.array([.0045,.0036,.0012]),ns=6)
    for x_,y_,s_ in((.030,.128,-1),(.040,.131,-1),(.051,.134,-1),(.028,.110,1),(.038,.112,1)): G.pipa('pedang__taring',np.array([[x_,y_,z*.0050],[x_+.001,y_+s_*.006,z*.0052],[x_+.002,y_+s_*.011,z*.0045]]),np.array([.0022,.0017,.0003]),ns=5)
kr([[.018,.119,0],[.036,.121,0],[.050,.126,0]],[.0045,.0036,.0012],nm='pedang__kain_merah',ns=6)
# bola jimat: anyaman rotan bergaris tengah 9 cm dengan dua belas taring; diikat pada sarung dekat mulutnya
RB,CB=.040,np.array([.004,-.075,.0118+.040]); u,v=np.meshgrid(np.linspace(0,2*np.pi,57),np.linspace(.02,np.pi-.02,29)); rr=RB*(1+.030*np.sin(u*14)*np.sin(v*14)); S=CB+rr[...,None]*np.stack([np.sin(v)*np.cos(u),np.cos(v),np.sin(v)*np.sin(u)],-1); G.tambah('jimat__rotan',mrk(S,CB,kisi(S))[:3])
for k_ in((1,0,0),(0,1,0),(.7,.7,0),(-.7,.7,0)): a1=u_(np.array(k_,float)); a2=np.array([0,0,1.]); t_=np.linspace(0,2*np.pi,33)[:-1]; G.pipa('jimat__rotan',CB+(RB+.0012)*(np.cos(t_)[:,None]*a1+np.sin(t_)[:,None]*a2),.0022,True,ns=5)
rng=np.random.default_rng(11)
for i in range(13):
    a=i*2*np.pi/13; el=.10+.32*(i%2); d0=np.array([np.cos(a)*np.cos(el),np.sin(a)*np.cos(el),np.sin(el)]); t0=np.array([-np.sin(a),np.cos(a),0]); L=rng.uniform(.060,.078); s_=np.linspace(0,1,8); P_=CB+d0*(RB-.004)+np.stack([d0*(L*.80*x)+t0*(L*.55*x**2)*.9+np.array([0,0,.35])*L*x**2*.6 for x in s_]); G.pipa('jimat__taring',P_,np.interp(s_,[0,.3,1],[.0068,.0062,.0006]),ns=7); G.pipa('jimat__rotan',np.stack([P_[1]+.0074*(np.cos(b)*u_(np.cross(d0,[0,.01,1.]))+np.sin(b)*u_(np.cross(d0,np.cross(d0,[0,.01,1.])))) for b in np.linspace(0,2*np.pi,11)[:-1]]),.0016,True,ns=4)
for s_ in(-.052,-.098): cincin(s_,.012,.0022,'jimat__tali'); G.pipa('jimat__tali',np.array([[-.022,s_,.004],[-.014,s_,.022],[.004,s_,.027],[.024,s_,.022],[.028,s_,.004]]),.0024,ns=6)
al=np.concatenate([m[0] for m in G.hasil().values()]); print('pedang cm',(np.ptp(al,axis=0)*100).round(1))
# letak: di depan perut, di celah rompi, miring ke kiri bawah pemakai
AY=u_(np.array([-np.sin(W(19)),np.cos(W(19)),.02])); AZ_=u_(np.array([0,0,1.])-AY*AY[2]); RP=np.stack([np.cross(AY,AZ_),AY,AZ_],1); TP=np.array([-.012,-.520,0]); aw=np.concatenate([titik_permukaan(m[0],m[2],.004) for n_,m in (o|K.hasil()|{'badan':A}).items() if n_!='kalabubu__tempurung']); aw=aw[(aw[:,2]>0)&(np.abs(aw[:,0])<.30)&(aw[:,1]<-.30)&(aw[:,1]>-1.2)]
pp=np.concatenate([titik_permukaan(m[0],m[2],.004) for m in G.hasil().values()])@RP.T+TP; tr=cKDTree(aw[:,:2]); d,i=tr.query(pp[:,:2],distance_upper_bound=.004); k=np.isfinite(d); naik=(aw[i[k],2]-pp[k,2]).max()+.0008; TP[2]=naik; print('pedang z',round(naik,3),'ujung bawah',(RP@[.01,-LS,0]+TP).round(3),'gagang',(RP@[0,.15,0]+TP).round(3))
for n_,m in G.hasil().items(): K.tambah(n_,putar(m[:3],RP,TP))
zs=lambda x,y:aw[tr.query([[x,y]],k=12)[1][0],2].max()      # tali gantungan: dua lilitan dari sarung ke sabuk
for s_,x1 in((-.030,-.052),(-.030,.046)): p0=RP@[kx(s_)+np.sign(x1)*.021,s_,0]+TP; p1=np.array([x1,YS-.004,zs(x1,YS)+.0016]); p2=np.array([x1*1.12,YS+.026,zs(x1*1.12,YS+.026)+.0004]); pm=(p0+p1)/2+[0,-.006,.0]; K.pipa('pedang__tali',Cs(np.arange(4),np.array([p0,pm,p1,p2]))(np.linspace(0,3,15)),.0024,ns=6)
# ================= gelang kerang di pergelangan kanan (dibuat di kiri lalu dicerminkan), anting di telinga kanan =================
pw=P['hand']; f=u_(P['hand']-P['elbow']); X_=u_(np.array([1.,0,0])-f*f[0]); Y_=np.cross(f,X_); T_=MANEKIN['tangan']; vv=np.concatenate([np.asarray(A[0]),np.asarray(T_[0])]); s=(vv-pw)@f; c0=-.010; k=(np.abs(s-c0)<.012)&(vv[:,0]>.2); Q=vv[k]-pw; a_=np.arctan2(Q@Y_,Q@X_); r_=np.hypot(Q@Y_,Q@X_); b=np.linspace(-np.pi,np.pi,41)[:-1]; cx,cy=[(Q@V).min()/2+(Q@V).max()/2 for V in(X_,Y_)]; ex,ey=[np.ptp(Q@V)/2 for V in(X_,Y_)]; print('pergelangan setengah lebar',round(ex,4),round(ey,4)); H=Kaku(); H.pipa('gelang__kerang',pw+f*c0+(cx+(ex+.0085)*np.cos(b))[:,None]*X_+(cy+(ey+.0085)*np.sin(b))[:,None]*Y_,.0075,True,ns=12); K.isi('gelang__kerang',cermin(H.Z['gelang__kerang']))
va=np.asarray(A[0]); tl_=va[(va[:,0]<-.070)&(va[:,1]<-.012)&(va[:,1]>-.045)&(np.abs(va[:,2])<.05)]; lb=tl_[tl_[:,1].argmin()]; print('cuping',lb.round(3)); b=np.linspace(0,2*np.pi,21)[:-1]; K.pipa('anting__kuningan',lb+[-.0005,-.0085,0]+np.stack([0*b,.0125*np.cos(b),.0125*np.sin(b)],1),np.interp(np.cos(b),[-1,1],[.0026,.0012]),True,ns=7)
o=K.hasil(); simpan('bawaan.npy',{n_:m[:3] for n_,m in o.items()}); jumlah(o)
# ================= perisai baluse: 125 x 28,6 cm, titik nol di umbo, y ke atas, z keluar =================
H=Kaku(); YA,YB,HW,TB=.385,-.425,.143,.0075; yc=(YA+YB)/2; hl=(YA-YB)/2; lebar=lambda y:np.maximum(HW*np.clip(1-np.abs((y-yc)/hl)**2.5,0,1)**.80,.0105); cem=lambda x,y:.020*(1-np.clip(x/HW,-1,1)**2)-.020; rus=lambda x,y:.0115*np.exp(-(x/.0105)**2)
ys=yc+hl*np.sin(np.linspace(-np.pi/2,np.pi/2,61)); u=np.sin(np.linspace(-np.pi/2,np.pi/2,31))*.5+np.linspace(-1,1,31)*.5; U,V=np.meshgrid(u,ys); X=U*lebar(V); uv=np.stack([X/.35+.5,V/.85+.5],-1).reshape(-1,2)
for z in(1,-1):
    Z=cem(X,V)+(rus(X,V) if z>0 else -TB*np.clip((1-np.abs(U))*6,.25,1)); m=kisi(np.stack([X,V,Z],-1)); H.tambah('perisai__kayu',(m[:3] if m[1][:,2].sum()*z>0 else (m[0],-m[1],m[2][:,::-1]))+(uv,))
for s in(1,-1): e_=np.stack([s*lebar(ys),ys,cem(lebar(ys),ys)-TB*.12],1); H.pipa('perisai__kayu_gelap',e_,.0026,ns=6)
uvb=lambda P_:np.stack([P_[:,0]/.35+.5,P_[:,1]/.85+.5],1)
y=np.r_[.484,.482,.474,np.linspace(.46,YA-.02,8)]; balok(H,'perisai__kayu',y,np.interp(y,[.36,.45,.474,.484],[.0125,.0100,.0120,.003]),np.interp(y,[.36,.45,.474,.484],[.0100,.0095,.0110,.003]),z=-.002,uv=uvb,nn=14); y=np.r_[np.linspace(YB+.03,-.73,16),-.745,-.760,-.7665,-.767]; balok(H,'perisai__kayu',y,np.interp(-y,[.39,.50,.73,.755,.767],[.0130,.0105,.0100,.0130,.003]),np.interp(-y,[.39,.50,.73,.755,.767],[.0105,.0100,.0095,.0120,.003]),z=-.002,uv=uvb,nn=14)
for y0 in np.arange(-.36,.35,.045):      # pita rotan melintang, dililit ke belakang
    if abs(y0)<.062: continue
    w=lebar(y0); x=np.linspace(-w,w,25); fr=np.stack([x,0*x+y0,cem(x,y0)+rus(x,y0)+.0010],1); bk=np.stack([x[::-1],0*x+y0,cem(x[::-1],y0)-TB-.0010],1); p=np.concatenate([[[-w-.0030,y0,cem(w,y0)-TB*.3]],fr,[[w+.0030,y0,cem(w,y0)-TB*.3]],bk]); H.isi('perisai__rotan',[Sj.pita(np.concatenate([p,p[:2]]),np.repeat([[0,1.,0]],len(p)+2,0),.0009,.0030)])
rb=np.linspace(0,1,15); RU=.0605; H_=.058; a=np.linspace(0,2*np.pi,41)      # umbo kayu berongga
for z,ru,hh in((1,RU,H_),(-1,RU-.009,H_-.010)): r=ru*np.sin(rb*np.pi/2)+1e-5; S=np.stack([r[:,None]*np.cos(a),r[:,None]*np.sin(a),np.repeat((-.004+hh*np.cos(rb*np.pi/2)**.85)[:,None],41,1)],-1); m=kisi(S); m=m if (m[1]*(m[0]-[0,0,-.02])).sum()*z>0 else (m[0],-m[1],m[2][:,::-1]); (H.tambah('perisai__kayu',m[:3]+(uvb(m[0]),)) if z>0 else None)
b=a[:-1]; H.pipa('perisai__rotan',np.stack([(RU+.003)*np.cos(b),(RU+.003)*np.sin(b),cem((RU+.003)*np.cos(b),0)+rus((RU+.003)*np.cos(b),0)+.002],1),.0034,True,ns=6); H.bola('perisai__kayu_gelap',[0,0,-.004+H_],.009,(1,1,.6),2)
yg=np.r_[-.095,-.088,-.074,np.linspace(-.056,.056,7),.074,.088,.095]; zg=np.r_[-.022,-.030,-.043,np.full(7,-.050),-.043,-.030,-.022]+.0; c=Cs(np.arange(13),np.stack([0*yg,yg,zg],1))(np.linspace(0,12,37)); H.pipa('perisai__kayu_gelap',c,np.interp(np.abs(c[:,1]),[0,.05,.075,.095],[.0105,.0108,.0120,.0135]),ns=12)
o=H.hasil(); al=np.concatenate([m[0] for m in o.values()]); print('perisai cm',(np.ptp(al,axis=0)*100).round(1)); simpan('perisai.npy',o); jumlah(o)
# ================= tombak toho: 223 cm, batang nibung beruas, mata besi 30 cm. Pangkal di y=0 =================
T=Kaku(); y=np.r_[0,.0005,np.linspace(.006,1.955,140)]; r=.0118+.0007*np.sin(y*2*np.pi/.19)**8+.0011*np.exp(-((np.mod(y,.32)-.16)/.006)**2)-.0016*np.clip((y-1.2)/.7,0,1); r[0]=.004; bubut(T,'tombak__kayu_gelap',y,r,14); bubut(T,'tombak__besi',[.0002,.0008,.012,.075,.078],[.004,.0125,.0140,.0136,.0118],14)
bubut(T,'tombak__kuningan',[1.850,1.852,1.862,1.900,1.906],[.0106,.0134,.0128,.0128,.0106],14); bubut(T,'tombak__besi',[1.905,1.907,1.95,1.985,1.990],[.0104,.0128,.0110,.0086,.004],14)
for y0 in np.linspace(1.772,1.846,17): T.pipa('tombak__rotan',np.stack([.0116*np.cos(b),0*b+y0,.0116*np.sin(b)],1),.0024,True,ns=5)
ym=np.linspace(1.975,2.230,25); wm=np.interp(ym,[1.975,1.99,2.03,2.07,2.14,2.20,2.23],[.0060,.0090,.0215,.0240,.0170,.0080,.0003]); tm=np.interp(ym,[1.975,2.05,2.2,2.23],[.0058,.0044,.0024,.0002]); um=np.linspace(-1,1,9)
for z in(1,-1): S=np.stack([wm[:,None]*um,np.repeat(ym[:,None],9,1),z*tm[:,None]*(1-np.abs(um))**.9],-1); m=kisi(S); T.tambah('tombak__baja',m[:3] if m[1][:,2].sum()*z>0 else (m[0],-m[1],m[2][:,::-1]))
o=T.hasil(); al=np.concatenate([m[0] for m in o.values()]); print('tombak cm',(np.ptp(al,axis=0)*100).round(1)); simpan('tombak.npy',{n_:m[:3] for n_,m in o.items()}); jumlah(o)
