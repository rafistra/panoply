# jubah putih berlengan panjang sekitar 1170, salib kecil di dada kiri.  python3 cloth.py [medan]
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel/templar'); from common import *
D_=D0+'t1170/'; ts=(10.28,10.52,10.76,11,12)
if 'medan' in sys.argv:
    with antre(): D1=penghalang(ts=ts,lengan=False,bahu_saja=True); D2=penghalang(ts=ts,bahu_saja=True)
    np.savez(T0_+'D11.npz',a=D1.d,b=D2.d,lo=D1.g.lo,h=D1.g.h)
Dz=np.load(T0_+'D11.npz'); a,b,lo,h=Dz['a'],Dz['b'],Dz['lo'],float(Dz['h'])
LB=salib(.098,.225,.098,.086,.021); U,s,F,X,pj=jubah(.0118,1.16,.49,(LB,),gor=.26,slit=.80,lipat=9,cd=.306,cp=.280,sw=.198,lubang=.255,nw=.112,nb=.050,nd=.085); print(len(U),len(F))
K=Kain(X,F,panjang=pj,lentur=4e-8,gap=.0060); K.jalan(a,lo,h,.8,g=0,td=0,redam=.97); K.jalan(a,lo,h,1.0,td=.009)
Sb=sabuk_lama(); K.sar=sar_lama()
for e in np.linspace(.045,0,10): K.sabuk=Sb+[0,e,0]; K.jalan(a,lo,h,.1,td=.009)
K.jalan(b,lo,h,2.2,td=.009); K.jalan(b,lo,h,.8,redam=.98,td=.009); K.lunak(b,lo,h,14)
np.savez(D_+'jubah.npz',lamb=LB,X=K.X,F=F,U=U,s=s,tepi=K.tepi,salib=np.zeros(len(F),bool))
