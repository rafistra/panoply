# baju rantai, kimono, hakama berlipit, pembebat betis, sandal, pelindung lengan, haori pembanding, tasuki -> kain.npy
from toolkit import *
K0=dasar('kain')|dasar('kote'); K0={n:tuple(m[:3]) for n,m in K0.items()}; siap_kain(K0); KK_=saring(dasar('kaki'),'waraji'); O={}; A_=P['shoulder']; Bs=P['elbow']; f_=u_(Bs-A_)
def sb(v): w=np.asarray(v)*[1,1,1]; w=np.abs(w)*[1,0,0]+w*[0,1,1]; return (w-A_)@f_      # jarak dari sendi bahu sepanjang lengan atas
O|=saring(K0,'kyahan','tabi')|{n:tuple(m[:3]) for n,m in KK_.items()}; _l=sisi_luar(sambung([K0['shitagi__kain_baju'],K0['lengandalam__kain_baju']])); _c=np.asarray(_l[0])[np.asarray(_l[2])].mean(1); baju=potong(_l,(sb(_c)<.125)|(np.abs(_c[:,0])<.172))      # badan baju dengan pangkal lengan; potongannya tertutup lengan di luarnya
kerah=K0['shitagi__kain_kerah']
# ---- baju rantai: badan, kerah V bertepi kain, lengan sampai pergelangan, ujung bawah menutup pinggul
O['katabira__rantai']=geser(baju,.0006); O['katabira__kain_nila']=kerah
for b in('rantai','kain_kesemek'):
    m=K0['kote__'+b]; f=np.asarray(m[2]); O['lenganrantai__'+b]=potong(m,(sb(np.asarray(m[0])[f].mean(1))>.050)|(np.asarray(m[0])[f].mean(1)[:,1]<Bs[1]))
K=Kaku(); hl=np.concatenate([titik({'a':MANEKIN['manekin'],'b':MANEKIN['braies']}),titik({'a':baju})]); hl=batang_tubuh(hl); hlk=hl[hl[:,1]<-.48]; hl=hl[hl[:,1]<-.50]
def tabung_bawah(hal,y0,y1,o0,o1,lip=0.,n=9): tb=tabel_luar(hal,y0+.02,y1-.03,72,48); return lambda a,v:(lambda t,y,r:np.stack([r*np.sin(t),y,-.02+r*np.cos(t)],-1))(np.asarray(a)*np.pi,y0+(y1-y0)*np.asarray(v,float)+0*np.asarray(a),tb(y0+(y1-y0)*np.asarray(v,float)+0*np.asarray(a),np.asarray(a)*np.pi+0*np.asarray(v))+o0+(o1-o0)*np.asarray(v,float)+lip*np.asarray(v,float)*np.cos(np.asarray(a)*np.pi*n))
tak=lambda G:np.maximum.accumulate(np.hypot(G[...,0],G[...,2]+.02),axis=1)
def rok_kain(nm,F,a0=-1,a1=1,na=73,nv=20,tepi=None):
    a=np.linspace(a0,a1,na); v=np.linspace(0,1,nv); G=F(a[:,None],v[None]); r0=np.hypot(G[...,0],G[...,2]+.02); r=N.gaussian_filter(tak(G),(1.,1.),mode=('wrap' if a1-a0==2 else 'nearest','nearest')); G=(G-[0,0,-.02])*np.where(np.arange(3)==1,1,(r/r0)[...,None])+[0,0,-.02]; m=kisi(G); s=np.sign((m[1]*(m[0]-OO)*[1,0,1]).sum()); K.tambah(nm,(m[0],m[1]*s,m[2] if s>0 else m[2][:,::-1])); q=np.concatenate([G[:,-1]]+([G[::-1][:1,-2::-1][0]] if a1-a0<2 else [])); K.pipa(tepi or nm,G[:,-1],.0022,a1-a0==2,ns=6) if a1-a0<2 else K.pipa(tepi or nm,G[:-1,-1],.0022,True,ns=6); return G
