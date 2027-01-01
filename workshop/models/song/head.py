# helm: mangkuk kerucut membulat, bingkai dahi (眉子), kenop dan jambul merah, tirai 310 lempeng dalam enam baris -> kepala.npy
from toolkit import *
K=Kaku(); rng=np.random.default_rng(8); pi=np.pi; M=Mangkuk(np.array([0,.14,.30,.46,.62,.76,.88,.96,1.]),np.array([0,.032,.068,.102,.134,.161,.182,.194,.200]),np.array([1.,.995,.960,.880,.745,.560,.350,.165,.050]),YR=.030,ZC=.002,AX=.1060,AF=.1235,AB=.1230); print('kepala ke helm mm',M.jarak_kepala()); a=np.linspace(0,2*pi,77)
rs=lambda t:.0016*np.exp(-((np.mod(t+pi/8,pi/4)-pi/8)/.045)**2)      # delapan rusuk tipis
K.lembar('kabuto_mangkuk__baja_helm',lambda t,s:M(t,s,rs(t)*np.clip((1-s)/.2,0,1)*np.clip(s/.1,0,1)),a,np.linspace(0,1,24),0.,.0016,M.luar); K.lembar('kabuto_dalam__kapas',M,np.linspace(0,2*pi,49),np.linspace(.02,1,14),-.0054,.0042,M.luar)
# pita bawah dan bingkai dahi berujung di tengah
K.lembar('kabuto_dahi__baja',M,a,np.linspace(0,.115,4),.0022,.0016,M.luar); K.pipa('kabuto_dahi__baja',M(a[:-1],.005,.0032),.0036,True,ns=7); K.pipa('kabuto_dahi__baja',M(a[:-1],.115,.0030),.0020,True,ns=6)
T=np.linspace(-1.15,1.15,49); alis=.0050+.0150*np.exp(-(T/.20)**2)-.0100*np.sin(pi*np.clip((np.abs(T)-.15)/1.,0,1))
def Al(t,v): t,v=np.broadcast_arrays(np.asarray(t,float),np.asarray(v,float)); d=np.interp(t,T,alis)*v; return M(t,.02*(1-v)+0*t,.0036)-np.stack([0*d,d,-.10*d],-1)
K.lembar('kabuto_dahi__baja',Al,T,np.linspace(0,1,5),0.,.0016,M.luar); K.pipa('kabuto_dahi__baja',Al(T,1.),.0020,ns=6)
for t in np.linspace(0,2*pi,17)[:-1]: p=M(np.array([t]),np.array([.060]),.0038); paku(K,'kabuto_dahi__besi',p,u_(M.luar(p)),.0036,.0022)
# kenop dan jambul
y0=M.YR+M.H; balok(K,'kabuto_kenop__besi',np.array([y0-.006,y0-.002,y0+.004,y0+.008,y0+.014,y0+.019,y0+.022]),np.array([.020,.019,.0085,.0070,.0115,.0085,.004]),np.array([.020,.019,.0085,.0070,.0115,.0085,.004]),2.,z=M.ZC,nn=16)
for i in range(72): f=i*2.39996; r=.45+.55*((i*.618)%1); L=.075+rng.uniform(-.008,.010); e=np.array([np.cos(f),0,np.sin(f)])*r; c=np.array([0,y0+.015,M.ZC]); K.pipa('kabuto_jambul__rambut_merah',c+np.array([e*.004,e*.016+[0,.030-.018*r,0],e*.038+[0,.022-.020*r,0],e*.050+[0,.016-L,0]]),.0024,ns=5)
# tirai: enam baris, baris bawah menindih dari luar
q=np.load(SINI+'luar_zirah.npz'); KZ=Kulit(np.minimum(q['zr'],.2),q['lo'],float(q['h'])); A0=W(50); LT=.222; F_,N_=tirai_bahu(M,A0,LT,KZ,jarak=.0135,pinggang=.012,mekar=.052); us=np.linspace(A0,2*pi-A0,61); relief_(K,'kabuto_tirai__kulit_dalam',F_,N_,us,np.linspace(0,.995,16),0.,.0020)
e=np.linspace(.02,.985,7); jl=0
for i,m in enumerate((46,50,52,54,54,54)):
    k=m//2
    for a0,a1,bb in((A0+.02,pi,-1),(2*pi-A0-.02,pi,1)): C,lw=deret(a0,a1,0,k); lamela(K,'kabuto_tirai__pelat_kecil',F_,N_,C,lw,0*C+e[i],0*C+e[i+1]+(.085 if i<5 else 0),dasar=.0032,bb=bb,ol=.45,bawah_luar=False,A=.0018,V=.0028,teb=.0011,cembung=.0006,nu=3,nv=3,rng=rng); jl+=k
print('lempeng tirai',jl); assert jl==310
v=np.linspace(0,1,18); g=np.concatenate([di_permukaan(F_,N_,0*v+us[0],v,.0042),di_permukaan(F_,N_,us,0*us+1,.0042)[1:],di_permukaan(F_,N_,0*v+us[-1],v[::-1],.0042)[1:]]); K.pipa('kabuto_tirai__tepi_kulit',N.gaussian_filter1d(g,.8,axis=0,mode='nearest'),.0046,ns=7)
# tali dagu dengan simpul
H=MANEKIN['manekin'][0]; KT=Kulit(np.load(SINI+'medan.npz')['dT'],np.array([-.47,yF-.04,-.40]),.004); pt=np.array([[.078,-.060,.050],[.060,-.100,.066],[.030,-.126,.083],[0,-.132,.090],[-.030,-.126,.083],[-.060,-.100,.066],[-.078,-.060,.050]]); pt=np.vstack([F_(np.array([us[0]]),np.array([.30])),pt,F_(np.array([us[-1]]),np.array([.30]))]); c=Cs(np.arange(9),pt)(np.linspace(0,8,60)); c[3:-3]=KT.tempel(c[3:-3],.0032,4); K.pipa('kabuto_tali__tali_kulit',N.gaussian_filter1d(c,1.5,axis=0,mode='nearest'),.0028,ns=6); p=c[30]; K.bola('kabuto_tali__tali_kulit',p+[0,-.002,.003],.0066,(1.2,1,.9),1)
for sg in(1,-1): K.pipa('kabuto_tali__tali_kulit',np.array([p+[0,-.002,.004],p+[sg*.007,-.020,.010],p+[sg*.010,-.046,.010]]),.0022,ns=5)
o={n:(m if n.split('__')[1].startswith('pelat') else m[:3]) for n,m in K.hasil().items()}; simpan('kepala.npy',o); jumlah(o)
