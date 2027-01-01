# zirah badan: 23 keping kulit berlak (termasuk kerah) diikat pita merah -> zirah.npy. Rok: 4 cincin x 14 keping -> rok.npy. Lengan: 13 baris x 4 keping tiap sisi -> lengan.npy
from toolkit import *
K=Kaku(); KR=Kaku(); KA=Kaku(); rng=np.random.default_rng(4); pi=np.pi; R=Rompi(jarak=.0085,leher=lambda z:-.150-.30*z,XB=.158,pinggang=.0,tutup=.150); YB=-.600; SB=YB-R.YL; nk=0
KZ=Kulit(np.minimum(R.zr,.2),R.lo,R.h); KB=Kulit(R.bz,R.lo,R.h)
with antre(): R.alas('zirah__kulit_dalam',YB+.004,5200,.0040)
def keping_(F,N_,a0,a1,b0,b1,o,na,nb_,teb=.0030,tinggi=.0034,lis=.05,kk=K,nm='zirah__kulit_keping',tonjol=None):      # satu keping cetakan: b0/b1 angka atau fungsi a; tengahnya menggembung, pinggirnya tipis
    global nk; f0,f1=[(x if callable(x) else (lambda a,x=x:0*a+x)) for x in(b0,b1)]; G=lambda a,b:F(a,f0(a)+(f1(a)-f0(a))*b); H=lambda a,b:N_(a,f0(a)+(f1(a)-f0(a))*b); sg=1 if a1>a0 else -1
    def oo(a,b): x=(a-a0)/(a1-a0); d=np.minimum(np.minimum(x,1-x)*abs(a1-a0)/lis,1)*np.minimum(np.minimum(b,1-b)/.10,1); return (o(a,b) if callable(o) else o)+tinggi*(1-(1-np.clip(d,0,1))**2)+(tonjol(x,b) if tonjol else 0)
    u=np.linspace(0,1,na); u=.5-.5*np.cos(pi*u)*(.65+.35*np.abs(np.cos(pi*u))); v=np.linspace(0,1,nb_); v=.5-.5*np.cos(pi*v)*(.65+.35*np.abs(np.cos(pi*v))); relief_(kk,nm,G,H,a0+(a1-a0)*u,v,oo,teb); nk+=1
def jahit(kk,nm,F,N_,A,B,da,db,o,lengkung=.0016):      # pita sutra pendek berpusat (A,B) selebar da dan sepanjang db
    A,B=np.broadcast_arrays(np.atleast_1d(np.asarray(A,float)),np.atleast_1d(np.asarray(B,float))); lamela(kk,nm,F,N_,A,np.full(len(A),da),B-db/2,B+db/2,dasar=lambda c,s:o+lengkung*(1-np.clip((s-(s[:,:,:1]+s[:,:,-1:])/2)/(db/2+1e-9),-1,1)**2)+0*c,A=0.,V=0.,ol=0.,cembung=.0005,nu=3,nv=4,teb=.0011,ragam=0,uv=False,rusuk=(0,0,1,1))
# --------- badan ---------
CT=.86; XT=R.XT; RB=2.35; SM=-.030; ob=.0010; F0,F1=(lambda c,s:R.F(0,c,s)),(lambda c,s:R.F(1,c,s)); N0,N1=(lambda c,s:R.N(0,c,s)),(lambda c,s:R.N(1,c,s)); ba0,ba1=(lambda c:R.ba(0,c)-.004),(lambda c:R.ba(1,c)-.004)
keping_(F0,N0,-CT,CT,SB,SM,ob+.0030,15,13); keping_(F0,N0,-CT,CT,SM-.004,ba0,ob+.0030,15,13,tonjol=lambda x,b:.0045*np.exp(-((np.abs(x-.5)*1.3+np.abs(b-.45)-.30)/.045)**2))      # keping tengah menindih keping samping; yang atas berukir bersudut
for sg in(1,-1):
    keping_(F0,N0,sg*(CT-.10),sg*(RB+.06),SB,SM,ob,13,13); keping_(F0,N0,sg*(CT-.10),sg*(XT-.05),SM-.004,ba0,ob,13,15); keping_(F0,N0,sg*(RB-.06),sg*3.52,SB,-.012,ob+.0028,11,13)
