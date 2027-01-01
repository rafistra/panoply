# zirah badan: 332 lempeng. Empat baris keliling (44 kolom), dua panel dada 4 x 9, satu panel punggung 4 x 21; baris bawah menindih dari luar -> zirah.npy. Pelindung bahu 2 x 252 lempeng (12 baris x 21) -> bahu.npy
from toolkit import *
K=Kaku(); KA=Kaku(); rng=np.random.default_rng(4); R=Rompi(jarak=.0060,leher=lambda z:-.152-.34*z,XB=.158); YB=-.592; SB=YB-R.YL; n_lempeng=0
with antre(): R.alas('zirah__kulit_dalam',YB-.010,5600,.0050)
KZ=Kulit(np.minimum(R.zr,.2),R.lo,R.h); KB=Kulit(R.bz,R.lo,R.h); atr=dict(bawah_luar=False,dasar=.0010,A=.0020,V=.0030,teb=.0012,cembung=.0008,bulat=(0.,0.),nu=3,nv=4,rng=rng)
def baris(k,a,b,n,S0,S1,ol=.45,**kw):      # n lempeng dari kolom a ke b; S0/S1 fungsi kolom
    global n_lempeng; C,lw=deret(a,b,0,n); bb=1 if k==0 else -1; lamela(K,'zirah__pelat',lambda c,s:R.F(k,c,s),lambda c,s:R.N(k,c,s),C,lw,S0(C),S1(C),bb=bb,ol=ol,**(atr|kw)); n_lempeng+=n
e=np.linspace(0,SB,5)      # empat baris keliling dari garis ketiak ke pinggang
for i in range(4):
    for k in(0,1):
        for sg in(1,-1): baris(k,sg*.015,sg*3.5,11,lambda c,i=i:0*c+e[i]-.001,lambda c,i=i:0*c+e[i+1]-(.019 if i<3 else .0))
XD=R.XT-.06
for sg in(1,-1):      # dua panel dada
    for i in range(4): at=lambda c,i=i:(R.ba(0,c)-.006)*(4-i)/4; baris(0,sg*.03,sg*XD,9,lambda c,at=at:at(c),lambda c,i=i:(R.ba(0,c)-.006)*(3-i)/4-.019)
for i in range(4): baris(1,-XD,XD,21,lambda c,i=i:(R.ba(1,c)-.006)*(4-i)/4,lambda c,i=i:(R.ba(1,c)-.006)*(3-i)/4-.019)
print('lempeng badan',n_lempeng); assert n_lempeng==332
# tepi kulit dan belahan depan
tepi_pipa(K,'zirah__tepi_kulit',KZ.tempel(R.garis_leher(),.0030,2),.0050,halus=1.2)
for sg in(1,-1): tepi_pipa(K,'zirah__tepi_kulit',KZ.tempel(R.garis_lengan(sg),.0028,2),.0048,tutup=False,halus=1.2); tepi_pipa(K,'zirah__tepi_kulit',KB.tempel(R.garis_ketiak(sg,-.002),.0030,2),.0046,tutup=False,halus=1.)
a=np.linspace(0,2*np.pi,97)[:-1]; tepi_pipa(K,'zirah__tepi_kulit',R.cincin(0*a+YB-.004,a)+np.stack([np.sin(a),0*a,np.cos(a)],-1)*.0035,.0048,halus=1.5)
s=np.linspace(SB-.004,R.ba(0,0.)-.004,40); pita_di(K,'zirah__tepi_kulit',R.F(0,0*s,s),R.N(0,0*s,s),.0105,.0022,.0052)
for s0 in np.linspace(SB+.035,R.ba(0,0.)-.030,6):      # ikatan kulit di belahan depan
    p=R.F(0,np.array(0.),np.array(s0)); n_=R.N(0,np.array(0.),np.array(s0)); x=np.array([1.,0,0]); K.bola('zirah__tali_kulit',p+n_*.0098,.0052,(1.1,.9,.8),1)
    for sg in(1,-1): K.pipa('zirah__tali_kulit',np.array([p+n_*.0090,p+n_*.0096+x*sg*.013+[0,.002,0],p+n_*.0066+x*sg*.021]),.0021,ns=5); K.pipa('zirah__tali_kulit',np.array([p+n_*.0098,p+n_*.0110+x*sg*.008-[0,.012,0],p+n_*.0090+x*sg*.011-[0,.026,0]]),.0018,ns=5)
