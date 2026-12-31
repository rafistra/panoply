# kulit macan tutul di punggung dan sepasang sayap berbulu elang -> sayap.npy
from fluting import *
K=Kaku(); KN=Kain(); W=np.radians
# ================= kulit macan tutul: lembaran yang rebah di atas zirah, dua kaki depan bertemu di dada =================
h=.004; lo=np.array([-.30,-1.16,-.34]); hi=np.array([.30,-.08,.24]); n=np.round((hi-lo)/h).astype(int)+1
with antre():
    from types import SimpleNamespace
    m=irisan(-1.16,-.08,('no',)); g=m.g; X,Y,Z,no=m.X,m.Y,m.Z,m.no; aX=np.abs(X); q=np.load(SINI+'luar_atas.npz'); rq=np.load(SINI+'luar_rantai.npz')
    def selaras(F,l2): o=np.full(g.n,.2,F4); a=int(round((g.lo[1]-l2[1])/.004)); b=max(-a,0); k=min(g.n[1]-b,F.shape[1]-(a+b)); o[:,b:b+k]=F[:,a+b:a+b+k]; return o
    f=np.minimum(selaras(q['bdn'],q['lo']),np.where(Y>-.36,selaras(q['jk'],q['lo']),.2)); f=np.where(Y<-1.05,np.maximum(f,.05),f); T=muat('torso.npy'); L_=muat('lengan.npy'); pt=np.concatenate([titik_permukaan(m_[0],m_[2],.004) for nn_,m_ in list(T.items())+[(a,b) for a,b in L_.items() if a.startswith('bahu')] if 'besi' not in nn_]); sb=np.concatenate([titik_permukaan(b[0],b[2],.004) for b in muat('sarung.npy').values()]); pt=np.concatenate([pt,sb[sb[:,1]>-.742]])
    dk=np.full(g.n,.2,F4); k=(f<.075)&(f>-.004)&(Y>-.775); P3=np.stack([X[k],Y[k],Z[k]],-1) if X.shape==tuple(g.n) else np.stack([np.broadcast_to(a,g.n)[k] for a in(X,Y,Z)],-1); dk[k]=cKDTree(pt).query(P3,distance_upper_bound=.05)[0].clip(0,.05); f=np.minimum(f,dk-.0010).astype(F4); del dk,P3,k; gc.collect()
    s_=g.S(g.tutup(f,.045,.004,2,True),.006); s_=np.minimum(s_,g.S(f,.004)+.001); s_=jatuh_kain(g,s_.copy(),-.73); lp=.5+.5*np.sin(X*46+1.2*no+Y*5); s_=(s_-.0100-.010*lp*np.clip((-.62-Y)/.3,0,1)-.0012*no).astype(F4)
    gr=np.sqrt(sum(np.gradient(s_,h,axis=i)**2 for i in range(3))); gr=N.gaussian_filter(gr,1.); s_=g.S((s_/np.clip(gr,.35,2.5)).astype(F4),.003); del gr      # jarak sebenarnya, supaya tebal lembarannya rata
    wd=np.interp(Y,[-1.16,-.96,-.86,-.70,-.55,-.44,-.36,-.30,-.20,-.08],[.170,.186,.180,.186,.182,.160,.140,.140,.142,.142]); bwh=-.905-.125*np.exp(-((aX-.140)/.036)**2)+.004*no; ekor=np.maximum(aX-.017,-1.135-Y); tpi=.0045*np.sin(Y*95+no)*np.cos(X*70)
    bl=np.minimum(np.maximum(aX-wd+tpi,bwh-Y+tpi),ekor); leher=(.100-np.hypot(X,Z+.016)); leher=np.where(Y>-.215,leher,-.1)
    # kaki depan: jalur dari bahu ke tengah dada
    xc=np.interp(Y,[-.345,-.325,-.29,-.25,-.20,-.15],[.012,.026,.056,.086,.108,.112]); lbr=np.interp(Y,[-.345,-.325,-.28,-.20],[.026,.030,.028,.033]); dpn=np.maximum(np.abs(aX-xc)-lbr+tpi*.6,-.352-Y)
    w=ss((Z+.010)/.03); mk=np.maximum(bl*(1-w)+dpn*w,leher).astype(F4); mk=np.maximum(mk,np.where(Z>-.02,-.37-Y,-1.)); mk=g.S(mk,.003)
    uv=lambda v:np.stack([.5+v[:,0]/.64,(-.15-v[:,1]+.75*np.clip(v[:,2]+.13,0,.4))/.80],-1)
    KN.buat(g,'kulitmacan__macan',mx(s_,-(s_+.0062),mk),10000,uv); KN.buat(g,'kulitmacan__sutra',mx(s_+.0050,-(s_+.0102),mk+.0075),3400); sf=s_; glo=g.lo