keping_(F1,N1,-.62,.62,SB,ba1,ob+.0030,11,19)
for sg in(1,-1):
    keping_(F1,N1,sg*.54,sg*1.22,SB,ba1,ob,9,19); keping_(F1,N1,sg*1.14,sg*(XT-.05),SM-.004,ba1,ob+.0028,9,15); keping_(F1,N1,sg*1.14,sg*3.50,SB,SM,ob+.0028,15,13)
# dua keping bahu melengkung dari depan ke belakang
for sg in(1,-1):
    x0=sg*(XT-.05+1.08)/2; s0=np.linspace(R.ba(0,x0)-.070,R.ba(0,x0),9); s1=np.linspace(R.ba(1,x0),R.ba(1,x0)-.070,9); hw=abs(XT-.05-1.08)/2*R.LK*.98; Pq=np.concatenate([R.F(0,0*s0+x0,s0),R.F(1,0*s1+x0,s1)]); Pq=N.gaussian_filter1d(KZ.tempel(Pq,.0055),1.2,axis=0,mode='nearest'); Nq=KZ.n(Pq); T_=u_(np.gradient(Pq,axis=0)); X_=u_(np.cross(T_,Nq)); i_=np.arange(18)*1.; b_=np.linspace(-1,1,7); S3=Pq[:,None]+X_[:,None]*b_[None,:,None]*hw; S3=KZ.tempel(S3.reshape(-1,3),.0055).reshape(S3.shape); S3=N.gaussian_filter(S3,(1.,.6,0),mode='nearest'); Ns=KZ.n(S3.reshape(-1,3)).reshape(S3.shape); fb=dari_tabel(i_,b_,S3); nb2=dari_tabel(i_,b_,Ns); keping_(fb,lambda a,b,nb2=nb2:u_(nb2(a,b)),0.,17.,-1.,1.,.0004,17,9,lis=1.6)
# --------- kerah enam keping, mekar ke atas dan ke luar ---------
al=np.linspace(0,2*pi,145); GL=R.garis_leher(144); GL=np.concatenate([GL,GL[:1]]); GL=N.gaussian_filter1d(KZ.tempel(GL,.006,2),2.,axis=0,mode='wrap'); tg=lambda a:np.mod(a,2*pi); gl=RG((al,),GL,bounds_error=False,fill_value=None)
def FK(a,v): a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); G=gl(tg(a).reshape(-1,1)).reshape(a.shape+(3,)); k=.5-.5*np.cos(a); h_=.050+.030*k**.8; e=np.stack([np.sin(a),0*a,np.cos(a)],-1); return G+np.array([0,1.,0])*(h_*v)[...,None]+e*((.008+.012*(1-k))*np.clip(v,0,2)**1.6-.004*np.sin(pi*v))[...,None]
NK=arah_luar(FK,lambda Q:(Q-[0,0,-.02])*[1,0,1]+[0,-.02,0],.01,.02); dk=.045
for i,(a0,a1) in enumerate(((-.42,.42),(.42,1.35),(1.35,2.45),(2.45,3.833),(3.833,4.933),(4.933,5.863))): keping_(FK,NK,a0-(dk if i%2==0 else 0),a1+(dk if i%2==0 else 0),-.17,1.,.0030 if i%2==0 else .0,15,11,lis=.10,tonjol=(lambda x,b:.0040*np.exp(-((np.abs(x-.5)*1.2+np.abs(b-.5)*.8-.26)/.045)**2)) if i==3 else None)
print('keping badan',nk); assert nk==23
q=FK(np.linspace(0,2*pi,97)[:-1],1.)+NK(np.linspace(0,2*pi,97)[:-1],1.)*.002; K.pipa('zirah__kulit_lis',N.gaussian_filter1d(q,.8,axis=0,mode='wrap'),.0034,True,ns=7)
# --------- jahitan pita ---------
lw,lp=.0078/R.LK,.0078; hz=.034/R.LK; v3=lambda a,b,n:np.linspace(a,b,n)
def datar(F,N_,c,S,o=.0078): jahit(K,'zirah__pita_merah',lambda a,b:F(b,a),lambda a,b:N_(b,a),S,c,lp,hz,o)      # jahitan mendatar melintasi sambungan tegak di kolom c
def tegak(F,N_,C,s,o=.0078): jahit(K,'zirah__pita_merah',F,N_,C,s,lw,.034,o)
for sg in(1,-1):
    datar(F0,N0,sg*(CT-.05),np.r_[v3(SB+.03,SM-.03,4),v3(SM+.035,R.ba(0,CT)-.03,3)]); datar(F0,N0,sg*RB,v3(SB+.03,-.045,4)); tegak(F0,N0,sg*v3(CT+.30,RB-.35,3),SM-.002)
    datar(F1,N1,sg*.58,v3(SB+.03,R.ba(1,.58)-.03,7)); datar(F1,N1,sg*1.18,np.r_[v3(SB+.03,SM-.03,4),v3(SM+.035,R.ba(1,1.18)-.05,3)]); tegak(F1,N1,sg*v3(1.45,XT-.25,2),SM-.002)
    x0=(1.08+XT-.05)/2
    for k,Fk,Nk in((0,F0,N0),(1,F1,N1)): jahit(K,'zirah__pita_merah',Fk,Nk,sg*np.array([x0-.35,x0,x0+.35]),R.ba(k,x0)-.070,lw,.034,.0086)
