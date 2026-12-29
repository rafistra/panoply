# bagian kaku Mamluk -> mam_zirah.npy (alat bantu dipinjam dari sam_armour.py)
_s=open('sam_armour.py').read(); _a=_s[:_s.index("KN=np.load('sam_kain.npy'")].replace('sam_medan.npz','mam_medan.npz'); exec(_a)
_i=_s.index("from scipy.interpolate import CubicSpline as Cs\ndef grad"); exec(_s[_i:_s.index("# ================= badan zirah")])
_i=_s.index("def panah("); exec(_s[_i:_s.index("for i in range(15): a=(i%8")])
import weapons as Sj
W=np.radians; lace=lambda k,n:np.ones(3); g1=lambda a,s=3,m='nearest':N.gaussian_filter1d(a,s,mode=m)
_t=tambah
def tambah(nm,m): _t(nm.replace('__sane','__jawshan'),m)   # baris() memakai nama bahan samurai
def lapik(nm,S,us,vs,off,teb,rujuk,mat='kulit',sk=.16):
    for m in lembar(S,us,vs,off,teb,lambda L,V:np.stack([L/sk,V*0+np.linspace(0,1,V.shape[1])[None]],-1),np.array([.1,.1]),None,rujuk): _t(f'{nm}__{mat}',m)
def bing(nm,S,us,vs,off,r,rujuk,mat='emas'):
    P=np.concatenate([np.stack([us,us*0+vs[0]],1),np.stack([vs*0+us[-1],vs],1)[1:],np.stack([us,us*0+vs[-1]],1)[::-1][1:],np.stack([vs*0+us[0],vs],1)[::-1][1:-1]]); q=S(P[:,0],P[:,1]); n=normal(S,P[:,0],P[:,1]); n=n if (n*rujuk(q)).sum()>0 else -n; pipa(nm,q+n*off,r,True,mat=mat)
# ================= jawshan =================
ys=np.linspace(-.20,-.66,47); rs=np.arange(.02,.36,.002)
def tepi(y,th): p=np.stack([rs*np.sin(th),rs*0+y,-.02+rs*np.cos(th)],1); f=at(p); i=np.where(f>0)[0]; return rs[i[0]] if len(i) else rs[-1]
zf=np.array([max(tepi(y,W(t))*np.cos(W(t)) for t in(-24,-12,0,12,24)) for y in ys]); zb=np.array([max(tepi(y,W(180+t))*np.cos(W(t)) for t in(-30,-20,-10,0,10,20,30)) for y in ys]); zb=np.minimum(zb,.170); xs_=np.array([max(tepi(y,W(90+t))*np.cos(W(t)) for t in(-16,0,16)) if -.60<y<-.50 else 0 for y in ys]); xs_=np.minimum(xs_,.215); print('lebar',xs_.max().round(3),'depan',zf.max().round(3),'belakang',zb.max().round(3))
zf2=g1(np.maximum(zf+.008,(zf.max()+.008)*np.clip(1-(ys+.42)*1.0,0,1)*np.clip(1+(ys+.42)*.35,.90,1))); zb2=g1(np.maximum(zb+.010,(zb.max()+.010)*np.clip(1-(ys+.40)*.9,0,1)*np.clip(1+(ys+.42)*.35,.90,1))); ax2=max(.172,xs_.max()+.007); FZ=lambda y:np.interp(-y,-ys,zf2); BZ=lambda y:np.interp(-y,-ys,zb2)
def Sdo(th,y,tambahan=0.): s,c=np.sin(th),np.cos(th); z_=np.where(c>=0,FZ(y),BZ(y)); n=2.7; r=1/((np.abs(s)/ax2)**n+(np.abs(c)/z_)**n)**(1/n)+tambahan; return np.stack([r*s,y+0*r,-.02+r*c],-1)
# badan zirah mengikuti mantel: permukaan mantel dihaluskan, tidak pernah lebih luar dari bentuk dasar
Sd0=Sdo; tG=np.linspace(0,2*np.pi,145); rB=np.array([[tepi(y,t) for y in ys] for t in tG[:-1]]); rD=np.linalg.norm(Sd0(tG[:-1,None],ys[None])*[1,0,1]+[0,0,.02],axis=-1); rB=np.minimum(rB,rD); rT=N.grey_closing(np.pad(rB,((20,20),(12,12)),mode='edge'),(9,13)); rT[:20]=rT[-40:-20]; rT[-20:]=rT[20:40]; rT=N.gaussian_filter(rT,(2.,2.2))[20:-20,12:-12]; rT=np.maximum(rT,rB-.001)+.0055; rT=np.minimum(rT,rD+.002); print('renggang lama/baru mm',((rD-rB)[:18,10:].mean()*1000).round(1),((rT-rB)[:18,10:].mean()*1000).round(1))
from scipy.interpolate import RectBivariateSpline as _Rb
_f=_Rb(np.concatenate([tG[:-1]-2*np.pi,tG[:-1],tG[:-1]+2*np.pi]),-ys,np.concatenate([rT]*3),kx=3,ky=3,s=0)
def Sdo(th,y,tambahan=0.): th,y=np.broadcast_arrays(np.asarray(th,float),np.asarray(y,float)); r=_f.ev(th%(2*np.pi),-np.clip(y,ys[-1],ys[0]))+tambahan; return np.stack([r*np.sin(th),y+0*r,-.02+r*np.cos(th)],-1)
X_=[.100]
def _zx(y,b,x): X_[0]=x; q=_z(y,b); X_[0]=.100; return q
def _z(y,b):
    t=W(np.linspace(0,60,121)); q=Sdo((np.pi-t) if b else t,np.array(float(y))); return abs(np.interp(X_[0],q[:,0],q[:,2])+.02)
