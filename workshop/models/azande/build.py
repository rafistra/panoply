# Pejuang Azande sekitar 1878 menurut foto Buchta, Schweinfurth, perisai dan tombak Petherick, serta kpinga Pitt Rivers Museum
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/africa/kit.py').read(),'africa/kit.py','exec'))
Z=Zirah('azande'); K=Z.K
Z.bahan('tali_kulit','kulit','besi','besi_gelap','kuningan','tembaga','kulit_sarung',kulit_kayu='katun #7d4a30',kulit_coklat='bulu_pendek #6b4a30',cowrie='polos #e6dcc4',genet=dict(jenis='ubin',peta='genet.jpg',kasar=.95,dua=True),colobus_hitam='rambut #16130f',colobus_putih='rambut #ded6c4',gading='polos #e2d6b8',manik_biru='polos #2d5a93',rambut_kepala='polos #1d1713',jerami='anyaman #c9a75e',jerami_gelap='anyaman #6a4a2c',rotan='kayu #8a6334',bulu_gelap='polos #1a1817',kayu_gelap='kayu #4a2f1c',kayu_tombak='kayu #7b5836',tali_serat='anyaman #8a6c42',papan='kayu #3a2619',tepi_perisai='anyaman #4a3422',tali_pegangan='kayu #5a3c24',muka=dict(jenis='ubin',peta='shield.jpg',kasar=.85))
Z.kain_lilit('cawat','kulit_kayu',atas=-.600,hem=-.880,kibar=.010,lipat=.006,tebal=.0060,longgar=.0026)
im=cat_kulit(360,560,(168,140,96),(46,34,24),n=150,besar=(7,13),seed=5,roset=False,tepi_gelap=.25,bulu_=22000,ragam=9); simpan_cat(im,AS(Z)+'genet.jpg',aus=.15,seed=2)
uv_=lambda a,v:np.stack([np.asarray(a)*.5+.5,np.asarray(v)],-1); ekor=lambda a,i:.018*np.sin(a*4+i)+.012*np.sin(a*9+2*i)-.030*(1-a**2)
Z.celemek('kulit','kulit_coklat',y0=-.622,y1=-1.000,t0=180,lebar=lambda v:.165+.035*v,tebal=.0040,ruang=.0035,lipat=.007,nl=4,bawah=lambda a:ekor(a,1))
for i,(t0,lb,y1) in enumerate(((66,.085,-.985),(-66,.085,-1.000),(124,.075,-1.030),(-124,.075,-1.010))):
    Z.celemek('kulit','genet',y0=-.618,y1=y1,t0=t0,lebar=lambda v,lb=lb:lb*(.80+.35*np.sin(np.clip(v*1.1,0,1)*np.pi)),tebal=.0036,ruang=.0040,lipat=.005,nl=3,bawah=lambda a,i=i:ekor(a,i),uv=uv_); q=Z.FC(0.,.98,.004); e=np.linspace(0,1,12); K.pipa('kulit__kulit_coklat',np.stack([q[0]+.010*np.sin(e*4+i),q[1]-.190*e+.01,q[2]+.006*np.sin(e*3)],1),np.interp(e,[0,.15,.8,1],[.0050,.0090,.0080,.0020]),ns=8)
Z.celemek('kulit','kulit_coklat',y0=-.620,y1=-.985,t0=0,lebar=lambda v:.085*(.85+.3*np.sin(np.clip(v,0,1)*np.pi)),tebal=.0036,ruang=.0040,lipat=.003,bawah=lambda a:-.035*(1-a**2)); FC=Z.FC; rg=np.random.default_rng(3)
for i in range(620):      # bulu panjang colobus: tengah gelap, tepi pucat
    a,v=rg.uniform(-1,1),rg.uniform(.02,.97); p=FC(a,v,.004); n=u_(p*[1,0,1]-[0,0,Z.CZ]); L=rg.uniform(.055,.095); e=np.linspace(0,1,5)[:,None]; K.pipa('kulit__colobus_putih' if abs(a)+rg.normal(0,.10)>.66 else 'kulit__colobus_hitam',p+n*(.006+.010*np.sin(e*2.6))+np.array([a*.014,-L,0])*e,.0013*np.array([1.,1.1,1.,.7,.25]),ns=3)
