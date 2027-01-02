# Pangeran Rus sekitar 1216 dengan helm Lykovo: rantai, baju berlapis, jubah, pedang, perisai
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/eastern/kit.py').read(),'eastern/kit.py','exec'))
Z=Zirah('pangeranrus'); K=Z.K
Z.bahan('rantai','besi','besi_gelap','besi_tempa','perak','linen','kulit_sabuk','tali_kulit','sol','papan','tepi_perisai','tali_pegangan','gagang','tepi_sepatu','kulit','rambut_kepala',kulit_bot='kulit #6f3523',wol_celana='wol #34323a',berlapis='kapitan #cdbb94',wol_jubah='wol #6e1f22',pita_emas='pita #cfa44e',emas_sepuh='emas #cf9e42',kulit_sarung='kulit #6c2520',muka='kulit #7c2620')
Z.celana('celana','wol_celana',bawah=-1.40,prof=((-.72,.006),(-.95,.008),(-1.10,.007),(-1.20,.003),(-1.40,.0015)))
Z.sepatu('bot','kulit_bot',tinggi=.300,tepi='tepi_sepatu',longgar=.002)
Z.baju('berlapis','berlapis',hem=-1.06,lengan=ALL-.014,tebal=.0085,longgar=.003,lengan_prof=[(0,.003),(.25,.004),(.42,.003),(ALL,.0015)],kibar=.036,lipat=.010,leher=-.110,ikat=-.590,belah=[('depan',-.80),('belakang',-.80)])
Z.baju('rantai','rantai',hem=-.985,lengan=.315,tebal=.0052,longgar=.003,lengan_prof=[(0,.005),(.22,.007),(.315,.012)],kibar=.034,lipat=.012,leher=-.122,ikat=-.590,belah=[('depan',-.78),('belakang',-.78)],n=27000)
Z.sabuk('sabuk','kulit_sabuk',y=-.592,w=.0150,logam='perak',keping=8,ujung=.18)
Z.jubah('jubah','wol_jubah',y1=-1.36,geser=-60,bros='emas_sepuh',tepi='pita_emas',tepi_w=.026,lipat=.016)
Z.rambut(janggut=True)
H=Helm(Z,AX=.1000,AF=.1190,AB=.1210,Yb=.022,Yt=.200,profil=[(0,1),(.15,.985),(.34,.91),(.54,.76),(.73,.55),(.88,.32),(1,.055)]); E='emas_sepuh'
H.kubah('perak',gulung=.0016); H.pita_datar('perak',0,.150,teb=.0012,nm='tepi',tepi='perak'); t_=np.linspace(0,2*np.pi,41)
hati=lambda t:np.stack([.016*np.sin(t)**3,.0125*(.8125*np.cos(t)-.3125*np.cos(2*t)-.125*np.cos(3*t)-.0625*np.cos(4*t))],1)
for i in range(18):
    q=hati(t_[:-1]); a=W(-170+20*i+10); R_=float(H.Re(a)*H.r_(.07)); K.pipa('kabuto_tepi__'+E,H(a+q[:,0]/R_*.85,.075+q[:,1]/H.LP*.85,.0032),.0010,True,ns=5); K.pipa('kabuto_tepi__'+E,H(a+np.array([-.004,.0,.004])/R_,np.array([.055,.085,.060]),.0032),.0012,ns=5)
ark=lambda w,h,n=17:np.r_[[(-w,0),(w,0)],np.stack([w*np.cos(np.linspace(0,np.pi,n)),h*.52+h*.48*np.sin(np.linspace(0,np.pi,n))],1)]
H.tempel(E,ark(.050,.098),t0=0.,f0=.145,nm='dahi',urut=16,tepi=E,teb=.0014)
mal=[(0,.0),(.010,.002),(.012,.030),(.017,.040),(.030,.020),(.034,.044),(.022,.062),(.010,.062),(.006,.066),(-.006,.066),(-.010,.062),(-.022,.062),(-.034,.044),(-.030,.020),(-.017,.040),(-.012,.030),(-.010,.002)]
H.tempel('perak',mal,t0=0.,f0=.165,nm='malaikat',urut=14,o=.0032,teb=.0016,skala=1.04)
q=H.tahap('malaikat',14,[0,.02,.14]); R_=float(H.Re(0.)*H.r_(.55)); c=np.stack([np.cos(t_[:-1]),np.sin(t_[:-1])],1); K.pipa(q+'__'+E,H(.0115*c[:,0]/R_,.165+.0755/H.LP+.0115*c[:,1]/H.LP,.0052),.0012,True,ns=5); K.bola(q+'__perak',H(0.,.165+.0755/H.LP,.0050),.0078,(1,1.1,.6),2)
for i,a in enumerate((0,90,180,270)):
    H.tempel(E,ark(.027,.050,13),t0=W(a),f0=.66,nm='kelopak',urut=15,tepi=E,teb=.0012,o=.0016); H.tempel('perak',[(-.014,.002),(.014,.002),(.012,.018),(.005,.022),(-.005,.022),(-.012,.018)],t0=W(a),f0=.68,nm='santo',urut=13,o=.0030,teb=.0012); q=H.tahap('santo',13,[0,.02,.14]); K.bola(q+'__perak',H(W(a),.68+.0285/H.LP,.0036),.0058,(1,1.1,1),2); R_=float(H.Re(W(a))*H.r_(.88)); K.pipa(q+'__'+E,H(W(a)+.0088*c[:,0]/R_,.68+.0285/H.LP+.0088*c[:,1]/H.LP,.0034),.0010,True,ns=5)
H.puncak(E,((0,.012),(.004,.014),(.007,.0095),(.020,.0075),(.046,.0030),(.056,.0006)),nm='puncak'); [K.pipa('kabuto_puncak__'+E,H(W(a),np.linspace(.90,.995,6),.0026),.0020,ns=6) for a in(45,135,225,315)]
H.hidung('besi_gelap',w=.0068,panjang=.066,f0=.16,ujung=1.25,alis='besi_gelap',paku_='besi_tempa'); H.tirai('rantai',rb=.145,mk=.05,buka=52,cincin='besi_tempa')
LB=.78; lb=[(0,.0270),(.3,.0255),(.7,.0210),(.90,.0155),(.97,.0085),(1,.0004)]
KP=Kaku(); g=sarung_pedang(KP,LB,lb,logam='perak',gelang=(.05,.18),nm='sarung'); Z.gantung(KP,g,sisi=1,logam='perak')
T=Kaku(); pedang_tangan(T,'pedang',LB,lb,logam='baja',hias='perak',palang=.082,bong='cakram',br=.024)
S=Kaku(); dl,bl,_s=perisai_lengkap(S,'tetes',.55,.82,cekung=.060,atas=.06,tegak=.02,paku_='besi_tempa')
Z.bahan('baja'); Z.ikut=dict(janggut='rantai')
Z.selesai(['celana','bot','berlapis','rantai','sabuk','jubah','helm','sarung','pedang','perisai'],'helm',kanan=dict(K=T,grup='pedang',nama='pedang',r=.0135,titik=(-.36,-.60,.25),poros=(-.20,1.,.42),mata=(0,-.4,1.)),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=[0,0,-.050],r=.0098))