c=np.array([0,-.336,0.]); r=float(radius(sf,glo,h,c[None],np.array([[0,0,1.]]),.34)[0]); p=np.array([0,-.336,r]); nn=u_(np.array([0,.10,1.])); f=np.linspace(0,2*np.pi,49)[:-1]; rm=.021*(1+.10*np.cos(8*f)); ke=lambda q:p+np.asarray(q)[...,:1]*[1.,0,0]+np.asarray(q)[...,1:2]*np.cross(nn,[1.,0,0])+np.asarray(q)[...,2:]*nn; keping(K,'kulitmacan__emas',np.stack([rm*np.cos(f),rm*np.sin(f)],1),-.002,.0028,ke,.0010); paku(K,'kulitmacan__emas',ke(np.array([[0,0,.0028]])),nn,.0095,.0070); a=np.arange(8)*np.pi/4; paku(K,'kulitmacan__emas',ke(np.stack([.0155*np.cos(a),.0155*np.sin(a),0*a+.0028],1)),nn,.0026,.0020)
# ================= sayap: bilah kayu berlapis beludru, satu baris bulu =================
pg=np.load(SINI+'pemegang.npz'); rng=np.random.default_rng(1683); BL=Kaku()
def bulu(b,e,t,L,lb,sd):      # satu bulu dari pangkal b, arah e, lebar sejajar t
    ns_,nw=15,5; v=np.linspace(0,1,ns_); n=u_(np.cross(e,t)); lk=.16*L*v**2; tg=e*np.cos(.0)+0; c=b+e*(L*v)[:,None]-t*(lk*.9)[:,None]+n*(.10*L*v**2*sd)[:,None]; w=lb/2*np.interp(v,[0,.09,.14,.30,.62,.84,.94,1],[.06,.06,.42,.80,1.,.90,.58,.06]); u=np.linspace(-1,1,nw); T_=u_(np.gradient(c,axis=0)); B_=u_(np.cross(np.cross(T_,t),T_)); N_=np.cross(T_,B_); S=c[:,None]+B_[:,None]*(w[:,None]*u)[...,None]-N_[:,None]*((np.abs(u)**1.3)[None]*w[:,None]*.26)[...,None]+T_[:,None]*(np.abs(u)[None]*w[:,None]*-.35)[...,None]
    m=kisi(S); m=m if sd>0 else (m[0],-m[1],m[2][:,::-1]); g_=np.clip((v-.30)/.45,0,1)[:,None]+.10*np.sin(v*38+rng.random()*6)[:,None]*(v[:,None]>.2)-.16*(1-np.abs(u))*(v[:,None]<.7); g_=np.clip(g_,0,1)[...,None]; pt=np.array([.72,.63,.50]); gl=np.array([.26,.19,.14])*(1+.18*rng.standard_normal()); C=pt*(1-g_)+gl*g_; BL.tambah('sayap__bulu',(m[0],m[1],m[2],np.zeros((ns_*nw,2)),(np.clip(C,0,1)**2.2).reshape(-1,3)))
    BL.tambah('sayap__bulu',(lambda q:(q[0],q[1],q[2],np.zeros((len(q[0]),2)),np.tile([.62,.52,.36],(len(q[0]),1))))(pipa(c[::2]+N_[::2]*.0006,np.interp(v[::2],[0,1],[.0019,.0005]),False,4)[0]))
