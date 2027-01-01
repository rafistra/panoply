# Hoplites bayaran Sepuluh Ribu 401 SM menurut parade di Tyriaion: helm perunggu, tunik merah, pelindung betis, perisai
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/greek/kit.py').read(),'greek/kit.py','exec'))
Z=Zirah('xenophon'); K=Z.K
AS='assets/site/armours/xenophon/'
im=kanvas(768,768,'#7c2a22'); c=.5
for k in range(8): a=k*np.pi/4; b=np.pi/8; R1=.30 if k%2==0 else .24; [poli(im,[(c,c),(c+R1*np.sin(a),c-R1*np.cos(a)),(c+.085*np.sin(a+s_*b),c-.085*np.cos(a+s_*b))],'#c9a04e' if s_>0 else '#a67c34') for s_ in(1,-1)]
bulat(im,(c,c),.030,'#c9a04e','#7a5a22',3); simpan_cat(im,AS+'shield.jpg',aus=.5)
Z.bahan('besi','besi_tempa','perunggu','perunggu_terang','linen','linen_putih','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','gading','kulit_perisai','tali_pegangan','tepi_sepatu','bulu_kuda','rambut_kepala','gagang',wol_tunik='wol_halus #8b2e26',sabuk_='pita #5a3a24',muka=dict(jenis='ubin',peta='shield.jpg'))
Z.sandal(naik=.034,silang=3)
Z.baju('tunik','wol_tunik',hem=-1.015,leher=-.135,lengan=.20,longgar=.006,lengan_prof=[(0,.006),(.20,.022)],kibar=.052,lipat=.028,nl=11,ikat=-.60,cekik=.012)
Z.sabuk('sabuk','kulit_sabuk',y=-.600,w=.0150,logam='perunggu',ujung=.14)
betis_hoplit(Z,y0=-1.055,y1=-1.515,lutut=.036)
H=Helm(Z,AX=.1000,AF=.1200,AB=.1230,Yb=.040,Yt=.172,pang=2.1,profil=[(0,1),(.16,1.02),(.40,.945),(.62,.79),(.80,.57),(.92,.34),(1,.03)],relief=lambda t,f:.0024*ss((f-.06-.10*np.clip(1-q_(t)/40,0,1))/.03)); H.kubah('perunggu_terang',gulung=0)
H.dinding_garis('perunggu_terang',[(180,.098),(150,.097),(126,.088),(112,.064),(106,.036),(99,.016),(90,.010),(78,.012),(64,.020),(50,.016),(38,.010),(22,.008),(10,.014),(5,.030),(4,.042),(4,.042),(0,.043)],lu=lambda t,d:.014*np.clip((d-.07)/.03,0,1)**2*(q_(t)>105)-.012*np.sin(np.clip(d/.09,0,1)*np.pi)*np.clip((q_(t)-105)/30,0,1)+.006*np.clip(1-q_(t)/20,0,1)*np.clip(d/.04,0,1)); H.tepi_garis('perunggu_terang',jarak=.004)
H.pipi('perunggu_terang',engsel='perunggu',panjang=.118,y0=.020,profil=((0,.024),(.12,.032),(.35,.040),(.60,.041),(.82,.032),(.95,.016),(1,.006)))
KP=Kaku(); g=sarung_xiphos(KP,LB=.46,gagang='gagang'); Z.telamon(KP,g)
S=Kaku(); dl,bl,HZ=aspis(S,R=.45,bibir=.050)
T=Kaku(); b=dory(T,L_atas=1.32,bawah=-1.10,mata=.28,r=.0125)
Z.selesai(['sepatu','tunik','sabuk','betis','helm','pedang','tombak','perisai'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0125,titik=(-.40,-.52,.225),lantai=b),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=HZ,r=.0082,hadap=65))
