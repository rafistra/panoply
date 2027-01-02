# baju, pelat tulang kering, haramaki yang terbuka di punggung, rok tujuh panel, pelindung bahu yang menyempit ke bawah -> kain.npy, badan.npy
from toolkit import *
KN,KT=kain_dasar(tali_hitam='tali_nila'); KN|=ambil(saring(dasar('kaki'),'waraji'),tali_hitam='tali_nila'); K=Kaku(); Qk=titik(saring(KN,'kyahan','hakama','tabi')); [tulang_kering(K,'suneate',Kaki(Qk,sg),lutut=False) for sg in(1,-1)]; KN|=KT|{n:m[:3] for n,m in K.hasil().items()}; simpan('kain.npy',KN)
Q=titik(saring(KN,'shitagi','hakama')); T=Badan(Q,.0042,lambda y,AX,ZF,ZB:(AX*np.interp(-y,[.3,.45,.54,.60],[1.,.985,.965,.965]),ZF,ZB)); K=Kaku(); KW=Kaku(); YS,YB=-.408,-.590; M_,P_,H_=['odoshi_'+x for x in('merah','putih','teh')]; MI='tali_belang'
DD=T.lebar(True,-.305,YS-.006,([.30,.34,.385,.418],[.108,.118,.136,.160])); DP=T.lebar(False,-.226,YS-.006,([.22,.30,.37,.418],[.118,.128,.142,.162]))
sisik(K,'do',DD,2,rd,[M_,P_],nu=23,tumpuk=.0040,mimi=MI); kulit_bingkai(K,'do',lambda a,v:DD(a,v*.16-.12+.045*ss((np.abs(a)-.70)/.2)*(v-1)),np.linspace(-1,1,31),np.linspace(0,1,4))
CL=.105      # setengah celah di punggung, dalam lebar pelat punggung
for sg in(1,-1):
    Sb=lambda a,v,sg=sg:DP(sg*(CL+(1-CL)*(np.asarray(a,float)+1)/2),v); sisik(K,'do',Sb,2,rd,[M_,P_],nu=13,tumpuk=.0040,mimi=MI); kulit_bingkai(K,'do',lambda a,v:Sb(a,v*.17-.13),np.linspace(-1,1,13),np.linspace(0,1,4))
g=6.2; SP=T.keliling(W(-180+g),W(180-g),YS,YB); sisik(K,'do',SP,4,rd,[M_,H_,H_,H_],nu=73,tumpuk=.0040,mimi=MI); pelat_ketiak(K,'do',T,'kulit_motif','emas')
# tali penutup celah di punggung: satu di atas, satu menyilang di bawah
def jembatan(y0,y1,o=.0125): a=np.linspace(-1,1,13); return T(np.pi+W(g+6)*a,y0+(y1-y0)*(a+1)/2,o)
K.pipa('do__kulit_kuning',jembatan(-.330,-.330),.0030,ns=6); simpul(K,'do__kulit_kuning',T(np.pi,-.330,.0150),[0,0,-1.],[0,1,0],.022,.0024,.9,6)
for a,b in((-.470,-.545),(-.545,-.470)): K.pipa('obi__'+MI,jembatan(a,b),.0032,ns=6)
Qb=np.concatenate([Q,titik(saring(KN,'bahukain'))]); TB=TaliBahu(T,Qb,-.322,-.240,XT=.100,XL=.024); us=np.linspace(TB.p0,TB.p1,34); kulit_bingkai(KW,'do',TB,us,np.linspace(-1,1,6),off=0.,teb=.0034,uv=lambda U,V:np.stack([U*.9,V*.25],-1),ruj=TB.luar)
q=TB(TB.di(.07),0.); n=u_(TB.luar(q[None])[0]); c=T.titik(.104,-.318,.0125)
for x in(-.011,.011): KW.pipa('do__'+MI,Cs([0,1,2],np.array([q+n*.006+[x,0,0],(q+c)/2+[x,0,.008],c+[x,0,0]]))(np.linspace(0,2,9)),.0034,ns=6)
KW.pipa('do__emas',np.array([c-[.020,0,0],c-[.008,0,0],c+[.008,0,0],c+[.020,0,0]])+[0,.004,.004],[.0030,.0060,.0060,.0030],ns=8)
# cincin dan rumbai jingga di pelat punggung, tali pelindung bahu terikat di sana
c=T(np.pi-W(34),-.262,.0125); simpul(KW,'do__tali_jingga',c,T(np.pi-W(34),-.262,1.)-T(np.pi-W(34),-.262),[0,1,0],.024,.0034,.5,6); rumbai(KW,'do__tali_jingga',c+[0,-.022,-.003],[0,-1,0],.050,.0085); duakali(K,KW)
qn=np.stack([np.linspace(-.095,.095,15),-.205-.020*np.cos(np.linspace(-1,1,15)*np.pi/2),0*np.linspace(0,1,15)],1); tq=cKDTree(Q); uz=np.array([Q[(np.abs(Q[:,0]-x)<.012)&(np.abs(Q[:,1]-y)<.012)][:,2].min() for x,y,_ in qn]); qn[:,2]=g1(uz,1.5)-.007; K.pipa('do__'+MI,qn,.0030,ns=6)
a=np.linspace(-np.pi,np.pi,91)[:-1]; K.pipa('obi__'+MI,T(a,-.597,.0120),.0044,True,ns=7); K.pipa('obi__'+MI,T(a,-.606,.0125),.0044,True,ns=7); simpul(K,'obi__'+MI,T(W(28),-.600,.0170),T(W(28),-.6,1.)-T(W(28),-.6),[0,1,0],.034,.0036,1.4,6)
PN=rok(K,'do',T,[0,51.4,102.9,154.3,-154.3,-102.9,-51.4],-.634,-.900,[.074]*7,[.104]*7,titik(saring(KN,'hakama'),.006),lambda S,r,j:sisik(K,'do',S,5,r,[H_,H_,H_,M_,P_],nu=15,tumpuk=.0044,mimi=MI,hishi=('tali_jingga',2)),tali='tali_teh',kolom_tali=np.linspace(-.9,.9,11),rt=.0026,yt=-.588,lengkung=.024)
KS=Kaku(); hl=titik(saring(KN,'bahukain','kote','lengandalam')); SS_=sode(KS,'sode',hl,lambda S,r:(sisik(KS,'sode',S,6,r,[M_,P_,M_,H_,H_,H_],nu=19,tumpuk=.0042,mimi=MI,hishi=('tali_jingga',2)),kulit_bingkai(KS,'sode',lambda a,v:S(a*1.07,v*.095-.080)+(1-np.asarray(v,float))[...,None]*.010*u_(r(S(np.array(0.),np.array(0.))[None])[0]),np.linspace(-1,1,17),np.linspace(0,1,4),ruj=r)),lebar=.132,tinggi=.300,naik=.050,lengkung=.072,ruang=.007,sempit=.72); duakali(K,KS); tali_sode(K,TB,SS_,tali='kulit_kuning')
D=K.hasil(); D={n.replace('tali_teh','tali_kulit'):m for n,m in D.items()}; simpan('badan.npy',D); jumlah(D)
