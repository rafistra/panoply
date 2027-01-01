# helm kulit tebal berusuk dengan pita tepi dan penutup tengkuk -> kepala.npy
from toolkit import *
K=Kaku(); M=Mangkuk(np.array([0,.12,.25,.38,.50,.62,.74,.85,.93,1.]),np.array([0,.022,.046,.070,.091,.109,.124,.136,.142,.145]),np.array([1.,1.,.980,.925,.835,.715,.560,.375,.205,.030]),YR=.030,ZC=.002,AX=.1010,AF=.1200,AB=.1200); print('kepala ke helm mm',M.jarak_kepala())
t=np.linspace(0,2*pi,241); s=np.linspace(0,1,40); nr=18
def F(t,v,o=0.): t,v=np.broadcast_arrays(np.asarray(t,float),np.asarray(v,float)); g=.0032*np.abs(np.cos(t*nr/2))**.6*np.clip((1-v)/.25,0,1)*np.clip(v/.10,0,1); return M(t,v,g+o)
K.lembar('kabuto_mangkuk__kulit_helm',F,t,s,0.,.0030,M.luar); K.lembar('kabuto_dalam__wol_dalam',M,np.linspace(0,2*pi,49),np.linspace(.012,.93,15),-.0060,.0030,M.luar)
for i in range(nr): a=(2*i+1)*pi/nr; v=np.linspace(.10,.93,26); K.pipa('kabuto_mangkuk__kulit_lis',M(a+0*v,v,.0016),.0013,ns=4)
K.bola('kabuto_mangkuk__kulit_lis',[0,.030+.1455,.002],.0125,(1,.42,1),2)
a=np.linspace(0,2*pi,121); pita_=lambda u,v:M(u,v,.0044+.0012*np.cos(np.clip(v/.16,0,1)*2*pi)*-1); K.lembar('kabuto_pita__kulit_lis',pita_,a,np.linspace(-.02,.16,9),0.,.0030,M.luar)
# penutup tengkuk: kulit lentur dari telinga ke telinga, jatuh sampai pangkal leher
FT,NT=M.tirai(mekar=(.004,.030),masuk=.0010,turun=.010); tt=np.linspace(W(74),W(286),90); L=lambda t:.128-.030*np.clip((np.abs(np.abs(np.asarray(t)-pi))-W(62))/W(44),0,1)**2
FL=lambda t,v:FT(t,-np.asarray(v)*L(t)); NL=lambda t,v:NT(t,-np.asarray(v)*L(t)); relief_(K,'kabuto_tengkuk__kulit_helm',FL,NL,tt,np.linspace(0,1,18),.0004,.0030)
b=np.concatenate([FL(tt[:1]+0*np.linspace(0,1,14),np.linspace(0,1,14)),FL(tt,0*tt+1.)[1:-1],FL(tt[-1:]+0*np.linspace(0,1,14),np.linspace(1,0,14))]); K.pipa('kabuto_tengkuk__kulit_lis',b,.0030,ns=6)
for r_ in(.33,.66): K.pipa('kabuto_tengkuk__kulit_lis',FL(tt[2:-2],0*tt[2:-2]+r_)+NL(tt[2:-2],0*tt[2:-2]+r_)*.0008,.0013,ns=4)
KT=Kulit(np.load(SINI+'medan.npz')['dT'],np.array([-.47,yF-.04,-.40]),.004); q0=np.stack([FL(tt[3],.30),FL(tt[-4],.30)])*[.98,1,1]; q0=q0 if q0[0,0]>0 else q0[::-1]; pt=np.array([q0[0],[.070,-.100,.040],[.037,-.128,.072],[0,-.134,.085],[-.037,-.128,.072],[-.070,-.100,.040],q0[1]]); c=Cs(np.arange(7),pt)(np.linspace(0,6,50)); c[3:-3]=KT.tempel(c[3:-3],.0032,4); K.pipa('kabuto_tali__kulit_lis',N.gaussian_filter1d(c,1.5,axis=0,mode='nearest'),.0030,ns=6)
o={n:m[:3] for n,m in K.hasil().items()}; simpan('kepala.npy',o); jumlah(o)
