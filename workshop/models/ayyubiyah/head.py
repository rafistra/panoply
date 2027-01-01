# helm besi membulat dari dua belahan, pita dahi berlapis emas, pelindung hidung, dan tudung rantai yang terbuka di muka -> kepala.npy
from toolkit import *
K=Kaku(); M=Mangkuk(np.array([0,.10,.22,.34,.46,.58,.70,.80,.90,.97,1.]),np.array([0,.019,.042,.066,.089,.111,.132,.149,.164,.173,.1765]),np.array([1.,1.006,.998,.970,.915,.830,.705,.560,.365,.170,.030]),YR=.032,ZC=.002,AX=.1060,AF=.1250,AB=.1240); print('kepala ke helm mm',M.jarak_kepala())
for a0 in(-pi/2,pi/2): K.lembar('kabuto_mangkuk__besi_helm',M,np.linspace(a0,a0+pi,49),np.linspace(0,1,34),0.,.0018,M.luar)
K.lembar('kabuto_dalam__kain_dalam',M,np.linspace(0,2*pi,49),np.linspace(.015,.90,14),-.0048,.0032,M.luar)
# sambungan kedua belahan: pita sempit dari sisi ke sisi dengan paku
v=np.r_[np.linspace(.04,.985,36),np.linspace(.985,.04,36)[1:]]; tt=np.r_[np.full(36,pi/2),np.full(35,-pi/2)]; p=N.gaussian_filter1d(M(tt,v,.0018),1.2,axis=0,mode='nearest'); T_=u_(np.gradient(p,axis=0)); Z_=np.array([0,0,1.]); Nn=u_(np.cross(T_,Z_)); Nn*=np.sign((Nn*(p-[0,.05,0])).sum(1))[:,None]; w_=.010; x=np.linspace(-1,1,5); G=np.stack([p+Z_*(w_*a)+Nn*(.0016-(w_*a)**2*3.) for a in x],1); m=kisi(G); K.tambah('kabuto_pita__kuningan',m[:3] if (m[1].reshape(G.shape)*Nn[:,None]).sum()>0 else (m[0],-m[1],m[2][:,::-1]))
for a in(-1,1): K.pipa('kabuto_pita__kuningan',p+Z_*(w_*a)+Nn*(.0006),.0015,ns=5)
i=np.linspace(5,len(p)-6,19).round().astype(int); paku(K,'kabuto_pita__kuningan',p[i]+Nn[i]*.0016,Nn[i],.0036,.0024)
y1=M.YR+M.H; balok(K,'kabuto_pita__kuningan',y1+np.array([-.004,.001,.005,.008,.020,.028,.030]),np.array([.018,.0175,.0100,.0060,.0068,.0040,.0008]),np.array([.018,.0175,.0100,.0060,.0068,.0040,.0008]),2.,nn=16)
# pita dahi dan pelindung hidung
t=np.linspace(0,2*pi,97); K.lembar('kabuto_pita__kuningan',M,t,np.linspace(.0,.145,5),.0018,.0016,M.luar); [K.pipa('kabuto_pita__kuningan',M(t[:-1],0*t[:-1]+s,.0036),.0018,True,ns=6) for s in(.004,.143)]
L_=lambda t_,s_,o:M(t_,0*t_+s_,o); a=(np.arange(26)+.5)/26*2*pi; paku(K,'kabuto_pita__kuningan',L_(a,.073,.0034),u_(L_(a,.073,.004)-L_(a,.073,0)),.0046,.0026)
y=np.array([-.040,-.039,-.030,-.005,.020,.034,.058,.060]); bb=Kaku(); balok(bb,'kabuto_hidung__besi_helm',y,np.array([.0100,.0125,.0135,.0110,.0100,.0130,.0150,.0140]),np.array([.0010,.0016,.0018,.0018,.0018,.0018,.0016,.0010]),3.,nn=16)
for n_,m in bb.hasil().items():
    V=np.array(m[0]); V[:,2]+=M.ZC+M.AF+.0052-np.abs(V[:,0])**2*9-.060*np.clip(V[:,1]-.045,0,1)+.06*np.clip(.010-V[:,1],0,1); K.tambah(n_,(V,*m[1:]))
paku(K,'kabuto_hidung__besi_helm',np.array([[x_,.046,M.ZC+M.AF+.0066] for x_ in(-.006,.006)]),np.tile([0,0,1.],(2,1)),.0034,.0022)
q=np.load(SINI+'luar_zirah.npz'); KZ=Kulit(np.minimum(q['zr'],.2),q['lo'],float(q['h'])); cadar(K,'kabuto_tudung__rantai_halus',M,KZ,.235,mata=(W(40),.128),lis='kabuto_tudung__kulit_lis',r=.0024,jarak=.0070,pinggang=.022,mekar=.056,jl=.0058,masuk=.0030)
o={n:m[:3] for n,m in K.hasil().items()}; simpan('kepala.npy',o); jumlah(o)
