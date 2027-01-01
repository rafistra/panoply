# helm sorban beralur tegak dengan pita bersulur, pelindung hidung geser, dan tirai rantai di pipi dan leher -> kepala.npy
from toolkit import *
K=Kaku(); M=Mangkuk(np.array([0,.08,.16,.26,.38,.50,.62,.74,.85,.93,1.]),np.array([0,.022,.044,.076,.110,.142,.172,.198,.218,.232,.242]),np.array([1.,1.005,1.015,1.065,1.105,1.085,.985,.780,.500,.280,.100]),YR=.026,ZC=.002,AX=.1070,AF=.1260,AB=.1250); print('kepala ke helm mm',M.jarak_kepala())
NF=30; S0,S1=.17,.86; dal=lambda s:.0068*np.clip((s-S0)/.05,0,1)**.7*np.clip((S1-s)/.06,0,1)**.7; t=np.linspace(0,2*pi,NF*6+1); alur=lambda t,s:dal(s)*(np.abs(np.cos(t*NF/2))**.55-.45)
F=lambda U,V:M(U,V,alur(U,V)); Nn=lambda U,V:u_(M(U,V,.002)-M(U,V,0.)); relief_(K,'kabuto_mangkuk__baja_helm',F,Nn,t,np.r_[np.linspace(S0-.02,S0+.06,6),np.linspace(S0+.11,S1-.07,8),np.linspace(S1-.04,S1+.02,4)],0.,.0016,uv=False,tepi=(0,0,0,0))
uvb=lambda a,b:lambda U,V:np.stack([U/(2*pi)*2,(b-V)/(b-a)],-1); ta=np.linspace(0,2*pi,97)
K.lembar('kabuto_mangkuk__pita_ukir',M,ta,np.linspace(0,.165,6),.0012,.0018,M.luar,uv=uvb(0,.165)); K.lembar('kabuto_mangkuk__pita_ukir',M,ta,np.linspace(.85,.955,5),.0012,.0018,M.luar,uv=uvb(.85,.955)); K.lembar('kabuto_mangkuk__baja_helm',M,ta,np.linspace(.94,1.,4),0.,.0018,M.luar)
for s,r in((.003,.0026),(.166,.0024),(.849,.0020),(.955,.0018)): K.pipa('kabuto_mangkuk__kuningan',M(ta[:-1],0*ta[:-1]+s,.0030),r,True,ns=6)
K.lembar('kabuto_dalam__kain_dalam',lambda U,V:M(U,V)*np.array([1,1,1.]),np.linspace(0,2*pi,49),np.linspace(.015,.72,12),-.0120,.0060,M.luar)
y1=M.YR+M.H; yy=y1+np.array([-.006,.000,.006,.012,.020,.028,.040,.0420]); rr=np.array([.0150,.0145,.0070,.0085,.0105,.0060,.0026,.0006]); balok(K,'kabuto_mangkuk__kuningan',yy,rr,rr,2.,nn=14)
# pelindung hidung: batang dalam rumah di dahi, ujung atas dan bawah melebar
zf=M.ZC+M.AF+.0060; bb=Kaku(); balok(bb,'kabuto_hidung__baja_helm',np.array([-.046,-.045,-.034,-.012,.030,.080,.090,.1010,.1030]),np.array([.0075,.0110,.0125,.0062,.0052,.0052,.0125,.0120,.0040]),np.array([.0010,.0016,.0018,.0020,.0020,.0020,.0017,.0016,.0010]),2.8,nn=14); balok(bb,'kabuto_hidung__kuningan',np.array([.034,.0345,.0515,.0520]),.0105,.0044,3.,nn=14)
for n_,m in bb.hasil().items(): V=np.array(m[0]); V[:,2]+=zf+.0035+.085*np.clip(V[:,1]-.030,0,1); K.tambah(n_,(V,*m[1:]))
# tirai rantai terbuka di muka
q=np.load(SINI+'luar_zirah.npz'); KZ=Kulit(np.minimum(q['zr'],.2),q['lo'],float(q['h'])); A0=W(47); F_,N_=tirai_bahu(M,A0,.245,KZ,jarak=.0095,pinggang=.020,mekar=.052,jl=.0058,masuk=.0034); us,vs=np.linspace(A0,2*pi-A0,73),np.linspace(0,1,20); relief_(K,'kabuto_tirai__rantai_halus',F_,N_,us,vs,0.,.0034,uv=False)
g=np.concatenate([F_(0*vs+A0,vs),F_(us,0*us+1)[1:],F_(0*vs+us[-1],vs[::-1])[1:]])+np.concatenate([N_(0*vs+A0,vs),N_(us,0*us+1)[1:],N_(0*vs+us[-1],vs[::-1])[1:]])*.0017; K.pipa('kabuto_tirai__kuningan',g,.0024,ns=6)
o=K.hasil(); o={n:(m if 'ukir' in n else m[:3]) for n,m in o.items()}; simpan('kepala.npy',o); jumlah(o)
