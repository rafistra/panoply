# lapisan kain Teutonik: jubah luar dan mantel ordo.  python3 cloth.py [medan] [jubah] [mantel]
import sys,re; sys.path.insert(0,'/home/claude/zirah/bengkel/teutonik'); from clothsim import *; from clothsim import _amb
D_='/home/claude/zirah/bengkel/teutonik/'; tmp='/tmp/tkh/'; ar=sys.argv[1:]; os.makedirs(tmp,exist_ok=True)
from my_helmet import helm
HELM=[m for n,m in helm(D_+'helmet/out3/helmet_f7_steel_cross.glb',.1673,miring=6.5)[0].items() if re.search('muka_|belakang_|kabuto_tutup',n) and 'paku' not in n]
def salib(cx,cy,t,l,w,naik=.5,ujung=1.25):   # salib berlengan lurus, ujung sedikit melebar; naik: letak palang dari atas
    w/=2; a,b=t*naik,t*(1-naik); u=w*ujung; return np.array([(-u,-a),(u,-a),(w,-w),(l/2,-u),(l/2,u),(w,w),(u,b),(-u,b),(-w,w),(-l/2,u),(-l/2,-u),(-w,-w)])+[cx,cy]
if 'medan' in ar:
    with antre(): D1=penghalang(ts=(8.5,10.28,10.52,10.76,11,12),lengan=False,bahu_saja=True); D2=penghalang(ts=(8.5,10.28,10.52,10.76,11,12),bahu_saja=True,tambah=HELM)
    np.savez(tmp+'D.npz',a=D1.d,b=D2.d,lo=D1.g.lo,h=D1.g.h)
if 'jubah' in ar:
    Dz=np.load(tmp+'D.npz'); a,b,lo,h=Dz['a'],Dz['b'],Dz['lo'],float(Dz['h'])
    LB=salib(0,.262,.215,.170,.036,.44); U,s,F,X,pj=jubah(.0125,1.165,.50,(LB,),gor=.25,slit=.80,lipat=8,cd=.306,cp=.278,sw=.198,lubang=.255,nw=.118,nb=.055,nd=.100); print(len(U),len(F))
    K=Kain(X,F,panjang=pj,lentur=4e-8,gap=.0045); K.jalan(a,lo,h,.8,g=0,td=0,redam=.97); K.jalan(a,lo,h,1.0,td=.009)
    Sb=sabuk_lama(); K.sar=sar_lama()
    for e in np.linspace(.045,0,10): K.sabuk=Sb+[0,e,0]; K.jalan(a,lo,h,.1,td=.009)
    K.jalan(b,lo,h,2.2,td=.009); K.jalan(b,lo,h,.8,redam=.98,td=.009); K.lunak(b,lo,h,14)
    c=U[F].mean(1); np.savez(D_+'jubah.npz',lamb=LB,X=K.X,F=F,U=U,s=s,tepi=K.tepi,salib=(s[F].max(1)==0)&shapely.contains_xy(Polygon(LB),c[:,0],c[:,1]))
if 'mantel' in ar:
    J=np.load(D_+'jubah.npz'); X,F=J['X'],J['F']
    if 'medanm' in ar or not os.path.exists(tmp+'Dm.npz'):
        with antre(): Dm=penghalang_mantel((X,nor(X,F),F),tambah=HELM)
        np.savez(tmp+'Dm.npz',d=Dm.d,lo=Dm.g.lo,h=Dm.g.h)
    Dz=np.load(tmp+'Dm.npz'); d,lo,h=Dz['d'],Dz['lo'],float(Dz['h']); cp_=json.load(open(D_+'mantle_cross.json')) if os.path.exists(D_+'mantle_cross.json') else None
    LM=(); 
    if cp_: c,th=cp_['pusat'],cp_['putar']; q=salib(0,0,.142,.112,.026,.44); R=np.array([[np.cos(th),-np.sin(th)],[np.sin(th),np.cos(th)]]); LM=(q@R.T+c,)
    U,F,X,pj,al,r=mantel(.0145,buka=136,r0=.212,lambang=LM); print(len(U),len(F)); K=Kain(X,F,panjang=pj,lentur=3e-7,gap=.0055)
    if LM: K.kaku_di(U,np.array(c),.080)
    r0=r.min(); pin=(r<r0+.004)&(np.abs(al)>.94); K.w[pin]=0; sg=np.sign(al[pin]); tj=np.stack([sg*.080,np.full(pin.sum(),-.200),np.full(pin.sum(),.050)],1)
    B=lambda p:np.array([_amb(d,lo,h,x) for x in p])
    for k in range(200):
        f=B(tj); tj[:,2]+=np.where(f<.007,.001,0)+np.where(f>.0085,-.0005,0)
    print('jepit',tj.round(3)[[0,-1]]); 
    for _ in range(40):   # mulai di luar badan
        f=np.array([_amb(d,lo,h,x) for x in K.X]); m=np.where(f<.012)[0]
        if not len(m): break
        G=np.stack([[_amb(d,lo,h,K.X[i]+e)-_amb(d,lo,h,K.X[i]-e) for e in np.eye(3)*.004] for i in m]); K.X[m]+=u_(G)*.004+[0,.002,0]
    print('awal di dalam',len(m)); X0=K.X[pin].copy()
    K.angin[:,2]=-3.8*ss((np.abs(al)-.35)/.4)*ss((r-r0)/.15); K.angin[:,0]=-1.5*np.sign(al)*ss((np.abs(al)-.5)/.4)
    for i in range(10): K.X[pin]=X0+(tj-X0)*(i+1)/10; K.jalan(d,lo,h,.08,td=0,redam=.985,mu=.1)
    K.jalan(d,lo,h,1.0,td=.008,mu=.15,redam=.99); K.angin*=.35; K.jalan(d,lo,h,1.2,td=.008,mu=.25); K.angin*=0; K.jalan(d,lo,h,2.0,td=.008,mu=.5); K.jalan(d,lo,h,.8,td=.008,mu=.6,redam=.98); K.lunak(d,lo,h,4)
    c=U[F].mean(1); np.savez(D_+'mantel.npz',lamb=LM[0] if LM else np.zeros((0,2)),X=K.X,F=F,U=U,al=al,r=r,tepi=K.tepi,pin=pin,salib=shapely.contains_xy(Polygon(LM[0]),c[:,0],c[:,1]) if LM else np.zeros(len(F),bool))

    # letak salib: titik kain yang jatuh di bahu kiri depan, tegak menurut arah jatuh kain
    t=np.array([.232,-.330,.015]); ji=(np.radians(68)*(1-np.abs(al)))*r; i=np.argmin(np.linalg.norm(K.X-t,axis=1)+9*((ji<.092)|(r<.212+.095))); j=np.argsort(np.linalg.norm(U-U[i],axis=1))[:60]; A=np.c_[U[j]-U[i],np.ones(60)]; Jc=np.linalg.lstsq(A,K.X[j]-K.X[i],rcond=None)[0][:2]; g_=Jc[:,1]; print('titik salib',K.X[i].round(3),'pola',U[i].round(3),'arah atas',g_.round(2))
    if 'cari' in ar: json.dump(dict(pusat=U[i].tolist(),putar=float(np.arctan2(g_[1],g_[0])+np.pi/2)),open(D_+'mantle_cross.json','w'))
