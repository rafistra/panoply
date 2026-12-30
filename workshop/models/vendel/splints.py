# bilah besi pelindung: tujuh di tiap tulang kering, tujuh di lengan bawah kanan, dengan tali kulit, paku kuningan, dan rantai di ujungnya -> bilah.npy
from toolkit import *
W=np.radians; K=Kaku(); F4=np.float32; qb=np.load(SINI+'luar_bawah.npz'); qk=np.load(SINI+'luar_kaki.npz'); qa=np.load(SINI+'luar_atas.npz')
_a=np.linspace(0,2*np.pi,8)[:-1]
def paku(kk,nm,P_,N_,r=.0030,h=.0019):      # kepala paku bulat, ringan segitiganya
    for p,n in zip(np.atleast_2d(P_),u_(np.atleast_2d(N_))):
        a=u_(np.cross(n,[.31,.87,.38])); b=np.cross(n,a); rg=lambda q:np.cos(_a+q)[:,None]*a+np.sin(_a+q)[:,None]*b; v=np.vstack([p+rg(0)*r-n*.0006,p+rg(.45)*r*.72+n*h*.72,[p+n*h]]); no=np.vstack([u_(rg(0)+n*.25),u_(rg(.45)+n*.9),[n]]); i=np.arange(7); j=(i+1)%7; f=np.concatenate([np.stack([i,j,7+i],1),np.stack([j,7+j,7+i],1),np.stack([7+i,7+j,0*i+14],1)]); c=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]); k=(c*no[f[:,0]]).sum(1)<0; f[k]=f[k][:,::-1]; kk.tambah(nm,(v,no,f))
def bilah(kk,nm,C,E,Tn,Ax,s0,L,w,R,teb,sempit,off=0.,lengkung=.55,nu=5,tepi=None,bulat=(.10,.05)):
    """satu bilah: C(v) garis tengah di permukaan, E(v) arah luar, Tn(v) arah melintang; w(v) setengah lebar; hasil fungsi titik (a,v,jarak)"""
    def S(a,v,o=0.):
        a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); ww=w(v); kiri=ww; x=a*ww+(np.where(a>0,a,0)*tepi(v) if tepi else 0); return C(v)+Tn(v)*x[...,None]-E(v)*(lengkung*x**2/(2*R(v)))[...,None]+E(v)*(np.asarray(o)[...,None] if np.ndim(o) else o)
    return S
