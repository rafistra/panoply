# Bangsawan pemanah Angola sekitar 1670 menurut Parma Watercolors nomor 70; belati leher dan kapak menurut nomor 81
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/africa/kit.py').read(),'africa/kit.py','exec'))
Z=Zirah('kongo'); K=Z.K
Z.bahan('besi','tali_kulit',kain_garis=dict(jenis='ubin',peta='cloth.jpg',kasar=.95,dua=True),kucing=dict(jenis='ubin',peta='wildcat.jpg',kasar=.95,dua=True),ekor='bulu_pendek #a5793f',kain_merah='katun #98302a',kain_putih='katun #ded5c0',kulit_kayu='katun #a33a2c',tali_kuning='katun #a5823f',kayu_gagang='kayu #5b3a22',kayu_busur='kayu #a0743c',balutan='kulit #3a281b',tali_busur='polos #cdbd94',kayu_panah='kayu #9a7a4a',bulu_gelap='polos #1d1b1c',rambut_kepala='polos #17110e')
im=kanvas(1100,420,(168,178,182)); d=ImageDraw.Draw(im); W_,H_=im.size; rng=np.random.default_rng(4)
for y0,h,c in((.00,.10,(206,206,198)),(.16,.05,(206,206,198)),(.36,.05,(206,206,198)),(.58,.06,(206,206,198)),(.80,.20,(200,200,192))): d.rectangle([0,H_*y0,W_,H_*(y0+h)],fill=c)
for y0,h,c in((.12,.014,(38,44,62)),(.145,.007,(30,30,34)),(.235,.008,(74,90,112)),(.31,.016,(38,44,62)),(.345,.008,(30,30,34)),(.44,.007,(74,90,112)),(.52,.014,(38,44,62)),(.555,.008,(30,30,34)),(.67,.007,(74,90,112)),(.74,.014,(38,44,62)),(.785,.010,(30,30,34)),(.83,.010,(38,44,62)),(.87,.010,(30,30,34)),(.905,.010,(38,44,62)),(.94,.014,(30,30,34))): d.rectangle([0,H_*y0,W_,H_*(y0+h)],fill=c)
simpan_cat(im,AS(Z)+'cloth.jpg',aus=.15,seed=3)
Z.kain_lilit('kain','kain_garis',atas=-.585,hem=-1.085,kibar=.040,lipat=.014,nl=9,tebal=.0062,longgar=.0026,potong=None); Z.peta_silinder(['kain__kain_garis'],-1.095,-.575)
im=cat_kulit(520,760,(196,150,70),(36,26,18),n=330,besar=(9,16),seed=8,roset=False,tepi_gelap=.15,bulu_=42000,perut=(214,180,112)); simpan_cat(im,AS(Z)+'wildcat.jpg',aus=.12,seed=2); uv_=lambda a,v:np.stack([np.asarray(a)*.5+.5,np.asarray(v)],-1)
gerigi=lambda a,f=0.:-.050*np.abs(np.sin((a*3.5+f)*np.pi/2))**.7-.018*np.cos(a*5+f)
for t0,lb,y1,f in((6,.142,-.945,0.),(-112,.100,-.870,1.)):
    Z.celemek('kulit','kucing',y0=-.588,y1=y1,t0=t0,lebar=lambda v,lb=lb:lb*(.86+.22*np.sin(np.clip(v,0,1)*np.pi)),tebal=.0042,ruang=.0035,lipat=.004,nl=3,bawah=lambda a,f=f:gerigi(a,f),uv=uv_,nu=61)
    if f==0: p=Z.FC(-.02,.97,.004); e=np.linspace(0,1,22); K.pipa('kulit__ekor',p+np.stack([.014*np.sin(e*5),.03-.285*e,.006*np.sin(e*4)],1),np.interp(e,[0,.1,.85,1],[.0110,.0150,.0110,.0030]),ns=9)