FZ=lambda y:_z(y,0); BZ=lambda y:_z(y,1)
YA,YB_=-.420,-.640; H=np.linspace(YA,YB_,5); lu=lambda Q:(Q-[0,0,-.02])*[1,0,1]
baris('jawshan',Sdo,W(2.2),W(357.8),H,lu,124,hishi=False)
arm=lambda y:np.asarray(y,float)*0+W(43); Hd,Hb=np.linspace(-.300,YA,3),np.linspace(-.248,YA,4)
baris('jawshan',Sdo,W(2.2),arm,Hd,lu,24,hishi=False); baris('jawshan',lambda t,y:Sdo(-t,y),W(2.2),arm,Hd,lu,24,hishi=False)
baris('jawshan',lambda t,y:Sdo(t+np.pi,y),lambda y:-arm(y),arm,Hb,lu,44,hishi=False)
_ar=arm; arm=lambda y:_ar(y)+W(2.0)
# bis kulit di tepi atas, ketiak, dan bukaan depan
oa=.0095
for sg in(1,-1):
    y=np.linspace(-.300,YA,8); p=[Sdo(np.array(sg*W(2.2)),np.array(q),oa) for q in np.linspace(YB_,-.300,18)]+[Sdo(np.array(sg*t),np.array(-.300),oa) for t in np.linspace(W(4),arm(-.300),10)]+[Sdo(np.array(sg*arm(q)),np.array(q),oa) for q in y[1:]]+[Sdo(np.array(sg*t),np.array(YA),oa) for t in np.linspace(arm(YA),np.pi-arm(YA),12)[1:]]+[Sdo(np.array(sg*(np.pi-arm(q))),np.array(q),oa) for q in np.linspace(YA,-.248,10)[1:]]+[Sdo(np.array(sg*(np.pi-t)),np.array(-.248),oa) for t in np.linspace(arm(-.248),0,12)[1:]]
    pipa('jawshan',np.array(p),.0040,mat='merah')
for y in(-.325,-.385,-.450,-.515,-.580):   # tali penutup di depan
    a=np.linspace(-1,1,12); S=lambda a,v,y=y:Sdo(a*W(13),y+.0085*v,.0105); lapik('jawshan',S,a,np.array([-1,-.3,.3,1.]),0.,.0028,lambda Q:Q*[0,0,1.]); c=Sdo(np.array(W(4)),np.array(y),.0150); q=np.array([[-1,-1],[1,-1],[1,1],[-1,1]])*[.0095,.0110]; pipa('jawshan',np.stack([c[0]+q[:,0],c[1]+q[:,1],c[2]+0*q[:,0]],1),.0019,True,ns=6)
# tali bahu
CW=np.array([-.300,-.020]); y1,y2=-.326,-.276; fE=np.pi-np.arctan2(y2-CW[0],BZ(y2)); ph_=np.linspace(np.arctan2(y1-CW[0],FZ(y1)),fE,46); bb_=np.linspace(-1,1,7); rr=np.arange(.245,.03,-.0015); WG={}
for sg in(1,-1):
    X=sg*(.100+.024*bb_); R=np.zeros((len(ph_),7))
    for i,ph in enumerate(ph_):
        for j,x in enumerate(X): f=at(np.stack([rr*0+x,CW[0]+rr*np.sin(ph),CW[1]+rr*np.cos(ph)],1)); k=np.where(f<0)[0]; R[i,j]=rr[k[0]] if len(k) else .03
    R=N.gaussian_filter1d(R,1.2,0,mode='nearest'); al=R.mean(1); be=(R*bb_).sum(1)/(bb_**2).sum(); be=g1(be,2); al=g1(al+(R-al[:,None]-be[:,None]*bb_).max(1),1.6)+.0035
    r0,r1=np.hypot(y1-CW[0],FZ(y1))+.0125,np.hypot(y2-CW[0],BZ(y2))+.0125; hl=lambda t:t*t*(3-2*t); k0=np.clip((ph_-ph_[0])/W(34),0,1); k1=np.clip((ph_[-1]-ph_)/W(32),0,1); al=np.maximum(al,al*hl(k0)+r0*(1-hl(k0))); al=np.maximum(al,al*hl(k1)+r1*(1-hl(k1))); al=g1(al,1.2); c0=(y1-CW[0]); hz_=lambda y,b,x:np.hypot(y-CW[0],_zx(y,b,x)); b0=(hz_(y1,0,.124)-hz_(y1,0,.076))/2; b1=(hz_(y2,1,.124)-hz_(y2,1,.076))/2; k2=np.clip((ph_-ph_[0])/W(16),0,1); k3=np.clip((ph_[-1]-ph_)/W(16),0,1); be=be*hl(k2)*hl(k3)+b0*(1-hl(k2))+b1*(1-hl(k3))
    def Sw(a,b,sg=sg,al=al,be=be): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); r_=np.interp(a,ph_,al)+np.interp(a,ph_,be)*b; return np.stack([sg*(.100+.024*b),CW[0]+r_*np.sin(a),CW[1]+r_*np.cos(a)],-1)
    WG[sg]=Sw; rj=lambda Q:Q-[0,CW[0],CW[1]]*np.array([0,1,1])-Q*[1,0,0]; vs=np.linspace(-1,1,5); lapik('jawshan',Sw,ph_,vs,.001,.0045,rj); bing('jawshan',Sw,ph_,vs,.0030,.0026,rj,'merah'); q=Sw(ph_[1],0.); bola('jawshan',q+[0,.004,.006],.0085,'emas',(1,1,.6)); q=Sw(ph_[-2],0.); bola('jawshan',q+[0,.004,-.006],.0085,'emas',(1,1,.6))
# lempeng bahu: menggantung di lengan atas, diikat di atas siku
S0,E0=np.array([.186,-.275-NK,-.033]),np.array([.252,-.518-NK,-.035]); L1=np.linalg.norm(E0-S0); f1=(E0-S0)/L1; o1=u_(np.array([1.,0,0])-f1*f1[0]); q1=np.cross(f1,o1); aa=np.linspace(-1,1,33); vv=np.linspace(-.30,.86,30); rA=np.arange(.14,.03,-.0015); tb_=np.zeros((33,30))
for i,a in enumerate(aa):
    for j,v_ in enumerate(vv): d=o1*np.cos(a*W(82))+q1*np.sin(a*W(82)); f=at(S0+f1*v_*L1+rA[:,None]*d); k=np.where(f<0)[0]; tb_[i,j]=rA[k[0]] if len(k) else .03
