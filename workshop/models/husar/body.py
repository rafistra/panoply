# pelat dada dan punggung dengan empat bilah bergerigi, hiasan kuningan, dua lambang, tali, pemegang sayap, dan pelindung leher dua pelat -> torso.npy, luar_badan.npz
from fluting import *
q=np.load(SINI+'luar_rantai.npz'); lo,h=q['lo'],float(q['h']); bd=q['rb']; X0=np.abs(lo[0]+h*np.arange(bd.shape[0]))[:,None,None]; ybr=lo[1]+h*np.arange(bd.shape[1])[None,:,None]; bd=np.where((ybr>-.42)&(X0>.158),.2,bd).astype(F4)
CZ=-.012; K=Kaku(); W=np.radians; luar=lambda Q:(Q-[0,0,CZ])*[1,0,1]; ab=np.abs; pi_=np.pi
YS_=np.linspace(-.86,-.15,120); AL=np.linspace(0,2*pi_,145); r_=tabel_(bd,lo,h,CZ,-.86,-.15,3.,3.); R0=r_(AL[None],YS_[:,None])+.0040
yk=[-.86,-.76,-.70,-.66,-.60,-.54,-.48,-.40,-.33,-.26]; ax=PC(yk,[.200,.194,.188,.182,.172,.166,.167,.172,.163,.153])(YS_)[:,None]; azF=PC(yk,[.156,.148,.141,.135,.129,.128,.134,.140,.130,.106])(YS_)[:,None]; azB=PC(yk,[.168,.158,.148,.138,.126,.121,.127,.133,.129,.115])(YS_)[:,None]
s_,c_=ab(np.sin(AL))[None],np.cos(AL)[None]; pg=2.35; lon=((s_/ax)**pg+(ab(c_)/np.where(c_>0,azF,azB))**pg)**(-1/pg); i=[int(np.argmin(ab(YS_-y))) for y in(-.70,-.60,-.50,-.40,-.30)]; print('kain terhadap bentuk dasar mm (depan, sisi, belakang):',[((R0-lon)[j,[0,36,72]]*1000).round(0).tolist() for j in i])
R=np.maximum(R0,lon*(1-ss((YS_+.285)/.05))[:,None]); R=N.gaussian_filter(np.concatenate([R[:,:-1]]*3,1),(2.6,2.6),mode='nearest')[:,144:289]; R=np.maximum(R,R0-.0012); _f=RG((YS_,AL),R,bounds_error=False,fill_value=None)
def rr(t,y): t,y=np.broadcast_arrays(np.asarray(t,float),np.asarray(y,float)); return _f(np.stack([np.clip(y,YS_[0],YS_[-1]),np.mod(t,2*pi_)],-1)).reshape(t.shape)
lunas=lambda t,k=.0062,w=.085:k*np.exp(-ab(t)/w)
def S(t,y,o=0.): t,y=np.broadcast_arrays(np.asarray(t,float),np.asarray(y,float)); tt=np.mod(t+pi_,2*pi_)-pi_; r=rr(t,y)+o+lunas(tt); return np.stack([r*np.sin(t),y,CZ+r*np.cos(t)],-1)
def F(c,wt,y0,y1): return lambda a,b:(lambda a,b:S(c+wt*a,y0(a)+(y1(a)-y0(a))*(b+1)/2))(*np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)))
kst=lambda v:(lambda a:v+0*a); WF,WB=W(89.4),W(90.6)
ya1=lambda a:np.interp(ab(a),[0,.10,.24,.34,.42,.54,.66,.80,.92,1],[-.258,-.248,-.220,-.206,-.204,-.250,-.316,-.372,-.394,-.398]); yp1=lambda a:np.interp(ab(a),[0,.08,.20,.32,.42,.54,.66,.80,.92,1],[-.214,-.208,-.194,-.186,-.194,-.240,-.300,-.360,-.392,-.398])
# ================= pelat utama dan empat bilah; tepi atas bilah bergerigi seperti sisik =================
yc=[-.488,-.529,-.570,-.611]; naik=lambda a:.038*ab(a)**1.5; TF,TB_={},{}
bawah=lambda a:-.676+.040*ab(a)**1.5
def lame(nm,c,wt,G_):
    pelat(K,nm,F(c,wt,lambda a:yc[0]-.012+naik(a),ya1 if c==0 else yp1),luar,0.,None,53 if c==0 else 45,23,tepi=.0015)
    for i in range(4):
        ng=24; us=np.linspace(-1,1,ng*4+1); gr=lambda a,i=i:yc[i]+naik(a)+.0062*ab(np.cos(ng*pi_/2*(a+1)))**.7; y0=(lambda a,i=i:yc[i+1]-.014+naik(a)) if i<3 else bawah; of=.0018+.0016*i
        G=pelat(K,nm,F(c,wt,y0,gr),luar,of,lambda a,b,ng=ng:.0024*ab(np.cos(ng*pi_/2*(a+1)))**.8*np.exp(-((1-b)/.24)**2),us=us,vs=np.array([-1,-.3,.4,.72,.88,1.]),tepi=.0010,sisi='b' if i==3 else ''); G_[i]=G
        a=np.linspace(-.985,.985,90); y=yc[i]+naik(a)-.0062; [K.pipa(f'{nm}__baja_gelap',jarak_(p,.012)(p),.0008,ns=4) for p in(S(c+wt*a,y,of+.0003),S(c+wt*a,y-.0050,of+.0003))]
        P_=lambda a,o:S(c+wt*np.asarray(a),yc[i]+naik(np.asarray(a))-.0085,of+o)
        kt=np.array([-.36,0,.36]) if c==0 else np.array([-.40,.40]) 
        for a0 in kt:      # mawar kuningan persegi berkelopak
            ke=di_atas(lambda t,y:S(t,y),c+wt*a0,yc[i]+naik(a0)-.0085,of+.0004,luar,pi_/4); f=np.linspace(0,2*pi_,33)[:-1]; rm=.0118*(1+.13*np.cos(4*f)+.06*np.cos(8*f)); keping(K,f'{nm}__emas',np.stack([rm*np.cos(f),rm*np.sin(f)],1),0,.0014,ke,.0008); p=ke(np.array([[0,0,.0014],[0,0,.0024]])); paku(K,f'{nm}__emas',p[:1],p[1]-p[0],.0050,.0036)
        for a0 in(-.915,.915): p=P_(a0,.0004); paku(K,f'{nm}__emas',p[None],luar(p),.0064,.0052)
