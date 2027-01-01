# Zirah lempeng yang dipakai bersama: permukaan badan, bahu, rok, dan mangkuk helm, lalu banyak lempeng kecil di atasnya sekaligus.
# Dijalankan dari toolkit.py tiap paket dengan exec sesudah assemble.py, jadi memakai nama dari modelkit.py, toolkit, dan assemble.py.
from scipy.interpolate import RegularGridInterpolator as RG
def dari_tabel(x,y,T_):      # permukaan S(a,b) dari tabel titik T_[a,b,3]
    f=RG((x,y),T_,bounds_error=False,fill_value=None); return lambda a,b:(lambda a,b:f(np.stack([np.clip(a,x[0]-.5*(x[1]-x[0]),x[-1]+.5*(x[-1]-x[-2])),b],-1)).reshape(a.shape+(3,)))(*np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)))
def arah_luar(S,acuan,ea=.02,eb=.002):      # normal S(a,b) yang menghadap acuan(titik)
    def n(a,b): m=u_(np.cross(S(np.asarray(a)+ea,b)-S(np.asarray(a)-ea,b),S(a,np.asarray(b)+eb)-S(a,np.asarray(b)-eb))); r=acuan(S(a,b)); return m*np.sign((m*r).sum(-1,keepdims=True)+1e-12)
    return n
class Rompi:
    """permukaan halus di luar baju (luar_atas.npz dari cloth.py): F(k,c,s), k = 0 depan atau 1 belakang, c = kolom -3,5..3,5 (14 kolom mengelilingi badan, 0 di tengah), s = tinggi dari garis ketiak diukur sepanjang badan, sampai igir bahu. N(k,c,s) arah luar, ba(k,c) batas atas"""
    def __init__(s,YL=-.385,CZ=-.015,XB=.160,jarak=.0060,leher=lambda z:-.150-.30*z,pinggang=.012,bawah=-.46,tutup=.110,kembang=None):
        q=np.load(SINI+'luar_atas.npz'); lo,h=q['lo'],float(q['h']); n=q['jk'].shape; g=s.g=Grid(lo,lo+(np.array(n)-.5)*h,h); X,Y,Z=g.X,g.Y,g.Z; aX=np.abs(X); lg=q['lg']; S0,E0=P['shoulder'],P['elbow']; f1=u_(E0-S0); L1=np.linalg.norm(E0-S0); s.YL,s.CZ,s.XB,s.LEH,s.lo,s.h,s.f1,s.L1=YL,CZ,XB,leher,lo,h,f1,L1
        bz=g.S(g.tutup(q['bdn'],tutup,.010,2,True),.010); bz=np.minimum(bz,q['bdn']+.004); bz=g.S(bz,.008)-jarak; w=ss((-.55-Y)/.12); bz=jatuh_kain(g,bz.copy(),-.60)-pinggang*w
        if kembang is not None: bz=bz-kembang(Y)
        bz=np.minimum(bz,q['bdn']-.0042); bz=g.S(bz.astype(F4),.006); s1=((aX-S0[0])*f1[0]+(Y-S0[1])*f1[1]+(Z-S0[2])*f1[2])/L1; lz=g.S(lg,.008)-jarak; lz=np.where(aX>.10,lz,.2)
        kh=np.clip(.5+.5*(lz-bz)/.022,0,1); zr=(lz*(1-kh)+bz*kh-.022*kh*(1-kh)).astype(F4); zr=np.minimum(zr,q['jk']-.0040).astype(F4); s.zr=g.S(zr,.006); s.bz=bz.astype(F4); s.lz=lz.astype(F4); s.s1=s1; np.savez(SINI+'luar_zirah.npz',zr=s.zr,bz=s.bz,lz=s.lz,lo=lo,h=h)
        a=np.linspace(-np.pi,np.pi,721); q0=s.cincin(np.full(721,YL-.075),a); L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(q0,axis=0),axis=1))]); L-=np.interp(0,a,L); LT=L[-1]-L[0]; s.LK=LK=LT/14; print('keliling badan cm',round(LT*100,1),'lebar kolom cm',round(LK*100,2))
        s.cs=cs=np.linspace(-3.62,3.62,105); ta=np.stack([np.interp(cs*LK,L,a),np.interp(((7-cs)*LK+LT/2)%LT-LT/2,L,a)]); ta[1]=np.unwrap(ta[1]); m=int(-bawah/.0078)+1; sb=np.linspace(bawah,0,m); BW=np.stack([s.cincin(np.repeat((YL+sb)[None],105,0),np.repeat(t[:,None],m,1)) for t in ta]); BW=N.gaussian_filter(BW,(0,1.5,1.5,0),mode='nearest')
        th=np.linspace(-.05,np.pi+.05,260); c0=np.array([0,YL,-.030]); dr=np.stack([0*th,np.sin(th),np.cos(th)],-1); st=np.linspace(0,.42,85); AT=np.zeros((2,105,85,3)); SI=np.zeros((2,105)); xk=np.clip(BW[0,:,-1,0],-XB,XB)
        PR=np.stack([(c0+[x,0,0])+dr*radius(s.zr,lo,h,np.broadcast_to(c0+[x,0,0],dr.shape),dr,.32)[:,None] for x in xk]); PR=N.gaussian_filter(PR,(1.5,2,0),mode='nearest')
        for i in range(105):
            for k in(0,1): p=PR[i] if k==0 else PR[i][::-1]; p=p[np.argmax(p[:,1]>YL):]; ig=np.argmax(p[:,1]); l=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]); SI[k,i]=l[ig]; AT[k,i]=np.stack([np.interp(st,l,p[:,j]) for j in range(3)],-1)
        s.SI=N.gaussian_filter1d(SI,2,axis=1); T_=np.concatenate([BW[:,:,:-1]+(AT[:,:,:1]-BW[:,:,-1:])*np.linspace(0,1,m-1)[None,None,:,None]**6,AT],2); sa=np.concatenate([sb[:-1],st]); s._f=[dari_tabel(cs,sa,T_[k]) for k in(0,1)]; s.XT=float(np.interp(XB-.004,BW[0,:,-1,0],cs)); s._n=[arah_luar(f,s.keluar) for f in s._f]; s.BA=[s._atas(k) for k in(0,1)]
    def cincin(s,y,a,F=None): d=np.stack([np.sin(a),0*a,np.cos(a)],-1); return np.array([0,1.,0])*np.asarray(y)[...,None]+[0,0,s.CZ]+d*radius(s.bz if F is None else F,s.lo,s.h,np.stack([0*a,y+0*a,0*a+s.CZ],-1),d,.45)[...,None]
    def keluar(s,Q): return Q-np.stack([0*Q[...,0],np.minimum(Q[...,1],s.YL),0*Q[...,0]+s.CZ],-1)
    def F(s,k,c,v): return s._f[k](c,v)
    def N(s,k,c,v): return s._n[k](c,v)
    def _atas(s,k):
        o=[]
        for i,c in enumerate(s.cs): v=np.linspace(0,.42,240); p=s.F(k,np.full(240,c),v); b=p[:,1]>s.LEH(p[:,2]); o.append(min(s.SI[k][i],v[np.argmax(b)] if b.any() else 9))
        return N.gaussian_filter1d(np.array(o),1.)
    def ba(s,k,c): return np.interp(c,s.cs,s.BA[k])
    def alas(s,nm,y0,n=3600,tebal=.0060): g=s.g; zb=np.where(g.Y>s.YL-.007,s.zr,s.bz); jala(g,nm,mx(zb,-(zb+tebal),g.Y-s.LEH(g.Z),y0-g.Y,np.where(g.Y>s.YL-.015,np.abs(g.X)-s.XB,-.2)),n)
    def garis_leher(s,n=72): a=np.linspace(0,2*np.pi,n,endpoint=False); d=np.stack([np.sin(a),-.30*np.cos(a),np.cos(a)],-1); c=np.array([0,s.LEH(s.CZ),s.CZ]); return c+d*radius(s.zr,s.lo,s.h,np.broadcast_to(c,d.shape),d,.20)[:,None]
    def garis_lengan(s,sg):      # dari ketiak depan naik ke igir bahu lalu turun ke ketiak belakang
        v=np.linspace(-.006,.36,60); c=np.full(60,sg*s.XT); return np.concatenate([s.F(0,c,v)[v<=np.interp(sg*s.XT,s.cs,s.SI[0])],s.F(1,c,v)[v<=np.interp(sg*s.XT,s.cs,s.SI[1])][::-1]])[::2]
    def garis_ketiak(s,sg,v=-.006): return np.array([s.F(0,np.array(sg*c),np.array(v)) for c in np.linspace(s.XT,3.5,12)]+[s.F(1,np.array(sg*c),np.array(v)) for c in np.linspace(3.5,s.XT,12)])
