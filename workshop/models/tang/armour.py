# zirah badan menurut patung makam Zheng Rentai (664): badan kulit, dua panel dada bertombol, tali tengah, bagian perut, rok dua lembar, pelindung bahu berkepala binatang -> zirah.npy, bahu.npy
from toolkit import *
K=Kaku(); KA=Kaku(); R=Rompi(jarak=.0062,leher=lambda z:-.142-.34*z,XB=.158); F0,N0=(lambda c,s:R.F(0,c,s)),(lambda c,s:R.N(0,c,s)); F1,N1=(lambda c,s:R.F(1,c,s)),(lambda c,s:R.N(1,c,s)); YB=-.600; SB=YB-R.YL
with antre(): R.alas('zirah__kulit_merah',-.640,5200,.0060)
KZ=Kulit(np.minimum(R.zr,.2),R.lo,R.h); KB=Kulit(R.bz,R.lo,R.h)
# tepi berlapis krem: leher dan lubang lengan
tepi_pipa(K,'zirah__pinggir',KZ.tempel(R.garis_leher(),.0014,2),.0050,halus=1.2); np.save(SINI+'leher.npy',R.garis_leher())
for sg in(1,-1): tepi_pipa(K,'zirah__pinggir',KZ.tempel(R.garis_lengan(sg),.0014,2),.0046,tutup=False,halus=1.2); tepi_pipa(K,'zirah__pinggir',KB.tempel(R.garis_ketiak(sg,-.004),.0014,2),.0042,tutup=False,halus=1.)
# ================= dua panel dada: biru hijau, tepi emas berlekuk di sisi dalam, tombol emas di tengah =================
t=np.linspace(0,2*np.pi,73)[:-1]; LK=R.LK
def garis(sg):      # kotak membulat 11,5 x 14 cm; sisi dalam bergelombang empat
    sq=lambda v,p:np.sign(v)*np.abs(v)**p; x=sq(np.cos(t),.62)*.0575; y=sq(np.sin(t),.62)*.070; w=np.clip((-np.cos(t)-.30)/.25,0,1); x=x+w*(.0072*np.abs(np.sin(np.pi*(y/.140+.5)*4))-.0060); x=x-.010*np.clip(-y/.070,0,1)*np.sign(x)*.6; return np.stack([sg*x/LK,y],1)
CP=(1.10,.090)
for sg in(1,-1):
    c=np.array([sg*CP[0],CP[1]]); panel_(K,'zirah__panel',F0,N0,c,garis(sg),lambda r:.0012+.0052*(1-r**2.4),.0016,9,'emas',.0029)
    G=panel_(K,'zirah__emas',F0,N0,c,np.stack([.0185*np.cos(t[::2])/LK,.0185*np.sin(t[::2])],1),lambda r:.0066+.0095*np.sqrt(np.clip(1-(r*.98)**2,0,1))*(r<.72)+.0026*(r>=.72),.0008,11)
    t2=np.linspace(0,2*np.pi,25)[:-1]; K.pipa('zirah__emas',di_permukaan(F0,N0,c[0]+.0262*np.cos(t2)/LK,c[1]+.0262*np.sin(t2),.0075),.0013,True,ns=5)
    # lengkung tebal di bawah dada
    a=np.linspace(-.12,1.06,26); cc=sg*(.10+2.35*np.clip(a,0,1.1)); ss2=-.006-.020*np.sin(np.pi*np.clip(a,0,1))**.8+.060*np.clip(a-.72,0,1)**1.2
    for o_,r_,b_ in((.0026,.0046,'pinggir'),): K.pipa('zirah__'+b_,N.gaussian_filter1d(di_permukaan(F0,N0,cc[3:],ss2[3:],o_),1.,axis=0,mode='nearest'),r_,ns=7)
# panel punggung: satu lembar emas bertepi, tanpa bukti dari foto
t3=np.linspace(0,2*np.pi,81)[:-1]; sq=lambda v,p:np.sign(v)*np.abs(v)**p; panel_(K,'zirah__kulit_emas',F1,N1,np.array([0,.085]),np.stack([sq(np.cos(t3),.5)*2.05,sq(np.sin(t3),.5)*.082],1),lambda r:.0012+.0022*(1-r**6),.0016,9,'pinggir',.0034)
# ================= tali: dua tali tegak dari kerah ke bawah dada, melingkari badan, lalu turun ke sabuk =================
sT=R.ba(0,0.)-.004; SC=-.034
for sg in(1,-1):
    s=np.linspace(sT,SC,26); g=di_permukaan(F0,N0,0*s+sg*.085,s,.0042); K.pipa('zirah__tali_zirah',g,.0044,ns=7); K.bola('zirah__tali_zirah',g[0],.0060,(1,1,1),1)
    s=np.linspace(SC-.008,SB+.010,20); K.pipa('zirah__tali_zirah',di_permukaan(F0,N0,sg*(.055+.05*np.sin(np.pi*np.linspace(0,1,20))),s,.0058),.0032,ns=7)
