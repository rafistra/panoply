# zirah liangdang: lempeng dada dan punggung terpisah dari lempeng besi persegi, disatukan dua tali bahu dan ikatan di bawah lengan; punggungnya naik meruncing menjaga tengkuk -> zirah.npy. Pelindung bahu empat lapis bertepi merah -> bahu.npy
from toolkit import *
K=Kaku(); KA=Kaku(); rng=np.random.default_rng(4); R=Rompi(jarak=.0062,leher=lambda z:-.152-.34*z,XB=.160); YB=-.600; SB=YB-R.YL; n_=0
KZ=Kulit(np.minimum(R.zr,.2),R.lo,R.h); KB=Kulit(R.bz,R.lo,R.h); CS=3.02      # papan berhenti sebelum sisi badan (3,5)
def atas(k,c):      # tepi atas papan: depan lurus dengan sudut membulat, belakang meruncing ke tengkuk
    c=np.abs(np.asarray(c,float)); t=R.ba(0,1.1)-.048 if k==0 else np.minimum(R.ba(1,1.1)-.040+.066*np.clip(1-c/1.15,0,1),R.ba(1,c)+.004); sis=ss((c-(R.XT-.10))/.55); return t*(1-sis)+.006*sis
atr=dict(bawah_luar=False,dasar=.0062,A=.0020,V=.0032,teb=.0013,cembung=.0009,nu=3,nv=4,rng=rng)
hb=.0560      # tinggi baris
for k in(0,1):
    e=np.arange(SB,.30,hb); cs=np.linspace(-CS,CS,61); v=np.linspace(0,1,26); A_,V_=np.meshgrid(cs,v,indexing='ij'); S_=(SB-.004)+(atas(k,A_)+.003-SB+.004)*V_
    FT=dari_tabel(cs,v,R.F(k,A_,S_)); FN=dari_tabel(cs,v,R.N(k,A_,S_)); relief_(K,'zirah__kulit_dalam',FT,FN,cs,v,.0026,.0032)
    for i in range(len(e)):
        C,lw=deret(-CS+.03,CS-.03,0,27); at=atas(k,C); S1=np.full(27,e[i]); S0=np.minimum(e[i]+hb+.016,at); ok=S0-S1>.012
        for bb,m in((1,ok&(C<0)),(-1,ok&(C>=0))): lamela(K,'zirah__pelat',lambda c,s,k=k:R.F(k,c,s),lambda c,s,k=k:R.N(k,c,s),C[m],lw,S0[m],S1[m],bb=bb,ol=.35,**atr); n_+=int(m.sum())
    t=np.linspace(-1,1,90); q=np.concatenate([di_permukaan(FT,FN,cs,0*cs,.0066),di_permukaan(FT,FN,0*v+CS,v,.0066)[1:],di_permukaan(FT,FN,cs[::-1],0*cs+1,.0066)[1:],di_permukaan(FT,FN,0*v-CS,v[::-1],.0066)[1:-1]]); tepi_pipa(K,'zirah__tepi_merah',q,.0056,halus=.8)
print('lempeng badan',n_)
# ikatan di bawah lengan: tiga tali tiap sisi dari papan belakang ke papan depan
for sg in(1,-1):
    for s0 in(-.020,-.085,-.150):
        c=np.linspace(CS-.10,3.5,8); Pq=np.concatenate([R.F(0,sg*c,0*c+s0),R.F(1,sg*c[::-1],0*c+s0)[1:]]); nq=np.concatenate([R.N(0,sg*c,0*c+s0),R.N(1,sg*c[::-1],0*c+s0)[1:]]); o=.0030+.0100*np.abs(np.linspace(-1,1,len(Pq)))**6; Pq=Pq+nq*o[:,None]; pita_di(K,'zirah__tali_kulit',N.gaussian_filter1d(Pq,.8,axis=0,mode='nearest'),nq,.0070,.0024)
        p=Pq[3]+nq[3]*.004; K.bola('zirah__tali_kulit',p,.0062,(1.1,1.,.8),1); [K.pipa('zirah__tali_kulit',np.array([p,p+nq[3]*.005+[0,-.014,z*.5],p+nq[3]*.003+[0,-.036,z]]),.0021,ns=5) for z in(-.008,.010)]
# dua tali bahu lebar dengan gesper
for sg in(1,-1): tali_bahu(K,'zirah__tali_kulit',R,KZ,sg*1.22,R.ba(0,1.1)-.082,R.ba(1,1.1)-.085,.0160,.0120,.0034,'zirah__besi')
o={n:(m if n.endswith('__pelat') else m[:3]) for n,m in K.hasil().items()}; simpan('zirah.npy',o); jumlah(o)
# ================= pelindung bahu empat lapis, tiap lapis bertepi kain merah =================
B=Bahu(R,sudut=96,panjang=.255,mulai=.004); cs=np.linspace(-.99,.99,41); L1=.236; e=np.linspace(.004,L1,5); m_=0; relief_(KA,'bahu__kulit_dalam',B.F,B.N,cs,np.linspace(0,L1,18),.0046,.0022)
for i in range(4):
    d=.0070; C,lw=deret(-.975,.975,0,19); lamela(KA,'bahu__pelat',B.F,B.N,C,lw,0*C+max(e[i]-.010,.002),0*C+e[i+1]-.004,dasar=d+.0034,bb=1,ol=.35,**{k:v for k,v in atr.items() if k not in('dasar','bawah_luar')},bawah_luar=True); m_+=19
    q=di_permukaan(B.F,B.N,cs,0*cs+e[i+1]-.002,d+.0068); fk=lambda a,b,i=i:B.F(a,b); relief_(KA,'bahu__tepi_merah',B.F,B.N,cs,np.linspace(e[i+1]-.013,e[i+1]+.004,4),d+.0066,.0020)
g=np.concatenate([di_permukaan(B.F,B.N,cs,0*cs+.001,.0086),di_permukaan(B.F,B.N,0*e+.99,e,.0100)[1:],di_permukaan(B.F,B.N,cs[::-1],0*cs+L1+.003,.0100)[1:],di_permukaan(B.F,B.N,0*e-.99,e[::-1],.0100)[1:-1]]); tepi_pipa(KA,'bahu__tepi_merah',g,.0052,halus=.8)
for c in(-.42,.42):
    cc=np.array([c]*2); p=di_permukaan(B.F,B.N,cc,np.array([.020,.002]),.0150); e_=p[1]+u_(p[1]-p[0])*.016; e_=KZ.tempel(e_-[.004,0,0],.0120); nn_=B.N(cc,np.array([.020,.002])); KA.pipa('bahu__tali_kulit',Cs(np.arange(4),np.stack([p[0]-nn_[0]*.004,p[1],(p[1]+e_)/2+nn_[1]*.002,e_]))(np.linspace(0,3,12)),.0036,ns=6)
B_=KA.hasil(); B_={n:sambung([(m if n.endswith('__pelat') else m[:3]),tuple(cermin([m if n.endswith('__pelat') else m[:3]])[0])]) for n,m in B_.items()}; print('lempeng bahu',2*m_); simpan('bahu.npy',B_); jumlah(B_)