class Bahu:
    """permukaan pelindung bahu kiri, dari igir bahu ke lengan: F(c,s), c -1..1 dari depan atau belakang, s = jarak turun (m). Cerminkan untuk bahu kanan"""
    def __init__(s,R,sudut=108,panjang=.30,mulai=.019,dalam=.146):
        f1=s.f1=R.f1; A=np.array([dalam,R.YL+.012,-.033]); o1=u_(np.array([1.,0,0])-f1*f1[0]); o1=u_(o1-[0,0,o1[2]]); t1=np.arctan2(o1[1],o1[0]); ph=np.linspace(-W(sudut+4),W(sudut+4),61); G=np.minimum(R.zr,R.lz).astype(F4); L_=[]
        def cc(c,e): d=e*np.cos(ph)[:,None]+np.array([0,0,1.])*np.sin(ph)[:,None]; return c+d*radius(G,R.lo,R.h,np.broadcast_to(c,d.shape),d,.24)[:,None]
        for t in np.linspace(W(94),t1,20): e=np.array([np.cos(t),np.sin(t),0]); L_.append(cc(A+e*.050,e))
        for d_ in np.linspace(.008,panjang,int(panjang*100)): L_.append(cc(A+o1*.050+f1*d_,o1))
        L_=N.gaussian_filter(np.array(L_),(2.5,3.,0),mode='nearest'); lp=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(L_[:,30],axis=0),axis=1))]); f=dari_tabel(lp,ph/W(sudut),L_); s.F=lambda c,v:f(mulai+np.asarray(v,float),c); s.N=arah_luar(s.F,lambda Q:Q-(P['shoulder']+f1*np.maximum((Q-P['shoulder'])@f1-.03,-.04)[...,None])); s.maju=1 if s.F(np.array(.5),np.array(.1))[2]>s.F(np.array(-.5),np.array(.1))[2] else -1      # tanda c yang menghadap depan
        q=s.F(np.linspace(-1,1,60),np.full(60,.13)); s.lebar=np.linalg.norm(np.diff(q,axis=0),axis=1).sum(); print('bahu lebar cm',round(s.lebar*100,1),'puncak',s.F(np.array(0.),np.array(0.)).round(3),'pada 24 cm',s.F(np.array(0.),np.array(.24)).round(3))
