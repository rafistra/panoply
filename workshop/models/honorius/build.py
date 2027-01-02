# Honorius menurut diptikon gading Probus tahun 406: zirah bergorgon, diadem mutiara, labarum, bola dunia dengan Viktoria
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/roman/kit.py').read(),'roman/kit.py','exec'))
Z=Zirah('honorius'); K=Z.K
Z.bahan('besi','besi_tempa','besi_gelap','besi_terang','perunggu','perunggu_terang','linen','linen_cawat','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','kayu_gagang','kayu','kayu_perisai','tali_pegangan','tepi_perisai','kulit','tepi_sepatu','kuningan','tulang_gagang','gelap','emas_sepuh','rambut_kepala','emas_benang',mutiara='email #ece6d8',batu_hijau='email #1f6b4a',batu_merah='email #8e1f24',wol_tunik='linen #e6dfcd',lidah='kulit #e2d9c4',wol_jubah='wol_halus #5b2456',kain_sabuk='wol_halus #7a2340',kulit_kaisar='kulit #7a2536',emas_zirah='perunggu_terang #c99b45',kain_vexillum=dict(jenis='ubin',peta='labarum.jpg',kasar=.9))
Z.tunika(hem=-1.120,lengan=.10)
Z.bot_jari('bot','kulit_kaisar',tinggi=.215)
def manset(K2):
    T_,L=Z.tungkai(yF+.235,yF+.150,.0050); a=np.linspace(0,2*np.pi,49)[:-1]; [K2.pipa('bot__wol_tunik',T_(a,0*a+x,.003),.0075*(1+.15*np.sin(a*9+x*80)),True,ns=8) for x in(.012,.026)]; p=lambda x,y,o:T_(np.array([x/.050]),np.array([y]),.004+o)[0]
    K2.bola('bot__emas_sepuh',p(0,.052,.003),.0165,(1.05,1.05,.6),3); K2.bola('bot__emas_sepuh',p(0,.058,.013),.0075,(1.3,.85,.8),2); [K2.bola('bot__emas_sepuh',p(.0165*np.cos(q),.052-.0165*np.sin(q),.0),.0058,(1,1,.7),1) for q in np.linspace(0,2*np.pi,10)[:-1]]; [K2.pipa('bot__emas_sepuh',np.array([p(s_*.020,.045,.002),p(s_*.027,.072,.003)]),np.array([.0055,.0040]),ns=7) for s_ in(1,-1)]
Z.tiap_kaki(manset)
Z.pteruges('zirah','lidah',y0=-.680,panjang=.370,n=32,lapis=1,kembang=.012,rumbai='emas_benang'); otot_perunggu(Z,'zirah','emas_zirah',y0=-.640,ptera=None,bahu=False,turun=.020,y_leher=-.215,k=.45)
Z.pteruges_bahu('zirah','lidah',s0=.025,s1=.135,n=13,sudut=150,tepi='emas_benang'); Z.pteruges_bahu('zirah','emas_zirah',s0=.015,s1=.062,n=10,sudut=150)
Z.pteruges('zirah','emas_zirah',y0=-.650,panjang=.090,n=24,lapis=2,bulat=.02,kembang=.006)
Z._lidah_bahu('zirah','emas_zirah',x=.090,lebar=.026,y0=-.280,a0=18,a1=150,teb=.0020,kaku=.6,gulung='emas_sepuh')
F=muka_jala(Z,'zirah__emas_zirah'); w_=wajah_bulat(0,-.300,.030,.012); timbul(K,'zirah__emas_sepuh',F,w_,1.,(-.035,.035),(-.335,-.265),61,61,.0002,topeng_=lambda x,y:np.hypot(x,y+.300)>.0340); [K.pipa('zirah__emas_sepuh',np.array([F(sg*.018,-.276,.003),F(sg*(.034+.006*i),-.262+.010*i*0-.008*i,.004),F(sg*(.052-.004*i),-.262-.010*i,.0015)]),np.array([.0036,.0048,.0008]),ns=6) for sg in(1,-1) for i in range(3)]
Z.selempang_kain('sabuk','kain_sabuk',y=-.560,w=.0200)
Z.jubah_mulus('jubah','wol_jubah',y1=-1.36,geser=62,lebar=60,lipat=.020,ruang=.028,nl=9,halus=4.,angkat=.014)
Z.rambut(janggut=False,nm='rambut',tebal=.0085)
Fm=Z.ikat_kepala('emas_sepuh',y=.060,w=.0120,teb=.0024,condong=.008,nm='kubah',urut=40); a=np.linspace(0,2*np.pi,65)[:-1]; [K.bola('kabuto_kubah__mutiara',Fm(x,v,.0040),.0050,(1,1,1),1) for x in a for v in(-.52,.52)]
p=Fm(0.,0.,.0034); permata(K,'kabuto_hias__emas_sepuh','kabuto_hias__batu_hijau',p,[0,0,1.],r=(.0130,.0160),kotak_=False,h=.007); Z.HT.setdefault('kabuto_hias',(20,[0,.06,.14],0,1))
for sg in(1,-1):
    for k in(0,1):      # untaian mutiara di kedua sisi sampai rahang
        q=Fm(sg*W(76+k*16),-1.,.0055)
        for i in range(10+k*-2): K.bola('kabuto_hias__mutiara',q+np.array([sg*.0016*i,-.0088*(i+.5),0]),.0040 if i<9-k*2 else .0068,(1,1.1,1),1)
