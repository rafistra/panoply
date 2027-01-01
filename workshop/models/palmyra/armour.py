# korslet lempeng tegak berbaris dengan pelindung bahu, rumbai dua tingkat, dan selempang pinggang -> zirah.npy, bahu.npy
from toolkit import *
K=Kaku(); KA=Kaku(); rng=np.random.default_rng(6); R=Rompi(jarak=.0060,leher=lambda z:-.146-.30*z,XB=.158,pinggang=.006); YB=-.600; SB=YB-R.YL; LB=.046
with antre(): R.alas('zirah__kulit_dalam',YB-.002,7000,.0060)
atr=dict(bulat=(.20,.20),nv=6,nu=3,rusuk=(0,1,1,1),ol=.02,A=.0004,V=.0002,cembung=.0016,teb=.0012,rng=rng); nb,na=3,4; n=sisik_badan(K,R,'zirah__lempeng',SB+LB,62,nb,na,tumpang=-.10,dasar=.0010,leher_turun=.006,bb=1,**atr); print('lempeng',n)
# tali timbul di antara baris
CC=np.linspace(-3.5,3.5,90); ht=max(float(R.BA[0].max()),float(R.BA[1].max()))/na; hb=-(SB+LB)/nb
def keliling(s): A=R.F(0,CC,0*CC+s); B=R.F(1,CC,0*CC+s); nA=R.N(0,CC,0*CC+s); nB=R.N(1,CC,0*CC+s); return np.vstack([A,B[::-1][1:-1]] if np.linalg.norm(A[-1]-B[-1])<np.linalg.norm(A[-1]-B[0]) else [A,B[1:-1]]),np.vstack([nA,nB[::-1][1:-1]] if np.linalg.norm(A[-1]-B[-1])<np.linalg.norm(A[-1]-B[0]) else [nA,nB[1:-1]])
for i in range(nb+1): p,q=keliling(SB+LB+hb*i-.0035); K.pipa('zirah__tali_timbul',N.gaussian_filter1d(p,1,axis=0,mode='wrap')+q*.0014,.0030,True,ns=6)
for i in range(1,na+1):
    for k in(0,1):
        c=np.linspace(-R.XT+.03,R.XT-.03,50); s=ht*i-.0035; ok=s<R.ba(k,c)-.006; j=np.flatnonzero(np.diff(np.r_[0,ok.astype(int),0]))
        for a,b in zip(j[::2],j[1::2]):
            if b-a>6: p=R.F(k,c[a:b],0*c[a:b]+s)+R.N(k,c[a:b],0*c[a:b]+s)*.0014; K.pipa('zirah__tali_timbul',p,.0028,ns=6)
