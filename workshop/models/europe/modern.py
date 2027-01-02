# Alat tambahan untuk kelompok modern (kirasir1815, jacobite, sappenpanzer, farina): kerah rebah, saku, jahitan, epolet berumbai, kain kotak-kotak tenunan,
# hulu pedang keranjang, senapan Gewehr 98, granat bergagang, kaleng masker gas, dan pemotong kawat.
# Dipakai dari workshop/models/<id>/build.py dengan exec; baris pertama berkas ini menjalankan kit Yunani. Semua ukuran dalam meter.
import os
exec(compile(open('/home/claude/zirah/bengkel/greek/kit.py').read(),'greek/kit.py','exec'))
from scipy.interpolate import RegularGridInterpolator as _RG
bc_=lambda *a:np.broadcast_arrays(*[np.asarray(x,float) for x in a])
def folder_aset(Z): d=os.path.join(os.getcwd(),'assets/site/armours',Z.id)+'/'; os.makedirs(d,exist_ok=True); return d
def ekstrusi(K,nm,pts,z0,z1,R=np.eye(3),T=0.):      # pelat rata dari poligon (x,y) setebal z0..z1
    p=np.asarray(pts,float); p=p if np.sum(p[:,0]*np.roll(p[:,1],-1)-np.roll(p[:,0],-1)*p[:,1])>0 else p[::-1]; f=telinga(p); n=len(p); R=np.asarray(R,float); g=lambda V,Nn,F:K.tambah(nm,(np.asarray(V)@R.T+T,np.asarray(Nn)@R.T,np.asarray(F)))
    g(np.c_[p,0*p[:,0]+z1],np.repeat([[0,0,1.]],n,0),f); g(np.c_[p,0*p[:,0]+z0],np.repeat([[0,0,-1.]],n,0),f[:,::-1]); q=np.roll(p,-1,0); d=q-p; no=u_(np.c_[d[:,1],-d[:,0],0*d[:,0]]); V=np.stack([np.c_[p,0*p[:,0]+z0],np.c_[q,0*p[:,0]+z0],np.c_[q,0*p[:,0]+z1],np.c_[p,0*p[:,0]+z1]],1).reshape(-1,3); k=np.arange(n)[:,None]*4; g(V,np.repeat(no,4,0),np.concatenate([k+[0,1,2],k+[0,2,3]]))
def unik(p): p=np.asarray(p,float); return p[np.r_[True,np.linalg.norm(np.diff(p,axis=0),axis=1)>2e-5]]      # buang titik kembar supaya arah pipa selalu ada
def lentur(Z,K2,badan=-.392):      # benda tipis yang harus ikut menekuk bersama bahu: bobotnya diambil dari kulit terdekat
    for n,m in K2.hasil().items():
        m=tuple(m[:4]); W_=bobot_titik(m[0]); b=m[0][:,1]<badan; W_[b]=0; W_[b,0]=1
        if n in Z.J:
            lama=Z.J[n] if len(Z.J[n])>3 else tuple(Z.J[n][:3])+(np.zeros((len(Z.J[n][0]),2)),); w0=Z.W.get(n); w0=w0 if isinstance(w0,np.ndarray) else seperti_kulit(Z.J[n][:3]); Z.J[n]=sambung([lama,m]); Z.W[n]=np.concatenate([w0,W_])
        else: Z.J[n]=m; Z.W[n]=W_
# ---------------- permukaan badan ----------------
class Muka:      # permukaan halus di sekeliling badan: F(t,y,o); geser(t0,x,y,o): x meter ke kiri pemakai dari sudut t0
    def __init__(s,Z,y0,y1,ruang=.0014,halus=(2.5,2.5)): s.T=TabungBadan(np.minimum(Z.B,.2),Z.lo,Z.h,Z.CZ,y0,y1,ruang,None,None,halus=halus); s.CZ=Z.CZ
    def __call__(s,t,y,o=0.): t,y,o=bc_(t,y,o); r=s.T.r(t,y)+o; return np.stack([r*np.sin(t),y,s.CZ+r*np.cos(t)],-1)
    def geser(s,t0,x,y,o=0.): x,y,o=bc_(x,y,o); r0=float(s.T.r(np.array(t0),np.array(y.mean()))); a=np.linspace(-1.1,1.1,89)+t0; p=s(a,0*a+y.mean()); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; L-=np.interp(t0,a,L); return s(np.interp(x,L,a),y,o)
    def luar(s,Q): return (Q-[0,0,s.CZ])*[1,0,1]
def atas_bahu(Z,ytop=-.128,pusat=(0.,-.285,-.022),smaks=.26,halus=(2.,2.5),lengan=True):
    """P(t,s,o): t sudut dari depan (rad), s jarak menyusuri permukaan mulai dari leher (y=ytop) ke luar dan ke bawah"""
    U=np.minimum(np.minimum(Z.B,Z.L) if lengan else Z.B,.2); j=int((ytop-Z.lo[1])/Z.h); j1=int((-.60-Z.lo[1])/Z.h); U=U[:,j1:j+2].copy(); U[:,-1]=.2; lo=Z.lo+[0,j1*Z.h,0]; a=np.linspace(-np.pi,np.pi,145); ph=np.linspace(W(6),W(128),110); A,H_=np.meshgrid(a,ph,indexing='ij'); d=np.stack([np.sin(A)*np.sin(H_),np.cos(H_),np.cos(A)*np.sin(H_)],-1); c=np.array(pusat); R=radius(U,lo,Z.h,np.broadcast_to(c,d.shape),d,.30); R=np.maximum(N.gaussian_filter(R,halus,mode=('wrap','nearest')),R-.001); P_=c+d*R[...,None]; s=np.linspace(0,smaks,70); Q=np.zeros((145,70,3))
    for i in range(145): k=np.flatnonzero(P_[i,:,1]<ytop-.006); p=P_[i,max(k[0],1):]; L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; Q[i]=np.stack([np.interp(s,L,p[:,m]) for m in range(3)],1)
    Q[0]=Q[-1]=(Q[0]+Q[-1])/2; n=u_(np.cross(np.gradient(Q,axis=0),np.gradient(Q,axis=1))); n=n*np.sign((n*(Q-c)).sum(-1,keepdims=True)); n=u_(N.gaussian_filter(n,(1.5,1.5,0),mode='nearest')); fq,fn=_RG((a,s),Q),_RG((a,s),n)
    def P(t,s_,o=0.): t,s_,o=bc_(t,s_,o); q=np.stack([np.mod(t+np.pi,2*np.pi)-np.pi,np.clip(s_,0,smaks)],-1).reshape(-1,2); return fq(q).reshape(t.shape+(3,))+fn(q).reshape(t.shape+(3,))*o[...,None]
    P.c=c; return P
# ---------------- bagian seragam ----------------
def kerah_rebah(Z,nm,bahan,lebar=lambda t:.048+.022*np.clip(np.cos(t),0,1)**3,tegak=.030,buka=(3.,14.),ytop=-.130,o=.0030,teb=.0030,jahit=None,rebah=.0055,turun=.010,buka_atas=None):
    """kerah tegak yang dilipat rebah. buka = setengah celah depan di lipatan dan di ujung (derajat); tegak = tinggi lipatan dari dasar leher; turun = lipatan lebih rendah di depan"""
    P=atas_bahu(Z,ytop); K=Kaku(); vs=np.linspace(0,1,23)
    def F(u,v,off=0.):
        u,v,off=bc_(u,v,off); g=np.interp(v,[0,.30,.42,1],[buka[0]+1.,buka[0],buka[0],buka[1]]); t=np.pi+u*(np.pi-W(g)); h=tegak-turun*np.clip(np.cos(t),0,1)**2; b=P(t,0*t+.004,o); ar=(b-[0,0,-.030])*[1,0,1]; ar=u_(ar); up=np.array([0,1.,0]); w=lebar(t); q=np.clip((v-.42)/.58,0,1); dalam_=b+up*(h*np.clip(v/.30,0,1))[...,None]-ar*(.004*np.clip(v/.30,0,1))[...,None]; e=np.clip((v-.30)/.12,0,1)*np.pi; puncak=b+up*(h+.0035*np.sin(e))[...,None]+ar*(-.004+rebah*(1-np.cos(e))/2)[...,None]
        s=q*w; luar_=P(t,np.maximum(s-h*.72,0)+.004,o+teb+.0016+.0020*np.exp(-np.maximum(s-h*.72,0)/.01)); naik=np.clip(1-s/(h*.72+1e-6),0,1); luar_=luar_+up*(h*naik)[...,None]+ar*((rebah-.004)*naik**.5*0+(rebah-.004)*naik)[...,None]; S=np.where((v<.30)[...,None],dalam_,np.where((v<.42)[...,None],puncak,luar_)); return S
    u=np.linspace(-1,1,113); g=F(*np.meshgrid(u,vs,indexing='ij')); g=N.gaussian_filter(g,(.8,.7,0),mode='nearest'); f=_RG((u,vs),g); G=lambda a,b:(lambda a,b:f(np.stack([np.clip(a,-1,1),np.clip(b,0,1)],-1).reshape(-1,2)).reshape(a.shape+(3,)))(*bc_(a,b)); lu=lambda Q:Q-(P.c+[0,-.02,0])
    def nn(a,b): e=.012; n=u_(np.cross(G(a+e,b)-G(a-e,b),G(a,b+e)-G(a,b-e))); return n
    A,V=np.meshgrid(u,vs,indexing='ij'); n=nn(np.clip(A,-.985,.985),np.clip(V,.015,.985)); ac=(n[:,-4]*lu(g[:,-4])).sum(); n=n*np.sign(ac); S1,S0=g+n*teb,g
    for S,sg in((S1,1),(S0,-1)): m=kisi(S); Nn=(n*sg).reshape(-1,3); f_=m[2]; c=np.cross(m[0][f_[:,1]]-m[0][f_[:,0]],m[0][f_[:,2]]-m[0][f_[:,0]]); b=(c*Nn[f_[:,0]]).sum(1)<0; f_=np.where(b[:,None],f_[:,::-1],f_); K.tambah(f'{nm}__{bahan}',(m[0],Nn,f_))
    M=(S0+S1)/2; tp=np.concatenate([M[:,-1],M[-1,::-1],M[::-1,0],M[0]]); K.pipa(f'{nm}__{bahan}',tp[np.r_[True,np.linalg.norm(np.diff(tp,axis=0),axis=1)>1e-5]],teb*.52,True,ns=6)
    if jahit: k=-3; K.pipa(f'{nm}__{jahit}',np.concatenate([S1[3:-3,k]]),.00055,ns=4)
    Z.Kr=(S1,n); lentur(Z,K); return Z