Z.sabuk('ikat_pinggang','tali_kulit',y=-.604,w=.0200,tebal=.0036,ujung=0); TS=TabungBadan(np.minimum(Z.B,.2),Z.lo,Z.h,Z.CZ,-.64,-.57,.0004,None,None)
for a in np.arange(0,2*np.pi,2*np.pi/58):
    for dy in(.0105,-.0105): r=float(TS.r(np.array([a]),np.array([-.604+dy]))[0]); n=np.array([np.sin(a),0,np.cos(a)]); K.bola('ikat_pinggang__cowrie',np.array([0,-.604+dy,TS.CZ])+n*r,.0068,(.9,.72,.9),1)
Z.kalung_manik('kalung','manik_biru',y=-.128,r=.0030,turun=.022,n=2); U_=np.minimum(Z.B,Z.L)
for t in np.linspace(-62,62,15): d=np.array([np.sin(W(t)),0,np.cos(W(t))]); y=-.170-.020*np.cos(W(t))**2; c=np.array([0,y,Z.CZ+.010]); p=c+d*float(radius(U_,Z.lo,Z.h,c[None],d[None],.26)[0]); ke=u_(np.array([np.sin(W(t))*.9,-1.,.10])); q=np.stack([p+d*.003+ke*s+d*.010*(s/.04)**2 for s in np.linspace(0,.040,7)]); K.pipa('kalung__gading',q,np.array([.0042,.0046,.0044,.0038,.0030,.0019,.0005]),ns=7)
Z.gelang('gelang','besi','hasta',.180,n=3,r=.0026); Z.gelang('gelang','besi','betis',-1.500,n=2,r=.0026)
# belati dalam sarung kulit di pinggul kiri
LB=.335; lb=[(0,.0420),(.25,.0330),(.6,.0200),(.9,.0095),(1,.0006)]; KP=Kaku(); g=sarung_pedang(KP,LB,lb,kulit='kulit_sarung',logam='tali_kulit',gelang=(.10,),nm='belati',gelang_h=.010,ujung=.02,lebih=.0045,tt=.0070,cincin=False); KP.loft('belati__kayu_gelap',[-.142,-.138,-.120,-.085,-.050,-.022,-.008,.004],0.,[.0240,.0265,.0240,.0115,.0135,.0115,.0230,.0250],[.0110,.0130,.0120,.0095,.0110,.0095,.0110,.0105],nj=18); [KP.loft('belati__tali_serat',[y-.0022,y,y+.0022],0.,[.0118,.0136,.0118],[.0098,.0112,.0098],nj=12) for y in np.arange(-.100,-.030,.0052)]; Z.gantung(KP,g,sisi=1,pit=(62,70,78),yaw=(-8,0,8),zz=(.02,.05,.08),tali='tali_kulit')
# rambut: belahan tengah, gulungan berusuk di kedua sisi, dan kepangan yang jatuh ke dada
H=Helm(Z,AX=.0960,AF=.1050,AB=.1160,Yb=.040,Yt=.142,pang=2.1,rim=lambda t:.022*np.exp(-(t/.85)**2),relief=lambda t,f:(.0040*np.abs(np.sin(t*9))-.002)*np.clip((1-f)*3,0,1)); H.kubah('rambut_kepala',teb=.0050,nu=181,nv=33,nm='rambut_atas',gulung=0,lapis='rambut_kepala'); rambut_sisi(H,'rambut_kepala',lambda t:.072+.022*np.clip(-np.cos(t),0,1),lambda t,v:.012*np.sin(np.clip(v,0,1)*np.pi)*np.abs(np.sin(t)),t0=72.,alur=18,dalam=.0052,teb=.014,nu=181,nv=25)
Z.HT['kabuto_kepang']=(2,[0,.01,.04],0,1); KL=Kulit(np.minimum(Z.B,Z.L),Z.lo,Z.h)
for sg in(1,-1):
    for i,(t,L) in enumerate(((66,.185),(74,.215))):
        p0=H(W(sg*t),0.,.002)-[0,.050,0]; e=np.linspace(0,1,30); p=p0+np.stack([sg*(.004+.006*i)*np.sin(e*2),-L*e,.030*e**1.5+.004*i],1); d_=sampel(KL.F,KL.lo,KL.h,p); q=p.copy(); k=d_<.0075; q[k]=KL.tempel(p[k],.0075,8) if k.any() else q[k]; q=N.gaussian_filter1d(q,1.2,axis=0,mode='nearest'); K.pipa('kabuto_kepang__rambut_kepala',q,.0058*(1+.22*np.abs(np.sin(e*26)))*np.interp(e,[0,.9,1],[1,.9,.4]),ns=8)
