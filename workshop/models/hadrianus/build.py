# Hadrianus menurut patung dari Hierapytna (Istanbul): zirah perunggu berelief Athena di atas serigala betina, jubah panglima, mahkota daun salam, bot berujung terbuka
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/roman/kit.py').read(),'roman/kit.py','exec'))
Z=Zirah('hadrianus'); K=Z.K
Z.bahan('besi','perunggu','perunggu_terang','emas_sepuh','linen','kulit_sabuk','tali_kulit','tepi_sepatu','sol','kayu_tombak','rambut_kepala','gading',kulit_bot='kulit #7d3e2c',bulu_kucing='bulu #a87c4a',wol_tunik='wol_halus #e2d9c4',kelim='pita #6e2c48',lidah='kulit #ddd2ba',rumbai='linen #e6dec9',wol_jubah='wol_halus #6a2a4c',perunggu_relief='logam_kilap #c79a58',pita_putih='pita #d9ceb2')
Z.bot_jari('bot','kulit_bot',tinggi=.255)
def rawi(K2):      # kulit anak singa terlipat di tepi atas bot, dengan wajah di depan
    T_,L=Z.tungkai(yF+.262,yF+.150,.0060); a=np.linspace(-np.pi,np.pi,73); K2.lembar('bot__bulu_kucing',lambda a,x:T_(a,x*(.042+.018*np.abs(np.sin(a*2.5))+.018*np.exp(-(a/.45)**2))+.001,.0030*np.sin(x*np.pi)),a,np.linspace(0,1,9),0.,.0040,lambda Q:(Q-T_(0*Q[...,0],0*Q[...,0]+.02)*[1,0,1]*0-np.array([.11,0,-.03]))*[1,0,1]); p=lambda x,y,o:T_(np.array([x/.055]),np.array([y]),.006+o)[0]
    K2.bola('bot__bulu_kucing',p(0,.032,.002),.0250,(1.15,1.,.55),3); K2.bola('bot__bulu_kucing',p(0,.044,.014),.0115,(1.3,.85,.8),2); K2.bola('bot__tepi_sepatu',p(0,.039,.0215),.0042,(1.5,.8,.7),2); [K2.bola('bot__bulu_kucing',p(s_*.0215,.012,.004),.0075,(1,1.1,.6),2) for s_ in(1,-1)]; [K2.pipa('bot__tepi_sepatu',np.array([p(s_*.005,.028,.0155),p(s_*.011,.026,.0145),p(s_*.016,.029,.0110)]),.0011,ns=5) for s_ in(1,-1)]
    for s_ in(1,-1): K2.pipa('bot__bulu_kucing',np.array([p(s_*.050,.020,.002),p(s_*.054,.060,.004),p(s_*.052,.090,.003)]),np.array([.011,.009,.0105]),ns=9); [K2.pipa('bot__gading',np.array([p(s_*.052+q*.006,.094,.006),p(s_*.052+q*.007,.104,.005)]),np.array([.0017,.0004]),ns=5) for q in(-1,0,1)]
Z.tiap_kaki(rawi)
Z.tunika(hem=-1.055,lengan=.17,tepi='kelim',tepi_w=.007,tepi_di=('hem',))
Z.rambut(janggut=True,nm='rambut',tebal=.0085)
otot_perunggu(Z,'zirah','perunggu_terang',y0=-.600,ptera=None,bahu=False,turun=.050,y_leher=-.225,k=.9)
Z.pteruges('zirah','lidah',y0=-.690,panjang=.235,n=28,lapis=1,kembang=.020,rumbai='rumbai'); Z.pteruges_bahu('zirah','lidah',s0=.020,s1=.115,n=11,sudut=125)
# cuping logam berlapis dua di tepi bawah zirah
T_=TabungBadan(np.minimum(Z.B,.2),Z.lo,Z.h,Z.CZ,-.86,-.58,.006,None,None,halus=(3.,4.)); yb=lambda t:-.604-.050*np.clip(np.cos(t),0,1)**3
for l,(n,pj,o) in enumerate(((13,.120,.0030),(13,.082,.0062))):
    for i in range(n):
        t0=2*np.pi*(i+.5*l)/n; R_=float(T_.r(np.array([t0]),np.array([-.70]))[0]); hw=np.pi*R_/n*.96
        def Fc(a,v,o_=0.,t0=t0,hw=hw,pj=pj,o=o): a,v,o_=KET(a,v,o_); w=np.where(v<.55,1.,np.sqrt(np.clip(1-((v-.55)/.45)**2,.0005,1))); t=t0+a*w*hw/R_; y=yb(np.array(t0))+.004-pj*v; r=T_.r(t,y)+o+o_+.010*np.clip(v,0,1)**1.5; return np.stack([r*np.sin(t),y,T_.CZ+r*np.cos(t)],-1)
        K.lembar('zirah__perunggu_terang',Fc,np.linspace(-1,1,9),np.linspace(0,1,13),0.,.0013,T_.luar); e=np.linspace(0,1,15); K.pipa('zirah__perunggu_relief',np.concatenate([Fc(0*e-1,e,.0008),Fc(0*e+1,e[::-1],.0008)[1:]]),.0021,ns=6)
        if l and abs((t0+np.pi)%(2*np.pi)-np.pi)<1.45:      # kepala timbul di tiap cuping
            q=lambda x,y,z:Fc(np.array([x/hw]),np.array([.52-y/pj]),z)[0]; K.bola('zirah__perunggu_relief',q(0,0,.003),.0115,(.9,1.2,.7),2); K.bola('zirah__perunggu_relief',q(0,-.001,.0115),.0022,(.9,2.,1),1); [K.bola('zirah__perunggu_relief',q(s_*.0042,.003,.0105),.0018,(1.2,.8,.7),1) for s_ in(1,-1)]
            for k in range(9): b=-2.2+4.4*k/8; K.bola('zirah__perunggu_relief',q(.0115*np.sin(b),.002+.0140*np.cos(b),.003),.0042,(1,1,.8),1)
            i in(6,0) and [K.bola('zirah__perunggu_relief',q(.007*np.sin(b),-.011-.004*np.cos(b),.005),.0038,(1,1.2,.8),1) for b in(-1,0,1)]
