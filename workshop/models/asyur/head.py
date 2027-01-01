# helm runcing satu lembar besi dengan pita perunggu bertatah dan pelindung telinga -> kepala.npy
from toolkit import *
K=Kaku(); M=Mangkuk(np.array([0,.10,.22,.34,.46,.58,.70,.80,.90,.97,1.]),np.array([0,.028,.060,.094,.128,.160,.194,.224,.258,.287,.300]),np.array([1.,1.005,.985,.935,.850,.725,.555,.400,.235,.110,.030]),YR=.026,ZC=.002,AX=.1050,AF=.1230,AB=.1225); print('kepala ke helm mm',M.jarak_kepala())
a=np.linspace(0,2*pi,97); s=np.linspace(0,1,40); K.lembar('kabuto_mangkuk__besi_helm',M,a,s,0.,.0016,M.luar); K.lembar('kabuto_dalam__kulit_dalam',M,np.linspace(0,2*pi,49),np.linspace(.015,.90,14),-.0048,.0036,M.luar)
y1=M.YR+M.H; K.bola('kabuto_mangkuk__besi_helm',[0,y1+.001,M.ZC],.0048,(1,1.5,1),1)
def pita(s0,s1,o=.0017,nm='kabuto_hiasan__perunggu',t=.0008,a=a): K.lembar(nm,M,a,np.linspace(s0,s1,4),o,t,M.luar)
# tatahan perunggu: tiga garis tipis di tepi bawah dan dua garis di bagian tengah
for s0 in(.020,.052,.084,.330,.352): pita(s0-.007,s0+.007)
K.pipa('kabuto_mangkuk__besi_helm',M(a[:-1],.0,.0008),.0022,True,ns=6)
# pelindung telinga: lempeng besi membulat, menggantung di engsel kulit
TC=W(88); HB=W(27); y0,y1_=.030,-.062
def Tl(t,y): t,y=np.broadcast_arrays(np.asarray(t,float),np.asarray(y,float)); d=np.clip(M.YR-y,-.01,1); f=.0030+.0020*np.sin(np.clip(d/.09,0,1)*pi)-.010*(d/.09)**2; A=np.where(np.cos(t)>0,M.AF,M.AB); return np.stack([(M.AX+f)*np.sin(t),y,M.ZC+(A+f)*np.cos(t)],-1)
NT=lambda t,y:(lambda t:u_(np.stack([np.sin(t)*1.15,0*t,np.cos(t)],-1)))(np.broadcast_arrays(np.asarray(t,float),np.asarray(y,float))[0])
for sg in(1,-1):
    wd=lambda v:np.where(v<.45,1.,np.sqrt(np.clip(1-((v-.45)/.56)**2,0,1))); F=lambda a_,v,sg=sg:Tl(sg*(TC+HB*wd(v)*a_),y0+(y1_-y0)*v); Nn=lambda a_,v,sg=sg:NT(sg*(TC+HB*wd(v)*a_),y0+(y1_-y0)*v)
    us,vs=np.linspace(-1,1,17),np.linspace(0,.995,16); relief_(K,'kabuto_telinga__besi_helm',F,Nn,us,vs,.0030,.0015); relief_(K,'kabuto_telinga__kulit_dalam',F,Nn,us*.97,vs*.98,.0006,.0024)
    v=np.linspace(.0,1,24); g=np.concatenate([di_permukaan(F,Nn,0*v-1,v*.995,.0040),di_permukaan(F,Nn,0*v+1,v[::-1]*.995,.0040)[1:]]); K.pipa('kabuto_telinga__perunggu',N.gaussian_filter1d(g,.8,axis=0,mode='nearest'),.0019,ns=6)
    for u in(-.62,0,.62): p=di_permukaan(F,Nn,np.array([u]),np.array([.10]),.0045); paku(K,'kabuto_telinga__perunggu',p,Nn(np.array([u]),np.array([.10])),.0036,.0020)
# tali dagu kulit
KT=Kulit(np.load(SINI+'medan.npz')['dT'],np.array([-.47,yF-.04,-.40]),.004); u0=W(74); pt=np.vstack([Tl(np.array([u0]),np.array([-.048]))+[0,0,0],[[.078,-.085,.036],[.056,-.114,.058],[.028,-.130,.078],[0,-.134,.085],[-.028,-.130,.078],[-.056,-.114,.058],[-.078,-.085,.036]],Tl(np.array([-u0]),np.array([-.048]))]); c=Cs(np.arange(9),pt)(np.linspace(0,8,60)); c[3:-3]=KT.tempel(c[3:-3],.0032,4); K.pipa('kabuto_tali__kulit_tepi',N.gaussian_filter1d(c,1.5,axis=0,mode='nearest'),.0028,ns=6)
o={n:m[:3] for n,m in K.hasil().items()}; simpan('kepala.npy',o); jumlah(o)