lame('dada',0.,WF,TF); lame('punggung',pi_,WB,TB_)
# ================= jalur kuningan berpola di leher, ketiak, dan tepi bawah =================
def jalur(nm,c,wt,yf,a0,a1,lebar,n,off=.0012,arah=1.,mutiara=True,jns='emas_pola'):      # jalur di sisi dalam garis tepi y=yf(a); lebar(s) dengan s 0..1
    a=np.linspace(a0,a1,n); r=.165; x,y=r*wt*a,yf(a); d=np.stack([np.gradient(x),np.gradient(y)],1); d/=np.linalg.norm(d,axis=1,keepdims=True); m=np.stack([d[:,1],-d[:,0]],1)*arah; s=np.r_[0,np.cumsum(np.hypot(np.diff(x),np.diff(y)))]; w=lebar(s/s[-1])
    m=N.gaussian_filter1d(m,2.,axis=0,mode='nearest'); m/=np.linalg.norm(m,axis=1,keepdims=True); v=np.linspace(0,1,7); G=S(c+wt*a[:,None]+m[:,:1]*w[:,None]*v/r,y[:,None]+m[:,1:]*w[:,None]*v,off); uv=np.stack([np.repeat(s[:,None],7,1),w[:,None]*v],-1)/.040; M_=kisi(G); M_=M_ if (M_[1].reshape(G.shape)*luar(G)).sum()>0 else (M_[0],-M_[1],M_[2][:,::-1]); K.tambah(f'{nm}__{jns}',(M_[0],M_[1],M_[2],uv.reshape(-1,2)))
    for L_,rj in((G[:,0],.0024),(G[:,-1],.0011)): p=jarak_(L_,.011)(L_); K.pipa(f'{nm}__emas',p,rj,ns=5)
    if mutiara: L_=S(c+wt*a+m[:,0]*.0060/r,y+m[:,1]*.0060,off); p=jarak_(L_,.0090)(L_); mutiara_(K,f'{nm}__emas',p,luar(p),.0024,.0019)