c=np.linspace(0,3.5,40)
q=np.concatenate([di_permukaan(F0,N0,c,0*c+SC,.0046),di_permukaan(F1,N1,c[::-1][1:],0*c[1:]+SC,.0046),di_permukaan(F1,N1,-c[1:],0*c[1:]+SC,.0046),di_permukaan(F0,N0,-c[::-1][1:-1],0*c[1:-1]+SC,.0046)]); tepi_pipa(K,'zirah__tali_zirah',q,.0044,halus=1.5); tepi_pipa(K,'zirah__tali_zirah',q-[0,.0086,0],.0038,halus=1.5)
K.bola('zirah__tali_zirah',di_permukaan(F0,N0,0.,SC-.004,.0096),.0105,(1.25,.95,.75),2)
for sg in(1,-1):      # lingkaran simpul di kiri dan kanan
    tt=np.linspace(0,2*np.pi,21); K.pipa('zirah__tali_zirah',di_permukaan(F0,N0,sg*(.30+.24*np.cos(tt)),SC-.004+.0095*np.sin(tt),.0088),.0032,ns=6)
# tali bahu bergesper: kulit krem dari punggung lewat bahu ke tepi atas panel
for sg in(1,-1):
    x0=sg*1.02; s=np.linspace(CP[1]+.056,R.ba(0,x0)+.004,16); s1=np.linspace(R.ba(1,x0)+.004,.150,14); Pq=np.concatenate([di_permukaan(F0,N0,0*s+x0,s,.0066),di_permukaan(F1,N1,0*s1+x0,s1,.0066)]); Nq=np.concatenate([N0(0*s+x0,s),N1(0*s1+x0,s1)]); Pq=KZ.tempel(Pq,.0034); Pq=N.gaussian_filter1d(Pq,1.2,axis=0,mode='nearest'); Nq=KZ.n(Pq); T_=u_(np.gradient(Pq,axis=0)); X_=u_(np.cross(T_,Nq)); m=len(Pq); f=dari_tabel(np.arange(m)*1.,np.array([-1.,1.]),np.stack([Pq-X_*.0105,Pq+X_*.0105],1)); fn=dari_tabel(np.arange(m)*1.,np.array([-1.,1.]),np.stack([Nq,Nq],1)); relief_(K,'zirah__tali_kulit',f,fn,np.arange(m)*1.,np.linspace(-1,1,4),0.,.0026)
    for i0 in(2.2,): p=np.array([f(np.array(i0+a),np.array(b))+fn(np.array(i0+a),np.array(b))*.0040 for a,b in((-.9,-1.3),(-.9,1.3),(1.6,1.3),(1.6,-1.3))]); p=np.concatenate([np.linspace(p[i],p[(i+1)%4],4)[:-1] for i in range(4)]); K.pipa('zirah__emas',p,.0021,True,ns=6); K.pipa('zirah__emas',np.array([f(np.array(i0+a),np.array(0.))+fn(np.array(i0+a),np.array(0.))*.0052 for a in(-.9,.4,1.7)]),.0015,ns=5)
# ================= bagian perut: kulit emas bertombol bunga, dari tali dada ke sabuk =================
for F_,N_,k in((F0,N0,0),(F1,N1,1)): relief_(K,'zirah__kulit_perut',F_,N_,np.linspace(-3.52,3.52,57),np.linspace(SC-.014,SB-.010,10),lambda c,s:.0010+.0012*np.sin(np.pi*np.clip((SC-.014-s)/(SC-SB-.004),0,1)),.0014,tepi=(1,1,0,0))
t4=np.linspace(0,2*np.pi,41)[:-1]
for k,L in((0,(-2.45,-1.25,1.25,2.45)),(1,(-2.45,-1.25,0,1.25,2.45))):
    for x in L: F_,N_=(F0,N0) if k==0 else (F1,N1); rb=.0175*(1+.13*np.cos(8*t4)); panel_(K,'zirah__bunga',F_,N_,np.array([x,(SC+SB)/2-.004]),np.stack([rb*np.cos(t4)/LK,rb*np.sin(t4)],1),lambda r:.0030+.0016*(1-r**2),.0010,5,'emas',.0014); p=di_permukaan(F_,N_,np.array([x]),np.array([(SC+SB)/2-.004]),.0055); paku(K,'zirah__emas',p,N_(np.array([x]),np.array([(SC+SB)/2-.004])),.0052,.0036)
