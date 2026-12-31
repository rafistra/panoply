# baju zirah berpelat (coat of plates) Zirah 1: kulit satu potong lewat kepala, sayap yang menutup di punggung, paku pelat, 17 lidah kulit, pelat bahu, tali dan gesper -> zirah.npy
from toolkit import *
from scipy.interpolate import RegularGridInterpolator as RG
K=Kain(); R=Kaku(); CZ=-.012; q=np.load(SINI+'luar_atas.npz'); lo,h=q['lo'],float(q['h']); qt=np.load(SINI+'luar_tudung.npz'); W=np.radians
def selaras(n,lo_,F,lo2,cval=.2):      # medan F dipindah ke kisi lain yang hanya berbeda awal y
    o=np.full(n,cval,F4); a=int(round((lo_[1]-lo2[1])/.004)); b=max(-a,0); k=min(n[1]-b,F.shape[1]-(a+b)); o[:,b:b+k]=F[:,a+b:a+b+k]; return o
bd=np.minimum(np.minimum(q['bdn'],.2),selaras(q['bdn'].shape,lo,qt['un'],qt['lo'])); ax_=lambda y:np.interp(y,[-.76,-.66,-.56,-.45,-.34],[.192,.180,.170,.168,.170]); az_=lambda y:np.interp(y,[-.76,-.66,-.56,-.45,-.34],[.152,.138,.130,.131,.132])
S=TabungBadan(bd,lo,h,CZ,-.80,-.22,.006,ax_,az_,2.35,-.30,(3.,2.5),.5); YB,YT=-.672,-.405; TPI=W(60)
with antre():
    m=irisan(-.82,-.04,('dT',)); g=m.g; X,Y,Z=m.X,m.Y,m.Z; aX=np.abs(X); jk=selaras(g.n,g.lo,q['jk'],lo); b0=selaras(g.n,g.lo,bd,lo); th=np.arctan2(X,Z-CZ); at_=np.abs(th); rho=np.hypot(X,Z-CZ)
    a0=np.minimum(b0,np.where(aX<.175,jk,.2)); A=np.minimum(g.S(g.tutup(b0,.090,.006,2,True),.006)-.0045,g.S(a0,.004)-.0040); A=g.S(A.astype(F4),.005); T=np.where((rho<.30),rho-S.r(th,Y),.1).astype(F4); w=ss((-.33-Y)/.08); f=A*(1-w)+T*w; f=np.minimum(f,np.where(aX<.165,a0-.0030,.2)).astype(F4)
    kot=lambda p:1-np.abs(2*(p-np.floor(p))-1)**5      # punggung pelat yang sedikit menonjol di balik kulit
    perut=.0017*kot((Y+.675)/.056)*ss((TPI-at_)/.06)*ss((-.392-Y)/.006); dada=.0015*kot(X/.092+.5)*(aX<.138)*ss((Y+.395)/.006)*ss((-.232-Y)/.01)*(Z>0); syp=.0016*kot((at_-TPI)*.170/.060)*ss((at_-TPI)/.05)*ss((YT-.008-Y)/.006)
    f1=f-perut-dada-np.where(at_<W(100),syp,0); lw=np.interp(Y,[-.80,-.440,-.424,-.404,-.370,-.31,-.22,-.15],[.5,.5,.30,.190,.160,.148,.146,.152]); lubang=np.maximum(np.minimum((1-np.sqrt((X/.100)**2+((Z-.003)/.093)**2))*.095,Y+.226-.050*np.clip(aX/.095,0,1.2)**2.6),Y+.158).astype(F4); bawah=np.where(at_>W(104),-.660-Y,YB-Y)
    K.buat(g,'zirah__kulit_zirah',mx(f1,-(f1+.0050),aX-lw,lubang,bawah),17000)
    ram=.0006+.0046*ss((at_-W(92))/W(18)); f2=f-ram-syp; K.buat(g,'zirah__kulit_zirah',mx(f2,-(f2+.0046),W(90)*.17-at_*.17,YB-Y,Y-YT,np.where(Z<0,.0075-aX,-1.)),9000)
    # kelim jahitan di leher dan lubang lengan
    K.buat(g,'zirah__kulit_tepi',np.maximum(np.hypot(f+.0022,lubang)-.0042,-.300-Y),2000); K.buat(g,'zirah__kulit_tepi',np.maximum.reduce([np.hypot(f+.0022,aX-lw)-.0042,-.418-Y,np.abs(aX-.17)-.06]),2600)
    luarf=np.minimum(np.where(mx(aX-lw,lubang,bawah)<0,f1,.2),np.where(mx(W(90)*.17-at_*.17,YB-Y,Y-YT)<0,f2,.2)).astype(F4); gl=g.lo.copy(); np.savez(SINI+'luar_zirah.npz',f=luarf,lo=gl,h=g.h); f_al=np.minimum(f1,np.where(at_>W(90),f2,.2)).astype(F4); G_=np.stack(np.gradient(N.gaussian_filter(f_al,1.2),.004),-1); del jk,b0,a0,A,T,f,f1,f2,rho; gc.collect()
