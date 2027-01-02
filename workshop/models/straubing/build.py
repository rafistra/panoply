# Penunggang parade Straubing sekitar tahun 230: topeng berambut Alexander, pelindung kaki bergambar dewa, zirah sisik dua warna, perisai Medusa
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/roman/kit.py').read(),'roman/kit.py','exec'))
Z=Zirah('straubing'); K=Z.K
Z.bahan('besi','besi_tempa','besi_gelap','besi_terang','perunggu','perunggu_terang','linen','linen_cawat','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','kayu_gagang','kayu','kayu_perisai','tali_pegangan','tepi_perisai','kulit','tepi_sepatu','kuningan','tulang_gagang','gelap','perak','emas_sepuh','alas_sisik',sisik_besi='logam_kusam #8f9497',sisik_kuning='logam_kusam #b8924c',perak_kaki='perak #c2c4c4',topeng_perak='perak #cccdcb',ikal_emas='perunggu_terang #c89d4b',wol_celana='wol_halus #d9cdb0',wol_tunik='wol_halus #b52f26',lidah='kulit #c9ae80',kulit_sepatu='kulit #6a452c',bulu_merah='polos #a32a22',muka=dict(jenis='ubin',peta='shield.jpg',kasar=.55))
Z.sepatu_tali('sepatu','kulit_sepatu',tinggi=.060)
Z.celana('celana','wol_celana',gombrong=.0,n=8000)
Z.tunika(hem=-1.030,lengan=.50,lengan_prof=[(0,.005),(.20,.008),(.38,.006),(.50,.003)],n=14000)
yl,y2=-1.170,-1.535; Z.pelindung_kaki('betis','perak_kaki',y0=yl,y1=y2,sudut=108,lebih=.0050,relief=lambda a,x:.0040*np.exp(-(x/.010)**2)+.0025*np.exp(-((a*.055)/.10)**2)*0,tepi=.0024,jns_tepi='emas_sepuh',tali='tali_kulit',n_tali=2,nu=25,nv=29)
Z.pelindung_kaki('betis','perak_kaki',y0=-1.030,y1=-1.172,sudut=62,lebih=.0110,tepi=.0024,jns_tepi='emas_sepuh',tali='tali_kulit',n_tali=1,lutut=.022,nu=25,nv=17,relief=lambda a,x:.004*np.sin(np.pi*np.clip(x/.14,0,1)))
T1,L1=Z.tungkai(yl,y2,.0066); T2,L2=Z.tungkai(-1.030,-1.172,.0126); F1=lambda x,y,o=0.:(lambda x,y,o:(lambda q:q+u_(T1.luar(q))*o[...,None])(T1(x/.060,np.clip(L1*.5-y,0,L1))))(*KET(x,y,o)); F2=lambda x,y,o=0.:(lambda x,y,o:(lambda q:q+u_(T2.luar(q))*(o+.004*np.sin(np.pi*np.clip((L2*.5-y)/.14,0,1)))[...,None])(T2(x/.064,np.clip(L2*.5-y,0,L2))))(*KET(x,y,o))
def kaki_(sisi):
    KV=Kanvas(.096,.330); a=np.linspace(0,np.pi,21); KV.garis([(.036*np.cos(x),.095+.036*np.sin(x)) for x in a],.0045,150); KV.garis([(.030*np.cos(x),.095+.030*np.sin(x)) for x in a],.0018,110)
    for s_ in(1,-1): KV.garis([(s_*.036,.095),(s_*.036,-.060)],.0060,110); [KV.garis([(s_*.036-.003,y),(s_*.036+.003,y+.005)],.0016,165) for y in np.linspace(-.055,.088,16)]; KV.garis([(s_*.036-.006,.096),(s_*.036+.006,.096)],.004,170); KV.garis([(s_*.036-.006,-.062),(s_*.036+.006,-.062)],.004,170)
    if sisi<0: KV.orang((0,-.058),.150,balik=1,rok=.34,v=165,janggut=True,kanan=((.16,.60),(.19,.40)),kiri=((-.15,.62),(-.18,.50))); KV.garis([(.029,.004),(.032,-.054)],[.004,.0085],160); KV.garis([(-.026,.020),(-.028,-.006),(-.024,-.030)],[.009,.008,.003],130)
    else: KV.orang((0,-.058),.143,balik=-1,rok=.34,v=165,helm=True,kanan=((.16,.66),(.21,.72)),kiri=((-.15,.60),(-.19,.46)),jubah=[(-.10,.80),(-.02,.78),(-.10,.30),(-.24,.28),(-.20,.60)]); KV.garis([(-.030,.088),(-.030,-.056)],.0022,150); KV.bulat((.026,.004),.0125,170,.0155); KV.bulat((.026,.004),.0040,215)
    KV.garis([(-.036,-.070),(-.015,-.076),(0,-.070),(.015,-.076),(.036,-.070)],.0040,150)
    if sisi>0: [KV.garis([(s_*.005,-.120),(s_*.013,-.100),(s_*.024,-.094),(s_*.030,-.106),(s_*.026,-.118)],[.0030,.0085,.0100,.0070,.0030],165) for s_ in(1,-1)]; [KV.poli([(s_*.005,-.118),(s_*-.000,-.130),(s_*.010,-.127)],150) for s_ in(1,-1)]
    else: KV.bulat((0,-.112),.018,120); [KV.bulat((.011*np.cos(t),-.112+.011*np.sin(t)),.0046,175) for t in np.arange(8)*np.pi/4]; KV.bulat((0,-.112),.0050,210)
    KL=Kanvas(.096,.128); m=1 if sisi<0 else -1; KL.poli([(-.030,-.056),(.026,-.056),(.022,-.030),(.006,-.022),(-.016,-.022),(-.030,-.034)],130); KL.bulat((m*.002,.004),.017,175,.021); KL.garis([(m*.017,.006),(m*.023,-.002)],.006,175); KL.bulat((-m*.003,.018),.021,205,.017); KL.garis([(m*.016,.022),(m*.004,.046),(-m*.020,.040),(-m*.030,.014),(-m*.028,-.012)],[.006,.012,.012,.010,.004],185); KL.garis([(m*.034,-.056),(m*.036,.040)],.0024,140); KL.poli([(m*.036,.056),(m*.031,.042),(m*.041,.042)],190)
    K2=Kaku(); relief_warna(K2,'betis',F1,KV,'emas_sepuh',tinggi=.0036,n=(50,124)); relief_warna(K2,'betis',F2,KL,'emas_sepuh',tinggi=.0036,n=(50,56)); [K2.pipa('betis__emas_sepuh',np.array([F2(x,-.066,.003)+[0,.006,0],F1(x,L1*.5-.004,.005)]),.0032,ns=8) for x in(-.006,.006)]; return K2
