# rok zirah dua lembar dengan celah di depan, rumbai lipit di bawahnya, sabuk kulit hitam berkeping emas, pelindung lengan bawah -> rok.npy, lengan.npy
from toolkit import *
K=Kaku(); q=np.load(SINI+'luar_atas.npz'); qz=np.load(SINI+'luar_zirah.npz'); lo,h=q['lo'],float(q['h']); YS=-.600; Y0=-.985
n=q['bdn'].shape; yy=lo[1]+h*np.arange(n[1]); F_=np.where(yy[None,:,None]>-.655,np.minimum(q['bdn'],qz['bz']),q['bdn']).astype(F4)
R=Rok(F_,lo,h,Y0-.070,YS+.03,ruang=.0130,kembang=.012); print('keliling rok cm, atas dan bawah',round(R.keliling(YS)*100),round(R.keliling(Y0)*100))
U=np.linspace(0,1,49); C0=.060      # celah depan: 1,8 cm di sabuk, 6 cm di bawah
def L(sg,o=0.):      # satu lembar: u 0 di tepi depan .. 1 di tengah punggung, v 0 di sabuk .. 1 di bawah
    def f(u,v): u,v=np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float)); t0=C0+.115*v; t=sg*(t0+(np.pi+.06-t0)*u); y=YS+.006+(Y0-YS-.006)*v+.010*np.clip(1-u/.10,0,1)**2*v; return t,y
    return (lambda u,v:R.F(*f(u,v))),(lambda u,v:R.N(*f(u,v)))
for sg in(1,-1):
    Fl,Nl=L(sg); hh=lambda u,v,sg=sg:.0006+.0024*np.sin(np.pi*np.clip(v,0,1))**.5+(.0020 if sg>0 else 0)*ss((u-.93)/.04); A,B=U,np.linspace(0,1,22); relief_(K,'rok__kulit_rok',Fl,Nl,A,B,hh,.0030)
    e=np.concatenate([np.stack([0*B+.004,B],1),np.stack([A[1:],0*A[1:]+.992],1)]); K.pipa('rok__pinggir_emas',di_permukaan(Fl,Nl,e[:,0],e[:,1],hh(e[:,0],e[:,1])+.0024),.0044,ns=7)
    e=np.concatenate([np.stack([0*B+.040,B],1)[:20],np.stack([A[2:],0*A[2:]+.935],1)]); K.pipa('rok__pinggir',di_permukaan(Fl,Nl,e[:,0],e[:,1],hh(e[:,0],e[:,1])+.0030),.0016,ns=5)
# kain merah di celah depan dan rumbai lipit 6 cm di bawah rok
relief_(K,'rok__kain_merah',R.F,R.N,np.linspace(-.24,.24,13),np.linspace(YS,Y0-.004,18),-.0042,.0016)
t=np.linspace(0,2*np.pi,337); N2=84; lp=lambda a:np.abs((a*N2/(2*np.pi))%1-.5)*2
relief_(K,'rok__rumbai',R.F,R.N,t,np.linspace(Y0-.050,Y0+.030,5),lambda a,y:-.0040-.0026*lp(a)*np.clip((Y0+.012-y)/.02,0,1),.0012,tepi=(1,0,0,0)); K.pipa('rok__pinggir',di_permukaan(R.F,R.N,t[:-1:3],0*t[:-1:3]+Y0-.0505,-.0034),.0030,True,ns=6)
# ================= rok panjang berlipit sampai bot: lajur biru, hijau, merah, krem =================
YK=-1.505; qb=np.load(SINI+'luar_bawah.npz'); qk=np.load(SINI+'luar_kaki.npz'); loB=np.array([lo[0],yF-.02,lo[2]]); loB[1]=lo[1]-np.ceil((lo[1]-loB[1])/h)*h; FB=np.full((n[0],int(round((YS+.06-loB[1])/h)),n[2]),.2,F4)
for A_,l_ in((F_,lo),(qb['kaki'],qb['lo']),(qb['kc'],qb['lo']),(qk['sp'],qk['lo'])):
    i=np.rint((l_-loB)/h).astype(int); j=np.maximum(-i,0); i=np.maximum(i,0); m=[min(A_.shape[k]-j[k],FB.shape[k]-i[k]) for k in range(3)]
    if min(m)>0: w=tuple(slice(i[k],i[k]+m[k]) for k in range(3)); FB[w]=np.minimum(FB[w],A_[tuple(slice(j[k],j[k]+m[k]) for k in range(3))])
