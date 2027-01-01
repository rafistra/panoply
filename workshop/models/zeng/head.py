# helm 18 keping kulit berlak: bubungan, dua setengah kubah, pelindung dahi, dua baris gantung masing-masing 7 keping -> kepala.npy
from toolkit import *
K=Kaku(); pi=np.pi; YR,ZC,H,AX,AF,AB=.034,.000,.172,.1080,.1265,.1265; nk=0
def Sh(t,y,o=0.):      # permukaan helm: elipsoid di atas YR, di bawahnya jatuh dan sedikit mekar
    t,y=np.broadcast_arrays(np.asarray(t,float),np.asarray(y,float)); e=np.clip((y-YR)/H,0,.9995); q=np.sqrt(1-e*e); d=np.clip(YR-y,0,1); f=.004*np.sin(np.clip(d/.14,0,1)*pi)*-1+.016*(d/.14)**2; A=np.where(np.cos(t)>0,AF,AB); return np.stack([(AX*q+f+o)*np.sin(t),y,ZC+(A*q+f+o)*np.cos(t)],-1)
NS_=lambda t,y:(lambda t,y:(lambda e:u_(np.stack([np.sin(t)*np.sqrt(1-e*e)/AX,e/H+.02,np.cos(t)*np.sqrt(1-e*e)/AF],-1)))(np.clip((y-YR)/H,0,.9995)))(*np.broadcast_arrays(np.asarray(t,float),np.asarray(y,float)))
def keping_(F,N_,a0,a1,b0,b1,o,na,nb_,teb=.0026,tinggi=.0030,lis=(.10,.10),tonjol=None,nm='kabuto_kubah'):
    global nk
    def oo(a,b): x,y=(a-a0)/(a1-a0),(b-b0)/(b1-b0); d=np.minimum(np.minimum(x,1-x)/lis[0],1)*np.minimum(np.minimum(y,1-y)/lis[1],1); return o+tinggi*(1-(1-np.clip(d,0,1))**2)+(tonjol(x,y) if tonjol else 0)
    u=np.linspace(0,1,na); u=.5-.5*np.cos(pi*u)*(.65+.35*np.abs(np.cos(pi*u))); v=np.linspace(0,1,nb_); v=.5-.5*np.cos(pi*v)*(.65+.35*np.abs(np.cos(pi*v))); relief_(K,nm+'__kulit_keping',F,N_,a0+(a1-a0)*u,b0+(b1-b0)*v,oo,teb); nk+=1
def jahit(nm,F,N_,A,B,da,db,o,mendatar=False):
    G,M_=(F,N_) if not mendatar else ((lambda a,b:F(b,a)),(lambda a,b:N_(b,a))); A,B=np.broadcast_arrays(np.atleast_1d(np.asarray(A,float)),np.atleast_1d(np.asarray(B,float))); lamela(K,nm+'__pita_merah',G,M_,A,np.full(len(A),da),B-db/2,B+db/2,dasar=lambda c,s:o+.0016*(1-np.clip((s-(s[:,:,:1]+s[:,:,-1:])/2)/(db/2+1e-9),-1,1)**2)+0*c,A=0.,V=0.,ol=0.,cembung=.0005,nu=3,nv=4,teb=.0011,ragam=0,uv=False,rusuk=(0,0,1,1))
# lapisan dalam
K.lembar('kabuto_dalam__kain_dalam',lambda t,y:Sh(t,y,-.0035),np.linspace(0,2*pi,49),YR-.004+(H*.985)*np.sin(np.linspace(0,pi/2,13)),0.,.0024,lambda q:(q-[0,YR-.05,ZC])*[1,.4,1])
# dua setengah kubah: dibatasi bidang x = xr di dekat bubungan
xr=.030; yb=YR+.004; ym=YR+H*np.sqrt(1-((xr+.010)/AX)**2)
for sg in(1,-1):
    def FD(a,b,sg=sg): y=yb+(ym-yb)*np.sin(np.clip(b,0,1)*pi/2); q=np.sqrt(1-np.clip((y-YR)/H,0,.9995)**2); t0=np.arcsin(np.clip(xr/(AX*q),0,.97)); return Sh(sg*(t0+(pi-2*t0)*a),y)
    keping_(FD,arah_luar(FD,lambda Q:Q-[0,YR-.03,ZC],.01,.01),0.,1.,0.,1.,.0006,25,13,lis=(.06,.12))
