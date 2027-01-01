# pelat dada bertulang rusuk, pelat punggung halus berlingkaran emas dan huruf hati, rok tujuh panel -> badan.npy, kain.npy
from toolkit import *
gk=dict(lak='lak_marun',lakkecil='lak_marun',tali_hitam='tali_nila')
KN=dasar('kain')|ambil(saring(dasar('kaki'),'suneate','waraji'),lak='lak_merah')|ambil({n:m for n,m in saring(dasar('kaki'),'haidate').items() if n!='haidate__tali_hitam'},lak='lak_marun',lakkecil='lak_marun',kulit_nila='kain_kuning')|ambil(dasar('kote'),tepi_lak='kain_kuning',**{k:v for k,v in gk.items()})|ambil(dasar('bahu'),kulit_nila='kain_kuning',**gk)
simpan('kain.npy',KN); Q=titik(saring(KN,'shitagi','hakama')); K=Kaku(); KW=Kaku(); G_=lambda x,y,cx,cy,rx,ry:np.exp(-((x-cx)/rx)**2-((y-cy)/ry)**2)
def ubah(y,AX,ZF,ZB): p=-y; return AX*np.interp(p,[.25,.44,.52,.60],[1.,.985,.975,1.]),ZF+np.interp(p,[.25,.33,.42,.53,.59],[.002,.010,.007,.019,.008]),ZB
T=Badan(Q,.0060,ubah,bibir=0.)
def timbul(d,y,x):
    u=np.abs(x); o=-.0075*np.exp(-(x/.011)**2)*ss((y+.475)/.06)*ss((-.262-y)/.03)      # lekuk tulang dada
    o=o+.0065*G_(u,y,.062,-.318,.050,.030)
    for i,(yc,am) in enumerate(((-.338,.0045),(-.362,.0055),(-.387,.0062),(-.413,.0070),(-.441,.0088))): yr=yc+.018*np.exp(-(u/.030)**2)-.20*np.clip(u-.055,0,1)+.9*np.clip(u-.085,0,1)**1.4; w=ss((u-.012)/.018)*ss((.140-.004*i-u)/.03); e=y-yr; o=o+am*np.exp(-(e/np.where(e>0,.0115,.0055))**2)*w
    o=o+.0045*G_(x,y,0,-.535,.085,.055)-.0035*np.exp(-(x/.006)**2)*ss((y+.56)/.05)*ss((-.455-y)/.03); o=o-.0075*G_(x,y,0,-.545,.0055,.0085)
    for j,(s_,h) in enumerate(((.010,.0026),(.019,.0022),(.028,.0016))): yv=-.552-s_+.85*u; o=o+h*np.exp(-((y-yv)/.0026)**2)*ss((.020-.002*j-u)/.006)
    o=o+.0030*G_(u,y,.074,-.352,.0085,.0085)+.0035*G_(u,y,.074,-.352,.0032,.0032); return o
S1=pelat_badan(K,'do',T,88,garis((0,-.290),(22,-.282),(38,-.252),(46,-.246),(54,-.270),(66,-.338),(78,-.392),(88,-.408)),garis((0,-.606),(88,-.602)),'kulit_dada',tam=timbul,nu=117,nv=89,tepi=('kulit_dada',.0030),dalam='lak')
S2=pelat_badan(K,'do',T,94,garis((0,-.222),(22,-.220),(38,-.212),(50,-.232),(66,-.320),(80,-.392),(94,-.410)),garis((0,-.604),(94,-.604)),'lak_merah',nu=57,nv=29,belakang=True,tepi=('tepi_merah',.0034),off=.0006,dalam='lak')
# lingkaran emas dan huruf hati di punggung: gambar tipis di atas pelat
Sb=lambda x,y,o=.0045:(lambda t:T(np.pi+t,y)+np.stack([-np.sin(t),0*t,-np.cos(t)],-1)*o)(tab_(x,y)); yg=np.linspace(-.25,-.60,24); xg=np.linspace(-.165,.165,67); TT=np.array([[np.sign(x)*T.sudut(np.array([abs(x)]),np.array([y]),False)[0] for x in xg] for y in yg]); _f=tabel(-yg,xg,TT); tab_=lambda x,y:-_f(-np.asarray(y,float),x); CY=-.418
def lembar_punggung(P2):      # P2: kisi titik datar (x,y)
    A_=Sb(P2[...,0],P2[...,1]); m=kisi(A_); s=np.sign((m[1]*(m[0]-OO)*[1,0,1]).sum()); K.tambah('do__emas_tua',(m[0],m[1]*s,m[2] if s>0 else m[2][:,::-1]))
