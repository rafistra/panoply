# Bangsawan Getia sekitar 350 SM menurut makam Agighiol: helm dan pelindung kaki perak berlapis emas
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/eastern/kit.py').read(),'eastern/kit.py','exec'))
Z=Zirah('getia'); K=Z.K
Z.bahan('perak','emas','besi','besi_gelap','besi_tempa','perunggu','linen','kulit_sabuk','tali_kulit','kulit_sarung','tepi_sepatu','sol','kayu_tombak','tanduk','tali_busur','bulu_panah','kayu_panah','kulit','rambut_kepala',kulit_bot='kulit #59371f',wol_tunik='wol #35506a',pita_tenun='pita #c9a45c',wol_celana='wol #7a6244',kulit_alas='kulit #4f3020',emas_sepuh='emas #c99a3e')
Z.celana('celana','wol_celana',bawah=-1.545,prof=((-.72,.006),(-.95,.008),(-1.10,.007),(-1.20,.003),(-1.50,.0015),(-1.55,.0012)))
Z.sepatu('sepatu','kulit_bot',tinggi=.040,tepi='tepi_sepatu')
gs=lambda d,w:np.exp(-(d/w)**2)
def muka_lutut(a,x):      # wajah timbul di lutut; a -1..1 melintang, x dari tepi atas
    u=a*.115; y=-(x-.075); m=.016*gs(u,.050)*gs(y,.062)+.011*gs(u,.0075)*np.clip(gs(y-.004,.022)*1.2,0,1)+.005*gs(u,.013)*gs(y+.010,.008); m+=-.0055*gs(np.abs(u)-.021,.0115)*gs(y-.016,.010)+.0055*gs(np.abs(u)-.021,.0075)*gs(y-.016,.0055)+.0050*gs(y-.032-.004*np.cos(u*60),.0045)*(np.abs(u)<.042); m+=.0040*gs(u,.016)*gs(y+.026,.0032)+.0038*gs(u,.013)*gs(y+.034,.0035)+.005*gs(u,.016)*gs(y+.050,.010); return m+.003*gs(y-.055,.016)*(.5+.5*np.cos(u*420))
def emas_(K2,F,T):
    q=lambda u,y:F(np.asarray(u)/.115,1-2*(.075-np.asarray(y)+0*np.asarray(u))/.47); e=np.linspace(0,1,40)
    for y0,a in((-.070,.9),(-.084,.9)): x=(-1+2*e)*.085; p=q(x,y0-.010*np.cos(x*16)); K2.pipa('betis__emas_sepuh',p+u_(T.luar(p))*.0016,.0019,ns=6)
    for sg in(1,-1):
        for i in range(3): x=sg*(.066+.010*np.sin(e*6*np.pi+i*2.1)); y=-.120-.250*e; p=q(x,y); K2.pipa('betis__emas_sepuh',p+u_(T.luar(p))*.0014,.0020*np.interp(e,[0,.1,.9,1],[.6,1,1,.4]),ns=5)
    th=np.linspace(0,2*np.pi,25)[:-1]; x=.050*np.cos(th); y=.066*np.sin(th)+.004; p=q(x,np.minimum(y,.068)); K2.pipa('betis__emas_sepuh',p+u_(T.luar(p))*.0012,.0022,True,ns=6)
