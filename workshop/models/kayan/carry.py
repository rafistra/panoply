# tombak panjang dan perisai polos berpita rotan -> tombak.npy, perisai.npy
from toolkit import *
K=Kaku(); YP,YU=-1.115,.870; tombak_lengkap(K,YP,YU,.300,.0110,'kayan',lilit=((.700,26),),bentuk=((0,.10,.16,.55,.80,1),(.0070,.0075,.0170,.0215,.0170,.0008)),tebal=.0062); simpan('tombak.npy',{n:x[:3] for n,x in K.hasil().items()}); al=np.concatenate([x[0] for x in K.hasil().values()]); print('tombak cm',round(np.ptp(al[:,1])*100,1))
from shield_shape import *
KS=Kaku(); a=np.r_[np.linspace(-1,-.12,9),-.06,0,.06,np.linspace(.12,1,9)]; v=np.unique(np.r_[np.linspace(-1,1,45),-.739,.739]); lr=lambda Q:0*Q+[0,0,1.]
KS.lembar('perisai__muka_perisai',S,a,v,-.0008,.0010,lr,uv=lambda u,v:np.stack([np.asarray(u)*lebar(np.asarray(v))/.39+.5,.5-np.asarray(v)*.5],-1),tepi=False); KS.lembar('perisai__kayu_perisai',S,a,v,-TK,TK-.0008,lr)
for sg in(1,-1):
    for i in range(8):
        y=sg*(.270+.0335*i); w=float(lebar(y/H)); x=np.linspace(-w,w,61); z=lengkung(x,y/H); p=np.stack([x,y+.0042*np.sin(x*2*np.pi/.052+i*np.pi),z+.0032],1); KS.pipa('perisai__rotan',p,[.0030]*61,ns=5)      # pita rotan bergelombang
        for xs in np.arange(-w+.013,w-.006,.026): KS.pipa('perisai__serat_gelap',np.array([[xs-.004,y-.0055,float(lengkung(xs,y/H))+.0012],[xs,y,float(lengkung(xs,y/H))+.0072],[xs+.004,y+.0055,float(lengkung(xs,y/H))+.0012]]),.0013,ns=4)
        KS.pipa('perisai__rotan',np.array([[-w,y,float(lengkung(w,y/H))+.003],[-w-.003,y,float(lengkung(w,y/H))-.004],[-w+.004,y,float(lengkung(w,y/H))-TK-.002],*[[c,y,float(lengkung(c,y/H))-TK-.0018] for c in np.linspace(-w+.02,w-.02,9)],[w-.004,y,float(lengkung(w,y/H))-TK-.002],[w+.003,y,float(lengkung(w,y/H))-.004],[w,y,float(lengkung(w,y/H))+.003]]),.0024,ns=5)
y=np.linspace(-.115,.115,27); b=ss((.115-np.abs(y))/.034); z=lengkung(0*y,y/H)-TK; balok(KS,'perisai__gagang_perisai',y,.0125-.0025*b,.0112-.0014*b,2.4,(z-.004)*(1-b)+HG*b,nn=14)
for sg in(1,-1): balok(KS,'perisai__gagang_perisai',sg*np.linspace(.098,.160,8),np.interp(np.arange(8),[0,3,7],[.024,.030,.006]),.0090,2.6,-TK-.0085,nn=14)
simpan('perisai.npy',{n:(x[:4] if n.endswith('__muka_perisai') else x[:3]) for n,x in KS.hasil().items()}); jumlah(KS.hasil())
