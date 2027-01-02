# Sosok berzirah panglima (kemungkinan Mars) di relief Louvre Ma 975: zirah berotot, selendang dada, helm Korintus terangkat, perisai bundar
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/roman/kit.py').read(),'roman/kit.py','exec'))
Z=Zirah('ahenobarbus'); K=Z.K
Z.bahan('besi','besi_tempa','besi_gelap','besi_terang','perunggu','perunggu_terang','linen','linen_cawat','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','kayu_gagang','kayu','kayu_perisai','tali_pegangan','tepi_perisai','kulit','tepi_sepatu','tulang_gagang','rambut_kepala','gelap',wol_tunik='wol_halus #85302a',lidah='linen #ddd2b8',rumbai='linen #cdbf9d',kain_selempang='wol_halus #8e2f2a',wol_jubah='wol_halus #6b2f4a',surai='rambut #d9d2c2')
Z.cawat('cawat','linen_cawat',sabuk=None,turun=-.80)
Z.sandal(naik=.060,silang=4)
Z.tunika(hem=-1.00,lengan=.18)
otot_perunggu(Z,'zirah','perunggu_terang',y0=-.600,ptera=None,bahu=True,ptera_bahu=False,turun=.030,y_leher=-.225,k=.9)
Z.pteruges('zirah','lidah',y0=-.605,panjang=.190,n=24,lapis=2,kembang=.020,rumbai='rumbai',seli=None); Z.pteruges_bahu('zirah','lidah',s0=.020,s1=.100,n=10,sudut=120)
Z.selempang_kain('selempang','kain_selempang',y=-.470,w=.0200)
Z.jubah_mulus('jubah','wol_jubah',y1=-1.10,geser=62,lebar=66,lipat=.020,ruang=.028,nl=9,halus=4.,angkat=.014)
H=Helm(Z,AX=.1040,AF=.1330,AB=.1270,Yb=.040,Yt=.196,pang=2.1,profil=PROFIL_BULAT,rim=lambda t:-.055*ss((q_(t)-105)/45)+.006*np.cos(t)); H.kubah('perunggu_terang',gulung=.0022); H.tengkuk_pelat('perunggu_terang',lebar=.018,w=52,miring=.6,rusuk=0)
q=H.tahap('topeng',18,(0,.03,.14)); 
def moncong(a,b,o=0.):      # bagian muka helm Korintus yang terdorong ke atas dahi
    a,b,o=KET(a,b,o); t=a*W(74); f=.045+b*(.50-.16*np.abs(a)**2); g=(np.exp(-(a/.30)**2)*.040+.010*(1-a**2))*np.clip(1-b,0,1)**1.1*ss((1-np.abs(a))/.15); p=H(t,f,o+.0012); p=p+np.stack([0*g,.10*g,g],-1); return p
K.lembar(f'{q}__perunggu_terang',moncong,np.linspace(-1,1,45),np.linspace(0,1,19),0.,.0014,H.luar); e=np.linspace(-1,1,61); K.pipa(f'{q}__perunggu_terang',np.concatenate([moncong(e,0*e,.0010),moncong(0*e+1,(e+1)/2,.0010)[1:],moncong(e[::-1],0*e+1,.0006)[1:],moncong(0*e-1,(1-e)/2,.0010)[1:]]),.0021,ns=7)
for sg in(1,-1):
    a=np.linspace(0,2*np.pi,41); c_,s_=np.cos(a),np.sin(a); ua=sg*(.36+.17*c_); ub=.40+.105*s_*(1-.45*c_*1.)+.05*c_; K.pipa(f'{q}__perunggu',moncong(ua,ub,.0012),.0017,ns=6); r=np.linspace(0,.92,7); G,A=np.meshgrid(r,a,indexing='ij'); S=moncong(sg*(.36+.17*G*np.cos(A)),.40+G*.105*np.sin(A)*(1-.45*np.cos(A))+.05*G*np.cos(A),.0007); m=kisi(S); K.tambah(f'{q}__gelap',m if (m[1]*H.luar(m[0])).sum()>0 else (m[0],-m[1],m[2][:,::-1]))
q=H.puncak('perunggu',profil=((0,.014),(.003,.0135),(.010,.0085),(.022,.0078),(.027,.0105),(.030,.0006)),nm='jambul'); c=H.pusat(.026); rs=np.random.default_rng(3)
for sg in(1,-1):      # dua ikal surai yang membuka ke depan dan belakang
    for i in range(40): e=np.linspace(0,1,10); x=rs.normal(0,.0065); k=rs.uniform(.75,1.05); an=e*4.1; R_=.052*k*(1-.62*e); z=sg*(.055*k-R_*np.cos(an)*1.)*.95; y=.030+.100*k*np.sin(np.clip(e*1.5,0,np.pi/2))-.030*e*k-.020*(1-np.cos(an))*e; K.pipa('kabuto_jambul__surai',np.stack([c[0]+x*(1+1.6*e),c[1]+y-.030,c[2]+z-sg*.055*k+sg*R_*0+sg*.030*e*k],1),.0022*np.interp(e,[0,.8,1],[1,1,.25]),ns=4)
ekor_puncak(H,'surai',L=.44,n=100,r=.0030,angkat=.050,pangkal=.022,sebar=.024,jatuh=1.)
Z.rambut(janggut=False,nm='rambut',garis=((0,.046),(.60,.044),(1.0,.030),(1.25,-.010),(1.50,.004),(1.75,-.040),(2.10,-.094),(3.15,-.104)),tebal=.0070)
KP=Kaku(); g=pendek_sarung(KP,LB=.48,sarung='kulit_sarung',besi='perunggu'); Z.gantung(KP,g,sisi=1,pit=(54,62),yaw=(-8,0))
T=Kaku(); b=hasta(T,L=2.30,mata=.22,r=.0150)
S=Kaku(); SP=bundar_(.475,.100); qp=perisai_siap(S,SP,muka='perunggu_terang',dalam='kayu_perisai',tepi='perunggu_terang',datar=False,genggam=.046); F=titik_muka(SP); a=np.linspace(0,2*np.pi,161)[:-1]; [S.pipa('perisai__perunggu_terang',F(r*np.sin(a),r*np.cos(a),.0004),w,True,ns=7) for r,w in((.425,.0045),(.060,.0030))]
Z.ikut=dict(rambut='helm')
Z.selesai(['cawat','sepatu','tunik','zirah','selempang','jubah','helm','pedang','tombak','perisai'],'pedang',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0150,titik=(-.40,-.46,.215),lantai=b),perisai=qp)
