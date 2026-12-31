# pedang panjang Jerman (ruang sendiri: sumbu gagang = y, bilah ke atas, titik nol di tempat tangan kanan) -> pedang.npy
from toolkit import *
K=Kaku(); YG=.060; LB=.960      # pangkal bilah; bilah 96 cm, seluruhnya kira-kira 127 cm
s=np.r_[np.linspace(0,.80,26),np.linspace(.80,LB,16)[1:]]; t=s/LB; w=np.interp(t,[0,.3,.7,.9,1],[.0245,.0225,.0165,.0115,.0085]); uj=np.clip((t-.93)/.07,0,1); w=w*np.sqrt(np.clip(1-uj**1.7,.0004,1)); tb=np.interp(t,[0,.5,1],[.0036,.0028,.0018])*np.sqrt(np.clip(1-uj**3,.03,1)); u=np.array([-1,-.94,-.45,0,.45,.94,1.]); pr=np.array([.05,.22,.62,1.,.62,.22,.05])
for z in(1,-1): S=np.stack([w[:,None]*u,np.repeat((YG+s)[:,None],7,1),z*tb[:,None]*pr],-1); m=kisi(S); K.tambah('pedang__bilah',m[:3] if m[1][:,2].sum()*z>0 else (m[0],-m[1],m[2][:,::-1]))
# palang tangan lurus yang melebar di ujung
x=np.linspace(-.118,.118,41); r=.0050+.0030*np.exp(-(x/.014)**2)+.0034*(np.abs(x)/.118)**5; K.pipa('pedang__bilah',np.stack([x,0*x+YG-.004-.004*(np.abs(x)/.118)**2,0*x],1),r,ns=10)
for e in(1,-1): K.bola('pedang__bilah',[e*.119,YG-.0082,0],.0085,(1,1,.9),2)
# gagang panjang: dua belahan kulit, lilitan tali di balik kulit, cincin di tengah, buah gagang berbentuk buah ara
YA,YK=YG-.012,-.182; y=np.linspace(YK,YA,46); f=(y-YK)/(YA-YK); hw=.0128+.0022*np.sin(np.pi*np.clip(f,0,1))+.0016*np.exp(-((f-.46)/.05)**2); lil=.00055*np.cos((y-YK)*2*np.pi/.0072)*(f>.50); K.loft('pedang__kulit_gagang',y,0*y,hw+lil,(hw+lil)*.80,18)
for yy,rr in((YA-.0010,.0148),((YA+YK)/2-.008,.0166),(YK+.0015,.0136)): a=np.linspace(0,2*np.pi,25)[:-1]; K.pipa('pedang__bilah',np.stack([rr*np.cos(a),0*a+yy,rr*.82*np.sin(a)],1),.0017,True,ns=6)
bubut(K,'pedang__bilah',YK-np.array([.000,.004,.012,.022,.033,.042,.048,.051,.056,.0575]),[.0125,.0140,.0180,.0222,.0240,.0215,.0155,.0070,.0055,.0004],28)
G=K.hasil(); al=np.concatenate([m[0] for m in G.values()]); print('pedang cm',round((al[:,1].max()-al[:,1].min())*100,1)); simpan('pedang.npy',{n:m[:3] for n,m in G.items()}); jumlah(G)
