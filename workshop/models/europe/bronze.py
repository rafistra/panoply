# Alat tambahan untuk prajurit Zaman Perunggu dan awal Zaman Besi: bonggol dan garis timbul di zirah, tanduk, sirip helm, gelang. Dijalankan sesudah greek/kit.py dengan exec.
def muka_zirah(Z,depan=True,teb=.0016,sisi=86.,**k):      # F(x,y,o) di atas zirah dada yang baru dibuat; x = jarak menyamping (m, +x kiri pemakai) diukur sepanjang lengkungnya
    T=Z.T; G=Z.GD[0 if depan else 1]; a=np.linspace(0,W(sisi),200)
    def F(x,y,o=0.):
        x,y,o=np.broadcast_arrays(np.asarray(x,float),np.asarray(y,float),np.asarray(o,float)); t=np.clip(np.abs(x)/.150,0,2.6); t=np.sign(x)*t; t=t if depan else np.pi-t; r=T.r(t,y)+(Z.REL(t,y) if getattr(Z,'REL',None) else 0)+(Z.KB(y) if getattr(Z,'KB',None) else 0)+teb+o; return np.stack([r*np.sin(t),y,T.CZ+r*np.cos(t)],-1)
    return F
def isi_jarak(p,d,tutup=False):      # titik berjarak sama d di sepanjang garis 2D
    p=np.asarray(p,float); p=np.vstack([p,p[:1]]) if tutup else p; L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; m=max(2,int(round(L[-1]/d))); q=np.linspace(0,L[-1],m+1); q=q[:-1] if tutup else q; return np.stack([np.interp(q,L,p[:,i]) for i in range(p.shape[1])],1)
def normal_F(F,x,y,o=0.): return u_(F(x,y,o+.004)-F(x,y,o))
def deret(K,nm,F,garis,jarak=.011,r=.0036,h=.0030,cermin_=True,tutup=False,halus_=True):      # deret bonggol kecil di sepanjang garis (x,y)
    g=halus_garis(garis,8) if halus_ else np.asarray(garis,float); p=isi_jarak(g,jarak,tutup)
    for s in((1,-1) if cermin_ else (1,)): q=p*[s,1]; q=q if s>0 or not cermin_ else q[np.abs(q[:,0])>1e-3]; paku(K,nm,F(q[:,0],q[:,1]),normal_F(F,q[:,0],q[:,1]),r,h)
def garis_timbul(K,nm,F,garis,r=.0015,cermin_=True,tutup=False,o=.0002,ns=5,halus_=True):      # garis timbul di sepanjang garis (x,y)
    p=halus_garis(garis,10) if halus_ else isi_jarak(garis,.006)
    for s in((1,-1) if cermin_ else (1,)): K.pipa(nm,F(p[:,0]*s,p[:,1],o),r,tutup,ns=ns)
def lingkar(c,r,n=33): a=np.linspace(0,2*np.pi,n); return np.c_[c[0]+r*np.sin(a),c[1]+r*np.cos(a)]
def tanduk_(K,nm,titik,r,n=44,ns=12,cermin_=True,cincin=()):      # tanduk melengkung lewat titik-titik; r = [(0..1, jari-jari)]; cincin = [(letak, jari-jari, tebal)]
    titik=np.asarray(titik,float); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(titik,axis=0),axis=1))]; c=Cs(L/L[-1],titik); e=np.linspace(0,1,n); rr=np.interp(e,*zip(*r)); 
    for s in((1,-1) if cermin_ else (1,)):
        K.pipa(nm,c(e)*[s,1,1],rr,ns=ns)
        for q,ra,tb in cincin:
            p=c(q)*[s,1,1]; d=u_(c(q,1)*[s,1,1]); K.pipa(nm,np.array([p-d*tb,p-d*tb*.5,p+d*tb*.5,p+d*tb]),np.array([ra*.90,ra,ra,ra*.90]),ns=18)
    return c