Z.rambut(janggut=True,garis=((0,.064),(3.15,.05)),tebal=.0034)
# topi jerami: bundar di bawah, persegi di atas, jambul bulu, dua jepit rambut
Z.HT['kabuto_topi']=(12,[0,.16,.02],0,1); y0,y1=.083,.188; cz=-.008
def FT(a,v): a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); pg=2+5*np.clip(v*1.15,0,1)**1.5; s_=np.where(v<.5,1.,1.); R=(np.abs(np.sin(a))**pg+np.abs(np.cos(a))**pg)**(-1/pg); w=np.interp(v,[0,.15,1],[.0930,.0900,.0620]); w=w*(1+.006*np.sin(v*60)); return np.stack([R*w*np.sin(a)*.98,y0+(y1-y0)*v+.010*np.cos(a)*(1-v),cz+R*w*np.cos(a)*1.10],-1)
a_=np.linspace(0,2*np.pi,97); K.lembar('kabuto_topi__jerami',FT,a_,np.linspace(0,1,41),-.0040,.0040,lambda Q:(Q-[0,0,cz])*[1,0,1]); K.lembar('kabuto_topi__jerami',lambda u,v:FT(v*0+u,0*v+1.)*np.stack([v,0*v+1,0*v+1],-1)*[1,1,1]+np.stack([0*v,.004*(1-v**2),(1-v)*(cz-FT(u,0*v+1.)[...,2])],-1),a_,np.linspace(0,1,9),-.0030,.0030,lambda Q:0*Q+[0,1.,0])
for v0 in(.22,.58):
    for k in(0,1): e=np.linspace(0,2*np.pi,145); z=np.abs(((e*12/np.pi+k)%2)-1); p=FT(e,v0+.13*z); n=u_((p-[0,0,cz])*[1,0,1]); K.pipa('kabuto_topi__jerami_gelap',p[:-1]+n[:-1]*.0003,.0016,True,ns=5)
