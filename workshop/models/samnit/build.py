# Prajurit Samnit sekitar 325 SM: zirah tiga cakram, sabuk perunggu lebar, helm Attika-Samnit berbulu, scutum lonjong
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/roman/kit.py').read(),'roman/kit.py','exec'))
Z=Zirah('samnit'); K=Z.K
Z.bahan('besi','besi_tempa','besi_gelap','besi_terang','perunggu','perunggu_terang','linen','linen_cawat','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','kayu_gagang','kayu','kayu_perisai','tali_pegangan','tepi_perisai','kulit','tepi_sepatu','kuningan','tulang_gagang','gelap',wol_tunik='linen #e9e2d0',gigi_hitam='polos #2b2523',bulu_putih='polos #e6e0d2',muka=dict(jenis='ubin',peta='shield.jpg',kasar=.6),rusuk='kayu #8a6a42')
Z.sandal(naik=.045,silang=3); CZ=Z.CZ
Z.tunika(hem=-.890,lengan=.16,tepi='gigi_hitam',tepi_w=.007,tepi_di=('lengan',))
tri=lambda u:1-np.abs(2*(u%1)-1); rl=lambda P:np.hypot(P[:,0],P[:,2]-CZ)-.95*(P[:,1]+.165); th=lambda P:np.arctan2(P[:,0],P[:,2]-CZ)/(2*np.pi)
Z.hias_kain('tunik__wol_tunik','gigi_hitam',lambda P:(.108+.040*tri(th(P)*14))-rl(P),bagi=1)
Z.hias_kain('tunik__wol_tunik','gigi_hitam',lambda P:.0062-np.hypot(((P[:,0]/.028)%1-.5)*.028,P[:,1]+.478),lambda P:.135-np.abs(P[:,0]),bagi=1)
Z.sabuk('sabuk','perunggu_terang',y=-.612,w=.0500,ujung=0); ts=Z.sabuk_teb
for v in(-.92,.92): P_=np.array([Z.Sb(t,v,ts+.0002) for t in np.linspace(-np.pi,np.pi,161)[:-1]]).reshape(-1,3); [K.bola('sabuk__perunggu',p,.0013,(1,1,1),0) for p in P_]
G=lambda x,y,o:np.asarray(Z.Sb(np.asarray(x,float)/.150,np.asarray(y,float)/.050,ts+np.asarray(o,float))).reshape(-1,3); k='sabuk__perunggu'
for yv in(.023,-.023):      # kait berpalmet dengan ujung mata panah
    e=np.linspace(0,1,13); K.pipa(k,G(.040-.066*e,0*e+yv,.0030+.0020*np.sin(np.pi*e)),.0034,ns=8); K.pipa(k,G([-.026,-.036,-.042,-.036],[yv]*4,[.0036,.0040,.0022,.0006]),np.array([.0030,.0050,.0034,.0008]),ns=7)
    for xc,d in((.040,1),(.006,1)):
        for j in range(-3,4): a=j*.46; u=np.linspace(.15,1,6); K.pipa(k,G(xc+d*.017*u*np.cos(a),yv+.015*u*np.sin(a),.0016+0*u),.0022*np.sin(np.pi*np.clip(u*.9,0,1)),ns=5)
    for s_ in(1,-1): an=e*3*np.pi; rr=.0062*(1-.8*e); K.pipa(k,G(.000+rr*np.cos(an),yv+s_*.0085+s_*rr*np.sin(an),.0016+0*e),.0012,ns=4)
    [K.bola('sabuk__gelap',G([-.052-.020*i],[yv],[.0006])[0],.0026,(1,1,.4),1) for i in range(3)]
betis_hoplit(Z,y0=-1.045,y1=-1.490)
b='perunggu_terang'; Z._lidah_bahu('zirah',b,x=.084,lebar=.026,y0=-.290,a0=22,a1=152,teb=.0016,kaku=.6,naik=.0040,gulung=b); [Z.pita_badan('zirah',b,-.392,-.340,off=.0030,teb=.0014,sisi=43.,tengah=sg*90.,nu=57) for sg in(1,-1)]; Z.lapis_dari('zirah')
ca=[(.0665,.083),(-.0665,.083),(0.,.203)]; lw=lambda v:np.interp(v,[0,.05,.12,.25,.42,.60,.78,.90,.97,1],[.1025,.112,.128,.1365,.128,.100,.0745,.060,.038,.016])
def rel(x,v):
    y=v*.28; r=0.*(x+y)
    for cx,cy in ca: d=np.hypot(x-cx,y-cy)/.0585; r=np.maximum(r,.0175*np.clip(1-(d/.90)**2,0,1)**.75+.0026*np.exp(-((d-.96)/.045)**2)+.004*np.exp(-(d/.07)**2))
    for cx,cy in((-.016,.030),(0,.030),(.016,.030),(0,.045),(.118,.150),(-.118,.150)): r=r+.0024*np.exp(-(np.hypot(x-cx,y-cy)/.0042)**2)
    return r+.0035*np.exp(-((y-.005)/.0035)**2)
