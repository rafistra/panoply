# busur di tangan kanan dan perisai kulit sempit di tangan kiri -> busur.npy, perisai.npy
from toolkit import *
K=Kaku(); LB=1.36; s=np.linspace(-1,1,61); z=.075*(s**2)-.0; w=.0150*(1-.45*np.abs(s)**2.2); t=.0082*(1-.35*np.abs(s)**2)      # bilah melengkung ringan, titik nol di genggaman
balok(K,'tombak__kayu_busur',s*LB/2,w,t,2.4,-z*1.0,nn=12)
for y0 in(-.60,-.58,-.45,.45,.58,.60,-.075,.075): k=y0/(LB/2); a=np.linspace(0,2*np.pi,17)[:-1]; r=1.06; K.pipa('tombak__kuningan',np.stack([.0150*(1-.45*abs(k)**2.2)*r*np.cos(a),0*a+y0,-.075*k**2+.0082*(1-.35*k**2)*1.18*np.sin(a)],1),.0020,True,ns=6)
yb=LB/2-.022; K.pipa('tombak__tali_busur',np.array([[0,-yb-.006,-.070],[0,-yb*.5,-.0755],[0,0,-.0760],[0,yb*.5,-.0755],[0,yb+.006,-.070]]),.0016,ns=6)
for sg in(1,-1): a=np.linspace(0,2*np.pi,15)[:-1]; [K.pipa('tombak__tali_busur',np.stack([.0098*np.cos(a),0*a+sg*(yb+d),-.0715+.0082*np.sin(a)],1),.0017,True,ns=5) for d in(-.004,0,.004)]
simpan('busur.npy',{n:x[:3] for n,x in K.hasil().items()})
from shield_shape import *
KS=Kaku(); a=np.linspace(-1,1,13); v=np.linspace(-1,1,41); lr=lambda Q:0*Q+[0,0,1.]; uv=lambda u,v:np.stack([u*.18+.3,.5-v*.48],-1)
KS.lembar('perisai__kulit',S,a,v,-.0006,.0008,lr,uv=uv,tepi=False); KS.lembar('perisai__kulit',S,a,v,-TK,TK-.0006,lr,uv=uv)
e=np.linspace(0,1,27); b=ss(np.clip(np.sin(np.pi*e)*2.2,0,1)); y=.082*np.cos(np.pi*e); KS.pipa('perisai__tali_pegangan',np.stack([0*e,y,(lengkung(0*y,y/H)-TK-.001)*(1-b)+HG*b],1),.0098,ns=11)
simpan('perisai.npy',{n:(x[:4] if n.endswith('__kulit') else x[:3]) for n,x in KS.hasil().items()}); jumlah(KS.hasil())
