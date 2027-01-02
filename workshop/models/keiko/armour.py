# pakaian, sepatu, pelindung kaki, zirah sisik terbuka di depan, pelindung bahu dan lengan -> kain.npy, badan.npy
from toolkit import *
KN,_=kain_dasar(); L,_f=baju_lengan(KN,longgar=.007,o=.0030); KN={n:m for n,m in KN.items() if not n.startswith(('tabi','waraji'))}; K=Kaku(); SP=[]
for sg in(1,-1): SP.append(sepatu(K,'sepatu__kulit_sepatu',sg)); leher_sepatu(K,'sepatu__kulit_sepatu',Kaki(titik({'m':MANEKIN['manekin']}|saring(KN,'kyahan'),.004),sg,-1.60,-1.40),-1.580,-1.520,.0050)
for sg,S in zip((1,-1),SP): S2=lambda a,v,S=S:S(np.asarray(a,float)*.44,.34+.50*np.asarray(v,float),.0018); c=lambda Q:Q-np.array([0,-1.64,0])*1.-Q*[1,0,1]; lamel(K,'sepatu',S2,[0,.34,.67,1.],9,c,tumpuk=.0022,jahit=(.5,)); us,vs=np.linspace(-1,1,15),np.linspace(0,1,9); A_,V_=tepian(S2,us,vs); q,_=tata(S2,A_,V_,.0016,c); K.pipa('sepatu__kulit_tepi',q,.0024,True,ns=5)
for n,m in K.hasil().items(): KN[n]=sambung([KN[n],m[:3]]) if n in KN else m[:3]
simpan('kain.npy',KN); K=Kaku()
# ---- kaki: tabung sisik di betis dan paha, diikat dua simpul di belakang
def tabung_kaki(nm,KK,ya,yb,nl,H,gem,o=.004,celah=.035,simpul_=(.22,.72),pita=.085):
    def S(a,v):
        a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); q=KK(a*np.pi*(1-celah),ya+(yb-ya)*v,o+gem*np.sin(np.pi*np.clip(v,0,1))**.8); q=q.copy(); q[...,0]=np.where(q[...,0]*KK.sg<.0065,.0065*KK.sg,q[...,0]); return q
    lamel(K,nm,S,[h*(1-pita) for h in H],nl,KK.luar,tumpuk=.0026); us=np.linspace(-1,1,45); S3=lambda a,v:S(a,1-pita*1.15+pita*1.15*np.asarray(v,float)); K.lembar(nm+'__kulit_merah',S3,us,np.linspace(0,1,4),.0012,.0032,KK.luar); A_,V_=tepian(S,us,np.linspace(0,1,13)); q,_=tata(S,A_,V_,.0016,KK.luar); K.pipa(nm+'__kulit_tepi',q,.0026,True,ns=6)
    for v in simpul_: y=ya+(yb-ya)*v; g=o+gem*np.sin(np.pi*v)**.8+.0055; t=np.linspace(np.pi*.80,np.pi*1.20,9); q=KK(t,0*t+y,g); q[:,0]=np.where(q[:,0]*KK.sg<.0065,.0065*KK.sg,q[:,0]); K.pipa(nm+'__tali_merah',q,.0027,ns=6); c=KK(np.pi,y,g+.003); simpul(K,nm+'__tali_merah',c,[0,0,-1.],[0,1,0],.026,.0027,1.3,6)