tb_=N.gaussian_filter(np.maximum(N.grey_closing(tb_,(5,5)),tb_),1.2,mode='nearest')+.0030; from scipy.interpolate import RegularGridInterpolator as Rg; Rt_=Rg((aa,vv),tb_,bounds_error=False,fill_value=None)
for sd,sg in(('ki',1),('ka',-1)):
    m_=np.array([sg,1,1])
    def Sl(a,v,m_=m_): a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); r=Rt_(np.stack([np.clip(a,-1,1),np.clip(v,-.30,.86)],-1)).reshape(a.shape); d=o1*np.cos(a*W(82))[...,None]+q1*np.sin(a*W(82))[...,None]; return (S0+f1*(v*L1)[...,None]+r[...,None]*d)*m_
    rj=lambda Q,m_=m_:Q-(S0+f1*np.clip((Q*m_-S0)@f1,0,L1)[...,None])*m_
    baris('bahu_'+sd,Sl,lambda v:-.80-.15*np.clip(v,0,1),lambda v:.80+.15*np.clip(v,0,1),np.linspace(-.24,.80,6),rj,30,hishi=False)
    ed=[Sl(np.array(s_*(.80+.15*max(v,0))),np.array(v)) for s_,V_ in((-1,np.linspace(-.24,.80,18)),) for v in V_]+[Sl(np.array(a),np.array(.80)) for a in np.linspace(-.92,.92,20)[1:-1]]+[Sl(np.array(.80+.15*max(v,0)),np.array(v)) for v in np.linspace(.80,-.24,18)]+[Sl(np.array(a),np.array(-.24)) for a in np.linspace(.80,-.80,16)[1:-1]]; ed=np.array(ed); pipa('bahu_'+sd,ed+u_(rj(ed))*.0085,.0036,True,mat='merah')
    for a_,ph in((.42,W(72)),(-.42,W(112))):   # gantungan kulit pipih, berbaring di bahu
        A_=Sl(np.array(a_),np.array(-.13)); A_=A_+u_(rj(A_))*.0125; B_=WG[sg](ph,.35); B_=B_+grad(B_[None])[0]*.0055; n_=26; p=A_+(B_-A_)*np.linspace(0,1,n_)[:,None]; e_=at(p[[0,-1]]); q_=np.linspace(0,1,n_); h_=np.maximum(np.interp(q_,[0,.30,.42],[e_[0],e_[0],.0052]),np.interp(q_,[.62,.74,1],[.0052,e_[1],e_[1]])); h_=g1(h_,1.2)
        for _ in range(25): p[1:-1]=(p+grad(p)*(h_-at(p))[:,None])[1:-1]; p[1:-1]=.6*p[1:-1]+.2*(p[2:]+p[:-2])
        p[1:-1]=(p+grad(p)*np.maximum(h_-at(p),0)[:,None])[1:-1]; _t('bahu_'+sd+'__kulit',Sj.pita(p,np.cross(np.gradient(p,axis=0),grad(p)),.0038,.0085)); bola('bahu_'+sd,p[1]+grad(p[1:2])[0]*.0020,.0048,'emas',(1,1,1))
    tt=np.linspace(-np.pi,np.pi,61)
    for v0,tg_,nm_,mt_ in((.70,.028,'bahu_'+sd,'kulit'),):   # ikat kulit di atas siku
        R_=np.zeros((60,3)); vv3=v0+np.array([-tg_,0,tg_])
        for i,t in enumerate(tt[:-1]):
            d=o1*np.cos(t)+q1*np.sin(t)
            for j,v_ in enumerate(vv3):
                ra=np.arange(.030,.075,.001); f=at(S0+f1*v_*L1+ra[:,None]*d); k=np.where(f>0)[0]; r_=(ra[k[0]] if len(k) else .060)+(.0022 if mt_=='kulit' else .0032); a=t/W(82); R_[i,j]=max(r_,Rt_([[a,v_]])[0]+.0110) if abs(a)<.96 and mt_=='kulit' else r_
        R_=np.maximum(N.gaussian_filter1d(R_,1.0,0,mode='wrap'),R_-.0010); R_=np.concatenate([R_,R_[:1]])
        def Sk_(t,v,m_=m_,v0=v0,tg_=tg_,R_=R_): t,v=np.broadcast_arrays(np.asarray(t,float),np.asarray(v,float)); r_=np.array([[np.interp(t[i,j],tt,R_[:,0])*(1-v[i,j])/2+np.interp(t[i,j],tt,R_[:,2])*(1+v[i,j])/2 for j in range(t.shape[1])] for i in range(t.shape[0])]); d=o1*np.cos(t)[...,None]+q1*np.sin(t)[...,None]; return (S0+f1*((v0+tg_*v)*L1)[...,None]+r_[...,None]*d)*m_
        lapik(nm_,Sk_,tt,np.linspace(-1,1,3),0.,.0028 if mt_=='kulit' else .0016,rj,mt_)
# empat lempeng paha
yE=-.930; TH=np.linspace(0,2*np.pi,73)
def rb(y): r=np.array([tepi(y,t) for t in TH[:-1]]); r=np.maximum(r,.17); r=N.maximum_filter1d(r,5,mode='wrap'); return g1(r,3,'wrap')
RB=np.append(rb(yE),0); RM=np.append(rb(-.78),0); RB[-1]=RB[0]; RM[-1]=RM[0]
for i,tc in enumerate((W(46),W(134),W(226),W(314))):
    w_=W(41.5)
    def Sp(a,v,tc=tc):
        a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); t=(tc+a*w_)%(2*np.pi); y=-.672+(yE+.672)*v; A=np.linalg.norm(Sdo(t,np.full(t.shape,-.64),.001)*[1,0,1]+[0,0,.02],axis=-1); vm=(-.78+.672)/(yE+.672); r=np.where(v<vm,A+(np.maximum(np.interp(t,TH,RM)+.008,A+.004)-A)*v/vm,0); r2=np.maximum(np.interp(t,TH,RM)+.008,A+.004); r3=np.maximum(np.interp(t,TH,RB)+.008,r2+.006); r=np.where(v<vm,r,r2+(r3-r2)*(v-vm)/(1-vm)); return np.stack([r*np.sin(t),y,-.02+r*np.cos(t)],-1)
    baris('jawshan',Sp,-1,1,np.linspace(0,1,6),lu,34,hishi=False); us=np.linspace(-1,1,26); vs=np.linspace(0,1,14); bing('jawshan',Sp,us,vs,.0085,.0036,lu,'merah')
    lapik('jawshan',lambda a,v,tc=tc:Sdo(tc+a*W(40),-.634-.050*v,-.002),np.linspace(-1,1,26),np.linspace(0,1,3),0.,.003,lu)
