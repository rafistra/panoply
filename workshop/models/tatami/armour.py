# badan lipat: pelat karuta berlak emas disambung rantai di atas kain, rok tujuh panel, sabuk; lengan dan pelindung kaki dari Tadakatsu dengan lak emas -> badan.npy, kain.npy
from toolkit import *
KN=dasar('kain')|ambil(dasar('kaki'))|ambil(dasar('kote'),lak='lak_emas',lakkecil='lak_emas')|dasar('bahu'); simpan('kain.npy',KN)
Q=titik(saring(KN,'shitagi','hakama')); T=Badan(Q,.0035); K=Kaku(); KW=Kaku(); YS,YB=-.402,-.604
def lapis_(S,us,vs,nm='do'):      # kain, rantai di atasnya, dan tepi pucat
    K.isi(nm+'__brokat',muka(S,us,vs,-.0016,.0016,rd)); K.isi(nm+'__rantai',muka(S,us,vs,.0006,.0010,rd)); A_,V_=tepian(S,us,vs); q,_=tata(S,A_,V_,.0008,rd); K.pipa(nm+'__tepi_pucat',q,.0028,True,ns=6)
def lempeng(k,nm,x0,x1,y0,y1,dep=True,off=.0024,bahan='lak_emas',atas=None,r=.030,lubang_=True):      # pelat cembung; x = jarak dari garis tengah menurut panjang busur di tinggi tengahnya
    ym=(y0+y1)/2; t=np.linspace(0,np.pi,160); p=T(t if dep else np.pi-t,ym); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; f=lambda x:np.sign(x)*np.interp(np.abs(x),L,t)
    def F(a,b): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); x=(x0+x1)/2+(x1-x0)/2*a; ya=y0+(atas(x) if atas else 0.); th=f(x); return T(th if dep else np.pi-th,ya+(y1-ya)*(b+1)/2,.0022*(1-a**2)*(1-b**2))
    pelat_tepi(k,nm,F,off,rd,bahan,7,7,(r*.085/max(x1-x0,.02),r*.085/max(y0-y1,.02)),8,.0016,0.,None,None,.001,('tepi_lak',.0115,.0035,.0010,.0005) if lubang_ else None)
# lembar depan: leher cekung, naik ke dua pelat bahu
yl=lambda x:.040*ss((np.abs(x)-.052)/.050)      # kenaikan garis leher
YA=-.292; tl=([.24,.30,.35,.402],[.118,.120,.132,.158])
def SD(a,v): a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); xa=np.abs(a)*.120; y0=YA+yl(xa); y=y0+(YS+.004-y0)*v; w=np.interp(-y,*tl); th=np.minimum(_sd(np.abs(a)*w,y),W(88)); return T(np.sign(a)*th,y)
_yg=np.linspace(-.22,-.42,21); _xg=np.linspace(0,.178,40); _TG=np.array([[T.sudut(np.array([x]),np.array([y]))[0] for x in _xg] for y in _yg]); _sd0=tabel(-_yg,_xg,_TG); _sd=lambda x,y:_sd0(-np.asarray(y),x)
us=np.linspace(-1,1,33); lapis_(SD,us,np.linspace(0,1,9))
SP_=T.lebar(False,-.222,YS+.004,([.22,.30,.37,.418],[.120,.130,.144,.162])); lapis_(SP_,np.linspace(-1,1,25),np.linspace(0,1,9))
SK=T.keliling(W(-98),W(272),YS,YB,lambda a,v:.0050*ss((-.90-a)/.07)); lapis_(SK,np.linspace(-1,1,73),np.linspace(0,1,8))
# pelat: dada
lempeng(K,'do',-.046,.046,YA-.006,YA-.050)
for s in(-1,1): lempeng(K,'do',*sorted((s*.056,s*.112)),YA-.006,YA-.050,atas=lambda x:yl(x)*.96)
for x0,x1 in((-.050,.050),(.070,.136),(-.136,-.070)): lempeng(K,'do',x0,x1,-.376 if abs(x0+x1)<.01 else -.380,-.446)
for x0,x1 in((-.050,.050),(.070,.136),(-.136,-.070)): lempeng(K,'do',x0,x1,-.506,-.574)
lempeng(K,'do',-.021,.021,-.458,-.494); [lempeng(K,'do',*sorted((s*.082,s*.124)),-.458,-.494) for s in(-1,1)]; [lempeng(K,'do',*sorted((s*.156,s*.214)),y,y-.060) for s in(-1,1) for y in(-.420,-.512)]
# punggung
for x0,x1 in((-.048,.048),(.064,.110),(-.110,-.064)): lempeng(K,'do',x0,x1,-.232,-.290,False); lempeng(K,'do',x0,x1,-.318,-.386,False); lempeng(K,'do',x0,x1,-.416,-.486,False); lempeng(K,'do',x0,x1,-.510,-.578,False)
for s in(-1,1):
    for y in(-.418,-.512): lempeng(K,'do',*sorted((s*.126,s*.176)),y,y-.064,False)