def kerah_tegak(Z,nm,bahan,tinggi=.052,turun=.026,kaki=.006,ytop=-.140,o=.0040,teb=.0034,celah=1.0,miring=.010,jahit=None):
    """kerah tegak: kaki pendek menempel di bahu, lalu naik mengikuti leher. turun = depan lebih rendah; celah = setengah celah depan (derajat)"""
    P=atas_bahu(Z,ytop); K=Kaku(); us=np.linspace(-1,1,85); vs=np.linspace(0,1,13); ta=np.linspace(-np.pi,np.pi,145); sa=np.linspace(0,.02,6); PA=P(ta[:,None],sa[None],o); PA=np.concatenate([N.gaussian_filter1d(PA[:-1],5,axis=0,mode='wrap'),PA[:1]*0]); PA[-1]=PA[0]; fP=_RG((ta,sa),PA); P=lambda t,s,o_:fP(np.stack([np.mod(t+np.pi,2*np.pi)-np.pi,np.clip(s,0,.02)],-1).reshape(-1,2)).reshape(np.shape(t)+(3,))
    def F(u,v):
        u,v=bc_(u,v); t=np.pi+u*(np.pi-W(celah)); h=tinggi-turun*np.clip(np.cos(t),0,1)**2; b=P(t,.003+kaki*np.clip(1-v/.22,0,1),o); ar=u_((b-[0,0,-.030])*[1,0,1]); q=np.clip((v-.12)/.88,0,1); return b+np.array([0,1.,0])*(h*q)[...,None]-ar*(miring*q)[...,None]
    U_,V_=np.meshgrid(us,vs,indexing='ij'); g=F(U_,V_); g=N.gaussian_filter(g,(1.0,1.1,0),mode='nearest'); n=u_(np.cross(np.gradient(g,axis=0),np.gradient(g,axis=1))); ar=(g-[0,0,-.030])*[1,0,1]; n=n*np.sign((n*ar).sum()); S1,S0=g+n*teb,g-n*.0004
    for S,sg in((S1,1),(S0,-1)): m=kisi(S); Nn=(n*sg).reshape(-1,3); f_=m[2]; c=np.cross(m[0][f_[:,1]]-m[0][f_[:,0]],m[0][f_[:,2]]-m[0][f_[:,0]]); b=(c*Nn[f_[:,0]]).sum(1)<0; K.tambah(f'{nm}__{bahan}',(m[0],Nn,np.where(b[:,None],f_[:,::-1],f_)))
    M=(S0+S1)/2; K.pipa(f'{nm}__{bahan}',unik(np.concatenate([M[:,-1],M[-1,::-1],M[::-1,0],M[0]])),teb*.60,True,ns=6)
    if jahit: K.pipa(f'{nm}__{jahit}',unik(S1[2:-2,-3]),.00055,ns=4)
    lentur(Z,K); return Z
def tali_dagu_sisik(H,kulit,logam,w=.0115,turun=.118,z=.030,nm='tali',langkah=.0085):      # tali dagu kulit berlapis sisik logam kecil
    q=H.tahap(nm,80,[0,-.10,.02]); a=np.linspace(-1,1,41); p=np.stack([np.sin(a*np.pi*.5)*(H.AX-.020),-turun+(.070+H.Yb)*np.abs(a)**1.5,z-.006*(1-np.abs(a))],1); U=np.minimum(H.Z.B,.2)
    for _ in range(12): d=sampel(U,H.Z.lo,H.Z.h,p); g_=np.stack([sampel(U,H.Z.lo,H.Z.h,p+e)-sampel(U,H.Z.lo,H.Z.h,p-e) for e in np.eye(3)*.004],-1); p=p+u_(g_+1e-9)*np.clip(.0030-d,-.004,.01)[:,None]*.7; p=N.gaussian_filter1d(p,1.,axis=0,mode='nearest')
    p[0]=H(-np.pi/2,.02,-.0034); p[-1]=H(np.pi/2,.02,-.0034); p=N.gaussian_filter1d(p,.8,axis=0,mode='nearest'); H.K.isi(f'{q}__{kulit}',[Sj.pita(p,np.repeat([[0,0,1.]],41,0),.0020,w*.9)])
    L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; P=lambda s:np.stack([np.interp(s,L,p[:,i]) for i in range(3)],-1); m=L[-1]/2
    for sg in(1,-1):
        for s in np.arange(.022,m-.006,langkah): c=P(np.array([m+sg*(s-.0062),m+sg*s,m+sg*(s+.0062)])); n=u_(np.cross(c[2]-c[0],[0,0,1.])); n=n*np.sign(n@(c[1]-np.array([0,-.01,c[1][2]]))); H.K.isi(f'{q}__{logam}',[Sj.pita(c+n*np.array([[.0042],[.0036],[.0018]]),np.repeat([[0,0,1.]],3,0),.0014,w)])
    return H
def depan_rapat(Z,x0=-.02,x1=.05,y0=-.90,y1=-.150,halus=2.2):      # P(x,y,o): permukaan depan yang mengikuti setiap lekuk, untuk lajur kancing
    U=np.minimum(Z.B,.2); xs=np.linspace(x0,x1,8); ys=np.linspace(y0,y1,150); X,Y_=np.meshgrid(xs,ys,indexing='ij'); r=radius(U,Z.lo,Z.h,np.stack([X,Y_,0*X+Z.CZ],-1).reshape(-1,3),np.broadcast_to([0,0,1.],(X.size,3)),.40).reshape(X.shape); r=N.gaussian_filter(r,(.8,halus),mode='nearest'); f=_RG((xs,ys),Z.CZ+r)
    def P(x,y,o=0.): x,y,o=bc_(x,y,o); return np.stack([x,y,f(np.stack([np.clip(x,x0,x1),np.clip(y,y0,y1)],-1).reshape(-1,2)).reshape(x.shape)+o],-1)
    return P
def punggung_sepatu(Z,yaw=10.):      # Q(a,s,o): a sudut dari mendatar ke depan sampai tegak, s geser ke samping; hasil juga arah samping
    U=np.minimum(Z.B,.2); ak=J['ankle']; d0=np.array([np.sin(W(yaw)),0,np.cos(W(yaw))]); sm=np.array([np.cos(W(yaw)),0,-np.sin(W(yaw))]); c=np.array([ak[0],yF+.034,ak[2]+.006])+d0*.022
    def Q(a,s,o=.0016): a,s=np.broadcast_arrays(np.asarray(a,float),np.asarray(s,float)); d=d0*np.cos(W(a))[...,None]+np.array([0,1.,0])*np.sin(W(a))[...,None]; q=c+sm*s[...,None]; r=radius(U,Z.lo,Z.h,q.reshape(-1,3),d.reshape(-1,3),.16).reshape(a.shape); return q+d*(r+o)[...,None]
    return Q,sm
def tali_sepatu(Z,nm,bahan,lubang='besi',n=5,a0=40.,a1=92.,yaw=10.,w=.013):
    """tali silang di punggung sepatu; a0 dan a1 sudut dari mendatar ke depan sampai tegak (derajat)"""
    U=np.minimum(Z.B,.2); K2=Kaku(); ak=J['ankle']; d0=np.array([np.sin(W(yaw)),0,np.cos(W(yaw))]); sm=np.array([np.cos(W(yaw)),0,-np.sin(W(yaw))]); c=np.array([ak[0],yF+.034,ak[2]+.006])+d0*.022
    def Q(a,s,o=.0016): a,s=np.broadcast_arrays(np.asarray(a,float),np.asarray(s,float)); d=d0*np.cos(W(a))[...,None]+np.array([0,1.,0])*np.sin(W(a))[...,None]; q=c+sm*s[...,None]; r=radius(U,Z.lo,Z.h,q.reshape(-1,3),d.reshape(-1,3),.16).reshape(a.shape); return q+d*(r+o)[...,None]
    A=np.linspace(a0,a1,n); s=np.linspace(-1,1,9)
    for i,a in enumerate(A):
        K2.pipa(f'{nm}__{bahan}',unik(Q(a+0*s,s*w)),.0013,ns=5)
        if i<n-1: K2.pipa(f'{nm}__{bahan}',unik(Q(np.linspace(a,A[i+1],9),s*w)),.0012,ns=5); K2.pipa(f'{nm}__{bahan}',unik(Q(np.linspace(a,A[i+1],9),-s*w)),.0012,ns=5)
        for sg in(1,-1): K2.bola(f'{nm}__{lubang}',Q(np.array([a]),np.array([sg*w]),.0006)[0],.0026,(1,1,1),1)
    for n_,m in list(K2.hasil().items()): K2.tambah(n_,cermin([m])[0])
    for n_,m in K2.hasil().items(): Z.K.tambah(n_,m)
    return Z