def sirip_helm(H,bahan,tinggi,f0=.02,teb=.0016,nm='sirip',urut=20,geser=(0,.14,0),n=81,tepi=.0016,pangkal=-.002,kaki=.012):      # sirip tipis dari dahi lewat puncak ke tengkuk; tinggi(e) dalam meter, e 0 di dahi sampai 1 di tengkuk
    q=H.tahap(nm,urut,geser); t,f=H.garis_puncak(0.,f0,n); P0=H(t,f,0.); n0=H.n(t,f); n0=np.array(n0); n0[:,0]=0; n0=N.gaussian_filter1d(n0,2.5,axis=0,mode='nearest'); n0=u_(n0); e=np.linspace(0,1,n); h=np.asarray(tinggi(e),float); v=np.linspace(0,1,9)[None,:,None]; S=P0[:,None]+n0[:,None]*(pangkal+(h-pangkal)[:,None,None]*v); x=np.array([1.,0,0]); tb=teb*(1+2.2*(1-v)**3)      # lebih tebal di pangkal
    for s in(1,-1): Q=S+x*s*tb; m=kisi(Q); H.K.tambah(f'{q}__{bahan}',m[:3] if m[1][:,0].sum()*s>0 else (m[0],-m[1],m[2][:,::-1]))
    kl=np.concatenate([S[:,-1],S[-1:,0]]); H.K.pipa(f'{q}__{bahan}',np.concatenate([S[:1,0],S[:,-1],S[-1:,0]]),tepi,ns=6); return P0,n0,h
def gelang_lengan_(Z,nm,bahan,x,n=1,r=.0032,jarak=None,sisi=(1,),atas=False,spiral=False,pang=(1.,1.)):      # gelang bulat di lengan bawah (x dari siku) atau lengan atas (x dari bahu); spiral = satu batang yang melilit n kali
    jarak=jarak or 2.1*r*pang[1]; ax=AF1 if atas else AF2; a0=(SH if atas else EL); t=np.linspace(0,2*np.pi,49); u=u_(np.cross(ax,[0,0,1.])); v=np.cross(ax,u); U=np.where(np.abs(Z.lo[0]+Z.h*np.arange(Z.L.shape[0]))[:,None,None]>.14,Z.L,.2).astype(F4)
    def titik(x_,t_): c=a0+ax*np.asarray(x_,float)[...,None]; d=np.cos(t_)[...,None]*u+np.sin(t_)[...,None]*v; rr=radius(U,Z.lo,Z.h,c,d,.085); return c,d,rr
    K2=Kaku()
    if spiral: m=int(48*n); th=np.linspace(0,2*np.pi*n,m); c,d,rr=titik(x+jarak*th/(2*np.pi),th); rr=np.maximum(N.gaussian_filter1d(rr,5,mode='nearest'),rr-.0004); K2.pipa(f'{nm}__{bahan}',c+d*(rr+r*pang[0]+.0006)[:,None],np.r_[r*.5,np.full(m-2,r),r*.5],ns=8)
    else:
        for i in range(n): c,d,rr=titik(0*t[:-1]+x+jarak*i,t[:-1]); rr=np.maximum(N.gaussian_filter1d(rr,4,mode='wrap'),rr-.0004); K2.pipa(f'{nm}__{bahan}',c+d*(rr+r+.0006)[:,None],r,True,ns=8)
    Z.tempel_tulang(K2,a0+ax*(x+jarak*n/2),sisi); return Z
def cakram_z(K,nm,R,profil,na=72,ke=None):      # benda putar menghadap +z dari [(jari-jari, tinggi)]
    r=np.array([a for a,_ in profil],float); z=np.array([b for _,b in profil],float); A,Rr=np.meshgrid(np.linspace(0,2*np.pi,na+1),r,indexing='ij'); S=np.stack([Rr*np.sin(A),Rr*np.cos(A),np.broadcast_to(z,Rr.shape)],-1); m=kisi(S); m=m if m[1][:,2].sum()>0 else (m[0],-m[1],m[2][:,::-1]); K.tambah(nm,m[:3])