tepi_badan(K,R,'zirah__kulit_lis',YB,r=.0042,off=.0030)
# pinggiran bawah 4,6 cm: manik dan pola ombak
FC=lambda a,y,o:R.cincin(np.asarray(y)+0*np.asarray(a),np.asarray(a))+np.stack([np.sin(a),0*np.asarray(a),np.cos(a)],-1)*o; a=np.linspace(0,2*pi,161); G=np.stack([FC(a,YB+y,.0020+.0006*np.sin(pi*y/LB)) for y in np.linspace(.001,LB-.004,7)],1); m=kisi(G); c0=np.array([0,0,-.015]); K.tambah('zirah__perunggu_pita',m[:3] if (m[1]*((m[0]-c0)*[1,0,1])).sum()>0 else (m[0],-m[1],m[2][:,::-1]))
am=np.linspace(0,2*pi,105)[:-1]; paku(K,'zirah__perunggu',FC(am,YB+.0345,.0024),np.stack([np.sin(am),0*am,np.cos(am)],1),.0044,.0032)
t=np.linspace(0,2*pi,760)[:-1]; no=52; w=t*no; K.pipa('zirah__perunggu',FC(t-.062*np.sin(w),YB+.0160+.0068*np.cos(w),.0034),.0015,True,ns=4); K.pipa('zirah__perunggu',FC(a[:-1],YB+.0265,.0030),.0013,True,ns=5)
# pelindung bahu: lidah lebar dari punggung lewat bahu ke dada, tiga baris lempeng, cincin di ujung depan
for sg in(1,-1):
    c0_=1.62; s0=.050; SF=float(np.interp(c0_,R.cs,R.SI[0]))-s0; SK=float(np.interp(c0_,R.cs,R.SI[1])); VM=SF+.085; wd=lambda v:.34+.40*halus01(v/(SF*.85)); cf=lambda b,v:sg*(c0_-.16*(1-np.clip(v/SF,0,1))+b*wd(v))
    def Ff(b,v): b,v=np.broadcast_arrays(np.asarray(b,float),np.asarray(v,float)); c=cf(b,v); return np.where((v<SF)[...,None],R.F(0,c,s0+v),R.F(1,c,SK-(v-SF)))
    b_=np.linspace(-1.02,1.02,15); v_=np.linspace(0,VM,46); T0=np.stack([Ff(b_,0*b_+v) for v in v_],1); T0=N.gaussian_filter(T0,(0,2.2,0),mode='nearest'); Fl=dari_tabel(b_,v_,T0); Nl=arah_luar(Fl,R.keluar)
    relief_(K,'zirah__kulit_dalam',Fl,Nl,np.linspace(-1,1,13),np.linspace(0,VM,34),.0052,.0030)
    e=np.linspace(.012,VM-.006,6); C=np.linspace(-1,1,9)[:-1]+.125
    for i in range(5): lamela(K,'zirah__lempeng',Fl,Nl,C*.90,.225,0*C+e[i+1]-.0035,0*C+e[i]+.0025,dasar=.0084,**atr)
    for i in range(1,5): x=np.linspace(-.90,.90,14); K.pipa('zirah__tali_timbul',Fl(x,0*x+e[i]-.0005)+Nl(x,0*x+e[i]-.0005)*.0094,.0022,ns=6)
    x=np.linspace(-1,1,12); y=np.linspace(0,VM,34); q=np.concatenate([Fl(x,0*x)+Nl(x,0*x)*.0080,(Fl(0*y+1,y)+Nl(0*y+1,y)*.0080)[1:],(Fl(x[::-1],0*x+VM)+Nl(x[::-1],0*x+VM)*.0080)[1:],(Fl(0*y-1,y[::-1])+Nl(0*y-1,y[::-1])*.0080)[1:-1]]); tepi_pipa(K,'zirah__kulit_lis',q,.0038,halus=.8)
    p=Fl(np.array(0.),np.array(.0)); q=Nl(np.array(0.),np.array(.0)); d=u_(Fl(np.array(0.),np.array(.01))-p); u=np.cross(d,q); p1=p-d*.010+q*.0098; p2=p-d*.032+q*.0070
    for pp in(p1,p2): gelung(K,'zirah__perunggu',pp,u_(u),d,.0105,.0105,r=.0021)
    K.pipa('zirah__perunggu',np.array([p1-d*.010+q*.004,p1-d*.0110+q*.0035,(p1+p2)/2+q*.0052,p2+d*.0110+q*.0035,p2+d*.010+q*.004]),.0024,ns=6); paku(K,'zirah__perunggu',(p1+q*.0005+d*.0085)[None],q[None],.0052,.0030); paku(K,'zirah__perunggu',(p2-q*.0030-d*.0105)[None],q[None],.0060,.0030)
# selempang pinggang: tiga tali sejajar dengan simpul besar di depan
D_=awan_titik(*[m[:3] for m in K.hasil().values()],h=.004); c,nn,L=lingkar(D_[np.abs(D_[:,0])<.25],np.array([0,-.505,0]),[0,1.,0],.030,off=.0044,ikut=.5); print('pinggang cm',round(L*100))
for dy in(-.0088,0,.0088): K.pipa('zirah__wol_selempang',c+[0,dy,0]+nn*.0005*(dy==0),.0052,True,ns=8)
i0=int(np.argmax(c[:,2])); p=c[i0]+nn[i0]*.0060; KD_=cKDTree(D_)
K.bola('zirah__wol_selempang',p+[0,0,.004],.0150,(1.15,.95,.75),1)
for sg in(1,-1):
    w=np.linspace(0,2*pi,25)[:-1]; K.pipa('zirah__wol_selempang',p+np.stack([sg*(.022+.018*np.cos(w)),.006+.0115*np.sin(w)+.004*np.cos(w),.004+.005*np.sin(w)**2-.006*(1+np.cos(w))/2],1),.0048,True,ns=7)
    y=np.linspace(0,1,16); g=np.stack([p[0]+sg*(.004+.016*y+.004*np.sin(y*5)),p[1]-.010-.150*y,0*y+.30],1)
    for j,pp in enumerate(g): d=D_[(np.abs(D_[:,0]-pp[0])<.012)&(np.abs(D_[:,1]-pp[1])<.010)&(D_[:,2]>0)]; g[j,2]=(d[:,2].max() if len(d) else g[j-1,2]-.0078)+.0078
    g[:,2]=N.gaussian_filter1d(np.maximum.accumulate(g[::-1,2])[::-1],1.5,mode='nearest'); K.pipa('zirah__wol_selempang',g,.0050,ns=7); K.bola('zirah__wol_rumbai',g[-1]+[0,-.004,0],.0075,(1,1.2,1),0)
    for q in range(9): b=q/9*2*pi; K.pipa('zirah__wol_rumbai',np.array([g[-1]+[.003*np.cos(b),-.006,.003*np.sin(b)],g[-1]+[.007*np.cos(b),-.030,.006*np.sin(b)+.001],g[-1]+[.009*np.cos(b),-.052,.007*np.sin(b)+.002]]),.0019,ns=4)
