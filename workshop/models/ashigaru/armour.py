# baju, pembebat betis, lengan berpelat kecil, pelat badan polos berlambang, rok tujuh panel, sabuk, kotak peluru, tali bekal, pelantak cadangan -> kain.npy, badan.npy
from toolkit import *
_d=dasar('kain')|dasar('kote'); _d={n:tuple(m[:3]) for n,m in _d.items()}; siap_kain(_d); KN={n:m for n,m in _d.items() if not n.startswith('kote')}|ambil(saring(dasar('kaki'),'waraji'),tali_hitam='tali_biru'); ko=saring(_d,'kote')|dasar('bahu'); wr_=P['hand']; f_=u_(P['hand']-P['elbow'])
def tanpa_tangan(m): c=np.asarray(m[0])[np.asarray(m[2])].mean(1); c=np.abs(c)*[1,0,0]+c*[0,1,1]; return potong(m,(c-wr_)@f_<-.004)
KT={n:tanpa_tangan(tuple(m[:3])) for n,m in ko.items() if n!='kote__kulit_nila'}; KT=ambil({n:m for n,m in KT.items() if len(m[2])},rantai='kain_kesemek',kulit_nila='kain_kesemek',tali_hitam='tali_biru',tepi_lak='tali_biru'); KN|=KT; K=Kaku(); KW=Kaku()
_ky=sambung([m[:3] for n,m in KN.items() if n.startswith('kyahan')]); _c=np.asarray(_ky[0])[_ky[2]].mean(1); print('kyahan y',_ky[0][:,1].min().round(3),_ky[0][:,1].max().round(3))
for y in(-1.262,-1.47): cincin_kaki(K,'kyahan__tali_biru',rapatkan(rapatkan(_ky)),y)
KN|={n:m[:3] for n,m in K.hasil().items()}; simpan('kain.npy',KN); K=Kaku()
Q=titik(saring(KN,'shitagi','hakama'))
def ubah(y,AX,ZF,ZB): p=-y; return AX*np.interp(p,[.25,.40,.52,.60],[1.,.985,.98,1.]),ZF+np.interp(p,[.22,.32,.44,.54,.61],[.000,.006,.014,.018,.006]),ZB
T=Badan(Q,.0045,ubah,bibir=0.)
S1=pelat_badan(K,'do',T,88,garis((0,-.276),(20,-.270),(38,-.246),(47,-.238),(54,-.262),(66,-.336),(78,-.394),(88,-.410)),garis((0,-.612),(88,-.604)),'lak',nu=65,nv=33,tepi=('lak',.0040))
S2=pelat_badan(K,'do',T,94,garis((0,-.218),(22,-.216),(38,-.208),(52,-.232),(66,-.320),(80,-.392),(94,-.412)),garis((0,-.606),(94,-.604)),'lak',nu=57,nv=25,belakang=True,tepi=('lak',.0040),off=.0006)
for y in(-.450,-.545):
    c=T(W(89),y,.0042); K.pipa('do__besi_gelap',np.array([c+[0,.020,0],c-[0,.020,0]]),.0034,ns=8)