Qb=titik(saring(KN,'hakama','kyahan')|{'m':MANEKIN['manekin']},.005)
for sg in(1,-1): tabung_kaki('betis',Kaki(Qb,sg,-1.60,-1.10),-1.195,-1.520,16,[0,.5,1.],.006)
DB=titik({n:m for n,m in K.hasil().items() if n.startswith('betis')},.005)
for sg in(1,-1): tabung_kaki('paha',Kaki(np.concatenate([Qb,DB]),sg,-1.26,-.86),-.895,-1.215,19,[0,.5,1.],.010,celah=.030)
# ---- badan sisik
Q=titik(saring(KN,'shitagi','hakama')); Q=Q[Q[:,1]>-.9]
def ubah(y,AX,ZF,ZB): p=-y; return AX*np.interp(p,[.25,.40,.50,.56,.60],[1.,.985,.935,.925,.945]),ZF+np.interp(p,[.25,.36,.5,.6],[.005,.008,.003,.003]),ZB+np.interp(p,[.20,.34,.5],[.004,.005,.0])
T=Badan(Q,.0045,ubah,bibir=0.); at1=garis((0,-.280),(24,-.270),(40,-.266),(50,-.286),(58,-.318),(66,-.365)); at2=garis((0,-.212),(26,-.206),(46,-.210),(58,-.240),(68,-.330)); ym=-.408; yb=-.572; gp=-2.
SL=lambda a,v:T(W(gp+(356.)*(np.asarray(a,float)+1)/2),ym+(yb-ym)*np.asarray(v,float)); lamel(K,'do',SL,np.linspace(0,1,5),52,rd); bag=[(SL,121,13)]
def atas(d0,d1,at_,bl,n,nr): S=lambda a,v:(lambda d:T(W(d)+(np.pi if bl else 0),at_(d)+(ym-.010-at_(d))*np.asarray(v,float)))(d0+(d1-d0)*(np.asarray(a,float)+1)/2); lamel(K,'do',S,np.linspace(0,1,nr+1),n,rd); bag.append((S,31,9)); return S
atas(gp,66,at1,False,10,3); atas(-66,gp-2,at1,False,10,3); atas(-68,68,at2,True,20,4)
for S,n,m in bag: us,vs=np.linspace(-1,1,n),np.linspace(0,1,m); K.lembar('do__kulit_dalam',S,us,vs,-.0016,.0012,rd); A_,V_=tepian(S,us,vs); q,_=tata(S,A_,V_,.0016,rd); K.pipa('do__kulit_tepi',q,.0029,True,ns=6)
PT=lambda a,v:T(W(gp+.6+3.4*(np.asarray(a,float)+1)/2),-.282+(-.566+.282)*np.asarray(v,float)); K.lembar('do__kulit_merah',PT,np.linspace(-1,1,4),np.linspace(0,1,24),.0062,.0018,rd)
for y in(-.305,-.535): K.pipa('do__tali_merah',T(W(np.linspace(-9,9,9)),y,.0100),.0030,ns=6); simpul(K,'do__tali_merah',T(W(.0),y,.0125),[0,0,1.],[0,1,0],.034,.0032,1.2,6)
TB=TaliBahu(T,np.concatenate([Q,titik(saring(KN,'lengandalam'),.006),titik({n:m for n,m in K.hasil().items() if n.startswith('do__besi')},.004)]),-.300,-.245,XT=.098,XL=.043,ruang=.0040,od=.0112,op=.0104); KW=Kaku(); ST=lambda a,v:TB(TB.p0+(TB.p1-TB.p0)*np.asarray(v,float),a); us,vs=np.linspace(-1,1,9),np.linspace(0,1,34); KW.lembar('do__kulit_dalam',ST,us,vs,0.,.0014,TB.luar); lamel(KW,'do',ST,np.linspace(0,1,8),5,TB.luar); A_,V_=tepian(ST,us,vs); q,_=tata(ST,A_,V_,.0014,TB.luar); KW.pipa('do__kulit_tepi',q,.0029,True,ns=6); duakali(K,KW)
# ---- sisik pinggang yang panjang dan rok melebar; celah di depan, belakang tertutup
hal=np.concatenate([titik(saring(KN,'hakama'),.006),titik({n:m for n,m in K.hasil().items() if n.startswith('paha')},.005)]); SR=kerucut(T,-.566,.088,W(1.5),W(358.5),-.935,hal,pang=1.5); lamel(K,'do',SR,[0,.25,.50,.755],[52,46,46],rd,tumpuk=.0034); us=np.linspace(-1,1,101); K.lembar('do__kulit_dalam',SR,us,np.linspace(0,1,12),-.0016,.0012,rd)
for i,(a,b) in enumerate(((.745,.835),(.830,.920),(.912,1.))): SB=lambda a_,v,a=a,b=b:SR(a_,a+(b-a)*np.asarray(v,float)); K.lembar('do__'+('besi_pita' if i<2 else 'kulit_merah'),SB,us,np.linspace(0,1,4),.0020+.0016*(i%2),.0024,rd); [K.bola('do__besi_gelap',p+u_(rd(p))*.0062,.0026,(1,1,1),1) for p in SB(np.linspace(-.985,.985,62),.5)] if i<2 else None; K.pipa('do__kulit_tepi',tata(SB,us,0*us+1.,.0036+.0016*(i%2),rd)[0],.0024,ns=5)
A_,V_=tepian(SR,us,np.linspace(0,1,16)); q,_=tata(SR,A_,V_,.0016,rd); K.pipa('do__kulit_tepi',q,.0030,True,ns=6)
SS=lambda a,v:SR(a,.055+.095*np.asarray(v,float)); SS2=lambda a,v:SS(np.asarray(a,float)*1.,v); K.lembar('sabuk__kulit_sabuk',SS2,us,np.linspace(0,1,4),.0078,.0034,rd); q=tata(SS2,np.array([-1.,-1.,1.,1.]),np.array([.5,.5,.5,.5]),.0105,rd)[0]; K.pipa('sabuk__tali_merah',np.array([SS2(-.97,.5)+[0,0,.0150],SS2(-1.,.5)+[0,0,.0175],SS2(1.,.5)+[0,0,.0175],SS2(.97,.5)+[0,0,.0150]]),.0034,ns=6); simpul(K,'sabuk__tali_merah',SS2(-1.,.5)*[0,1,1]+[0,0,.0205],[0,0,1.],[0,1,0],.030,.0034,1.5,6)
# ---- lengan: tabung besi siku ke pergelangan, pelindung punggung tangan, bantalan tomo di kiri
S0,E0,H0=P['shoulder'],P['elbow'],P['hand']; La,Lb=np.linalg.norm(E0-S0),np.linalg.norm(H0-E0); L2=Lengan(titik(saring(KN,'lengandalam')|{'t':MANEKIN['tangan']}),La+.030,La+Lb-.010); F2=L2.S(lambda u,t:.0035+.0060*ss((La+.075-u)/.05)); KL=Kaku(); ax_=lambda Q:Q-L2.g(np.clip(np.linalg.norm(Q-E0,axis=-1)+La,0,La+Lb)); us,vs=np.linspace(-1,1,41),np.linspace(0,1,20)
KL.lembar('kote__besi',F2,us,vs,0.,.0020,ax_); [KL.pipa('kote__besi_pita',tata(F2,us[:-1],v,.0018,ax_)[0],.0030,True,ns=6) for v in(0,.985)]; w=np.linspace(0,2*np.pi,41)[:-1]; KL.pipa('kote__besi_pita',tata(F2,.06+.20*np.cos(w),.46+.38*np.sin(w),.0026,ax_)[0],.0027,True,ns=6); [KL.pipa('kote__tali_merah',tata(F2,us[:-1],v,.0034,ax_)[0],.0022,True,ns=5) for v in(.10,.90)]
k1=np.mean([P[f'finger-{i}-1'] for i in(2,3,4,5)],0); e1=u_(P['finger-2-1']-P['finger-5-1']); d1=u_(k1-H0); e1=u_(e1-d1*(e1@d1)); n1=np.cross(d1,e1); n1=n1*np.sign(n1[0]); MT=medan_luar([MANEKIN['tangan'],MANEKIN['manekin'],KN['lengandalam__kain_baju']],(.18,-1.0,-.10),(.44,-.60,.26),.004); c0=(H0+k1)/2
aa,vv=np.meshgrid(np.linspace(-1,1,17),np.linspace(0,1,13),indexing='ij'); sq=lambda x:np.sign(x)*(1-np.sqrt(np.clip(1-np.abs(x)**5,0,1)))*0+x; lb=.042*(1-.20*np.abs(2*vv-1)**4); G=c0+e1*(aa*lb)[...,None]+d1*((vv-.5)*np.linalg.norm(k1-H0)*.94)[...,None]+n1*(-.008*aa**2)[...,None]; G=rebahkan(G,MT,.0036,lambda Q:n1+0*Q,.06,(1.5,1.5)); SH=kisi_S(G); rn=lambda Q:n1+0*Q; us,vs=np.linspace(-1,1,17),np.linspace(0,1,13); KL.lembar('kote__kulit_dalam',SH,us,vs,0.,.0014,rn); lamel(KL,'kote',lambda a,v:SH(a,np.asarray(v,float)),[0,.36,.70,1.],9,rn,tumpuk=.0020,jahit=(.5,),u0=-.96,u1=.96); A_,V_=tepian(SH,us,vs); q,_=tata(SH,A_,V_,.0012,rn); KL.pipa('kote__kulit_tepi',q,.0024,True,ns=6)
for v,a in((.12,1),(.80,1)): p=SH(np.array([1.,-1.]),np.array([v,v])); m=c0+d1*((v-.5)*.10)-n1*.030; KL.pipa('kote__tali_merah',Benda([MANEKIN['tangan'][:3]],.004,(.18,-1.0,-.10),(.44,-.60,.26)).rebah([p[0],p[0]*.5+m*.5+e1*.020,m,p[1]*.5+m*.5-e1*.020,p[1]],.0024,26),.0017,ns=5)
duakali(K,KL); tp=F2(np.array(.62),np.array(.93)); tn=u_(ax_(tp)); tx=u_(H0-E0); K.bola('tomo__kulit_merah',tp+tn*.014,1.,(1,1,1),2) if False else None
R_=np.stack([np.cross(tx,tn),tx,tn],1); m=Kaku(); m.bola('a__a',np.zeros(3),.030,(1.,1.,1.),2); q=m.hasil()['a__a']; x=np.asarray(q[0])*[.95,1.25,.72]; K.tambah('tomo__kulit_merah',(x@R_.T+tp+tn*.016,u_(np.asarray(q[1])/[.95,1.25,.72])@R_.T,q[2])); us=np.linspace(-1,1,41)[:-1]; [K.pipa('tomo__tali_merah',tata(F2,us,v,.0052,ax_)[0],.0024,True,ns=5) for v in(.895,.965)]
# ---- bahu: lempeng sisik, lalu dua ring lengan
D0=K.hasil(); M2=medan_luar([D0[n] for n in D0 if n.startswith('do__')]+[KN['shitagi__kain_baju'],KN['lengandalam__kain_baju'],MANEKIN['manekin']]); f=u_(E0-S0); f[2]=0; f=u_(f); nn=np.array([-f[1],f[0],0.]); z=np.array([0,0,1.]); KB=Kaku(); th=np.linspace(-1,1,31)
def ring(u0,u1,hw,nv,jr,sisik_):
    u=np.linspace(u0,u1,nv); pus=lambda Q:((Q-S0)@f)[...,None]*f+S0-nn*.03; G=S0+f*u[None,:,None]+(nn*np.cos(th*hw)[:,None]+z*np.sin(th*hw)[:,None])[:,None]*.030; G=rebahkan(G,M2,jr,lambda Q:u_(Q-pus(Q)),halus=(2.5,1.2)); S=kisi_S(G); rb=lambda Q:Q-pus(Q); us,vs=np.linspace(-1,1,31),np.linspace(0,1,nv)
    if sisik_: KB.lembar('sode__kulit_dalam',S,us,vs,-.0016,.0012,rb); lamel(KB,'sode',S,[0,.42,.84],13,rb); S3=lambda a,v:S(a,.82+.18*np.asarray(v,float)); KB.lembar('sode__besi_pita',S3,us,np.linspace(0,1,4),.0030,.0022,rb)
    else: KB.lembar('sode__besi',S,us,vs,0.,.0022,rb)
    A_,V_=tepian(S,us,vs); q,_=tata(S,A_,V_,.0020,rb); KB.pipa('sode__kulit_tepi',q,.0027,True,ns=6); return S
ring(-.078,.088,W(90),12,.0056,True); SR1=ring(.084,.122,W(112),5,.0050,False); SR2=ring(.120,.158,W(118),5,.0042,False)
duakali(K,KB); D=K.hasil(); simpan('badan.npy',D); jumlah(D)