class Rok:
    """permukaan rok yang mengelilingi pinggul dan kaki: F(t,y), t = sudut dari depan (kiri pemakai positif). Jari-jarinya tidak pernah mengecil ke bawah"""
    def __init__(s,F_,lo,h,y0,y1,CZ=-.015,ruang=.006,kembang=.0,halus=(5,4)):
        al=np.linspace(0,2*np.pi,145); ys=np.arange(y1,y0-.006,-.006); d=np.stack([np.sin(al),0*al,np.cos(al)],-1); R=np.array([radius(F_,lo,h,np.broadcast_to([0,y,CZ],d.shape),d,.45) for y in ys]); R=N.maximum_filter(R[:,:-1],(3,5),mode=('nearest','wrap')); R=np.maximum.accumulate(R,0)
        R3=N.gaussian_filter(np.concatenate([R]*3,1),halus,mode='nearest'); R3=R3+N.gaussian_filter(np.maximum(np.concatenate([R]*3,1)-R3,0),(4,4),mode='nearest')*1.4; n=144; R=R3[:,n:2*n+1]+ruang+kembang*((y1-ys)/(y1-y0))[:,None]; s.CZ=CZ; s.y0,s.y1=y0,y1; s._r=RG((ys[::-1],al),R[::-1],bounds_error=False,fill_value=None)
        s.N=arah_luar(s.F,lambda Q:(Q-[0,0,CZ])*[1,.0,1])
    def r(s,t,y): t,y=np.broadcast_arrays(np.asarray(t,float),np.asarray(y,float)); return s._r(np.stack([np.clip(y,s.y0-.003,s.y1),np.mod(t,2*np.pi)],-1)).reshape(t.shape)
    def F(s,t,y): t,y=np.broadcast_arrays(np.asarray(t,float),np.asarray(y,float)); r=s.r(t,y); return np.stack([r*np.sin(t),y,s.CZ+r*np.cos(t)],-1)
    def sudut(s,jarak,y):      # sudut pada jarak lengkung (m) dari garis depan, diukur pada tinggi y
        t=np.linspace(-np.pi,np.pi,721); q=s.F(t,np.full(721,y)); l=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]); return np.interp(jarak,l-np.interp(0,t,l),t)
    def keliling(s,y): t=np.linspace(-np.pi,np.pi,361); return np.linalg.norm(np.diff(s.F(t,np.full(361,y)),axis=0),axis=1).sum()
def lamela(kk,nm,F,N_,C,lw,S0,S1,dasar=0.,bb=1,ol=.30,A=.0022,V=.0024,bawah_luar=True,bulat=(0.,0.),nu=4,nv=4,teb=.0013,cembung=.0008,warna=None,ragam=4,rng=np.random.default_rng(3),rusuk=(1,1,1,1),uv=True):
    """n lempeng sekaligus di permukaan F(c,s) berarah luar N_. C: kolom tengah bagian yang terlihat, lw: lebar terlihat (satuan c), S0 tepi atas, S1 tepi bawah (satuan s). ol: bagian yang menyelip di bawah tetangga; bb=+1: tepi c besar berada di atas.
    bawah_luar: tepi bawah lebih tinggi (baris bawah menindih dari luar memakai dasar yang sama berarti False). bulat: bagian tinggi yang membulat di atas dan di bawah. rusuk: tepi yang diberi tebal (atas, bawah, c kecil, c besar)"""
    C,S0,S1,lw=[np.atleast_1d(np.asarray(a,float)) for a in(C,S0,S1,lw)]; n=len(C); S0,S1,lw=[np.broadcast_to(a,(n,)) for a in(S0,S1,lw)]
    if not n: return
    u=np.linspace(0,1,nu); v=np.linspace(0,1,nv)
    if bulat[0]: v=np.unique(np.r_[0,bulat[0]*.35,np.linspace(bulat[0],1,nv-2)])
    if bulat[1]: v=np.unique(np.r_[np.linspace(0,1-bulat[1],nv-2),1-bulat[1]*.35,1])
    nv=len(v); lb=np.ones(nv)
    if bulat[0]: lb=np.minimum(lb,np.sqrt(np.clip(1-np.clip(1-v/bulat[0],0,1)**2*.80,0,1)))
    if bulat[1]: lb=np.minimum(lb,np.sqrt(np.clip(1-np.clip((v-1+bulat[1])/bulat[1],0,1)**2*.80,0,1)))
    w=lw*(1+ol); e0=C-lw/2-(lw*ol if bb>0 else 0); U=.5+(u[:,None]-.5)*lb[None]; Cc=e0[:,None,None]+w[:,None,None]*U[None]; Ss=S0[:,None,None]+(S1-S0)[:,None,None]*v[None,None]+0*Cc; P_=F(Cc,Ss); Nn=N_(Cc,Ss)
    t=U if bb>0 else 1-U; o=(dasar(Cc,Ss) if callable(dasar) else dasar)+A*t[None]+V*((v if bawah_luar else 1-v)[None,None])+cembung*(1-(2*U-1)**2)[None]; G=P_+Nn*(o+teb)[...,None]; H=P_+Nn*o[...,None]
    fn=u_(np.cross(np.gradient(G,axis=1),np.gradient(G,axis=2))); fn=fn*np.sign((fn*Nn).sum(-1,keepdims=True)+1e-12); i=np.arange(nu*nv).reshape(nu,nv); a_,b_,c_,d_=i[:-1,:-1].ravel(),i[1:,:-1].ravel(),i[1:,1:].ravel(),i[:-1,1:].ravel(); fa=np.concatenate([np.stack([a_,b_,c_],1),np.stack([a_,c_,d_],1)])
    r=rng.integers(0,ragam,n) if ragam else np.zeros(n,int); tx=np.stack([(r[:,None,None]+.5+(t-.5)[None]*.94)/max(ragam,1),np.broadcast_to(.02+.96*v[None,None],Cc.shape)],-1); VV=[G.reshape(n,-1,3)]; NN=[fn.reshape(n,-1,3)]; TT=[tx.reshape(n,-1,2)]; FF=[fa]; k=nu*nv; ct=G.mean((1,2),keepdims=True)[:,0]
    for on,ix_ in zip(rusuk,(np.s_[:,:,0],np.s_[:,:,-1],np.s_[:,0],np.s_[:,-1])):
        if not on: continue
        p,q,nn=G[ix_],H[ix_],fn[ix_]; m=p.shape[1]; d=p-ct; d=u_(d-(d*nn).sum(-1,keepdims=True)*nn); d=u_(d.mean(1,keepdims=True)*.6+d*.4); j=np.arange(m-1); VV+=[p,q]; NN+=[d,d]; TT+=[tx[ix_]]*2; FF.append(np.concatenate([np.stack([k+j,k+j+1,k+m+j+1],1),np.stack([k+j,k+m+j+1,k+m+j],1)])); k+=2*m
    Vv,Nv,Tv=[np.concatenate(x,1) for x in(VV,NN,TT)]; f=np.concatenate(FF); c=np.cross(Vv[:,f[:,1]]-Vv[:,f[:,0]],Vv[:,f[:,2]]-Vv[:,f[:,0]]); bal=(c*Nv[:,f[:,0]]).sum(-1)<0; Fa=np.broadcast_to(f[None],(n,)+f.shape).copy(); Fa[bal]=Fa[bal][:,::-1]; w_=np.ones(n) if warna is None else np.broadcast_to(warna,(n,))
    kk.tambah(nm,(Vv.reshape(-1,3),Nv.reshape(-1,3),(Fa+np.arange(n)[:,None,None]*k).reshape(-1,3),Tv.reshape(-1,2) if uv else None,np.repeat(w_,k)[:,None]*np.ones(3)))