lid=lambda s:.0125+.034*np.exp(-((s-.5)/.085)**2)+.013*np.exp(-((ab(s-.5)-.17)/.055)**2)      # lidah hiasan di tengah leher
kup=lambda s:.0125+.026*np.exp(-((s-.44)/.13)**2)+.010*np.exp(-((ab(s-.44)-.20)/.05)**2)
jalur('dada',0.,WF,ya1,-.385,.385,lid,81); jalur('dada',0.,WF,ya1,.43,.995,kup,55); jalur('dada',0.,WF,lambda a:ya1(a),-.43,-.995,kup,55,arah=-1.); jalur('punggung',pi_,WB,yp1,-.385,.385,lambda s:.0125+0*s,45); jalur('punggung',pi_,WB,yp1,.43,.995,lambda s:.0125+0*s,37); jalur('punggung',pi_,WB,yp1,-.43,-.995,lambda s:.0125+0*s,37,arah=-1.)
for nm,c,wt in(('dada',0.,WF),('punggung',pi_,WB)): jalur(nm,c,wt,bawah,-.995,.995,lambda s:.0115+0*s,65,off=.0078,arah=-1.)
# ================= dua lambang: salib ksatria di kanan pemakai, Maria di kiri =================
for sx,u0 in((-1,0.),(1,.5)):
    t0,y0=sx*W(27),-.402; ke=di_atas(lambda t,y:S(t,y),t0,y0,.0,luar); rd=.0375; f=np.linspace(0,2*pi_,41); g=np.linspace(0,1,8); q=np.stack([np.outer(g,np.cos(f))*rd,np.outer(g,np.sin(f))*rd,np.repeat((.0050-.0032*g**4)[:,None],41,1)],-1); G=ke(q.reshape(-1,3)).reshape(q.shape); m=kisi(G); m=m if (m[1].reshape(G.shape)*luar(G)).sum()>0 else (m[0],-m[1],m[2][:,::-1]); uv=np.stack([u0+.25+q[...,0]/rd*.248,.5-q[...,1]/rd*.496],-1); K.tambah('dada__lambang',(m[0],m[1],m[2],uv.reshape(-1,2))); K.pipa('dada__emas',ke(np.stack([rd*np.cos(f[:-1]),rd*np.sin(f[:-1]),0*f[:-1]+.0014],1)),.0016,True,ns=6)
