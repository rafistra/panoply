# Bangsawan Galia dari patung Vacheres, paruh kedua abad ke-1 SM: baju rantai berlapis bahu, sagum dikancing di bahu kanan, torque tabung, pedang di kanan, perisai lonjong berbos bundar
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/europe/iron.py').read(),'europe/iron.py','exec'))
Z=Zirah('galia'); K=Z.K
Z.bahan('besi','besi_tempa','perunggu','perunggu_terang','emas','kulit_sabuk','tali_kulit','kulit_sarung','sol','tepi_sepatu','gagang','papan','tali_pegangan','tepi_perisai',sepatu_kulit='kulit #6b4429',wol_celana='wol #6d6a4d',wol_tunik='wol_halus #cdbf9c',pita_tunik='pita #8f3b2c',rantai='rantai #868d98',kulit_tepi='kulit #7a4b2e',sagum='wol #6d2f2a',tepi_sagum='pita #b98f49',muka='kulit #a5782f',cat_gelap='polos #5a2a1e',rambut_kepala='rambut #8a6234')
Z.celana('celana','wol_celana',bawah=-1.50,prof=((-.72,.009),(-.95,.013),(-1.10,.013),(-1.30,.011),(-1.44,.010),(-1.50,.003)))
Z.sepatu('sepatu','sepatu_kulit',tinggi=.080,tepi='tepi_sepatu')
Z.baju('tunik','wol_tunik',hem=-1.050,lengan=ALL-.003,longgar=.003,lengan_prof=[(0,.003),(.3,.004),(ALL,.0006)],kibar=.046,lipat=.028,leher=-.118,tepi='pita_tunik',tepi_w=.012,tepi_di=('hem','lengan'),ikat=-.600,belah=[('depan',-.94)])
Z.baju('rantai','rantai',hem=-.905,leher=-.132,lengan=.120,tebal=.0050,jarak=.0012,longgar=.003,lengan_prof=[(0,.003),(.12,.006)],kibar=.032,lipat=.010,nl=7,ikat=-.600,cekik=.005,n=24000)
Z.epomis('rantai','rantai',x=.090,y0=-.325,lebar=.037,teb=.0046,tepi='kulit_tepi',tepi_w=.0060,naik=.0030,kaku=.35,a0=-34.)
for sg,F in Z.EP.items():
    for u,e in((0.,.085),): q=F(u,e,.0046); n_=u_(F(u,e,.012)-F(u,e,0.)); paku(K,'rantai__perunggu_terang',q[None],n_[None],.0090,.0050)
    for u in(-.72,.72):
        for e in(.03,.12): q=F(u,e,.0054); n_=u_(F(u,e,.012)-F(u,e,0.)); paku(K,'rantai__perunggu_terang',q[None],n_[None],.0026,.0016)
Z.sabuk('sabuk','kulit_sabuk',y=-.600,w=.0165,logam='perunggu_terang',ujung=.20); Z.bilah_sabuk('sabuk','perunggu_terang',n=15,isi=.62,tinggi=.80,teb=.0018,cembung=.0016,t0=.50)
LB=.70; lb=[(0,.0235),(.5,.0225),(.85,.0200),(.96,.0110),(1,.0004)]
KP=Kaku(); g=sarung_pedang(KP,LB,lb,kulit='besi_tempa',logam='perunggu',gelang=(.06,.18),nm='pedang',gelang_h=.008,ujung=.090); palang_pedang(KP,'pedang__gagang',.012,L=.030,h=.0075,t=.0125); gagang_pedang(KP,'pedang__gagang',GP=.046,lilit=.011); palang_pedang(KP,'pedang__gagang',-.050,L=.026,h=.0060,t=.0120); bonggol(KP,'pedang__perunggu',-.056,'bola',r=.0085); [KP.pipa('pedang__perunggu',np.array([[-.024,y,0],[.024,y,0]])+[0,0,.0098],.0016,ns=6) for y in np.arange(.26,.60,.055)]; Z.telamon(KP,g,sisi=-1,w=.0100)
Z.kalung('torque','emas',y=-.136,r=.0100,miring=.034,celah=4.5,ujung='emas',ujung_r=.0155)
def hem(t):      # tepi bawah kain: sedikit di bawah bros, menjuntai di dada, naik melewati lengan kiri, lalu jatuh panjang di punggung
    t=np.asarray(t,float); return np.interp(t,[-62,-45,-20,10,45,75,98,114,136,150,200,255,268,280,292],[-.220,-.305,-.385,-.430,-.430,-.380,-.352,-.372,-1.04,-1.13,-1.16,-1.13,-1.03,-.80,-.45])
FS=jubah_bahu(Z,'jubah','sagum',hem,y0=-.172,tepi='tepi_sagum',tepi_w=.014,buka=26.,naik=lambda t:np.interp(t,[-62,-20,15,32,50,68,95,130,180,230,262,280,292],[0,0,.003,.014,.028,.034,.036,.030,.018,.024,.026,.014,0]),siku=(.110,.012),halangan=('pedang__','torque__'))
pj=(FS(0.,.30)+FS(1.,.035))/2; nj=u_(np.array([-.55,.45,.72])); K.pipa('jubah__perunggu',pj+nj*.006+.019*(np.cos(np.linspace(0,2*np.pi,33)[:-1])[:,None]*u_(np.cross([0,1,0],nj))+np.sin(np.linspace(0,2*np.pi,33)[:-1])[:,None]*u_(np.cross(nj,np.cross([0,1,0],nj)))),.0024,True,ns=7); paku(K,'jubah__perunggu',(pj+nj*.003)[None],nj[None],.0180,.0060)
Z.rambut(janggut=False,nm='rambut',tebal=.0090)
S=Kaku(); SP=lonjong(.54,1.06,bulge=.050,tegak=.010); dl,bl,HZ=perisai_bentuk(S,SP,rt=.0060,TK=.008)
zs=float(SP(0.,0.)[...,2]); rb=.088; bubut(S,'perisai__besi_tempa',(np.r_[.0004,.0026,.0030,.0062,.0062+.052*np.sin(np.linspace(0,np.pi/2,9))[1:]])[::-1],(np.r_[rb,rb-.0005,.058,.056,.056*np.cos(np.linspace(0,np.pi/2,9))[1:]+.0003])[::-1],44,R=np.array([[1.,0,0],[0,0,-1.],[0,1.,0]]),T=np.array([0,0,zs]))
t=np.arange(10)*2*np.pi/10; paku(S,'perisai__perunggu',np.stack([.073*np.cos(t),.073*np.sin(t),0*t+zs+.0026],1),[[0,0,1.]],.0085,.0040)
Z.selesai(['celana','sepatu','tunik','rantai','sabuk','pedang','torque','jubah','rambut','perisai'],'rambut',perisai=dict(K=S,dalam=dl,belakang=bl,HZ=HZ,r=.0098,hadap=62,letak=([.40,-.56,.12],[.38,-.56,.15],[.42,-.55,.10],[.38,-.53,.17])))