# ================= sabuk hiyasa =================
off=.0125; Sb=lambda t,v:Sdo(t,-.606+.0130*v,off); t=np.linspace(0,2*np.pi,121); lapik('hiyasa',Sb,t,np.linspace(-1,1,4),0.,.0030,lu)
for t in W(np.arange(12,360,24)):
    c=Sdo(np.array(t),np.array(-.606),off+.0030); n=u_((c-Sdo(np.array(t),np.array(-.606),0.))); e1=np.array([0,1.,0]); e2=np.cross(e1,n); a=np.arange(20)*2*np.pi/20; rr_=np.array([.0165,.0160,.0120,.0105,.0060,0]); zz=np.array([0,.0022,.0030,.0018,.0042,.0046]); G=c+(rr_[:,None,None]*(np.cos(a)[None,:,None]*e1+np.sin(a)[None,:,None]*e2))+zz[:,None,None]*n; m=kisi(G,True); m=m if (m[1]@n).sum()>0 else (m[0],-m[1],m[2][:,::-1]); tambah('hiyasa__emas',m)
# ================= pedang lengkung, sarung, busur: ruang lokal =================
def loft(y,x,w,t,nj=18,pang=2.,z=0.):
    y=np.asarray(y,float); x,w,t=[np.broadcast_to(np.asarray(q,float),y.shape) for q in(x,w,t)]; T=u_(np.stack([np.gradient(x,y),np.ones_like(y),0*y],1)); Nn=np.stack([T[:,1],-T[:,0],0*y],1); a=np.arange(nj)*2*np.pi/nj; c,s=np.cos(a),np.sin(a); c=np.sign(c)*abs(c)**(2/pang); s=np.sign(s)*abs(s)**(2/pang); P=np.stack([x,y,0*y+z],1); S=P[:,None]+Nn[:,None]*(w[:,None]*c)[...,None]+np.array([0,0,1.])*(t[:,None]*s)[...,None]; v,n,f=kisi(S,True); cc=np.repeat(P,nj,0)
    if ((v-cc)*n).sum()<0: n,f=-n,f[:,::-1]
    out=[(v,n,f)]
    for e,sg in((0,-1),(-1,1)):
        q=np.vstack([S[e],S[e].mean(0)]); k=np.arange(nj); f=np.stack([k,(k+1)%nj,np.full(nj,nj)],1); fn=np.cross(q[f[0,1]]-q[f[0,0]],q[f[0,2]]-q[f[0,0]]); d=T[e]*sg; out.append((q,np.tile(d,(nj+1,1)),f if fn@d>0 else f[:,::-1]))
    return out
def isi(nm,L):
    for m in L: tambah(nm,m)