KP=Kaku(); LB=.66; g=sarung_pedang(KP,LB,[(0,.0250),(.5,.0245),(.93,.0230),(1,.0180)],kulit='kulit_sarung',logam='emas_sepuh',gelang=(.08,.22),ujung=.070,nm='pedang',pang=3.); palang_pedang(KP,'pedang__emas_sepuh',.012,L=.046,h=.0080,t=.0120); KP.pipa('pedang__tulang_gagang',np.array([[0,y,0] for y in np.linspace(.004,-.082,17)]),.0120+.0014*np.cos(np.arange(17)*np.pi),ns=14); bonggol(KP,'pedang__emas_sepuh',-.080,'bola',r=.0200); Z.telamon(KP,g,bahan='emas_sepuh',w=.0170)
from PIL import ImageDraw,ImageFont
im=Image.new('RGB',(512,512),'#57204c'); d=ImageDraw.Draw(im); ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',82); [d.text((256,y),t,fill='#e3bf62',font=ft,anchor='mm') for y,t in((120,'IN NOMINE'[:9]),(262,'XPI VINCAS'),(404,'SEMPER'))] if False else [d.text((256,y),t,fill='#e3bf62',font=ImageFont.truetype(ft.path,s_),anchor='mm') for y,t,s_ in((115,'IN NOMINE',76),(262,'XPI VINCAS',70),(404,'SEMPER',86))]; d.line([(42,215),(170,215)],fill='#e3bf62',width=8); d.rectangle([10,10,501,501],outline='#e3bf62',width=8); im.save(AS(Z)+'labarum.jpg',quality=90)
T=Kaku(); b=tiang(T,'panji',bawah=-1.10,atas=.66,r=.0120,palang=0); vexillum(T,'panji',ya=.60,W_=.24,H_=.23,rumbai='emas_benang',pj=.030,n=5,z=.018); bubut(T,'panji__emas_sepuh',.66+np.array([-.01,0,.008,.016]),[.012,.018,.012,.0006],16); _cakram_tiang(T,'panji__emas_sepuh',.718,.046); [T.pipa('panji__emas_sepuh',np.array([[x0,.718+y0,z*.012],[x1,.718+y1,z*.012]]),.0032,ns=6) for z in(1,-1) for x0,y0,x1,y1 in((-.020,-.024,.020,.024),(.020,-.024,-.020,.024),(0,-.032,0,.034))]
G=Kaku(); bubut(G,'tongkat__emas_sepuh',np.array([-.070,-.068,-.060,.055,.066,.074]),np.array([.0006,.016,.012,.012,.030,.036]),20); G.bola('tongkat__emas_sepuh',[0,.160,0],.095,(1,1,1),4); a=np.linspace(0,2*np.pi,49)[:-1]; G.pipa('tongkat__emas_sepuh',np.stack([.0955*np.cos(a),.160+0*a,.0955*np.sin(a)],1),.0026,True,ns=6); viktoria(G,'tongkat__emas_sepuh',.250,sk=.98,muka_=(-1.,0,.15))
Z.ikut=dict(rambut='helm')
Z.selesai(['tunik','bot','zirah','sabuk','jubah','helm','pedang','tongkat','panji'],'helm',kanan=dict(K=T,grup='panji',nama='panji',r=.0120,titik=(-.40,-.44,.215),lantai=b,mata=(1.,0,0)),kiri=dict(K=G,grup='tongkat',nama='tongkat',r=.0120,titik=(.34,-.56,.26),poros=(.04,1,.04)))