def deret(a,b,lebar,genap=None):      # titik tengah kolom yang mengisi a..b dan lebar sebenarnya; genap = jumlah kolom tetap
    n=genap or max(1,int(round(abs(b-a)/lebar))); w=(b-a)/n; return a+w*(np.arange(n)+.5),abs(w)
def tepi_pipa(kk,nm,q,r,ns=7,halus=1.,tutup=True): kk.pipa(nm,N.gaussian_filter1d(np.asarray(q,float),halus,axis=0,mode='wrap' if tutup else 'nearest'),r,tutup,ns=ns)
def per_potong(m,B):      # tiap potongan terpisah bergerak sebagai benda kaku
    from scipy.sparse.csgraph import connected_components as cc; _,g=np.unique(np.round(m[0],5),axis=0,return_inverse=True); g=g.ravel(); f=g[np.asarray(m[2])]; e=np.concatenate([f[:,[0,1]],f[:,[1,2]]]); k,l=cc(sp_.coo_matrix((np.ones(len(e)),e.T),(g.max()+1,)*2),False); l=l[g]; S=np.zeros((k,nb)); np.add.at(S,l,B); return (S/np.bincount(l)[:,None])[l]
def bobot_bahu(v,atas=.45):      # baris atas ikut badan sebagian, baris bawah ikut lengan atas
    v=np.asarray(v); f1=u_(P['elbow']-P['shoulder']); s=(v*np.where(v[:,:1]>0,1.,-1.)*[1,0,0]+v*[0,1,1]-P['shoulder'])@f1; w=atas+(1-atas)*ss((s+.06)/.12); B=np.zeros((len(v),nb)); B[:,0]=1-w; B[v[:,0]>0,ix['lengan_ki']]=w[v[:,0]>0]; B[v[:,0]<=0,ix['lengan_ka']]=w[v[:,0]<=0]; return B
class Mangkuk:
    """mangkuk helm: F(t,s), t sudut dari depan, s 0 (tepi) .. 1 (puncak). SY,YY,RR: profil tinggi dan jari-jari; AX,AF,AB setengah lebar, depan, belakang"""
    def __init__(s,SY,YY,RR,YR=.032,ZC=.004,AX=.1070,AF=.1250,AB=.1250): s.fy,s.fr=[__import__('scipy.interpolate',fromlist=['x']).PchipInterpolator(SY,a) for a in(YY,RR)]; s.dy,s.dr=s.fy.derivative(),s.fr.derivative(); s.YR,s.ZC,s.AX,s.AF,s.AB,s.H=YR,ZC,AX,AF,AB,YY[-1]
    def __call__(s,t,v,o=0.):
        t,v=np.broadcast_arrays(np.asarray(t,float),np.asarray(v,float)); r=s.fr(v); az=np.where(np.cos(t)>0,s.AF,s.AB); P0=np.stack([s.AX*r*np.sin(t),s.YR+s.fy(v),s.ZC+az*r*np.cos(t)],-1); e=np.clip(v,1e-3,1-1e-3); a=np.stack([s.AX*r*np.cos(t),0*t,-az*r*np.sin(t)],-1); b=np.stack([s.AX*s.dr(e)*np.sin(t),s.dy(e)+1e-6,az*s.dr(e)*np.cos(t)],-1); n=u_(np.cross(b,a)); n=n*np.sign((n*s.luar(P0)).sum(-1,keepdims=True)+1e-12); return P0+n*(np.asarray(o)[...,None] if np.ndim(o) else o)
    def luar(s,Q): return (Q-np.array([0,s.YR+.03,s.ZC]))*[1,.3,1]
    def jarak_kepala(s): H=MANEKIN['manekin'][0]; H=H[H[:,1]>s.YR]; az=np.where(H[:,2]>s.ZC,s.AF,s.AB); v=np.linspace(0,1,400); r=np.interp(H[:,1]-s.YR,s.fy(v),s.fr(v)); return round(((r-np.hypot(H[:,0]/s.AX,(H[:,2]-s.ZC)/az))*s.AX).min()*1000,1)
    def tirai(s,mekar=(.006,.020),masuk=.0035,turun=.004):      # permukaan pelindung leher F(t,-y) dan arah luarnya: y = jarak turun dari tepi mangkuk, mekar makin lebar
        def F(t,v): t,v=np.broadcast_arrays(np.asarray(t,float),np.asarray(v,float)); y=-v; az=np.where(np.cos(t)>0,s.AF,s.AB)-masuk; fl=mekar[0]*(y/.12)+mekar[1]*np.sign(y)*(y/.12)**2; return np.stack([(s.AX-masuk+fl)*np.sin(t),s.YR+turun-y,s.ZC+(az+fl)*np.cos(t)],-1)
        return F,lambda t,v:(lambda t:u_(np.stack([np.sin(t)*1.15,0*t+.12,np.cos(t)],-1)))(np.broadcast_arrays(np.asarray(t,float),np.asarray(v,float))[0])