[K.pipa('kabuto_topi__rotan',np.array([[sx*.066,y1+.004,cz+sz*.072],[0,y1+.012,cz],[-sx*.066,y1+.004,cz-sz*.072]]),.0032,ns=7) for sx,sz in((1,1),(1,-1))]; e=np.linspace(0,2*np.pi,61)[:-1]; K.pipa('kabuto_topi__jerami_gelap',FT(e,0*e)+[0,0,0],.0036,True,ns=7)
rg=np.random.default_rng(5); Z.HT['kabuto_jambul']=(14,[0,.14,0],0,1)
for i in range(13): a=rg.uniform(0,6.28); c=rg.uniform(.05,.42); ke=np.array([np.sin(a),0,np.cos(a)]); bulu(K,'kabuto_jambul__bulu_gelap',np.array([0,y1+.004,cz])+ke*.005,u_(np.array([0,1.,0])+ke*c*.6),u_(np.array([0,.55,0])+ke*(c+.35)),rg.uniform(.19,.25),.0165,9)
K.loft('kabuto_jambul__tali_serat',[y1+.002,y1+.004,y1+.026,y1+.028],0.,[.0085,.0100,.0090,.0070],[.0085,.0100,.0090,.0070],nj=12,z=cz)
Z.HT['kabuto_jepit']=(16,[-.16,.05,0],0,1); p0,p1=np.array([-.125,.128,.040]),np.array([.108,.146,-.050]); K.pipa('kabuto_jepit__besi',np.stack([p0,p1]),.0024,ns=7); e=np.linspace(-1.2,1.2,15); u=u_(p0-p1); K.pipa('kabuto_jepit__besi',p0+u*(.016-.0160*np.cos(e))[:,None]*1.+np.array([0,1.,0])*(.018*np.sin(e))[:,None],.0024*np.interp(np.abs(e),[0,1.2],[1.,.3]),ns=7)
# tombak berkait 216 cm
T=Kaku(); YP=-1.08; tongkat(T,'tombak',YP,.76,.0100,bahan='kayu_tombak'); T.loft('tombak__tali_kulit',[.700,.702,.818,.820],0.,[.0108,.0120,.0112,.0100],[.0108,.0120,.0112,.0100],nj=12); T.loft('tombak__besi',[.815,.90,.925],0.,[.0070,.0058,.0058],[.0070,.0058,.0058],nj=10)
keping(T,'tombak__besi',[(.005,.915),(.0165,.930),(.0150,.950),(.0160,1.000),(.0110,1.050),(.0,1.085),(-.0110,1.050),(-.0160,1.000),(-.0150,.950),(-.0165,.930),(-.005,.915)],-.0020,.0020,lambda q:q,.0013); T.pipa('tombak__besi',np.array([[0,.915,0],[0,1.060,0]]),np.array([.0036,.0010]),ns=6)
for y in np.arange(.838,.912,.018):
    for sg in(1,-1): T.pipa('tombak__besi',np.array([[sg*.004,y+.006,0],[sg*.011,y-.002,0],[sg*.0150,y-.012,0]]),np.array([.0026,.0020,.0004]),ns=5)
# perisai anyaman rotan 111,6 x 56,3 cm
wp,hp=640,1268; im=kanvas(wp,hp,(44,33,25)); d=ImageDraw.Draw(im); W_,H_=im.size; rng=np.random.default_rng(4); kn=(196,156,78); Lb=.2815; Hb=.558; X=lambda x:W_*(.5+x/(2*Lb)); Y=lambda y:H_*(.5-y/(2*Hb)); kl=garis_lonjong(Lb,Hb,3.); q=np.linspace(-Hb,Hb,241)
for k in range(4): s=.935-.022*k; P_=[(X(s*w),Y(s*y)) for w,y in zip(garis_lonjong(Lb,Hb,3.)(q),q)]+[(X(-s*w),Y(s*y)) for w,y in zip(garis_lonjong(Lb,Hb,3.)(q)[::-1],q[::-1])]; d.line(P_+[P_[0]],fill=kn,width=11)
d.rectangle([X(-.090),Y(.270),X(.090),Y(-.270)],fill=kn); d.rectangle([X(-.010),Y(.270),X(.010),Y(-.270)],fill=(44,33,25))
for sx in(1,-1):
    for cy in np.linspace(-.205,.205,4):
        for i in range(-4,5):
            for j in range(-4,5):
                if abs(i)+abs(j) in(4,2,1) and not(abs(i)+abs(j)==2 and i*j==0): x,y=sx*.050+i*.0078,cy+j*.0108; d.rectangle([X(x-.0042),Y(y+.0056),X(x+.0042),Y(y-.0056)],fill=(44,33,25))
