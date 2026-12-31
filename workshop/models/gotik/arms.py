# pelindung lengan atas, siku, lengan bawah, dan bahu yang tidak sama kiri-kanan -> lengan.npy
from fluting import *
q=np.load(SINI+'luar_atas.npz'); rt=np.load(SINI+'luar_rantai.npz')['rt']; W=np.radians; lo,h=q['lo'],float(q['h']); LG=np.minimum(q['lg'],np.where(q['lg']<.030,rt,.2)); X0=lo[0]+h*np.arange(LG.shape[0]); LG=np.where((X0>.10)[:,None,None],LG,.2).astype(F4); SH,EL,HD=[np.array(P[k],float) for k in('shoulder','elbow','hand')]
I_=Kaku()      # sisi kiri; sisi kanan dicerminkan
# ================= lengan atas: tabung beralur tulang ikan =================
f1,u1,v1=sumbu_anggota(SH,EL,[1.,0,0]); v1=v1*np.sign(v1[2]); TU=TabungAnggota(LG,lo,h,SH,f1,u1,v1,.0,.24,.0040); ru=lambda Q:TU.luar(Q)
def tulang(a,b): return .0026*alur((1-b)/2*7+np.abs(a)*2.2,.8)*ss((np.abs(a)-.07)/.10)*ss((.96-np.abs(a))/.08)*ss((1-np.abs(b))/.15)+.0022*np.exp(-np.abs(a)/.05)
Tb=lambda T,c,w,x0,x1:(lambda a,b:T(c+w*np.asarray(a,float),x0+(x1-x0)*(1-np.asarray(b,float))/2))
pelat(I_,'lenganatas',Tb(TU,0.,W(93),.100,.208),ru,.0012,tulang,41,29); pelat(I_,'lenganatas',Tb(TU,np.pi,W(90),.112,.204),ru,.0,None,17,7)
for b in(.7,-.7): e=TU(np.array([W(90),-W(90)]),np.full(2,.154-.05*b)); paku(I_,'lenganatas__emas',e+u_(ru(e))*.0014,ru(e),.0028,.0020)
# ================= lengan bawah =================
f2,u2,v2=sumbu_anggota(EL,HD,[1.,0,-.6]); v2=v2*np.sign(v2[2]); L2=np.linalg.norm(HD-EL); TF=TabungAnggota(LG,lo,h,EL,f2,u2,v2,.0,L2-.018,.0040); rf=lambda Q:TF.luar(Q); print('lengan bawah',L2.round(3))
def memanjang(a,b): x=(1-b)/2; return .0026*alur(np.abs(a)*6.5/(1.02+.25*x)+.0,.8)*ss((np.abs(a)-.05)/.08)*ss((.97-np.abs(a))/.06)*ss((x-.10)/.18)*ss((.98-x)/.15)+.0020*np.exp(-np.abs(a)/.04)
pelat(I_,'lengan',Tb(TF,0.,W(93),.040,L2-.026),rf,.0012,memanjang,63,19); pelat(I_,'lengan',Tb(TF,np.pi,W(90),.060,L2-.028),rf,.0,None,17,11)
for x in(.075,L2-.06): e=TF(np.array([W(90),-W(90)]),np.full(2,x)); paku(I_,'lengan__emas',e+u_(rf(e))*.0014,rf(e),.0028,.0020)
# ================= siku: pelat besar melingkar bertepi kuningan dengan kenop kerucut =================
fe=u_(f1+f2); ue=u_(f1-f2); ue=u_(ue-fe*(ue@fe)); ve=np.cross(fe,ue); ve=ve*np.sign(ve[0]); LE=np.minimum(LG,.2); TE=TabungAnggota(LE,lo,h,EL-fe*.10,fe,ue,ve,.0,.20,.0060); re=lambda Q:TE.luar(Q)
def Fsk(a,b):      # tengah di ujung siku; dua sayap membulat di kiri dan kanan yang merekah menjauhi lengan
    a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); t=W(114)*a; hx=.050+.016*np.exp(-((np.abs(a)-.62)/.26)**2)-.030*np.clip((np.abs(a)-.70)/.30,0,1)**2.4; x=.10+hx*b; c=TE(t,x); d=np.hypot(t*.9,(x-.10)/.050); r=.006+.017*np.exp(-(d/.72)**2)+.0085*np.abs(b)**3+.0085*np.clip((np.abs(a)-.55)/.45,0,1)**2; return c+u_(re(c))*r[...,None]
