# helm kulit berlak: kerucut dengan undakan di bawah, dua bilah penutup sambungan, pelat dahi, pet berujung tiga, kumparan dan tabung, rambut hitam di sekeliling ujung tombak; kain tengkuk dan telinga berpaku -> kepala.npy
from toolkit import *
K=Kaku(); rng=np.random.default_rng(8); pi=np.pi; M=Mangkuk(np.array([0,.20,.25,.31,.50,.70,.88,1.]),np.array([0,.040,.047,.056,.088,.120,.147,.164]),np.array([1.,.985,.960,.905,.735,.545,.375,.285]),YR=.028,ZC=.002,AX=.1060,AF=.1230,AB=.1225); print('kepala ke helm mm',M.jarak_kepala()); a=np.linspace(0,2*pi,77); LK_,KU='lak_hitam','kuningan'
K.lembar('kabuto_mangkuk__'+LK_,M,a,np.linspace(0,1,32),0.,.0016,M.luar); K.lembar('kabuto_dalam__kain_biru',M,np.linspace(0,2*pi,49),np.linspace(.01,.98,16),-.0054,.0042,M.luar)
K.pipa('kabuto_mangkuk__'+KU,M(a[:-1],.005,.0022),.0030,True,ns=7); K.pipa('kabuto_mangkuk__'+KU,M(a[:-1],.245,.0016),.0017,True,ns=6)
for t0 in(0,pi):      # bilah kuningan di atas sambungan kiri dan kanan
    K.lembar('kabuto_mangkuk__'+KU,lambda u,s,t0=t0:M(t0+u*(.085+.03*s),s),np.linspace(-1,1,5),np.linspace(.27,.985,20),.0022,.0012,M.luar); K.pipa('kabuto_mangkuk__'+KU,M(t0+0*np.linspace(0,1,20),np.linspace(.27,.985,20),.0040),.0017,ns=6)
    for s in(.36,.52,.68,.84): p=M(np.array([t0]),np.array([s]),.0052); paku(K,'kabuto_mangkuk__'+KU,p,u_(M.luar(p)),.0032,.0020)
