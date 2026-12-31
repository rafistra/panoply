# tombak bermata daun kecil dan perisai tinggi melengkung dengan ujung bawah seperti kait -> tombak.npy, perisai.npy
from toolkit import *
K=Kaku(); YP,YU=-1.115,.700; tombak_lengkap(K,YP,YU,.200,.0105,'champa',lilit=((.640,7),),bentuk=((0,.14,.24,.44,.80,1),(.0060,.0062,.0130,.0190,.0120,.0006)),tebal=.0058); simpan('tombak.npy',{n:x[:3] for n,x in K.hasil().items()}); al=np.concatenate([x[0] for x in K.hasil().values()]); print('tombak cm',round(np.ptp(al[:,1])*100,1))
from shield_shape import *
KS=Kaku(); a=np.linspace(-1,1,29); v=np.linspace(-1,1,71); lr=lambda Q:0*Q+[0,0,1.]
KS.lembar('perisai__muka_perisai',S,a,v,-.0008,.0010,lr,uv=lambda u,v:np.stack([u*.5+.5,.5-v*.5],-1),tepi=False); KS.lembar('perisai__kayu_dalam',S,a,v,-TK,TK-.0010,lr)
u=np.linspace(-1,1,21)[1:-1]; kl=np.concatenate([S(0*v-1,v),S(u,0*u+1),S(0*v+1,v)[::-1],S(-u,0*u-1)]); KS.pipa('perisai__tepi_perisai',kl-[0,0,TK/2],.0062,True,ns=8)
i=.80; w=np.linspace(-.93,.93,61); uu=np.linspace(-i,i,15)[1:-1]; kd=np.concatenate([S(0*w-i,w),S(uu,0*uu+.93),S(0*w+i,w)[::-1],S(-uu,0*uu-.93)]); KS.pipa('perisai__tepi_perisai',kd+[0,0,.0008],.0030,True,ns=6)      # garis tepi kedua
e=np.linspace(0,1,27); b=ss(np.clip(np.sin(np.pi*e)*2.2,0,1)); y=.082*np.cos(np.pi*e); KS.pipa('perisai__tali_pegangan',np.stack([0*e,y,(S(0*e,y/H)[:,2]-TK-.001)*(1-b)+HG*b],1),.0098,ns=11)
simpan('perisai.npy',{n:(x[:4] if n.endswith('__muka_perisai') else x[:3]) for n,x in KS.hasil().items()}); jumlah(KS.hasil())