yb=float(np.asarray(baju[0])[:,1].min()); print('tepi bawah baju',round(yb,3)); rok_kain('ekorrantai__rantai',tabung_bawah(hl,yb+.014,-.800,.0035,.010),tepi='ekorrantai__kain_nila')
# ---- kimono
v=np.asarray(baju[0]); f=np.asarray(baju[2]); c=v[f].mean(1); lb=np.interp(-c[:,1],[.17,.215,.25,.30,.352],[.084,.080,.064,.040,.0]); dl=(c[:,2]>-.02)&(c[:,1]>-.352)&(np.abs(c[:,0])<lb)|(c[:,1]>-.158)|(c[:,1]<-.540); km=geser(potong(baju,~dl),.0046); O['kimono__kain_kimono']=km
TK=Tempel(geser(baju,.0046)); kanan=[[.0,-.160,-.105],[.056,-.164,-.085],[.088,-.182,-.035],[.088,-.208,.025],[.070,-.258,.075],[.036,-.315,.10],[.0,-.362,.11],[-.045,-.430,.11],[-.085,-.515,.10],[-.100,-.560,.09]]; kiri=[[-p[0],*p[1:]] for p in kanan[:7]]+[[.03,-.41,.11],[.05,-.45,.11]]
pita_badan(K,'kimono__kain_kerah',TK,kiri,.0190,.0044,.0018); pita_badan(K,'kimono__kain_kerah',TK,kanan,.0190,.0066,.0018)
Ql=titik(saring(O,'lengan'))*[1,1,1]; Ql=Ql[Ql[:,0]>0]; L1=Lengan(np.concatenate([Ql,titik({'b':baju})[titik({'b':baju})[:,0]>.15]]),.040,.215); KL=Kaku(); ramp=lambda u:ss((u-.04)/.13)
SL=L1.S(lambda u,t:.0050+ramp(u)*(.0150+.0045*np.cos(t*7+u*30)+.0025*np.cos(t*4+1+u*50))*(.45+.55*ss((np.cos(t)+1.0)/.8))); GL=L1.tabung(KL,'lengankimono__kain_kimono',SL); _k=kisi(np.concatenate([GL,GL[:1]])); _s=np.sign((_k[1]*(_k[0]-L1.g(.10))).sum()); LK=(_k[0],_k[1]*_s,_k[2])
# ujung bawah kimono, hanya tampak sebelum hakama dipakai
GK=rok_kain('ujungkimono__kain_kimono',tabung_bawah(hlk,-.525,-1.02,.0065,.030,.006,7)); q=GK[38]; 
# ---- hakama berlipit, tali pinggang, papan punggung
JH={'hakama__kain_hakama':tuple(K0['hakama__kain_hakama'][:3])}; dorong(JH,'hakama__kain_hakama'); hk=lipit(JH['hakama__kain_hakama'],.022,11); O['hakama__kain_hakama']=hk; print({n:(np.asarray(m[0]).min(0).round(3),np.asarray(m[0]).max(0).round(3)) for n,m in K0.items() if n.startswith('hakama')})
T=Badan(np.concatenate([titik({'a':km}),titik({'a':hk})]),.0022); hg=Kaku()
def sabuk_(nm,y0,y1,o,teb=.0022,lip=.0006,nv=7): S=lambda p,v:T(p,y0+(y1-y0)*np.asarray(v,float),o+lip*np.sin(np.asarray(v)*17+2*np.sin(np.asarray(p)*2))); K.lembar(nm,S,np.linspace(-np.pi,np.pi,73),np.linspace(0,1,nv),0.,teb,rd); return S
sabuk_('hakama__kain_hakama',-.455,-.566,.0060,.0030,nv=9); sabuk_('hakama__tali_hakama',-.472,-.496,.0098,.0018)
SI=T.lebar(False,-.405,-.500,([.40,.505],[.085,.118])); K.lembar('hakama__kain_hakama',SI,np.linspace(-1,1,15),np.linspace(0,1,6),.0062,.0045,rd)
cp=T(0.,-.481,.0125); simpul(K,'hakama__tali_hakama',cp,[0,0,1],[0,1,0],.036,.0038,1.1,7)
for sg in(1,-1): x=np.linspace(0,1,14); q=cp+np.outer(x*.016*sg,[1,0,0])-np.outer(x*.17,[0,1,0]); th=np.arctan2(q[:,0],q[:,2]+.02); q=T(th,np.maximum(q[:,1],-.583),.0110+.010*x)*[1,0,1]+q*[0,1,0]; K.isi('hakama__tali_hakama',[Sj.pita(q,np.array([1.,0,0]),.0022,np.float64(.0085))])
cincin_kaki(K,'hakama__tali_hakama',hk,-1.205)
# ---- obi di bawah tali hakama, tampak sedikit di atasnya
sabuk_('obi__kain_obi',-.432,-.500,.0036,.0020,.0008)
# ---- pelindung lengan: bilah dan pelat tangan saja, rantainya milik baju
kt=ambil(saring(K0,'kote'),lak='besi',lakkecil='besi',lakkrisan='besi',tepi_lak='kulit_coklat',kulit_nila='kulit_coklat',besi_gelap='besi',tali_hitam='kulit_coklat')
for n,m in kt.items():
    if n.endswith(('rantai','kain_kesemek')): continue
    f=np.asarray(m[2]); c=np.asarray(m[0])[f].mean(1); k=c[:,1]<-.535; O[n]=potong(m,k)