GP,YB,LB=.056,.066,.800; cx=lambda y:.070*np.maximum(np.asarray(y,float)-YB,0)**2
y=np.linspace(YB-.004,YB+LB,60); q=(y-YB)/LB; w=.0165*(1-.18*q)*np.where(q>.86,np.sqrt(np.clip((1-q)/.14,.0008,1)),1); isi('pedang__baja',loft(y,cx(y),w,.0034*(1-.40*q)*np.clip(w/.008,.05,1),16,1.7))
y=np.linspace(-GP,GP,70); isi('pedang__hitam',loft(y,0*y,.0148-.0012*np.cos(y/GP*1.5)+.0005*abs(np.sin((y+GP)*np.pi/.0070)),.0118+.0004*abs(np.sin((y+GP)*np.pi/.0070)),20))
isi('pedang__emas',loft(np.array([-GP-.026,-GP-.0245,-GP-.018,-GP-.004,-GP+.004,-GP+.005]),0,np.array([.004,.0110,.0165,.0170,.0158,.0140]),np.array([.004,.0095,.0135,.0140,.0130,.0110]),20)); isi('pedang__emas',loft(np.array([GP-.004,GP-.003,GP+.010,GP+.011]),0,np.array([.0150,.0165,.0165,.0150]),np.array([.0115,.0130,.0130,.0115]),20))
x=np.linspace(-.066,.066,25); a=np.arange(12)*2*np.pi/12; hy=.0058-.0016*np.cos(x/.066*np.pi)*-1; hy=.0050+.0020*(abs(x)/.066)**2; S=np.stack([np.repeat(x[:,None],12,1),GP+.0055+hy[:,None]*np.cos(a),.0062*np.sin(a)[None]+0*x[:,None]],-1); m=kisi(S,True); c=np.stack([np.repeat(x,12),0*np.repeat(x,12)+GP+.0055,0*np.repeat(x,12)],1); m=m if ((m[0]-c)*m[1]).sum()>0 else (m[0],-m[1],m[2][:,::-1]); tambah('pedang__emas',m)
for sg in(1,-1): bola('pedang',np.array([sg*.068,GP+.0055,0]),.0095,'emas',sub=2)
ysr=np.linspace(YB+.006,YB+LB+.018,50); q=(ysr-YB)/LB; ws=.0212*(1-.17*np.clip(q,0,1))*np.where(q>.93,np.sqrt(np.clip((1.022-q)/.092,.02,1)),1); ts=.0092-.0022*np.clip(q,0,1); isi('sarung__hitam',loft(ysr,cx(ysr),ws,ts,24,2.3)); wi=lambda yy:np.interp(yy,ysr,ws); ti=lambda yy:np.interp(yy,ysr,ts); GT=(.050,.270)
for a_,b_ in((-.002,.040),(GT[0]+.012,GT[0]+.030),(GT[1]+.012,GT[1]+.030)): yy=ysr[0]+np.array([a_,a_+.0015,b_-.0015,b_]); isi('sarung__emas',loft(yy,cx(yy),wi(yy)+[.0006,.0024,.0024,.0006],ti(yy)+[.0006,.0024,.0024,.0006],24,2.3))
yy=np.append(np.linspace(ysr[-1]-.090,ysr[-1]-.001,14),ysr[-1]+.003); isi('sarung__emas',loft(yy,cx(yy),np.append(wi(yy[:-1])+.0020,.004),np.append(ti(yy[:-1])+.0020,.003),24,2.3))
# ---- letak sarung: menempel di sisi kiri depan ----
BD=semua('jawshan__','hiyasa__'); th_=np.arctan2(BD[:,0],BD[:,2]+.02)%(2*np.pi); r_=np.hypot(BD[:,0],BD[:,2]+.02); tg=np.full((120,60),0.); TY=-.40; TS_=.60; it=(th_/(2*np.pi)*120).astype(int)%120; iy=np.clip(((TY-BD[:,1])/TS_*60).astype(int),0,59); np.maximum.at(tg,(it,iy),r_); cr=np.load('mam_kain.npy',allow_pickle=True).item()['qaba__lapis'][0]-[0,NK,0]; it=(np.arctan2(cr[:,0],cr[:,2]+.02)%(2*np.pi)/(2*np.pi)*120).astype(int)%120; iy=((TY-cr[:,1])/TS_*60).astype(int); k=(iy>=0)&(iy<60)&(cr[:,1]<-.54)&(np.abs(cr[:,0])<.34); np.maximum.at(tg,(it[k],iy[k]),np.hypot(cr[k,0],cr[k,2]+.02)); tg=N.maximum_filter(tg,(3,3),mode=('wrap','nearest'))
rs_=lambda p:tg[(np.arctan2(p[:,0],p[:,2]+.02)%(2*np.pi)/(2*np.pi)*120).astype(int)%120,np.clip(((TY-p[:,1])/TS_*60).astype(int),0,59)]
best=None; ysm=np.concatenate([[-GP-.024,-GP,0,GP],np.linspace(ysr[0]+.02,YB+LB*.62,14)]); tbl=np.array([.0165]*3+[.0150]+[.0118]*14)
for t0 in W(np.arange(44,69,4)):
    e_r=np.array([np.sin(t0),0,np.cos(t0)]); e_t=np.array([np.cos(t0),0,-np.sin(t0)])
    for pit in W(np.arange(56,81,4)):
        for tr in np.arange(-.30,.41,.05):
            dr=u_(e_t*np.cos(pit)-np.array([0,1.,0])*np.sin(pit)+e_r*tr); at_=u_(np.array([0,1.,0])-dr*dr[1]); L_=np.stack([np.where(ysm>YB,cx(ysm),0),ysm-ysr[0],0*ysm],1); Rk=np.stack([at_,dr,np.cross(at_,dr)],1); p0=np.array([0,-.650,-.02])+e_r*.3+L_@Rk.T
            gp=lambda s_:(np.hypot(p0[:,0]+e_r[0]*s_,p0[:,2]+.02+e_r[2]*s_)-rs_(p0+e_r*s_))-tbl
            s_=min((q for q in np.arange(-.2,.2,.002) if gp(q).min()>0),default=.2); gg_=gp(s_); dkt=p0[:,1]>-.93; biaya=gg_[dkt].mean()+1.0*gg_[4:9].mean()
            if best is None or biaya<best[0]: best=(biaya,t0,pit,tr,Rk,p0[4]-Rk[:,1]*.02+e_r*s_,gg_)
_,t0,pit,tr,RS,M0,gg_=best; TS=M0-RS@np.array([cx(ysr[0]),ysr[0],0]); print('sarung',np.degrees(t0).round(),np.degrees(pit).round(),round(tr,2),'mulut',M0.round(3),'arah',RS[:,1].round(2),'celah mm',(gg_*1000).round())
def ulur(nm,a,b,lebar=.0080,n=22,ang=.0035):   # tali pipih dari a ke b yang berbaring di permukaan zirah
    ta,tb=[np.arctan2(q[0],q[2]+.02) for q in(a,b)]; ra,rb_=[np.hypot(q[0],q[2]+.02) for q in(a,b)]; k=np.linspace(0,1,n); d=(tb-ta+np.pi)%(2*np.pi)-np.pi; t=ta+d*k; y=a[1]+(b[1]-a[1])*k; g=np.stack([np.sin(t),y,-.02+np.cos(t)],1); r_=np.maximum(rs_(g)+ang,0); lp=ra+(rb_-ra)*k; w=np.clip(np.minimum(k,1-k)*n/4,0,1); r_=r_*w+lp*(1-w); r_=np.maximum(r_,0); r_[1:-1]=g1(r_,1.0)[1:-1]; p=np.stack([r_*np.sin(t),y,-.02+r_*np.cos(t)],1); o=np.stack([np.sin(t),0*t,np.cos(t)],1); _t(nm+'__kulit',Sj.pita(p,np.cross(np.gradient(p,axis=0),o),.0030,lebar))
for g_,dt_ in zip(GT,(.00,.42)):   # dua tali gantungan dari sabuk
    yy=ysr[0]+g_+.021; a=RS@np.array([cx(yy)+wi(yy)+.001,yy,0])+TS; ta=np.arctan2(a[0],a[2]+.02); b=Sdo(np.array(ta+dt_),np.array(-.606),off+.0055); ulur('gantungan',a,b); bola('gantungan',a,.0068,'emas'); bola('gantungan',b,.0060,'emas',(1,1,1))