simpan('zk_.npy',K.o)
def tempel(c,d,pus=None):      # titik terluar medan zirah dari c searah d, beserta normalnya
    c,d=np.broadcast_arrays(np.asarray(c,float),np.asarray(d,float)); r=radius(f_al,gl,h,c,d,.32); p=c+d*r[...,None]; n=u_(np.stack([sampel(G_[...,i],gl,h,p,0.) for i in range(3)],-1)+1e-9); return p,n
kel=lambda t,y:tempel(np.stack(np.broadcast_arrays(0*np.asarray(t,float),y,CZ),-1),np.stack(np.broadcast_arrays(np.sin(t),0.,np.cos(t)),-1)); dpn=lambda x,y,s=1:tempel(np.stack(np.broadcast_arrays(np.asarray(x,float),y,0.),-1),np.array([0,0,1.*s]))
rk=lambda P_,n:paku(R,'zirah__paku',P_-n*.0005,n,.0042,.0026)
def baris(y,t0,t1,jarak):      # paku berjarak sama menurut panjang busur
    t=np.linspace(t0,t1,200); P_,_=kel(t,y); L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P_,axis=0),axis=1))]); k=max(int(round(L[-1]/jarak)),1); rk(*kel(np.interp(np.linspace(0,L[-1],k+1),L,t),y))
for i in range(5): baris(YB+.0095+.056*i,-TPI+.05,TPI-.05,.035)
rk(*dpn(np.linspace(-.060,.060,5),-.246)); [rk(*dpn(np.full(4,x),np.linspace(-.268,-.376,4))) for x in(-.092,0.,.092)]
for s_ in(1,-1):
    for y in(YT-.014,YB+.012): baris(y,s_*(TPI+.05),s_*W(173),.030)
    for i in range(6): t=s_*(TPI+(i+.5)*.060/.170); [rk(*kel(np.array([t]),y)) for y in(-.530,-.548) if abs(t)<W(170)]
# ================= 17 lidah kulit di tepi bawah =================
rt=tabel_(f_al,gl,h,CZ,-.70,-.30,2.,2.); Su=lambda t,y,o=0.:(lambda r:np.stack([r*np.sin(t),0*r+y,CZ+r*np.cos(t)],-1))(np.maximum(rt(np.asarray(t,float),np.maximum(y,-.655)),S.r(t,y))+o); luar=S.luar
t=np.linspace(-np.pi,np.pi,721); P_=Su(t,np.full(721,-.690)); L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P_,axis=0),axis=1))]); print('keliling bawah cm',round(L[-1]*100,1)); pj=L[-1]/17
for i in range(17):
    c=np.interp((i+.5)*pj,L,t); r0=float(np.hypot(*(Su(np.array(c),np.array(-.69))-[0,-.69,CZ])[[0,2]])); ol=-.0002*(i%2)
    F=lambda a,b,c=c,r0=r0:Su(c+a*(pj/2-.0012)/r0*np.sqrt(np.clip(1-np.clip((-.05-b)/.95,0,1)**2.6,.004,1)),-.7355+(.072)*(b+1)/2,-.0042-.0045*ss((-.7355+.036*(b+1)+.682)/.010)); pelat_tepi(R,'zirah',F,ol,luar,'kulit_zirah',11,11,(0.,0.),10,.0032,.0017,'kulit_tepi')