for s_ in(1,-1): [K.tambah(n,m if s_>0 else cermin([m])[0]) for n,m in kaki_(s_).hasil().items()]
Z.baju('zirah','alas_sisik',hem=-.850,leher=-.142,lengan=.130,tebal=.0042,jarak=.0010,longgar=.002,lengan_prof=[(0,.003),(.130,.005)],kibar=.024,lipat=.006,nl=6,ikat=-.60,cekik=.002,n=7500)
Z.pteruges('zirah','lidah',y0=-.840,panjang=.085,n=24,lapis=1,bulat=.25,kembang=.012); Z.pteruges_bahu('zirah','lidah',s0=.105,s1=.190,n=11,sudut=150)
kw=dict(w=.0285,h=.0390,step=.0390*.56*1.25,nt=3,lengan_batas=.196,min_=3,leher=lambda p:p[:,1]<-.140-.28*np.clip(p[:,2],-.05,1)); Z.badan_lempeng('zirah','sisik_besi',-.846,-.146,pilih=lambda k:k%2==0,**kw); Z.badan_lempeng('zirah','sisik_kuning',-.846,-.146,pilih=lambda k:k%2==1,**kw); Z.lengan_lempeng('zirah','sisik_besi',s0=-.100,s1=.140,w=.0270,h=.0350,step=.0350*.58,nt=3); Z.tambah_medan(('zirah__sisik',))
def dada(Kc,nm,G,sg):
    KV=Kanvas(.072,.140); m=-sg; F=lambda x,y,o=0.:G(np.asarray(x)/.041,.5-np.asarray(y)/.150,o); KV.poli([(-.018,-.018),(.018,-.018),(.014,-.004),(-.012,-.002)],130); KV.bulat((0,.010),.0110,175,.0135); KV.garis([(m*.009,.011),(m*.014,.005)],.0045,175); KV.bulat((-m*.002,.018),.0140,205,.0110); KV.garis([(m*.010,.024),(0,.036),(-m*.016,.030),(-m*.021,.010)],[.004,.008,.008,.003],180); elang_(KV,(0,.045),.022,v=165); KV.bulat((0,-.042),.0165,130); KV.bulat((0,-.042),.0120,90); KV.bulat((0,-.042),.0050,200); relief_warna(Kc,'zirah',F,KV,'emas_sepuh',tinggi=.0030,n=(44,80),dasar=.0016)