o={n:(m[:4] if n.endswith(('panel','kulit_perut','kulit_emas')) else m[:3]) for n,m in K.hasil().items()}; 
for n,m in lapis.items(): o[n]=sambung([o[n][:3],m[:3]]) if n in o else m[:3]
simpan('zirah.npy',o); jumlah(o)
# ================= pelindung bahu: kulit berbentuk kepala binatang; moncongnya menghadap ke lengan =================
B=Bahu(R,sudut=92,panjang=.24,mulai=.010); mj=B.maju; G2=lambda c,s,c0,s0,rc,rs:np.exp(-((c-c0)/rc)**2-((s-s0)/rs)**2)
def tinggi(c,s):
    a=np.abs(c); h=.0100-.0030*ss((s-.02)/.08)+.0035*np.clip(1-a**4,0,1); h=h+.0180*G2(a,s,0,.118,.26,.030)+.0120*G2(a,s,0,.088,.20,.034)      # moncong
    h=h+.0120*G2(a,s,.36,.060,.13,.0115)-.0045*G2(a,s,.36,.060,.060,.0055)+.0052*G2(a,s,.40,.060,.045,.0045)      # mata: kelopak dan biji
    h=h+.0105*np.exp(-((s-(.036+.030*(a-.22)**2*3))/.0070)**2)*np.exp(-((a-.36)/.25)**4)      # alis
    h=h+.0060*np.exp(-((s-.1255-.040*a**1.5)/.0055)**2)*(a<.62)*np.clip((.62-a)/.2,0,1)+.0040*G2(a,s,.15,.118,.055,.0060)*1.3      # bibir dan lubang hidung
    h=h+.0034*np.sin(a*26+s*120)*np.clip((a-.58)/.15,0,1)*np.clip((.95-a)/.1,0,1)      # surai di samping
    return h
us=np.linspace(-.98,.98,51); vs=np.linspace(.0,.142,33); relief_(KA,'bahu__kulit_binatang',B.F,B.N,us,vs,tinggi,.0020); P_=lambda a,b,o=.0008:di_permukaan(B.F,B.N,a,b,tinggi(np.asarray(a,float),np.asarray(b,float))+o)
g=np.concatenate([P_(us,0*us+.0),P_(0*vs+.98,vs)[1:],P_(us[::-1],0*us+.142)[1:],P_(0*vs-.98,vs[::-1])[1:-1]]); tepi_pipa(KA,'bahu__pinggir',g[::2],.0036,halus=1.)
for sg in(1,-1): p=P_(np.array([sg*.40]),np.array([.060]),.0006); paku(KA,'bahu__emas',p,B.N(np.array([sg*.40]),np.array([.060])),.0060,.0042); tt=np.linspace(0,2*np.pi,21)[:-1]; KA.pipa('bahu__emas',P_(sg*.37+.088*np.cos(tt),.060+.0112*np.sin(tt),.0010),.0016,True,ns=5)
for sg in(1,-1):      # taring di sudut mulut
    a=np.linspace(0,1,7); KA.pipa('bahu__gigi',P_(sg*(.34+.03*a),.134+.020*a,.0010),.0042*(1-a)**.6+.0006,ns=6)
for m in(-.45,.45):      # tali kulit yang menahan pelindung bahu pada zirah badan
    c=np.array([m]*2); p=B.F(c,np.array([.016,.003])); n_=B.N(c,np.array([.016,.003])); p=p+n_*(tinggi(c,np.array([.016,.003]))[:,None]+.0036); e=p[1]+u_(p[1]-p[0])*.013; e=KZ.tempel(e+[-.004,0,0],.0036); KA.pipa('bahu__tali_kulit',Cs(np.arange(4),np.stack([p[0]-n_[0]*.0024,p[1],(p[1]+e)/2+n_[1]*.001,e]))(np.linspace(0,3,12)),.0030,ns=6)
B_=KA.hasil(); B_={n:sambung([m[:4],tuple(cermin([m[:4]])[0])]) if n.endswith('binatang') else sambung([m[:3],tuple(cermin([m[:3]])[0])]) for n,m in B_.items()}; simpan('bahu.npy',B_); jumlah(B_)