R2=Rok(FB,loB,h,YK-.02,YS+.01,ruang=.0045,kembang=.030,halus=(9,5)); NL=48; a=np.linspace(0,2*np.pi,NL*4+1); y=np.r_[np.linspace(YS-.02,-.96,5),np.linspace(-.985,YK,17)]
R2r=R2.r; R2.r=lambda t,y:np.minimum(R2r(t,y),R.r(t,np.maximum(y,Y0-.060))-.0090+.30*np.clip((Y0-.055-np.asarray(y))/.20,0,1)**1.5)      # di balik rumbai rok ini tetap lebih ke dalam
lip=lambda a:np.abs((a*NL/(2*np.pi))%1-.5)*2
def hk(a,y): k=ss((Y0-.050-y)/.30); return -.0010-.0125*k*(1-lip(a)**1.4)+.0060*k*np.sin(a*7+1.3)*np.sin(a*3+.4)
relief_(K,'rokkain__kain_lajur',R2.F,R2.N,a,y,hk,.0016,tepi=(0,1,0,0)); K.pipa('rokkain__kain_emas',di_permukaan(R2.F,R2.N,a[:-1:2],YK+.002,hk(a[:-1:2],0*a[:-1:2]+YK)+.0006),.0032,True,ns=6)
# ================= sabuk kulit hitam 3 cm dengan gesper dan keping emas; ujungnya diselipkan =================
o0=.0062; relief_(K,'sabuk__kulit_hitam',R.F,R.N,np.linspace(0,2*np.pi,121),np.linspace(YS-.0155,YS+.0155,5),lambda a,y:o0-.0014*np.abs((y-YS)/.0155)**4,.0034); z0=o0+.0034
def di(t0,y0=YS,z=z0): p0,n0=di_permukaan(R.F,R.N,t0,y0,z),R.N(np.array(t0),np.array(y0)); x=u_(np.cross([0,1.,0],n0)); y=np.cross(n0,x); return lambda Q:p0+np.asarray(Q)[...,:1]*x+np.asarray(Q)[...,1:2]*y+np.asarray(Q)[...,2:]*n0
for k in range(13):
    a=W(28+25.3*k)
    if k==12: a=W(335)
    f=di(a); keping(K,'sabuk__emas',bulatkan(.024,.026,.006,4),-.0010,.0018,f); p=f(np.array([[0,0,.0016]])); paku(K,'sabuk__emas',p,f(np.array([[0,0,1.]]))-f(np.array([[0,0,0.]])),.0050,.0024)
    if k in(2,3,4,8,9,10): w=np.linspace(0,2*np.pi,17)[:-1]; K.pipa('sabuk__emas',f(np.stack([.0066*np.cos(w),-.0180+.0066*np.sin(w),.0012+0*w],1)),.0013,True,ns=5)
f=di(W(-2)); p=bulatkan(.036,.040,.010,5); K.pipa('sabuk__emas',f(np.c_[p,0*p[:,0]+.0022]),.0030,True,ns=7); K.pipa('sabuk__emas',f(np.array([[-.018,0,.0026],[.004,0,.0046],[.021,0,.0042]])),.0019,ns=6)
# ujung sabuk yang menggantung di sebelah gesper
g=di(W(20)); v=np.linspace(0,1,10); q_=np.stack([.010+.016*v,.0-.120*v,.0058-.004*v],1); Pq=g(q_); nn=R.N(np.full(10,W(20)),Pq[:,1]); Pq=np.stack([R.F(np.arctan2(p[0],p[2]-R.CZ),max(p[1],Y0))+R.N(np.arctan2(p[0],p[2]-R.CZ),max(p[1],Y0))*(.0140-.0040*i/9) for i,p in enumerate(Pq)]); T_=u_(np.gradient(Pq,axis=0)); X_=u_(np.cross(nn,T_)); f2=dari_tabel(np.arange(10.),np.array([-1.,1.]),np.stack([Pq-X_*.0125,Pq+X_*.0125],1)); fn=dari_tabel(np.arange(10.),np.array([-1.,1.]),np.stack([nn,nn],1)); relief_(K,'sabuk__kulit_hitam',f2,fn,np.arange(10.),np.linspace(-1,1,4),-.0012,.0026); p=f2(np.array([8.6]),np.array([0.])); K.bola('sabuk__emas',p[0]+nn[-1]*.0012,.0060,(1,1,.6),1)
o={n:(m[:4] if n.endswith(('kulit_rok','kain_lajur','rumbai')) else m[:3]) for n,m in K.hasil().items()}; simpan('rok.npy',o); jumlah(o)
# ================= pelindung lengan bawah: kulit emas dengan dua tali merah =================
k=Kaku(); q=np.load(SINI+'luar_atas.npz'); lg=np.where((lo[0]+h*np.arange(n[0]))[:,None,None]>.1,q['lg'],.2); f,uu,vv=sumbu_anggota(P['elbow'],P['hand'],[1.,0,0]); L2=np.linalg.norm(P['hand']-P['elbow']); T=TabungAnggota(lg,lo,h,P['elbow'],f,uu,vv,.070,L2-.008,.0024); Nt=arah_luar(T,T.luar); a=np.linspace(0,2*np.pi,37); x=np.linspace(.075,L2-.012,11); relief_(k,'kolluk__kulit_lengan',T,Nt,a,x,lambda a,x:.0006+.0010*np.sin(np.pi*(x-.07)/(L2-.08)),.0022)
for xx in(.075,L2-.012): k.pipa('kolluk__pinggir_emas',di_permukaan(T,Nt,a[:-1],xx,.0018),.0032,True,ns=7)
for xx in(.105,L2-.040):
    for d in(0,.0062): k.pipa('kolluk__tali_merah',di_permukaan(T,Nt,a[:-1],xx+d,.0042),.0030,True,ns=6)
    k.bola('kolluk__tali_merah',di_permukaan(T,Nt,-.5,xx+.003,.0070),.0062,(1,1.1,.9),1)
m=k.hasil(); o={}
for nm,g in m.items(): g=g[:4] if nm.endswith('kulit_lengan') else g[:3]; o[nm]=sambung([g,tuple(cermin([g])[0])])
simpan('lengan.npy',o); jumlah(o)