# ================= kaki =================
def kaki():
    k=Kaku(); lo,h=qb['lo'],float(qb['h']); F=np.minimum(qb['kaki'],.2); ys=np.arange(-1.15,-1.562,-.008); lo2,sp=qk['lo'],np.minimum(qk['sp'],.2); xs=lo[0]+h*np.arange(F.shape[0]); zs=lo[2]+h*np.arange(F.shape[2]); c=[]
    for y in ys: s=F[:,int(round((y-lo[1])/h)),:]<0; s[xs<.02]=0; i,j=np.where(s); c.append([xs[i].mean(),zs[j].mean()])
    c=N.gaussian_filter1d(np.array(c),4,axis=0,mode='nearest'); PC=lambda y:np.stack([np.interp(-y,-ys,c[:,0]),y,np.interp(-y,-ys,c[:,1])],-1)
    al=np.linspace(-np.pi,np.pi,73); Dr=np.stack([np.sin(al),0*al,np.cos(al)],-1); RT=[]
    for y in ys:
        ct=np.broadcast_to(PC(np.array(y)),Dr.shape); r=radius(F,lo,h,ct,Dr,.12); r2=radius(sp,lo2,h,ct,Dr,.075) if y<-1.505 else 0*r; RT.append(np.maximum(r,np.where(Dr[:,2]>-.3,r2,0)))
    RT=np.array(RT); RT[:,-1]=RT[:,0]; R0=RT.copy(); RT=np.concatenate([RT[:,:-1]]*3,1); RT=N.maximum_filter(RT,(5,3)); RT=N.gaussian_filter(RT,(5,2.2),mode='nearest')[:,72:145]; kur=np.maximum(R0-RT,0).max(); RT+=min(kur,.004)*.6; print('selisih rapat mm',round(kur*1000,1))
    from scipy.interpolate import RegularGridInterpolator as RG; fr=RG((-ys,al),RT,bounds_error=False,fill_value=None); rad=lambda t,y:fr(np.stack(np.broadcast_arrays(-np.asarray(y,float),np.mod(np.asarray(t,float)+np.pi,2*np.pi)-np.pi),-1)).reshape(np.broadcast(t,y).shape); Rb=RT[:,24:49].mean(1); RB=lambda y:np.interp(-np.asarray(y,float),-ys,Rb)
    Sr=lambda t,y,o=0.:(lambda t,y:PC(y)+np.stack([np.sin(t),0*t,np.cos(t)],-1)*(rad(t,y)+o)[...,None])(*np.broadcast_arrays(np.asarray(t,float),np.asarray(y,float)))
    # panjang dan lebar mengikuti tabel Arwidsson untuk grup 2 dan 3; empat lebar, tiga sempit berselang
    LB=[(.0210,.340),(.0100,.345),(.0195,.355),(.0098,.362),(.0195,.355),(.0100,.345),(.0210,.340)]; sela=.0036; W0=sum(2*a for a,_ in LB)+6*sela; x=-W0/2; atas=-1.176; OFB=.0040
    for i,(hw,L) in enumerate(LB):
        xc=x+hw; x+=2*hw+sela; sg=1 if xc>0 else -1; lebar=hw>.015; y0=atas-(.004+.010*abs(xc)/(W0/2)*1.); nv=17
        kec=lambda v:1-.17*v; yv=lambda v,y0=y0,L=L:y0-L*np.asarray(v,float); tv=lambda v,xc=xc,yv=yv:xc*kec(np.asarray(v))/RB(yv(v))
        vv=np.linspace(0,1,41); G=Sr(tv(vv),yv(vv),OFB); G=np.stack([np.polyval(np.polyfit(vv,G[:,j],3),vv) for j in range(3)],1); Ex=np.stack([np.sin(tv(vv)),0*vv,np.cos(tv(vv))],-1); T_=u_(np.gradient(G,axis=0)); Ex=u_(Ex-T_*(Ex*T_).sum(1,keepdims=True)); G+=Ex*max(0,((Sr(tv(vv),yv(vv),OFB-.0008)-G)*Ex).sum(1).max())
        it=lambda A:(lambda v:np.stack([np.interp(v,vv,A[:,j]) for j in range(3)],-1)); C,E=it(G),it(Ex); Tn=it(np.cross(np.array([0,1.,0]),Ex)); R=lambda v:RB(yv(v))
        uj=lambda v:np.sqrt(np.clip(1-np.clip((.022-v)/.022,0,1)**2*.80,0,1)); w=lambda v,hw=hw:hw*kec(v)*uj(np.asarray(v,float))
        tk=None
        if i in(0,6): tk=lambda v:.0042*np.clip((v-.255)/.012,0,1)*np.clip((.745-v)/.012,0,1)*np.sin(np.clip((v-.25)/.5,0,1)*np.pi)**.5
        s_=-1 if i==0 else 1; S=bilah(k,None,C,E,(lambda v,Tn=Tn,s_=s_:Tn(v)*s_),None,0,L,w,R,.0026,not lebar,tepi=tk); u0,u1=(.01,.49) if lebar else (.51,.99)
        k.lembar('bilahkaki__bilah',lambda a,v,S=S:S(a,v),np.linspace(-1,1,7),np.r_[0,.004,.012,.022,np.linspace(.06,1,nv)],0.,.0026,lambda Q:Q-PC(Q[...,1]),uv=lambda a,v,u0=u0,u1=u1:np.stack([u0+(a+1)/2*(u1-u0),v],-1))
        for v in(.075,.285,.50,.715,.925):
            aa=(-.62,-.21,.21,.62) if lebar else (-.42,.42); aa=np.array(aa); q=S(aa,np.full(len(aa),v),.0026); paku(k,'bilahkaki__kuningan',q,E(np.full(len(aa),v)),.0030 if lebar else .0027)
        BW=S(np.array([-.55,.55]) if lebar else np.array([0.]),np.full(2 if lebar else 1,.992),.0016)
        for b_ in BW: K_=PC(b_[1]); e=u_((b_-K_)*[1,0,1]); s=np.cross([0,1.,0],e); th=np.linspace(0,2*np.pi,9)[:-1]; k.pipa('bilahkaki__rantai',b_-[0,.0030,0]+np.outer(np.cos(th),e)*.0042+np.outer(np.sin(th),[0,1.,0])*.0052,.0009,True,ns=4)
    # tali kulit: tiga gelang di bawah bilah, dengan gesper besi di belakang luar
    for v in(.075,.50,.925):
        y0=atas-.006-.348*v; t=np.linspace(0,2*np.pi,61); dp=ss((np.cos(t)+.40)/.35); k.lembar('bilahkaki__tali_kulit',lambda a,b,y0=y0:Sr(a,y0+b*.0070,.0008+.0016*ss((np.cos(a)+.40)/.35)*0),t,np.linspace(-1,1,3),0.,.0024,lambda Q:(Q-PC(Q[...,1])))
        tb=W(152); k.lembar('bilahkaki__tali_kulit',lambda a,b,y0=y0:Sr(a,y0+b*.0066,.0034),np.linspace(tb-.55,tb+.12,8),np.linspace(-1,1,3),0.,.0022,lambda Q:(Q-PC(Q[...,1])))
        p=np.array([Sr(np.array(tb+a),np.array(y0+b),.0060) for a,b in((-.22,-.0095),(-.22,.0095),(.14,.0095),(.14,-.0095))]); p=np.concatenate([np.linspace(p[i],p[(i+1)%4],5)[:-1] for i in range(4)]); k.pipa('bilahkaki__besi',p,.0017,True,ns=6); k.pipa('bilahkaki__besi',np.array([Sr(np.array(tb+a),np.array(y0),o) for a,o in((.13,.0072),(-.05,.0072),(-.24,.0078))]),.0014,ns=5)
    # rantai pendek menutup punggung kaki
    g=Grid([0,yF-.02,-.13],[.32,-1.46,.20],.004); X,Y,Z=g.X,g.Y,g.Z; Q=np.stack([X,Y,Z],-1); f=np.minimum(sampel(F,lo,h,Q),sampel(sp,lo2,h,Q)).astype(F4); yb=float(atas-.006-.350); c0=PC(np.array(yb)); at=np.abs(np.arctan2(X-c0[0],Z-c0[2])); rs=np.sqrt((X-c0[0])**2+(Z-c0[2])**2)-float(RB(np.array(yb)))-.0035; atasr=np.where(Y>yb-.012,rs,.2)
    m=np.minimum(g.S(np.minimum(f-.0040,-.002+0*f+f*1.0),.005)-.0022,f-.0040); ku=np.maximum(rs-.0006,yb-.020-Y); kk_=.012; hh=np.clip(.5+.5*(m-ku)/kk_,0,1); m=(ku*hh+m*(1-hh)-kk_*hh*(1-hh)); m=g.S(m.astype(F4),.0035); m=np.minimum(m,f-.0034)
    bt=np.maximum((at-W(104))*.05,(Z-c0[2]-.086)); jala(g,'x__rantai',mx(m,-(m+.0048),Y-(yb+.006),(yb-.055)-Y+.0*Z,bt.astype(F4)),2600); v_,n_,f_=[np.asarray(a) for a in lapis.pop('x__rantai')[:3]]; k.tambah('bilahkaki__rantai',(v_,n_,f_)); return k.hasil()
