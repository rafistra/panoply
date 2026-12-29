# bagian kaku pemanah silang -> panah_kaku.npy, placement.json
from helpers import *; import blade as bilah,crossbow as silang
D={}; [D.update(muat_lapis(f'kain_{x}.npy')) for x in'abc']; k=Kaku(); T0=time.time()
def benda_(nm,L,h,lo,hi):
    f=f'/tmp/panah_B_{nm}.npz'; tg=max(os.path.getmtime(f'kain_{x}.npy') for x in'abc'); tg=max(tg,1766660000*0)
    if os.path.exists(f) and os.path.getmtime(f)>tg: q=np.load(f); B=Benda.__new__(Benda); B.g=Grid(q['lo'],q['hi'],h); B.d=q['d']; return B
    with antre(): B=Benda(L,h,lo,hi)
    np.savez(f,d=B.d,lo=np.array(lo),hi=np.array(hi)); return B
def lgn(n): m=D[n]; b_=bobot_untuk(n,m,'lengan')[:,0]; return potong(m,(b_[m[2]].min(1)>.80)&(m[0][m[2]].mean(1)[:,1]<-.30))
B=benda_('badan',[lgn('aketon__lapis'),lgn('aketon__bis'),D['hose__wol']],.004,(-.40,-1.25,-.36),(.40,-.30,.32)); print('B',time.time()-T0)
Bk=benda_('kepala',[D['tudung__wol'],D['tudung__bis'],D['coif__linen'],MANEKIN['manekin']],.003,(-.21,-.26,-.24),(.21,.20,.22)); print('Bk',time.time()-T0,flush=True)
# ================= topi besi bertepi lebar (chapel de fer): empat lempeng, pita silang, tepi terpisah =================
X0,Zd,Zb,CZ,Y0,HK=.0925,.1130,.1270,-.004,.036,.118; pn,qn=2.15,2.05
zr=lambda th:np.where(np.cos(th)>0,Zd,Zb)
def Db(th,v,tb=0.):                                   # v: 0 di bibir, 1 di puncak
    th,v=np.broadcast_arrays(np.asarray(th,float),np.asarray(v,float)); a=np.clip(v,0,1)*np.pi/2; r=np.cos(a)**(2/pn); h=np.sin(a)**(2/qn); s,c=np.sin(th),np.cos(th); return np.stack([(X0+tb)*r*s,Y0+(HK+tb)*h,CZ+(zr(th)+tb)*r*c],-1)
lu=lambda q:q-np.array([0,.05,CZ])
for i in range(4):
    a0=i*np.pi/2; k.lembar('kabuto_mangkuk__baja',lambda U,V,a0=a0:Db(a0+U,V),np.linspace(.02,np.pi/2-.02,20),np.linspace(.0,.985,22),0.,.0016,lu)
def pitaS(az,lb,nm,mat):                               # pita melewati puncak pada bidang az
    def S(U,V):   # U: -1..1 menyusuri busur, V: melintang
        U,V=np.broadcast_arrays(np.asarray(U,float),np.asarray(V,float)); th=np.where(U>0,az,az+np.pi); v=1-np.abs(U); p=Db(th,np.clip(v,0,1)); pr=np.array([np.cos(az),0,-np.sin(az)]); q=p+pr*(V*lb*(1+.35*np.abs(U)**3))[...,None]
        for _ in range(4):
            x,z=q[...,0]/X0,(q[...,2]-CZ)/np.where(q[...,2]>CZ,Zd,Zb); h=np.clip((q[...,1]-Y0)/HK,0,1.2); rr=np.sqrt(x*x+z*z); F=(rr**pn+h**qn)-1; G_=np.stack([pn*rr**(pn-2)*x/X0,qn*h**(qn-1)/HK,pn*rr**(pn-2)*z/np.where(q[...,2]>CZ,Zd,Zb)],-1); q=q-G_*(F/np.maximum((G_**2).sum(-1),1e-9))[...,None]
        return q
    us=np.sort(np.concatenate([np.linspace(-1,1,45),[-.02,.02]])); k.lembar(f'{nm}__{mat}',S,us,np.linspace(-1,1,5),.0016,.0015,lu); return S
Ss=[pitaS(0,.0145,'kabuto_pita','besi'),pitaS(np.pi/2,.0145,'kabuto_pita','besi')]
for S in Ss:
    for u0 in np.linspace(-.90,.90,14):
        for v0 in(-.62,.62): p=S(np.array(u0),np.array(v0)); n=u_(normal(S,np.array(u0),np.array(v0))); n=n if n@lu(p)>0 else -n; k.bola('kabuto_pita__besi',p+n*.0032,.0026,(1,1,1))
