# baju dan celana longgar, sepatu, rok kulit, tanko pelat segitiga berpaku, pelindung ketiak, pelindung leher (akabe), bilah bahu -> kain.npy, badan.npy
from toolkit import *
KN,_=kain_dasar(); baju_lengan(KN,longgar=.016); rata_bawah(KN); K=Kaku(); KK=celana_longgar(KN,K,'hakama','kain_hakama','tali_merah'); KN={n:m for n,m in KN.items() if not n.startswith(('kyahan','tabi','waraji'))}
for sg,q in zip((1,-1),KK): sepatu(K,'sepatu__kulit_sepatu',sg); leher_sepatu(K,'sepatu__kulit_sepatu',Kaki(titik({'m':MANEKIN['manekin']},.004),sg,-1.60,-1.40),-1.580,-1.500)
for n,m in K.hasil().items(): KN[n]=sambung([KN[n],m[:3]]) if n in KN else m[:3]
simpan('kain.npy',KN); K=Kaku()
Q=titik(saring(KN,'shitagi','hakama')); Q=Q[Q[:,1]>-.9]
def ubah(y,AX,ZF,ZB): p=-y; return AX*np.interp(p,[.25,.40,.50,.56,.60],[1.,.985,.935,.935,.975]),ZF+np.interp(p,[.25,.36,.5,.6],[.006,.012,.004,.004]),ZB+np.interp(p,[.20,.34,.5],[.004,.006,.0])
T=Badan(Q,.0045,ubah,bibir=0.); D1=(0,-.292),(24,-.288),(40,-.276),(49,-.290),(58,-.345),(72,-.398),(90,-.412); D2=(0,-.214),(26,-.208),(46,-.206),(60,-.240),(70,-.320),(80,-.388),(90,-.412); YB=-.604; at1,at2=garis(*D1),garis(*D2); lb=lambda y:.011*ss((-.572-y)/.030)
def F(d,y,o=0.,bl=False):      # d = derajat dari tengah depan (atau tengah belakang kalau bl), y = tinggi
    d,y=np.broadcast_arrays(np.asarray(d,float),np.asarray(y,float)); t=W(d)+(np.pi if bl else 0); q=T(t,y); e=lb(y)+(.030*np.exp(-((np.abs(d)-52)/17)**2)*ss((y+.415)/.13) if bl else .004*ss((at1(d)-y+.0)/.02)*0); return q+np.stack([np.sin(t),0*t,np.cos(t)],-1)*(e+o)[...,None]
gp=1.3      # setengah celah bukaan di tengah depan, derajat
pan=[(lambda a,v,sg=sg:(lambda d:F(d,at1(d)+(YB-at1(d))*np.asarray(v,float)))(sg*(gp+(90-gp)*(np.asarray(a,float)+1)/2)),False) for sg in(1,-1)]+[(lambda a,v:(lambda d:F(d,at2(d)+(YB-at2(d))*np.asarray(v,float),0.,True))(np.asarray(a,float)*90.),True)]
for S,bl in pan:
    us=np.linspace(-1,1,73 if bl else 41); vs=np.linspace(0,1,27); K.lembar('do__besi',S,us,vs,0.,.0022,rd); A_,V_=tepian(S,us,vs); q,_=tata(S,A_,V_,.0011,rd); K.pipa('do__kulit_tepi',q,.0036,True,ns=6)
# pita besi: mengikuti tepi atas dan ketiak, dua pita mendatar, pita bawah; paku di kedua tepinya
def paku_(q,n): k_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]; x=np.linspace(0,k_[-1],max(2,int(k_[-1]/.030)+1))[0:]; [K.bola('do__besi_gelap',p+m*.0006,.0036,(1,1,1),1) for p,m in zip(np.stack([np.interp(x,k_,q[:,i]) for i in range(3)],1),np.stack([np.interp(x,k_,n[:,i]) for i in range(3)],1))]
def pita(G0,bl,d0,d1,y0,y1,n):      # y0,y1 boleh fungsi sudut
    f=lambda y:(y if callable(y) else (lambda d:y+0*np.asarray(d,float))); S=lambda a,v:(lambda d:F(d,f(y0)(d)+(f(y1)(d)-f(y0)(d))*np.asarray(v,float),.0022,bl))(d0+(d1-d0)*(np.asarray(a,float)+1)/2); us=np.linspace(-1,1,n); K.lembar('do__besi_pita',S,us,np.linspace(0,1,4),0.,.0018,rd); [paku_(*tata(S,us,v,.0020,rd)) for v in(.24,.76)]