for t in np.linspace(0,2*pi,19)[:-1]+.17: p=M(np.array([t]),np.array([.12]),.0018); paku(K,'kabuto_mangkuk__'+KU,p,u_(M.luar(p)),.0036,.0024)
# pelat dahi dengan dua lengkung mata, dan pet kecil berujung tiga
T=np.linspace(-.98,.98,49); tr=.0260-.0135*np.exp(-((np.abs(T)-.40)/.20)**2)-.010*ss((np.abs(T)-.80)/.18)
def Al(t,v): t,v=np.broadcast_arrays(np.asarray(t,float),np.asarray(v,float)); d=np.interp(t,T,tr)*v; return M(t,.05*(1-v),.0024)-np.stack([0*d,d,-.05*d],-1)
K.lembar('kabuto_dahi__'+LK_,Al,T,np.linspace(0,1,6),0.,.0016,M.luar); K.pipa('kabuto_dahi__'+KU,Al(T,1.)+u_(M.luar(Al(T,1.)))*.0008,.0021,ns=6)
TP=np.linspace(-.92,.92,49); pj=.0230*np.clip(1-(np.abs(TP)/.92)**3,0,1)**.7+.0065*np.exp(-(TP/.09)**2)+.0050*np.exp(-((np.abs(TP)-.52)/.09)**2)+.0015
def Pt(t,v): t,v=np.broadcast_arrays(np.asarray(t,float),np.asarray(v,float)); q=M(t,.060+0*t,.0016); e=np.stack([np.sin(t),0*t,np.cos(t)],-1); l=np.interp(t,TP,pj)*v; return q+e*l[...,None]-np.stack([0*l,.18*l,0*l],-1)
relief_(K,'kabuto_dahi__'+LK_,Pt,arah_luar(Pt,lambda Q:0*Q+[0,1.,0]),TP,np.linspace(0,1,5),0.,.0018,uv=False); K.pipa('kabuto_dahi__'+KU,Pt(TP,1.)+[0,.0008,0],.0018,ns=6)
# kumparan, tabung, rambut, dan ujung tombak
y0=M.YR+M.H; rr=lambda *x:np.array(x); prof=rr(.0315,.0325,.0265,.0235,.0240,.0290,.0340,.0345,.0330); yp=y0+rr(-.004,.000,.004,.012,.020,.028,.032,.035,.036); balok(K,'kabuto_kumparan__'+KU,yp,prof,prof*1.06,2.,z=M.ZC,nn=24)
yt=y0+.034; balok(K,'kabuto_kumparan__besi',yt+rr(0,.001,.100,.101),.0052,.0052,2.,z=M.ZC,nn=10); balok(K,'kabuto_kumparan__'+KU,yt+rr(.086,.087,.094,.100,.103),rr(.012,.019,.0205,.014,.006),rr(.012,.019,.0205,.014,.006),2.,z=M.ZC,nn=18)
balok(K,'kabuto_kumparan__besi',yt+rr(.100,.104,.120,.140,.168),rr(.0035,.0045,.0085,.0070,.0006),rr(.0035,.0040,.0040,.0030,.0006),2.,z=M.ZC,nn=10)
for i in range(130): f=i*2.39996; r=.25+.75*np.sqrt(rng.uniform()); L=.074+rng.uniform(-.008,.008); e=np.array([np.cos(f),0,np.sin(f)])*r; c=np.array([0,yt+.094,M.ZC]); K.pipa('kabuto_rambut__rambut_hitam',c+np.array([e*.012,e*.026+[0,-.004,0],e*.033+[0,-.5*L,0],e*.036+[0,-L,0]]),.0027,ns=5)
# kain tengkuk dan kedua penutup telinga
q=np.load(SINI+'luar_zirah.npz'); KZ=Kulit(np.minimum(q['zr'],.2),q['lo'],float(q['h'])); A0=W(38); LT=.235; F_,N_=tirai_bahu(M,A0,LT,KZ,jarak=.0110,pinggang=.006,mekar=.060); at_=dict(bahan='kain_kuning',lis='kain_lis',bahan_paku='paku_putih'); n_=0
n_+=lembar_paku(K,'kabuto_leher',F_,N_,W(101),W(259),.0,.985,.145,LT,.0,.0058,tepi=(0,1,1,1),lebar=.022,jarak=.034,na=41,nv=17,**at_)
for sg in(1,-1): n_+=lembar_paku(K,'kabuto_telinga',F_,N_,np.mod(sg*W(40),2*pi),np.mod(sg*W(106),2*pi),.0,.80,.130,LT,.0072,.0058,tepi=(0,1,1,1),lebar=.020,jarak=.034,na=21,nv=17,**at_)
print('paku kain helm',n_); KT=Kulit(np.load(SINI+'medan.npz')['dT'],np.array([-.47,yF-.04,-.40]),.004); pt=np.array([[.070,-.096,.050],[.038,-.124,.078],[0,-.132,.090],[-.038,-.124,.078],[-.070,-.096,.050]]); pt=np.vstack([F_(np.array([W(50)]),np.array([.44])),pt,F_(np.array([2*pi-W(50)]),np.array([.44]))]); c=Cs(np.arange(7),pt)(np.linspace(0,6,50)); c[5:-5]=KT.tempel(c[5:-5],.0034,4); K.pipa('kabuto_tali__kain_biru',N.gaussian_filter1d(c,1.5,axis=0,mode='nearest'),.0030,ns=6); p=c[25]; K.bola('kabuto_tali__kain_biru',p+[0,-.002,.003],.0068,(1.2,1,.9),1)
for sg in(1,-1): K.pipa('kabuto_tali__kain_biru',np.array([p+[0,-.002,.004],p+[sg*.007,-.020,.010],p+[sg*.010,-.046,.010]]),.0024,ns=5)
o={n:m[:3] for n,m in K.hasil().items()}; simpan('kepala.npy',o); jumlah(o)