def tekstur_lempeng(D,nama,lubang=(),tali=(),dasar=(104,104,104),warna_tali=(34,50,112),logam=.93,kasar=.46,karat=.42,warna_karat=(44,70,104),ukur=(384,256),seed=9,tebal_tali=.036,kilap_tepi=.9,gelap=.42,lukis=None,tempaan=1.):
    """tiga peta (warna, normal, orm) berisi empat ragam lempeng bersebelahan (u), v = 0 tepi atas. Warna dalam BGR. lubang [(u,v)], tali [(u0,v0,u1,v1)]. lukis(k,u,v,c) mengubah warna sesudah dasar"""
    import cv2; H,Wc=ukur; rng=np.random.default_rng(seed); os.makedirs(D,exist_ok=True); rt=H/Wc
    def der(s): n=cv2.GaussianBlur(np.tile(rng.standard_normal((H,Wc)).astype(F4),(3,3)),(0,0),s)[H:2*H,Wc:2*Wc]; return n/n.std()
    y,x=np.mgrid[0:H,0:Wc].astype(F4); u,v=x/Wc,y/H; L=[]; tulis=lambda f,a,q:open(os.path.join(D,f),'wb').write(cv2.imencode('.jpg',a,[1,q])[1].tobytes())
    for c in range(4):
        n1,n2,n3=der(3),der(13),der(40); tempa=cv2.GaussianBlur(np.abs(der(9)),(0,0),2); tp=np.clip((.5-np.abs(u-.5))/.07,0,1)*np.clip((1-v)/.05,0,1)*np.clip(v/.03,0,1); hh=kilap_tepi*tp+(.10*n2+.16*tempa+.03*n1)*tempaan; k=np.array(dasar,F4)*(1+np.array((0,-.07,.06,-.12))*tempaan)[c]*(1+(.035*n1+.07*n2+.06*n3)*tempaan)[...,None]
        if lukis is not None: k=lukis(k,u,v,c)
        ka=np.clip((n2*.7+n3*.8+n1*.25-1.75)*.55,0,karat)*(1-.4*tp)+.10*(1-tp)*(karat>0); k=k*(1-ka[...,None])+np.array(warna_karat,F4)*ka[...,None]; r=kasar+.05*n2+.05*n3+.30*ka; m=logam-.5*ka*(logam>0)
        for a,b in lubang: q=np.clip((.040-np.hypot(u-a,(v-b)*rt))/.010,0,1); hh-=1.3*q; k*=(1-.8*q)[...,None]; r+=.4*q; m=m*(1-q)
        for a0,b0,a1,b1 in tali:
            dx,dy=a1-a0,(b1-b0)*rt; l=dx*dx+dy*dy; q=np.clip(((u-a0)*dx+(v-b0)*rt*dy)/l,0,1); di=np.hypot(u-a0-q*dx,(v-b0)*rt-q*dy); w=tebal_tali; a_=np.clip((w-di)/.010,0,1); by=np.clip((w*2.1-di)/.04,0,1)*(1-a_); bu=np.sqrt(np.clip(1-(di/w)**2,0,1)); pl=.5+.5*np.sin((q*np.sqrt(l)/.045+di*9)*2*np.pi)
            k=k*(1-.45*by)[...,None]; k=k*(1-a_[...,None])+np.array(warna_tali,F4)*(.55+.45*bu+.14*pl)[...,None]*a_[...,None]; hh=hh*(1-a_)+(1.5+1.5*bu+.25*pl)*a_; r=r*(1-a_)+.88*a_; m=m*(1-a_)
        k*=(1-gelap*np.clip((.42-v)/.30,0,1))[...,None]; L.append((k,hh,np.clip(r,.2,1),np.clip(m,0,1)+0*u))
    k,hh,r,m=[np.concatenate([l[i] for l in L],1) for i in range(4)]; hh=cv2.GaussianBlur(hh.astype(F4),(0,0),1.); gx=cv2.Sobel(hh,cv2.CV_32F,1,0,ksize=3)*.55; gy=cv2.Sobel(hh,cv2.CV_32F,0,1,ksize=3)*.55; n=np.dstack([-gx,gy,np.ones_like(hh)]); n/=np.linalg.norm(n,axis=2,keepdims=True)
    tulis(nama+'.jpg',np.clip(k,0,255).astype(np.uint8),88); tulis(nama+'_n.jpg',np.clip((n[...,::-1]*.5+.5)*255+.5,0,255).astype(np.uint8),86); tulis(nama+'_r.jpg',np.clip(np.dstack([m,r,0*r])*255,0,255).astype(np.uint8),86)
def relief_(kk,nm,F,N_,us,vs,o,teb=.0016,uv=True,tepi=(1,1,1,1),warna=None):      # lembar di permukaan F(a,b) dengan tinggi o(a,b) di atas permukaan; tepi = (b awal, b akhir, a awal, a akhir)
    A,B=np.meshgrid(us,vs,indexing='ij'); P_=F(A,B); n=N_(A,B); h_=np.broadcast_to(np.asarray(o(A,B) if callable(o) else o,float),A.shape); G=P_+n*(h_+teb)[...,None]; H=P_+n*h_[...,None]; tx=np.stack([(A-us[0])/(us[-1]-us[0]),(B-vs[0])/(vs[-1]-vs[0])],-1).reshape(-1,2) if uv else None
    def pas(S,nr): m=kisi(S); return m[:3] if (m[1].reshape(S.shape)*nr).sum()>0 else (m[0],-m[1],m[2][:,::-1])
    kk.tambah(nm,pas(G,n)+(tx,warna)); kk.tambah(nm,pas(H,-n)+(tx,warna)); t3=tx.reshape(A.shape+(2,)) if uv else None
    for on,S,d,tt in zip(tepi,(np.stack([G[:,0],H[:,0]],1),np.stack([G[:,-1],H[:,-1]],1),np.stack([G[0],H[0]],1),np.stack([G[-1],H[-1]],1)),(G[:,0]-G[:,1],G[:,-1]-G[:,-2],G[0]-G[1],G[-1]-G[-2]),(t3[:,0],t3[:,-1],t3[0],t3[-1]) if uv else [None]*4):
        if on: kk.tambah(nm,pas(S,np.stack([d,d],1))+((np.repeat(tt,2,0),) if uv else ()))
