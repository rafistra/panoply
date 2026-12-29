# baju luar putih sesudah 1240, dipakai di atas rompi berpelat.  python3 cloth.py
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel/templar'); from common import *
D_=D0+'t1300/'; HELM=pelat_helm(helm('/home/claude/zirah/bengkel/hospitaller/helmet/out3/helmet_conical.glb',.1681,miring=6.5)[0]); ts=(8.5,10.28,10.52,10.76,11,12); RM=[]
ta=time.time()
if 'medan' in sys.argv:
    with antre(): D1=penghalang(ts=ts,lengan=False,bahu_saja=True,tambah=RM); D2=penghalang(ts=ts,bahu_saja=True,tambah=RM+HELM)
    np.savez(T0_+'D13.npz',a=D1.d,b=D2.d,lo=D1.g.lo,h=D1.g.h); print('medan',time.time()-ta)
Dz=np.load(T0_+'D13.npz'); a,b,lo,h=Dz['a'],Dz['b'],Dz['lo'],float(Dz['h'])
LB=salib(0,.262,.215,.170,.036); U,s,F,X,pj=jubah(.0118,1.06,.46,(LB,),gor=.26,slit=.74,lipat=9,cd=.306,cp=.280,sw=.198,lubang=.255,nw=.118,nb=.055,nd=.100); print(len(U),len(F))
K=Kain(X,F,panjang=pj,lentur=4e-8,gap=.0045); K.jalan(a,lo,h,.8,g=0,td=0,redam=.97); K.jalan(a,lo,h,1.0,td=.009)
Sb=sabuk_lama(); S=sar_lama(); S[0]=S[0]; K.sar=S; print('sabuk R',Sb[:,::20,1].round(3))
for e in np.linspace(.045,0,10): K.sabuk=Sb+[0,e,0]; K.jalan(a,lo,h,.1,td=.009)
K.jalan(b,lo,h,2.2,td=.009); K.jalan(b,lo,h,.8,redam=.98,td=.009); K.lunak(b,lo,h,14)
np.savez(D_+'jubah.npz',lamb=LB,X=K.X,F=F,U=U,s=s,tepi=K.tepi,salib=np.zeros(len(F),bool))