def jahitan(K,nm,bahan,p,r=.00062): K.pipa(f'{nm}__{bahan}',p,r,ns=4)
def saku(Z,F,nm,bahan,t0,y0,w,h,lid=.045,ujung=.012,kancing=None,rk=.0060,tebal=.0060,jahit=None,miring=0.,badan=True,lipit=False,rata=0.):
    """saku tempel dengan tutup: y0 tepi atas, w setengah lebar, h tinggi; lid tinggi tutup; ujung = tutup runcing ke tengah; miring = kemiringan (m per m); badan=False hanya tutup"""
    K=Z.K; G=lambda x,y,o:F.geser(t0,x,y+miring*np.asarray(x),o); u=np.linspace(-1,1,19); v=np.linspace(0,1,15)
    if badan:
        tb=lambda a,b:tebal*np.clip((1-np.abs(a)**8)*(1-np.abs(2*b-1)**8),0,1)**.5+(.0014*np.exp(-(a/.16)**2) if lipit else 0); K.lembar(f'{nm}__{bahan}',lambda a,b:(lambda a,b:G(a*w*(1+.03*b),y0-h*b,.0004+tb(a,b)))(*bc_(a,b)),u,v,0.,.0012,F.luar)
        if jahit: e=np.linspace(-.93,.93,21); K.pipa(f'{nm}__{jahit}',unik(np.concatenate([G(0*e-w*.945,np.linspace(y0-.02,y0-h*.94,21),tebal*.72+.0016),G(e*w,0*e+y0-h*.945,tebal*.72+.0016),G(0*e+w*.965,np.linspace(y0-h*.94,y0-.02,21),tebal*.72+.0016)])),.0006,ns=4)
    lt=lambda a:lid+ujung*(1-np.abs(a)**1.3); FL=lambda a,b:(lambda a,b:G(a*w*1.06,y0+.004-lt(a)*b,(tebal+.0014 if badan else .0012)*(.45+.55*np.clip(b*3,0,1))*(1-.25*np.abs(a)**6)+.0006))(*bc_(a,b)); K.lembar(f'{nm}__{bahan}',FL,u,np.linspace(0,1,9),0.,.0024,F.luar); e=np.linspace(-1,1,25); q=unik(np.concatenate([FL(0*e-1,(e+1)/2),FL(e,0*e+1),FL(0*e+1,(1-e)/2)])); K.pipa(f'{nm}__{bahan}',q+u_(F.luar(q))*.0012,.0013,ns=5)
    if jahit: q=unik(np.concatenate([FL(0*e-.93,(e+1)/2*.88),FL(e*.93,0*e+.88),FL(0*e+.93,(1-e)/2*.88)])); K.pipa(f'{nm}__{jahit}',q+u_(F.luar(q))*.0026,.0006,ns=4)
    if kancing: c=FL(np.array([0.]),np.array([.72])); n=u_(F.luar(c)); bulat_kancing(K,f'{nm}__{kancing}',c[0]+n[0]*.0024,n[0],rk)
def bulat_kancing(K,nm,p,n,r=.0075,h=.0032):      # kancing bundar sedikit cembung
    n=u_(np.asarray(n,float)); a=u_(np.cross([0,1.,.01],n)); R=np.stack([a,n,np.cross(a,n)],1); bubut(K,nm,np.array([0,.0010,h*.62,h*.92,h]),np.array([r*.93,r,r*.86,r*.45,.0002]),14,R=R,T=np.asarray(p,float))
def lengan_manset(Z,nm,bahan,x0,x1,tebal=.0030,lebih=.0022,tepi=.0016,jns_tepi=None,lancip=0.,jahit=None):      # manset lipat di ujung lengan: tabung dari x0 sampai x1 (m dari siku)
    Z.pelindung_lengan(nm,bahan,x0=x0,x1=x1,penuh=True,tali=None,teb=tebal,tepi=tepi,jns_tepi=jns_tepi,lebih=lebih,nu=41,nv=7)
    if jahit: T=Z.lengan_tabung(x0,x1+.01,lebih+tebal+.0004); a=np.linspace(-np.pi,np.pi,41)[:-1]; K2=Kaku(); K2.pipa(f'{nm}__{jahit}',T(a,0*a+x0+.006),.0006,True,ns=4); Z._anggota(K2,'hasta_')
def epolet(Z,nm,bahan,tali=None,rumbai=True,n=54,pj=.058,x0=.088,x1=.186,w=.026,kancing=None):
    """epolet: lidah kain dari pangkal leher ke ujung bahu, bulan sabit tebal, dan rumbai benang"""
    U=np.minimum(np.minimum(Z.B,Z.L),.2); SK=Kulit(U,Z.lo,Z.h); K2=Kaku(); tl=tali or bahan
    def S(u,v,o=0.):      # u 0..1 sepanjang bahu, v -1..1 depan belakang
        u,v,o=bc_(u,v,o); x=x0+(x1-x0)*u; wd=w*np.interp(u,[0,.10,.25,1],[.55,.80,.86,1.]); p=np.stack([x,-.150-.045*np.maximum(u,0)**1.5-.4*(v*wd)**2/.05,-.030+v*wd],-1); q=p.reshape(-1,3)
        for _ in range(14): d=sampel(U,Z.lo,Z.h,q); g=SK.n(q); g=u_(g*[1,1,.35]+[0,.55,0]); q=q-g*np.clip(d,-.02,.03)[:,None]*.8
        return q.reshape(p.shape)+SK.n(q).reshape(p.shape)*o[...,None]
    lu=lambda Q:0*Q+[.25,1.,0]; K2.lembar(f'{nm}__{tl}',lambda a,b:S(a,b,.0042),np.linspace(0,1,19),np.linspace(-1,1,9),0.,.0030,lu); e=np.linspace(0,1,25); K2.pipa(f'{nm}__{bahan}',unik(np.concatenate([S(e[::-1],0*e-1,.0056),S(0*e,2*e-1,.0056),S(e,0*e+1,.0056)])),.0019,ns=6)
    th=np.linspace(W(-112),W(112),49); ct=S(np.array([.86]),np.array([0.]),.006)[0]; ax=u_(S(np.array([1.]),np.array([0.]))[0]-S(np.array([.75]),np.array([0.]))[0]); az=np.array([0,0,1.]); up=u_(np.cross(az,ax)); up=up*np.sign(up[1]); R_=w*1.28; cr=ct+R_*(np.cos(th)[:,None]*ax+np.sin(th)[:,None]*az)+up*.0030-np.array([0,1.,0])*(.020*np.clip(np.cos(th),0,1)**2)[:,None]
    K2.pipa(f'{nm}__{bahan}',cr,.0066*np.interp(np.linspace(0,1,49),[0,.25,.75,1],[.45,1,1,.45]),ns=10)
    K2.pipa(f'{nm}__{bahan}',cr-.0078*(np.cos(th)[:,None]*ax+np.sin(th)[:,None]*az)+up*.0018,.0034,ns=7)
    K2.lembar(f'{nm}__{bahan}',lambda a,b:(lambda a,b:ct+R_*b[...,None]*(np.cos(W(112)*a)[...,None]*ax+np.sin(W(112)*a)[...,None]*az)+up*(.0046-.0014*b[...,None])-np.array([0,1.,0])*(.020*np.clip(np.cos(W(112)*a)*b,0,1)**2)[...,None])(*bc_(a,b)),np.linspace(-1,1,25),np.linspace(.02,1,7),0.,.0030,lu)
    if rumbai:
        rg=np.random.default_rng(3)
        for baris in range(2):
            for i in range(n):
                a=np.interp(i+.5*baris,[0,n],[W(-100),W(100)]); d=np.cos(a)*ax+np.sin(a)*az; p0=ct+R_*d+up*.0006-np.array([0,.020*max(np.cos(a),0)**2,0]); s=np.linspace(0,1,8); L=pj*rg.uniform(.93,1.02); q=p0+d*(.0045+.0035*baris)*np.sin(np.clip(s*3,0,1)*np.pi/2)[:,None]-np.array([0,1.,0])*(L*s)[:,None]+np.array([.0015*rg.normal(),0,.0015*rg.normal()])*s[:,None]
                for _ in range(4): dd=sampel(U,Z.lo,Z.h,q); q=q+SK.n(q)*np.clip(.0030+.0022*baris-dd,0,.02)[:,None]*np.clip(s*6,0,1)[:,None]
                K2.pipa(f'{nm}__{bahan}',q,.0021,ns=5)
    if kancing: p=S(np.array([.10]),np.array([0.]),.0072)[0]; bulat_kancing(K2,f'{nm}__{kancing}',p,[0,1.,.1],.0070)
    K3=Kaku(); [K3.tambah(n_,m) for n_,m in K2.hasil().items()]; [K3.tambah(n_,cermin([m])[0]) for n_,m in K2.hasil().items()]; lentur(Z,K3); return Z