Z.sabuk('ikat_pinggang','kain_merah',y=-.590,w=.0240,tebal=.0056,ujung=0); Z.sabuk('ikat_pinggang','kain_putih',y=-.562,w=.0060,tebal=.0066,ujung=0)
for t0,y1 in((-128,-.940),(-140,-.970),(-151,-.930)): Z.celemek('ikat_pinggang','kain_merah',y0=-.590,y1=y1,t0=t0,lebar=lambda v:.019+.004*v,tebal=.0036,ruang=.0070,lipat=.006,nl=2)
# pita lengan atas dengan simpul dua lingkaran di sisi luar
T_,ke_,_=Z.di_anggota('lengan',.090,.190,.0012); K2=Kaku(); K2.lembar('pita_lengan__kulit_kayu',lambda a,v:T_(np.asarray(a),.022+.038*np.asarray(v),0.),np.linspace(-np.pi,np.pi,57),np.linspace(0,1,7),0.,.0026,lambda Q:T_.luar(Q))
best=max(np.linspace(-np.pi,np.pi,37)[:-1],key=lambda a:T_(np.array([a]),np.array([.041]),0.)[0][0]); c=T_(np.array([best]),np.array([.041]),.0040)[0]; n=np.array([1.,0,0]); f_=np.array([0,0,1.]); K2.bola('pita_lengan__kulit_kayu',c+n*.004,.0105,(.8,1,1.1),2); e=np.linspace(0,1,24)
for s in(1,-1):
    lp=c+n*.008+np.stack([.018*np.sin(e*np.pi),.030*np.sin(e*2*np.pi)*.62+.016*np.sin(e*np.pi),s*.066*np.sin(e*np.pi)],1); K2.isi('pita_lengan__kulit_kayu',[Sj.pita(lp,np.repeat([[1.,.15,0]],24,0),.0022,.0260)]); ek=c+n*.006+np.stack([.010*np.sin(e*2),-.100*e,s*(.006+.026*e)],1); K2.isi('pita_lengan__kulit_kayu',[Sj.pita(ek,np.repeat([[.25,0,1.]],24,0),.0022,.0220)])
Z.pasang_anggota(K2,'lengan_')
# belati leher di belakang bahu kiri, menggantung pada tali
Z.kalung_manik('belati','tali_kuning',y=-.120,r=.0030,turun=.018) ; U=np.minimum(Z.B,Z.L); up=u_(np.array([-.46,.88,.0])); p0=np.array([.045,-.155,-.060])
q=np.array([p0-up*x for x in np.linspace(-.02,.215,12)]); k=radius(U,Z.lo,Z.h,np.stack([q[:,0],q[:,1],0*q[:,0]+Z.CZ],1),np.repeat([[0,0,-1.]],12,0),.3); za=Z.CZ-k-.010; A_=np.polyfit(np.linspace(-.02,.215,12),za,1); gs=min(0.,float((za-np.polyval(A_,np.linspace(-.02,.215,12))).min())); sb=np.array([up[1],-up[0],0]); ke=lambda Q:np.stack([p0[0]-up[0]*Q[:,1]+sb[0]*Q[:,0],p0[1]-up[1]*Q[:,1]+sb[1]*Q[:,0],np.polyval(A_,Q[:,1])+gs-Q[:,2]],1)
e=np.linspace(0,1,20); w=np.interp(e,[0,.15,.45,.8,1],[.0080,.0170,.0225,.0150,.0006]); keping(K,'belati__besi',[(a,.050+.165*b) for a,b in zip(w,e)]+[(-a,.050+.165*b) for a,b in zip(w[::-1],e[::-1])],-.0018,.0018,ke,.0013); K.pipa('belati__kayu_gagang',ke(np.array([[0,-.018,0],[0,-.006,0],[0,.030,0],[0,.056,0]])),np.array([.0110,.0100,.0078,.0095]),ns=10); K.pipa('belati__tali_kuning',np.array([ke(np.array([[0,-.010,0]]))[0],[.040,-.138,-.050],[.034,-.122,-.044]]),.0030,ns=7); K.pipa('belati__tali_kuning',ke(np.stack([.0112*np.cos(e[:16]*8),-.006+.004*e[:16],.0112*np.sin(e[:16]*8)],1)),.0024,ns=6)
# kapak perang diselipkan di ikat pinggang kiri depan
KX=Kaku(); e=np.linspace(0,1,14); KX.pipa('kapak__kayu_gagang',np.stack([.012*np.sin(e*np.pi),-.240+.450*e,0*e],1),.0092*np.interp(e,[0,.03,.08,1],[1.7,1.6,1.,1.05]),ns=10); th=np.linspace(-.62,.62,17); keping(KX,'kapak__besi',[(-.004,.176),(-.004,.156)]+[(.118*np.cos(a)-.004,.166+.112*np.sin(a)) for a in th],-.0024,.0024,lambda Q:Q,.0020)
G=KX.hasil(); As=np.concatenate([titik_permukaan(m[0],m[2],.008) for m in G.values()]); d_=u_(np.array([-.34,.94,.0])); best=None; FB=np.minimum(Z.B,.2)
for tt in(34,40,46):
    n=np.array([np.sin(W(tt)),0,np.cos(W(tt))]); t_=np.array([n[2],0,-n[0]]); dr=u_(t_*-.42+np.array([0,.90,0])); u=u_(np.cross(dr,n)); u=u if u@t_>0 else -u; R_=np.stack([u,dr,np.cross(u,dr)],1)
    for r in np.arange(.10,.30,.003):
        o=np.array([0,-.590,Z.CZ])+n*r; 
        if sampel(FB,Z.lo,Z.h,As@R_.T+o).min()>.0015: best=min(best,(r,tt,R_,o),key=lambda v:v[0]) if best else (r,tt,R_,o); break