# kerah kikko, pelat bahu, tali bertoggle
TB=TaliBahu(T,np.concatenate([Q,titik(saring(KN,'bahukain'))]),-.262,-.236,XT=.102,XL=.029); us=np.linspace(TB.p0,TB.p1,34); vs=np.linspace(-1,1,6); KW.lembar('do__brokat',TB,us,vs,0.,.0036,TB.luar); A_,V_=tepian(TB,us,vs); q,_=tata(TB,A_,V_,.0018,TB.luar); KW.pipa('do__tepi_pucat',q,.0026,True,ns=6)
f0,f1=TB.di(.10),TB.di(.36); us=np.linspace(f0,f1,10); KW.lembar('do__lak_emas',TB,us,np.linspace(-.80,.80,6),.0040,.0016,TB.luar)
for i in range(9):      # jahitan segi enam kerah
    for b in(-.5,0,.5): q,_=tata(TB,TB.di(.44+.055*i+(.0275 if b else 0)),b,.0038,TB.luar); biji(KW,'do__tali_putih',q,.0028)
for dx in(-.011,.011): a=T.titik(.102+dx,-.300,.0080); b,_=tata(TB,TB.di(.13),dx/.029,.0062,TB.luar); m=(a+b)/2+[0,0,.007]; KW.pipa('do__tali_biru',Cs([0,1,2],np.array([b,m,a]))(np.linspace(0,2,10)),.0036,ns=7); KW.bola('do__tali_biru',a,.0060,(1,1,1),1)
duakali(K,KW)
for y in(-.436,-.545): q=T(-np.linspace(W(74),W(110),9),y+0*np.arange(9),.0100); K.pipa('do__tali_biru',q,.0030,ns=6); [K.bola('do__tali_biru',T(-t,y,.0080),.0052,(1,1,1),1) for t in(W(74),W(110))]
simpul(K,'do__tali_biru',T(-W(83),-.436,.0115),[-.97,0,.2],[0,1,0],.028,.0027,1.,6)
# rok tujuh panel: pita rantai di atas, lalu pelat tiga lajur
def panel(S,r,j):
    us,vs=np.linspace(-1,1,11),np.linspace(0,1,10); K.isi('do__brokat',muka(S,us,vs,0.,.0016,r)); K.isi('do__rantai',muka(S,us,vs,.0022,.0010,r)); A_,V_=tepian(S,us,vs); q,_=tata(S,A_,V_,.0016,r); K.pipa('do__tepi_pucat',q,.0029,True,ns=6)
    for i in range(5):
        for a in(-.62,0,.62): karuta(K,'do',S,a-.255,a+.255,.235+i*.150,.235+i*.150+.122,.0036,r,.0016)
PN=rok(K,'do',T,[360/7*j for j in range(7)],-.606,-.885,.072,.088,titik(saring(KN,'hakama','haidate'),.006),panel,sela=.0035,mekar=.022)
D=ambil(K.hasil(),lakkecil='lak_emas')
# sabuk kain
K2=Kaku(); Sob=lambda p,v:T(p,-.560-.030*np.asarray(v),.0078+.0022*np.sin(np.pi*np.asarray(v))+.0007*np.sin(np.asarray(v)*19+2*np.sin(p*2))); K2.lembar('obi__kain_sabuk',Sob,np.linspace(-np.pi,np.pi,65),np.linspace(0,1,6),0.,.0022,rd); c=T(W(-22),-.575,.0130); d=u_((c-OO)*[1,0,1]); K2.bola('obi__kain_sabuk',c,.0120,(1.25,1.,.8),2); tx=np.array([d[2],0,-d[0]])
for sg in(1,-1):
    s=np.linspace(0,1,14); q=c+np.outer(s*.024,sg*tx)-np.outer(s**1.05*.095,[0,1,0])+np.outer(.002+.016*s,d); K2.isi('obi__kain_sabuk',[Sj.pita(q,tx,.0024,np.float64(.0090))]); s=np.linspace(0,1,15); q=c+np.outer(np.sin(np.pi*s)*.040,sg*tx)+np.outer(np.sin(2*np.pi*s)*.012-np.sin(np.pi*s)*.008,[0,1,0])+np.outer(.001+.004*np.sin(np.pi*s),d); K2.isi('obi__kain_sabuk',[Sj.pita(q,np.cross(np.gradient(q,axis=0),d),.0024,np.float64(.0080))])
D|=K2.hasil(); simpan('badan.npy',D); jumlah(D)