for sy in(1,-1):
    for g0,g1,c in((0,1.,kn),(.14,.80,(44,33,25)),(.36,.56,kn)): y0_,y1_=sy*(.270+.075*g0/2),sy*(.345-.075*g0/2); xw=.190-.040*g0; d.polygon([(X(-xw),Y(y0_)),(X(xw),Y(y0_)),(X(xw+.026*(1-g0)),Y((y0_+y1_)/2)),(X(xw),Y(y1_)),(X(-xw),Y(y1_)),(X(-xw-.026*(1-g0)),Y((y0_+y1_)/2))],fill=c)
A=np.asarray(im,dtype=float); yy=np.arange(H_)[:,None]; xx=np.arange(W_)[None]; A=A*(.80+.20*np.abs(np.sin(yy*np.pi/9)))[...,None]*(1-.16*(((xx//7+(yy//9)%2*1)%2)==0))[...,None]+rng.normal(0,4,(H_,W_,1)); im=Image.fromarray(np.clip(A,0,255).astype(np.uint8)); simpan_cat(im,AS(Z)+'shield.jpg',aus=.12,seed=6)
S=Kaku(); SF=bentuk_garis(garis_lonjong(Lb,Hb,3.),-Hb,Hb,cekung=.022,lengkung=.018,relief=lambda x,y:.014*np.exp(-((x/.06)**2+(y/.07)**2)**2)); dl,bl=perisai_kulit(S,SF,TK=.008,rt=.0090,pegang=('tengah',-.046),paku_pegang=False); keping(S,'perisai__papan',bulatkan(.150,.375,.012),-.0205,-.0150,lambda q:q,.0012)
def kpinga(K_,T_,R=np.eye(3)):      # pisau lempar tiga bilah, satu lempeng besi
    P1=[(-.0085,.0),(-.0095,.100),(-.012,.300),(-.016,.335),(-.070,.322),(-.110,.298),(-.128,.262),(-.108,.268),(-.070,.292),(-.030,.300),(-.012,.300)]; f=lambda q:(np.asarray(q)@R.T)+T_
    keping(K_,'kpinga__besi',[(-.0085,.0),(.0085,.0),(.0105,.300),(.014,.345),(-.014,.345),(-.012,.300)],-.0013,.0013,f,.0007); keping(K_,'kpinga__besi',[(-.010,.300),(-.004,.332),(-.060,.334),(-.105,.312),(-.132,.270),(-.108,.280),(-.070,.298),(-.035,.300)],-.0012,.0012,f,.0006)
    keping(K_,'kpinga__besi',[(-.014,.340),(.014,.338),(.040,.368),(.040,.405),(.010,.434),(-.034,.440),(-.004,.415),(.006,.392),(-.004,.374),(-.036,.372)],-.0012,.0012,f,.0006); keping(K_,'kpinga__besi',[(.004,.098),(.010,.090),(.046,.092),(.050,.104),(.034,.110),(.062,.170),(.082,.260),(.074,.288),(.052,.276),(.020,.190),(.006,.130)],-.0012,.0012,f,.0006)
    K_.pipa('kpinga__tali_serat',f(np.array([[0,-.004,0],[0,.03,0],[0,.098,0]])),np.array([.0100,.0095,.0085]),ns=9)
c,s_=np.cos(W(6)),np.sin(W(6)); kpinga(S,np.array([.010,.170,-.0205]),np.array([[c,-s_,0],[s_,c,0],[0,0,1.]])); S.pipa('kpinga__tali_kulit',np.array([[-.022,.262,-.012],[-.008,.262,-.026],[.016,.262,-.026],[.030,.262,-.012]]),.0032,ns=7)
Z.ikut=dict(janggut='helm',rambut='helm',kpinga='perisai')
Z.selesai(['cawat','kulit','ikat_pinggang','kalung','gelang','belati','helm','tombak','perisai'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0110,titik=(-.40,-.52,.215),lantai=YP),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=[0,0,-.046],r=.0098))
