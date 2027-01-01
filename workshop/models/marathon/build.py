# Hoplites Athena di Marathon 490 SM: helm bertulis nama Miltiades dari Olympia, zirah linen menurut nisan Aristion
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/greek/kit.py').read(),'greek/kit.py','exec'))
Z=Zirah('marathon'); K=Z.K
AS='assets/site/armours/marathon/'; meander(AS+'meander.jpg',dasar='#e6dec9',garis_='#2d2b2c',n=8)
Z.bahan('besi','besi_tempa','perunggu','perunggu_terang','linen','linen_putih','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','gading','kulit_perisai','tali_pegangan','tepi_sepatu','bulu_kuda','rambut_kepala','gagang',khiton='linen #e9e0c6',merah='pita #96302a',bulu_putih='polos #ddd6c6',muka='polos #8f3a28',tulisan='polos #5e4520',meander_=dict(jenis='ubin',peta='meander.jpg'))
Z.sandal(naik=.034)
Z.baju('tunik','khiton',hem=-.945,leher=-.135,lengan=.17,longgar=.004,lengan_prof=[(0,.005),(.17,.014)],kibar=.046,lipat=.026,nl=12,tepi='merah',tepi_w=.007,tepi_di=('hem','lengan'),ikat=-.60)
betis_hoplit(Z,y0=-1.060,y1=-1.500)
linotoraks(Z,tepi='merah',panjang=.170,n=20,kembang=.006); Z.pita_badan('zirah','meander_',-.475,-.430,off=.0006,teb=.0010,uv=3.)
H=helm_korintus(Z,warna2='bulu_putih',hidung=.066,mata=(.022,.048),sudut_mata=44.,celah=7.5)
g_h,F=H.Gd; L_=[(a,y) for a,y in g_h if 30<q_(a/RH)<178 and y<-.090]; L_=np.array(L_); L_=L_[np.argsort(L_[:,0])]; r0=np.random.default_rng(3); sl=np.r_[0,np.cumsum(np.linalg.norm(np.diff(L_,axis=0),axis=1))]; tt=np.arange(.012,sl[-1]-.02,.0088)[:24]
HU={'M':[(0,0),(0,1),(.5,.4),(1,1),(1,0)],'I':[(.5,0),(.5,1)],'L':[(0,1),(0,0),(.7,.3)],'T':[(.5,0),(.5,1),(0,1),(1,1)],'A':[(0,0),(.5,1),(1,0),(.8,.4),(.2,.4)],'D':[(0,0),(.5,1),(1,0),(0,0)],'E':[(1,1),(0,1),(0,.5),(.8,.5),(0,.5),(0,0),(1,0)],'S':[(0,0),(1,.3),(0,.7),(1,1)],'N':[(0,0),(0,1),(1,0),(1,1)],'H':[(.5,0),(.05,.25),(.05,.75),(.5,1),(.95,.75),(.95,.25),(.5,0),(.5,1),(.5,.5),(.05,.5),(.95,.5)],'K':[(0,0),(0,1),(0,.5),(1,1),(0,.5),(1,0)],'O':[(.5,0),(0,.5),(.5,1),(1,.5),(.5,0)]}
for c,x in zip('MILTIADESANEHEKENTOIDII',tt): p=np.array([np.interp(x,sl,L_[:,0]),np.interp(x,sl,L_[:,1])+.0085]); q=np.array(HU[c]); K.pipa(H.tahap('tulisan',37,[0,-.02,.05])+'__tulisan',F(p[0]+(q[:,0]-.5)*.0052,p[1]+q[:,1]*.0062,.0016),.00045,ns=4)
KP=Kaku(); g=sarung_xiphos(KP,LB=.50); Z.telamon(KP,g)
S=Kaku(); dl,bl,HZ=aspis(S,R=.45,bibir=.050)
T=Kaku(); b=dory(T,L_atas=1.12,bawah=-1.10,mata=.28,r=.0125)
Z.selesai(['sepatu','tunik','betis','zirah','helm','pedang','tombak','perisai'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0125,titik=(-.40,-.52,.225),lantai=b),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=HZ,r=.0082,hadap=65))