def di_permukaan(F,N_,a,b,o=0.): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); return F(a,b)+N_(a,b)*(np.asarray(o)[...,None] if np.ndim(o) else o)
def panel_(kk,nm,F,N_,pusat,garis,o,teb=.0016,nr=9,bahan_tepi=None,r_tepi=.0022,uv=True):
    """keping di permukaan F(a,b) berbentuk bebas: garis [n,2] = tepi tertutup relatif terhadap pusat, dalam satuan (a,b). o(r) tinggi dari tengah (r=0) ke tepi (r=1)"""
    g=np.vstack([garis,garis[:1]]); n=len(g); r=np.r_[0,np.linspace(0,1,nr)[1:]**.8]; C=pusat+g[:,None]*r[None,:,None]; P_=F(C[...,0],C[...,1]); nn=N_(C[...,0],C[...,1]); h_=np.broadcast_to(np.asarray(o(r) if callable(o) else o,float),r.shape)[None]+0*C[...,0]; G=P_+nn*(h_+teb)[...,None]; q=np.abs(g).max(0); tx=(g[:,None]*r[None,:,None]/q*[.5,-.5]+.5).reshape(-1,2) if uv else None
    m=kisi(G); m=m[:3] if (m[1].reshape(G.shape)*nn).sum()>0 else (m[0],-m[1],m[2][:,::-1]); kk.tambah(nm,m+(tx,)); S=np.stack([G[:,-1],P_[:,-1]+nn[:,-1]*(h_[:,-1]-.0004)[...,None]],1); m=kisi(S); d=(G[:,-1]-G[:,0]); d=d/np.linalg.norm(d,axis=-1,keepdims=True); m=m[:3] if (m[1].reshape(S.shape)*d[:,None]).sum()>0 else (m[0],-m[1],m[2][:,::-1]); kk.tambah(nm,m)
    if bahan_tepi: kk.pipa(f"{nm.split('__')[0]}__{bahan_tepi}",G[:-1,-1],r_tepi,True,ns=6)
    return G
def pita_di(kk,nm,Pq,Nq,setengah,teb,tebal_bawah=0.):      # pita pipih selebar 2*setengah mengikuti titik Pq dengan arah luar Nq; hasil f(i,b), fn(i,b)
    T_=u_(np.gradient(Pq,axis=0)); X_=u_(np.cross(T_,Nq)); m=len(Pq); i_=np.arange(m)*1.; f=dari_tabel(i_,np.array([-1.,1.]),np.stack([Pq-X_*setengah,Pq+X_*setengah],1)); fn=dari_tabel(i_,np.array([-1.,1.]),np.stack([Nq,Nq],1)); relief_(kk,nm,f,fn,i_,np.linspace(-1,1,4),tebal_bawah,teb); return f,fn
def tali_bahu(kk,nm,R,KZ,x0,sA,sB,setengah=.0105,o=.0034,teb=.0026,gesper=None):      # dari depan (tinggi sA) lewat igir bahu ke punggung (tinggi sB)
    s=np.linspace(sA,R.ba(0,x0)+.004,16); s1=np.linspace(R.ba(1,x0)+.004,sB,14); Pq=np.concatenate([R.F(0,0*s+x0,s),R.F(1,0*s1+x0,s1)]); Pq=KZ.tempel(Pq,o); Pq=N.gaussian_filter1d(Pq,1.2,axis=0,mode='nearest'); f,fn=pita_di(kk,nm,Pq,KZ.n(Pq),setengah,teb)
    if gesper:
        i0=2.2; e=setengah/.0105*1.3; p=np.array([f(np.array(i0+a),np.array(b))+fn(np.array(i0+a),np.array(b))*(teb+.0014) for a,b in((-.9,-e),(-.9,e),(1.6,e),(1.6,-e))]); p=np.concatenate([np.linspace(p[i],p[(i+1)%4],4)[:-1] for i in range(4)]); kk.pipa(gesper,p,.0021,True,ns=6); kk.pipa(gesper,np.array([f(np.array(i0+a),np.array(0.))+fn(np.array(i0+a),np.array(0.))*(teb+.0026) for a in(-.9,.4,1.7)]),.0015,ns=5)
    return f,fn
def tirai_bahu(M,A0,LT,KZ,jarak=.0095,masuk=.0040,pinggang=.016,mekar=.040,nt=73,nv=20,jl=.0060,gelung=0.,geser=.16):
    """tirai leher yang jatuh dari tepi mangkuk M sampai bahu, terbuka di wajah (sudut < A0), didorong keluar dari leher dan zirah. Hasil F(t,v), N(t,v); v 0 tepi atas .. 1 ujung bawah"""
    pi=np.pi; KT=Kulit(np.load(SINI+'medan.npz')['dT'],np.array([-.47,yF-.04,-.40]),.004)
    t,v=np.meshgrid(np.linspace(A0,2*pi-A0,nt),np.linspace(0,1,nv),indexing='ij'); y=.006-LT*v+gelung*v*np.abs(np.sin(2.5*(t-pi)))**4; k=np.clip(-y/.20,0,1.15); az=np.where(np.cos(t)>0,M.AF,M.AB)-masuk; fl=-pinggang*np.sin(pi*np.clip(k/.72,0,1))*(.6+.4*np.abs(np.sin(t)))+mekar*np.clip((k-.55)/.45,0,1.3)**1.6; t2=t+np.where(t<pi,-1,1)*geser*k
    G=np.stack([(M.AX-masuk+fl)*np.sin(t2),M.YR+y,M.ZC+(az+fl)*np.cos(t2)],-1)
    for _ in range(30):
        for KK,j in((KZ,jarak),(KT,jl)): d=KK.at(G); G=G+KK.n(G)*np.maximum(j-d,0)[...,None]*.7
        if A0==0: G[:-1,2:]=.6*G[:-1,2:]+.4*N.gaussian_filter(G[:-1],(1.5,1.,0),mode=('wrap','nearest','nearest'))[:,2:]; G[-1]=G[0]
        else: G[:,2:]=.6*G[:,2:]+.4*N.gaussian_filter(G,(1.5,1.,0),mode='nearest')[:,2:]
    F=dari_tabel(t[:,0],v[0],G); return F,arah_luar(F,lambda Q:(Q-[0,0,M.ZC])*[1,0,1]+[0,.02,0],.01,.01)