# dua tali bahu dari punggung ke gelang di panel dada
for sg in(1,-1):
    sA=R.ba(0,sg*1.35)-.062; f,fn=tali_bahu(K,'zirah__tepi_kulit',R,KZ,sg*1.35,sA,R.ba(1,sg*1.35)-.075,.0125,.0085,.0030)
    w=np.linspace(0,2*np.pi,21)[:-1]; c=f(np.array(0.),np.array(0.)); n_=fn(np.array(0.),np.array(0.)); up=u_(f(np.array(1.),np.array(0.))-c); K.pipa('zirah__besi',c-up*.007+n_*.0015+np.outer(np.cos(w),np.cross(up,n_))*.0125+np.outer(np.sin(w),up)*.0105,.0024,True,ns=7)
o={n:(m if n.split('__')[1].startswith('pelat') else m[:3]) for n,m in K.hasil().items()}
for n,m in lapis.items(): o[n]=m[:3]
simpan('zirah.npy',o); jumlah(o)
# ================= pelindung bahu dan lengan atas =================
B=Bahu(R,sudut=100,panjang=.300,mulai=.006); nb_=12; L0,L1=.004,.282; e=np.linspace(L0,L1,nb_+1); cs=np.linspace(-.99,.99,41); m_=0
relief_(KA,'bahu__kulit_dalam',B.F,B.N,cs,np.linspace(0,L1+.004,20),.0042,.0022)
for i in range(nb_):
    mj=B.maju; C,lw=deret(-.985,.985,0,21); lamela(KA,'bahu__pelat_kecil',B.F,B.N,C,lw,0*C+e[i],0*C+e[i+1]+(.014 if i<nb_-1 else .0),bb=1,ol=.45,**(atr|dict(dasar=.0066,nv=3))); m_+=21
print('lempeng bahu',2*m_); assert 2*m_==504
g=np.concatenate([di_permukaan(B.F,B.N,cs,0*cs+.000,.0070),di_permukaan(B.F,B.N,0*e+.99,e+.002,.0070)[1:],di_permukaan(B.F,B.N,cs[::-1],0*cs+L1+.004,.0070)[1:],di_permukaan(B.F,B.N,0*e-.99,e[::-1]+.002,.0070)[1:-1]]); tepi_pipa(KA,'bahu__tepi_kulit',g,.0042,halus=.8)
for c in(-.45,.45):      # tali ke zirah badan
    cc=np.array([c]*2); p=di_permukaan(B.F,B.N,cc,np.array([.018,.002]),.0120); e_=p[1]+u_(p[1]-p[0])*.014; e_=KZ.tempel(e_-[.004,0,0],.0075); n_=B.N(cc,np.array([.018,.002])); KA.pipa('bahu__tali_kulit',Cs(np.arange(4),np.stack([p[0]-n_[0]*.0030,p[1],(p[1]+e_)/2+n_[1]*.002,e_]))(np.linspace(0,3,12)),.0030,ns=6)
p=di_permukaan(B.F,B.N,np.array([.99*mj,-.99*mj]),np.array([.262,.262]),.0078)      # pita di bawah lengan
B_=KA.hasil(); B_={n:sambung([(m if n.split('__')[1].startswith('pelat') else m[:3]),tuple(cermin([m if n.split('__')[1].startswith('pelat') else m[:3]])[0])]) for n,m in B_.items()}; simpan('bahu.npy',B_); jumlah(B_)