# ---------------- kain kotak-kotak (tartan) dan stoking diagonal ----------------
def tenun(f,sett,px=512,ulang=1,aus=.18,seed=4,miring=True,skala=1.):
    """gambar tenunan kepar 2/2. sett: [(warna,jumlah benang), ...] dari poros ke poros, lalu dicerminkan; warna lusi dan pakan sama"""
    h=lambda c:np.array([int(c[i:i+2],16) for i in(1,3,5)],float); s=list(sett)+list(sett)[-2:0:-1]; b=np.concatenate([np.repeat(h(c)[None],n,0) for c,n in s]); b=np.tile(b,(ulang,1)); n=len(b); q=(np.arange(px)*n/px).astype(int); rg=np.random.default_rng(seed); b=b*(1+rg.normal(0,.05,(n,1))); i,j=np.meshgrid(q,q,indexing='ij'); k=((i+j)//2)%2==0; im=np.where(k[...,None],b[j],b[i]); im=N.gaussian_filter(im,(.55,.55,0),mode='wrap'); c=N.gaussian_filter(rg.normal(size=(px,px)),18,mode='wrap'); c/=c.std(); g=im.mean(-1,keepdims=True); im=im*(1-aus*.35)+(g*.6+40)*aus*.35; im=im*(1+.035*c)[...,None]; Image.fromarray(np.clip(im,0,255).astype('uint8')).save(f,quality=84); return n
def kotak_diagonal(f,a,b,px=384,n=4,garis=None,seed=6):      # kotak miring dua warna untuk stoking kain
    h=lambda c:np.array([int(c[i:i+2],16) for i in(1,3,5)],float); y,x=np.mgrid[0:px,0:px]/px; u,v=(x+y)*n,(x-y)*n; k=(np.floor(u)+np.floor(v))%2; im=np.where((k>0)[...,None],h(a),h(b)); m=((x*px+y*px)//2)%2; im=im*(1+.06*(m-.5))[...,None]; rg=np.random.default_rng(seed); c=N.gaussian_filter(rg.normal(size=(px,px)),14,mode='wrap'); c/=c.std(); im=N.gaussian_filter(im,(1.,1.,0),mode='wrap')*(1+.05*c)[...,None]; Image.fromarray(np.clip(im,0,255).astype('uint8')).save(f,quality=84)
def kain_sampir(Z,nm,bahan,garis,lebar,arah=None,lipat=3,dalam_=.012,skala=.22,off=.004,teb=.0024,nu=90,nv=49,rapat=1.,medan=None,ulang=8,halus=1.2,fase=0.):
    """kain panjang berlipat yang menyusuri permukaan badan. garis: titik tengah; lebar(s): setengah lebar; lipat = banyaknya lipatan memanjang; rapat>1: kain aslinya lebih lebar daripada yang tampak (untuk gambar)"""
    U=np.minimum(np.minimum(Z.B,Z.L),.2) if medan is None else medan; SK=Kulit(U,Z.lo,Z.h); c=halus_garis(np.asarray(garis,float),12); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))]; s=np.linspace(0,1,nu); c=np.stack([np.interp(s*L[-1],L,c[:,i]) for i in range(3)],1); c=N.gaussian_filter1d(c,1.5,axis=0,mode='nearest'); tg=u_(np.gradient(c,axis=0))
    def dekat(p,o,ul=10):
        q=p.reshape(-1,3).copy(); o=np.broadcast_to(np.asarray(o,float),p.shape[:-1]).reshape(-1)
        for _ in range(ul): d=sampel(U,Z.lo,Z.h,q); q=q-SK.n(q)*np.clip(d-o,-.02,.02)[:,None]*.7
        return q.reshape(p.shape)
    c=dekat(c,0*s+.002); n=N.gaussian_filter1d(SK.n(c),3,axis=0,mode='nearest'); sd=u_(np.cross(tg,n)); sd=N.gaussian_filter1d(sd,2,axis=0,mode='nearest'); v=np.linspace(-1,1,nv); w=np.array([lebar(x) for x in s]); w_=np.broadcast_to(w,s.shape); p=c[:,None]+sd[:,None]*(w_[:,None]*v)[...,None]; ph=v[None]*np.pi*lipat+.9*np.sin(s[:,None]*5+fase)+fase; am=dalam_*(1-np.abs(v)**6)[None]*(.62+.38*np.sin(s[:,None]*9+v[None]*2.)); o=off+am*(.5+.5*np.sin(ph*2))**1.3
    p=dekat(p,0*o+off*.5,16); p=N.gaussian_filter(p,(halus,halus,0),mode='nearest'); nn=SK.n(p.reshape(-1,3)).reshape(p.shape); nn=u_(N.gaussian_filter(nn,(2.5,2.5,0),mode='nearest')); d=sampel(U,Z.lo,Z.h,p.reshape(-1,3)).reshape(o.shape); p=p+nn*np.maximum(o-np.minimum(d,0)*1.,o-d)[...,None]; G=N.gaussian_filter(p,(.7,.5,0),mode='nearest')
    e1=np.gradient(G,axis=0); e2=np.gradient(G,axis=1); no=u_(np.cross(e1,e2)); no=no*np.sign((no*nn).sum()); uv=np.stack([np.broadcast_to((v*w_[:,None]*rapat),o.shape)/skala,np.broadcast_to((s*L[-1])[:,None],o.shape)/skala],-1); K2=Kaku()
    for S,sg in((G+no*teb*.5,1),(G-no*teb*.5,-1)):
        m=kisi(S); Nn=(no*sg).reshape(-1,3); f_=m[2]; cr=np.cross(m[0][f_[:,1]]-m[0][f_[:,0]],m[0][f_[:,2]]-m[0][f_[:,0]]); b=(cr*Nn[f_[:,0]]).sum(1)<0; K2.tambah(f'{nm}__{bahan}',(m[0],Nn,np.where(b[:,None],f_[:,::-1],f_),uv.reshape(-1,2)))
    for a_,b_ in((G[:,0],uv[:,0]),(G[:,-1],uv[:,-1]),(G[0],uv[0]),(G[-1],uv[-1])):
        M=sambung(pipa(a_,teb*.55,False,5)); i=cKDTree(a_).query(M[0])[1]; K2.tambah(f'{nm}__{bahan}',(M[0],M[1],M[2],b_[i]))
    lentur(Z,K2); Z.Gs=(G,no); return Z
# ---------------- senjata dan perlengkapan ----------------
def senapan98(T,nm,yb=-1.040,yt=.210,kayu='kayu_popor',baja='besi_gelap',kusam='besi',tali=None):
    """Gewehr 98: tegak, popor di yb, moncong di yt (panjang 1,25 m), sisi atas ke -x, pelatuk ke +x, gagang kunci lurus ke +z (kanan)"""
    yr=yb+.355; xl=-.0165; yp=yt-.118
    T.loft(f'{nm}__{kayu}',[yb+.004,yb+.020,yb+.10,yb+.19,yb+.245,yb+.285,yb+.325,yr+.03,yr+.10,yr+.16,yr+.30,yr+.46,yp],[.040,.039,.031,.019,.0120,.0085,.0050,.0015,.0010,.0015,.0015,.0005,-.0015],[.0590,.0590,.0515,.0375,.0255,.0215,.0230,.0265,.0270,.0235,.0205,.0190,.0150],[.0195,.0205,.0205,.0190,.0165,.0160,.0180,.0225,.0230,.0215,.0200,.0185,.0140],nj=22,pang=2.5)
    T.loft(f'{nm}__{baja}',[yb-.0005,yb+.0005,yb+.0055,yb+.006],[.0400,.0400,.0395,.0395],[.0585,.0605,.0605,.0590],[.0190,.0210,.0210,.0200],nj=22,pang=2.5)
    T.loft(f'{nm}__{kayu}',[yr+.245,yr+.250,yr+.50,yp-.002],[xl-.0035]*4,[.0125,.0145,.0135,.0118],[.0130,.0150,.0140,.0120],nj=16)      # pelindung tangan di atas laras
    T.loft(f'{nm}__{baja}',[yr-.065,yr-.060,yr-.02,yr+.055,yr+.125,yr+.165,yr+.168],[xl-.002,xl-.002,xl-.003,xl-.003,xl-.003,xl-.002,xl-.002],[.0090,.0125,.0150,.0158,.0160,.0160,.0140],[.0100,.0140,.0165,.0172,.0172,.0168,.0145],nj=18,pang=2.2)
    T.loft(f'{nm}__{baja}',[yr+.160,yr+.20,yr+.34,yt-.10,yt-.006,yt,yt-.0008,yt-.03],xl,[.0150,.0142,.0118,.0090,.0083,.0076,.0046,.0042],[.0150,.0142,.0118,.0090,.0083,.0076,.0046,.0042],nj=18)
    T.pipa(f'{nm}__{kusam}',np.array([[xl-.003,yr-.105,0],[xl-.003,yr-.060,0]]),np.array([.0082,.0100]),ns=12); T.pipa(f'{nm}__{kusam}',np.array([[xl-.0195,yr-.100,0],[xl-.0200,yr-.080,0]]),.0050,ns=8)      # bagian belakang kunci dan sayap pengaman
    T.pipa(f'{nm}__{kusam}',np.array([[xl-.003,yr-.030,.010],[xl-.002,yr-.030,.034],[xl,yr-.030,.060]]),np.array([.0052,.0046,.0044]),ns=9); T.bola(f'{nm}__{kusam}',[xl+.001,yr-.030,.066],.0092,(1,1,1),2)
    T.lembar(f'{nm}__{baja}',lambda u,v:(lambda u,v:np.stack([xl-.0200-.0150*np.sin(np.clip(v,0,1)*np.pi)**.8*(np.maximum(v,0)**.6),yr+.185+.105*v,u*.0085],-1))(*bc_(u,v)),np.linspace(-1,1,5),np.linspace(0,1,17),0.,.0026,lambda Q:0*Q-[1.,0,0]); T.loft(f'{nm}__{baja}',[yr+.180,yr+.182,yr+.292,yr+.294],xl-.0150,[.0040,.0060,.0060,.0040],[.0085,.0105,.0105,.0085],nj=12,pang=4.)      # pembidik lengkung
    for y,h,wx,wz in((yr+.430,.0085,.0265,.0205),(yp-.020,.0160,.0225,.0165)): T.loft(f'{nm}__{baja}',[y-h,y-h+.0008,y+h-.0008,y+h],-.0078,np.array([.95,1,1,.95])*wx,np.array([.95,1,1,.95])*wz,nj=20,pang=2.4)
    T.loft(f'{nm}__{baja}',[yp-.006,yp-.004,yp+.006,yp+.008],-.0070,[.018,.0205,.0195,.016],[.0125,.0145,.0140,.0115],nj=16); T.loft(f'{nm}__{baja}',[yp+.004,yp+.008,yp+.046,yp+.050],.0050,[.0030,.0058,.0058,.0030],[.0030,.0046,.0046,.0030],nj=10,pang=4.)      # ujung popor dan dudukan bayonet
    T.pipa(f'{nm}__{kusam}',np.array([[.0052,yp+.04,0],[-.0020,yt-.055,0]]),.0026,ns=7); T.loft(f'{nm}__{baja}',[yt-.030,yt-.028,yt-.014,yt-.012],xl-.0105,[.0030,.0062,.0062,.0030],[.0040,.0052,.0052,.0040],nj=8,pang=4.)
    T.pipa(f'{nm}__{baja}',np.array([[.0235,yr-.030,0],[.043,yr-.022,0],[.051,yr+.004,0],[.047,yr+.030,0],[.0275,yr+.040,0]]),.0032,ns=8); T.pipa(f'{nm}__{kusam}',np.array([[.021,yr+.004,0],[.032,yr-.002,0],[.040,yr+.006,0]]),.0025,ns=7); T.loft(f'{nm}__{baja}',[yr+.034,yr+.036,yr+.118,yr+.120],.0262,[.0025,.0040,.0040,.0025],[.0110,.0130,.0130,.0110],nj=12,pang=5.)      # pelindung pelatuk dan lantai magasin
    bubut(T,f'{nm}__{kusam}',[0,.0010,.0016],[.0098,.0092,.0004],20,R=np.array([[1.,0,0],[0,0,-1.],[0,1.,0]]),T=np.array([.030,yb+.120,.0197]))
    if tali: e=np.linspace(0,1,17); T.isi(f'{nm}__{tali}',[Sj.pita(np.stack([np.interp(e,[0,.04,.96,1],[.058,.064,.0305,.0215]) ,yb+.115+(yr+.430-yb-.115)*e,0*e],1)+np.array([1.,0,0])*(.012*np.sin(np.pi*e))[:,None],np.repeat([[0,0,1.]],17,0),.0024,.0110)]); T.pipa(f'{nm}__{baja}',np.array([[.018,yr+.424,-.010],[.0240,yr+.430,-.013],[.0240,yr+.430,.013],[.018,yr+.424,.010]]),.0020,ns=6); T.loft(f'{nm}__{baja}',[yb+.100,yb+.102,yb+.130,yb+.132],.0560,[.004,.0065,.0065,.004],[.010,.0125,.0125,.010],nj=10)
