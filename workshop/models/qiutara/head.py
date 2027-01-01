# helm bulat dari parit kota Ye: mangkuk lima lempeng besar berpaku, tepi dahi runcing di antara alis, pelindung telinga bulat, tirai tengkuk sampai bahu, tabung jambul -> kepala.npy
from toolkit import *
K=Kaku(); rng=np.random.default_rng(8); pi=np.pi; M=Mangkuk(np.array([0,.14,.30,.46,.62,.76,.87,.95,1.]),np.array([0,.030,.064,.098,.128,.152,.169,.178,.181]),np.array([1.,1.0,.978,.922,.812,.655,.470,.275,.060]),YR=.030,ZC=.002,AX=.1065,AF=.1240,AB=.1235); print('kepala ke helm mm',M.jarak_kepala())
for i in range(5):      # lima lempeng, tiap lempeng menindih sebelahnya
    t0=W(72*i-36); t=np.linspace(t0,t0+W(79),20); K.lembar('kabuto_mangkuk__besi_helm',lambda a,s,t0=t0:M(a,s,.0006+.0026*np.clip((a-t0)/W(79),0,1)),t,np.linspace(0,1,20),0.,.0015,M.luar)
    for s in(.16,.32,.48,.64,.78): p=M(np.array([t0+W(75.5)-.0]),np.array([s]),.0044); paku(K,'kabuto_mangkuk__besi',p,u_(M.luar(p)),.0038,.0024)
a=np.linspace(0,2*pi,77); K.lembar('kabuto_dalam__kapas',M,np.linspace(0,2*pi,49),np.linspace(.02,1,14),-.0054,.0042,M.luar)
K.lembar('kabuto_dahi__besi_helm',M,a,np.linspace(0,.105,4),.0044,.0015,M.luar); K.pipa('kabuto_dahi__besi_helm',M(a[:-1],.105,.0050),.0018,True,ns=6)
T=np.linspace(-.92,.92,49); alis=.0040+.0210*np.exp(-(np.abs(T)/.15)**1.3)-.0090*np.sin(pi*np.clip((np.abs(T)-.15)/.77,0,1))
def Al(t,v): t,v=np.broadcast_arrays(np.asarray(t,float),np.asarray(v,float)); d=np.interp(t,T,alis)*v; return M(t,.02*(1-v)+0*t,.0050)-np.stack([0*d,d,-.10*d],-1)
K.lembar('kabuto_dahi__besi_helm',Al,T,np.linspace(0,1,6),0.,.0016,M.luar); K.pipa('kabuto_dahi__besi_helm',Al(T,1.),.0021,ns=6)
for t in np.linspace(0,2*pi,17)[:-1]: p=M(np.array([t+W(11)]),np.array([.055]),.0060); paku(K,'kabuto_dahi__besi',p,u_(M.luar(p)),.0034,.0022)
# tabung jambul dan jambul
y0=M.YR+M.H; balok(K,'kabuto_tabung__besi_helm',y0+np.array([-.006,-.002,.002,.005,.030,.033,.036,.037]),np.array([.026,.025,.019,.0085,.0080,.0100,.0100,.0085]),np.array([.026,.025,.019,.0085,.0080,.0100,.0100,.0085]),2.,z=M.ZC,nn=18)
for i in range(110): f=i*2.39996; r=.08+.92*np.sqrt(rng.uniform()); L=.100+rng.uniform(-.010,.012); e=np.array([np.cos(f),0,np.sin(f)])*r; c=np.array([0,y0+.034,M.ZC]); K.pipa('kabuto_jambul__rambut_merah',c+np.array([e*.005,e*.016+[0,.044-.020*r,0],e*.040+[0,.038-.026*r,0],e*.060+[0,.030-L*r,0]]),.0024,ns=5)
# permukaan tirai bersama: tengkuk dan kedua pelindung telinga
q=np.load(SINI+'luar_zirah.npz'); KZ=Kulit(np.minimum(q['zr'],.2),q['lo'],float(q['h'])); A0=W(46); LT=.215; F_,N_=tirai_bahu(M,A0,LT,KZ,jarak=.0165,pinggang=.010,mekar=.050)
def tepi(F,Nn,us,o,nm='kabuto_tirai',r=.0044): v=np.linspace(0,1,18); g=np.concatenate([di_permukaan(F,Nn,0*v+us[0],v,o),di_permukaan(F,Nn,us,0*us+1,o)[1:],di_permukaan(F,Nn,0*v+us[-1],v[::-1],o)[1:]]); K.pipa(nm+'__tepi_merah',N.gaussian_filter1d(g,.8,axis=0,mode='nearest'),r,ns=7)
atr=dict(bawah_luar=False,A=.0018,V=.0028,teb=.0012,cembung=.0006,nu=3,nv=3,rng=rng)
B0=W(103); us=np.linspace(B0,2*pi-B0,49); relief_(K,'kabuto_tirai__kulit_dalam',F_,N_,us,np.linspace(0,.995,16),0.,.0020); e=np.linspace(.02,.985,7); jl=0
for i,m in enumerate((15,16,17,18,18,18)):
    for a0,a1,bb in((B0+.02,pi,-1),(2*pi-B0-.02,pi,1)): C,lw=deret(a0,a1,0,m); lamela(K,'kabuto_tirai__pelat',F_,N_,C,lw,0*C+e[i],0*C+e[i+1]+(.085 if i<5 else 0),dasar=.0032,bb=bb,ol=.38,**atr); jl+=m