# ================= tali samping dan tali bahu bergesper =================
def gesper(p,n,t,w,lw=.018,lt=.022): q4=bulatkan(lt,lw+.004,.004,4); K.pipa('dada__emas',p+n*.0028+q4[:,:1]*t+q4[:,1:2]*w,.0016,True,ns=6); K.pipa('dada__emas',np.array([p+n*.0034+t*v for v in(-lt/2,lt/2)]),.0012,ns=5)
for s in(1,-1):
    for y in(-.440,-.560):
        t=np.linspace(W(73),W(107),15)*s; p=S(t,y+0*t); n=u_(luar(p)); p=p+n*(.0040 if y>-.47 else .0090); K.isi('dada__kulit',[Sj.pita(p,np.repeat([[0,1.,0]],15,0),.0024,.0085)]); i=6; gesper(p[i],n[i],u_(np.cross([0,1.,0],n[i])),np.array([0,1.,0])); [paku(K,f'{b_}__emas',(p[j]+n[j]*.0012)[None],n[j][None],.0034,.0024) for b_,j in(('dada',1),('punggung',-2))]
    a0=.375; A_=S(s*WF*a0,ya1(a0)-np.array([.040,.020,.004])); B_=S(pi_-s*WB*a0,yp1(a0)-np.array([.004,.020,.040])); nA,nB=[u_(luar(Q)+[0,.12,0]) for Q in(A_,B_)]; p=np.vstack([A_+nA*.0030,[(A_[-1]+B_[0])/2+[0,.0075,0]],B_+nB*.0018]); p=Cs(np.arange(7),p)(np.linspace(0,6,31)); K.isi('dada__kulit',[Sj.pita(p,np.repeat([[1.,0,0]],31,0),.0026,.0110)]); paku(K,'dada__emas',p[[1]],nA[:1],.0040,.0018); paku(K,'punggung__emas',p[[-2]],nB[-1:],.0040,.0018)
# ================= pemegang sayap di punggung: dua gelang besi per sisi =================
PG=[]
for s in(1,-1):
    for y in(-.330,-.455):
        t=pi_-s*.72; ke=di_atas(lambda t,y:S(t,y),t,y,.0,luar); keping(K,'punggung__besi',bulatkan(.030,.034,.006,4),.0014,.0026,ke,.0006); p=ke(np.array([[0,v,.0022] for v in(-.0115,.0115)])); nn=u_(ke(np.array([0,0,.01]))-ke(np.array([0,0,0.]))); paku(K,'punggung__emas',p,nn,.0030,.0022)
        o=ke(np.array([0,0,.0022])); d=u_(nn*[1,0,1]); K.pipa('punggung__besi',np.array([o,o+d*.020]),.0058,ns=9); PG.append((o,d))
np.savez(SINI+'pemegang.npz',o=np.array([a for a,_ in PG]),d=np.array([b for _,b in PG]))
# ================= pelindung leher: dua pelat di atas pelat dada, kerah pendek berlapis kulit merah =================
rt=np.load(SINI+'luar_atas.npz')['jk']; rt=np.minimum(rt,np.load(SINI+'luar_rantai.npz')['rt']).astype(F4); zz=lo[2]+h*np.arange(rt.shape[2])[None,None,:]; rk0=np.where(ybr>-.166+.034*ss((.035-zz)/.05),.2,rt).astype(F4); C0=np.array([0,-.420,CZ]); TH=np.linspace(-pi_,pi_,121); EV=W(np.linspace(0,84,71)); T_,E_=np.meshgrid(TH,EV,indexing='ij'); D=np.stack([np.cos(E_)*np.sin(T_),np.sin(E_),np.cos(E_)*np.cos(T_)],-1)
RK=radius(rk0,lo,h,np.broadcast_to(C0,D.shape),D,.34); sr=np.linspace(0,.33,150); Pq=C0+D[...,None,:]*sr[:,None]; t=np.arctan2(Pq[...,0],Pq[...,2]-CZ); d=np.hypot(Pq[...,0],Pq[...,2]-CZ)-rr(t,Pq[...,1])-lunas(t); at=ab(t)/(pi_/2); tp=np.where(at<=1,ya1(np.minimum(at,1)),yp1(np.clip(2-at,0,1))); ok=(d<0)&(Pq[...,1]<tp+.002); RP=np.where(ok.any(-1),sr[149-np.argmax(ok[...,::-1],-1)],0)
RG_=np.maximum(RK+.0040,RP+.0128); RG_=np.concatenate([RG_[:-1]]*3); RG_=np.maximum(N.gaussian_filter(N.maximum_filter(RG_,(3,3)),(3.,2.5),mode='nearest'),N.gaussian_filter(RG_,(1.2,1.2),mode='nearest'))[120:241]; _g=RG((TH,EV),RG_,bounds_error=False,fill_value=None)
def Sg(t,e,o=0.): t,e=np.broadcast_arrays(np.asarray(t,float),np.asarray(e,float)); r=_g(np.stack([np.mod(t+pi_,2*pi_)-pi_,np.clip(e,0,EV[-1])],-1)).reshape(t.shape)+o; return C0+r[...,None]*np.stack([np.cos(e)*np.sin(t),np.sin(e),np.cos(e)*np.cos(t)],-1)
def ev_y(t,y):      # sudut naik pada tinggi y
    e=W(np.linspace(2,82,161)); Y_=Sg(np.asarray(t,float)[...,None],e)[...,1]; Y_=np.maximum.accumulate(Y_,-1); return np.array([np.interp(yy,row,e) for yy,row in zip(np.broadcast_to(y,np.shape(t)).ravel(),Y_.reshape(-1,161))]).reshape(np.shape(t))