def granat_batang(T,nm,kayu='kayu_granat',cat='cat_granat',besi='besi',L=.365,kait=1):      # Stielhandgranate pola 1917: gagang kayu di y=0..; kepala kaleng di atas (+y)
    y0=-.105; T.loft(f'{nm}__{kayu}',[y0,y0+.010,y0+.05,y0+.15,y0+.225,y0+.245],0.,[.0155,.0165,.0150,.0125,.0125,.0150],[.0155,.0165,.0150,.0125,.0125,.0150],nj=16); bubut(T,f'{nm}__{besi}',[y0-.012,y0-.011,y0-.002,y0+.004],[.0004,.0158,.0168,.0168],18)
    bubut(T,f'{nm}__{cat}',[y0+.232,y0+.236,y0+.252,y0+.258,y0+.262,y0+.268,y0+.350,y0+.353,y0+.356],[.0150,.0205,.0215,.0330,.0345,.0328,.0328,.0300,.0004],28)
    if kait: T.isi(f'{nm}__{besi}',[Sj.pita(np.array([[0,y0+.345,kait*.0340],[0,y0+.335,kait*.0385],[0,y0+.258,kait*.0410],[0,y0+.222,kait*.0420],[0,y0+.216,kait*.0455]]),np.repeat([[1.,0,0]],5,0),.0018,.0070)])
def kaleng_masker(T,nm,cat='cat_kaleng',besi='besi',H=.150,R=.056):      # Bereitschaftsbuechse: kaleng bulat bertutup engsel; y ke atas, titik nol di tengah
    bubut(T,f'{nm}__{cat}',[-H/2,-H/2+.0004,-H/2+.004,-H/2+.008,-.02,-.016,-.012,.030,.034,.038,H/2-.030,H/2-.028,H/2-.024,H/2-.004,H/2,H/2+.004],[.0004,R*.93,R*.99,R,R,R+.0016,R,R,R+.0016,R,R,R+.0026,R+.0030,R+.0028,R*.95,.0004],40,sisi=2.)
    T.pipa(f'{nm}__{besi}',np.array([[-.012,H/2-.034,-R-.003],[-.012,H/2-.018,-R-.004]]),.0030,ns=7); T.pipa(f'{nm}__{besi}',np.array([[.012,H/2-.034,-R-.003],[.012,H/2-.018,-R-.004]]),.0030,ns=7); T.isi(f'{nm}__{besi}',[Sj.pita(np.array([[0,H/2-.006,R+.0035],[0,H/2-.024,R+.0060],[0,H/2-.046,R+.0030]]),np.repeat([[1.,0,0]],3,0),.0016,.0080)])
def pemotong_kawat(T,nm,besi='besi_gelap',kayu='kayu_gagang',L=.62,sudut=26.):
    """gunting kawat bergagang panjang. gagang pertama di sumbu y (genggam di y=0), poros di y=yp; gagang kedua miring `sudut` ke arah +x. Hasil: (titik, arah) genggaman kedua di ruang benda"""
    yp=.400; c=np.array([.018,yp,0]); a=W(sudut)
    g1=np.array([(.036,.560),(.030,.520),(.030,.480),(.022,.452),(.004,.424),(-.004,.385),(-.0085,.345),(-.0085,.075),(.0085,.075),(.0085,.330),(.016,.365),(.034,.382),(.044,.405),(.050,.438),(.053,.465),(.055,.505),(.050,.540)])
    m=g1; m2=np.stack([2*c[0]-g1[:,0],g1[:,1]],1)
    q=(m2-c[:2]); m2=np.stack([q[:,0]*np.cos(a)-q[:,1]*np.sin(a),q[:,0]*np.sin(a)+q[:,1]*np.cos(a)],1)+c[:2]
    ekstrusi(T,f'{nm}__{besi}',m,-.0075,-.0003); ekstrusi(T,f'{nm}__{besi}',m2,.0003,.0075); bubut(T,f'{nm}__{besi}',[-.0100,-.0095,.0095,.0100],[.0004,.0125,.0125,.0004],18,R=np.array([[1.,0,0],[0,0,-1.],[0,1.,0]]),T=c); [T.bola(f'{nm}__{besi}',c+[0,0,z],.0060,(1,1,.5),1) for z in(-.0105,.0105)]
    f=lambda q:np.stack([(q[:,0]-c[0])*np.cos(a)-(q[:,1]-c[1])*np.sin(a)+c[0],(q[:,0]-c[0])*np.sin(a)+(q[:,1]-c[1])*np.cos(a)+c[1],q[:,2]],1)
    y=np.array([-.075,-.072,-.060,.02,.075,.088,.092]); r=np.array([.0100,.0140,.0155,.0140,.0150,.0140,.0110]); K1=Kaku(); K1.loft(f'{nm}__{kayu}',y,0.,r,r*.86,nj=16); K1.loft(f'{nm}__{besi}',[.086,.088,.106,.108],0.,[.0120,.0145,.0140,.0115],[.0105,.0125,.0120,.0100],nj=16)
    for n,M in K1.hasil().items(): T.tambah(n,M); V=f(M[0]*[1,1,1]+[2*c[0],0,0]); Nn=f(M[1]+c)-c; T.tambah(n,(V,Nn,M[2]))
    return f(np.array([[2*c[0],0.,0.]]))[0],u_(f(np.array([[2*c[0],1.,0.]]))[0]-f(np.array([[2*c[0],0.,0.]]))[0])