class Lengan(Bahu):
    """permukaan pelindung lengan kiri dari igir bahu sampai pergelangan, mengikuti siku: F(c,s), c -1..1, s = jarak turun (m)"""
    def __init__(s,R,sudut=140,panjang=.50,mulai=.006,dalam=.146):
        f1=s.f1=R.f1; A=np.array([dalam,R.YL+.012,-.033]); o1=u_(np.array([1.,0,0])-f1*f1[0]); o1=u_(o1-[0,0,o1[2]]); t1=np.arctan2(o1[1],o1[0]); ph=np.linspace(-W(sudut+4),W(sudut+4),73); G=np.minimum(R.zr,R.lz).astype(F4); L_=[]; GL_=np.where(R.lz<.19,R.lz,.05).astype(F4); E0,W0=P['elbow'],P['hand']; f2=u_(W0-E0); De=np.linalg.norm(E0-P['shoulder'])-.045
        def cc(c,e,si,F_=G): d=e*np.cos(ph)[:,None]+si*np.sin(ph)[:,None]; return c+d*radius(F_,R.lo,R.h,np.broadcast_to(c,d.shape),d,.24)[:,None]
        for t in np.linspace(W(94),t1,20): e=np.array([np.cos(t),np.sin(t),0]); L_.append(cc(A+e*.050,e,np.array([0,0,1.])))
        D_=np.linspace(.008,panjang,int(panjang*100)); c0=A+o1*.050; cd=np.stack([(c0+f1*d)*(1-ss((d-.06)/.10))+(P['shoulder']+f1*(d+.045))*ss((d-.06)/.10) if d<De else E0+f2*(d-De) for d in D_]); cd=N.gaussian_filter1d(cd,2.5,axis=0,mode='nearest'); T_=u_(np.gradient(cd,axis=0))
        for c,t,d in zip(cd,T_,D_): e=u_(o1-t*(o1@t)); L_.append(cc(c,e,np.cross(t,e)*(1 if np.cross(t,e)[2]>0 else -1),G if d<.13 else GL_))
        L_=N.gaussian_filter(np.array(L_),(2.5,3.,0),mode='nearest'); lp=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(L_[:,36],axis=0),axis=1))]); f=dari_tabel(lp,ph/W(sudut),L_); s.F=lambda c,v:f(mulai+np.asarray(v,float),c); pus=N.gaussian_filter1d(np.concatenate([np.repeat([c0],20,0),cd]),1.,axis=0); ip=[RG((lp,),pus[:,j],bounds_error=False,fill_value=None) for j in range(3)]
        def Nn(c,v,ea=.02,eb=.002): c,v=np.broadcast_arrays(np.asarray(c,float),np.asarray(v,float)); m=u_(np.cross(s.F(c+ea,v)-s.F(c-ea,v),s.F(c,v+eb)-s.F(c,v-eb))); q=np.stack([g((mulai+v).reshape(-1,1)).reshape(v.shape) for g in ip],-1); return m*np.sign((m*(s.F(c,v)-q)).sum(-1,keepdims=True)+1e-12)
        s.N=Nn; s.maju=1; s.panjang=lp[-1]-mulai; print('lengan panjang cm',round(s.panjang*100,1),'ujung',s.F(np.array(0.),np.array(s.panjang)).round(3),'pergelangan',W0.round(3))
def bobot_lengan(v,atas=.45):      # lengan zirah sampai pergelangan: bahu, lengan atas, lalu lengan bawah
    B=bobot_bahu(v,atas); v=np.asarray(v); q=v*np.where(v[:,:1]>0,1.,-1.)*[1,0,0]+v*[0,1,1]-P['elbow']; f=u_(u_(P['elbow']-P['shoulder'])+u_(P['hand']-P['elbow'])); w=ss((q@f+.03)/.06)
    for sg,a,b in((1,'lengan_ki','siku_ki'),(-1,'lengan_ka','siku_ka')): k=v[:,0]*sg>0; B[k,ix[b]]+=B[k,ix[a]]*w[k]; B[k,ix[a]]*=1-w[k]
    return B
def lembar_paku(kk,nm,F,N_,a0,a1,b0,b1,wa,wb,o,teb,bahan,lis,tepi=(1,1,1,1),lebar=.026,jarak=.050,na=25,nv=15,bahan_paku=None,r=.0046,tinggi=.0026,pipa=.0030,boleh=None):
    """panel kain berisi kapas di permukaan F(a,b): kain bahan, pinggir kain lis di sisi yang dipilih (b0, b1, a0, a1), dan paku berselang-seling. wa, wb: meter tiap satuan a dan b"""
    us,vs=np.linspace(a0,a1,na),np.linspace(b0,b1,nv); relief_(kk,f'{nm}__{bahan}',F,N_,us,vs,o,teb); la,lb=lebar/wa*np.sign(a1-a0),lebar/wb*np.sign(b1-b0); h=o+teb-.0006
    for on,u,v in zip(tepi,(us,us,np.linspace(a0,a0+la,4),np.linspace(a1-la,a1,4)),(np.linspace(b0,b0+lb,4),np.linspace(b1-lb,b1,4),vs,vs)):
        if on: relief_(kk,f'{nm}__{lis}',F,N_,u,v,h,.0022)
    if pipa: g=np.concatenate([di_permukaan(F,N_,us,0*us+b0,o+teb*.5),di_permukaan(F,N_,0*vs+a1,vs,o+teb*.5)[1:],di_permukaan(F,N_,us[::-1],0*us+b1,o+teb*.5)[1:],di_permukaan(F,N_,0*vs+a0,vs[::-1],o+teb*.5)[1:-1]]); tepi_pipa(kk,f'{nm}__{lis}',g,pipa+teb*.35,halus=.6)
    if bahan_paku:
        A0,A1=(a0+(la if tepi[2] else 0))*wa,(a1-(la if tepi[3] else 0))*wa; B0,B1=(b0+(lb if tepi[0] else 0))*wb,(b1-(lb if tepi[1] else 0))*wb; n=max(1,int(round(abs(A1-A0)/jarak))); m=max(1,int(round(abs(B1-B0)/(jarak*.86)))); P_=[]
        for j in range(m): k=j%2; x=A0+(A1-A0)*((np.arange(n-k)+.5+.5*k)/n); P_+=[(c/wa,(B0+(B1-B0)*(j+.5)/m)/wb) for c in x]
        P_=np.array(P_); P_=P_ if boleh is None else P_[boleh(P_[:,0],P_[:,1])]; len(P_) and paku(kk,f'{nm}__{bahan_paku}',di_permukaan(F,N_,P_[:,0],P_[:,1],o+teb),N_(P_[:,0],P_[:,1]),r,tinggi); return len(P_)
    return 0
