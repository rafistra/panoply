# mantel putih menggantung dari bahu, salib kecil di dada kiri.  python3 mantle.py cari ; python3 mantle.py
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel/templar'); from common import *; from clothsim import _amb
D_=D0+'t1283/'; J=np.load(D_+'kain.npy',allow_pickle=True).item(); 
if 'medan' in sys.argv or not os.path.exists(T0_+'Dm3.npz'):
    with antre(): Dm=padat(Benda([J['jubah__wolgelap'],J['topi__wolputih'],MANEKIN['manekin'],MANEKIN['tangan'],(lambda m:(m[0]+m[1]*.008,m[1],m[2]))(MANEKIN['tangan']),(lambda m:(lambda k:(m[0]+m[1]*.008,m[1],m[2][k]))((np.abs(m[0][m[2]].mean(1)[:,0])>.24)&(m[0][m[2]].mean(1)[:,1]<-.70)))(MANEKIN['manekin'])],.006,(-.62,-1.70,-.62),(.62,.14,.40)))
    np.savez(T0_+'Dm3.npz',d=Dm.d,lo=Dm.g.lo,h=Dm.g.h)
Dz=np.load(T0_+'Dm3.npz'); d,lo,h=Dz['d'],Dz['lo'],float(Dz['h']); fj=D_+'mantle_cross.json'; cp_=json.load(open(fj)) if os.path.exists(fj) and 'cari' not in sys.argv else None; LM=()
if cp_: c,th=cp_['pusat'],cp_['putar']; q=salib(0,0,.110,.074,.0135,.40,1.5); R=np.array([[np.cos(th),-np.sin(th)],[np.sin(th),np.cos(th)]]); LM=(q@R.T+c,)
U,F,X,pj,al,r=mantel(.0145,buka=236,r0=.113,panjang_=1.27,lambang=LM,psin=150,psid=140); print(len(U),len(F)); K=Kain(X,F,panjang=pj,lentur=3e-7,gap=.0085)
if LM: K.kaku_di(U,np.array(c),.060)
r0=r.min(); pin=(r<r0+.004)&(np.abs(al)>.885); K.w[pin]=0; sg=np.sign(al[pin]); tj=np.stack([sg*.050,np.full(pin.sum(),-.212),np.full(pin.sum(),.060)],1); B=lambda p:np.array([_amb(d,lo,h,x) for x in p])
for k in range(200): f=B(tj); tj[:,2]+=np.where(f<.007,.001,0)+np.where(f>.0085,-.0005,0)
for _ in range(40):
    f=np.array([_amb(d,lo,h,x) for x in K.X]); m=np.where(f<.013)[0]
    if not len(m): break
    G=np.stack([[_amb(d,lo,h,K.X[i]+e)-_amb(d,lo,h,K.X[i]-e) for e in np.eye(3)*.004] for i in m]); K.X[m]+=u_(G)*.004+[0,.002,0]
print("awal di dalam",len(m),"jepit",pin.sum()); X0=K.X[pin].copy(); K.angin[:,0]=-1.6*0*np.sign(al); K.angin[:,2]=-.0*ss((np.abs(al)-.55)/.35)*ss((r-r0)/.2)
for i in range(10): K.X[pin]=X0+(tj-X0)*(i+1)/10; K.jalan(d,lo,h,.08,td=0,redam=.985,mu=.1)
K.jalan(d,lo,h,1.2,td=.008,mu=.15,redam=.99); K.angin*=.6; K.jalan(d,lo,h,1.4,td=.008,mu=.25); K.angin*=0; K.jalan(d,lo,h,2.2,td=.008,mu=.5); K.jalan(d,lo,h,.8,td=.008,mu=.6,redam=.98); K.lunak(d,lo,h,4)
np.savez(D_+'mantel.npz',lamb=LM[0] if LM else np.zeros((0,2)),X=K.X,F=F,U=U,al=al,r=r,tepi=K.tepi,pin=pin); qf=K.X[(np.abs(al)>.97)]; print('tepi depan x',[(y,qf[np.abs(qf[:,1]-y)<.03][:,0].round(2)[:6].tolist()) for y in(-.4,-.7,-1.0,-1.3)])
t=np.array([.120,-.37,.12]); ji=(np.radians(118)*(1-np.abs(al)))*r; i=np.argmin(np.linalg.norm(K.X-t,axis=1)+9*((ji<.062)|(r<.113+.095))); j=np.argsort(np.linalg.norm(U-U[i],axis=1))[:60]; A=np.c_[U[j]-U[i],np.ones(60)]; Jc=np.linalg.lstsq(A,K.X[j]-K.X[i],rcond=None)[0][:2]; g_=Jc[:,1]; print('titik salib',K.X[i].round(3),'pola',U[i].round(3))
if 'cari' in sys.argv: json.dump(dict(pusat=U[i].tolist(),putar=float(np.arctan2(g_[1],g_[0])+np.pi/2)),open(fj,'w'))