def hulu_keranjang(T,nm,besi='besi',lapis='kain_merah',gagang='kulit_pari',kawat='kawat',GP=.062,YB=.030,R=.046):
    """hulu pedang keranjang Skotlandia: dua perisai berlubang hati, jeruji S, palang, bonggol kerucut, dan lapisan kain merah. Gagang di y=0; sisi mata ke +x"""
    T.loft(f'{nm}__{gagang}',[-GP,-GP+.01,-.01,YB-.012,YB-.004],0.,[.0125,.0150,.0160,.0140,.0125],[.0105,.0125,.0135,.0120,.0110],nj=16); e=np.linspace(0,1,120); T.pipa(f'{nm}__{kawat}',np.stack([np.interp(e,[0,.1,.45,.9,1],[.0135,.0155,.0165,.0145,.0135])*np.cos(e*2*np.pi*9),-GP+.004+(GP+YB-.014)*e,np.interp(e,[0,.1,.45,.9,1],[.0112,.0130,.0140,.0124,.0115])*np.sin(e*2*np.pi*9)],1),.0009,ns=4)
    # bola keranjang: S(a,v) a = sudut dari +x, v = 0 di pangkal bilah sampai 1 di bonggol
    yb,yt=YB,-GP-.012; rv=lambda v:np.interp(v,[0,.06,.25,.55,.80,1],[.030,.039,R,R*1.02,.036,.012])
    def S(a,v,o=0.): a,v,o=bc_(a,v,o); q=_hk(v)+o; return np.stack([q*np.cos(a)*1.12+.004*np.sin(np.pi*v),yb+(yt-yb)*v,q*np.sin(a)*1.0],-1)
    vv=np.linspace(0,1,60); _q=N.gaussian_filter1d(rv(vv),2.5,mode='nearest'); _hk=lambda v:np.interp(v,vv,_q); lu=lambda Q:Q*[1,0,1]
    def jalur(pts,r=.0027,n=8): p=halus_garis(np.array(pts,float),n); T.pipa(f'{nm}__{besi}',S(W(p[:,0]),p[:,1]),r,ns=6)
    T.lembar(f'{nm}__{besi}',lambda u,v:(lambda u,v:np.stack([.034*u*np.sqrt(np.clip(1-v**2*.75,0,1)),0*u+yb+.0006*u**2,.026*v],-1))(*bc_(u,v)),np.linspace(-1,1,15),np.linspace(-1,1,9),0.,.0030,lambda Q:0*Q+[0,1.,0])
    for sg in(1,-1): T.pipa(f'{nm}__{besi}',np.array([[sg*.030,yb+.001,0],[sg*.044,yb+.003,0],[sg*.050,yb-.003,0],[sg*.049,yb-.010,0]]),np.array([.0034,.0032,.0030,.0036]),ns=7)
    T.pipa(f'{nm}__{besi}',S(np.linspace(0,2*np.pi,49)[:-1],0*np.linspace(0,1,48)+.93),.0030,True,ns=7); T.pipa(f'{nm}__{besi}',S(np.linspace(0,2*np.pi,49)[:-1],0*np.linspace(0,1,48)+.05),.0030,True,ns=7)
    def perisai_(a0,w=30.,v0=.30,v1=.76,lubang=True):      # lempeng berbentuk perisai dengan lubang hati dan tiga bulatan
        hl=[]; a_=np.linspace(0,2*np.pi,25)[:-1]; hati=lambda c,s:np.stack([c[0]+s*16*np.sin(a_)**3/17,c[1]-s*(13*np.cos(a_)-5*np.cos(2*a_)-2*np.cos(3*a_)-np.cos(4*a_))/17*1.0],1)
        gx,gy=np.meshgrid(np.linspace(-1,1,43),np.linspace(0,1,43),indexing='ij'); lb=np.interp(gy,[0,.12,.5,.85,1],[.72,1.,.94,.60,.12]); X=gx*lb; isi_=np.ones(gx.shape,bool)
        d1=np.hypot(X/.30,(gy-.40)/.17); hh=((X/.30)**2+((.50-gy)/.20*1.0)**2-1)**3-(X/.30)**2*((.50-gy)/.20)**3<0; bl=sum((np.hypot((X-x)*1.,(gy-y)*1.3)<.115).astype(int) for x,y in((-.52,.20),(.52,.20),(0,.14),(0,.83),(-.42,.62),(.42,.62)))>0; isi_=~(hh|bl); P0=S(W(a0+w*X),v0+(v1-v0)*gy,.0006); k=np.arange(43*43).reshape(43,43); q=isi_[:-1,:-1]&isi_[1:,:-1]&isi_[:-1,1:]&isi_[1:,1:]; A,B_,C,D=k[:-1,:-1][q],k[1:,:-1][q],k[1:,1:][q],k[:-1,1:][q]; F_=np.concatenate([np.stack([A,B_,C],1),np.stack([A,C,D],1)]); P1=S(W(a0+w*X),v0+(v1-v0)*gy,.0026); n1=u_(lu(P1))
        for P_,sg in((P1,1),(P0,-1)): V=P_.reshape(-1,3); Nn=(n1*sg).reshape(-1,3); c=np.cross(V[F_[:,1]]-V[F_[:,0]],V[F_[:,2]]-V[F_[:,0]]); b=(c*Nn[F_[:,0]]).sum(1)<0; u,iv=np.unique(F_,return_inverse=True); f2=iv.reshape(-1,3); f2=np.where(b[:,None],f2[:,::-1],f2); T.tambah(f'{nm}__{besi}',(V[u],Nn[u],f2))
        t=np.linspace(0,1,30); p=np.concatenate([np.stack([np.interp(t,[0,.12,.5,.85,1],[.72,1.,.94,.60,.12]),t],1),np.stack([-np.interp(t[::-1],[0,.12,.5,.85,1],[.72,1.,.94,.60,.12]),t[::-1]],1)]); T.pipa(f'{nm}__{besi}',S(W(a0+w*p[:,0]),v0+(v1-v0)*p[:,1],.0016),.0020,True,ns=6); a_=np.linspace(0,2*np.pi,15)[:-1]; x,y=.30*16*np.sin(a_)**3/16,.50-.20*(13*np.cos(a_)-5*np.cos(2*a_)-2*np.cos(3*a_)-np.cos(4*a_))/16*1.08+.02; T.pipa(f'{nm}__{besi}',S(W(a0+w*x*1.12),v0+(v1-v0)*y,.0022),.0013,True,ns=4); [T.pipa(f'{nm}__{besi}',S(W(a0+w*(x_+.125*np.cos(a_))),v0+(v1-v0)*(y_+.096*np.sin(a_)),.0022),.0011,True,ns=4) for x_,y_ in((-.52,.20),(.52,.20),(0,.14),(0,.83),(-.42,.62),(.42,.62))]
    for a0 in(90.,-90.):
        perisai_(a0); jalur([(a0,.05),(a0,.30)]); jalur([(a0,.76),(a0,.93)])
        for d in(-1,1): jalur([(a0+d*24,.05),(a0+d*40,.18),(a0+d*27,.36)]); jalur([(a0+d*20,.66),(a0+d*40,.80),(a0+d*24,.93)])
    perisai_(0.,w=22.,v0=.26,v1=.80); jalur([(0,.05),(0,.28)]); jalur([(0,.79),(0,.93)])
    for d in(-1,1): jalur([(d*19,.42),(d*42,.52),(d*64,.42)]); jalur([(d*16,.05),(d*36,.17),(d*22,.34)]); jalur([(d*62,.93),(d*110,.60),(d*128,.30),(d*140,.05)]) if False else jalur([(d*118,.34),(d*138,.55),(d*146,.93)]); jalur([(d*116,.50),(d*140,.30),(d*150,.05)])
    Kl=lambda a,v:S(W(90)+a,v,-.0036); a=np.linspace(W(-140),W(140),49)
    T.lembar(f'{nm}__{lapis}',lambda u,v:S(u,v,-.0034),a,np.linspace(.06,.92,15),0.,.0012,lu)
    bubut(T,f'{nm}__{besi}',[yt+.015,yt+.0145,yt+.004,yt-.002,yt-.006,yt-.020,yt-.030,yt-.034,yt-.038],[.0004,.0110,.0120,.0200,.0205,.0140,.0060,.0062,.0004],24)
# ---------------- helm dan pelat baja Perang Dunia I ----------------
def tali_pundak(Z,nm,bahan,x0=.070,x1=.172,w=.021,o=.0036,teb=.0026,sisip=None,kancing=None):      # lidah bahu seragam dengan kelim berwarna
    U=np.minimum(np.minimum(Z.B,Z.L),.2); SK=Kulit(U,Z.lo,Z.h); K2=Kaku()
    def S(u,v,o_=0.):
        u,v,o_=bc_(u,v,o_); wd=w*np.interp(u,[0,.06,.12,1],[.45,.80,.9,1.]); p=np.stack([x0+(x1-x0)*u,-.150-.045*np.maximum(u,0)**1.5,-.030+v*wd],-1); q=p.reshape(-1,3)
        for _ in range(14): d=sampel(U,Z.lo,Z.h,q); g=u_(SK.n(q)*[1,1,.35]+[0,.55,0]); q=q-g*np.clip(d,-.02,.03)[:,None]*.8
        return q.reshape(p.shape)+SK.n(q).reshape(p.shape)*o_[...,None]
    K2.lembar(f'{nm}__{bahan}',lambda a,b:S(a,b,o),np.linspace(0,1,17),np.linspace(-1,1,7),0.,teb,lambda Q:0*Q+[.25,1.,0]); e=np.linspace(0,1,21); K2.pipa(f'{nm}__{sisip or bahan}',unik(np.concatenate([S(e[::-1],0*e-1,o+.0022),S(0*e,2*e-1,o+.0022),S(e,0*e+1,o+.0022)])),.0015,ns=5)
    if kancing: bulat_kancing(K2,f'{nm}__{kancing}',S(np.array([.13]),np.array([0.]),o+teb)[0],[0,1.,.15],.0078)
    for n_,m in list(K2.hasil().items()): K2.tambah(n_,cermin([m])[0])
    lentur(Z,K2); return Z