tegak(F0,N0,v3(-.45,.45,3),SM-.002,.0092); datar(F1,N1,3.5,v3(SB+.03,-.05,4),.0072); 
for a in(.42,1.35,2.45,3.833,4.933,5.863): jahit(K,'zirah__pita_merah',lambda x,y:FK(y,x),lambda x,y:NK(y,x),np.array([.30,.72]),a,.13,.34,.0066)
a_=np.linspace(0,2*pi,19)[:-1]+.17; jahit(K,'zirah__pita_merah',FK,NK,a_,.02,.075,.30,.0062)
for s0 in np.linspace(SB+.05,-.060,4):      # ikatan di sisi kanan
    p=R.F(0,np.array(-3.46),np.array(s0)); n_=R.N(0,np.array(-3.46),np.array(s0)); tx=u_(R.F(0,np.array(-3.2),np.array(s0))-p); K.bola('zirah__tali_sutra',p+n_*.0125,.0052,(1,1,1),1)
    for d in(1,-1): K.pipa('zirah__tali_sutra',np.array([p+n_*.0120,p+n_*.0125+tx*d*.014+[0,.003,0],p+n_*.0098+tx*d*.024]),.0022,ns=5); K.pipa('zirah__tali_sutra',np.array([p+n_*.0125,p+n_*.0135+tx*d*.009-[0,.016,0],p+n_*.0125+tx*d*.012-[0,.036,0]]),.0019,ns=5)
o={n:m[:3] if 'pita' in n or 'tali' in n or 'lis' in n else m[:4] for n,m in K.hasil().items()}
for n,m in lapis.items(): o[n]=m[:3]
simpan('zirah.npy',o); jumlah(o)
# ================= rok: empat cincin kaku, cincin bawah lebih besar dan berada di luar =================
q=np.load(SINI+'luar_atas.npz'); qb=np.load(SINI+'luar_bawah.npz'); lo,h=q['lo'],float(q['h']); Y0,Y1=-.572,-1.120; n=q['bdn'].shape; loB=np.array([lo[0],lo[1]-np.ceil(max(lo[1]-(Y1-.03),0)/h)*h,lo[2]]); FB=np.full((n[0],int(round((Y0+.07-loB[1])/h)),n[2]),.2,F4)
def campur(A_,l_,geser=0.):
    i=np.rint((l_-loB)/h).astype(int); j=np.maximum(-i,0); i=np.maximum(i,0); m=[min(A_.shape[k]-j[k],FB.shape[k]-i[k]) for k in range(3)]
    if min(m)>0: w=tuple(slice(i[k],i[k]+m[k]) for k in range(3)); FB[w]=np.minimum(FB[w],A_[tuple(slice(j[k],j[k]+m[k]) for k in range(3))]-geser)