r,tt,R_,o=best; print('  kapak di',tt,round(r,3)); [K.tambah(n,(m[0]@R_.T+o,m[1]@R_.T)+tuple(m[2:])) for n,m in G.items()]; Z.BT=np.array(Z.B); Z.tambah_medan(('kapak__',)); Z.tali_sudut('kapak','kain_merah',[(tt-16,-.586),(tt,-.590),(tt+16,-.594)],w=.040,teb=.0040,off=.0012)
# enam anak panah cadangan di belakang pinggul kanan
for i in range(6):
    c=np.array([-.088-.013*i,-.300-.012*(i%3),-.215+.008*i]); panah_lepas(K,'panah',c,L=.750,arah=u_(np.array([-.05-.016*i,.93,-.36])),bulu='bulu_gelap',kayu='kayu_panah',besi='besi',mata=True,r=.0036)
Z.tali_sudut('panah','kain_merah',[(-170,-.578),(-152,-.582),(-134,-.586)],w=.022,teb=.0040,off=.0220)
# rambut, ikat kepala, jambul bulu ayam
Z.rambut_keriting(tebal=.0130,tinggi=.006,ikal=.0026,n=13000); F=Z.ikat_kepala('kain_putih',y=.058,w=.0130,teb=.0028,condong=.010,garis='kain_merah',simpul=.10); Z.HT['kabuto_bulu']=(9,[0,.16,.04],0,1); B0=F(0.,.3,.002); rg=np.random.default_rng(6)
for i in range(26): a=(i/25-.5)*2.3+rg.normal(0,.05); d0=u_(np.array([np.sin(a)*.9,np.cos(a)*.95,.45+.25*rg.uniform(-1,1)])); bulu(K,'kabuto_bulu__bulu_gelap',B0+np.array([.010*np.sin(a),-.004,.004]),d0,u_(d0+np.array([.2*np.sin(a),-.15,.35])),.140*rg.uniform(.8,1.05),.0105,9,na=3)
e=np.linspace(0,1,26); c=B0+np.stack([.010*e,.120*np.sin(e*1.9),.020+.250*e**1.15],1); K.pipa('kabuto_bulu__bulu_gelap',c,.0014*np.interp(e,[0,1],[1.3,.4]),ns=5); tg=u_(np.gradient(c,axis=0))
for i in range(150): q=rg.uniform(.12,1); j=min(int(q*25),25); s=rg.choice([-1,1]); K.pipa('kabuto_bulu__bulu_gelap',np.array([c[j],c[j]+tg[j]*.014+[s*.012,-.004,0],c[j]+tg[j]*.030+[s*.018,-.014,0]]),np.array([.0009,.0009,.0003]),ns=3)
B=Kaku(); q=np.array([[0,-.575,-.115],[0,-.44,-.052],[0,-.22,-.010],[0,0,0],[0,.22,-.010],[0,.44,-.052],[0,.575,-.115]]); e=np.linspace(0,1,60); p=Cs(np.linspace(0,1,7),q)(e); batang_busur(B,'busur__kayu_busur',p,np.interp(e,[0,.06,.5,.94,1],[.0050,.0095,.0135,.0095,.0050]),np.interp(e,[0,.06,.5,.94,1],[.0045,.0080,.0115,.0080,.0045])); B.pipa('busur__tali_busur',np.array([p[1],(p[1]+p[-2])/2,p[-2]]),.0013,ns=5)
for x in(.12,.24,.37,.63,.76,.88): j=int(x*59); tg=u_(p[j+1]-p[j-1]); th=np.linspace(0,30,60); u=np.array([1.,0,0]); v=np.cross(tg,u); w=.0125*np.interp(x,[0,.5,1],[.8,1.1,.8]); B.pipa('busur__balutan',p[j]+tg*np.linspace(-.012,.012,60)[:,None]+w*(np.cos(th)[:,None]*u+np.sin(th)[:,None]*v),.0016,ns=5)
T=Kaku(); panah_lepas(T,'panah_tangan',[0,-.300,0],L=.750,arah=(0,-1.,0),bulu='bulu_gelap',kayu='kayu_panah',besi='besi',mata=True,r=.0040)
Z.ikut=dict(rambut='helm')
Z.selesai(['kain','kulit','ikat_pinggang','pita_lengan','belati','kapak','panah','helm','busur','panah_tangan'],'helm',kanan=dict(K=T,grup='panah_tangan',nama='panah_tangan',r=.0070,titik=(-.36,-.55,.25),poros=(.25,.55,.80)),kiri=dict(K=B,grup='busur',nama='busur',r=.0128,titik=(.40,-.52,.24),poros=(.05,1,.10)))