for bl,at_ in((False,at1),(True,at2)):
    for a,b in(((gp,90),(-90,-gp)) if not bl else ((-90,90),)):
        n=61 if bl else 33; pita(None,bl,a,b,lambda d:at_(d)-.004,lambda d:at_(d)-.036,n); pita(None,bl,a,b,-.440,-.470,n); pita(None,bl,a,b,-.522,-.550,n); pita(None,bl,a,b,-.580,-.602,n)
        # pelat segitiga di antara pita: garis tepi yang miring, sedikit timbul
        for y0,y1,lg in((lambda d:at_(d)-.036,lambda d:-.440+0*d,17),(lambda d:-.470+0*d,lambda d:-.522+0*d,15)):
            m=int(round((b-a)/lg)); x=np.linspace(a,b,m+1)
            for i in range(m):
                p,r=(y0,y1) if i%2 else (y1,y0); d=np.linspace(x[i],x[i+1],9); w=np.linspace(0,1,9)
                if abs(y0(np.array(d.mean()))-y1(np.array(d.mean())))<.022: continue
                yy=p(d)*(1-w)+r(d)*w; K.pipa('do__besi_pita',F(d,yy,.0024,bl),.0017,ns=5); [K.bola('do__besi_gelap',F(np.array(d[j]+2.0),np.array(yy[j]),.0026,bl),.0030,(1,1,1),1) for j in(2,4,6)]
for sg in(1,-1):      # pelat tegak di tepi bukaan
    S=lambda a,v,sg=sg:F(sg*(gp+.2+(8.2)*(np.asarray(a,float)+1)/2),-.300+(-.600+.300)*np.asarray(v,float),.0046); K.lembar('do__besi_pita',S,np.linspace(-1,1,6),np.linspace(0,1,20),0.,.0016,rd); [K.bola('do__besi_gelap',S(np.array(x),np.array(v))+[0,0,.0016],.0036,(1,1,1),1) for v in np.linspace(.04,.96,11) for x in(.55,)]
for y in(-.355,-.495,-.565): K.pipa('do__tali_kulit',F(np.linspace(-6.5,6.5,9),y,.0085),.0030,ns=6); simpul(K,'do__tali_kulit',F(np.array(0.),np.array(y),.0105),[0,0,1.],[0,1,0],.022,.0026,1.,6)
# tali bahu kulit, tertutup akabe
TB=TaliBahu(T,np.concatenate([Q,titik(saring(KN,'lengandalam'),.006)*[1,1,1]]),-.305,-.235,XT=.092,XL=.020,od=.003,op=.003); KW=Kaku(); KW.lembar('do__kulit_tepi',TB,np.linspace(TB.p0,TB.p1,34),np.linspace(-1,1,5),0.,.0030,TB.luar); duakali(K,KW)
# pelindung ketiak berbentuk sabit
for sg in(1,-1):
    for bl in(False,):
        S=lambda a,v,sg=sg:F(sg*(88+26*np.asarray(a,float)),(-.392+.052*np.abs(np.asarray(a,float))**2)*(1-np.asarray(v,float))+(-.452+.060*np.abs(np.asarray(a,float))**2.5)*np.asarray(v,float),.0100); us=np.linspace(-1,1,25); vs=np.linspace(0,1,6); K.lembar('ketiak__besi',S,us,vs,0.,.0020,rd); A_,V_=tepian(S,us,vs); q,_=tata(S,A_,V_,.0010,rd); K.pipa('ketiak__besi_pita',q,.0022,True,ns=5)
