# rok zirah: dua lembar 30 x 11 lempeng dan ekor 19 lempeng di belakang (679), sabuk kain -> rok.npy
from toolkit import *
K=Kaku(); rng=np.random.default_rng(6); q=np.load(SINI+'luar_atas.npz'); qz=np.load(SINI+'luar_zirah.npz'); qb=np.load(SINI+'luar_bawah.npz'); lo,h=q['lo'],float(q['h']); YS=-.598; Y1=-1.205; n=q['bdn'].shape
loB=np.array([lo[0],lo[1]-np.ceil(max(lo[1]-(Y1-.03),0)/h)*h,lo[2]]); FB=np.full((n[0],int(round((YS+.07-loB[1])/h)),n[2]),.2,F4)
def campur(A_,l_,geser=0.):
    i=np.rint((l_-loB)/h).astype(int); j=np.maximum(-i,0); i=np.maximum(i,0); m=[min(A_.shape[k]-j[k],FB.shape[k]-i[k]) for k in range(3)]
    if min(m)>0: w=tuple(slice(i[k],i[k]+m[k]) for k in range(3)); FB[w]=np.minimum(FB[w],A_[tuple(slice(j[k],j[k]+m[k]) for k in range(3))]-geser)
yy=lo[1]+h*np.arange(n[1]); campur(np.where(yy[None,:,None]>-.650,qz['bz']-.0075,.2).astype(F4),lo); campur(q['bdn'],lo); campur(qb['kaki'],qb['lo'])
R=Rok(FB,loB,h,Y1-.01,YS+.035,ruang=.0050,kembang=.014); print('keliling rok cm',round(R.keliling(YS)*100),round(R.keliling(Y1)*100)); jl=0
atr=dict(bawah_luar=False,A=.0021,V=.0032,teb=.0012,cembung=.0008,nu=3,nv=3,rng=rng); e=np.linspace(YS-.006,Y1,12); T0,T1=W(3.2),W(172)
def o0(y): return .0036+0*y
for sg in(1,-1):
    relief_(K,'rok__kulit_dalam',R.F,R.N,np.linspace(sg*T0,sg*T1,49),np.linspace(YS+.006,Y1-.004,14),.0006,.0022)
    for i in range(11):
        C,lw=deret(sg*(T0+.012),sg*(T1-.012),0,30); lamela(K,'rok__pelat',R.F,R.N,C,lw,0*C+e[i],0*C+e[i+1]-(.018 if i<10 else .0),dasar=.0034,bb=sg,ol=.42,**atr); jl+=30
    v=np.linspace(0,1,16); t=np.linspace(0,1,40); g=np.concatenate([di_permukaan(R.F,R.N,sg*T0+0*v,YS+.004+(Y1-YS-.008)*v,.0046),di_permukaan(R.F,R.N,sg*(T0+(T1-T0)*t),Y1-.004,.0046)[1:],di_permukaan(R.F,R.N,sg*T1+0*v,YS+.004+(Y1-YS-.008)*v[::-1],.0046)[1:]]); K.pipa('rok__tepi_kulit',N.gaussian_filter1d(g,.8,axis=0,mode='nearest'),.0054,ns=7)
# ekor di belakang, di atas kedua lembar
pi=np.pi; eT=np.linspace(YS-.004,YS-.205,5); tw=.235; relief_(K,'rok__kulit_dalam',R.F,R.N,np.linspace(pi-tw,pi+tw,13),np.linspace(YS+.006,eT[-1]-.004,8),.0125,.0020)
for i,m in enumerate((5,5,5,4)): w_=tw*(.95 if m==5 else .76); C,lw=deret(pi-w_,pi+w_,0,m); lamela(K,'rok__pelat',R.F,R.N,C,lw,0*C+eT[i],0*C+eT[i+1]-(.018 if i<3 else 0),dasar=.0152,bb=1,ol=.30,**(atr|dict(bulat=(0.,0.)))); jl+=m
v=np.linspace(0,1,10); g=np.concatenate([di_permukaan(R.F,R.N,pi-tw,YS+.004-.170*v,.0165),di_permukaan(R.F,R.N,np.linspace(pi-tw*.97,pi+tw*.97,9),eT[-1]-.005,.0165),di_permukaan(R.F,R.N,pi+tw,YS+.004-.170*v[::-1],.0165)]); K.pipa('rok__tepi_kulit',N.gaussian_filter1d(g,.5,axis=0,mode='nearest'),.0050,ns=7)
print('lempeng rok',jl); assert jl==679
# sabuk kain merah tua, disimpul di depan, ujungnya menggantung di celah
A,Bb=np.linspace(0,2*pi,121),np.linspace(YS-.026,YS+.022,9); oS=lambda a,y:.0118+.0098*ss((.34-np.abs(np.mod(a,2*pi)-pi))/.10)+.0016*np.sin(y*520+2*np.sin(a*3))-.0050*np.abs((y-YS+.002)/.024)**4; relief_(K,'sabuk__kain_sabuk',R.F,R.N,A,Bb,oS,.0030)
p=di_permukaan(R.F,R.N,0.,YS-.002,.0200); balok(K,'sabuk__kain_sabuk',np.linspace(-.019,.019,9),.0165*np.sqrt(np.clip(1-np.linspace(-.93,.93,9)**2,.05,1)),.0095*np.sqrt(np.clip(1-np.linspace(-.93,.93,9)**2,.05,1)),2.4,nn=14,ke=lambda Q:p+Q)
for x0,LL in((.016,.30),(-.018,.24)):
    y=np.linspace(YS-.014,YS-LL,14); a=x0*np.linspace(.5,1.6,14)/.17; Pq=di_permukaan(R.F,R.N,a,y,.0120+.0015*np.sin(y*40)); pita_di(K,'sabuk__kain_sabuk',Pq,R.N(a,y),np.array(.0175),.0024)
o={n:(m if n.split('__')[1].startswith('pelat') else m[:3]) for n,m in K.hasil().items()}; simpan('rok.npy',o); jumlah(o)