# ================= tali dan gesper di tengah punggung =================
YS=-.538; pt=lambda t0,t1,wd,o,teb,nm='zirah__kulit_tepi':R.lembar(nm,lambda t,v:Su(np.pi+t,YS+wd*v),np.linspace(t0,t1,25),np.linspace(-1,1,5),o,teb,luar)
pt(.50,-.15,.0120,.0034,.0030,'zirah__tali_kulit'); pt(-.08,-.36,.0105,.0010,.0022,'zirah__tali_kulit'); ke=di_atas(lambda a,b:Su(np.pi+a,b),-.105,YS,.0050,luar); q4=bulatkan(.030,.034,.006,5); R.pipa('zirah__besi',ke(np.c_[q4,0*q4[:,0]]),.0023,True,ns=8); R.pipa('zirah__besi',ke(np.array([[s_,0,.0026] for s_ in(-.0165,0,.0155)])),.0015,ns=7)
for t0 in(.46,.42,-.26,-.32): P_=Su(np.array(np.pi+t0),np.array(YS)); n=u_(luar(P_)); paku(R,'zirah__paku',(P_+n*(.0056 if t0>0 else .0028))[None],n,.0034,.0020)
# tali melintang di antara tulang belikat
x=np.linspace(-.146,.146,31); P_,n=dpn(x,-.335-.010*np.cos(x/.146*np.pi/2),-1); R.pipa('zirah__tali_kulit',N.gaussian_filter1d(P_,1.5,axis=0,mode='nearest')+n*.0016,.0020,ns=7)
for s_ in(1,-1): P_,n=dpn(np.array(s_*.146),-.335,-1); simpul(R,'zirah__tali_kulit',P_+n*.0030,n,[0,1,0],.018,.0014)
# ================= pelat bahu berbentuk daun: runcing ke luar, tergantung pada lidah pendek =================
C0=P['shoulder']+[-.012,-.004,.004]; J_=np.minimum(q['jk'],selaras(q['jk'].shape,lo,luarf,gl)); ph,ps=np.meshgrid(W(np.linspace(-50,110,81)),W(np.linspace(-64,64,65)),indexing='ij'); dr=lambda a,b:np.stack([np.cos(b)*np.sin(a),np.cos(b)*np.cos(a),np.sin(b)],-1)
RB=radius(J_,lo,h,C0,dr(ph,ps),.18); i0=int(np.argmin(np.abs(ph[:,0]-W(-9)))); RB[:i0]=RB[i0]; RB=N.gaussian_filter(N.maximum_filter(RB,(5,5)),(5,5),mode='nearest'); RB=np.maximum(RB,np.where(ph>W(-9),radius(J_,lo,h,C0,dr(ph,ps),.18),0)+.0015)+.0026; _b=RG((ph[:,0],ps[0]),N.gaussian_filter(RB,(1.5,1.5),mode='nearest'),bounds_error=False,fill_value=None)
def Sb(a,b): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); return C0+_b(np.stack([a,b],-1)).reshape(a.shape)[...,None]*dr(a,b)
rb=lambda Q:Q-C0; KI_=Kaku(); lb=lambda b:W(37)*np.clip(1-np.clip((b+.30)/1.30,0,1)**1.7,.02,1)*np.clip(1-np.clip((-.30-b)/.70,0,1)**2*.35,0,1)
pelat_tepi(KI_,'bahu',lambda a,b:Sb(W(36)+W(46)*b,lb(b)*a),0.,rb,'kulit_zirah',21,29,(0.,.0),10,.0042,.0019,'kulit_tepi',paku_=None)
b=np.concatenate([np.linspace(-.86,.80,8)]*2); a=np.repeat([-1.,1.],8)*np.clip(1-.0075/(.092*lb(b)),0,1); P_=Sb(W(36)+W(46)*b,lb(b)*a); n=normal(Sb,W(36)+W(46)*b,lb(b)*a); n=n*np.sign((n*rb(P_)).sum(1,keepdims=True)); paku(KI_,'bahu__paku',P_+n*.0040,n,.0036,.0024)
xs=np.array([.120,.128,.136,.144]); P_,n=tempel(np.stack([xs,0*xs-.34,0*xs+C0[2]-.008],1),np.array([0,1.,0])); P2=Sb(W(np.array([-7.,1.,9.])),np.zeros(3)); n2=u_(rb(P2)); p=np.vstack([P_+n*.0022,P2+n2*.0066]); p=Cs(np.arange(7),p)(np.linspace(0,6,25)); KI_.isi('bahu__kulit_tepi',[Sj.pita(p,np.repeat([[0,0,1.]],25,0),.0026,.0130)]); P_=np.vstack([P_[:1]+n[:1]*.0034,P2[-1:]+n2[-1:]*.0080]); paku(KI_,'bahu__paku',P_,np.vstack([n[:1],n2[-1:]]),.0036,.0022)
for n_,L in KI_.Z.items(): a,b=n_.split('__'); R.Z[f'{a}#ki__{b}']=L; R.Z[f'{a}#ka__{b}']=cermin(L)
G=R.hasil()
for n_,m in K.o.items():
    if n_ in G: a=G[n_]; G[n_]=(np.concatenate([a[0],m[0]]),np.concatenate([a[1],m[1]]),np.concatenate([a[2],m[2]+len(a[0])]))
    else: G[n_]=m
simpan('zirah.npy',{n_:m[:3] for n_,m in G.items()}); jumlah(G)
