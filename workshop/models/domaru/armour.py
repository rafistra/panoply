# baju, pelat tulang kering berpelindung lutut, do-maru bertali kulit nila, rok delapan panel, pelindung bahu tujuh tingkat -> kain.npy, badan.npy
from toolkit import *
KN,KT=kain_dasar(tali_hitam='tali_nila'); KN|=ambil(saring(dasar('kaki'),'waraji'),tali_hitam='tali_nila'); K=Kaku(); Qk=titik(saring(KN,'kyahan','hakama','tabi')); [tulang_kering(K,'suneate',Kaki(Qk,sg)) for sg in(1,-1)]; KN|=KT|{n:m[:3] for n,m in K.hasil().items()}; simpan('kain.npy',KN)
Q=titik(saring(KN,'shitagi','hakama')); T=Badan(Q,.0042); K=Kaku(); KW=Kaku(); YS,YB=-.408,-.598; TL='odoshi_nila'; MI='tali_belang'
DD=T.lebar(True,-.305,YS-.006,([.30,.34,.385,.418],[.108,.118,.136,.160])); DP=T.lebar(False,-.222,YS-.006,([.22,.30,.37,.418],[.118,.128,.142,.162]))
for S,n in((DD,2),(DP,3)): sisik(K,'do',S,n,rd,TL,nu=23,tumpuk=.0040,mimi=MI); kulit_bingkai(K,'do',lambda a,v,S=S:S(a,v*.14-.10+.030*ss((np.abs(a)-.72)/.2)*(v-1)),np.linspace(-1,1,31),np.linspace(0,1,4))
SP=T.keliling(W(-97),W(271),YS,YB,lambda a,v:.0062*ss((-.90-a)/.07)); sisik(K,'do',SP,4,rd,TL,nu=73,tumpuk=.0040,mimi=MI); pelat_ketiak(K,'do',T,'kulit_motif','emas')
# ikatan di kanan
for y in(-.452,): q=T(W(np.linspace(-72,-104,11)),y,.0125); K.pipa('do__'+MI,q,.0034,ns=6); simpul(K,'do__'+MI,T(W(-88),y,.0150),T(W(-88),y,1.)-T(W(-88),y),[0,1,0],.030,.0028,1.1,6)
Qb=np.concatenate([Q,titik(saring(KN,'bahukain'))]); TB=TaliBahu(T,Qb,-.322,-.240,XT=.100,XL=.025); us=np.linspace(TB.p0,TB.p1,34); kulit_bingkai(KW,'do',TB,us,np.linspace(-1,1,6),off=0.,teb=.0034,uv=lambda U,V:np.stack([U*.9,V*.25],-1),ruj=TB.luar)
q=TB(TB.di(.10),0.); n=TB.luar(q[None])[0]; c=T.titik(.104,-.322,.018); nd=u_((c-OO)*[1,0,1]); daun(KW,'do',c,nd+[0,.10,0],.036,.108,'kulit_motif','emas','emas'); KW.pipa('do__'+MI,np.array([c+[0,.046,0]+nd*.004,(c+[0,.05,0]+q)/2+u_(n)*.008,q+u_(n)*.006]),.0034,ns=6); duakali(K,KW)
agemaki(K,'do__tali_merah',T(np.pi,-.335,.0115),[0,0,-1.],.056,.0046)
# sabuk tali di pinggang, disimpul di kanan
a=np.linspace(-np.pi,np.pi,91)[:-1]; K.pipa('obi__'+MI,T(a,-.603,.0120),.0044,True,ns=7); K.pipa('obi__'+MI,T(a,-.612,.0125),.0044,True,ns=7); simpul(K,'obi__'+MI,T(W(-62),-.606,.0170),T(W(-62),-.606,1.)-T(W(-62),-.606),[0,1,0],.036,.0036,1.5,6)
PN=rok(K,'do',T,[45*j for j in range(8)],-.640,-.905,.066,.092,titik(saring(KN,'hakama'),.006),lambda S,r,j:sisik(K,'do',S,5,r,TL,nu=13,tumpuk=.0044,mimi=MI,hishi=('tali_merah',2)),tali='tali_nila',kolom_tali=np.linspace(-.9,.9,11),rt=.0026)
KS=Kaku(); hl=titik(saring(KN,'bahukain','kote','lengandalam')); SS_=sode(KS,'sode',hl,lambda S,r:(sisik(KS,'sode',S,7,r,TL,nu=17,tumpuk=.0042,mimi=MI,hishi=('tali_merah',2)),kulit_bingkai(KS,'sode',lambda a,v:S(a,v*.085-.075),np.linspace(-1,1,13),np.linspace(0,1,4),ruj=r)),lebar=.158,tinggi=.365,naik=.052,ruang=.009); duakali(K,KS); tali_sode(K,TB,SS_)
D=K.hasil(); simpan('badan.npy',D); jumlah(D)
