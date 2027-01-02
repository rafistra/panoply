# Zirah beralur Jerman selatan (Nuremberg sekitar 1520): alur sejajar di helm, dada, bahu, lengan, paha, sepatu lebar; betis polos
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/europe/plate.py').read(),'europe/plate.py','exec'))
Z=Zirah('maximilian'); K=Z.K
Z.bahan('baja','besi_gelap','besi_tempa','kuningan','rantai','linen','kulit_sabuk','tali_kulit','kulit_sarung','sol','gagang','lubang','sarung_kulit',hose='wol_halus #7c2a26',wams='wol_halus #4b3a30',kulit_sepatu='kulit #3c2a20',alur=tekstur_alur(Z,n=4,tinggi=.85,kasar=.34,gelap=.20),pilin=tekstur_tali(Z))
AL='alur'; PL='pilin'
Z.celana('celana','hose',bawah=-1.545,prof=((-.72,.003),(-.95,.003),(-1.10,.0025),(-1.20,.0015),(-1.55,.0010)),lipat=.0012,n=8500)
Z.baju('wams','wams',hem=-.690,lengan=ALL-.020,lengan_prof=[(0,.003),(.20,.002),(ALL,.000)],tebal=.0054,longgar=.003,kibar=.008,lipat=.002,leher=-.120,ikat=-.580,n=8500)
Z.sepatu('kaki','kulit_sepatu',tinggi=.040,lancip=.0)
sepatu_besi(Z,'kaki','baja',ujung='beruang',lebar=.066,n=8,uv=(5,.8),bahan_ujung=AL,uv_ujung=(3.5,.6),rim=PL,rr=.0034)
kaki(Z,AL,uv_paha=(3.5,4),uv_lutut=(3.5,2),uv_betis=(1,1),bahan_betis='baja',bahan_sayap=AL,uv_sayap=(8,1),rim='baja',rim_sayap=PL,rr=.0026,lame_atas=0,sayap=.050,miring=.020)
Z.baju('rantai','rantai',hem=-.736,hem_prof=lambda a:.042*halus1(-np.cos(a),-.2,.3),lengan=.235,lengan_prof=[(0,.002),(.20,.001),(.235,.000)],n=11500,tebal=.0054,longgar=.002,kibar=.028,lipat=.003,leher=-.150,ikat=-.590)
with ukuran_uv(Z,7,1): Z.gorget('dada',AL,y0=-.150,y1=-.262,sisi=178,ruang=.005,tepi=None,kerah=.006)
Z.tambah_medan(('dada__',))
with ukuran_uv(Z,5.5,3): Z.zirah_dada('dada',AL,y0=-.580,y_leher=-.228,y_ketiak=-.385,ruang=.008,teb=.0020,relief=lambda t,y:.050*np.clip(np.cos(t),0,1)**1.1*np.exp(-((y+.420)/.105)**2)+.012*np.clip(-np.cos(t),0,1)*np.exp(-((y+.33)/.10)**2),kembang=.006,tepi=.0055,jns_tepi=PL,nu=61,nv=31)
Z.tambah_medan(('dada__',))
F=tabung_rok(Z,-.575,-.865,ruang=.006,kembang=.10)
for a,b in((-88,88),(92,268)): bilah_rok(Z,'rok',AL,F,-.578,-.705,4,a,b,uv=(1,2),uv_t=1/34,rim='baja',rr=.0014,paku_='besi_tempa',sisi=(1,),nu=61)
ta=lambda y:3+30*np.clip((-.700-y)/.15,0,1)**.8
bilah_rok(Z,'rok',AL,F,-.700,-.860,4,ta,lambda y:0*y+84,lebih=.0035,uv=(1,2),uv_t=1/34,rim='baja',rr=.0014,rim_tepi=PL,rr_tepi=.0034,paku_='besi_tempa')
Z.tambah_medan(('rok__',))
gelang(Z,'lengan',AL,.070,.205,3,uv=(3,2),rim='baja',paku_='besi_tempa')
gelang(Z,'lengan',AL,.305,.485,1,uv=(3,3),rim=PL,rr=.0018,cembung=.003)
siku(Z,'lengan',AL,rim=PL,rr=.0026,uv=(6,3),paku_='besi_tempa',sayap=52)
Z.tambah_medan(('lengan__',),badan=False)
kubah_bahu(Z,'bahu',AL,sisi=(1,),uv=(5,3),rim=PL,rr=.0032,lame=2,rim_lame='baja',paku_='besi_tempa',sayap_d=-84,tegak=dict(q=.14,tinggi=.066,bahan='baja'))
kubah_bahu(Z,'bahu',AL,sisi=(-1,),uv=(5,3),rim=PL,rr=.0032,lame=2,rim_lame='baja',paku_='besi_tempa',sayap_d=-62,gd=54.,tegak=dict(q=.14,tinggi=.040,bahan='baja'))
sarung_pelat(Z,'sarungtangan',AL,gaya='mitten',uv=(2.5,2),uv_manset=(4,2),rim=PL,rr=.0026,uv_jari=(.6,.5),bahan_jari=AL)
rg=[(-.176,.106,-.166,-.114,.096,.10,0),(-.158,.092,-.148,-.101,.086,.12,0),(-.130,.106,-.118,-.100,.086,.20,0),(-.088,.122,-.072,-.106,.093,.22,0),(-.045,.130,-.030,-.114,.100,.20,0),(.000,.131,.008,-.120,.104,.15,0),(.036,.127,.045,-.121,.105,.10,0)]
H=HelmPelat(Z,rg+ring_tempurung(.036,.127,.045,-.121,.105,.156,.002,m0=.1)); H.lapisan(.06)
fb=H.fy(.048); fn_=H.fy(-.158); pu=180