Z.pelindung_kaki('betis','perak',y0=-1.030,y1=-1.500,sudut=112,lebih=.008,relief=muka_lutut,tepi=.0016,jns_tepi='emas_sepuh',nu=37,nv=67,tali='tali_kulit',n_tali=2,hias=emas_)
Z.baju('tunik','wol_tunik',hem=-.965,lengan=ALL-.012,longgar=.003,lengan_prof=[(0,.004),(.25,.005),(.42,.003),(ALL,.0015)],kibar=.034,lipat=.018,tepi='pita_tenun',tepi_w=.012,tepi_di=('hem','lengan'),ikat=-.590)
Z.baju('zirah','kulit_alas',hem=-.845,lengan=.175,tebal=.0050,longgar=.003,lengan_prof=[(0,.004),(.175,.006)],kibar=.018,lipat=.006,leher=-.124,kerut=0)
Z.badan_lempeng('zirah','besi',-.840,-.170,w=.0245,h=.036,step=.0240,jenis="sisik",nt=3,lengan_batas=.190); Z.lengan_lempeng('zirah','besi',s0=-.085,s1=.170,w=.024,h=.034,step=.0230,jenis="sisik",nt=3); Z.tambah_medan(('zirah__besi',))
Z.sabuk('sabuk','kulit_sabuk',y=-.596,w=.0150,logam='perunggu',ujung=.14)
Z.rambut(janggut=True)
H=Helm(Z,AX=.1000,AF=.1190,AB=.1220,Yb=.026,Yt=.196,pang=2.1,profil=[(0,1),(.16,.985),(.36,.90),(.56,.75),(.74,.55),(.88,.33),(1,.03)],rim=lambda t:.010*np.exp(-((np.abs(t)-.38)/.22)**2)-.006*np.exp(-(t/.14)**2)); q_=lambda t:np.degrees(np.minimum(t,2*np.pi-t))
H.kubah('perak',gulung=.0014); H.pita_datar('emas_sepuh',.30,.46,teb=.0010,nm='daun',gigi=36,gigi_h=.050,mutiara='emas_sepuh',urut=20,geser=(0,.08,.02))
H.pita_busur('emas_sepuh',-52,52,.015,.285,nm='dahi',tepi='emas_sepuh',nu=61); e=np.linspace(0,1,30); th=np.linspace(0,2*np.pi,25)[:-1]
for sg in(1,-1):
    a=sg*(7+36*e); f=.165+.055*np.sin(e*2.4)+.045*e; H.K.pipa('kabuto_dahi__emas_sepuh',H(W(a),f,.0042),.0032*np.interp(e,[0,.5,1],[.8,1.1,.6]),ns=7); w=np.linspace(0,1.6*np.pi,16); H.K.pipa('kabuto_dahi__emas_sepuh',H(W(sg*(43-5*np.sin(w)*(1-w/8))),.262-.030*(1-np.cos(w))*(1-w/8)*.6,.0042),.0018,ns=6)
    for k,r in((1.,.0019),(.66,.0013)): H.K.pipa('kabuto_dahi__emas_sepuh',H(W(sg*21)+k*.155*np.cos(th),.105+k*.055*np.sin(th),.0034),r,True,ns=6)
    H.batu('perak',W(sg*21),.105,.0060,.0060,.0040,dudukan='emas_sepuh',nm='mata',o=.0012)
[H.K.pipa('kabuto_dahi__emas_sepuh',H(W(np.linspace(-4,4,7)),y,.0032),.0013,ns=5) for y in np.linspace(.02,.27,9)]
H.dinding('perak',lambda t:np.interp(q_(t),[33,38,46,60,80,100,130,180],[.122,.146,.146,.136,.120,.100,.090,.090]),lambda t,v:np.interp(q_(t),[33,60,90,130,180],[-.012,-.010,-.004,.006,.010])*v+.006*v**4,t0=33.,nu=121,nv=17,jns_gulung='emas_sepuh')
for v0 in(.16,.86): a=np.linspace(-.985,.985,120); p=H.GD(a,0*a+1-2*v0); H.K.pipa('kabuto_dinding__emas_sepuh',p+u_((p-[0,0,H.CZ])*[1,0,1])*.0018,.0017,ns=6)
for i in range(26): a=-.92+1.84*i/25; p=np.array([H.GD(np.array(a+.018*np.sin(k*np.pi)*(1 if i%2 else -1)),np.array(.52-1.10*k)) for k in np.linspace(0,1,9)]); H.K.pipa('kabuto_dinding__emas_sepuh',p+u_((p-[0,0,H.CZ])*[1,0,1])*.0016,.0015,ns=5)
KB=Kaku(); g=wadah_busur(KB,L=.48,w0=.095,t=.018,lengkung=.035); Z.gantung(KB,g,sisi=1,pit=(44,52,60),yaw=(-6,0,6),zz=(-.04,-.01,.02),tali_w=.0060)
T=Kaku(); tombak_lengkap(T,-1.10,1.02,.25,.0125,'tombak',bentuk=((0,.16,.26,.42,.80,1),(.0085,.0092,.0160,.0200,.0120,.0006)),besi='besi')
Z.ikut=dict(janggut='helm')
Z.selesai(['celana','sepatu','betis','tunik','zirah','sabuk','helm','wadah','tombak'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0125,titik=(-.40,-.52,.215),lantai=-1.112))
