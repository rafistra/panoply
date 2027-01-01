# Prajurit dari makam Prodromi sekitar 310 SM: zirah besi berotot bercakram emas, helm berlapis perak berpuncak paruh, kopis
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/greek/kit.py').read(),'greek/kit.py','exec'))
Z=Zirah('prodromi'); K=Z.K
Z.bahan('besi','besi_tempa','baja','emas','perak','perunggu','linen','kulit_sabuk','tali_kulit','kulit_sarung','sol','gagang','tepi_sepatu','kulit',hijau='wol_halus #4f5a3c',krem='pita #d2c5a0',cokelat='wol_halus #75402f',tepi_cokelat='pita #4d2a20',besi_baru='logam #84878c',perak_kusam='logam_kilap #c4c2bc')
Z.sandal(naik=.034)
Z.baju('tunik','hijau',hem=-1.040,leher=-.135,lengan=.18,longgar=.004,lengan_prof=[(0,.005),(.18,.016)],kibar=.046,lipat=.026,ikat=-.60,tepi='krem',tepi_w=.008,tepi_di=('hem','lengan'))
otot_perunggu(Z,bahan='besi_baru',ptera='kulit',panjang=.140,lapis=1,ptera_bahu=False,bahu=False,y_leher=-.222)
H_=Z._lidah_bahu('zirah','besi_baru',x=.088,lebar=.036,y0=-.285,a0=12,a1=150,teb=.0016,kaku=.6,naik=.0042,gulung='besi_baru',rg=.0018,bentuk=lambda e:np.interp(e,[0,.03,.08,.35,1],[.30,.55,.68,.95,1.02])); Z._tambah_lapis(Z.LB_)
for sg,F in H_.items():
    q=F(0.,.055,.0020); n_=u_(F(0.,.055,.01)-F(0.,.055,0.)); paku(K,'zirah__emas',q[None],n_[None],.0215,.0040); paku(K,'zirah__emas',(q+n_*.0036)[None],n_[None],.0110,.0030); z=Z._titik_dada(sg*.060,-.395)
    paku(K,'zirah__emas',z[None]+[0,0,.0008],[[sg*.25,.1,1.]],.0165,.0035); a=np.linspace(0,2*np.pi,9)[:-1]; paku(K,'zirah__emas',z+np.stack([.0110*np.cos(a),.0110*np.sin(a),0*a+.0042-sg*.25*.0110*np.cos(a)],1),np.repeat([[0,0,1.]],8,0),.0048,.0022)
    q2=q+[0,-.020,.004]; e=np.linspace(0,1,9)[:,None]; c=q2+(z+[0,.012,.004]-q2)*e; c[:,2]=[max(r,Z._titik_dada(a_,b_)[2]+.0030) for a_,b_,r in c]; K.pipa('zirah__tali_kulit',c,.0018,ns=5); t=np.linspace(0,2*np.pi,13)[:-1]; K.pipa('zirah__besi',q2+np.stack([.0070*np.cos(t),.0070*np.sin(t)-.002,0*t+.003],1),.0013,True,ns=5); z=Z._titik_dada(sg*.118,-.372); paku(K,'zirah__emas',z[None],[[sg*.9,0,1.]],.0095,.0035)
z=Z._titik_dada(.112,-.480); paku(K,'zirah__emas',z[None],[[.9,0,1.]],.0095,.0035)
H=HelmFrigia(Z,yp=.150,kap=11.,AX=.1000,AF=.1200,AB=.1230,Yb=.042,Yt=.298,pang=2.1,profil=[(0,1),(.14,.985),(.30,.91),(.46,.76),(.62,.56),(.78,.37),(.90,.21),(.97,.10),(1,.02)],relief=lambda t,f:.0050*np.exp(-(np.sin(t)*np.maximum(1-f,.05)*.12/.006)**2)*np.clip((f-.15)/.1,0,1))
H.kubah('perak_kusam',gulung=0); H.pinggiran('perak_kusam',lebar=lambda t:np.interp(q_(t),[0,45,80,105,180],[.030,.022,.002,.018,.036]),turun=lambda t,v:np.interp(q_(t),[0,90,120,180],[.35,.5,1.2,1.1])*v)
a=np.linspace(W(-100),W(100),90); f=.030+.075*np.clip(1-np.abs(a)/W(70),0,1); nmh=H.tahap('hias',15,[0,.02,.10]); [K.pipa(f'{nmh}__emas',H(a,f+o,.0016),.0016,ns=6) for o in(-.016,.016)]; paku(K,f'{nmh}__emas',H(a[::2],f[::2],.0006),H.n(a[::2],f[::2]),.0024,.0018)
for sg in(1,-1): e=np.linspace(0,1,30); rr=.013*(1-e*.85); K.pipa(f'{nmh}__emas',H(W(100)*sg+sg*(-rr*np.sin(e*11))/.1,.030+(rr*np.cos(e*11))/H.LP,.0016),.0016,ns=5)
H.pipi('perak_kusam',engsel='perak',tepi='perak',panjang=.118,profil=((0,.030),(.12,.040),(.30,.036),(.45,.043),(.62,.034),(.82,.026),(1,.008)))
LB=.50; KP=Kaku(); lb=[(0,.0200),(.45,.0230),(.72,.0290),(.90,.0240),(1,.0060)]; g=sarung_pedang(KP,LB,lb,RC=-.75,kulit='kulit_sarung',logam='perunggu',gelang=(.05,),nm='selempang',gelang_h=.008,ujung=.030); Z.telamon(KP,g,w=.0150); Z.lapis_dari('selempang__tali')
Z.jubah_mulus('jubah','cokelat',y1=-1.02,geser=-58,lebar=64.,bros='emas',lipat=.016,tepi='tepi_cokelat',tepi_w=.012,halangan=('selempang__',))
T=Kaku(); q=Kaku(); kopis(q,'pedang',LB=LB); R180=np.diag([1.,-1.,-1.]); [T.tambah(n_,putar(m,R180,np.zeros(3))) for n_,m in q.hasil().items()]
Z.selesai(['sepatu','tunik','zirah','helm','selempang','jubah','pedang'],'jubah',kanan=dict(K=T,grup='pedang',nama='gagang kopis',r=.0125,titik=(-.40,-.58,.22),poros=(-.10,1,-.35)))