rg=lambda Q:Q-(C0+[0,-.10,0]); tl=np.linspace(-pi_,pi_,241); atl=ab(tl)
bwh=np.interp(np.degrees(atl),[0,15,40,62,80,96,112,140,165,180],[-.340,-.314,-.274,-.244,-.222,-.216,-.222,-.258,-.284,-.300]); EB=N.gaussian_filter1d(ev_y(tl,bwh),1.2,mode='wrap')
def cincin_(t,v): t=np.asarray(t,float); y=-.150+.030*v; x=.0800-.0010*v; return np.stack(np.broadcast_arrays(x*np.sin(t),y+.004*np.cos(t)*-1,-.020+(.0790-.001*v)*np.cos(t)),-1)
c0=radius(rt,lo,h,np.array([0,-.146,-.016]),np.stack([np.sin(tl),0*tl,np.cos(tl)],1),.16); print('kerah mm',(c0.min()*1000).round(),(c0.max()*1000).round())
rk_=N.gaussian_filter1d(N.maximum_filter1d(c0,9,mode='wrap'),5.,mode='wrap')+.0060; fk=lambda t:np.interp(np.mod(np.asarray(t,float)+pi_,2*pi_)-pi_,tl,rk_)
def kerah(t,y): r=fk(t)+.0040*np.clip((y+.150)/.03,0,1); return np.stack(np.broadcast_arrays(r*np.sin(t),y,-.016+r*np.cos(t)),-1)
# tepi dalam pelat: tempat permukaan bertemu kaki kerah
ET=[]
for t0 in tl: e=np.linspace(W(20),W(83),200); p=Sg(t0,e); d=np.hypot(p[:,0],p[:,2]+.016)-fk(t0); k=np.nonzero(d<0)[0]; ET.append(e[k[0]] if len(k) else e[-1])
ET=N.gaussian_filter1d(np.array(ET),2.,mode='wrap'); yf=Sg(tl,ET)[:,1]; print('kaki kerah y',yf.min().round(3),yf.max().round(3)); eb,et=[lambda t,V=V:np.interp(np.mod(np.asarray(t,float)+pi_,2*pi_)-pi_,tl,V) for V in(EB,ET)]; yfo=lambda t:np.interp(np.mod(np.asarray(t,float)+pi_,2*pi_)-pi_,tl,yf)
YT=lambda t:-.138+.022*ss((.55-np.cos(t))/1.1)
def Fg(c,wt,o):
    def f(a,b): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); t=c+wt*a; v=(b+1)/2; s=np.clip(v/.78,0,1); u=np.clip((v-.78)/.22,0,1); A=Sg(t,eb(t)+(et(t)-eb(t))*s,o+.0050*np.exp(-ab(np.mod(t+pi_,2*pi_)-pi_)/.09)); B_=kerah(t,yfo(t)+(YT(t)-yfo(t))*u)+[0,0,0]; B_=B_+(A-Sg(t,eb(t)+(et(t)-eb(t))*s))*0; m=ss(u/.25)[...,None]*(v>.78)[...,None]; return A*(1-m)+B_*m
    return f