k.isi('kabuto_pita__besi',pindah(putar_bubut(np.array([0,.0035,.0065,.0085,.0150,.0160]),np.array([.0095,.0088,.0062,.0030,.0012,-.0006]),20),np.eye(3),(0,Y0+HK+.0030,CZ)))   # kancing di puncak
# pita bibir dan tepi lebar menurun
th_=np.linspace(0,2*np.pi,97); k.lembar('kabuto_tepi__besi',lambda U,V:Db(U,.0)+np.stack([0*U,.0215*V,0*U],-1)*1.+(Db(U,.20*V)-Db(U,0*V))*np.array([1,0,1.]),th_,np.linspace(-.12,1,5),.0032,.0015,lu)
lb_=lambda th:.056+.006*np.cos(2*th)
def Tp(U,V): V=np.clip(np.asarray(V,float),0,None); r=.0045+lb_(U)*V; e=np.stack([np.sin(U),0*U,np.cos(U)*1.06],-1); return Db(U,0.)*1.+e*r[...,None]+np.stack([0*U,.0005-.0345*V**1.12-.004*V*np.cos(2*U),0*U],-1)
k.lembar('kabuto_tepi__baja',Tp,th_,np.linspace(0,1,11),-.0008,.0016,lambda q:q*0+[0,1.,0]); q=Tp(th_[:-1],np.ones(96)); k.pipa('kabuto_tepi__baja',q,.0026,True,8)
for t in np.linspace(0,2*np.pi,25)[:-1]+.13: p=Db(t,.0)+[0,.0105,0]; e=np.array([np.sin(t),0,np.cos(t)]); k.bola('kabuto_tepi__besi',p+e*.0043,.0026,(1,1,1))
# lapisan dalam: pita kulit dipaku dan kantong linen berisi
k.lembar('kabuto_dalam__kulit',lambda U,V:Db(U,.0,-.0022)+np.stack([0*U,-.004+.028*V,0*U],-1)+(Db(U,.24*np.clip(V,0,1),-.0022)-Db(U,0*V,-.0022))*np.array([1,0,1.]),th_,np.linspace(0,1,4),-.0016,.0014,lu)
def Dl(U,V): p=Db(U,.14+.80*V,-.0050); g_=np.abs(np.sin(U*4))**.6; return p*1.+(p-np.array([0,.06,CZ]))*(-.03-.07*(V**2)[...,None])+(p-np.array([0,.06,CZ]))*(.03*(g_*np.sin(np.pi*np.clip(V,0,1))))[...,None]
k.lembar('kabuto_dalam__linen',Dl,np.linspace(0,2*np.pi,65),np.linspace(0,1,14),-.0010,.0016,lu)
# tali dagu: dari pita kulit di dalam topi, turun di depan telinga, bertemu di bawah dagu
def talidagu():
    kp=Db(np.array([np.pi/2-.16]),np.zeros(1),-.0050)[0]; Pt=[kp+[0,.012,0],[.0895,.018,.018],[.0865,-.02,.024],[.084,-.062,.036],[.073,-.112,.058],[.040,-.146,.082],[0,-.156,.090]]; Pt+= [np.array(q)*[-1,1,1] for q in Pt[:-1][::-1]]
    p=Cs(np.arange(len(Pt)),np.array(Pt,float))(np.linspace(0,len(Pt)-1,90)); w=np.clip(np.minimum(np.arange(90),np.arange(90)[::-1])/10-.35,0,1)[:,None]
    for _ in range(40):
        d=Bk.at(p); p=p+Bk.grad(p)*(.0024-d)[:,None]*np.where(d[:,None]<.0024,1,w)*.7; p[1:-1]=.5*p[1:-1]+.25*(p[2:]+p[:-2]); p[0],p[-1]=Pt[0],Pt[-1]
    d=Bk.at(p); p[4:-4]+=(Bk.grad(p)*np.clip(.0022-d,0,.01)[:,None])[4:-4]; n=u_(np.where((d<.03)[:,None],Bk.grad(p),p*[1,0,0])); k.tambah('kabuto_dagu__kulit',pita_(p,np.cross(np.gradient(p,axis=0),n),.0026,.0065)); j=22; t=u_(p[j+1]-p[j-1]); gesper(k,'kabuto_dagu__besi',p[j]+n[j]*.0026,n[j],t,.0088,.0075,.0014); j2=30; print('dagu mm',(d[8:-8].min()*1000).round(1),(d[8:-8].max()*1000).round(1))
