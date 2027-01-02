# Karacena Polandia sekitar 1680 menurut MNK V-6/1-5, Krakow; pelindung lengan dari contoh Warsawa
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/eastern/kit.py').read(),'eastern/kit.py','exec'))
Z=Zirah('karacena'); K=Z.K
Z.bahan('besi','besi_gelap','besi_tempa','baja','perak','linen','kulit_sabuk','tali_kulit','sol','gagang','kayu','kulit','tepi_sepatu',kulit_bot='kulit #b08a3c',wol_celana='wol_halus #7f2427',zupan='wol_halus #94292b',sisik='logam #8d8f94',kuningan='emas #b98f45',lapis='linen #8a2a28',kulit_sarung='kulit #2a1c1a')
Z.celana('celana','wol_celana',bawah=-1.42,prof=((-.72,.006),(-.95,.009),(-1.10,.008),(-1.24,.004),(-1.42,.0015)))
Z.sepatu('bot','kulit_bot',tinggi=.285,tepi='tepi_sepatu',longgar=.003)
Z.baju('zupan','zupan',hem=-1.13,lengan=ALL-.008,tebal=.0062,longgar=.002,lengan_prof=[(0,.003),(.25,.004),(.42,.002),(ALL,.001)],kibar=.044,lipat=.026,leher=-.100,ikat=-.590,belah=[('depan',-.80)])
Z.zirah_dada('zirah','kulit',y0=-.690,y_leher=-.205,y_ketiak=-.372,ruang=.006,teb=.0024,belakang=False,sisi=80,kembang=.020,tepi=.0024,jns_tepi='lapis',relief=lambda t,y:.010*np.clip(np.cos(t),0,1)*np.exp(-((y+.42)/.14)**2)); Z.tambah_medan(('zirah',))
dpn=lambda q:(np.arctan2(np.abs(q[:,0]),q[:,2]-Z.CZ)>W(74))
Z.badan_lempeng('zirah','sisik',-.700,-.215,w=.0380,h=.0420,step=.0290,jenis='sisik',bulat=.85,cembung=.0028,teb=.0012,lengan_batas=.168,celah=dpn)
U=np.minimum(Z.B,.2)
def mawar(x,y,r=.0052,nm='zirah'): x=np.asarray(x,float); d=np.repeat([[0,0,1.]],len(x),0); c=np.stack([x,0*x+y,0*x+Z.CZ],1); R=radius(U,Z.lo,Z.h,c,d,.34); ok=R<.3; p=c+d*(R+.0062)[:,None]; [(K.bola(f'{nm}__kuningan',q,r,(1,1,.55),1),[K.bola(f'{nm}__kuningan',q+[r*.95*np.cos(a),r*.95*np.sin(a),-.0006],r*.50,(1,1,.6),0) for a in np.arange(6)*np.pi/3]) for q in p[ok]]
for i,y in enumerate(np.arange(-.262,-.45,-.029)): w=.088*(1-(i/7.)); m=max(1,int(w*2/.038)); mawar((np.arange(m)-(m-1)/2)*.038,y)
mawar(np.linspace(-.125,.125,7),-.688)
for sg in(1,-1): Z.tali_badan('zirah','kulit_sabuk',[[sg*.105,-.215,.07],[sg*.095,-.150,-.02],[sg*.040,-.300,-.14],[-sg*.060,-.440,-.14],[-sg*.160,-.540,-.04],[-sg*.165,-.560,.03]],w=.0120,n=70)
Z.gorget('leher','besi',lebar=.072,sisik='sisik',paku_='kuningan'); Z.lengan_lempeng('bahu','sisik',s0=.050,s1=.215,w=.0330,h=.0400,step=.0270,jenis='sisik',bulat=.85,cembung=.0026,teb=.0012,setengah=100)
def wajah(a,v): g=lambda x0,v0,sx,sv:np.exp(-((np.abs(a)-x0)/sx)**2-((v-v0)/sv)**2); return .012*np.clip(1-a**2,0,1)*np.sin(np.pi*np.clip(v,0,1))+.0060*g(.26,.48,.085,.10)-.0045*g(.26,.33,.12,.05)+.0075*np.exp(-(a/.055)**2)*np.clip((v-.40)/.30,0,1)*np.clip((.80-v)/.06,0,1)+.0040*np.exp(-(a/.24)**2)*np.exp(-((v-.88)/.035)**2)+.0036*np.cos(a*34)*np.cos(v*24)*np.clip((np.abs(a)-.52)/.12,0,1)+.0032*np.cos(a*30)*np.clip((.20-v)/.1,0,1)
Z.bilah_bahu('bahu','kuningan',-.058,.082,1,sudut=92,tumpang=1.,bentuk=wajah,nu=81,nv=41,naik=.0070)
Z.pelindung_lengan('lengan','besi',x0=-.045,sudut=108,siku=.030,tali='tali_kulit',tepi=.0024,jns_tepi='kuningan',dalam='besi',relief=lambda a,x:.0026*np.exp(-(a/.08)**2))
Z.sarung_tangan('sarungtangan','lapis',tebal=.0020,lengan=.02)
Z.sabuk('sabuk','kulit_sabuk',y=-.735,w=.0130,logam='kuningan',keping=14,ujung=.0)
H=Helm(Z,AX=.1030,AF=.1215,AB=.1230,Yb=.026,Yt=.188,profil=[(0,1),(.18,.975),(.38,.885),(.58,.725),(.78,.49),(.92,.25),(1,.05)])
H.kubah('kulit',gulung=0); H.sisik('sisik',f0=.0,f1=.86,w=.0215,h=.0250,step=.0155); H.puncak('kuningan',((.000,.034),(.004,.0335),(.012,.022),(.017,.008),(.020,.0050),(.022,.0006))); e=np.linspace(0,2*np.pi,21)[:-1]; K.pipa('kabuto_puncak__besi_tempa',np.stack([.0110*np.cos(e),H.ya+.008+.0110*np.sin(e),0*e+H.za],1),.0018,True,ns=6)
H.pita_datar('kuningan',-.03,.055,teb=.0016,nm='tepi',paku_='kuningan'); q=H.tahap('palang',14,[0,.02,.14]); f_=H(0.,.02)[2]+.030; y=np.linspace(.050,-.100,17); K.isi(f'{q}__besi',[Sj.pita(np.stack([0*y,y,np.interp(y,[-.10,-.04,.03,.050],[f_+.004,f_+.008,f_-.002,f_-.022])],1),np.repeat([[1.,0,0]],17,0),.0030,.0060)])
a=np.linspace(-1,1,25); K.isi(f'{q}__besi',[Sj.pita(np.stack([.098*np.sin(a*1.35),.034+0*a,-.010+(f_+.008)*np.cos(a*1.20)*1.0-.0*a],1),np.repeat([[0,1.,0]],25,0),.0026,.0075)]); K.pipa(f'{q}__besi',np.stack([.092*np.sin(a*1.45),-.100+.128*np.abs(a)**1.7,-.008+(f_+.011)*np.cos(a*1.25)],1),.0036,ns=8); paku(K,f'{q}__kuningan',[[0,.034,f_+.001],[0,-.098,f_+.006]],[[0,0,1.]],.0050,.0030)
def dk(*a): pass
H.pipi('sisik',panjang=.118,engsel='kulit',paku_='kuningan',tepi='kuningan'); H.tengkuk('sisik',n=5,w=66,h=.0235,luar_=.046,paku_='kuningan')
LB=.78; lb=[(0,.0160),(.4,.0158),(.76,.0155),(.82,.0175),(.94,.0110),(1,.0005)]
KP=Kaku(); g=sarung_pedang(KP,LB,lb,RC=1.50,logam='kuningan',gelang=(.10,.36),nm='sabel',gelang_h=.013); palang_pedang(KP,'sabel__kuningan',.012,L=.055,h=.0050,t=.0070); gagang_pedang(KP,'sabel__gagang',w=.0125,t=.0090); bonggol(KP,'sabel__kuningan',-.044,'kacang',r=.0140,t=.0080); Z.gantung(KP,g,sisi=1,logam='kuningan')
T=Kaku(); gada(T,'gada','bulawa',yk=.34,YP=-.16,r=.0120,logam='kuningan',R=.040,H=.090,emas='kuningan')
Z.ikut={}
Z.selesai(['celana','bot','zupan','zirah','leher','bahu','lengan','sarungtangan','sabuk','helm','sabel','gada'],'helm',kanan=dict(K=T,grup='gada',nama='gada',r=.0120,titik=(-.36,-.60,.25),poros=(-.18,1.,.45),mata=(0,-.4,1.)))
