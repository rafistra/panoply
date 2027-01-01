# Pejuang Hussit sekitar 1425: jaket berlapis, rompi pelat, topi besi, cambuk perang, pavis
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/eastern/kit.py').read(),'eastern/kit.py','exec'))
Z=Zirah('hussit'); K=Z.K
Z.bahan('rantai','besi','besi_gelap','besi_tempa','linen','kulit_sabuk','tali_kulit','sol','kulit_sepatu','tepi_sepatu','kulit_sarung','kayu','kayu_tombak','tepi_perisai','papan','tali_pegangan','gagang','perunggu',hose='wol_halus #50617a',berlapis='kapitan #857966',kain_rompi='linen #5c4a36',tudung_kain='wol #8c2c27',muka=dict(jenis='ubin',peta='shield.jpg',kasar=.62))
import os; AS=os.path.join(os.getcwd(),'assets/site/armours',Z.id)+'/'; os.makedirs(AS,exist_ok=True)

im=kanvas(512,1024,'#97251f'); garis(im,[(.07,.035),(.93,.035),(.93,.965),(.07,.965),(.07,.035)],'#c99a3a',9); E_='#d9a93c'; G_='#5c3c12'; m=lambda pts:[(.5+x,y) for x,y in pts]+[(.5-x,y) for x,y in pts[::-1]]
poli(im,m([(.0,.30),(.255,.30),(.245,.38),(.19,.45),(.08,.492),(.035,.505),(.035,.535),(.060,.548),(.035,.562),(.035,.60),(.085,.635),(.20,.665),(.215,.69),(.0,.69)]),E_,G_,5); poli(im,m([(0,.305),(.225,.305),(.20,.318),(0,.322)]),'#a8741f'); garis(im,[(.34,.345),(.66,.345)],'#a8741f',4); simpan_cat(im,AS+'shield.jpg',aus=.7)
Z.celana('celana','hose',bawah=-1.545,prof=((-.72,.004),(-.95,.005),(-1.10,.004),(-1.20,.002),(-1.55,.0012)),lipat=.0020)
Z.sepatu('sepatu','kulit_sepatu',tinggi=.075,tepi='tepi_sepatu')
Z.baju('berlapis','berlapis',hem=-.870,lengan=ALL-.012,tebal=.0110,longgar=.005,lengan_prof=[(0,.006),(.25,.010),(.42,.006),(ALL,.001)],kibar=.030,lipat=.008,leher=-.104,ikat=-.585,cekik=.010)
Z.kancing('berlapis','perunggu',-.200,-.560,15,r=.0042)
Z.baju('rompi','kain_rompi',hem=-.735,lengan=0,tebal=.0080,longgar=.003,kibar=.014,lipat=.003,leher=-.150,ikat=-.585,cekik=.008,tepi='kulit_sabuk',tepi_w=.006,tepi_di=('hem','leher'),kerut=.0006,n=18000)
U=np.minimum(Z.B,.2)
for y in np.arange(-.225,-.73,-.038):
    n_=30; t=np.arange(n_)*2*np.pi/n_+np.pi/n_; d=np.stack([np.sin(t),0*t,np.cos(t)],-1); c=np.stack([0*t,0*t+y,0*t+Z.CZ],-1); R=radius(U,Z.lo,Z.h,c,d,.34); p=c+d*R[:,None]; k=(y<-.38)|(np.abs(p[:,0])<.108); paku(K,'rompi__besi_tempa',p[k],d[k],.0030,.0020)
