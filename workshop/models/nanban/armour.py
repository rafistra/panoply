# pelat dada berusuk tengah dengan ujung bawah runcing, pelat punggung, tali pinggang besar, rok sembilan panel, tali bahu kulit -> badan.npy, kain.npy
from toolkit import *
ga=dict(lak='besi_coklat',lakkecil='besi_coklat',lakkrisan='besi_coklat',tali_hitam='tali_biru',kulit_nila='kulit_coklat')
KN=dasar('kain')|ambil(saring(dasar('kaki'),'suneate','waraji'),tali_hitam='tali_biru')|ambil(saring(dasar('kaki'),'haidate'),kain_kesemek='brokat',tali_hitam='tali_biru',lakkrisan='lak',lakkecil='lak')|ambil(dasar('kote'),**ga)|ambil(dasar('bahu'),**ga); simpan('kain.npy',KN)
Q=titik(saring(KN,'shitagi','hakama')); K=Kaku(); KW=Kaku()
def ubah(y,AX,ZF,ZB): p=-y; return AX*np.interp(p,[.25,.40,.52,.60],[1.,.99,.97,.99]),ZF+np.interp(p,[.22,.30,.42,.54,.62,.72],[.000,.004,.014,.036,.032,.012]),ZB+np.interp(p,[.22,.35,.5,.62],[0,.004,.002,0])
T=Badan(Q,.0040,ubah,bibir=0.); ZA=lambda d:np.abs(d)
S1=pelat_badan(K,'do',T,88,garis((0,-.268),(20,-.262),(38,-.236),(47,-.229),(54,-.250),(66,-.330),(78,-.392),(88,-.408)),garis((0,-.712),(12,-.686),(35,-.640),(62,-.600),(88,-.584)),'besi_coklat',tam=lambda d,y,x:.0145*np.clip(1-np.abs(x)/.105,0,1)**1.35*ss((-.235-y)/.10),nu=73,nv=41,tepi=('lak',.0036),dalam='lak')
S2=pelat_badan(K,'do',T,94,garis((0,-.214),(22,-.212),(38,-.206),(52,-.230),(66,-.320),(80,-.392),(94,-.410)),garis((0,-.590),(94,-.590)),'besi_coklat',tam=lambda d,y,x:.009*ss((-.566-y)/.022),nu=57,nv=33,belakang=True,tepi=('lak',.0040),off=.0006,dalam='lak')
# engsel di kiri pemakai, dua ikatan di kanan
for y in(-.445,-.535):
    c=T(W(89),y,.0042); K.pipa('do__besi_gelap',np.array([c+[0,.020,0],c-[0,.020,0]]),.0036,ns=8)
    for s_ in(-1,1):
        for h in(-.012,.012): biji(K,'do__besi_gelap',T(W(89+s_*5),y+h,.0052),.0024)
for y in(-.440,-.520): q=T(W(np.linspace(-80,-104,11)),y,.0095); K.pipa('do__tali_biru',q,.0028,ns=6); simpul(K,'do__tali_biru',T(W(-90),y,.0125),T(W(-90),y,1.)-T(W(-90),y),[0,1,0],.026,.0025,1.,6)
# tali pinggang besar mengikuti ujung runcing
a=np.linspace(-.985,.985,90); q,_=tata(S1,a,np.full(90,.982),.0125,rd); K.pipa('do__tali_besar',q,.0088,ns=10)
for sg in(1,-1):
    e=q[-1 if sg>0 else 0]; c=e+u_((e-OO)*[1,0,1])*.004; K.bola('do__tali_besar',c,.0165,(1,1.05,1),2); K.pipa('do__tali_besar',T(W(sg*np.linspace(88,118,14)),np.linspace(c[1],-.566,14),.0120),.0060,ns=8); r=np.linspace(0,2*np.pi,19)[:-1]; o=T(W(sg*120),-.566,.0115); n=u_((o-OO)*[1,0,1]); t_=np.array([n[2],0,-n[0]]); K.pipa('do__kuningan',o+np.outer(np.cos(r)*.011,t_)+np.outer(np.sin(r)*.011,[0,1,0]),.0022,True,ns=6)