# bubungan: dari dahi lewat puncak ke tengkuk, dengan rusuk memanjang
def FB_(x,w): x,w=np.broadcast_arrays(np.asarray(x,float),np.asarray(w,float)); q=np.sqrt(1-(x/AX)**2); return np.stack([x,YR+.002+H*q*np.sin(w),ZC+np.where(np.cos(w)>0,AF,AB)*q*np.cos(w)],-1)
keping_(FB_,arah_luar(FB_,lambda Q:Q-[0,YR-.03,ZC],.002,.01),-.044,.044,.02,pi-.02,.0040,17,31,lis=(.16,.05),tonjol=lambda x,y:.0100*np.exp(-((x-.5)/.085)**2)*np.clip(np.minimum(y,1-y)/.08,0,1))
# pelindung dahi berbentuk U terbalik
TD=1.13; y1_=lambda t:.072-.016*(np.abs(t)/TD)**2; y0_=lambda t:.018-.052*ss((np.abs(t)-.62)/.30)
FH=lambda t,b:Sh(t,y0_(t)+(y1_(t)-y0_(t))*b); NH=lambda t,b:NS_(t,y0_(t)+(y1_(t)-y0_(t))*b); keping_(FH,NH,-TD,TD,0.,1.,.0062,41,11,lis=(.05,.16))
# dua baris gantung, tujuh keping, dari pipi ke belakang
A0=1.00; lw=(2*pi-2*A0)/7; Cq=A0+lw*(np.arange(7)+.5)
for j,(ya,yb_) in enumerate(((.046,-.036),(-.026,-.102))):
    for i,c in enumerate(Cq): keping_(Sh,NS_,c-lw*.545,c+lw*.545,yb_,ya,(.0040 if i%2==0 else .0070)-(.0040 if j else 0)+(.0026 if not j else 0),11,9,lis=(.12,.14),nm='kabuto_gantung')
print('keping helm',nk); assert nk==18
e=Cq[:-1]+lw/2
for y in(.030,.004,-.022,-.050,-.082): jahit('kabuto_gantung',Sh,NS_,y,e,.0076,.034/.115,.0114 if y>-.03 else .0078,True)
jahit('kabuto_gantung',Sh,NS_,np.repeat(Cq,2)+np.tile([-.14,.14],7),-.031,.070,.026,.0118)
for sg in(1,-1):
    jahit('kabuto_kubah',FB_,arah_luar(FB_,lambda Q:Q-[0,YR-.03,ZC],.002,.01),np.array([.35,.80,1.25,1.89,2.34,2.79]),sg*.040,.055,.026,.0068,True); jahit('kabuto_kubah',Sh,NS_,sg*np.array([.55,.95]),.062,.066,.026,.0086)
jahit('kabuto_gantung',Sh,NS_,Cq,.046,.070,.028,.0096)
# tali dagu sutra
KT=Kulit(np.load(SINI+'medan.npz')['dT'],np.array([-.47,yF-.04,-.40]),.004); pt=np.array([[.084,-.060,.045],[.064,-.098,.064],[.032,-.124,.084],[0,-.130,.090],[-.032,-.124,.084],[-.064,-.098,.064],[-.084,-.060,.045]]); pt=np.vstack([Sh(np.array([A0+.03]),np.array([-.02])),pt,Sh(np.array([-A0-.03]),np.array([-.02]))]); c=Cs(np.arange(9),pt)(np.linspace(0,8,60)); c[4:-4]=KT.tempel(c[4:-4],.0032,4); K.pipa('kabuto_tali__tali_sutra',N.gaussian_filter1d(c,1.5,axis=0,mode='nearest'),.0026,ns=6); p=c[30]; K.bola('kabuto_tali__tali_sutra',p+[0,-.002,.003],.0062,(1.2,1,.9),1)
for sg in(1,-1): K.pipa('kabuto_tali__tali_sutra',np.array([p+[0,-.002,.004],p+[sg*.007,-.018,.010],p+[sg*.010,-.034,.012]]),.0021,ns=5)
o={n:m[:4] if 'keping' in n else m[:3] for n,m in K.hasil().items()}; simpan('kepala.npy',o); jumlah(o)
H_=MANEKIN['manekin'][0]; H_=H_[H_[:,1]>YR]; e_=np.clip((H_[:,1]-YR)/H,0,.9995); print('kepala ke helm mm',round(float((AX*np.sqrt(1-e_*e_)-np.hypot(H_[:,0],(H_[:,2]-ZC)*AX/AF)).min()*1000),1))
