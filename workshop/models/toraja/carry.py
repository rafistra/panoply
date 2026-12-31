# tombak dan perisai kayu lukis bergagang tegak -> tombak.npy, perisai.npy
from toolkit import *
K=Kaku(); YP,YU=-1.115,.640; tombak_lengkap(K,YP,YU,.250,.0105,'toraja',lilit=((.560,12),),bentuk=((0,.16,.28,.45,.80,1),(.0060,.0062,.0140,.0175,.0120,.0006)),tebal=.0060); simpan('tombak.npy',{n:x[:3] for n,x in K.hasil().items()}); al=np.concatenate([x[0] for x in K.hasil().values()]); print('tombak cm',round(np.ptp(al[:,1])*100,1))
from shield_shape import *
KS=Kaku(); a=np.linspace(-1,1,17); v=np.linspace(-1,1,31); lr=lambda Q:0*Q+[0,0,1.]
KS.lembar('perisai__muka_perisai',S,a,v,-.0008,.0010,lr,uv=lambda u,v:np.stack([u*.5+.5,.5-v*.5],-1),tepi=False); KS.lembar('perisai__kayu_perisai',S,a,v,-TK,TK-.0008,lr)
y=np.linspace(-.190,.190,33); b=ss((.190-np.abs(y))/.075); z=lengkung(0*y,y/H)-TK; balok(KS,'perisai__gagang_perisai',y,.0125-.0030*b,.0110-.0014*b,2.4,(z-.004)*(1-b)+HG*b,nn=14)
simpan('perisai.npy',{n:(x[:4] if n.endswith('__muka_perisai') else x[:3]) for n,x in KS.hasil().items()}); jumlah(KS.hasil())
