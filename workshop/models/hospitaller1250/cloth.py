# kain Hospitaller sekitar 1250: baju luar hitam yang lebar, sampai betis.  python3 cloth.py [medan] [jubah]
import sys,re; sys.path.insert(0,'/home/claude/zirah/bengkel/teutonik'); from shared import *; from my_helmet import helm
D_='/home/claude/zirah/bengkel/hospitaller1250/'; tmp='/tmp/tkh/h5/'; os.makedirs(tmp,exist_ok=True); ar=sys.argv[1:]
HELM=[m for n,m in helm('/home/claude/zirah/bengkel/teutonik/helmet/out3/helmet_f7_steel_cross.glb',.1673,miring=6.5)[0].items() if re.search('muka_|belakang_|kabuto_tutup',n) and 'paku' not in n]
def salib(cx,cy,t,l,w,naik=.42): w/=2; a,b=t*naik,t*(1-naik); return np.array([(-w,-a),(w,-a),(w,-w),(l/2,-w),(l/2,w),(w,w),(w,b),(-w,b),(-w,w),(-l/2,w),(-l/2,-w),(-w,-w)])+[cx,cy]
if 'medan' in ar:
    ts=(8.5,10.28,10.52,10.76,11,12)
    with antre(): D1=penghalang(ts=ts,lengan=False,bahu_saja=True); D2=penghalang(ts=ts,bahu_saja=True,tambah=HELM)
    np.savez(tmp+'D.npz',a=D1.d,b=D2.d,lo=D1.g.lo,h=D1.g.h)
if 'jubah' in ar:
    Dz=np.load(tmp+'D.npz'); a,b,lo,h=Dz['a'],Dz['b'],Dz['lo'],float(Dz['h'])
    LB=salib(0,.262,.170,.136,.034); U,s,F,X,pj=jubah(.0125,1.120,.50,(LB,),gor=.30,slit=.78,lipat=10,cd=.306,cp=.280,sw=.198,lubang=.255,nw=.118,nb=.055,nd=.100); print(len(U),len(F))
    K=Kain(X,F,panjang=pj,lentur=4e-8,gap=.0045); K.jalan(a,lo,h,.8,g=0,td=0,redam=.97); K.jalan(a,lo,h,1.0,td=.009)
    Sb=sabuk_lama(); K.sar=sar_lama()
    for e in np.linspace(.045,0,10): K.sabuk=Sb+[0,e,0]; K.jalan(a,lo,h,.1,td=.009)
    K.jalan(b,lo,h,2.2,td=.009); K.jalan(b,lo,h,.8,redam=.98,td=.009); K.lunak(b,lo,h,14)
    np.savez(D_+'jubah.npz',lamb=LB,X=K.X,F=F,U=U,s=s,tepi=K.tepi,salib=np.zeros(len(F),bool)); print('bawah',K.X[:,1].min())