o={nm:(m_ if 'lempeng' in nm else m_[:3]) for nm,m_ in K.hasil().items()}
for nm,m_ in lapis.items(): o[nm]=sambung([o[nm],m_[:3]]) if nm in o else m_[:3]
simpan('zirah.npy',o); jumlah(o)
# rumbai: dua tingkat lidah kulit berbingkai di pinggul dan satu tingkat di lengan atas
K=Kaku(); FB,loB,h=medan_rok(R,YB,kaki='luar_bawah.npz'); RK=Rok(FB,loB,h,-.985,YB+.02,ruang=.0026,kembang=.018); ns_=22; print('lebar lidah cm',round(RK.keliling(-.68)*100/ns_,1))
def lidah(K,F,Nq,t0,lt,s0,s1,o,pre,ekor,nu=5,nv=8,miring=0.,ne=7):      # lidah dari s0 ke s1 pada permukaan F(t,s) dengan bingkai, palang, dan rumbai bergelombang
    d=np.sign(s1-s0); u=np.linspace(-.47,.47,nu); v=np.linspace(s0,s1,nv); relief_(K,f'{pre}__kulit_lidah',F,Nq,t0+u*lt,v,o,.0020); f=lambda x,y,z:F(np.asarray(t0+x*lt),np.asarray(y))+Nq(np.asarray(t0+x*lt),np.asarray(y))*np.asarray(z)[...,None]
    q=np.linspace(s0,s1-d*.004,nv); [K.pipa(f'{pre}__kulit_bingkai',f(0*q+x,q,o+.0022),.0019,ns=5) for x in(-.44,.44)]; x=np.linspace(-.44,.44,7)
    for e,r in((.006,.0021),(.019,.0017)): K.pipa(f'{pre}__kulit_bingkai',f(x,s1-d*(e+miring*x),o+.0022),r,ns=5)
    for j,x in enumerate(np.linspace(-.40,.40,ne)): y=np.linspace(0,1,8); K.pipa(f'{pre}__wol_rumbai',f(x+.030*np.sin(y*7+j*.3),s1-d*.002+d*ekor*y,o+.0006+.0006*np.sin(y*9)),.0021*(1-.25*y),ns=4)
lt=2*pi/ns_; KL=RK.F; KN=RK.N
ga=np.linspace(0,2*pi,97); G=np.stack([R.cincin(0*ga+YB+.006,ga),R.cincin(0*ga+YB-.001,ga)+np.stack([np.sin(ga),0*ga,np.cos(ga)],-1)*.0045,KL(ga,0*ga+YB-.0045)+KN(ga,0*ga+YB-.0045)*.0074],1); mm=kisi(G); mm=mm if (mm[1][:,1]).sum()>0 else (mm[0],-mm[1],mm[2][:,::-1]); K.tambah('rumbai__kulit_lidah',mm[:3])
for i in range(ns_): lidah(K,KL,KN,(i+.5)*lt,lt,YB-.090,-.905,.0006,'rumbai',.050,miring=.004*np.sign(np.sin((i+.5)*lt)))
for i in range(ns_): lidah(K,KL,KN,i*lt,lt,YB-.004,-.755,.0062,'rumbai',.046,miring=.004*np.sign(np.sin(i*lt)))
o={nm:m_[:3] for nm,m_ in K.hasil().items()}; simpan('rumbai.npy',o); jumlah(o)
B=Bahu(R,sudut=100,panjang=.205,mulai=.004); nl=9; lw=2/nl
for i in range(nl): lidah(KA,B.F,B.N,-1+lw*(i+.5),lw,.006,.115,.0030,'bahu',.040,ne=6)
B_={nm:sambung([m_[:3],tuple(cermin([m_[:3]])[0])]) for nm,m_ in KA.hasil().items()}; simpan('bahu.npy',B_); jumlah(B_)