def rsk(a,b): t=W(114)*a; y=b*.9; d=np.hypot(t*.9,y); return .0026*alur(np.arctan2(y,t*.9)/W(20)+.5,.8)*ss((d-.42)/.25)*ss((1-np.abs(b))/.16)*ss((.97-np.abs(a))/.08)
Gs=pelat(I_,'lenganatas',Fsk,re,0.,rsk,61,25,(.0,.03),6); A_,B_=garis_tepi(Gs,70); p=Gs(A_,B_); k=np.r_[True,np.linalg.norm(np.diff(p,axis=0),axis=1)>1e-4]; p=p[k]; n=arah_(Gs,re,A_*.98,B_*.98)[k]; c=Gs(A_*.93,B_*.88)[k]; tepi_emas(I_,'lenganatas',p,n,c-p,r=.0028,jambul=.0056)
z0=Gs(np.array(0.),np.array(0.)); nz=u_(re(z0)); uz=u_(np.cross(nz,fe)); a=np.linspace(0,2*np.pi,19)[:-1]
r_=np.array([.0165,.0160,.0125,.0100,.0085,.0050,.0008]); hz=np.array([-.004,.0010,.0030,.0065,.0120,.0200,.0265]); S_=z0+hz[:,None,None]*nz+r_[:,None,None]*(np.cos(a)[None,:,None]*fe+np.sin(a)[None,:,None]*uz); m=kisi(S_,True); I_.tambah('lenganatas__emas',m if ((m[0]-z0)*m[1]).sum()>0 else (m[0],-m[1],m[2][:,::-1]))
t=np.linspace(W(100),2*np.pi-W(100),29); p=TE(t,np.full(29,.098)); n=u_(re(p)); p=p+n*np.interp(np.arange(29),[0,5,23,28],[.0125,.0010,.0010,.0125])[:,None]; I_.isi('lenganatas__kulit',[Sj.pita(p,np.repeat(fe[None],29,0),.0022,.0080)]); i=11; wd=u_(np.cross(fe,n[i])); q4=bulatkan(.017,.021,.004,4); I_.pipa('lenganatas__emas',p[i]+n[i]*.0026+q4[:,:1]*wd+q4[:,1:2]*fe,.0015,True,ns=6); I_.pipa('lenganatas__emas',np.array([p[i]+n[i]*.0032+fe*v for v in(-.0105,.0105)]),.0011,ns=5)
# ================= bahu =================
pb=np.load(SINI+'luar_badan.npz'); _r=RG((pb['YS'],pb['AL']),pb['R'],bounds_error=False,fill_value=None); CZ=float(pb['CZ']); rr=lambda t,y:_r(np.stack([np.clip(y,pb['YS'][0],pb['YS'][-1]),np.mod(t,2*np.pi)],-1))
AL2=W(np.linspace(-112,112,113)); XS=np.linspace(.0,.290,59); YQ,ZQ=-.430,-.022; J_=np.minimum(np.minimum(q['jk'],rt),.2).astype(F4); X_,A2=np.meshgrid(XS,AL2,indexing='ij'); D=np.stack([0*A2,np.cos(A2),np.sin(A2)],-1); R0=radius(J_,lo,h,np.stack([X_,0*X_+YQ,0*X_+ZQ],-1),D,.32)
def r_plat(X,A): y=np.linspace(0,.33,120); P_=np.stack([X[...,None]+0*y,YQ+np.cos(A)[...,None]*y,ZQ+np.sin(A)[...,None]*y],-1); t=np.arctan2(P_[...,0],P_[...,2]-CZ); d=np.hypot(P_[...,0],P_[...,2]-CZ)-rr(t,P_[...,1]); ok=(d<0)&(P_[...,1]<np.interp(np.abs(X[...,None]),[0,.05,.09,.13,.17],[-.20,-.20,-.25,-.33,-.40])); return np.where(ok.any(-1),y[119-np.argmax(ok[...,::-1],-1)],0)
RP=r_plat(X_,A2); RX=np.maximum(R0+.0070,RP+.0045); kap=N.gaussian_filter(N.maximum_filter(RX,(9,9)),(3,4),mode='nearest'); RX=np.maximum(N.gaussian_filter(N.maximum_filter(RX,(3,3)),(2.2,3.),mode='nearest'),RX); RX=N.gaussian_filter(np.maximum(RX,kap-.010),(1.4,1.8),mode='nearest'); _g=RG((XS,AL2),RX,bounds_error=False,fill_value=None)
def Sx(x,a): x,a=np.broadcast_arrays(np.asarray(x,float),np.asarray(a,float)); r=_g(np.stack([np.clip(x,0,.290),np.clip(a,AL2[0],AL2[-1])],-1)).reshape(x.shape); return np.stack([x,YQ+r*np.cos(a),ZQ+r*np.sin(a)],-1)
rbh=lambda Q:Q-np.array([.10,YQ+.04,ZQ])
def bilah_lengan(K,s):      # empat bilah di lengan, yang bawah berpita kuningan
    for i in range(4):
        x0=.004+.024*i; w=W(100-4*i); ofs=.0085-.0013*i; F=lambda a,b,x0=x0,w=w:(lambda a,b:TU(w*a,np.maximum(x0+.036*(1-b)/2+.010*(1-np.abs(a)**2)-.010,.001)))(*np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float))); G=pelat(K,f'bahu{i}#{s}',F,ru,ofs,lambda a,b:.0020*np.exp(-np.abs(a)/.05),33,6)
        paku_garis(K,f'bahu{i}#{s}',G,ru,np.array([-.92,.92]),np.array([-.2,-.2]))
        if i==3: tepi_pelat(K,f'bahu{i}#{s}',G,ru,'bawah',r=.0028,jambul=.0058)