Z.pelat_dada_sisik('zirah','perak',x=.078,y0=-.212,y1=-.362,hias=dada); Fm=Z.muka_badan(1); [K.pipa('zirah__perunggu_terang',Fm(np.array([-.012,.012]),np.array([y,y]),.007),.0036,ns=8) for y in(-.250,-.325)]
Z.cingulum('sabuk','kulit_sabuk','perunggu_terang',y=-.600,w=.0175,n=0,tali=0,ring=True)
b='besi_gelap'; H=Helm(Z,AX=.1030,AF=.1205,AB=.1260,Yb=.046,Yt=.172,pang=2.15,profil=PROFIL_BULAT,rim=lambda t:-.070*ss((q_(t)-94)/28)); H.kubah(b,gulung=.0016)
H.ikal_rambut(b,f0=.02,f1=.60,baris=4,n=15,r=.0034,besar=.0150,nm='kubah',t0=92); H.ikal_rambut(b,f0=.30,f1=.62,baris=2,n=15,r=.0032,besar=.0140,nm='kubah')
for i in range(26): a0=i*2*np.pi/26; e=np.linspace(0,1,9); H.garis_kubah(b,a0+e*1.1,.70+.29*e,.0026*np.interp(e,[0,.5,1],[.5,1,.5]),nm='kubah')
H.pita_tegak('perunggu_terang',sudut=(90,270),w0=.0100,w1=.0085,f0=.0,f1=.99,teb=.0016,nm='hias',o=.0040); q=H.tahap('hias',17,(0,.02,.12))
for sg in(1,-1):
    for x in np.linspace(.06,.94,11): p=H(W(sg*90),x,.0064); n_=H.n(W(sg*90),x); (cakram_di(K,f'{q}__emas_sepuh',p,n_,.0092,ns=14) if x<.08 or x>.9 else K.bola(f'{q}__emas_sepuh',p,.0052,(.9,1.1,.8),2))
for i in range(40):      # karangan daun perunggu mengelilingi pusaran
    t0=i*2*np.pi/40; fw=.645
    for k in(1,-1): e=np.linspace(0,1,6); H.garis_kubah('ikal_emas',t0+.34*e,np.clip(fw+k*.070*np.sin(e*1.9),0,.99),.0034*np.array([.3,.8,1,1,.6,.1]),o=.0042,nm='hias')
H.garis_kubah('ikal_emas',np.linspace(0,2*np.pi,61)[:-1],.645+0*np.arange(60),.0018,o=.0044,tutup=True,nm='hias')
for sg in(1,-1): e=np.linspace(0,1,14); p=H(W(180+sg*5),.50,.006); K.isi(f'{q}__ikal_emas',[Sj.pita(np.array([H(W(180+sg*(5+9*x)),.60-.52*x,.0062) for x in e]),np.repeat([[1.,0,0]],14,0),.0014,.0058)])
H.tengkuk_pelat('besi_tempa',lebar=.040,w=68,miring=.20,rusuk=0,tepi='perunggu_terang'); q3='kabuto_tengkuk__perunggu_terang'
for j,f0 in enumerate((.035,.115)):
    for x in np.linspace(118,242,20): u_0=H(W(x+(3 if j else 0)),f0,.0016); K.pipa(q3,np.array([H(W(x+(3 if j else 0)),f0-.030,.0018),u_0,H(W(x+(3 if j else 0)),f0+.040,.0018)]),np.array([.0034,.0028,.0003]),ns=5)