# rok kulit berlak: enam ring, celah di depan
SR=kerucut(T,-.598,.080,W(2.5),W(357.5),-.905,titik(saring(KN,'hakama'),.006)); hr=np.linspace(0,1,7)
for i in range(6): S=lambda a,v,i=i:SR(a,hr[i]+(hr[i+1]-hr[i])*1.12*np.asarray(v,float)); us=np.linspace(-1,1,85); of=lambda V:.0062*(1-V)*(i>0)+.0040*(i==0); K.lembar('rok__kulit_lak',S,us,np.linspace(0,1,4),.0052*0+.0018*(5-i)*0,.0028,rd) if False else K.lembar('rok__kulit_lak',lambda a,v,S=S:S(a,v)+u_((S(a,v)-OO)*[1,0,1])*(.0066*(np.asarray(v,float)))[...,None],us,np.linspace(0,1,4),.0015,.0026,rd); q=S(us,1.)+u_((S(us,1.)-OO)*[1,0,1])*.0092; K.pipa('rok__tali_kulit',q,.0021,ns=5); z=np.linspace(-1,1,169); q=S(z,.55+.16*np.sign(np.sin(z*np.pi*21))*np.abs(np.sin(z*np.pi*21))**.7); q=q+u_((q-OO)*[1,0,1])*(.0066*.55+.0052); K.pipa('rok__tali_kulit',q,.0011,ns=4)
a=np.linspace(-np.pi,np.pi,91)[:-1]; K.pipa('rok__tali_kulit',T(a,-.612,.0160),.0042,True,ns=6); simpul(K,'rok__tali_kulit',T(W(30),-.612,.0215),T(W(30),-.612,1.)-T(W(30),-.612),[0,1,0],.030,.0034,1.2,6)
# akabe: dua keping bertemu di tengah depan dan belakang, direbahkan di atas badan besi
D0=K.hasil(); M=medan_luar([D0[n] for n in D0 if n.startswith('do__besi') or n=='do__kulit_tepi']+[KN['shitagi__kain_baju'],KN['shitagi__kain_kerah'],KN['lengandalam__kain_baju'],MANEKIN['manekin']])
fi=[0,.16,.30,.48,.62,.76,.88,1.]; IN=np.array([[.0015,-.214,.076],[.030,-.203,.070],[.054,-.186,.048],[.071,-.166,.004],[.073,-.156,-.036],[.058,-.153,-.076],[.030,-.156,-.100],[.0015,-.158,-.106]]); OU=np.array([[.0015,-.352,.150],[.048,-.352,.148],[.086,-.335,.136],[.128,-.212,.052],[.142,-.184,-.030],[.116,-.212,-.118],[.056,-.262,-.165],[.0015,-.268,-.172]]); g=np.linspace(0,1,45); ci,co=PchipInterpolator(fi,IN)(g),PchipInterpolator(fi,OU)(g); w=np.linspace(0,1,17)
G=ci[:,None]*(1-w)[None,:,None]+co[:,None]*w[None,:,None]; G=G+np.array([0,1.,0])*(.016*np.sin(np.pi*w))[None,:,None]; x0=G[[0,-1],:,0].copy(); G=rebahkan(G,M,.0062,lambda Q:u_(Q-np.array([0,-.345,-.01]))); G[[0,-1],:,0]=x0; SA=kisi_S(G); pusat=np.array([0,-.30,-.02]); ra=lambda Q:Q-pusat; KA=Kaku(); us=np.linspace(-1,1,45); vs=np.linspace(0,1,13); KA.lembar('akabe__besi',SA,us,vs,0.,.0022,ra); A_,V_=tepian(SA,us,vs); q,_=tata(SA,A_,V_,.0011,ra); KA.pipa('akabe__besi_pita',q,.0025,True,ns=6); S2=lambda a,v:SA(a,.90+.055*np.asarray(v,float)); KA.lembar('akabe__emas_tua',S2,us,np.linspace(0,1,3),.0024,.0006,ra)
q=SA(us,0.); up=np.array([0,1.,0]); oo=u_((q-np.array([0,0,-.02]))*[1,0,1]); S3=lambda a,v:SA(a,0*np.asarray(a,float))+up*(.011*np.asarray(v,float)+0*np.asarray(a,float))[...,None]+u_((SA(a,0*np.asarray(a,float))-np.array([0,0,-.02]))*[1,0,1])*(.004*np.asarray(v,float)**2+0*np.asarray(a,float))[...,None]; KA.lembar('akabe__besi',S3,us,np.linspace(0,1,4),0.,.0020,lambda Q:(Q-[0,0,-.02])*[1,0,1]); KA.pipa('akabe__besi_pita',S3(us,1.),.0024,ns=6); [KA.bola('akabe__besi_gelap',SA(np.array(a),np.array(.80))+u_(ra(SA(np.array(a),np.array(.80))))*.003,.0034,(1,1,1),1) for a in np.linspace(-.9,.9,10)]
KA.pipa('akabe__tali_kulit',np.array([SA(np.array(-.97),np.array(.30))+[0,.001,.006],[0,-.245,0]+SA(np.array(-.97),np.array(.30))*[0,0,1]+[0,0,.007]]),.0026,ns=6)
duakali(K,KA)
# bilah bahu: tujuh bilah sempit melengkung dari tepi akabe ke lengan atas
D0=K.hasil(); M2=medan_luar([D0[n] for n in D0 if n.startswith(('do__besi','akabe__besi'))]+[KN['shitagi__kain_baju'],KN['lengandalam__kain_baju'],MANEKIN['manekin']]); S0,E0=P['shoulder'],P['elbow']; f=u_(E0-S0); f[2]=0; f=u_(f); nn=np.array([-f[1],f[0],0.]); z=np.array([0,0,1.]); KB=Kaku(); th=np.linspace(-1,1,31)
for j in range(7):
    u=-.066+.0285*j; hw=W(86-3*j); w_=np.linspace(-.5,.5,5); G=S0+f*(u+w_*.034)[None,:,None]+(nn*np.cos(th*hw)[:,None]+z*np.sin(th*hw)[:,None])[:,None]*(.030)+nn*(-.0*w_)[None,:,None]; G=rebahkan(G,M2,.0060+.0016*(j%2)+.0042*(.5-w_)[None,:],lambda Q,u=u:u_((Q-(S0+f*u-nn*.03))-((Q-(S0+f*u-nn*.03))@f)[...,None]*f),halus=(3.,.01)); SB=kisi_S(G); rb=lambda Q,u=u:Q-(S0+f*u-nn*.03); us=np.linspace(-1,1,31); vs=np.linspace(0,1,5); nm='sode'; KB.lembar(nm+'__besi',SB,us,vs,0.,.0018,rb); A_,V_=tepian(SB,us,vs); q,_=tata(SB,A_,V_,.0009,rb); KB.pipa(nm+'__besi_pita',q,.0019,True,ns=5)
    if j<6: [KB.pipa(nm+'__tali_kulit',np.stack([SB(np.array(a),np.array(v))+u_(rb(SB(np.array(a),np.array(v))))*.0036 for v in(.25,.95)]),.0026,ns=5) for a in(-.62,0,.62)]
duakali(K,KB); D=K.hasil(); simpan('badan.npy',D); jumlah(D)