KI=kaki()
for n,m in KI.items(): K.tambah(n,m); K.tambah(n,cermin([m])[0])
# ================= lengan bawah kanan (dihitung di sisi kiri, lalu dicerminkan) =================
def lengan():
    k=Kaku(); lo,h=qa['lo'],float(qa['h']); F=qa['lg'][::-1]; lo=np.array([-(lo[0]+h*(F.shape[0]-1)),lo[1],lo[2]]); f2=u_(P['hand']-P['elbow']); Lt=np.linalg.norm(P['hand']-P['elbow']); lat=u_(np.array([1.,0,0])-f2*f2[0]); dep=np.cross(f2,lat); dep=dep if dep[2]>0 else -dep; ss_=np.linspace(-.02,.300,41); al=np.linspace(-np.pi,np.pi,49); T_=MANEKIN['tangan'][0]; T_=T_[T_[:,0]<0]*[-1,1,1]
    g=Grid([.20,-.96,-.08],[.40,-.48,.20],.004); Q=np.stack([g.X,g.Y,g.Z],-1); dt=sampel(np.load(SINI+'medan.npz')['dA'],np.array([-.47,yF-.04,-.40]),.004,Q*[-1,1,1]).astype(F4)      # jarak ke kulit lengan dan tangan kanan
    PC=lambda s:P['elbow']+f2*np.asarray(s,float)[...,None]+lat*(.002*np.asarray(s)/.27)[...,None]; Dr=np.cos(al)[:,None]*lat+np.sin(al)[:,None]*dep; RT=[]
    for s in ss_: ct=np.broadcast_to(PC(np.array(s)),Dr.shape); r=radius(F,lo,h,ct,Dr,.085); r2=radius(dt,g.lo,g.h,ct,Dr,.055); RT.append(np.maximum(r,np.where(s>.235,np.minimum(r2,.034),0)))
    RT=np.array(RT); RT[:,-1]=RT[:,0]; R3=np.concatenate([RT[:,:-1]]*3,1); R3=N.maximum_filter(R3,(5,3)); RT=N.gaussian_filter(R3,(3.0,2.0),mode='nearest')[:,48:97]+.0008; from scipy.interpolate import RegularGridInterpolator as RG; fr=RG((ss_,al),RT,bounds_error=False,fill_value=None); rad=lambda t,s:fr(np.stack(np.broadcast_arrays(np.asarray(s,float),np.mod(np.asarray(t,float)+np.pi,2*np.pi)-np.pi),-1)).reshape(np.broadcast(t,s).shape); RB=lambda s:np.interp(s,ss_,RT[:,12:37].mean(1))
    Sr=lambda t,s,o=0.:(lambda t,s:PC(s)+(np.cos(t)[...,None]*lat+np.sin(t)[...,None]*dep)*(rad(t,s)+o)[...,None])(*np.broadcast_arrays(np.asarray(t,float),np.asarray(s,float)))
    # panjang dan lebar terbesar menurut tabel grup 1 (cm): dua sempit di tepi, lima melebar ke siku
    TB=[(27.5,1.4),(27.2,3.5),(23.9,2.9),(23.5,3.1),(24.1,3.2),(27.4,3.2),(23.5,1.3)]; us=.252; W0=[sum(b for _,b in TB)/100+6*.0030,7*.0142+6*.0026]; xa=xb=0.; tq=W(-8)
    for i,(L,b) in enumerate(TB):
        L=min(L/100,.262); hw=b/200; sempit=b<2; xA=xa+hw-W0[0]/2; xa+=2*hw+.0030; xB=xb+.0071-W0[1]/2; xb+=.0142+.0026; sv=lambda v,L=L:us-L*np.asarray(v,float); tv=lambda v,xA=xA,xB=xB:tq+(xB+(xA-xB)*np.clip((np.asarray(v,float)-.10)/.90,0,1))/RB(sv(v)); vv=np.linspace(0,1,41)
        G=Sr(tv(vv),sv(vv),.0040); G=np.stack([np.polyval(np.polyfit(vv,G[:,j],3),vv) for j in range(3)],1); Ex=np.cos(tv(vv))[:,None]*lat+np.sin(tv(vv))[:,None]*dep; T_1=u_(np.gradient(G,axis=0)); Ex=u_(Ex-T_1*(Ex*T_1).sum(1,keepdims=True)); G+=Ex*max(0,((Sr(tv(vv),sv(vv),.0030)-G)*Ex).sum(1).max()); it=lambda A:(lambda v:np.stack([np.interp(v,vv,A[:,j]) for j in range(3)],-1)); C,E,Tn=it(G),it(Ex),it(np.cross(f2,Ex)); R=lambda v:RB(sv(v))
        kepala=lambda v:np.interp(v,[0,.012,.035,.060,.080,.105,.125,.140,.160,.185,.210],[.0045,.0066,.0070,.0058,.0056,.0080,.0062,.0074,.0060,.0060,.0064]); w=lambda v,hw=hw:np.where(np.asarray(v)<.21,kepala(v),.0064+(hw-.0064)*np.clip((np.asarray(v,float)-.21)/.70,0,1)**.95)*np.sqrt(np.clip(1-np.clip((np.asarray(v,float)-.975)/.025,0,1)**2*.6,0,1)); tebal=lambda v:np.interp(v,[0,.03,.06,.105,.125,.14,.2,.24],[.0022,.0044,.0032,.0052,.0034,.0044,.0030,.0024])
        S=bilah(k,None,C,E,Tn,None,0,L,w,R,.0024,sempit); u0,u1=(.01,.49) if not sempit else (.51,.99); V_=np.r_[0,.006,.02,.035,.05,.06,.075,.092,.105,.117,.127,.14,.155,.17,.21,np.linspace(.28,.96,9),.98,.99,1]
        a_=np.linspace(-1,1,7); U,V=np.meshgrid(a_,V_,indexing='ij'); A=S(U,V,tebal(V)*(1-.35*np.abs(U)**3*(V<.21))); B=S(U,V,0.); nr=E(V)
        for G2,sg in((A,1),(B,-1)): m=kisi(G2); uv=np.stack([u0+(U+1)/2*(u1-u0),1-V],-1).reshape(-1,2); m=m[:3] if (m[1].reshape(G2.shape)*nr).sum()*sg>0 else (m[0],-m[1],m[2][:,::-1]); k.tambah('bilahlengan__bilah',m+(uv,))
        for A1,B1,d in((A[0],B[0],-Tn(V_)),(A[-1],B[-1],Tn(V_)),(A[:,0],B[:,0],np.tile(f2,(7,1))),(A[:,-1],B[:,-1],np.tile(-f2,(7,1)))): G2=np.stack([A1,B1]); m=kisi(G2); m=m[:3] if (m[1].reshape(G2.shape)*d[None]).sum()>0 else (m[0],-m[1],m[2][:,::-1]); k.tambah('bilahlengan__bilah',m+(np.tile([[u0+.02,.5]],(len(m[0]),1)),))
        q=S(np.array([-.55,.55]),np.full(2,.105),.0044); paku(k,'bilahlengan__besi',q,E(np.full(2,.105)),.0011,.0009)
        for v,aa in((.36,[-.45,.45]),(.90,[0.] if (sempit or i in(1,2)) else [-.40,.40])): q=S(np.array(aa),np.full(len(aa),v),.0024); paku(k,'bilahlengan__kuningan',q,E(np.full(len(aa),v)),.0028 if not sempit else .0025)
        b_=S(np.array(0.),np.array(.006),.0012); e=E(np.array(0.)); th=np.linspace(0,2*np.pi,9)[:-1]; k.pipa('bilahlengan__rantai',b_+f2*.0036+np.outer(np.cos(th),e)*.0042+np.outer(np.sin(th),f2)*.0052,.0009,True,ns=4)
    for s0 in(.168,.030):
        t=np.linspace(-np.pi,np.pi,53); ru=lambda Q:Q-PC((Q-P['elbow'])@f2); k.lembar('bilahlengan__tali_kulit',lambda a,b,s0=s0:Sr(a,s0+b*.0068,.0008),t,np.linspace(-1,1,3),0.,.0024,ru); tb=np.pi+tq; k.lembar('bilahlengan__tali_kulit',lambda a,b,s0=s0:Sr(a,s0+b*.0064,.0034),np.linspace(tb-.30,tb+.65,9),np.linspace(-1,1,3),0.,.0022,ru)
        p=np.array([Sr(np.array(tb+a),np.array(s0+b),.0060) for a,b in((-.16,-.0092),(-.16,.0092),(.18,.0092),(.18,-.0092))]); p=np.concatenate([np.linspace(p[i],p[(i+1)%4],5)[:-1] for i in range(4)]); k.pipa('bilahlengan__besi',p,.0016,True,ns=6); k.pipa('bilahlengan__besi',np.array([Sr(np.array(tb+a),np.array(s0),o) for a,o in((-.15,.0072),(.05,.0072),(.22,.0078))]),.0013,ns=5)
    # rantai punggung tangan, tergantung pada ujung bilah
    X,Y,Z=g.X,g.Y,g.Z; a=(X-P['hand'][0])*fdir[0]+(Y-P['hand'][1])*fdir[1]+(Z-P['hand'][2])*fdir[2]; s2=(Q-P['elbow'])@f2; Fl=sampel(F,lo,h,Q); jb=P['finger-2-1']-P['finger-5-1']; dor=u_(np.cross(fdir,jb)); dor=dor*np.sign(dor@lat); yl=(Q-P['hand']-fdir*.045)@dor; tl=u_(jb-fdir*(jb@fdir)); lr=(Q-(P['finger-2-1']+P['finger-5-1'])/2)@tl
    rj=np.sqrt(((Q-PC(s2))**2).sum(-1))-np.interp(s2,[.20,.250,.300],[float(RB(.25)),float(RB(.25)),.014])-.0014; rj=np.maximum(rj,s2-.300); halus=lambda p,q,k:(lambda t:p*t+q*(1-t)-k*t*(1-t))(np.clip(.5+.5*(q-p)/k,0,1))      # dari pergelangan yang tebal menyempit halus ke punggung tangan
    f=halus(dt-.0046,rj-.0030,.022); f=g.S(f.astype(F4),.0045); f=np.minimum(f,dt-.0042)
    ujung=a-(.092-.35*np.clip(np.abs(lr)-.018,0,.05)); jala(g,'x__rantai',mx(f,-(f+.0044),ujung.astype(F4),(.243-s2).astype(F4),(-.004-yl-.10*np.clip(.03-a,0,.05)).astype(F4),(lr-.040).astype(F4)),3200); m=[np.asarray(a_) for a_ in lapis.pop('x__rantai')[:3]]; k.tambah('bilahlengan__rantai_tangan',m); return k.hasil()
for n,m in lengan().items(): K.tambah(n,cermin([m])[0])
o={n:(m[:4] if n.endswith('__bilah') else m[:3]) for n,m in K.hasil().items()}; simpan('bilah.npy',o); jumlah(o)