for t0,y0 in((0.,-.235),(180.,-.222)):
    Z.lempeng_badan('zirah','kulit',lambda v:lw(v)+.003,y0+.003,y0-.283,t0=t0,ruang=.0050,teb=.0022,tepi=.0014,halus=(8.,9.)); Z.lempeng_badan('zirah',b,lw,y0,y0-.280,t0=t0,ruang=.0074,halus=(8.,9.),teb=.0015,tepi=.0018,relief=rel,nu=75,nv=75)
H=Helm(Z,AX=.0990,AF=.1210,AB=.1240,Yb=.036,Yt=.158,pang=2.1,profil=[(0,1),(.05,.995),(.25,.985),(.275,1.012),(.42,.970),(.60,.840),(.77,.630),(.90,.370),(1,.03)],rim=lambda t:.026*np.exp(-((q_(t)-90)/14)**4)-.068*ss((q_(t)-104)/14)); H.kubah(b,gulung=.0018,nu=145,nv=37); H.tengkuk_pelat(b,lebar=.017,w=64,miring=.12,rusuk=0)
a=np.linspace(-np.pi,np.pi,181)[:-1]; H.garis_kubah(b,a,0*a+.262,.0018,tutup=True,nm='kubah'); H.dahi_volut(b,f=.155,naik=.225,t=62,volut=.0240,r=.0028,urut=20)
q=H.tahap('dahi',20,(0,.03,.10)); e=np.linspace(0,1,25); [K.pipa(f'{q}__{b}',H(W(sg*(4+46*e)),.085+.13*np.sin(np.pi*np.clip(e*.8+.08,0,1))*(1-.25*e),.0014),.0030*np.interp(e,[0,.15,.8,1],[.5,1,.8,.3]),ns=7) for sg in(1,-1)]
H.pipi(b,panjang=.136,engsel='perunggu',tepi=b,profil=((0,.024),(.12,.036),(.40,.039),(.66,.037),(.86,.028),(1,.010)),tengah=((0,-.002),(.5,.006),(1,.022)))
H.bulu_samping('bulu_putih',tinggi=.25,t=90,f=.66,logam='perunggu',nm='hias',lb=.018,condong=.14,lengkung=.20); q='kabuto_hias__perunggu'; c=H.pusat(.0); x=np.linspace(-.070,.070,15); K.pipa(q,np.array([H(np.sign(v)*np.pi/2 if v else 0.,1-.62*abs(v)/.070*.66,.0030) for v in x]),.0036,ns=7) if False else None
T=Kaku(); b_=hasta(T,L=2.00,mata=.30); e=np.linspace(0,1,70); T.pipa('tombak__tali_kulit',np.stack([.0128*np.cos(e*12*np.pi),-.15+.07*e,.0128*np.sin(e*12*np.pi)],1),.0016,ns=5)
c=Cat(.55,1.05,'#e6dfcc'); h_='#2b2523'
for sx in(1,-1):
    for y in(-.27,0.,.27): x=sx*.145; [c.garis([(x-.028,y+s_*.028),(x+.028,y-s_*.028)],h_,.010) for s_ in(1,-1)] if False else [c.garis([(x-.030,y),(x+.030,y)],h_,.011),c.garis([(x,y-.030),(x,y+.030)],h_,.011)]
c.simpan(AS(Z)+'shield.jpg')
S=Kaku(); SP=scutum(.55,1.05,.015,'lonjong',p=2.1); qp=perisai_siap(S,SP,muka='muka',dalam='kayu_perisai'); spina(S,SP,'rusuk',w0=.008,w1=.026,h1=.030)
Z.selesai(['tunik','sepatu','sabuk','betis','zirah','helm','tombak','perisai'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0125,titik=(-.40,-.52,.215),lantai=b_),perisai=qp)