for s in(1,-1):
    j=[0,1] if s>0 else [2,3]; o,d=pg['o'][j],pg['d'][j]; jr=.052; tp=o+d*jr; y=np.linspace(-.600,.500,56); k=np.clip((y-.16)/.34,0,1); x0=np.interp(-.39,tp[::-1,1],tp[::-1,0]); zz=tp[:,2].min(); c=np.stack([x0+s*.030*(y+.39),y,zz-.030*(y+.39)+.085*k**2],1); t=u_(np.gradient(c,axis=0)); e=u_(np.array([s*.74,.36,-.57])-t*(t@np.array([s*.74,.36,-.57]))[:,None]); n_=np.cross(t,e); q4=bulatkan(.032,.020,.004,3); S=c[:,None]+q4[None,:,:1]*e[:,None]+q4[None,:,1:]*n_[:,None]; S=np.concatenate([S,S[:,:1]],1); S=np.concatenate([S[:1]*0+c[0],S,S[:1]*0+c[-1]]); m=kisi(S); cc=S.mean(1,keepdims=True); m=m if ((m[0].reshape(S.shape)-cc)*m[1].reshape(S.shape))[2:-2].sum()>0 else (m[0],-m[1],m[2][:,::-1]); K.tambah('sayap__beludru',m[:3])
    def pasak(i0,i1,ex): S=c[i0:i1,None]+q4[None,:,:1]*(1+ex/.016)*e[i0:i1,None]+q4[None,:,1:]*(1+ex/.010)*n_[i0:i1,None]; S=np.concatenate([S,S[:,:1]],1); S=np.concatenate([S[:1]*0+c[i0],S,S[:1]*0+c[i1-1]]); m=kisi(S); cc=S.mean(1,keepdims=True); m=m if ((m[0].reshape(S.shape)-cc)*m[1].reshape(S.shape))[2:-2].sum()>0 else (m[0],-m[1],m[2][:,::-1]); K.tambah('sayap__emas',m[:3])
    for i in(0,20,33,45,54): pasak(i,i+2,.0016)
    for z in(1,-1): v=c+n_*.0102*z-e*.0118; K.pipa('sayap__emas',v[::2],.0016,ns=5); i=np.arange(3,54,3); paku(K,'sayap__emas',c[i]+n_[i]*.0100*z+e[i]*.002,n_[i]*z,.0036,.0024)
    for a,b_ in zip(o,d): p=np.array([a+b_*.004,a+b_*(jr-.004)]); cb=c[int(np.argmin(np.abs(y-a[1])))]; p[1]=cb; K.pipa('sayap__besi',p,.0040,ns=8); K.pipa('sayap__besi',np.array([a+b_*.0195,a+b_*.0235]),.0085,ns=9)
    L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))]
    for i,l in enumerate(np.linspace(.045,L[-1]-.012,27)):
        b=np.array([np.interp(l,L,c[:,q]) for q in range(3)]); t_=u_(np.array([np.interp(l,L,t[:,q]) for q in range(3)])); e_=u_(np.array([np.interp(l,L,e[:,q]) for q in range(3)])); f_=l/L[-1]; pj=np.interp(f_,[0,.25,.7,1],[.150,.200,.245,.235])*(1+.035*rng.standard_normal()); ar=u_(e_+t_*(.10+.55*f_**3)+.05*rng.standard_normal(3)); bulu(b+e_*.0145,ar,u_(t_-ar*(t_@ar)),pj,.052,s*(1+.2*rng.standard_normal()))
o=dict(KN.o)
for n_,m in K.hasil().items(): o[n_]=m[:3]
o|=BL.hasil(); simpan('sayap.npy',o); jumlah(o)