# ================= busur komposit di wadahnya, dan tabung panah =================
yb=np.linspace(-.585,.585,90); K_=np.array([[0,0],[.08,-.006],[.20,-.048],[.36,-.118],[.46,-.146],[.53,-.142],[.585,-.118]]); bx=Cs(K_[:,0],K_[:,1],bc_type=((1,0.),'not-a-knot'))(np.abs(yb)); ab=np.abs(yb); wb=np.interp(ab,[0,.05,.09,.25,.40,.46,.585],[.0135,.0130,.0155,.0170,.0125,.0090,.0065]); tb2=np.interp(ab,[0,.05,.09,.25,.40,.46,.585],[.0125,.0120,.0085,.0070,.0070,.0085,.0075])
Bw_=[('busur__tanduk',loft(yb,bx-.0015,tb2,wb,14,2.4)),('busur__merah',loft(yb[np.abs(yb)<.47],bx[np.abs(yb)<.47]+.0022,tb2[np.abs(yb)<.47]*.82,wb[np.abs(yb)<.47]*1.02,14,2.4))]; k=np.abs(yb)<.052; Bw_.append(('busur__kulit',loft(yb[k],bx[k],tb2[k]+.0022,wb[k]+.0018,16)))
for y0 in(.10,.30,.47): yy=y0+np.array([-.008,-.007,.007,.008]); Bw_.append(('busur__emas',loft(yy,np.interp(yy,yb,bx)+.0005,np.interp(yy,yb,tb2)+[.0012,.0032,.0032,.0012],np.interp(yy,yb,wb)+[.0008,.0022,.0022,.0008],14,2.4)))
yy=np.linspace(-.575,.575,6); Bw_.append(('busur__putih',loft(yy,np.full(6,np.interp(.575,yb,bx)-.009),.0016,.0016,6)))
def _b(v,nn,f): v=v.copy(); k=np.where(v[:,1]<-.055,.62,1.); v[:,2]=v[:,2]*k-.028*v[:,1]; return v,nn,f
Bw_=[(n,[_b(*m) for m in l]) for n,l in Bw_]
yc=np.linspace(-.630,.020,30); wc=np.interp(yc,[-.63,-.60,-.40,-.15,.02],[.045,.060,.092,.106,.110]); xc=np.interp(yc,[-.63,-.40,-.15,.02],[-.112,-.088,-.072,-.068]); tc_=np.interp(yc,[-.63,-.60,0.02],[.006,.014,.023]); WB=[('wadah__kulit',loft(yc,xc,wc,tc_,30,3.2))]
for y0,d_ in((.012,.010),(-.16,.007),(-.50,.007)): yy=y0+np.array([-d_,-d_+.001,d_-.001,d_]); WB.append(('wadah__emas',loft(yy,np.interp(yy,yc,xc),np.interp(yy,yc,wc)+[.0008,.0024,.0024,.0008],np.interp(yy,yc,tc_)+[.0008,.0024,.0024,.0008],30,3.2)))
def lengkung(L,xm,R,sg):   # kulit yang melengkung mengikuti pinggang (sg: arah ke badan pada z lokal)
    o=[]
    for n,l in L:
        q=[]
        for v,nn,f in l: v=v.copy(); nn=nn.copy(); d=v[:,0]-xm; v[:,2]+=sg*d*d/(2*R); nn[:,0]-=sg*d/R*nn[:,2]; q.append((v,u_(nn),f))
        o.append((n,q))
    return o
def tempel(L,t0,y0,naik,geser_y,depan,lain):   # pasang benda pipih pada pinggang: sumbu z lokal = keluar; kemiringan dicari sampai punggungnya rata menempel
    q=np.concatenate([m[0] for n,l in L if n.startswith(('wadah','tabung')) for m in l]); bs=None
    for dt in W((-4,0,4)):
        for co in np.arange(-.25,.21,.05):
            for pu in W(np.arange(-20,21,5)):
                t1=t0+dt; e_r=np.array([np.sin(t1),0,np.cos(t1)]); e_t=np.array([np.cos(t1),0,-np.sin(t1)]); nr=e_r*np.cos(pu)+e_t*np.sin(pu); nt=np.array([nr[2],0,-nr[0]]); up=u_(np.array([0,1.,0])+nt*naik+nr*co); xx=u_(np.cross(up,nr))*depan; R=np.stack([xx,up,np.cross(xx,up)],1); p0=(q-[0,geser_y,0])@R.T+np.array([0,y0,-.02])+e_r*.33; pl=(lain-[0,geser_y,0])@R.T+np.array([0,y0,-.02])+e_r*.33
                gp=lambda s:np.hypot(p0[:,0]+e_r[0]*s,p0[:,2]+.02+e_r[2]*s)-rs_(p0+e_r*s); s_=min((s for s in np.arange(-.2,.2,.003) if gp(s).min()>.0025 and (np.hypot(pl[:,0]+e_r[0]*s,pl[:,2]+.02+e_r[2]*s)-rs_(pl+e_r*s)).min()>.004),default=.2); g_=gp(s_); dl=q[:,2]*np.sign(R[:,2]@nr)<-.004; b_=g_[dl&(p0[:,1]>-.95)].mean()+.3*g_[dl&(p0[:,1]>y0-.12)].mean()
                if bs is None or b_<bs[0]: bs=(b_,R,np.array([0,y0,-.02])+e_r*(.33+s_)-R@np.array([0,geser_y,0]),np.degrees(t1),co,np.degrees(pu))
    _,R,T=bs[:3]; print('tempel celah rata2 mm',round(bs[0]*1000,1),bs[3:])
    for n,l in L:
        for v,nn,f in l: tambah(n,(v@R.T+T,nn@R.T,f))
    return R,T
