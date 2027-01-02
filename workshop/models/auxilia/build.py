# Prajurit auxilia menurut Tiang Trajanus: baju rantai bertepi gerigi, syal, helm bergelang, perisai berkarangan daun
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/roman/kit.py').read(),'roman/kit.py','exec'))
Z=Zirah('auxilia'); K=Z.K
Z.bahan('besi','besi_tempa','besi_gelap','besi_terang','perunggu','perunggu_terang','linen','linen_cawat','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','kayu_gagang','kayu','kayu_perisai','tali_pegangan','tepi_perisai','kulit','tepi_sepatu','kuningan','tulang_gagang','gelap','rantai',wol_tunik='wol_halus #cfc09a',wol_celana='wol_halus #7d4632',wol_leher='wol_halus #a5452f',muka=dict(jenis='ubin',peta='shield.jpg',kasar=.55))
Z.brakae('celana','wol_celana',bawah=-1.185)
Z.caligae(naik=.080,silang=6)
Z.tunika(hem=-.955,lengan=.250)
gig=lambda X,Y,Z_:(-.920+.034*np.abs(2*((np.arctan2(X,Z_+.01)*20/(2*np.pi))%1)-1)-Y).astype(F4)
Z.hamata('rantai',hem=-.925,lengan=.200,potong=gig)
Z.focale('leher','wol_leher',ujung=.085)
KP=Kaku(); g=gladius(KP,'pompeii',sarung='kulit_sarung',logam='kuningan'); Z.telamon(KP,g,w=.0105,sisi=-1)
b='perunggu_terang'; H=helm_galea(Z,b,'perunggu',jenis='polos',leher=.038,turun=.052,alis=False,bos=False,jambul_duduk=None,Yt=.160,pipi=dict(profil=((0,.026),(.15,.032),(.40,.032),(.68,.028),(.88,.019),(1,.007)),tengah=((0,-.006),(.5,.006),(1,.032))),panjang=.126,dahi=False,tepi='perunggu',rusuk=0)
H.pita_busur(b,-88,88,.0,.105,teb=.0022,nm='dahi',urut=20); q=H.tahap('dahi',20,(0,.02,.14)); Gp=lambda a,v,o=0.:(lambda a,v,o:(lambda t,w:H(t,.060,.002)+np.stack([np.sin(t)*w*v,-.16*w*v+o,np.cos(t)*w*v],-1))(a*W(60),.032*np.sqrt(np.clip(1-np.abs(a)**2.4,0,1))))(*KET(a,v,o)); a=np.linspace(-1,1,49)
for o_,s_ in((.0008,1),(-.0008,-1)): m=kisi(Gp(a[:,None],np.linspace(0,1,9)[None],o_)); ok=m[1][:,1].sum()*s_>0; K.tambah(f'{q}__{b}',(m[0],m[1] if ok else -m[1],m[2] if ok else m[2][:,::-1]))
K.pipa(f'{q}__{b}',Gp(a,0*a+1),.0017,ns=6)
q=H.tahap('puncak',8,(0,.22,0)); c=H.pusat(.0); bubut(K,f'{q}__{b}',c[1]+np.array([-.002,0,.004,.007]),[.013,.0125,.007,.004],18,T=np.array([0,0,c[2]])); a=np.linspace(0,2*np.pi,25)[:-1]; K.pipa(f'{q}__{b}',c+np.stack([.0135*np.cos(a),.020+.0135*np.sin(a),0*a],1),.0030,True,ns=8)
T=Kaku(); b_=hasta(T,L=2.10,mata=.20)
c=Cat(.60,1.05,'#3c5a38'); w_='#dccfa0'; bt=lambda t,k=1.:np.stack([.200*k*np.sin(t),.335*k*np.cos(t)],-1); c.bulat((0,0),.118,w_); c.bulat((0,0),.105,'#3c5a38')
for sg in(1,-1):
    t=np.linspace(W(176),W(8),25)
    for i in range(24): p,q_0=bt(sg*t[i]),bt(sg*t[i+1]); d=u_(q_0-p); n_=np.array([-d[1],d[0]]); [c.poli([p,p+d*.018+n_*k*.018,p+d*.044+n_*k*.022,p+d*.028+n_*k*.004],w_) for k in(1,-1)]
    c.garis([bt(sg*x) for x in t],w_,.005); c.bulan((0,sg*.425),.028,w_,a=90 if sg>0 else -90); [c.garis([(s_*(.03+.10*x),sg*(.395+.018*np.sin(x*6)-.055*x)) for x in np.linspace(0,1,13)],w_,.006) for s_ in(1,-1)]
c.simpan(AS(Z)+'shield.jpg')
S=Kaku(); SP=scutum(.60,1.05,0.,'lonjong',p=2.15); qp=perisai_siap(S,SP,muka='muka',dalam='kayu_perisai',tepi='perunggu',TK=.0090); umbo(S,SP,'besi_tempa',r=.060,h=.056,flens=.032)
Z.selesai(['celana','sepatu','tunik','rantai','leher','pedang','helm','tombak','perisai'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0125,titik=(-.40,-.52,.215),lantai=b_),perisai=qp)