def gantung_di(Z,Kb,t,y,jarak,putar_=0.,F=None,condong=0.):      # benda Kb (titik nol di tengahnya, +z ke luar) ditempel di luar badan pada sudut t (derajat)
    U=np.minimum(getattr(Z,'BT',Z.B),.2); d=np.array([np.sin(W(t)),0,np.cos(W(t))]); ys=np.linspace(y-.05,y+.05,5); r=radius(U,Z.lo,Z.h,np.stack([0*ys,ys,0*ys+Z.CZ],1),np.broadcast_to(d,(5,3)),.42).max(); ax=np.cross([0,1.,0],d); R=np.stack([ax,[0,1.,0],d],1)@sumbu([0,0,1],putar_)@sumbu([1,0,0],condong); p=np.array([0,y,Z.CZ])+d*(r+jarak)
    for n,m in Kb.hasil().items(): Z.K.tambah(n,(np.asarray(m[0])@R.T+p,np.asarray(m[1])@R.T)+tuple(m[2:]))
    return lambda q:np.asarray(q,float)@R.T+p
def gantung_kait(Z,Kb,t,yb,ya,yk,jb=.040,ja=.021,lk=.0):      # benda berkait di ikat pinggang: yb = tinggi sabuk, ya = tinggi ujung bawah, yk = letak kait di ruang benda; benda miring mengikuti jas yang melebar
    U=np.minimum(getattr(Z,'BT',Z.B),.2); d=np.array([np.sin(W(t)),0,np.cos(W(t))]); r=lambda y:float(radius(U,Z.lo,Z.h,np.array([[0,y,Z.CZ]]),d[None],.42)[0]); c0=np.array([0,yb,Z.CZ])+d*(r(yb)+jb); c1=np.array([0,ya,Z.CZ])+d*(max(r(y)+ja for y in np.linspace(ya,ya+.10,5))); up=u_(c0-c1); ax=u_(np.cross(up,d)); R=np.stack([ax,up,np.cross(ax,up)],1); p=c0-up*yk
    for n,m in Kb.hasil().items(): Z.K.tambah(n,(np.asarray(m[0])@R.T+p,np.asarray(m[1])@R.T)+tuple(m[2:]))
    return lambda q:np.asarray(q,float)@R.T+p
def kait_bahu(Z,nm,bahan,xa=.078,xb=.150,ph=(18,164),off=.010,teb=.0034,pusat=(-.300,-.030),nu=13,nv=45,gulung=.0026,lebar=None,paku_=None):
    """pelat bahu melengkung dari dada melewati bahu ke belikat. ph = sudut awal dan akhir (derajat) dari depan lewat atas; hasil S(u -1..1, v 0..1, o)"""
    U=np.minimum(np.minimum(Z.B,Z.L),.2); u=np.linspace(-1,1,nu); v=np.linspace(0,1,nv); A,V=np.meshgrid(u,v,indexing='ij'); lb=lebar or (lambda v:1.+0*v); x=(xa+xb)/2+(xb-xa)/2*A*lb(V); p=W(ph[0]+(ph[1]-ph[0])*V); d=np.stack([0*p,np.sin(p),np.cos(p)],-1); c=np.stack([x,0*x+pusat[0],0*x+pusat[1]],-1); R=radius(U,Z.lo,Z.h,c.reshape(-1,3),d.reshape(-1,3),.30).reshape(x.shape); R=np.maximum(N.gaussian_filter(R,(3.,3.),mode='nearest'),N.gaussian_filter(R.max(0,keepdims=True)*.35+R*.65,(1.5,2.),mode='nearest'))+off; g=c+d*R[...,None]; f=_RG((u,v),g)
    def S(a,b,o=0.): a,b,o=bc_(a,b,o); q=f(np.stack([np.clip(a,-1,1),np.clip(b,0,1)],-1).reshape(-1,2)).reshape(a.shape+(3,)); n=u_(q-np.stack([q[...,0]*.75,0*a+pusat[0],0*a+pusat[1]],-1)); return q+n*o[...,None]
    lu=lambda Q:np.asarray(Q)*[.25,1,1]-np.array([0,pusat[0],pusat[1]])
    K2=Kaku(); pelat_tepi(K2,nm,lambda a,b:S(a,(np.asarray(b)+1)/2),0.,lu,bahan,nu=nu,nv=nv,sudut=(.16,.030),teb=teb,gulung=gulung)
    if paku_: q=S(np.array([-.55,0,.55]),np.array([.055]*3),teb); paku(K2,f'{nm}__{paku_[0]}',q,lu(q),paku_[1],paku_[1]*.5)
    for n,m in K2.hasil().items(): Z.K.tambah(n,m); Z.K.tambah(n,cermin([m])[0])
    return S
def depan_gantung(Z,y0,y1,ruang=.006,ys=(-.60,-.80),amax=1.2):      # bidang yang jatuh tegak dari bagian perut paling maju; z(t) untuk celemek dan pelat perut
    T=TabungBadan(np.minimum(Z.B,.2),Z.lo,Z.h,Z.CZ,y0,y1,ruang,None,None,halus=(5.,5.)); a=np.linspace(-amax,amax,65); r=N.gaussian_filter1d(T.r(a[:,None],np.linspace(ys[0],ys[1],21)[None]).max(1),3,mode='nearest'); x_=r*np.sin(a); z_=Z.CZ+r*np.cos(a); k=np.argsort(x_); f=lambda x:np.interp(x,x_[k],z_[k]); return f,T
def pelat_daun(Z,nm,bahan,x0=.070,x1=.226,lebar=(40,52,50,36,10),off=.010,teb=.0026,pusat=(-.300,-.030),geser_=90.,gulung=.0022,paku_=None,nu=25,nv=23):
    """pelat bahu Farina: lembar lebar berbentuk daun dari pangkal leher ke luar bahu. S(a -1 depan..1 belakang, b 0..1 ke luar)"""
    U=np.minimum(np.minimum(Z.B,Z.L),.2); a=np.linspace(-1,1,nu); b=np.linspace(0,1,nv); A,B_=np.meshgrid(a,b,indexing='ij'); hp=W(N.gaussian_filter1d(np.interp(b,np.linspace(0,1,len(lebar)),lebar),1.2,mode='nearest'))[None]; p=W(geser_)+A*hp; x=x0+(x1-x0)*B_; d=np.stack([0*p,np.sin(p),np.cos(p)],-1); c=np.stack([x,0*x+pusat[0],0*x+pusat[1]],-1); R=radius(U,Z.lo,Z.h,c.reshape(-1,3),d.reshape(-1,3),.30).reshape(x.shape); R=np.maximum(N.gaussian_filter(R,(3.,2.5),mode='nearest'),R-.004)+off; f=_RG((a,b),c+d*R[...,None])
    S=lambda u,v:(lambda u,v:f(np.stack([np.clip(u,-1,1),np.clip(v,0,1)],-1).reshape(-1,2)).reshape(u.shape+(3,)))(*bc_(u,v)); lu=lambda Q:(Q-[.10,pusat[0],pusat[1]])*[.5,1,1]; K2=Kaku(); G=pelat_tepi(K2,nm,lambda u,v:S(u,(np.asarray(v)+1)/2),0.,lu,bahan,nu=nu,nv=nv,sudut=(.06,.04),teb=teb,gulung=gulung,paku_=paku_)
    for n,m in K2.hasil().items(): Z.K.tambah(n,m); Z.K.tambah(n,cermin([m])[0])
    return S,lu
def pistol_skotlandia(K,nm,baja='besi',hias='perak',L=.40):      # pistol serba baja dari Doune: laras ke +y, popor bertanduk domba di bawah, pelatuk bulat tanpa pelindung di +x
    K.loft(f'{nm}__{baja}',[-.118,-.112,-.085,-.050,-.018,.010,.045,.11,.19,L-.135],[.040,.039,.031,.018,.0075,.002,0,0,0,0],[.0100,.0125,.0112,.0122,.0150,.0168,.0160,.0140,.0125,.0105],[.0085,.0105,.0098,.0110,.0125,.0135,.0130,.0118,.0108,.0092],nj=18,pang=2.5); K.pipa(f'{nm}__{baja}',np.array([[-.0120,y_,0] for y_ in(.004,.016,.03,.045,.06,.075,.10,.13,.16,.19,.22,.25,L-.130,L-.119)]),np.interp([.004,.016,.03,.045,.06,.075,.10,.13,.16,.19,.22,.25,L-.130,L-.119],[.004,.03,.10,L-.130,L-.119],[.0112,.0110,.0092,.0080,.0094]),ns=16)
    a=np.linspace(0,2.5*np.pi,34); r=np.interp(a,[0,2.5*np.pi],[.0205,.0045])
    for sg in(1,-1): K.pipa(f'{nm}__{baja}',np.stack([.041+sg*(.006+.0195-r*np.cos(a)),-.116-r*np.sin(a)*.9+.002,0*a],1),np.interp(a,[0,2.5*np.pi],[.0070,.0030]),ns=8)
    K.bola(f'{nm}__{hias}',[.041,-.126,0],.0052,(1,1,1),1); K.pipa(f'{nm}__{baja}',np.array([[.018,-.012,0],[.026,-.016,0]]),.0018,ns=6); K.bola(f'{nm}__{hias}',[.029,-.0175,0],.0050,(1,1,1),1)
    ekstrusi(K,f'{nm}__{baja}',[(-.010,-.032),(.006,-.036),(.009,-.005),(.008,.035),(-.002,.052),(-.012,.046)],.0120,.0150); K.pipa(f'{nm}__{baja}',np.array([[-.002,-.012,.0165],[-.016,-.020,.0175],[-.028,-.012,.0175],[-.026,.002,.0170]]),np.array([.0040,.0044,.0040,.0046]),ns=8); ekstrusi(K,f'{nm}__{baja}',[(-.014,.014),(-.006,.014),(-.007,.030),(-.016,.032),(-.032,.026),(-.033,.018)],.0128,.0195); K.bola(f'{nm}__{baja}',[-.0095,.0215,.0195],.0042,(1,1,.7),1); [K.bola(f'{nm}__{baja}',[x_,y_,.0150],.0023,(1,1,.6),1) for x_,y_ in((-.001,-.027),(.003,.004),(-.003,.042))]; K.bola(f'{nm}__{baja}',[-.026,.0045,.0170],.0044,(.7,1.3,.7),1)
    for y in(.075,.16,L-.15): K.pipa(f'{nm}__{hias}',np.array([[-.004,y-.003,0],[-.004,y+.003,0]]),np.interp(y,[.075,.25],[.0178,.0152]),ns=16)
    K.isi(f'{nm}__{baja}',[Sj.pita(np.array([[-.004,.036,-.0095],[-.004,.032,-.0190],[-.004,-.020,-.0205],[-.004,-.060,-.0200]]),np.repeat([[1.,0,0]],4,0),.0018,.0055)])      # kait sabuk
