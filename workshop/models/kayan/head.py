# topi rotan bulat dengan puncak berpilin, bulu enggang, dan bulu tipis -> kepala.npy
from toolkit import *
K=Kaku(); q=muat('kain.npy')['rambut__rambut']; hv=np.asarray(q[0]); v=np.asarray(MANEKIN['manekin'][0]); P_=np.vstack([v[v[:,1]>.030],hv[hv[:,1]>.030]]); CZ=-.014; YR=.034; rng=np.random.default_rng(8); ur=lambda x:np.asarray(x,float)
rx=np.abs(P_[P_[:,1]<.075][:,0]).max()+.0065; k=P_[:,1]<.075; rz=max((P_[k][:,2]-CZ).max(),(CZ-P_[k][:,2]).max())+.0065; TOP=P_[:,1].max()+.016; print('topi',round(rx,4),round(rz,4),round(TOP,4))
t=np.linspace(0,1,24); pr=lambda t:np.interp(t,[0,.08,.30,.55,.75,.88,.95,1],[.985,1.,1.,.90,.70,.46,.28,.0]); py=lambda t:YR+(TOP-YR)*np.interp(t,[0,.08,.30,.55,.75,.88,.95,1],[0,.09,.36,.68,.87,.965,.99,1.]); from scipy.interpolate import PchipInterpolator as PI; tk=np.linspace(0,1,60); fr=PI(tk,N.gaussian_filter1d(pr(tk),2,mode='nearest')*(1-ss((tk-.97)/.03))+0); fy=PI(tk,N.gaussian_filter1d(py(tk),2,mode='nearest'))
def S(a,t,o=0.): a,t=np.broadcast_arrays(ur(a),ur(t)); r=fr(t); return np.stack([(rx*r+o)*np.sin(a),fy(t)+o*t,CZ+(rz*r+o)*np.cos(a)],-1)
kv=(np.hypot(P_[:,0]/rx,(P_[:,2]-CZ)/rz)-np.interp(P_[:,1],fy(tk),fr(tk))).max(); print('tembus (negatif = aman)',round(float(kv),3)); a=np.linspace(0,2*np.pi,97); luar=lambda Q:Q-np.array([0,.04,CZ])
K.lembar('kabuto_topi__topi_rotan',S,a,np.r_[np.linspace(0,.94,24),.97,.995],0.,.0042,luar,uv=lambda a,t:np.stack([ur(a)/(2*np.pi)*3,ur(t)*1.0],-1),tepi=False); utas(K,'kabuto_topi__rotan',S(a[:-1],.004,.0022),.0046,pilin=.020,n=3,ns=6,tutup=True)
yT=float(fy(.96)); bubut(K,'kabuto_topi__rotan',yT+np.array([-.004,.006,.014,.020,.030,.036,.044,.050]),[.030,.026,.017,.0125,.0125,.0095,.0055,.0005],16,T=np.array([0,0,CZ]))
for j in range(3): e=np.linspace(0,1,40); K.pipa('kabuto_topi__rotan',np.stack([np.interp(e,[0,.4,1],[.030,.0165,.0105])*np.cos(e*8+j*2.1),yT+.002+.032*e,CZ+np.interp(e,[0,.4,1],[.030,.0165,.0105])*np.sin(e*8+j*2.1)],1),.0026,ns=5)
# lima bulu enggang putih berpita hitam, menyebar ke belakang dan samping, dan dua bulu tipis
B0=np.array([0,yT+.012,CZ-.010]); Bn=('kabuto_bulu__bulu_putih','kabuto_bulu__bulu_hitam','kabuto_bulu__bulu_putih')
for x,z,L in((-.85,-.35,.24),(-.42,-.50,.26),(.02,-.55,.27),(.45,-.48,.26),(.88,-.30,.24)):
    d0=u_([x,1.,z]); d1=u_([x*1.35,.72,z*1.5]); b=B0+np.array([x*.014,-.004*abs(x),0]); bulu(K,Bn,b,d0,d1,L,.0215,17,((0,.42),(.42,.70),(.70,1)),6); K.pipa('kabuto_bulu__tangkai',np.array([b-u_(d0)*.012,b+d0*.05,b+d0*.10]),[.0026,.0020,.0014],ns=5)
for x in(-.16,.24): bulu(K,'kabuto_bulu__bulu_tipis',B0,u_([x,1.,-.2]),u_([x*2,.55,-.95]),.31,.0085,17)
o={n:(m_ if n.endswith('__topi_rotan') else m_[:3]) for n,m_ in K.hasil().items()}; simpan('kepala.npy',o); jumlah(o)