talidagu()
# ================= tali pengikat kaus kaki ke celana dalam =================
Bp=benda_('pinggul',[D['hose__wol'],MANEKIN['braies'],MANEKIN['manekin']],.003,(-.26,-.90,-.22),(.26,-.58,.22))
def tali_hose():
    yt=-.652; th=np.linspace(0,2*np.pi,150,endpoint=False); y=yt+0*th; r_=N.gaussian_filter1d(jari2(Bp,th,y,r0=.21),1.5,mode='wrap')+.0014; ring=np.stack([r_*np.sin(th),y,-.01+r_*np.cos(th)],1); k.pipa('talihose__tali',ring,.0021,True,7)
    for sg in(1,-1):
        for dx in(-.007,.007):
            xa=sg*(.118+dx); a=[xa,yC-.055+(abs(xa)-.05)*.75-.022]; yy=np.linspace(a[1],yt+.001,26); xx=np.linspace(xa,sg*(.106+dx*.35),26); z=np.linspace(.21,.0,420); P=np.stack([np.repeat(xx[None],420,0),np.repeat(yy[None],420,0),np.repeat(z[:,None],26,1)],-1); f=Bp.at(P)<.0004; zz=z[np.argmax(f,0)]; zz=np.maximum(N.gaussian_filter1d(zz,1.2),zz)+.0011; p=np.stack([xx,yy,zz],1); p[0,2]-=.0035; k.pipa('talihose__tali',p,.0015,ns=6)
            k.bola('talihose__tali',p[1]+[0,-.001,-.0006],.0030,(1,1,.5))
        c=p[-1]*1.; c[0]=sg*.106; c[2]=zz.max()*0+ring[np.argmin(np.linalg.norm(ring[:,:2]-c[:2],axis=1)+(ring[:,2]<0))][2]+.0024; k.bola('talihose__tali',c,.0042,(1.1,.9,.7))
        for s2 in(1,-1):   # simpul pita kecil: dua lingkar dan dua ujung
            t=np.linspace(0,2*np.pi,22); q=np.stack([c[0]+s2*.013*(1-np.cos(t))/2*1.3,c[1]-.004*(1-np.cos(t))/2+.0042*np.sin(t),0*t],1); g_=np.stack([c[0]+s2*np.linspace(0,.010,9),c[1]-np.linspace(0,.024,9),0*np.linspace(0,1,9)],1)
            for q_ in(q,g_):
                P=np.repeat(q_[None],420,0); P[...,2]=z[:,None]; f=Bp.at(P)<.0004; zz=z[np.argmax(f,0)]+.0020; q_[:,2]=np.maximum(N.gaussian_filter1d(zz,1),zz); k.pipa('talihose__tali',q_,.0013,ns=6)
tali_hose()
# ================= sabuk dan kait pemegang tali =================
YS=-.572; m,ps,ds=lilit(B,lambda t:YS+.004*np.cos(t),.034,.0036,.0010,170); k.tambah('sabuk__kulit',m)
def di_sabuk(th): i=int(round((th%(2*np.pi))/(2*np.pi)*170))%170; t=u_(ps[(i+1)%170]-ps[i-1]); n=u_(np.cross(t,[0,1.,0])); n=n if n@ds[i]>0 else -n; return ps[i],t,n
c,t,n=di_sabuk(W(20)); gesper(k,'sabuk__besi',c+n*.0044,n,t,.0205,.0140,.0024)
k.tambah('sabuk__kulit',pita_(np.array([di_sabuk(a)[0]+di_sabuk(a)[2]*(.0040+.0004) for a in np.linspace(W(17),W(-14),12)]+[di_sabuk(W(-16))[0]+di_sabuk(W(-16))[2]*.006+[0,-.004,0]]),[0,1,0],.0030,.0145))   # ujung sabuk lewat gesper
for a in(W(-2),W(-9)): c,t,n=di_sabuk(a); k.bola('sabuk__besi',c+n*.0062,.0024)
c,t,n=di_sabuk(W(-40)); ca=c
for dx in(-.011,.011):   # simpai kulit pemegang kait melingkari sabuk
    a=np.linspace(0,2*np.pi,22,endpoint=False); q=c+t*dx+np.cos(a)[:,None]*np.array([0,.0215,0])+np.sin(a)[:,None]*n*.0048+n*.0008; k.tambah('sabuk__kulit',pita_(np.concatenate([q,q[:1]]),t,.0022,.0055,True))