def bingkai_bidang(p,n,atas=(0,1.,0)):      # matriks (kanan, atas, luar) di titik p dengan arah luar n
    n=u_(np.asarray(n,float)); x=u_(np.cross(np.asarray(atas,float),n)); y=np.cross(n,x); return np.stack([x,y,n],1)
def pasang(K,K2,R,T):
    for n_,m in K2.hasil().items(): K.tambah(n_,putar(m,R,T))
def gagang_perunggu(K,nm,logam,GP=.047,bahu=.030,jenis='volut',isi=None):      # gagang pedang perunggu: pegangan berusuk, bahu melengkung, pangkal bergulung (volut), cakram, atau kancing
    gagang_pedang(K,f'{nm}__{isi or logam}',GP=GP,w=.0118,t=.0088,lilit=0)
    for y in(-.018,0.,.018): balok(K,f'{nm}__{logam}',np.array([y-.0026,y-.0015,y+.0015,y+.0026]),np.array([.0118,.0136,.0136,.0118]),np.array([.0088,.0104,.0104,.0088]),2.3,nn=14)
    palang_pedang(K,f'{nm}__{logam}',GP+.004,L=bahu,h=.0085,t=.0090,turun=.010)
    if jenis=='volut':
        for s in(1,-1): e=np.linspace(0,1,34); th=e*3.4*np.pi; rr=.0135*(1-e*.80); c=np.array([s*.0165,-GP-.012,0]); K.pipa(f'{nm}__{logam}',np.r_[[[0,-GP-.001,0]],c+np.c_[-s*rr*np.cos(th)*-1*-1,rr*np.sin(th)+0*th,0*th]],np.r_[.0050,np.interp(e,[0,1],[.0046,.0026])],ns=8)
        bubut(K,f'{nm}__{logam}',[-GP-.010,-GP-.008,-GP+.002,-GP+.004],[.0004,.0135,.0150,.0120],18)
    elif jenis=='cakram': bubut(K,f'{nm}__{logam}',[-GP-.012,-GP-.0112,-GP-.006,-GP-.004,-GP+.004],[.0004,.0190,.0215,.0200,.0120],28); bubut(K,f'{nm}__{logam}',[-GP-.020,-GP-.016,-GP-.011],[.0004,.0050,.0070],14)