vs=np.r_[np.linspace(-1,.56,15),np.linspace(.56,1,8)[1:]]
G1=pelat(K,'leher',Fg(0.,W(93),.0022),rg,0.,None,us=np.linspace(-1,1,61),vs=vs,tepi=.0013); G2=pelat(K,'leher',Fg(pi_,W(91),0.),rg,0.,None,us=np.linspace(-1,1,57),vs=vs,tepi=.0013)
for G,c,wt,o in((G1,0.,W(93),.0022),(G2,pi_,W(91),0.)):      # jalur kuningan di tepi bawah, lapisan kulit dan paku di kerah
    a=np.linspace(-.995,.995,71); p0=G(a,0*a-1); q_=G(a,0*a-.8); w=np.linalg.norm(q_-p0,axis=1); v=np.linspace(0,1,4); bb=-1+.2*(.0120/w)[:,None]*v; GG=G(np.repeat(a[:,None],4,1),bb); n=arah_(G,rg,np.repeat(a[:,None],4,1)*.99,bb); GG=GG+n*.0011; m=kisi(GG); m=m if (m[1].reshape(GG.shape)*n).sum()>0 else (m[0],-m[1],m[2][:,::-1]); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p0,axis=0),axis=1))]; K.tambah('leher__emas_pola',(m[0],m[1],m[2],(np.stack([np.repeat(s[:,None],4,1),.0120*v+0*bb],-1)/.040).reshape(-1,2))); [K.pipa('leher__emas',jarak_(GG[:,j],.011)(GG[:,j]),r_j,ns=5) for j,r_j in((0,.0023),(3,.0010))]; L_=GG[:,1]*.5+GG[:,2]*.5; L_=jarak_(L_,.0095)(L_); mutiara_(K,'leher__emas',L_,rg(L_),.0023,.0017)
    t=c+wt*np.linspace(-1,1,49); p=kerah(t,YT(t)+.0005); K.pipa('leher__kulit_merah',p,.0032,ns=7); p=kerah(t,YT(t)-.0070)+u_(p*[1,0,1])*.0006; K.isi('leher__kulit_merah',[Sj.pita(p+[0,.002,0],np.repeat([[0,1.,0]],49,0),.0020,.0095)]); k=np.arange(4,46,8); paku(K,'leher__emas',p[k]+u_(luar(p[k]))*.0012,luar(p[k]),.0032,.0024)
ke=di_atas(lambda a,b:G1(a,b),0.,-.22,.0004,rg,pi_/4); f=np.linspace(0,2*pi_,33)[:-1]; rm=.0135*(1+.13*np.cos(4*f)); keping(K,'leher__emas',np.stack([rm*np.cos(f),rm*np.sin(f)],1),0,.0014,ke,.0008); p=ke(np.array([[0,0,.0014],[0,0,.0024]])); paku(K,'leher__emas',p[:1],p[1]-p[0],.0050,.0036)
for s,nm in((1,'emas'),(-1,'baja_gelap')): p=G1(np.array(s*.965),np.array(-.05)); n=u_(rg(p)); paku(K,f'leher__{nm}',(p+n*.0006)[None],n,.0062,.0048)      # engsel di bahu kiri, kancing di bahu kanan
o=K.hasil(); simpan('torso.npy',{n:(m if n.endswith(('pola','lambang')) else m[:3]) for n,m in o.items()}); jumlah(o); np.savez(SINI+'luar_badan.npz',R=R+.008,YS=YS_,AL=AL,CZ=CZ,TH=TH,EV=EV,RG=RG_+.0045,C0=C0,EB=EB,tl=tl)