F=muka_jala(Z,'zirah__perunggu_terang'); KV=Kanvas(.34,.34); y0=-.155+.02
KV.poli([(-.062,y0-.012),(-.045,y0+.012),(-.022,y0+.004),(0,y0+.018),(.022,y0+.004),(.045,y0+.012),(.062,y0-.012),(.030,y0-.022),(0,y0-.026),(-.030,y0-.022)],110); [KV.garis([(0,y0-.020),(x,y0+.008)],[.005,.002],150) for x in(-.044,-.022,0,.022,.044)]      # akantus
yw=y0+.014; KV.bulat((0,yw+.026),.046,135,.0125); KV.bulat((-.040,yw+.028),.016,140,.014); KV.garis([(.040,yw+.030),(.056,yw+.038),(.050,yw+.046)],[.018,.013,.010],160); KV.garis([(.050,yw+.044),(.036,yw+.040)],[.010,.005],175); [KV.garis([(x,yw+.022),(x*1.05+.002,yw)],[.0095,.0055],130) for x in(-.046,-.036,.034,.044)]; KV.garis([(-.052,yw+.030),(-.064,yw+.016),(-.060,yw+.004)],.004,140); [KV.bulat((x,yw+.010),.0058,185,.008) for x in(-.010,.012)]; [KV.bulat((x,yw+.020),.0036,200) for x in(-.010,.012)]      # serigala dan dua bayi
ya=yw+.037; h=.180; KV.poli([(-.020,ya),(.020,ya),(.017,ya+.085),(.021,ya+.118),(-.021,ya+.118),(-.017,ya+.085)],175); [KV.garis([(x,ya+.004),(x*.85,ya+.082)],.0016,120) for x in np.linspace(-.015,.015,6)]; KV.garis([(0,ya+.116),(0,ya+.128)],.009,175); KV.bulat((0,ya+.137),.0100,205,.0120); KV.bulat((0,ya+.144),.0115,225,.0085); KV.garis([(0,ya+.150),(0,ya+.163),(.004,ya+.158)],[.005,.008,.004],200); KV.garis([(-.020,ya+.112),(-.036,ya+.122),(-.034,ya+.146)],[.009,.007,.006],185); KV.garis([(-.034,ya+.110),(-.034,ya+.170)],.0030,205); KV.bulat((.034,ya+.092),.0215,195); KV.bulat((.034,ya+.092),.0165,165); KV.bulat((.034,ya+.092),.0060,210)      # Palladion
for sg in(1,-1):
    sulur(KV,(sg*.030,y0-.004),.120,arah=sg,naik=.022,n=3,v=110); g=KV.orang((sg*.103,y0+.020),.165,balik=-sg,rok=.04,lebar=.13,v=150,kanan=((.20,.80),(.42,.98)),kiri=((-.14,.62),(-.10,.48)),sayap=[(-.34,1.06),(-.26,.92)]); KV.garis([(sg*.055,y0+.016),(sg*.066,y0+.040),(sg*.056,y0+.060)],.0035,125)
a=np.linspace(0,5.,30); KV.garis(np.stack([-.062+.010*(1-a/8)*np.cos(a),y0+.070+.010*(1-a/8)*np.sin(a)],1),.0046,190); KV.bulat((.061,y0+.066),.0085,185,.0135); KV.bulat((.061,y0+.080),.0080,210); [KV.bulat((.061+x,y0+.081),.0022,90) for x in(-.003,.003)]
relief_warna(K,'zirah',F,KV,'perunggu_relief',tinggi=.0075,n=(165,170),geser=(0,-.455))
Z._lidah_bahu('zirah','perunggu_terang',x=.088,lebar=.030,y0=-.300,a0=18,a1=150,teb=.0020,kaku=.6,gulung='perunggu_relief',bentuk=lambda e:1-.25*np.sin(e*np.pi))
mantel(Z,y1=-1.34,geser=-62,lebar=62,bros='emas_sepuh',jenis='bundar',lipat=.020,ruang=.024)
Pm=karangan_daun(Z,'emas_sepuh',batang='emas_sepuh',y=.050,pj=.058,lb=.021,n=15,pita='pita_putih')
p=Pm(0.,.012); R=np.stack([[1.,0,0],u_(np.array([0,.25,1.])),np.cross([1.,0,0],u_(np.array([0,.25,1.])))],1); Z.HT['kabuto_hias']=(10,[0,.02,.18],0,1); bubut(K,'kabuto_hias__emas_sepuh',[-.004,-.0038,.0005,.0024,.0012,.0010],[.0003,.030,.0335,.0315,.0270,.0003],40,R=R,T=p+[0,.006,.012])
T=Kaku(); b=hasta(T,L=2.30,mata=.25,tumit='perunggu')
Z.ikut=dict(rambut='helm')
Z.selesai(['bot','tunik','zirah','jubah','helm','tombak'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0125,titik=(-.40,-.52,.215),lantai=b))
