# mogami-do: pelat mendatar berengsel empat garis, tali teh jarang, rok sebelas panel, pelindung bahu menyempit -> kain.npy, badan.npy
from toolkit import *
KN,KT=kain_dasar(False,True,tali_hitam='tali_teh'); KN|=ambil(saring(dasar('kaki'),'suneate','waraji','haidate'),tali_hitam='tali_teh')|KT; simpan('kain.npy',KN)
Q=titik(saring(KN,'shitagi','hakama')); T=Badan(Q,.0042,lambda y,AX,ZF,ZB:(AX*np.interp(-y,[.3,.45,.54,.60],[1.,.99,.975,.985]),ZF+np.interp(-y,[.25,.36,.5,.6],[0,.005,.007,0]),ZB)); K=Kaku(); KW=Kaku(); YS,YB=-.412,-.604
pp=lambda k,nm,S,n,r,kol,nu=25,**o:papan(k,nm,S,n,r,tali='tali_teh',kolom=kol,nu=nu,tumpuk=.0042,rt=.0023,jarak=.0038,**o)
DD=T.lebar(True,-.292,YS-.006,([.28,.34,.385,.420],[.112,.122,.138,.160])); DP=T.lebar(False,-.226,YS-.006,([.22,.30,.37,.420],[.120,.130,.144,.162])); pp(K,'do',DD,3,rd,np.linspace(-.80,.80,6)); pp(K,'do',DP,4,rd,np.linspace(-.80,.80,6))
for S,h in((DD,.13),(DP,.10)):      # pelat dada dan punggung atas: lak polos, bingkai, kelompok tiga paku bunga
    S2=lambda a,v,S=S,h=h:S(a,v*(h+.03)-h+.030*ss((np.abs(a)-.74)/.18)*(v-1)); us=np.linspace(-1,1,31); vs=np.linspace(0,1,5); K.lembar('do__lak',S2,us,vs,.0022,.0032,rd); A_,V_=tepian(S2,us,vs); q,_=tata(S2,A_,V_,.0042,rd); K.pipa('do__tepi_lak',q,.0026,True,ns=6)
    for x in(-.55,0,.55): q,n=tata(S2,np.array([x-.055,x,x+.055]),.62,.0056,rd); [K.bola('do__besi_gelap',p,.0042,(1,1,.6),1) for p in q]
SP=T.keliling(W(-96),W(270),YS,YB,lambda a,v:.0060*ss((-.90-a)/.07)); pp(K,'do',SP,4,rd,np.linspace(-.965,.965,21),97); hy=np.linspace(YS,YB,5)
for a in(50,128,232,-52):      # empat garis engsel, satu engsel kecil di tiap pelat
    for i in range(4): c=T(W(a),(hy[i]+hy[i+1])/2+.002,.0092); K.pipa('do__besi_gelap',np.array([c+[0,.010,0],c-[0,.010,0]]),.0030,ns=7); [K.bola('do__besi_gelap',T(W(a+s*3.2),c[1]+h,.0074),.0021,(1,1,1),1) for s in(-1,1) for h in(-.006,.006)]
pelat_ketiak(K,'do',T,'lak','tepi_lak')
for y in(-.462,-.552): q=T(W(np.linspace(-74,-104,11)),y,.0125); K.pipa('do__tali_teh',q,.0030,ns=6); simpul(K,'do__tali_teh',T(W(-90),y,.0150),T(W(-90),y,1.)-T(W(-90),y),[0,1,0],.026,.0026,1.,6)
Qb=np.concatenate([Q,titik(saring(KN,'bahukain'))]); TB=TaliBahu(T,Qb,-.308,-.244,XT=.102,XL=.024); us=np.linspace(TB.p0,TB.p1,34); vs=np.linspace(-1,1,6); KW.lembar('do__lak',TB,us,vs,0.,.0034,TB.luar); A_,V_=tepian(TB,us,vs); q,_=tata(TB,A_,V_,.0018,TB.luar); KW.pipa('do__tepi_lak',q,.0022,True,ns=6)
q=TB(TB.di(.06),0.); n=u_(TB.luar(q[None])[0]); c=T.titik(.106,-.318,.0110)
for x in(-.010,.010): KW.pipa('do__tali_teh',Cs([0,1,2],np.array([q+n*.006+[x,0,0],(q+c)/2+[x,0,.008],c+[x,0,0]]))(np.linspace(0,2,9)),.0034,ns=6); KW.bola('do__tali_teh',c+[x,0,0],.0056,(1,1,1),1)
duakali(K,KW); sabuk_kain(K,'obi__kain_sabuk',T,-.586,-.616,.0110,0,.080,.0085)
sd=[360/11*j for j in range(11)]; PN=rok(K,'do',T,sd,-.650,-.915,[.0475]*11,[.0660]*11,titik(saring(KN,'hakama','haidate'),.006),lambda S,r,j:pp(K,'do',S,6,r,(-.55,.55),9,hishi=('tali_merah',2)),tali='tali_teh',kolom_tali=(-.8,-.4,0,.4,.8),rt=.0026)
KS=Kaku(); hl=titik(saring(KN,'bahukain','kote','lengandalam')); SS_=sode(KS,'sode',hl,lambda S,r:(pp(KS,'sode',S,7,r,(-.66,-.22,.22,.66),19,hishi=('tali_merah',2)),pp(KS,'sode',lambda a,v:S(a*1.05,v*.08-.07)+(1-np.asarray(v,float))[...,None]*.012*u_(r(S(np.array(0.),np.array(0.))[None])[0]),1,r,(),17)),lebar=.126,tinggi=.300,naik=.050,lengkung=.068,ruang=.007,sempit=.76); duakali(K,KS); tali_sode(K,TB,SS_,tali='tali_teh')
D=K.hasil(); simpan('badan.npy',D); jumlah(D)
