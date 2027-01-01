# helm tembaga setengah bola berpenutup telinga membulat, tali dagu -> kepala.npy
from toolkit import *
K=Kaku(); M=Mangkuk(np.array([0,.12,.25,.38,.50,.62,.74,.85,.93,1.]),np.array([0,.022,.046,.069,.089,.105,.118,.127,.1315,.133]),np.array([1.,1.01,.995,.945,.860,.745,.595,.400,.220,.030]),YR=.030,ZC=.002,AX=.1020,AF=.1210,AB=.1210); print('kepala ke helm mm',M.jarak_kepala())
a=np.linspace(0,2*pi,97); K.lembar('kabuto_mangkuk__tembaga_helm',M,a,np.linspace(0,1,34),0.,.0014,M.luar); K.lembar('kabuto_dalam__kulit_dalam',M,np.linspace(0,2*pi,49),np.linspace(.012,.93,15),-.0046,.0034,M.luar)
# tepi bawah: pendek di dahi, membulat turun di telinga, rendah di tengkuk
def turun(t): t=np.abs((np.asarray(t,float)+pi)%(2*pi)-pi); g=np.degrees(t); return np.interp(g,[0,40,52,60,68,78,90,102,112,122,135,180],[.004,.004,.016,.046,.078,.100,.108,.102,.088,.074,.068,.066])
def Tl(t,y): t,y=np.broadcast_arrays(np.asarray(t,float),np.asarray(y,float)); d=np.clip(M.YR-y,0,1); f=.0016*np.sin(np.clip(d/.11,0,1)*pi)-.008*(d/.11)**2; A=np.where(np.cos(t)>0,M.AF,M.AB); return np.stack([(M.AX+f)*np.sin(t),y,M.ZC+(A+f)*np.cos(t)],-1)
NT=lambda t,y:(lambda t:u_(np.stack([np.sin(t)*1.15,0*t,np.cos(t)],-1)))(np.broadcast_arrays(np.asarray(t,float),np.asarray(y,float))[0])
td=N.gaussian_filter1d(turun(np.linspace(-pi,pi,721)),7,mode='wrap'); D=lambda t:np.interp((np.asarray(t,float)+pi)%(2*pi)-pi,np.linspace(-pi,pi,721),td)
F=lambda t,v:Tl(t,M.YR+.0004-D(t)*v); Nn=lambda t,v:NT(t,0*np.asarray(v,float)); t=np.linspace(-pi,pi,181); relief_(K,'kabuto_mangkuk__tembaga_helm',F,Nn,t,np.linspace(0,1,16),.0008,.0014); relief_(K,'kabuto_dalam__kulit_dalam',F,Nn,t,np.linspace(0,.97,12),-.0034,.0024)
K.pipa('kabuto_mangkuk__tembaga_helm',N.gaussian_filter1d(di_permukaan(F,Nn,t[:-1],0*t[:-1]+1.,.0002),1.,axis=0,mode='wrap'),.0022,True,ns=7)
for sg in(1,-1): paku(K,'kabuto_mangkuk__tembaga_helm',Tl(np.array([sg*W(84)]),np.array([-.060]))+NT(np.array([sg*W(84)]),np.array([0.]))*.0010,NT(np.array([sg*W(84)]),np.array([0.])),.0042,.0022)
KT=Kulit(np.load(SINI+'medan.npz')['dT'],np.array([-.47,yF-.04,-.40]),.004); q0=Tl(np.array([W(82),-W(82)]),np.array([-.068,-.068]))*[.985,1,1]; pt=np.array([q0[0],[.066,-.106,.046],[.036,-.128,.074],[0,-.134,.085],[-.036,-.128,.074],[-.066,-.106,.046],q0[1]]); c=Cs(np.arange(7),pt)(np.linspace(0,6,50)); c[3:-3]=KT.tempel(c[3:-3],.0032,4); K.pipa('kabuto_tali__kulit_lis',N.gaussian_filter1d(c,1.5,axis=0,mode='nearest'),.0032,ns=6)
o={n:m[:3] for n,m in K.hasil().items()}; simpan('kepala.npy',o); jumlah(o)