R_=np.stack([t,[0,1,0],n],1); R_[:,1]=np.cross(n,t); R_[:,1]*=np.sign(R_[1,1]); R_[:,0]=np.cross(R_[:,1],R_[:,2]); T_=c+n*.0062+np.array([0,-.018,0])
Pl=np.array([[-.017,.012],[.017,.012],[.015,-.018],[.010,-.030],[-.010,-.030],[-.015,-.018]]); 

def lokal(p): return np.asarray(p,float)@R_.T+T_
dg=float(B.at(lokal([[0,-.03,0]]))[0]); print('jarak pelat kait',round(dg*1000,1))
k.isi('sabuk__besi',pindah(loft(np.array([-.034,-.033,-.012,.013,.014]),0,np.array([.010,.0115,.0165,.0165,.0155]),np.array([.0010,.0016,.0016,.0016,.0010]),20,5),R_,T_))
for x,y in((-.011,.006),(.011,.006),(0,-.006)): k.bola('sabuk__besi',lokal([x,y,.0020]),.0026)
for sg in(1,-1): p=np.array([[sg*.0062,-.026,.0010],[sg*.0070,-.048,.0030],[sg*.0075,-.066,.0085],[sg*.0076,-.075,.0185],[sg*.0074,-.070,.0290],[sg*.0070,-.058,.0335]]); q=Cs(np.arange(6),p)(np.linspace(0,5,26)); k.pipa('sabuk__besi',lokal(q),np.interp(np.linspace(0,1,26),[0,.8,1],[.0034,.0032,.0018]),ns=8)
q=lokal(Cs(np.arange(6),p)(np.linspace(0,5,26))); print('kait ke kain mm',(B.at(q).min()*1000).round(1))
# ================= tabung anak panah di pinggul kanan =================
H=.300; yb=np.linspace(0,H,22); wq=np.interp(yb,[0,.05,.16,H],[.088,.082,.066,.062]); tq=np.interp(yb,[0,.05,.16,H],[.036,.034,.029,.028]); Lq=loft(yb,0,wq,tq,34,2.9); titik=np.concatenate([Lq[0][0][::2]])-[0,H-.03,0]
R,T=tempel(B,titik,W(np.arange(-132,-110,5)),YS-.048,W(np.array([-14,-8,-2])),np.arange(-.10,.34,.06),1,.0025); Tq=T-R@np.array([0,H-.03,0]); G=lambda L:pindah(L,R,Tq)
k.isi('tabung__kulit',G(Lq[:2]+Lq[2:]))
for y0,dw in((.004,.0026),(H-.012,.0028),(.150,.0016)): yy=y0+np.array([-.009,-.008,.008,.009]); k.isi('tabung__tali_kulit',G(loft(yy,0,np.interp(yy,yb,wq)+[.0004,dw,dw,.0004],np.interp(yy,yb,tq)+[.0004,dw,dw,.0004],34,2.9)))
rng=np.random.default_rng(4); titik_=[(x,z) for z in(-.0125,.0085) for x in np.linspace(-.044,.044,6)]
for i,(x,z) in enumerate(titik_): x+=rng.uniform(-.002,.002)+(.007 if i%2 else 0)*(1 if i<11 else 0); p0=np.array([np.clip(x*1.10,-.047,.047),H-.278+rng.uniform(-.008,.008),z]); a_=np.array([-x*.12,1.,.0]); L=Kaku(); silang.anak(L,'q',p0,a_,.330,rng.uniform(0,3)); [k.isi('tabung__'+n.split('__')[1],G(m)) for n,m in L.Z.items() if not n.endswith('sirip')]
for sg in(1,-1):   # dua sangkutan kulit dari sabuk
    a=G([(np.array([[sg*.040,H-.020,-.031]]),np.array([[0,0,1.]]),np.zeros((0,3),int))])[0][0][0]; th=np.arctan2(a[0],a[2]+.01); c,t,n=di_sabuk(th); m_,p,_=tali_di(B,a,c+n*.0028+[0,.010,0],.017,.0028,.0005,18); k.tambah('tabung__tali_kulit',m_)
    a_=np.linspace(0,2*np.pi,22,endpoint=False); q=c+np.cos(a_)[:,None]*np.array([0,.0205,0])+np.sin(a_)[:,None]*n*.0046+n*.0006; k.tambah('tabung__tali_kulit',pita_(np.concatenate([q,q[:1]]),t,.0024,.0085,True)); 
    q=G([(np.array([[sg*.040,H-.012,.0305]]),np.array([[0,0,1.]]),np.zeros((0,3),int))])[0][0][0]
