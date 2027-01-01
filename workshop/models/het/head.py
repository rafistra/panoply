# helm Sapinuwa: kerucut perunggu 33 cm dari satu lembar berkampuh, tepi belakang lebih rendah, pelindung pipi dan tengkuk, pita bulu kuda -> kepala.npy
from toolkit import *
K=Kaku(); M=Mangkuk(np.array([0,.10,.22,.34,.46,.58,.70,.80,.90,.97,1.]),np.array([0,.028,.062,.097,.132,.166,.200,.229,.260,.283,.292]),np.array([1.,1.01,1.00,.965,.880,.750,.580,.425,.255,.120,.045]),YR=.026,ZC=.002,AX=.1050,AF=.1240,AB=.1240); print('kepala ke helm mm',M.jarak_kepala())
a=np.linspace(0,2*pi,97); s=np.linspace(0,1,40); K.lembar('kabuto_mangkuk__perunggu_helm',M,a,s,0.,.0015,M.luar); K.lembar('kabuto_dalam__kulit_dalam',M,np.linspace(0,2*pi,49),np.linspace(.012,.92,16),-.0050,.0036,M.luar)
y1=M.YR+M.H; K.bola('kabuto_mangkuk__perunggu_helm',[0,y1,M.ZC],.0068,(1,1.5,1),2); K.pipa('kabuto_mangkuk__perunggu_helm',M(a[:-1],.0,.0008),.0026,True,ns=7)
# kampuh tegak di belakang dan alis timbul di atas mata
v=np.linspace(.01,.97,60); K.pipa('kabuto_mangkuk__perunggu_helm',M(0*v+pi,v,.0016),.0019,ns=6); [paku(K,'kabuto_mangkuk__perunggu_helm',M(0*v[::6]+pi+sg*.055,v[::6],.0015),u_(M(0*v[::6]+pi+sg*.055,v[::6],.01)-M(0*v[::6]+pi+sg*.055,v[::6],0.)),.0026,.0014) for sg in(1,-1)]
for sg in(1,-1): t=np.linspace(W(6),W(52),24); u=(t-W(6))/W(46); K.pipa('kabuto_mangkuk__perunggu_helm',M(sg*t,.045+.060*np.sin(pi*u),.0014),.0026*np.clip(np.minimum(u,1-u)/.10,.45,1),ns=7)
def Tl(t,y,keluar=0.): t,y=np.broadcast_arrays(np.asarray(t,float),np.asarray(y,float)); d=np.clip(M.YR-y,-.01,1); f=.0034+.0020*np.sin(np.clip(d/.11,0,1)*pi)-.010*(d/.11)**2+keluar*(np.maximum(d,0)/.10)**1.6; A=np.where(np.cos(t)>0,M.AF,M.AB); return np.stack([(M.AX+f)*np.sin(t),y,M.ZC+(A+f)*np.cos(t)],-1)
NT=lambda t,y:(lambda t:u_(np.stack([np.sin(t)*1.15,0*t,np.cos(t)],-1)))(np.broadcast_arrays(np.asarray(t,float),np.asarray(y,float))[0])
def lempeng(nm,tc,hb,y0,y1_,wd,keluar=0.,us=21,vs=18):
    F=lambda a_,v:Tl(tc+hb*wd(v)*a_,y0+(y1_-y0)*v,keluar); Nn=lambda a_,v:NT(tc+hb*wd(v)*a_,y0+(y1_-y0)*v); u=np.linspace(-1,1,us); v=np.linspace(0,.995,vs); relief_(K,f'{nm}__perunggu_helm',F,Nn,u,v,.0030,.0013); relief_(K,f'{nm}__kulit_dalam',F,Nn,u*.97,v*.98,.0006,.0024)
    v=np.linspace(0,1,26); g=np.concatenate([di_permukaan(F,Nn,0*v-1,v*.995,.0038),di_permukaan(F,Nn,u,0*u+.995,.0038)[1:],di_permukaan(F,Nn,0*v+1,v[::-1]*.995,.0038)[1:]]); K.pipa(f'{nm}__perunggu_helm',N.gaussian_filter1d(g,.8,axis=0,mode='nearest'),.0021,ns=6)
    for q in np.linspace(-.75,.75,3 if hb<.6 else 6): p=di_permukaan(F,Nn,np.array([q]),np.array([.10]),.0042); paku(K,f'{nm}__perunggu_helm',p,Nn(np.array([q]),np.array([.10])),.0036,.0020)
for sg in(1,-1): lempeng('kabuto_pipi',sg*W(68),W(29),.034,-.082,lambda v:np.where(v<.40,1.-.10*v/.4,.90*np.sqrt(np.clip(1-((v-.40)/.62)**2,0,1))))
lempeng('kabuto_tengkuk',pi,W(68),.034,-.098,lambda v:1.-.10*v,keluar=.016,us=41)
# pita dari puncak ke punggung
v=np.linspace(0,1,70); c=Cs([0,.12,.35,.62,1.],[[0,y1+.002,M.ZC-.004],[0,y1-.018,-.050],[0,y1-.120,-.118],[0,-.035,-.166],[0,-.250,-.176]])(v); nb=u_(np.cross([1.,0,0],np.gradient(c,axis=0))); nb=nb*np.sign((nb*[0,.2,-1]).sum(-1,keepdims=True)+1e-9); wd=np.interp(v,[0,.1,.9,1.],[.010,.022,.026,.024]); f_=[]
for o_,sg in((.0011,1),(-.0011,-1)): G=np.stack([c+np.array([x,0,0])*wd[:,None]+nb*(o_+.0015*np.sin(v*22+x*1.2))[:,None] for x in np.linspace(-.5,.5,6)],1); m=kisi(G); K.tambah('kabuto_pita__wol_lis',m[:3] if (m[1]*np.repeat(nb*sg,6,0)).sum()>0 else (m[0],-m[1],m[2][:,::-1]))
for x in np.linspace(-.5,.5,9): K.pipa('kabuto_pita__wol_lis',np.array([c[-1]+[x*wd[-1],0,0],c[-1]+[x*wd[-1]*1.1,-.020,.001],c[-1]+[x*wd[-1]*1.2,-.040,.000]]),.0017,ns=5)
KT=Kulit(np.load(SINI+'medan.npz')['dT'],np.array([-.47,yF-.04,-.40]),.004); q0=Tl(np.array([W(62),-W(62)]),np.array([-.070,-.070])); pt=np.array([q0[0],[.064,-.110,.050],[.034,-.130,.076],[0,-.135,.085],[-.034,-.130,.076],[-.064,-.110,.050],q0[1]]); c=Cs(np.arange(7),pt)(np.linspace(0,6,50)); c[3:-3]=KT.tempel(c[3:-3],.0032,4); K.pipa('kabuto_pipi__kulit_tepi',N.gaussian_filter1d(c,1.5,axis=0,mode='nearest'),.0028,ns=6)
o={n:m[:3] for n,m in K.hasil().items()}; simpan('kepala.npy',o); jumlah(o)