tepi(F_,N_,us,.0042)
TC,HB,VB=W(78),W(31),.55      # pelindung telinga: lebar penuh di atas, membulat di bawah
wd=lambda v:np.where(v<.24,.90+.10*np.sin(pi*np.clip(v/.24,0,1)*.5),np.sqrt(np.clip(1-(np.clip(v-.24,0,1)/.345)**2,.0,1)))
for sg in(1,-1):
    Fe=lambda a,v,sg=sg:F_(np.mod(sg*(TC+HB*wd(v*VB/.57)*a),2*pi),np.asarray(v,float)*1.); Ne=lambda a,v,sg=sg:N_(np.mod(sg*(TC+HB*wd(v*VB/.57)*a),2*pi),np.asarray(v,float)*1.)
    us=np.linspace(-1,1,21); vs=np.linspace(0,VB,18); relief_(K,'kabuto_telinga__kulit_dalam',Fe,Ne,us,vs,.0092,.0020); e=np.linspace(.03,VB-.015,5)
    for i in range(4): C,lw=deret(-.95*sg,.95*sg,0,8); lamela(K,'kabuto_telinga__pelat',Fe,Ne,C,lw,0*C+e[i],0*C+e[i+1]+(.055 if i<3 else 0),dasar=.0118,bb=-1 if sg>0 else 1,ol=.34,**atr); jl+=8
    v=np.linspace(0,VB,26); g=np.concatenate([di_permukaan(Fe,Ne,0*v-1,v,.0118),di_permukaan(Fe,Ne,np.linspace(-1,1,7),0*np.linspace(-1,1,7)+VB,.0118)[1:-1],di_permukaan(Fe,Ne,0*v+1,v[::-1],.0118)]); K.pipa('kabuto_telinga__tepi_merah',N.gaussian_filter1d(g,1.,axis=0,mode='nearest'),.0044,ns=7)
print('lempeng tirai dan telinga',jl)
# tali dagu dengan simpul
KT=Kulit(np.load(SINI+'medan.npz')['dT'],np.array([-.47,yF-.04,-.40]),.004); pt=np.array([[.078,-.070,.046],[.060,-.100,.066],[.030,-.126,.083],[0,-.132,.090],[-.030,-.126,.083],[-.060,-.100,.066],[-.078,-.070,.046]]); u0=W(62); pt=np.vstack([F_(np.array([u0]),np.array([.30])),pt,F_(np.array([2*pi-u0]),np.array([.30]))]); c=Cs(np.arange(9),pt)(np.linspace(0,8,60)); c[3:-3]=KT.tempel(c[3:-3],.0032,4); K.pipa('kabuto_tali__tali_kulit',N.gaussian_filter1d(c,1.5,axis=0,mode='nearest'),.0028,ns=6); p=c[30]; K.bola('kabuto_tali__tali_kulit',p+[0,-.002,.003],.0066,(1.2,1,.9),1)
for sg in(1,-1): K.pipa('kabuto_tali__tali_kulit',np.array([p+[0,-.002,.004],p+[sg*.007,-.020,.010],p+[sg*.010,-.046,.010]]),.0022,ns=5)
o={n:(m if n.endswith('__pelat') else m[:3]) for n,m in K.hasil().items()}; simpan('kepala.npy',o); jumlah(o)