# ---------------- zirah badan satu lembar sampai puncak bahu ----------------
class Cangkang:
    """permukaan badan depan (1) atau belakang (-1) dalam koordinat (x,s): x = -.17 sampai .17 dari sisi kanan ke kiri pemakai, s = tinggi dari y=-.300 (negatif ke bawah), lalu naik melengkung sampai puncak bahu di s=ATAS. F(x,s,o)"""
    Y0=-.300; ATAS=.245; X1=.170
    def __init__(s,Z,depan=1,ruang=.006,relief=None,bawah=-.33,lebar_bahu=.150,halus=(2.2,2.4),U=None,kembang=0.,y_bawah=-.58,sisi=88.,rata=True,naik_sisi=0.,xmaks=.158):
        U=np.minimum(Z.B,.2) if U is None else U; s.dp=depan; us=np.linspace(-1.06,1.06,107); ss_=np.linspace(bawah,s.ATAS,int((s.ATAS-bawah)/.005)+1); UU,SS=np.meshgrid(us,ss_,indexing='ij'); a=np.clip(SS/s.ATAS,0,1)*np.pi/2; th=W(sisi)*UU; d=np.stack([np.sin(th)*np.cos(a)+lebar_bahu*UU*6.2*np.sin(a),np.sin(a)*.92,depan*np.cos(th)*np.cos(a)],-1); d=u_(d); c=np.stack([0*UU,s.Y0+np.minimum(SS,0),0*UU+Z.CZ],-1)
        R=radius(U,Z.lo,Z.h,c,d,.34); R=np.where(R<.03,np.nan,R); m=np.nanmedian(R); R=np.where(np.isnan(R),m,R); R=np.minimum(R,.245); R=np.where(SS>-.05,np.minimum(R,xmaks/np.maximum(np.abs(d[...,0]),1e-3)),R)      # tidak ikut melebar ke lengan
        if rata: R=N.grey_closing(R,size=(21,15),mode='nearest')      # lembar logam tidak masuk ke lekukan kecil
        S=N.gaussian_filter(R,halus,mode='nearest'); S=S+np.clip(N.gaussian_filter(N.maximum_filter(R-S,size=(5,5)),(1.6,1.6),mode='nearest'),0,.010)
        S2=N.gaussian_filter(R,(6.,5.),mode='nearest'); S2=S2+np.clip(N.gaussian_filter(N.maximum_filter(R-S2,size=(13,11)),(4.,4.),mode='nearest'),0,.008); w2=ss(SS/.05)*ss((np.abs(UU)-.42)/.22); S=S*(1-w2)+S2*w2      # tepi lubang lengan dibuat rata
        r0=radius(U,Z.lo,Z.h,c[:,-1],d[:,-1]*[1,1,0],.34); r0=np.minimum(np.where(r0<.03,np.nanmedian(r0),r0),xmaks/np.maximum(np.abs(d[:,-1,0]),1e-3)); r0=np.maximum(N.gaussian_filter1d(r0,3),r0-.001); w0=ss((SS-(s.ATAS-.055))/.050); S=S*(1-w0)+r0[:,None]*w0      # puncak bahu: sama untuk lembar depan dan belakang
        R=S+ruang+kembang*np.clip((y_bawah+.05-(s.Y0+SS))/.05,0,1.3)**2
        P_=c+d*R[...,None]; Q_=N.gaussian_filter(P_,(1.,4.5,0),mode='nearest'); w_=np.exp(-(SS/.045)**2)[...,None]; P_=P_*(1-w_)+(Q_+d*.0012)*w_; n_=u_(np.cross(np.gradient(P_,axis=0),np.gradient(P_,axis=1))); n_=n_*np.sign((n_*d).sum(-1,keepdims=True)); n_=u_(N.gaussian_filter(n_,(1,1,0),mode='nearest'))
        if naik_sisi: P_=P_+n_*(naik_sisi*ss((np.abs(UU)-.86)/.06))[...,None]
        if relief is not None: P_=P_+n_*relief(UU*s.X1,SS)[...,None]; n_=u_(np.cross(np.gradient(P_,axis=0),np.gradient(P_,axis=1))); n_=n_*np.sign((n_*d).sum(-1,keepdims=True))
        from scipy.interpolate import RegularGridInterpolator as RG; s.IP,s.IN=RG((us,ss_),P_),RG((us,ss_),n_); s.smin=bawah
    def __call__(s,x,t,o=0.):
        x,t,o=np.broadcast_arrays(np.asarray(x,float),np.asarray(t,float),np.asarray(o,float)); q=np.stack([np.clip(x/s.X1,-1.055,1.055),np.clip(t,s.smin,s.ATAS)],-1).reshape(-1,2); return s.IP(q).reshape(x.shape+(3,))+s.IN(q).reshape(x.shape+(3,))*o[...,None]
    def luar(s,Q): return Q-np.array([0,-.33,-.015])*np.array([0,1.,1])
    def tinggi(s,x,y):      # s untuk ketinggian y di garis x
        t=np.linspace(s.smin,s.ATAS,400); yy=s(0*t+x,t)[:,1]; i=int(np.argmin(np.abs(yy-y))); return float(t[i])
def garis_leher(F,x0,y0,pang=2.2,n=17):      # tepi leher dari puncak bahu (x0) ke tengah pada ketinggian y0, lengkung mulus dilihat dari depan
    A=Cangkang.ATAS; y1=float(F(x0,A)[1]); xs=x0*np.cos(np.linspace(0,np.pi/2,n)); g=[(x0,A)]+[(x,F.tinggi(x,y0+(y1-y0)*(x/x0)**pang)) for x in xs[1:]]; g=np.array(g); g[1:-1,1]=N.gaussian_filter1d(g[:,1],1.,mode='nearest')[1:-1]; return g