def utama(K,s,sd,xi,xo,rel,nu,nv,of=.0095,tepi=()):
    sd=W(np.array(sd)); fi,fo=PC(sd,xi),PC(sd,xo)
    def F(a,b): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); f=(sd[0]+sd[-1])/2+(sd[-1]-sd[0])/2*b; x0,x1=fi(f),fo(f); return Sx((x0+x1)/2+(x1-x0)/2*a,f)
    G=pelat(K,f'bahu#{s}',F,rbh,of,rel,nu,nv,(.06,.0),8,tepi=.0014)
    for sisi,b0,b1 in tepi: tepi_pelat(K,f'bahu#{s}',G,rbh,sisi,a0=b0,a1=b1,r=.0028,jambul=.0056)
    return G
KI_,KA_=Kaku(),Kaku(); bilah_lengan(KI_,'ki'); bilah_lengan(KA_,'ka')
sbl=lambda f:0.
def rel_(depan,n=24.):      # alur kipas di punggung; di depan hanya bila beralur
    def g(a,b): e=ss((1-np.abs(a))/.14)*ss((1-np.abs(b))/.05); pg=ss((-.10-b)/.12); dp=ss((b-.16)/.12)*depan; return .0044*alur(b*n*.5+.5*a*b,.8)*e*np.maximum(pg,dp)
    return g
SD=[-104,-92,-76,-58,-40,-20,0,20,40,58,72]; BXI=[.092,.060,.040,.038,.050,.078,.096]; BXO=[.120,.160,.196,.222,.238,.246,.250]
utama(KI_,'ki',SD+[82],BXI+[.098,.094,.094,.106,.128],BXO+[.246,.236,.220,.200,.176],rel_(0.),21,99,tepi=(('kiri',.30,.94),('atas',-1.,1.)))
utama(KA_,'ka',SD[:-1]+[68],BXI+[.100,.106,.132,.154],BXO+[.246,.236,.214,.194],rel_(1.),21,99,tepi=(('kiri',.14,1.),('atas',-1.,1.)))
for i in range(3):      # bilah bertepi hias di dada kiri, dekat leher
    s0,s1=W(24+3*i),W(72-5*i); fi=PC(W(np.array([0,20,40,58,72,86])),[.098,.099,.096,.094,.106,.140])
    def F(a,b,i=i): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); f=(s0+s1)/2+(s1-s0)/2*b; x=fi(f)+.020-.0125*i-.024*(1-a)/2-.0022*np.abs(np.sin(b*7.5)); return Sx(x,f)
    G=pelat(KI_,'bahu#ki',F,rbh,.0095-.0023*(i+1)+.0002,None,7,33,(.12,.0),4); paku_garis(KI_,'bahu#ki',G,rbh,np.array([-.2,-.2]),np.array([-.9,.9]))
o={}
for n,m in I_.hasil().items(): a,b=n.split('__'); o[f'{a}#ki__{b}']=m[:3]; o[f'{a}#ka__{b}']=cermin([m])[0][:3]
o|={n:m[:3] for n,m in KI_.hasil().items()}|{n:cermin([m])[0][:3] for n,m in KA_.hasil().items()}; simpan('lengan.npy',o); jumlah(o)