def gambar_targe(f,px=512,dasar='#4a2c1b'):      # kulit bertakuk: pita anyaman di antara lingkaran, dan jari-jari bintang
    im=kanvas(px,px,dasar); g='#2c180e'; t='#5e3a25'; c=lambda r,a:(.5+r*np.cos(a),.5+r*np.sin(a)); a=np.linspace(0,2*np.pi,361)
    for r,w in((.475,5),(.405,5),(.392,2),(.265,5),(.252,2),(.13,5),(.118,2)): garis(im,[c(r,x) for x in a],g,w)
    for r0,am,n in((.440,.024,20),(.328,.042,12),(.19,.040,8)):
        for s in(0,np.pi): garis(im,[c(r0+am*np.sin(n*x+s),x) for x in a],g,5); garis(im,[c(r0+am*np.sin(n*x+s),x) for x in a],t,2)
    for k in range(8): x=k*np.pi/4+np.pi/8; garis(im,[c(.13,x),c(.265,x)],g,3)
    simpan_cat(im,f,aus=.35)
def haluskan_ketiak(Z,nm,y=(-.46,-.30),x=.11,putaran=30):      # lipatan sempit di ketiak kadang menyisakan segitiga runcing yang terbalik: ratakan hanya di sekitar segitiga itu
    import scipy.sparse as sp_
    m=Z.J[nm]; V=np.asarray(m[0],float).copy(); F=np.asarray(m[2]); _,w=np.unique(np.round(V,6),axis=0,return_inverse=True); w=w.ravel(); n=w.max()+1; P=np.zeros((n,3)); P[w]=V; f=w[F]; d=lambda P:(lambda c:c/np.maximum(np.linalg.norm(c,axis=1,keepdims=True),1e-12))(np.cross(P[f[:,1]]-P[f[:,0]],P[f[:,2]]-P[f[:,0]]))
    i=np.r_[f[:,0],f[:,1],f[:,2]]; j=np.r_[f[:,1],f[:,2],f[:,0]]; A=sp_.coo_matrix((np.ones(2*len(i)),(np.r_[i,j],np.r_[j,i])),shape=(n,n)).tocsr(); A.data[:]=1; A=sp_.diags(1/np.maximum(np.asarray(A.sum(1)).ravel(),1))@A
    wil=(np.abs(P[:,0])>x)&(P[:,1]>y[0])&(P[:,1]<y[1]); jumlah=[]
    for _ in range(4):
        N0=np.zeros((n,3)); g=d(P); [np.add.at(N0,f[:,k],g) for k in range(3)]; N1=A@N0; N1/=np.maximum(np.linalg.norm(N1,axis=1,keepdims=True),1e-9); buruk=((g*N1[f].mean(1)).sum(1)<.15)&wil[f].all(1); jumlah.append(int(buruk.sum()))
        if not buruk.any(): break
        b=np.zeros(n); b[f[buruk].ravel()]=1
        for _ in range(3): b=np.maximum(b,(A@b>0)*1.)
        b=b*wil
        for _ in range(putaran): P=P+(A@P-P)*(.6*b)[:,None]
    N0=np.zeros((n,3)); c=np.cross(P[f[:,1]]-P[f[:,0]],P[f[:,2]]-P[f[:,0]]); [np.add.at(N0,f[:,k],c) for k in range(3)]; N0/=np.maximum(np.linalg.norm(N0,axis=1,keepdims=True),1e-12); u=np.linalg.norm(P[w]-V,axis=1)>1e-5; Nn=np.asarray(m[1],float).copy(); Nn[u]=N0[w][u]; Z.J[nm]=(P[w],Nn,m[2])+tuple(m[3:]); print('  ketiak',nm,'segitiga terbalik',jumlah,'titik digeser',int(u.sum())); return Z
def datar_depan(Z,nm,z_=((-.70,.0),(-.745,.084),(-.78,.0775),(-.82,.069),(-.86,.056),(-.90,.036),(-.935,.006)),lebar=.088,zl=.074):      # kain celana membentang di antara kedua paha, tidak masuk ke lekuk di bawah perut (lekuk itu tampak seperti noda gelap)
    m=Z.J[nm]; V=np.asarray(m[0],float).copy(); F=np.asarray(m[2]); xs=np.linspace(-.13,.13,53); ys=np.linspace(-.98,-.66,65); D=np.full((53,65),np.nan); i=np.round((V[:,0]-xs[0])/(xs[1]-xs[0])).astype(int); j=np.round((V[:,1]-ys[0])/(ys[1]-ys[0])).astype(int); k=(i>=0)&(i<53)&(j>=0)&(j<65)&(V[:,2]>-.03)
    for a,b,z in zip(i[k],j[k],V[k,2]): D[a,b]=z if np.isnan(D[a,b]) else max(D[a,b],z)
    isi=N.distance_transform_edt(np.isnan(D),return_distances=False,return_indices=True); D=N.gaussian_filter(D[tuple(isi)],(1.2,1.2)); y0,c=np.array(z_[::-1]).T; X,Y=np.meshgrid(xs,ys,indexing='ij'); q=np.clip(np.abs(X)/lebar,0,1)**2; C=np.interp(Y,y0,c); T_=C*(1-q)+np.maximum(C,zl)*q-.0015; T_=np.where(Y>-.735,-1.,T_); T_=np.where(np.abs(X)>lebar,-1.,T_); d=N.gaussian_filter(np.clip(T_-D,0,.05),(2.2,2.2)); d*=ss((Y+.96)/.05)*ss((-.728-Y)/.02)
    f=_RG((xs,ys),d,bounds_error=False,fill_value=0.); f2=_RG((xs,ys),D,bounds_error=False,fill_value=-9.); g=f(V[:,:2]); w=ss((V[:,2]-f2(V[:,:2])+.034)/.016)*(V[:,2]>-.03); V[:,2]+=g*w; _,ix=np.unique(np.round(np.asarray(m[0]),6),axis=0,return_inverse=True); ix=ix.ravel(); n=np.zeros((ix.max()+1,3)); c_=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); [np.add.at(n,ix[F[:,k]],c_) for k in range(3)]; n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-12); u=(g*w)>1e-5; Nn=np.asarray(m[1],float).copy(); s_=np.sign((n[ix][~u]*Nn[~u]).sum(1).mean()); Nn[u]=n[ix][u]*s_; Z.J[nm]=(V,Nn,m[2])+tuple(m[3:]); print('  celana depan diratakan, geser terbesar mm',round(float((g*w).max())*1000,1)); return Z
def kelim_bawah(Z,nm,tujuan,yh,r=.0021,naik=.0016,n=200):      # kelim bulat yang utuh di tepi bawah jaket, dipasang di luar kainnya
    V=np.asarray(Z.J[nm][0],float).copy(); a=np.arctan2(V[:,0],V[:,2]-Z.CZ); R=np.hypot(V[:,0],V[:,2]-Z.CZ); tc=np.linspace(-np.pi,np.pi,2400); yc=yh(tc)+naik*.5
    for i in np.where((V[:,1]<yh(a)+naik*.5)&(V[:,1]>yc.min()-.02)&(R<.26))[0]:      # tepi kain yang bergerigi dirapatkan ke garis kelim
        j=np.argmin(((tc-a[i])*R[i])**2+(yc-V[i,1])**2); V[i]=[R[i]*np.sin(tc[j]),yc[j],Z.CZ+R[i]*np.cos(tc[j])]
    Z.J[nm]=(V,)+tuple(Z.J[nm][1:]); a=np.arctan2(V[:,0],V[:,2]-Z.CZ); R=np.hypot(V[:,0],V[:,2]-Z.CZ); t=np.linspace(-np.pi,np.pi,n,endpoint=False); y=yh(t)+naik; rr=np.full(n,np.nan)
    for i in range(n):
        da=np.abs((a-t[i]+np.pi)%(2*np.pi)-np.pi)
        for w in(.008,.012,.018,.030):
            k=(da*.16<w)&(np.abs(V[:,1]-y[i])<w*.8)&(R<.26)
            if k.sum()>2: rr[i]=R[k].max(); break
    b=~np.isnan(rr); rr=np.interp(t,t[b],rr[b],period=2*np.pi); rr=np.maximum(N.gaussian_filter1d(rr,2.5,mode='wrap'),N.gaussian_filter1d(rr,1.,mode='wrap')-.0008)+.0004; K.pipa(tujuan,np.stack([rr*np.sin(t),y,Z.CZ+rr*np.cos(t)],1),r,True,ns=5); return Z