def luar_teb(F,teb=.0016): return lambda x,s,o=0.:F(x,s,np.asarray(o,float)+teb)      # permukaan luar lembar setebal teb
def cermin_garis(p): p=np.asarray(p,float); q=np.vstack([p,(p*[-1,1])[::-1]]); return q[np.linalg.norm(q-np.roll(q,1,0),axis=1)>1e-5]      # garis tepi sisi kiri (x>0) dari bawah tengah ke atas tengah -> satu keliling penuh
def zirah_cangkang(Z,nm,bahan,garis,garis_b=None,leher=None,ruang=.006,relief=None,relief_b=None,teb=.0016,tepi=None,rr=.0022,h=.0065,kembang=.014,y_bawah=-.58,bawah=-.31,kerah=.018,kerah_luar=.004,medan=True,dalam=None,**k):
    """zirah dua lembar yang bertemu di puncak bahu dan di sisi. garis = tepi sisi kiri (x,s) mulai tengah bawah, sisi, lubang lengan, puncak bahu luar, puncak bahu dalam, tengah leher. Hasil (depan, belakang)"""
    Fd=Cangkang(Z,1,ruang,relief,kembang=kembang,y_bawah=y_bawah,bawah=bawah,naik_sisi=teb+.0016,**k); Fb=Cangkang(Z,-1,ruang,relief_b,kembang=kembang,y_bawah=y_bawah,bawah=bawah,**k); tp=tepi or bahan; A=Cangkang.ATAS; garis_b=garis if garis_b is None else garis_b
    if leher: x0,yd,yb=leher; garis=np.vstack([garis,garis_leher(Fd,x0,yd)]); garis_b=np.vstack([garis_b,garis_leher(Fb,x0,yb)])
    for F,g in((Fd,garis),(Fb,garis_b)): G=cermin_garis(g); lembar_garis(Z.K,f'{nm}__{bahan}',F,G,teb=teb,luar=F.luar,rim=f'{nm}__{tp}',rr=rr,h=h,lewati=lambda m:m[1]>A-.003,dalam=dalam and f'{nm}__{dalam}')
    Z.Fd,Z.Fb=Fd,Fb
    if kerah:      # kerah tegak dari tepi leher depan dan belakang
        def tepi_leher(g): g=cermin_garis(g); i=np.flatnonzero((g[:,1]>A-.002)&(np.abs(g[:,0])<.095)); a,b=i.min(),i.max(); return g[a:b+1]
        p=np.concatenate([Fd(*tepi_leher(garis).T,teb/2),Fb(*tepi_leher(garis_b)[::-1].T,teb/2)]); p=p[np.r_[True,np.linalg.norm(np.diff(p,axis=0),axis=1)>1e-3]]; p=p[:-1] if np.linalg.norm(p[0]-p[-1])<2e-3 else p; c=p.mean(0); p=isi_jarak(p,.004,True); p=N.gaussian_filter1d(p,1.2,axis=0,mode='wrap'); py=N.gaussian_filter1d(p,7,axis=0,mode='wrap'); ke=u_((p-c)*[1,0,1]); p=np.vstack([p,p[:1]]); ke=np.vstack([ke,ke[:1]]); py=np.vstack([py,py[:1]])-p; v=np.linspace(0,1,7)
        I=np.arange(len(p),dtype=float); f=lambda a,b:(lambda a,b:np.stack([np.interp(a,I,p[:,i]) for i in range(3)],-1)+np.stack([np.interp(a,I,py[:,i]) for i in range(3)],-1)*ss(b)[...,None]+np.stack([np.interp(a,I,ke[:,i]) for i in range(3)],-1)*(kerah_luar*np.maximum(b,0)**1.5)[...,None]+np.array([0,1.,0])*(kerah*b)[...,None])(*np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)))
        Z.K.lembar(f'{nm}__{bahan}',f,I,v,-teb/2,teb,lambda Q:(Q-c)*[1,0,1]); Z.K.pipa(f'{nm}__{tp}',f(I[:-1],0*I[:-1]+1),rr,True,ns=7); Z.Fkerah=f
    if medan: Z.tambah_medan((nm+'__',))
    return Fd,Fb