q=T(W(np.linspace(-78,-104,11)),-.500,.0090); K.pipa('do__tali_biru',q,.0030,ns=6); simpul(K,'do__tali_biru',T(W(-90),-.500,.0125),T(W(-90),-.5,1.)-T(W(-90),-.5),[0,1,0],.028,.0027,1.,6)
GD_=GambarPelat(T); GD_.cakram(K,'do__emas_kusam',0,-.424,.0250); [GD_.cakram(K,'do__emas_kusam',.0440*np.sin(x),-.424+.0440*np.cos(x),.0115) for x in np.arange(8)*np.pi/4]
Qb=np.concatenate([Q,titik(saring(KN,'bahukain'))]); TB=TaliBahu(T,Qb,-.276,-.240,XT=.104,XL=.016,od=.010,op=.010); us=np.linspace(TB.p0,TB.p1,70)
for b in(-.62,.62): q,_=tata(TB,us,b,.0035,TB.luar); tw=np.linspace(0,70,70); KW.pipa('do__tali_biru',q,.0058+.0007*np.cos(tw),ns=8)
q,n=tata(TB,TB.di(.05),0.,.0095,TB.luar); KW.pipa('do__kayu_gagang',np.array([q-[.016,0,0],q,q+[.016,0,0]]),[.0040,.0062,.0040],ns=8); p=T.titik(.104,-.300,.0075)
for s_ in(-.010,.010): KW.pipa('do__tali_biru',Cs([0,1,2],np.array([q+[s_*.5,0,0],(q+p)/2+[s_,0,.006],p+[s_,0,0]]))(np.linspace(0,2,9)),.0030,ns=6); KW.bola('do__tali_biru',p+[s_,0,0],.0050,(1,1,1),1)
duakali(K,KW)
PN=rok(K,'do',T,[0,49,101,154,-154,-101,-49],-.682,-.862,[.074,.070,.074,.068,.068,.074,.070],[.086,.082,.088,.082,.082,.088,.082],titik(saring(KN,'hakama'),.006),lambda S,r,j:papan(K,'do',S,3,r,lak='lak',tali='tali_biru',kolom=(-.62,-.21,.21,.62),nu=15,tepi='lak',rt=.0023,tumpuk=.0046),tali='tali_biru',kolom_tali=(-.62,-.21,.21,.62),rt=.0026,sela=.0040,yt=-.600)
sabuk_kain(K,'obi__kain_putih',T,-.540,-.598,.0085,0,.100,.0110)
# kotak peluru di pinggang kanan belakang
t=W(-142); c=T(t,-.585,.0125+.035); n=u_((c-OO)*[1,0,1]); R=np.stack([np.cross([0,1,0],n),[0,1,0],n],1); superkotak(K,'doran__lak',c-[0,.004,0],R,(.068,.046,.033)); superkotak(K,'doran__lak',c+[0,.024,0],R,(.072,.024,.0365)); K.bola('doran__emas_kusam',c+n*.0362+[0,.022,0],.010,(1,1,.25),2)
K.pipa('doran__tali_biru',np.array([c+n*.037+[0,.004,0],c+n*.0385-[0,.012,0],c+n*.035-[0,.026,0]]),.0024,ns=6); K.bola('doran__kayu_gagang',c+n*.036-[0,.028,0],.0070,(1.4,1,.8),1)
for sg in(1,-1): a=c+R[:,0]*sg*.050+[0,.030,0]-n*.034; b=T(t+sg*.34,-.548,.0125); K.pipa('doran__tali_biru',Cs([0,1,2],np.array([a+n*.006,(a+b)/2+n*.004,b]))(np.linspace(0,2,9)),.0032,ns=6); K.bola('doran__tali_biru',b,.0052,(1,1,1),1)
# tali bekal: kantong panjang diikat menjadi bulatan, melingkari kedua bahu
D0={n:m[:3] for n,m in K.hasil().items()}; Tm=Tempel(*[tuple(np.asarray(x) for x in m) for n,m in D0.items() if n in('do__lak','do__tali_biru')],*[tuple(np.asarray(x) for x in KN[n][:3]) for n in('shitagi__kain_baju','shitagi__kain_kerah','bahukain__kain_kesemek')])
k_=np.array([[0,-.175,-.110],[.060,-.165,-.095],[.105,-.170,-.045],[.120,-.195,.020],[.112,-.245,.085],[.082,-.292,.120],[.040,-.320,.135],[0,-.328,.140]]); q=np.vstack([k_,(k_*[-1,1,1])[-2:0:-1]]); q=np.vstack([q,q[:1]]); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]; C_=Cs(s,q,bc_type='periodic'); g=np.linspace(0,s[-1],241); p=C_(g)
_d0=D0|saring(KN,'shitagi','bahukain','lengandalam')
with antre(): BJ=Benda([m[:3] for m in _d0.values()]+[MANEKIN['manekin']],.005,(-.25,-.50,-.25),(.25,-.05,.25))
pj=s[-1]; nb_=17; fase=(g/pj*nb_)%1; rr=0.0125+.0110*np.sin(np.pi*fase)**.8; ps=np.array([0,-.33,-.01])
rb=g1(rr,8,mode='wrap')+.0020
for _ in range(80): p=p+BJ.grad(p)*(rb-BJ.at(p))[:,None]*.5; p[:-1]=np.stack([g1(p[:-1,i],1.6,mode='wrap') for i in range(3)],1); p[-1]=p[0]      # tiap bulatan berbaring di luar permukaan, garis tengahnya halus
d=BJ.at(p)-rr; print('tali bekal: sela bulatan ke bawahnya mm',np.round((d.min()*1000,d.max()*1000),1),p[d.argmin()].round(3))
K.pipa('bekal__kain_bekal',p[:-1],rr[:-1],True,ns=14)
for j in range(nb_): i=int(round(j/nb_*240)); tg=u_(p[(i+1)%240]-p[i-1]); e1=u_(np.cross(tg,[.3,1,.2])); e2=np.cross(tg,e1); r=np.linspace(0,2*np.pi,13)[:-1]; K.pipa('bekal__kain_bekal',p[i]+np.outer(np.cos(r)*.0112,e1)+np.outer(np.sin(r)*.0112,e2),.0022,True,ns=5)
K.bola('bekal__kain_bekal',p[0]+[0,.006,-.016],.0150,(1.2,1,.8),2)
# botol mesiu kecil di dada kanan, talinya masuk ke bawah tali bekal
c=T.titik(-.088,-.520,.0190); K.bola('doran__kayu_popor',c,.0200,(1,1.15,.72),3); K.bola('doran__kayu_popor',c+[0,.029,0],.0125,(1,1,.75),2); K.pipa('doran__kayu_gelap',np.array([c+[0,.036,0],c+[0,.050,0]]),[.0058,.0046],ns=8)
y_=np.linspace(-.478,-.305,16); q=np.array([T.titik(x,y,.0075) for x,y in zip(np.linspace(-.088,-.076,16),y_)]); q[0]=c+[0,.044,0]; K.pipa('doran__tali_biru',q,.0022,ns=6)
# pelantak cadangan: terselip di sabuk belakang, mencuat di atas bahu kanan
Z_=titik({n:m for n,m in K.hasil().items() if n.split('__')[0] in('do','obi','bekal')},.005); tz=cKDTree(Z_)
for i in range(4):
    a=np.array([-.030-.017*i,-.600,0]); a[2]=T(np.pi+.25+.1*i,-.600,.0125)[2]-.006; b=np.array([-.175-.020*i,.300-.012*i*(i%2),-.235])
    for _ in range(60):
        q=a+np.outer(np.linspace(0,1,80),b-a); d,j=tz.query(q); jl=np.where(q[:,2]>Z_[j][:,2],-d,d); m=jl.min()
        if m>.0062: break
        b[2]-=.003; a[2]-=.0006
    K.pipa('pelantak__kayu_gagang',np.array([a,(a+b)/2,b]),.0042,ns=8); K.bola('pelantak__kayu_gagang',b,.0062,(1,1.3,1),1)
qa=a+np.array([0,.28,0]); D=K.hasil(); simpan('badan.npy',D); jumlah(D)