uvs=lambda p:np.stack([.5+np.degrees(np.arcsin(np.clip(p[...,0]/.108,-1,1)))/24,(np.arctan2(-p[...,2],np.maximum(p[...,1],0)+.02)*.13-np.minimum(p[...,1],0))/.10],-1)
H.tempurung(AL,fb,fn_+.02,uv=uvs)
H.lempeng('leher','baja',180,0.,fn_+.045,o=.0012,urut=10,nu=73,nv=7,tutup=True,rim=PL,rr=.0042,sisi='a',uv=(1,1),geser=(0,.02,-.16))
p,nn=H.garis_sirip(H.fy(.060),H.fy(.0,True),71,.0035); pipa_uv(K,H.tahap('tempurung',10,(0,.02,-.16))+'__'+PL,p,.0052,False,9,.012)
Gd=H.lempeng('dagu','baja',101,fn_+.02,lambda u:H.fy(-.060)+(H.fy(.0)-H.fy(-.060))*halus1(np.abs(u),.70,.95),o=.0022,urut=20,nu=61,nv=17,rim='baja',rr=.0017,geser=(0,-.05,.13))
fp=H.fy(.012); l0=H.fy(-.088); l1=H.fy(.066); vl=lambda u:l0+(fp-.055-l0)*np.abs(u)**2.6; vh=lambda u:l1+(fp+.055-l1)*np.abs(u)**2.6; TV=97
def lipat(t,f,p): u=t/W(TV); v=np.clip((f-vl(u))/(vh(u)-vl(u)),0,1); s=(v*4.)%1; return (.0015+.0125*np.where(s<.62,s/.62,(1-s)/.38)*np.clip(1-np.abs(u)**3.,0,1)*(v<.999))*1.
Gv=H.lempeng('visor','baja',TV,vl,vh,o=.0038,urut=30,nu=65,nv=49,rim='baja',rr=.0018,relief=lipat,geser=(0,.06,.18))
for v,a,b in((.735,8,58),(.485,8,54)): H.celah('visor',Gv,a,b,lambda t,v=v:vl(t/W(TV))+(vh(t/W(TV))-vl(t/W(TV)))*v,w=.0026 if v>.7 else .0016)
for v,n in((.235,7),): H.titik('visor',Gv,np.linspace(10,46,n),[(vl(a/TV)+(vh(a/TV)-vl(a/TV))*v) for a in np.linspace(10,46,n)],r=.0019)
H.titik('dagu',Gd,[64,70,76,67,73],[H.fy(-.095)]*3+[H.fy(-.108)]*2,r=.0021)
H.titik('visor',Gv,[90],[fp],r=.0125,h=.0060,bahan='besi_tempa',e=.0004); H.titik('visor',Gv,[90],[fp],r=.0050,h=.0100,bahan='kuningan',e=.0004)
LB=.92; lb=[(0,.0210),(.4,.0180),(.8,.0130),(.95,.0080),(1,.0004)]; KP=Kaku(); g=sarung_pedang(KP,LB,lb,logam='besi_gelap',gelang=(.05,.18),nm='pedang'); Z.sabuk('pedang','kulit_sabuk',y=-.618,w=.0100,tebal=.0056,logam='kuningan',ujung=.10); Z.gantung(KP,g,sisi=1,zz=(-.02,.01,.04))
T=Kaku(); pedang_tangan(T,'pedang',LB,lb,logam='baja',hias='besi_tempa',palang=.100,GP=.075,bong='cakram',br=.024)
for n_,m_ in list(Z.J.items())+list(K.hasil().items()):
    if not all(np.isfinite(np.asarray(x,float)).all() for x in m_[:2]): print("NaN",n_,[i for i,x in enumerate(m_[:4]) if not np.isfinite(np.asarray(x,float)).all()])

Z.selesai(['celana','wams','kaki','betis','paha','rantai','dada','rok','lengan','bahu','sarungtangan','helm','pedang'],'helm',kanan=dict(K=T,grup='pedang',nama='pedang',r=.0135,titik=(-.36,-.60,.25),poros=(-.20,1.,.42),mata=(0,-.4,1.)))