Z.tudung('kerah','rantai',rb=.158,atas=-.116,muka=((0,.3),(.01,.01)),tebal=.0050,n=12000)
Z.sabuk('sabuk','kulit_sabuk',y=-.600,w=.0150,logam='besi_tempa',ujung=.20)
Z.tudung('tudung','tudung_kain',rb=.124,pusat=-.155,muka=((0,-.022),(.052,.064)),tebal=.0052,n=15000)
H=Helm(Z,AX=.1080,AF=.1260,AB=.1270,Yb=.038,Yt=.186,profil=[(0,1),(.18,.965),(.40,.86),(.62,.69),(.82,.45),(.95,.20),(1,.03)])
H.kubah('besi',gulung=0); H.rusuk_puncak('besi',x=0.,r=.0034); H.pita_datar('besi',0,.10,teb=.0010,paku_='besi_tempa',jarak=.050); H.pinggiran('besi',lebar=lambda t:.056+.006*np.cos(t)**2,turun=lambda t,v:.52*v**1.2,gulung=.0026); H.tali_dagu('kulit')
KP=Kaku(); LB=.58; lb=[(0,.0180),(.5,.0185),(.8,.0170),(.95,.0100),(1,.0006)]; g=sarung_pedang(KP,LB,lb,RC=3.2,logam='besi_tempa',gelang=(.05,.20),nm='pisau',gelang_h=.009); palang_pedang(KP,'pisau__besi_tempa',.012,L=.060,h=.0050,t=.0070,turun=.016); gagang_pedang(KP,'pisau__gagang',GP=.055); bonggol(KP,'pisau__besi_tempa',-.055,'kacang',r=.0150,t=.0085); Z.gantung(KP,g,sisi=1)
pr=u_(np.array([-.42,1.,.10])); gk=np.array([-.19,-.40,.27]); mt=np.array([.5,-.1,1.]); mt=u_(mt-pr*(pr@mt)); R3=np.stack([mt,pr,np.cross(mt,pr)],1); jt=R3.T@np.array([0,-1.,0])
T=Kaku(); YP,YK=-.56,.72; tongkat(T,'cambuk',YP,YK,.0165,.0150,bahan='kayu_tombak'); bubut(T,'cambuk__besi_tempa',[YK-.085,YK-.084,YK+.004,YK+.008],[.0148,.0178,.0176,.0006],18); bubut(T,'cambuk__besi_tempa',[YP-.003,YP-.002,YP+.03,YP+.031],[.0006,.0180,.0178,.0160],18)
p0=np.array([0,YK+.004,0]); sm=u_(np.cross(jt,[0,0,1.])); sn=np.cross(jt,sm); e=np.linspace(0,2*np.pi,17)[:-1]; T.pipa('cambuk__besi_tempa',p0+np.array([0,.009,0])+.0095*(np.cos(e)[:,None]*[0,1.,0]+np.sin(e)[:,None]*u_(np.cross([0,1.,0],jt))),.0026,True,ns=6); pc=p0+np.array([0,.012,0])
for i in range(3): c=pc+jt*(.006+.0235*i); a_,b_=(jt,sm) if i%2==0 else (jt,sn); T.pipa('cambuk__besi_tempa',c+.0155*np.cos(e)[:,None]*a_+.0090*np.sin(e)[:,None]*b_,.0025,True,ns=6)
q0=pc+jt*.074; LK=.44; Rk=np.stack([sm,jt,np.cross(sm,jt)],1); q=Kaku(); q.loft('cambuk__kayu',np.linspace(0,LK,15),0.,np.interp(np.linspace(0,1,15),[0,.1,.5,.95,1],[.017,.021,.026,.025,.018]),np.interp(np.linspace(0,1,15),[0,.1,.5,.95,1],[.017,.021,.026,.025,.018]),nj=12,pang=3.)
for y in(.02,.15,.28,.41): bubut(q,'cambuk__besi_tempa',[y-.011,y-.010,y+.010,y+.011],[.020,.0300,.0300,.020],20)
for k in range(4): s_=np.linspace(.02,.41,15); a=k*np.pi/2+s_*4.5; n_=np.stack([np.cos(a),0*a,np.sin(a)],1); q.isi('cambuk__besi_tempa',[Sj.pita(n_*.0272+np.stack([0*s_,s_,0*s_],1),u_(np.cross(n_,[0,1.,0])),.0022,.0065)])
for y in(.15,.28,.41):
    for a in np.arange(4)*np.pi/2+y*5: n_=np.array([np.cos(a),0,np.sin(a)]); q.pipa('cambuk__besi_gelap',np.array([n_*.028,n_*.040,n_*.052])+[0,y,0],[.0050,.0036,.0006],ns=6)
for n,m in q.hasil().items(): T.tambah(n,(m[0]@Rk.T+q0,m[1]@Rk.T)+tuple(m[2:]))
S=Kaku(); WP,HP=.52,1.08
def SP(u,v): u,v=np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float)); rs=ss((.30-np.abs(u))/.10); return np.stack([u*WP/2*(1-.02*v**2),v*HP/2-.010*u**2*v,-.075*np.abs(u)**1.8+.042*rs*(1-.35*np.clip(v,0,1)**6)],-1)
perisai_papan(S,SP,TK=.014,nu=61,nv=33,tepi='tepi_perisai'); [K.tambah(n,m) for n,m in di_lantai(S,(.425,-.05),64,miring=4).items()]
Z.ikut=dict()
Z.selesai(['celana','sepatu','berlapis','rompi','kerah','sabuk','tudung','helm','pisau','perisai','cambuk'],'perisai',kanan=dict(K=T,grup='cambuk',nama='cambuk',r=.0160,titik=gk.tolist(),poros=pr.tolist(),mata=mt.tolist(),dua_tangan=dict(r=.0160,nama='cambuk_kiri',titik=(gk-pr*.25).tolist(),poros=pr.tolist())))