r=np.linspace(0,2*np.pi,97); c=np.stack([np.sin(r),np.cos(r)],-1); lembar_punggung(np.stack([[0,CY]+c*q for q in np.linspace(.116,.136,5)],0))
def kuas(p,w,n=26): p=np.array(p,float); q=Cs(np.linspace(0,1,len(p)),p)(np.linspace(0,1,n)); d=u_(np.gradient(q,axis=0)); nn=np.stack([-d[:,1],d[:,0]],1); ww=np.interp(np.linspace(0,1,n),np.linspace(0,1,len(w)),w); lembar_punggung(np.stack([q+nn*(ww*b)[:,None] for b in np.linspace(-1,1,5)],0)+[0,CY])      # x dilihat dari belakang: kanan pemakai di kanan gambar
mx=lambda P_:[[-x,y] for x,y in P_]      # dari sudut pandang orang yang melihat punggung
kuas(mx([[-.062,.020],[-.072,-.008],[-.084,-.034]]),[.003,.012,.004]); kuas(mx([[-.034,.034],[-.040,-.012],[-.026,-.050],[.012,-.066],[.046,-.060],[.050,-.040],[.040,-.016]]),[.004,.012,.014,.015,.013,.008,.001]); kuas(mx([[-.006,.062],[.008,.044],[.016,.018]]),[.003,.012,.004]); kuas(mx([[.052,.046],[.072,.024],[.086,-.006]]),[.003,.013,.004])
# ikatan krem di kanan, dudukan kecil dan tali lengkung di punggung
for y in(-.440,-.540): q=T(W(np.linspace(-78,-104,11)),y,.0085); K.pipa('do__kain_krem',q,.0030,ns=6); simpul(K,'do__kain_krem',T(W(-90),y,.0120),T(W(-90),y,1.)-T(W(-90),y),[0,1,0],.028,.0027,1.,6)
for x in(-.016,.016): q=Sb(np.array(x),np.array(-.268),.006); K.pipa('do__besi_gelap',np.array([q+[0,.012,0],q-[0,.012,0]]),.0045,ns=8)
q=Sb(np.linspace(-.055,.055,21),-.246-.022*np.cos(np.linspace(-1,1,21)*np.pi/2),.0080); K.pipa('do__tali_hitam',q,.0036,ns=7); [K.bola('do__tali_hitam',q[i],.0065,(1,1,1),1) for i in(0,-1)]
# tali bahu dengan dua lidah kaitan berhias kelopak emas
Qb=np.concatenate([Q,titik(saring(KN,'bahukain'))]); TB=TaliBahu(T,Qb,-.290,-.244,XT=.104,XL=.022,od=.012,op=.011); us=np.linspace(TB.p0,TB.p1,40); vs=np.linspace(-1,1,6); KW.lembar('do__kulit_hitam',TB,us,vs,0.,.0036,TB.luar); A_,V_=tepian(TB,us,vs); q,_=tata(TB,A_,V_,.0018,TB.luar); KW.pipa('do__kain_krem',q,.0024,True,ns=6)
pd=T.titik(.104,-.335,.0125); nd=u_((pd-OO)*[1,0,1]); sd=np.array([nd[2],0,-nd[0]]); Sl=lambda a,v:pd+sd*(np.asarray(a,float)*.021*(1+.10*np.cos(np.asarray(v,float)*4*np.pi)))[...,None]*np.sqrt(np.clip(1.02-np.clip((np.asarray(v,float)-.8)/.2,0,1)**2,.04,1))[...,None]+np.array([0,1.,0])*(.046-.085*np.asarray(v,float)+0*np.asarray(a,float))[...,None]+nd*(.004*(1-np.asarray(v,float))+0*np.asarray(a,float))[...,None]
rl=lambda Q:nd+0*Q; us=np.linspace(-1,1,9); vs=np.linspace(0,1,17); KW.lembar('do__kulit_hitam',Sl,us,vs,0.,.0030,rl); A_,V_=tepian(Sl,us,vs); q,_=tata(Sl,A_,V_,.0018,rl); KW.pipa('do__kain_krem',q,.0022,True,ns=6)
c=Sl(np.array(0.),np.array(.50))+nd*.0045; [KW.bola('do__emas_tua',c+sd*x+np.array([0,y,0]),.0062,(1,1,.5),1) for x,y in((.0062,0),(-.0062,0),(0,.0062),(0,-.0062))]; KW.bola('do__emas_tua',c+nd*.002,.0036,(1,1,1),1)
q0=Sl(np.array(0.),np.array(.07))+nd*.004; q1=TB(TB.di(.03),0.)+TB.luar(TB(TB.di(.03),0.)[None])[0]*.02; KW.pipa('do__tali_hitam',np.array([q0,(q0+q1)/2+nd*.004,q1]),.0036,ns=7); KW.bola('do__tali_hitam',q0,.006,(1,1,1),1)
duakali(K,KW)
sabuk_kain(K,'obi__kain_sabuk',T,-.566,-.600,.0100,0,.060,.0075)
PN=rok(K,'do',T,[0,46,100,155,-155,-100,-46],-.672,-.900,[.072,.066,.074,.066,.066,.074,.066],[.088,.082,.092,.082,.082,.092,.082],titik(saring(KN,'hakama','haidate'),.006),lambda S,r,j:sisik(K,'do',S,5,r,['odoshi_tosca']*4+['lak_merah'],nu=13,tumpuk=.0046,tepi='tepi_merah',mimi='tali_tosca'),tali='tali_tosca',kolom_tali=np.linspace(-.92,.92,11),rt=.0026,sela=.0040,yt=-.598)
D=K.hasil(); simpan('badan.npy',D); jumlah(D)
