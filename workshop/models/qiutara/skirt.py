# rok zirah untuk menunggang: dua lembar yang terbelah di depan dan di belakang, enam baris lempeng bertepi merah -> rok.npy
from toolkit import *
K=Kaku(); rng=np.random.default_rng(6); q=np.load(SINI+'luar_atas.npz'); qz=np.load(SINI+'luar_zirah.npz'); qb=np.load(SINI+'luar_bawah.npz'); lo,h=q['lo'],float(q['h']); YS=-.604; Y1=-1.045; n=q['bdn'].shape
loB=np.array([lo[0],lo[1]-np.ceil(max(lo[1]-(Y1-.03),0)/h)*h,lo[2]]); FB=np.full((n[0],int(round((YS+.07-loB[1])/h)),n[2]),.2,F4)
def campur(A_,l_,geser=0.):
    i=np.rint((l_-loB)/h).astype(int); j=np.maximum(-i,0); i=np.maximum(i,0); m=[min(A_.shape[k]-j[k],FB.shape[k]-i[k]) for k in range(3)]
    if min(m)>0: w=tuple(slice(i[k],i[k]+m[k]) for k in range(3)); FB[w]=np.minimum(FB[w],A_[tuple(slice(j[k],j[k]+m[k]) for k in range(3))]-geser)
yy=lo[1]+h*np.arange(n[1]); campur(np.where(yy[None,:,None]>-.650,qz['bz']-.0135,.2).astype(F4),lo); campur(q['bdn'],lo); campur(qb['kaki'],qb['lo'])
R=Rok(FB,loB,h,Y1-.01,YS+.035,ruang=.0050,kembang=.020); print('keliling rok cm',round(R.keliling(YS)*100),round(R.keliling(Y1)*100)); nb_=7; jl=0; e=np.linspace(YS-.008,Y1,nb_+1); T0,T1=W(3.6),W(176.4)
for sg in(1,-1):
    relief_(K,'rok__kulit_dalam',R.F,R.N,np.linspace(sg*T0,sg*T1,49),np.linspace(YS+.006,Y1-.003,14),.0006,.0024)
    for i in range(nb_): C,lw=deret(sg*(T0+.012),sg*(T1-.012),0,24); lamela(K,'rok__pelat',R.F,R.N,C,lw,0*C+e[i]+(.010 if i else 0),0*C+e[i+1]+.003,dasar=.0036,bb=sg,ol=.36,bawah_luar=True,A=.0021,V=.0034,teb=.0013,cembung=.0009,nu=3,nv=4,rng=rng); jl+=24
    v=np.linspace(0,1,16); t=np.linspace(0,1,40); g=np.concatenate([di_permukaan(R.F,R.N,sg*T0+0*v,YS+.004+(Y1-YS-.007)*v,.0052),di_permukaan(R.F,R.N,sg*(T0+(T1-T0)*t),Y1-.003,.0052)[1:],di_permukaan(R.F,R.N,sg*T1+0*v,YS+.004+(Y1-YS-.007)*v[::-1],.0052)[1:]]); K.pipa('rok__tepi_merah',N.gaussian_filter1d(g,.8,axis=0,mode='nearest'),.0064,ns=7)
print('lempeng rok',jl); pi=np.pi
# sabuk kulit dengan lempeng perunggu dan gesper
A,Bb=np.linspace(0,2*pi,121),np.linspace(YS-.019,YS+.019,5); oS=.0135; relief_(K,'sabuk__kulit_hitam',R.F,R.N,A,Bb,oS,.0030)
for y in(YS-.0175,YS+.0175): K.pipa('sabuk__kulit_hitam',di_permukaan(R.F,R.N,A[:-1],y,oS+.0026),.0018,True,ns=5)
# lilitan kain merah di antara sabuk dan zirah badan, supaya tidak ada celah kosong di pinggang
a=np.linspace(0,2*pi,121); d=np.stack([np.sin(a),0*a,np.cos(a)],-1); ri=radius(np.minimum(qz['bz'],q['bdn']-.002),lo,h,np.broadcast_to([0,YS+.030,-.015],d.shape),d,.45); ri=N.minimum_filter1d(ri,3,mode='wrap')-.004; ro=R.r(a,YS)+.0125; v=np.linspace(0,1,9); G=np.stack([np.stack([(ro+(ri-ro)*x)*np.sin(a),YS-.004+.034*np.sin(x*pi*.62)+.0018*np.sin(x*19+a*7),-.015+(ro+(ri-ro)*x)*np.cos(a)],-1) for x in v],1); m=kisi(G); K.tambah('sabuk__kain_sabuk',m[:3] if m[1][:,1].sum()>0 else (m[0],-m[1],m[2][:,::-1]))
def kotak(w,h_,r=.25,m=24): a=np.linspace(0,2*pi,m,endpoint=False); s_=lambda x:np.sign(x)*np.abs(x)**r; return np.stack([w*s_(np.cos(a)),h_*s_(np.sin(a))],1)
for t in np.r_[np.linspace(.30,pi-.14,8),-np.linspace(.30,pi-.14,8)]: rr=float(R.r(t,YS)); panel_(K,'sabuk__perunggu',R.F,R.N,np.array([t,YS]),kotak(.0125/rr,.0130,.45),lambda r:oS+.0034+.0016*(1-r**4),.0012,nr=5,uv=False)
rr=float(R.r(0.,YS)); a=np.linspace(0,2*pi,29)[:-1]; K.pipa('sabuk__perunggu',di_permukaan(R.F,R.N,.0245/rr*np.sign(np.cos(a))*np.abs(np.cos(a))**.5,YS+.0235*np.sign(np.sin(a))*np.abs(np.sin(a))**.5,oS+.0052),.0036,True,ns=7); K.pipa('sabuk__perunggu',di_permukaan(R.F,R.N,np.linspace(-.024,.027,5)/rr,YS,oS+.0062),.0022,ns=6)
o={n:(m if n.endswith('__pelat') else m[:3]) for n,m in K.hasil().items()}; simpan('rok.npy',o); jumlah(o)