def lengan_siaga(sd,baju,lain=None):      # titik lengan pada pose siaga; lain: titik tambahan, misalnya lengan yang sedang menggenggam
    sg=1 if sd=='ki' else -1; v=np.concatenate([MANEKIN['tangan'][0],baju]); v=v*[sg,1,1]; v=v[(v[:,0]>.16)&(v[:,1]<-.25)&((v[:,0]>.235)|(v[:,1]>-.6))]; f1=u_(P['hand']-P['elbow']); pr=(v-P['elbow'])@f1; Rs,Rk=sumbu([0,0,1],16),sumbu([0,0,1],-8); bw=np.clip(pr/.04+.5,0,1)[:,None]; u=v-P['elbow']; o=(((u@Rk.T)*bw+u*(1-bw)+P['elbow']-P['shoulder'])@Rs.T+P['shoulder'])*[sg,1,1]; return o if lain is None else np.concatenate([o,lain])
def gantungkan(K,G,nm,sg,arah,gel,jy,ideal,zs,nol,sb,YS,kt,lg,tali='tali_kulit',CZ=-.015,xs=(.150,.380),rs=.0235,jarak=.0040,bobot=.0006):
    """taruh benda G di pinggul sisi sg sedekat mungkin ke badan tanpa menyentuh kt dan lengan lg, lalu gantungkan dengan tali ke sabuk sb. arah: [((miring, hadap), R)], gel: titik gelang, nol: titik G yang ditaruh jy di bawah sabuk"""
    pi=np.pi; az=np.arctan2(sb[:,0],sb[:,2]-CZ); ra=np.hypot(sb[:,0],sb[:,2]-CZ); kl=sb[:,1]>YS-.02
    def Sb(t,y,o): r=np.percentile(ra[kl&(np.abs((az-t+pi)%(2*pi)-pi)<.08)],90)+o; return np.array([r*np.sin(t),y,CZ+r*np.cos(t)])
    A=np.concatenate([titik_permukaan(m[0],m[2],.008) for m in G.values()]); ka=cKDTree(lg); best=None
    for ket,R in arah:
        for zz in zs:
            for x in np.arange(xs[0],xs[1],.005):
                T_=np.array([sg*x,YS-jy,zz])-R@nol; Q=A@R.T+T_; d,_=kt.query(Q,distance_upper_bound=.05)
                if d.min()>jarak: break
            else: continue
            dl=np.minimum(ka.query(Q,distance_upper_bound=.2)[0],.2).min(); low=Q[:,1].min(); n_=x+max(0,.018-dl)*25+max(0,yF+.10-low)*5+abs(ket[0]-ideal)*bobot
            if best is None or n_<best[0]: best=(n_,ket,zz,x,R,T_,dl,low)
    _,ket,zz,x,R,T_,dl,low=best; print(nm,'miring,hadap',ket,'z',zz,'x',round(x,3),'ke lengan mm',round(dl*1000,1),'terendah',round(low,3))
    for n,m in G.items(): K.tambah(n,putar(m,R,T_))
    for g_ in gel:
        p1=R@np.array(g_)+T_; t0=np.arctan2(p1[0],p1[2]-CZ); pa,pb=Sb(t0,YS+.018,.0030),Sb(t0,YS-.020,.0040); mid=(pb+p1)/2+np.array([np.sin(t0),0,np.cos(t0)])*.006; c=Cs(np.arange(4),np.array([pa,pb,mid,p1]))(np.linspace(0,3,22)); ar=u_((c-[0,0,CZ])*[1,0,1])
        for _ in range(25): d=kt.query(c)[0]; c=c+ar*(N.gaussian_filter1d(np.maximum(.0040-d,0)*(np.arange(22)>7)*(np.arange(22)<21),1.2)*.9)[:,None]
        K.pipa(f'{nm}__{tali}',c,.0028,ns=6); a=Sb(t0,YS,0.); n_=np.array([np.sin(t0),0,np.cos(t0)]); w=np.linspace(0,2*pi,17)[:-1]; K.pipa(f'{nm}__{tali}',a+np.outer(np.cos(w)*rs,[0,1.,0])+np.outer(np.sin(w)*.0065,n_)-n_*.0015,.0025,True,ns=6)
    return R,T_
def arah_pedang(yaws,pits):      # sumbu y benda berlawanan dengan arah ujung; yaw 0 = ujung ke belakang, 180 = ujung ke depan
    o=[]
    for yaw in yaws:
        for pit in pits: dr=np.array([np.sin(W(yaw))*np.cos(W(pit)),-np.sin(W(pit)),-np.cos(W(yaw))*np.cos(W(pit))]); up=u_(np.array([0,1.,0])-dr*dr[1]); o.append(((pit,yaw),np.stack([up,-dr,np.cross(up,-dr)],1)))
    return o
def arah_tabung(pits,yaws):      # y benda ke atas dan condong ke belakang sebesar pit; muka (z) menghadap yaw di sisi kanan
    o=[]
    for pit in pits:
        for yaw in yaws: up=np.array([0,np.cos(W(pit)),-np.sin(W(pit))]); nz=np.array([-np.sin(W(yaw)),0,np.cos(W(yaw))]); nz=u_(nz-up*(nz@up)); o.append(((pit,yaw),np.stack([np.cross(up,nz),up,nz],1)))
    return o