yy=lo[1]+h*np.arange(n[1]); campur(np.where(yy[None,:,None]>-.625,R.bz-.0105,.2).astype(F4),lo); campur(q['bdn'],lo); campur(qb['kaki'],qb['lo'])
RK=Rok(FB,loB,h,Y1-.01,Y0+.03,ruang=.0030,kembang=.016); e=np.linspace(Y0,Y1,5); jl=0; T=2*pi
for i in range(4):
    lwr=T/14; C=lwr*(np.arange(14)+.5)+(0 if i%2==0 else 0); ds=.0010+.0085*i; atr=dict(dasar=ds,A=.0036,V=.0040,bb=1,ol=.16,teb=.0032,bulat=(0.,0.))
    lamela(KR,'rok__kulit_lak',RK.F,RK.N,C,lwr,0*C+e[i]+(.026 if i else .0),0*C+e[i+1],bawah_luar=False,cembung=.0042,nu=7,nv=7,ragam=4,rng=rng,**atr); jl+=14
    y3=np.array([e[i]-.022,(e[i]+e[i+1])/2,e[i+1]+.020]); sx=(C-lwr/2-lwr*.08)
    for y in y3: jahit(KR,'rok__pita_merah',lambda a,b:RK.F(b,a),lambda a,b:RK.N(b,a),0*sx+y,sx,.0080,.034/.20,ds+.0094)
    if i<3: jahit(KR,'rok__pita_merah',RK.F,RK.N,np.repeat(C,2)+np.tile([-.035,.035],14),e[i+1]+.024,.040,.062,ds+.0150,.0030)
print('keping rok',jl,'keliling tepi bawah cm',round(RK.keliling(Y1)*100)); assert jl==56
o={n:m[:4] if 'lak' in n else m[:3] for n,m in KR.hasil().items()}; simpan('rok.npy',o); jumlah(o)
# ================= lengan: 13 baris, tiap baris 4 keping, terbuka di bawah =================
B=Lengan(R,sudut=116,panjang=.470,mulai=.010); nb_=13; SP=min(.452,B.panjang-.01); e=np.linspace(.0,SP,nb_+1); m_=0
relief_(KA,'lengan__kulit_dalam',B.F,B.N,np.linspace(-.98,.98,37),np.linspace(.004,SP-.004,30),.0008,.0018)
for i in range(nb_):
    C,lwa=deret(-.985,.985,0,4); ds=.0080-.0030*i/nb_; lamela(KA,'lengan__kulit_lak',B.F,B.N,C,lwa,0*C+e[i]-(.027 if i else 0),0*C+e[i+1]+.004,bawah_luar=True,bb=1,ol=.14,dasar=ds-.0035,A=.0016,V=.0052,teb=.0026,cembung=.0022,nu=8,nv=5,ragam=4,rng=rng); m_+=4
    jahit(KA,'lengan__pita_merah',lambda a,b:B.F(b,a),lambda a,b:B.N(b,a),0*C[1:]+(e[i]+e[i+1])/2+.002,C[1:]-lwa/2-lwa*.07,.0070,.16,ds+.0044)
    if i: jahit(KA,'lengan__pita_merah',B.F,B.N,np.repeat(C,2)+np.tile([-.10,.10],4),e[i]+.004,.050,.022,ds+.0048,.0014)
print('keping lengan',2*m_); assert 2*m_==104 and nk+jl+2*m_==183
B_=KA.hasil(); pt=lambda n,m:m[:4] if 'lak' in n else m[:3]; B_={n:sambung([pt(n,m),tuple(cermin([pt(n,m)])[0])]) for n,m in B_.items()}; simpan('lengan.npy',B_); jumlah(B_)