M=topeng_wajah(H,'topeng_perak',y0=-.136,y1=.050,sudut=90,k=1.05,alis=1.1,mata=((.0325,-.002),(.0155,.0058)),engsel='perunggu',telinga=83,nu=77,nv=67)
q=H.tahap('topeng',12,[0,0,.16]); K.isi(f'{q}__gelap',[Sj.pita(M(np.linspace(-.13,.13,9),-.0745-.0012*np.cos(np.linspace(-3,3,9)),.0004),np.repeat([[0,1.,0]],9,0),.0008,.0016)]); [K.bola(f'{q}__gelap',M(sg*.065,-.0480,.0004),.0026,(1,1,.5),1) for sg in(1,-1)]
ikal_bingkai(H,'ikal_emas',kolom=(62,73),n=6,r=.0085,tebal=.0030,y0=.040,y1=-.100,jenis='S',dahi=True,dahi_y=(.040,.056),t_dahi=54)
for sg in(1,-1): e=np.linspace(0,1,15); K.pipa(f'{q}__ikal_emas',np.stack([sg*(.004+.020*np.sin(e*2.6)),.030+.044*e**.8-.018*e**3,0*e],1)*[1,1,0]+M(sg*(.004+.020*np.sin(e*2.6))/.115,np.clip(.030+.044*e**.8-.018*e**3,-.1,.050),.0055)*[0,0,1],.0050*np.interp(e,[0,.6,1],[.8,1,.3]),ns=8)
H.bulu_samping('bulu_merah',tinggi=.18,t=100.,f=.20,lb=.015,condong=.10,logam='perunggu_terang',nm='jambul',n=3,sebar=.12)
T=Kaku(); bubut(T,'tombak__kayu_tombak',np.r_[-.700,-.698,np.linspace(-.68,.76,16),.795,.800],np.r_[.0006,.006,np.interp(np.linspace(0,1,16),[0,.5,1],[.0085,.0095,.0088]),.0045,.0006],12)
im=kanvas_abu(520,520); gorgon(im,ular=16,s=.92,lidah=False); ar=np.asarray(im).astype(float); mk_=Image.fromarray(((ar>20)*255).astype('u1')); k=np.clip(ar/215,.35,1.15)[...,None]; wm=Image.fromarray(np.clip(np.array([222,178,74])*k+8,0,255).astype('u1'))
c=Cat(.60,1.05,'#7a2420',px=1100); bt=lambda v:np.clip(1-np.abs(v)**2.,0,1)**.5; c.bingkai(.014,.028,'#c9cac6',bt); c.bingkai(.062,.006,'#3f6b3a',bt)
for i in range(64):
    t=2*np.pi*i/64; p=np.array([.238*np.cos(t),.463*np.sin(t)]); d=u_(np.array([-.238*np.sin(t),.463*np.cos(t)])); n_=np.array([-d[1],d[0]]); [c.poli([p,p+d*.014+n_*s_*.013,p+d*.034+n_*s_*.015,p+d*.020+n_*s_*.004],'#4f8246') for s_ in(1,-1)]
px=int(.34*c.k); c.im.paste(wm.resize((px,px)),(c.im.width//2-px//2,c.im.height//2-px//2),mk_.resize((px,px))); c.simpan(AS(Z)+'shield.jpg')
S=Kaku(); SP=scutum(.60,1.05,.045,'lonjong',p=2.); qp=perisai_siap(S,SP,muka='muka',dalam='kayu_perisai',tepi='perak',TK=.0055)
Z.selesai(['sepatu','celana','tunik','betis','zirah','sabuk','helm','tombak','perisai'],'helm',kanan=dict(K=T,grup='tombak',nama='lembing',r=.0092,titik=(-.36,-.56,.22),poros=(-.05,.95,.30)),perisai=qp)
