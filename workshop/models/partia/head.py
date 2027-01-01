# helm besi dua belahan dengan pita punggung, pita dahi, alis, batang di puncak, dan cadar rantai -> kepala.npy
from toolkit import *
K=Kaku(); M=Mangkuk(np.array([0,.10,.22,.34,.46,.58,.70,.80,.90,.97,1.]),np.array([0,.022,.048,.074,.099,.122,.145,.164,.184,.200,.208]),np.array([1.,1.,.985,.945,.875,.775,.640,.495,.300,.120,.030]),YR=.030,ZC=.002,AX=.1060,AF=.1270,AB=.1260); print('kepala ke helm mm',M.jarak_kepala())
t=np.linspace(0,2*pi,97); s=np.linspace(0,1,34)
for sg,nm in((1,'kabuto_mangkuk__besi_helm'),(-1,'kabuto_mangkuk__besi_helm')): K.lembar(nm,M,np.linspace(0,pi,49) if sg>0 else np.linspace(pi,2*pi,49),s,0.,.0018,M.luar)
K.lembar('kabuto_dalam__kain_dalam',M,np.linspace(0,2*pi,49),np.linspace(.015,.90,14),-.0048,.0032,M.luar)
# pita dari dahi lewat puncak ke tengkuk dengan punggung tajam
v=np.r_[np.linspace(.02,.985,40),np.linspace(.985,.02,40)[1:]]; tt=np.r_[np.zeros(40),np.full(39,pi)]; P=M(tt,v,.0022); P=N.gaussian_filter1d(P,1.2,axis=0,mode='nearest'); T_=u_(np.gradient(P,axis=0)); X_=np.array([1.,0,0]); Nn=u_(np.cross(T_,X_)); Nn*=np.sign((Nn*(P-[0,.05,0])).sum(1))[:,None]; w=np.linspace(-1,1,9); hg=.0016+.0085*np.clip(1-np.abs(w)/.34,0,1)**1.2; G=np.stack([P+X_*(.021*a)+Nn*(h-(.021*a)**2*3.0) for a,h in zip(w,hg)],1); m=kisi(G); K.tambah('kabuto_pita__besi_pita',m[:3] if (m[1].reshape(G.shape)*Nn[:,None]).sum()>0 else (m[0],-m[1],m[2][:,::-1]))
for a in(-1,1): K.pipa('kabuto_pita__besi_pita',P+X_*(.021*a)+Nn*(-.021**2*3+.0006),.0016,ns=5)
i=np.linspace(4,len(P)-5,15).round().astype(int); [paku(K,'kabuto_pita__besi_pita',P[i]+X_*(.0145*a)+Nn[i]*(.0016-.0145**2*3),Nn[i],.0042,.0026) for a in(-1,1)]
# pita dahi 3,2 cm dengan paku
K.lembar('kabuto_pita__besi_pita',M,t,np.linspace(.0,.150,5),.0020,.0016,M.luar); a=(np.arange(28)+.5)/28*2*pi; L_=lambda t_,s_,o:M(t_,0*t_+s_,o); d=L_(a,.110,.004)-L_(a,.110,0); paku(K,'kabuto_pita__besi_pita',L_(a,.110,.0036),u_(d),.0044,.0026)
# alis tempaan dan batang di puncak
for sg in(1,-1):
    u=np.linspace(0,1,22); ta=sg*(W(7)+W(48)*u); sa=.030+.075*np.sin(pi*np.clip(u*.92+.05,0,1))**.8; K.pipa('kabuto_pita__besi_pita',N.gaussian_filter1d(M(ta,sa,.0062),1,axis=0,mode='nearest'),np.interp(u,[0,.3,1],[.0042,.0052,.0026]),ns=7)
y1=M.YR+M.H; balok(K,'kabuto_pita__besi_pita',y1+np.array([-.006,.000,.004,.008,.034,.042,.043]),np.array([.016,.0150,.0080,.0058,.0046,.0030,.0008]),np.array([.016,.0150,.0080,.0058,.0046,.0030,.0008]),2.,nn=12)
for j in(3,4,5): pass
# cadar rantai dengan celah mata, jatuh sampai bahu
q=np.load(SINI+'luar_zirah.npz'); KZ=Kulit(np.minimum(q['zr'],.2),q['lo'],float(q['h'])); G_,H_=cadar(K,'kabuto_cadar__rantai_halus',M,KZ,.235,mata=(W(46),.056),lis='kabuto_cadar__kulit_lis',jarak=.0100,pinggang=.010,mekar=.050,jl=.0060,masuk=.0026)
a=np.linspace(0,2*pi,60)[:-1]; a=a[np.abs(np.angle(np.exp(1j*a)))>W(54)]; paku(K,'kabuto_pita__besi_pita',L_(a,.022,.0036),u_(L_(a,.022,.004)-L_(a,.022,0)),.0024,.0014)
o={n:m[:3] for n,m in K.hasil().items()}; simpan('kepala.npy',o); jumlah(o)