m=K0['kote__kain_kesemek']; f=np.asarray(m[2]); c=np.asarray(m[0])[f].mean(1); O['kote__kulit_coklat']=sambung([O['kote__kulit_coklat'],geser(potong(m,c[:,1]<-.700),.0006)])
# ---- tasuki putih: angka delapan, bersilang di punggung
TS=Tempel(km,geser(potong(baju,dl),.0046)); LN=KL.hasil()['lengankimono__kain_kimono']; LK2=(LK[0]*mir,LK[1]*mir,LK[2]); TS2=Tempel(terluar(km,LK,LK2),LK,LK2)
at=[[.128,-.205,-.030],[.135,-.235,.040],[.140,-.300,.075],[.158,-.365,.045],[.160,-.390,-.020],[.120,-.375,-.095]]; J_=at+[[.0,-.315,-.12]]+[[-p[0],*p[1:]] for p in at[:]]+[[.0,-.315,-.12]]
def jalan(sg): p=np.array(at)*[sg,1,1]; return p
ur=np.vstack([jalan(1),[[.0,-.325,-.13],[-.075,-.255,-.12]],jalan(-1),[[.0,-.325,-.13],[.075,-.255,-.12]]]); pc,nn,_=pita_badan(K,'tasuki__kain_putih',TS2,ur,.0145,.0030,.0018,True,170,.0006)
i=int(np.argmin(np.linalg.norm(pc-[.140,-.300,.075],axis=1))); simpul(K,'tasuki__kain_putih',pc[i]+nn[i]*.005,nn[i],[0,1,0],.030,.0036,1.1,7)
# ---- haori 1863 (pembanding)
OH=.0150; _c=np.asarray(baju[0])[np.asarray(baju[2])].mean(1); rb=rapatkan(potong(baju,terbesar(baju,_c[:,0]>=0)|terbesar(baju,_c[:,0]<0))); hh=np.concatenate([titik({'a':geser(baju,OH-.0018)}),titik({'a':hk}),titik(saring(K.hasil(),'hakama','obi'))]); hh=batang_tubuh(hh); hh=hh[hh[:,1]<-.33]
FB=tabung_bawah(hh,-.385,-.985,.0015,.010,.004,6); _a=np.linspace(-1,1,145); _v=np.linspace(0,1,40); _G=FB(_a[:,None],_v[None]); _r=N.gaussian_filter(tak(_G),(1.5,1.5),mode=('wrap','nearest')); FR=tabel(_a*np.pi,_v,_r)      # jari-jari ujung bawah haori
v0=np.asarray(rb[0]); y0_=v0[:,1]; y_=np.where(y0_<-.385,-.385-(np.clip(-.385-y0_,0,.335))*.600/.335,y0_); q=geser(rb,OH+.009*ss((y0_+.255)/.045))[0]; th=np.arctan2(q[:,0],q[:,2]+.02); badan_=(np.abs(v0[:,0])<.172)|(sb(v0)<.0); w=ss((-.335-y0_)/.050)*badan_; rr=np.hypot(q[:,0],q[:,2]+.02); rr=rr+(FR(th,np.clip((-.385-y_)/.600,0,1))-rr)*w
q=np.stack([rr*np.sin(th),np.where(badan_,y_,q[:,1]),-.02+rr*np.cos(th)],1); bj=(q,halus_normal(q,rb[2],rb[1]),rb[2]); c=q[bj[2]].mean(1); d_=(c[:,2]>-.01)&(np.abs(c[:,0])<np.interp(-c[:,1],[.17,.22,.30,.60],[.080,.076,.046,.034]))|(c[:,1]>-.162); O['haori__kain_haori']=potong(bj,~d_)
TH=Tempel(bj)
for sg in(1,-1): pita_badan(K,'haori__kain_haori',TH,[[q[0]*sg,*q[1:]] for q in [[.0,-.160,-.115],[.060,-.165,-.092],[.096,-.186,-.035],[.094,-.214,.030],[.066,-.285,.090],[.050,-.360,.11],[.046,-.48,.11],[.046,-.62,.13],[.046,-.80,.15],[.046,-.984,.15]]],.0165,.0016,.0022,n=90)
q=np.stack([np.zeros(20),np.linspace(-.62,-.980,20),-.02-FR(np.full(20,np.pi),np.linspace(.39,.99,20))-.0005],1); K.pipa('haori__kain_haori',q,.0016,ns=6)      # belahan belakang, tertutup
q=FB(np.linspace(-.93,.93,70),np.full(70,1.)); th=np.linspace(-.93,.93,70)*np.pi; r=FR(th,np.ones(70)); q=np.stack([r*np.sin(th),0*th-.985,-.02+r*np.cos(th)],1)
L2=Lengan(np.concatenate([titik(KL.hasil(),.005),Ql,titik({'b':baju})[titik({'b':baju})[:,0]>.15]]),.015,.440,halus=1.6); LH=lambda u:ss((u-.02)/.16)
def lonjong(t): c,s=np.cos(t),np.sin(t); return 1/((np.abs(c)/.066)**2.6+(np.abs(s)/np.where(s<0,.150,.082))**2.6)**(1/2.6)
SH=L2.S(lambda u,t:np.maximum(.0120,(LH(u)*lonjong(t)+(1-LH(u))*.050)*(1+.025*np.cos(t*5+u*18)*LH(u))-L2.R(u,t))); L2.tabung(KL,'lenganhaori__kain_haori',SH,57,30)
for j,a in enumerate((-.42,-.07,.28)):      # tiga gunung putih di ujung lengan
    dt=.165; us=np.linspace(-1,1,13); G=np.stack([tata(SH,a+us*dt*(1-w),np.full(13,.985-.245*w),.0011,lambda Q:Q-L2.g(.4))[0] for w in np.linspace(0,.999,14)]); m=kisi(G); nr=u_(G.mean((0,1))-L2.g(.40)); s=np.sign((m[1]@nr).sum()); KL.tambah('lenganhaori__kain_putih',(m[0],m[1]*s,m[2] if s>0 else m[2][:,::-1]))
duakali(K,KL); H=K.hasil()
for n,m in H.items(): O[n]=sambung([O[n],m[:3]]) if n in O else tuple(m[:3])
O={n:tuple(m[:3]) for n,m in O.items()}; simpan('kain.npy',O); jumlah(O)