# tali bahu kulit bertepi lekuk, diikat ke dua lubang di dada; sayap bahu kecil; kerah berdiri
Qb=np.concatenate([Q,titik(saring(KN,'bahukain'))]); TB=TaliBahu(T,Qb,-.272,-.238,XT=.105,XL=.024,od=.011,op=.011); us=np.linspace(TB.p0,TB.p1,40); lk=lambda a:1+.07*np.cos((a-TB.p0)/(TB.p1-TB.p0)*2*np.pi*3); SB=lambda a,b:TB(a,np.asarray(b)*lk(np.asarray(a))); vs=np.linspace(-1,1,7); KW.lembar('do__kulit_coklat',SB,us,vs,0.,.0036,TB.luar); A_,V_=tepian(SB,us,vs); q,_=tata(SB,A_,V_,.0018,TB.luar); KW.pipa('do__lak',q,.0024,True,ns=6)
for b in(-.35,.35): q,n=tata(TB,TB.di(.05),b,.0040,TB.luar); KW.bola('do__tali_biru',q,.0052,(1,1,1),1); p=T.titik(.105+.024*b,-.290,.0075); KW.pipa('do__tali_biru',Cs([0,1,2],np.array([q,(q+p)/2+[0,0,.006],p]))(np.linspace(0,2,9)),.0034,ns=7); KW.bola('do__tali_biru',p,.0056,(1,1,1),1)
p0=TB(TB.di(.52),1.); Sy=lambda a,v:np.stack(np.broadcast_arrays(p0[0]-.006+.062*np.asarray(v,float),p0[1]+.0075-.034*np.abs(v)**1.5-.010*np.abs(a)**2,p0[2]+.050*np.asarray(a,float)*(1+.12*np.asarray(v,float))),-1); sisik(KW,'do',Sy,3,lambda Q:np.array([.3,1,0])+0*Q,'odoshi_biru',nu=13,tumpuk=.0030,mimi='tali_biru')
duakali(K,KW); n_=titik({'m':MANEKIN['manekin']},.004); Sk=lambda a,v:np.stack(np.broadcast_arrays(.088*np.sin(np.asarray(a,float)*W(70)),-.196+.040*np.asarray(v,float)-.012*np.abs(a)**2,-.045-.080*np.cos(np.asarray(a,float)*W(70))),-1); us=np.linspace(-1,1,25); vs=np.linspace(0,1,5); K.lembar('do__kulit_coklat',Sk,us,vs,0.,.0032,lambda Q:(Q-[0,0,-.02])*[1,0,1]); A_,V_=tepian(Sk,us,vs); q,_=tata(Sk,A_,V_,.0016,lambda Q:(Q-[0,0,-.02])*[1,0,1]); K.pipa('do__lak',q,.0024,True,ns=6)
# rok: tali gantung panjang, lima tingkat
yt=lambda t:float(garis((0,-.712),(12,-.686),(35,-.640),(62,-.600),(88,-.584))(np.degrees((t+np.pi)%(2*np.pi)-np.pi)))
PN=rok(K,'do',T,[0,34,68,112,160,-160,-112,-68,-34],[-.752,-.712,-.680,-.672,-.672,-.672,-.672,-.680,-.712],[-.965,-.940,-.908,-.900,-.900,-.900,-.900,-.908,-.940],[.070,.060,.058,.072,.062,.062,.072,.058,.060],[.084,.080,.076,.084,.080,.080,.084,.076,.080],titik(saring(KN,'hakama','haidate'),.006),lambda S,r,j:sisik(K,'do',S,5,r,'odoshi_biru',nu=13,tumpuk=.0042,mimi='tali_biru',hishi=('tali_biru',3)),tali='tali_biru',kolom_tali=np.linspace(-.93,.93,15),rt=.0023,sela=.0040,yt=yt)
D=K.hasil(); simpan('badan.npy',D); jumlah(D)