R1,T1=tempel(lengkung(WB,-.075,.50,1)+Bw_,W(118),-.628,-.22,.0,-1,np.array([[x,y,z] for x,y in((0,.10),(-.10,.36),(-.12,.56)) for z in(-.02-.028*y,.018-.028*y)])); print('wadah busur di',T1.round(3))
hq=.37; yq=np.linspace(-hq,0,16); wq=np.interp(yq,[-hq,-hq+.02,-.12,0],[.060,.070,.054,.062]); tq=np.interp(yq,[-hq,-hq+.02,-.12,0],[.030,.037,.030,.033]); TB=[('tabung__kulit',loft(yq,0*yq,wq,tq,28,2.8)),('tabung__hitam',loft(np.array([-.002,.0048]),0,.0565,.0265,28,2.8))]
for y0,d_ in((-.006,.009),(-.125,.007),(-hq+.028,.009)): yy=y0+np.array([-d_,-d_+.001,d_-.001,d_]); TB.append(('tabung__emas',loft(yy,0*yy,np.interp(yy,yq,wq)+[.0006,.0024,.0024,.0006],np.interp(yy,yq,tq)+[.0006,.0024,.0024,.0006],28,2.8)))
R2,T2=tempel(lengkung(TB,0,.22,-1),W(228),-.628,-.02,-.0,1,np.array([[x,y,z] for x in(-.055,.055) for y in(.10,.22,.34) for z in(-.012+.05*y,.03)])); rg=np.random.default_rng(6)
for i in range(13): a=(i%7-3)/3; b=(i//7-.5); p=R2@np.array([a*.030,-hq+.03,-.015+b*.016])+T2; d=u_(R2@np.array([a*.040+rg.normal()*.004,1,.055+b*.026+rg.normal()*.004])); panah('tabung',p,d,.735+rg.normal()*.008,rg.uniform(0,2))
for R,T,x_,yk,zk,nm in((R1,T1,(-.155,.015),-.03,-.012,'wadah'),(R2,T2,(-.040,.040),-.020,-.016,'tabung')):
    sg_=np.sign(R[:,2]@np.array([T[0],0,T[2]+.02]))   # +: z lokal ke luar
    xm=(x_[0]+x_[1])/2
    for xx in x_:   # lidah kulit lebar: dari sabuk ke punggung wadah
        hb=.0225 if nm=='wadah' else .031; zk=-sg_*(hb+(xx-xm)**2/(2*(.50 if nm=='wadah' else .22))); a=R@np.array([xx,-.055,zk])+T; a1=R@np.array([xx,-.005,zk])+T; ta=np.arctan2(a1[0],a1[2]+.02); b=Sdo(np.array(ta),np.array(-.598),off+.0050); b2=Sdo(np.array(ta),np.array(-.622),off+.0050); o=u_(np.array([a1[0],0,a1[2]+.02])); m_=(a1+b)/2+np.array([0,.004,0]); p=Cs(np.arange(5),np.array([a,a1,m_,b,b2]))(np.linspace(0,4,26)); _t(nm+'__kulit',Sj.pita(p,np.array([o[2],0,-o[0]]),.0045,.0150))
# ================= helm berusuk (ruang mata) =================
AX,AZ,YR,HB,HC=.1015,.1165,.022,.056,.132; nr=12
def Bh(t,s):   # s 0..1 pita, 1..2 kerucut
    t,s=np.broadcast_arrays(np.asarray(t,float),np.asarray(s,float)); q=np.clip(s-1,0,1); r=np.where(s<=1,1+.012*(1-s),(1-q**1.55)); y=YR+np.where(s<=1,s*HB,HB+q*HC); ru=.0036*(np.abs(np.cos(t*nr/2))**6)*np.clip(q/.08,0,1)*np.clip((1-q)/.10,0,1)*np.clip(r,0,1)**.5; return np.stack([(AX*r+ru)*np.sin(t),y,(AZ*r+ru)*np.cos(t)],-1)
t=np.linspace(0,2*np.pi,193)[:-1]; pus=np.array([0,YR+.03,0])
def cang(S,sg=1): m=kisi(S,True); return m if ((m[0]-pus)*m[1]).sum()*sg>0 else (m[0],-m[1],m[2][:,::-1])
s=np.linspace(1,1.992,30); G=Bh(t[None],s[:,None]); tambah('kabuto_batok__baja',cang(G)); s0=np.linspace(0,1,4); G0=Bh(t[None],s0[:,None]); tambah('kabuto_batok__baja',cang(G0))
Gd=np.concatenate([G0,G[1:]])*[.968,.985,.972]+[0,.0006,0]; tambah('kabuto_dalam__linen',cang(Gd[::2,::3],-1))
ut=np.append(t,2*np.pi); G1=Bh(ut[None],np.linspace(.06,.94,5)[:,None]); G1=G1+u_(G1*[1,0,1])*.0016; m=kisi(G1); m=m if ((m[0]-pus)*m[1]).sum()>0 else (m[0],-m[1],m[2][:,::-1]); U=np.stack([np.repeat((ut/(2*np.pi)*4)[None],5,0),np.repeat(np.linspace(1,0,5)[:,None],193,1)],-1).reshape(-1,2); tambah('kabuto_batok__pita',(*m,U))
for s_ in(0.,1.0): pipa('kabuto_batok',Bh(t[::2],s_)+u_(Bh(t[::2],s_)*[1,0,1])*.001,.0026,True)
tp=np.array([0,YR+HB+HC-.004,0]); a=np.arange(16)*2*np.pi/16; rr_=np.array([.013,.012,.006,.0055,.0095,.0085,0]); zz=np.array([-.004,.004,.008,.014,.021,.029,.032]); S=np.stack([rr_[:,None]*np.cos(a),tp[1]+np.repeat(zz[:,None],16,1),rr_[:,None]*np.sin(a)],-1); m=kisi(S,True); m=m if ((m[0]-tp-[0,.012,0])*m[1]).sum()>0 else (m[0],-m[1],m[2][:,::-1]); tambah('kabuto_batok__emas',m)
# pelindung hidung geser dan dua tempat bulu
zd=AZ+.007; Sn=lambda a,v:np.stack([a*np.interp(v,[0,.40,.72,.80,.90,1.],[.0048,.0052,.0060,.0150,.0170,.0010]),.098-.150*v+0*a,zd+.010*np.clip((np.asarray(v)-.5)/.5,0,1)**1.0-.0006*np.asarray(a)**2],-1)
for sg_ in(1,): lapik('kabuto_hidung',Sn,np.linspace(-1,1,7),np.linspace(0,1,30),0.,.0030,lambda Q:np.array([0,0,1.])+0*Q,'baja'); bing('kabuto_hidung',Sn,np.linspace(-1,1,7),np.linspace(0,1,30),.0016,.0013,lambda Q:np.array([0,0,1.])+0*Q)
for y_ in(.040,.066): q=np.array([[-1,-1],[1,-1],[1,1],[-1,1]])*[.0095,.0045]; pipa('kabuto_hidung',np.stack([q[:,0],y_+q[:,1],0*q[:,0]+zd+.0025],1),.0022,True,ns=6)
for sg in(1,-1): p=Bh(np.array(sg*.30),np.array(.9)); n=u_(p*[1,0,1]); yy=np.linspace(0,.052,8); pipa('kabuto_bulu',p+n*.006+np.stack([0*yy,yy-.018,0*yy],1),np.interp(yy,[0,.01,.052],[.0030,.0046,.0056]),mat='emas',ns=10); b0=p+n*.006+[0,.030,0]
EX={'kabuto_bulu':(1,[0,.02,.12],0,1),'kabuto_hidung':(2,[0,-.01,.15],0,1),'kabuto_tirai':(3,[0,-.24,0],0,1),'kabuto_dalam':(4,[0,-.13,0],0,1),'kabuto_batok':(4,[0,.05,0],0,1)}
# ================= perisai bundar =================
RP=.300; zp=lambda r:-.072*(np.asarray(r)/RP)**2; rr_=np.linspace(0.0005,RP,22); a=np.linspace(0,2*np.pi,73)
def cakram(z0,sg): S=np.stack([rr_[:,None]*np.cos(a),rr_[:,None]*np.sin(a),np.repeat((zp(rr_)+z0)[:,None],73,1)],-1); m=kisi(S); m=m if m[1][:,2].sum()*sg>0 else (m[0],-m[1],m[2][:,::-1]); return m,np.stack([.5+S[...,0]/(2*RP),.5-S[...,1]/(2*RP)],-1).reshape(-1,2)
m,uvp=cakram(0,1); tambah('perisai__turs',(*m,uvp)); m,_=cakram(-.010,-1); tambah('perisai__kulit',m); a=a[:-1]; pipa('perisai',np.stack([RP*np.cos(a),RP*np.sin(a),0*a+zp(RP)-.005],1),.0072,True,ns=10)
def bos(x,y,r,h): 
    b=np.arange(24)*2*np.pi/24; q=np.array([1,.96,.80,.66,.40,0]); z_=np.array([-.004,.0022,.0030,h*.72,h*.94,h]); S=np.stack([x+r*q[:,None]*np.cos(b),y+r*q[:,None]*np.sin(b),zp(np.hypot(x,y))+np.repeat(z_[:,None],24,1)],-1); m=kisi(S,True); tambah('perisai__emas',m if m[1][:,2].sum()>0 else (m[0],-m[1],m[2][:,::-1]))
bos(0,0,.052,.030)
for i in range(4): t=np.pi/4+i*np.pi/2; bos(.150*np.cos(t),.150*np.sin(t),.020,.011)
# tirai rantai jatuh di atas tali bahu dan tali pengikat
_m=list(np.load('mam_kain.npy',allow_pickle=True).item()['kabuto_tirai__rantai']); V=_m[0]-[0,NK,0]; r_=np.hypot(V[:,1]-CW[0],V[:,2]-CW[1]); fi=np.arctan2(V[:,1]-CW[0],V[:,2]-CW[1]); k=V[:,1]<-.10
for sg in(1,-1):
    b=(sg*V[:,0]-.100)/.024; sw=np.linalg.norm(WG[sg](fi,np.clip(b,-1,1))[...,1:]-CW,axis=-1); jd=np.clip((1.95-np.abs(b))/.75,0,1); jd=jd*jd*(3-2*jd); nw=_m[1]; dlm=((nw*np.stack([0*fi,np.sin(fi),np.cos(fi)],1)).sum(1)<0)*.0045
    t_=np.where(k,np.maximum(0,sw+.0145-dlm-r_),0)*jd; V=V+np.stack([0*fi,np.sin(fi),np.cos(fi)],1)*t_[:,None]; r_=np.hypot(V[:,1]-CW[0],V[:,2]-CW[1])
from scipy.spatial import cKDTree as _T
tl_=np.concatenate([m[0] for n,m in BAG.items() if n.startswith('bahu_') and n.endswith('kulit')] if isinstance(globals().get('BAG'),dict) else [semua('bahu_ki__kulit','bahu_ka__kulit')]); K_t=_T(tl_)
for _ in range(3): d,i=K_t.query(V); a=V-tl_[i]; k=(d<.007)&(V[:,1]<-.12); o=u_(V-[0,-.42,-.02]); V=V+o*np.where(k,.008-np.minimum(d,.008)+.002,0)[:,None]
V0_=_m[0]-[0,NK,0]; D0=V-V0_; _,_g=np.unique(np.round(V0_,5),axis=0,return_inverse=True); _g=_g.ravel(); nG=_g.max()+1; Dg=np.zeros((nG,3)); np.add.at(Dg,_g,D0); Dg/=np.bincount(_g)[:,None]; T_=_g[_m[2]]; import scipy.sparse as _sp; _i=np.concatenate([T_[:,[0,1]],T_[:,[1,2]],T_[:,[2,0]]]); A_=_sp.coo_matrix((np.ones(len(_i)),_i.T),(nG,nG)).tocsr(); A_=((A_+A_.T)>0).astype(float); dg=np.asarray(A_.sum(1)).ravel()[:,None]; D1=Dg.copy()
for _ in range(10): D1=.5*D1+.5*(A_@D1)/dg; ln_=np.linalg.norm(Dg,axis=1,keepdims=True); l1=np.linalg.norm(D1,axis=1,keepdims=True)+1e-9; D1=D1*np.maximum(1,np.minimum(ln_*.9/l1,3))
V=V0_+D1[_g]
_m[0]=V+[0,NK,0]; np.save('mam_tirai.npy',np.array([tuple(_m),0],dtype=object),allow_pickle=True)

Z=rapikan(); GL=('jawshan','bahu','tirazlengan','hiyasa','gantungan','wadah','busur','tabung'); Z={n:((m[0]+[0,NK,0],)+tuple(m[1:]) if n.startswith(GL) else m) for n,m in Z.items()}
np.save('mam_zirah.npy',np.array([Z,EX],dtype=object),allow_pickle=True); json_={'R':RS.tolist(),'T':(TS+[0,NK,0]).tolist()}; import json; json.dump(json_,open('mam_sarung.json','w'))
for n,m in Z.items(): print(n,len(m[2]),end=' | ')
print('\ntotal',sum(len(m[2]) for m in Z.values()))
