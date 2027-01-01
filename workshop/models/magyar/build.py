# Penunggang kuda Magyar sekitar 920 menurut makam Karos: kaftan, sabuk berhias, kantong lempeng perak, sabel, wadah busur, helm Pecs
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/eastern/kit.py').read(),'eastern/kit.py','exec'))
Z=Zirah('magyar'); K=Z.K
Z.bahan('rantai','besi','besi_tempa','perak','kulit_sabuk','tali_kulit','kulit_sarung','sol','kulit','tepi_sepatu','tanduk','tali_busur','urat','bulu_panah','kayu_panah','gagang','rambut_kepala','perunggu','linen',emas_sepuh='perunggu #d0a24a',wol_kaftan='wol #7a2322',sutra_tepi='sutra #c9a04a',kulit_bot='kulit #5d3823',linen_celana='linen #b6a37c',tembaga_pita='perunggu #b9793f')
Z.celana('celana','linen_celana',bawah=-1.38,prof=((-.72,.014),(-.95,.032),(-1.10,.032),(-1.22,.016),(-1.38,.003)),gombrong=.006)
Z.sepatu('bot','kulit_bot',tinggi=.255,tepi='tepi_sepatu',longgar=.003)
Z.baju('kemeja','linen',hem=-.86,lengan=ALL-.010,longgar=.002,lengan_prof=[(0,.003),(ALL,.0012)],kibar=.02,ikat=-.590)
Z.baju('kaftan','wol_kaftan',hem=-1.10,lengan=ALL-.030,longgar=.004,lengan_prof=[(0,.005),(.25,.007),(.42,.005),(ALL,.003)],kibar=.038,leher=-.120,lipat=.025,buka='tengah',tepi='sutra_tepi',tepi_w=.017,tepi_di=('hem','lengan','buka','leher'),belah=[('belakang',-.84)],ikat=-.592)
Z.sabuk('sabuk','kulit_sabuk',y=-.592,w=.0105,logam='emas_sepuh',keping=22,ujung=0); Z._juntai('sabuk__kulit_sabuk',.42,-.600,-.90,.0050,.0090); Z._juntai('sabuk__emas_sepuh',.42,-.875,-.905,.0046,.0100,.0042)
for y in np.linspace(-.64,-.85,7): t=.42; p=np.array([0,y,Z.CZ]); d=np.array([np.sin(t),0,np.cos(t)]); r=radius(np.minimum(Z.B,.2),Z.lo,Z.h,p[None],d[None],.4)[0]; paku(K,'sabuk__emas_sepuh',p+d*(r+.0070),[d],.0060,.0022)
KT=Kaku(); tp=[(.058,.0),(.060,.030),(.052,.066),(.030,.096),(0,.108),(-.030,.096),(-.052,.066),(-.060,.030),(-.058,0)]; kotak_pipih(KT,'kantong',[(a*1.04,b*1.04) for a,b in tp],.016,bahan='kulit',pinggir='tepi_sepatu')
def lempeng_(zs,sk,bh,o): 
    yy=np.array([0,.030,.066,.096,.107]); ww=np.array([.058,.060,.052,.030,.004]); F=lambda u,v:(lambda y:(lambda x:np.stack([x,y,zs*(.0160*np.sqrt(np.clip(1-np.abs(x/.0624)**3.2,0,1))*np.clip(np.minimum(y,.112-y)/.02+.35,0,1)+o)],-1))(np.asarray(u)*sk*np.interp(y,yy,ww)))(.002+.104*np.asarray(v)); KT.lembar(f'kantong__{bh}',lambda u,v:F(*np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float))),np.linspace(-1,1,17),np.linspace(0,1,21),.0004,.0012,lambda Q:0*Q+[0,0,zs])
lempeng_(-1,.94,'emas_sepuh',.0006)
for i in range(3):      # palmet: lengkung berdaun di atas latar emas
    for sg in(1,-1):
        e=np.linspace(0,1,15); x=sg*(.004+.036*np.sin(np.pi*e)*(1-.18*i)); y=.100-.030*i-.040*e+.0; y=np.clip(y,.006,.1); KT.pipa('kantong__perak',np.stack([x,y,-(.0162*np.sqrt(np.clip(1-np.abs(x/.062)**3.2,0,1))*np.clip(np.minimum(y,.112-y)/.02+.35,0,1)+.0026)],1),.0017,ns=6)
Z.gantung(KT,[(-.030,.002,0),(.030,.002,0)],sisi=-1,pit=(90,),yaw=(0,),zz=(.055,.065,.075),x0=.09,tali_w=.0050,lengan_=False)
Z.rambut(janggut=True)
H=Helm(Z,AX=.0985,AF=.1170,AB=.1190,Yb=.022,Yt=.200,profil=[(0,1),(.15,.975),(.35,.87),(.55,.68),(.75,.42),(.90,.18),(1,.050)])
H.kubah('besi'); H.pita_tegak('tembaga_pita',4,.0060,.0040,.045,.965,teb=.0010,fase=np.pi/4,paku_='perunggu',jarak=.0125,nm='sambungan'); H.pita_datar('besi',0,.060,paku_='besi_tempa',jarak=.030)
H.puncak('besi',((0,.016),(.002,.0165),(.005,.0090),(.030,.0068),(.050,.0062),(.0555,.0068),(.056,.0005))); H.tirai('rantai',rb=.140,mk=.05,buka=44,cincin='besi_tempa')
LB=.715; lb=[(0,.0175),(.4,.0165),(.70,.0150),(.76,.0160),(.95,.0095),(1,.0005)]
KP=Kaku(); g=sarung_pedang(KP,LB,lb,RC=2.0,logam='emas_sepuh',gelang=(.10,.33),nm='sabel',gelang_h=.016,ujung=.075); palang_pedang(KP,'sabel__perunggu',.012,L=.040,h=.0052,t=.0070,turun=.012); gagang_pedang(KP,'sabel__gagang',w=.0122,t=.0090,lilit=0); [balok(KP,'sabel__emas_sepuh',np.array([y-.006,y-.0055,y+.0055,y+.006]),np.array([.0120,.0138,.0138,.0120]),np.array([.0090,.0104,.0104,.0090]),2.3,nn=14) for y in(-.020,.0)]; bonggol(KP,'sabel__emas_sepuh',-.044,'kacang',r=.0135,t=.0075)
Z.gantung(KP,g,sisi=1,logam='emas_sepuh')
KW=Kaku(); g=tabung_panah(KW,L=.60,w0=.046,w1=.072,hias='emas_sepuh'); Z.gantung(KW,g,sisi=-1,pit=(44,50,56),yaw=(-6,0,6),zz=(-.07,-.05,-.03))
BS=Kaku(); busur(BS,T=.60)
Z.ikut=dict(janggut='kaftan',kantong='sabuk')
Z.selesai(['celana','bot','kemeja','kaftan','sabuk','helm','sabel','panah','busur'],'helm',kiri=dict(K=BS,grup='busur',nama='busur',r=.0128,titik=(.40,-.60,.24),poros=(.05,1,.16),mata=(1,0,-.25)))