# ================= pedang pendek dan perisai kecil di pinggul kiri =================
P=Kaku(); GP,LB=.050,.560; YB,f=bilah.pedang(P,'pedang',GP,LB,.0235,.62,(.078,.0095,.0088),bilah.hulu_cakram('pedang',.0205)); F,Gz,li,ys=bilah.sarung(P,'sarung',YB,LB,f,tali='tali_kulit',lil=(.028,.130))
HP=P.hasil(); V=np.concatenate([m[0][::9] for n,m in HP.items()]); V=V[V[:,1]<YB+LB*.80]*[1,1,1]-[0,ys,0]
R,T=tempel(B,V,W(np.arange(66,85,6)),YS-.100,W(np.array([18,26,34,42])),np.arange(-.30,.16,.05),-1,.0025); Tp_=T-R@np.array([0,ys,0])
for n,m in HP.items(): k.isi(n,pindah([m],R,Tp_))
dSb=np.array([p for p in ps]); 
for y0,dt in zip(li,(W(-13),W(26))):   # dua gantungan dari sabuk
    for sg in((1,) if y0==li[0] else (1,)):
        a=np.array([0,y0,-Gz(y0)-.0022]); a=R@(np.array([F(y0)*np.sign(R[1,0]),y0,0]))+Tp_; th=np.arctan2(a[0],a[2]+.01)+dt; c,t,n=di_sabuk(th); m_,p,_=tali_di(B,a,c+n*.0028+[0,-.008,0],.015,.0028,.0008,24); k.tambah('sarung__tali_kulit',m_); a_=np.linspace(0,2*np.pi,22,endpoint=False); q=c+np.cos(a_)[:,None]*np.array([0,.0205,0])+np.sin(a_)[:,None]*n*.0046+n*.0006; k.tambah('sarung__tali_kulit',pita_(np.concatenate([q,q[:1]]),t,.0024,.0080,True))
H_=k.hasil(); print({n:len(m[2]) for n,m in H_.items()}); np.save('panah_kaku.npy',np.array(H_,dtype=object),allow_pickle=True)

# perisai kecil (buckler) 27 cm, tergantung pada gagang pedang
P=Kaku(); r=np.array([0,.018,.034,.046,.052,.056,.090,.128,.135]); y=np.array([.050,.0475,.039,.022,.010,.0062,.0030,.0,-.0015])+.0; P.isi('buckler__besi',putar_bubut(r[:6],y[:6],48,teb=.0016)); rr=np.linspace(.054,.135,8); yy=np.interp(rr,r,y); P.isi('buckler__kulit',putar_bubut(rr,yy,64)); P.isi('buckler__kayu',putar_bubut(np.concatenate([[.0530],rr,[.1352]]),np.concatenate([[yy[0]-.0085],yy-.0085,[yy[-1]-.0085]]),64)); a=np.linspace(0,2*np.pi,64,endpoint=False)
P.pipa('buckler__besi',np.stack([.1355*np.cos(a),0*a-.0055,.1355*np.sin(a)],1),.0058,True,10)
for t in a[::8]: P.bola('buckler__besi',np.array([.0530*np.cos(t),.0072,.0530*np.sin(t)]),.0032,(1,.7,1)); P.bola('buckler__besi',np.array([.112*np.cos(t+.3),.0022,.112*np.sin(t+.3)]),.0036,(1,.7,1))
P.isi('buckler__kayu',pindah(loft(np.linspace(-.066,.066,9),0,.0105,.0080,12),np.array([[0,1.,0],[0,0,1.],[1.,0,0]]),(0,-.0080,0)))
off=.0205; RB=np.stack([R[:,0],R[:,2],-R[:,1]],1); TBk=Tp_+R@np.array([0,0,off])
for n,m in P.hasil().items(): k.isi(n,pindah([m],RB,TBk))
a=np.linspace(0,2*np.pi,26,endpoint=False)    # tali pengikat: melingkari pegangan perisai dan gagang pedang
for d in(-.006,.0,.006): q=np.stack([.0165*np.sign(np.cos(a))*abs(np.cos(a))**.8,0*a+d,(off-.004)/2+((off-.004)/2+.0135)*np.sin(a)],1); k.pipa('buckler__tali_kulit',q@R.T+Tp_,.0021,True,6)
H_=k.hasil(); np.save('panah_kaku.npy',np.array(H_,dtype=object),allow_pickle=True); print('total',sum(len(m[2]) for m in H_.values()))
