# hiasan kepala: topi kulit, pita bermotif, mahkota bilah tegak yang melebar ke atas, penutup tengkuk, tali dagu -> kepala.npy
from toolkit import *
K=Kaku(); M=Mangkuk(np.array([0,.12,.25,.38,.50,.62,.74,.85,.93,1.]),np.array([0,.022,.046,.066,.083,.097,.108,.116,.120,.122]),np.array([1.,1.,.980,.925,.835,.715,.560,.375,.205,.030]),YR=.024,ZC=.002,AX=.1010,AF=.1200,AB=.1200); print('kepala ke topi mm',M.jarak_kepala())
K.lembar('kabuto_topi__kulit_topi',M,np.linspace(0,2*pi,97),np.linspace(0,1,24),0.,.0026,M.luar); K.lembar('kabuto_topi__wol_dalam',M,np.linspace(0,2*pi,49),np.linspace(.012,.93,15),-.0052,.0028,M.luar)
E=lambda t,y,o:np.stack(np.broadcast_arrays((M.AX+o)*np.sin(t),y,M.ZC+(M.AF+o)*np.cos(t)),-1); NE=lambda t:u_(np.stack([np.sin(t)*1.18,0*t,np.cos(t)],-1)); a=np.linspace(0,2*pi,181)
# pita 6 cm: dua bis, sebaris kenop, dan pola berkelok di antaranya
def pita(u,v): u,v=np.broadcast_arrays(u,v); return E(u,.020+.060*v,.0050+.0012*np.sin(v*pi))
K.lembar('kabuto_pita__kulit_pita',pita,a,np.linspace(0,1,9),0.,.0030,lambda Q:(Q-[0,0,M.ZC])*[1,0,1])
for y,r in((.0215,.0028),(.0385,.0019),(.0610,.0019),(.0785,.0028)): K.pipa('kabuto_pita__perunggu',E(a[:-1],y,.0094),r,True,ns=6)
t=(np.arange(38)+.5)/38*2*pi; paku(K,'kabuto_pita__perunggu',E(t,.0300,.0090),NE(t),.0050,.0026)
m=46; t=np.arange(2*m)/(2*m)*2*pi; K.pipa('kabuto_pita__wol_merah',E(t,.0498+.0068*(-1.)**np.arange(2*m),.0098),.0017,True,ns=5); t=(np.arange(2*38)+.5)/(2*38)*2*pi; paku(K,'kabuto_pita__perunggu',E(t,.0697,.0090),NE(t),.0036,.0018)
# mahkota: dua lapis bilah tipis berselang-seling
nb=54; g=np.random.default_rng(4); y0=.072; TG=.158
for l,(o0,dt,tt) in enumerate(((.0036,0,TG-.006),(.0006,.5,TG))):
    for i in range(nb):
        t0=(i+dt)/nb*2*pi; H=tt*(1+g.normal(0,.008)); s=np.linspace(0,1,8); lebar=(.0052+.0022*s)*np.clip((1-s)/.05,.35,1); off=o0+.006*s+.034*s**2.2; c=E(t0+0*s,y0+H*s,off); n=NE(np.array(t0)); x=np.cross([0,1.,0],n); ku=np.array([-1.,0,1.]); S=c[:,None]+x*(lebar[:,None]*ku)[...,None]+n*(.0013*(1-ku**2))[None,:,None]; u_n=u_(n+np.array([0,-.25,0]))
        d=.0015; Q=np.concatenate([S,S[:,::-1]-n*d],1); q=kisi(np.concatenate([Q,Q[:,:1]],1)); ct=np.repeat(Q.mean(1),7,0); K.tambah('kabuto_mahkota__bilah_'+('luar' if l==0 else 'dalam'),q[:3] if (q[1]*(q[0]-ct)).sum()>0 else (q[0],-q[1],q[2][:,::-1]))
K.pipa('kabuto_mahkota__kulit_pita',E(a[:-1],.155,.0036+.006*.53+.034*.53**2.2+.0016),.0016,True,ns=5)
# penutup tengkuk dari telinga ke telinga dan tali dagu
FT,NT=M.tirai(mekar=(.006,.020),masuk=.0010,turun=.012); tt=np.linspace(W(84),W(276),80); L=lambda t:.118-.028*np.clip((np.abs(np.abs(np.asarray(t)-pi))-W(55))/W(41),0,1)**2; FL=lambda t,v:FT(t,-np.asarray(v)*L(t)); NL=lambda t,v:NT(t,-np.asarray(v)*L(t)); relief_(K,'kabuto_tengkuk__kulit_topi',FL,NL,tt,np.linspace(0,1,16),.0004,.0030)
z=np.linspace(0,1,14); b=np.concatenate([FL(tt[:1]+0*z,z),FL(tt,0*tt+1.)[1:-1],FL(tt[-1:]+0*z,z[::-1])]); K.pipa('kabuto_tengkuk__kulit_pita',b,.0030,ns=6)
for r_ in(.33,.66): K.pipa('kabuto_tengkuk__kulit_pita',FL(tt[2:-2],0*tt[2:-2]+r_)+NL(tt[2:-2],0*tt[2:-2]+r_)*.0008,.0014,ns=4)
KT=Kulit(np.load(SINI+'medan.npz')['dT'],np.array([-.47,yF-.04,-.40]),.004); q0=np.stack([FL(tt[2],.45),FL(tt[-3],.45)])*[.98,1,1]; q0=q0 if q0[0,0]>0 else q0[::-1]; pt=np.array([q0[0],[.070,-.100,.040],[.037,-.128,.072],[0,-.134,.085],[-.037,-.128,.072],[-.070,-.100,.040],q0[1]]); c=Cs(np.arange(7),pt)(np.linspace(0,6,50)); c[3:-3]=KT.tempel(c[3:-3],.0036,4); K.pipa('kabuto_tali__kulit_pita',N.gaussian_filter1d(c,1.5,axis=0,mode='nearest'),.0034,ns=6)
o={n:m[:3] for n,m in K.hasil().items()}; simpan('kepala.npy',o); jumlah(o)
