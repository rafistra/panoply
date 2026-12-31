# ji: tombak-belati perunggu bergagang lonjong, panjang seluruhnya 2,87 m; y = 0 di ujung kaki gagang, bilah menghadap +z -> ji.npy
from toolkit import *
K=Kaku(); PJ=2.87; RX,RZ=.0130,.0160; YT=PJ-.175; YG=YT-.235      # pangkal mata tombak, tengah bilah
y=np.concatenate([[.0,.006],np.linspace(.07,YT-.004,40),[YT]]); balok(K,'ji__lak',y,np.full(len(y),RX),np.full(len(y),RZ),2.,nn=16)
balok(K,'ji__perunggu',np.array([0,.0015,.004,.055,.0585,.064,.068]),np.array([.0142,.0152,.0156,.0156,.0168,.0168,.0150]),np.array([.0170,.0184,.0188,.0188,.0200,.0200,.0180]),2.,nn=18)
for a,b in((YG-.150,YG-.128),(YG+.052,YG+.070),(YT-.060,YT-.034),(1.02,1.05),(1.42,1.45)):      # lilitan pengikat gagang
    n=int((b-a)/.0030); t=np.linspace(0,1,n*14); f=2*np.pi*n*t; K.pipa('ji__tali_batang',np.stack([(RX+.0008)*np.sin(f),a+(b-a)*t,(RZ+.0008)*np.cos(f)],1),.0017,ns=5)
# mata tombak: soket bersegi enam lalu bilah belah ketupat
s=np.array([-.026,-.024,.030,.052,.060]); balok(K,'ji__perunggu',YT+s,np.array([.0150,.0158,.0138,.0098,.0060]),np.array([.0178,.0186,.0150,.0110,.0070]),2.,nn=16); paku(K,'ji__perunggu',np.array([[.0150,YT-.006,0],[-.0150,YT-.006,0]]),np.array([[1.,0,0],[-1,0,0]]),.0034,.0028)
v=np.linspace(0,1,14); wz=np.interp(v,[0,.10,.28,.62,.90,1],[.007,.0145,.0165,.0135,.0070,.0004]); wx=np.interp(v,[0,.2,.8,1],[.0060,.0056,.0036,.0003]); yb=YT+.050+(.125)*v; cs_=[]
for i in range(len(v)): cs_.append([[wx[i],yb[i],0],[0,yb[i],wz[i]],[-wx[i],yb[i],0],[0,yb[i],-wz[i]]])
S=np.array(cs_)
for j in range(4): G=np.stack([S[:,j],S[:,(j+1)%4]],1); m=kisi(G); c=(G-np.array([0,1,0])*0)*[1,0,1]; K.tambah('ji__perunggu',m if (m[1].reshape(G.shape)*G.mean(1,keepdims=True)*[1,0,1]).sum()>0 else (m[0],-m[1],m[2][:,::-1]))
# ge: bilah ke depan, janggut (hu) turun di sepanjang gagang, tangkai (nei) menembus gagang ke belakang
zg=RZ-.0010; f_=lambda Q:np.stack([np.asarray(Q)[:,2],YG+np.asarray(Q)[:,1],np.asarray(Q)[:,0]],1)
B=[[zg-.010,.030],[zg+.004,.0275],[zg+.040,.0185],[zg+.085,.0165],[zg+.125,.0130],[zg+.148,.0070],[zg+.164,-.0040],[zg+.146,-.0110],[zg+.115,-.0135],[zg+.075,-.0140],[zg+.045,-.0190],[zg+.030,-.0300],[zg+.0225,-.0500],[zg+.0200,-.0950],[zg+.0170,-.0980],[zg-.0020,-.0980],[zg-.0020,-.0300],[zg-.010,-.0300]]
keping(K,'ji__perunggu',B,0.,.0030,f_,.0014); keping(K,'ji__perunggu',B,-.0030,0.,f_,.0) if 0 else keping(K,'ji__perunggu',B[::1],0.,.0030,lambda Q:f_(np.asarray(Q)*[1,1,-1]),.0014)
rg=np.array([[zg+.010,.0055],[zg+.080,.0010],[zg+.150,-.0035]])      # rusuk tengah
for s_ in(1,-1): K.pipa('ji__perunggu',np.stack([0*rg[:,0]+s_*.0028,YG+rg[:,1],rg[:,0]],1),[.0026,.0022,.0010],ns=6)
NE=[[-RZ+.002,.0175],[-RZ+.002,-.0125],[-RZ-.066,-.0160],[-RZ-.073,.0020],[-RZ-.068,.0190]]; [keping(K,'ji__perunggu',NE,0.,.0022,(lambda Q,s_=s_:f_(np.asarray(Q)*[1,1,s_])),.0010) for s_ in(1,-1)]
for yy in(.022,-.022,-.050,-.082):      # tali melewati lubang janggut dan melilit gagang
    n=3; t=np.linspace(0,1,48); f=2*np.pi*n*t; K.pipa('ji__tali_batang',np.stack([(RX+.0012+.0010*np.cos(f)**2)*np.sin(f),YG+yy+.0042*(t-.5)*n*.9,(RZ+.0014)*np.cos(f)+.0042*np.clip(np.cos(f),0,1)**3],1),.0017,ns=5)
o={n:m[:3] for n,m in K.hasil().items()}; simpan('ji.npy',o); jumlah(o); a=np.concatenate([m[0] for m in o.values()]); print('panjang m',np.ptp(a[:,1]).round(3),'bilah cm',round((a[:,2].max()-a[:,2].min())*100,1))
