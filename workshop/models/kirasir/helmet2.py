"""dua helm pilihan kirasir: 'tutup' (helm tertutup bermuka lancip) dan 'lobster' (zischägge). python3 helmet2.py tutup|lobster"""
import sys; HLM=sys.argv[1]
_s=open('/home/claude/zirah/bengkel/kirasir/helmet.py').read(); _p=lambda a,b:_s[_s.index(a):_s.index(b)]
exec(_p('from alat','# batas batok'))
def kulit(nm,P_,sg=1): m=kisi(P_); s=(m[1]*lu(m[0])).sum()*sg>0; m=m if s else (m[0],-m[1],m[2][:,::-1]); k.tambah(nm,m); return m
if HLM=='tutup':
    a=_p('# batas batok','# jambul'); exec(a[:a.index('def kulit')]+a[a.index("kulit('kabuto_batok__besi'"):])
    j=_p('# jambul','# ---- alat lembar'); j=j.replace('.0185*np.sin','.0300*np.sin').replace('np.linspace(.1415,-.030,26)','np.linspace(.1415,-.075,26)').replace('np.linspace(.050,.1415,16)','np.linspace(.062,.1415,16)'); exec(j)
    exec(_p('# ---- alat lembar','# ---- muka ----'))
    Am=pch([-.150,-.120,-.106,-.090,-.060,-.030,-.004,.010,.022,.040,.060,.075],[.0,.001,.006,.014,.029,.042,.052,.050,.036,.014,.004,.0])
    def Bp(t,y,o=0.,ke=1.): t,y=np.broadcast_arrays(np.asarray(t,float),np.asarray(y,float)); q=Bs(t,y,o); x=np.abs(q[...,0]); q[...,2]+=ke*Am(y)*(np.clip(1-x/.098,0,1)**1.45)*(np.cos(t)>0); return q
    piv=.030; mi=lambda t,a,p:np.clip((np.abs(t)-R_(3))/R_(88),0,1)**p*a
    # visor: pita dahi dengan celah pandang; tepi bawahnya duduk di dalam pelat muka
    Sv=lambda t,y,o=0.:Bp(t,y,np.asarray(o)+.0024); atas=lambda t:.074-.036*(np.abs(t)/R_(96))**1.6; bv=lambda t:-.0135+mi(t,.0375,1.7)
    tt=np.linspace(-R_(90),R_(90),121); Pv=np.concatenate([np.c_[tt,bv(tt)],np.c_[tt[::-1],atas(tt[::-1])]])
    def celah(s): t=np.linspace(R_(5),R_(56),22); c=.0035+mi(t,.0165,1.6); hh=.0042*np.clip(np.minimum((t-R_(5))/R_(5),(R_(56)-t)/R_(9))+.25,0,1)**.6; return np.concatenate([np.c_[s*t,c+hh],np.c_[s*t[::-1],(c-hh)[::-1]]])
    E=lubang('kabuto_visor',Pv,[celah(1),celah(-1)],Sv,.0062); p=Sv(E[0][0],E[0][1],.0010); k.pipa('kabuto_visor__tepi',renggang(p,.0034,True),.0011,True,6)
    for e in E[1:]: k.pipa('kabuto_visor__tepi',renggang(Sv(e[0],e[1],.0012),.003,True),.0010,True,6)
    q=Sv(0*np.linspace(.016,.066,30),np.linspace(.016,.066,30),.0021); k.pipa('kabuto_visor__tepi',q,.0013,False,6)
    # sekat gelap di ruang haluan supaya celah kiri dan kanan tidak saling tembus pandang
    yy=np.linspace(-.095,.040,28); zz_=Bp(0*yy,yy,-.0006)[:,2]; G_=np.stack([np.stack([0*yy,yy,.080+(zz_-.080)*u],1) for u in np.linspace(0,1,5)],1)
    for sg in(1,-1): m=kisi(G_+[.0004*sg,0,0]); k.tambah('kabuto_muka__gelap',m if m[1][:,0].sum()*sg>0 else (m[0],-m[1],m[2][:,::-1]))
    # pelat muka atas: lancip seperti haluan, dengan dua baris celah napas miring di tiap sisi
    Sm=lambda t,y,o=0.:Bp(t,y,np.asarray(o)+.0048); at=lambda t:-.0060+mi(t,.0320,1.75); bw=lambda t:-.1080+mi(t,.128,1.10)
    Pm=np.concatenate([np.c_[tt,bw(tt)],np.c_[tt[::-1],at(tt[::-1])]]); L_=[]
    for s in(1,-1):
        for r,(y0,n,t0) in enumerate(((-.030,5,16),(-.056,4,14))):
            for i in range(n):
                tc=R_(t0+8.0*i); yc=y0+.0035*i+(.0015*i if r else 0); a=np.linspace(0,2*np.pi,18,endpoint=False); u=.0088*np.sign(np.cos(a))*np.abs(np.cos(a))**.7; v_=.0021*np.sign(np.sin(a))*np.abs(np.sin(a))**.7; g=R_(-52); L_.append(np.c_[s*(tc+(u*np.cos(g)-v_*np.sin(g))/.128),yc+u*np.sin(g)+v_*np.cos(g)])
    E=lubang('kabuto_muka',Pm,L_,Sm,.0062); p=Sm(E[0][0],E[0][1],.0010); k.pipa('kabuto_muka__tepi',renggang(p,.0034,True),.0010,True,6)
    pilin(k,'kabuto_muka__tepi',Sm(np.linspace(-R_(84),R_(84),260),at(np.linspace(-R_(84),R_(84),260)),.0020),.0021,False,.0017,.0062)
    for e in E[1:]: k.pipa('kabuto_muka__tepi',renggang(Sm(e[0],e[1],.0012),.004,True),.0006,True,4)
    q=Sm(0*np.linspace(-.100,-.010,30),np.linspace(-.100,-.010,30),.0021); k.pipa('kabuto_muka__tepi',q,.0014,False,6)
    # dagu bawah dan kerah
    Sd_=lambda t,y,o=0.:Bp(t,y,np.asarray(o)+.0004); t2=np.linspace(-R_(97),R_(97),101); atd=lambda t:np.minimum(-.086+mi(t,.118,1.12),.030); Pd=np.concatenate([np.c_[t2,0*t2-.134],np.c_[t2[::-1],atd(t2[::-1])]]); Ed=lubang('kabuto_dagu',Pd,[],Sd_,.0075); k.pipa('kabuto_dagu__tepi',renggang(Sd_(Ed[0][0],Ed[0][1],.0010),.004,True),.0010,True,5)
    exec(_p('# ---- poros','# ---- alis').replace("'kabuto_alis',.0046","'kabuto_visor',.0016"))
    exec(_p('# ---- kerah depan','# ---- lapik').replace("k.bola('kabuto_kait__tepi'","k.bola('kabuto_kait__tepi'"))
    # tongkat pengangkat visor di kanan pemakai
    c=Sv(np.array(-R_(30)),np.array(-.0045),.0045); n=u_(Sv(np.array(-R_(30)),np.array(-.0045),.012)-c); k.pipa('kabuto_visor__tepi',np.stack([c-n*.002,c+n*.010,c+n*.013+[0,-.005,0],c+n*.013+[0,-.020,0]]),.0021,False,7); k.bola('kabuto_visor__tepi',c+n*.013+[0,-.023,0],.0040)
    exec(_p('# ---- lapik','[print'))
    TAHAP={'kabuto_kait':(1,[-.10,-.02,.05]),'kabuto_visor':(2,[0,.060,.17]),'kabuto_muka':(3,[0,-.015,.19]),'kabuto_dagu':(4,[0,-.115,.10]),'kabuto_poros':(4,[0,0,0]),'kabuto_batok':(5,[0,.13,-.02]),'kabuto_lapik':(5,[0,0,0])}
else:
    exec(_p('# ---- alat lembar','# ---- muka ----')); y0,yt=.0235,.1530; R0=np.array([.1105,.1340,.1210]); FL=18
    def So(t,b,o=0.):   # batok bundar beralur: b 0 di pinggir, 1 di puncak
        t,b=np.broadcast_arrays(np.asarray(t,float),np.asarray(b,float)); a=b*np.pi/2; c=np.cos(a)**.92; h=np.sin(a); z=np.where(np.cos(t)>0,R0[1],R0[2]); r=1/((np.abs(np.sin(t))/R0[0])**2.06+(np.abs(np.cos(t))/z)**2.06)**(1/2.06); al=(np.abs(np.cos(t*FL/2))**9*.0024-.0004)*sm((b-.09)/.10)*sm((.93-b)/.12); r=(r+al)*c
        q=np.stack([r*np.sin(t),y0+(yt-y0)*h,-.004+r*np.cos(t)],-1); nn=u_(np.stack([np.sin(t)*c,.95*h+1e-9,np.cos(t)*c],-1)); return q+nn*np.asarray(o,float)[...,None] if np.ndim(o) else q+nn*o
    lp=lambda p:p-np.array([0,.03,-.004]); td=np.linspace(-np.pi,np.pi,FL*10+1); bb=np.r_[0,np.linspace(.05,.985,15)]
    T_,B_=np.meshgrid(td,bb,indexing='ij'); m=kisi(So(T_,B_)); 
    def arah(m,sg=1): s=(m[1]*lp(m[0])).sum()*sg>0; return m if s else (m[0],-m[1],m[2][:,::-1])
    k.tambah('kabuto_batok__besi',arah(m)); td2=np.linspace(-np.pi,np.pi,49); T_,B_=np.meshgrid(td2,np.linspace(0,.985,9),indexing='ij'); k.tambah('kabuto_batok__dalam',arah(kisi(So(T_,B_,-.0026)),-1))
    for i in range(FL): t=2*np.pi*i/FL; k.pipa('kabuto_batok__tepi',So(np.full(14,t),np.linspace(.13,.90,14),.0002),.0009,False,5)
    # puncak: cakram bergerigi dan kancup kecil
    c=np.array([0,yt-.0010,-.004]); a=np.linspace(0,2*np.pi,73); rr=np.array([.0225,.0215,.010,.0045,.0040,.0085,.0095,.0060,.0022,.0004]); hh=np.array([-.0030,.0002,.0022,.0040,.0080,.0120,.0170,.0260,.0330,.0345]); ge=np.r_[1,1,np.zeros(8)]*.0012; G_=np.stack([np.stack([(r+g*np.cos(12*a)+(.0009*np.cos(6*a) if 5<=i<=7 else 0))*np.sin(a),0*a+h,(r+g*np.cos(12*a)+(.0009*np.cos(6*a) if 5<=i<=7 else 0))*np.cos(a)],-1)+c for i,(r,h,g) in enumerate(zip(rr,hh,ge))],1); m=kisi(G_); k.tambah('kabuto_batok__tepi',arah(m))
    # pita di pangkal batok
    def Spt(a,b): t=np.asarray(a,float); y=y0-.004+.0150*np.asarray(b,float); t,y=np.broadcast_arrays(t,y); q=So(t,0*t,.0016); q[...,1]=y; return q
    lt=lambda p:p*[1,0,1]+[0,0,.004]; pelat(k,'kabuto_pinggir__besi',Spt,np.linspace(-np.pi,np.pi,73),np.linspace(0,1,3),0.,.0016,lt,'cd',.0010,'kabuto_pinggir__tepi')
    for i in range(16): t=(i+.5)*2*np.pi/16; paku(k,'kabuto_pinggir__kuningan',Spt,[t],[.52],.0018,lt,.0036)
    # pinggir topi (peneduh mata)
    TB=R_(84)
    def Sb(a,b):
        t=np.asarray(a,float)*TB; b=np.asarray(b,float); t,b=np.broadcast_arrays(t,b); q=So(t,0*t,.0012); w=np.clip(1-(np.abs(t)/TB)**2.6,0,1)**.75; L=.0030+.0480*w; d=u_(np.stack([np.sin(t)*.62,0*t-.13,np.cos(t)*.95+.10],-1)); q=q+d*(L*b)[...,None]; q[...,1]=y0-.0030-.0085*b*w-.0030*(1-w)*b; return q
    ls=lambda p:np.broadcast_to([0,1.,0],np.shape(p)); pelat(k,'kabuto_pinggir__besi',Sb,np.linspace(-1,1,61),np.linspace(0,1,6),0.,.0018,ls,'',.001); U_,V_=np.meshgrid(np.linspace(-1,1,61),np.linspace(0,1,6),indexing='ij'); m=kisi(Sb(U_,V_)-[0,.0006,0]); s=(m[1][:,1]).sum()<0; k.tambah('kabuto_pinggir__dalam',m if s else (m[0],-m[1],m[2][:,::-1]))
    pilin(k,'kabuto_pinggir__tepi',Sb(np.linspace(-1,1,260),np.ones(260))+[0,.0008,0],.0022,False,.0017,.0062)
    # batang hidung: geser di celah pinggir, dikunci sekrup, dengan pelat hias berlubang di atas
    zf=.1340-.004; yb=np.array([.098,.070,.045,.022,.005,-.020,-.045,-.066,-.078]); zb=np.array([.1370,.1390,.1420,.1455,.1475,.1480,.1450,.1385,.1330])-.0025; pb=Cs(np.arange(9),np.c_[0*yb,yb,zb])(np.linspace(0,8,60)); wb=np.interp(np.linspace(0,8,60),[0,2,5,7,8],[.0060,.0064,.0070,.0062,.0050])
    G_=[]; tb_=u_(np.gradient(pb,axis=0)); nb=np.stack([0*tb_[:,0],-tb_[:,2],tb_[:,1]],1); nb=nb*np.sign(nb[:,2:3])
    for x,h in((-1,.0),(-.75,.0016),(0,.0026),(.75,.0016),(1,.0),(.75,-.0014),(-.75,-.0014),(-1,.0)): G_.append(pb+np.c_[wb*x,0*wb,0*wb]+nb*h)
    G_=np.stack(G_,1); m=kisi(G_); cc=np.repeat(pb,8,0); m=m if ((m[0]-cc)*m[1]).sum()>0 else (m[0],-m[1],m[2][:,::-1]); k.tambah('kabuto_hidung__besi',m); k.bola('kabuto_hidung__tepi',pb[-1]+[0,-.0035,0],.0048)
    from matplotlib.path import Path
    a=np.linspace(0,2*np.pi,60,endpoint=False); ro=.0165+.0022*np.cos(12*a); O_=np.c_[ro*np.sin(a),.0165+ro*np.cos(a)]; O_=np.concatenate([O_[np.abs(a-np.pi)>.35]]); H_=[np.c_[(.0042+.0044*(i%2==0))*0+(.0092 if 0 else 1)*np.array([(.0088 if j%2==0 else .0040)*np.sin(j*np.pi/5) for j in range(10)]),.0165+np.array([(.0088 if j%2==0 else .0040)*np.cos(j*np.pi/5) for j in range(10)])] for i in range(1)]
    X_,Y_=np.meshgrid(np.arange(-.02,.02,.0017),np.arange(-.004,.036,.0015)); X_[1::2]+=.00085; q=np.c_[X_.ravel(),Y_.ravel()]; ok=Path(O_).contains_points(q)&~Path(H_[0]).contains_points(q); al=np.concatenate([O_,rata(np.c_[H_[0],0*H_[0][:,0]],.0016,True)[:,:2]]); q=q[ok]; q=q[cKDTree(al).query(q)[0]>.0008]; q=np.concatenate([al,q]); D_=Delaunay(q); cz=q[D_.simplices].mean(1); F_1=D_.simplices[Path(O_).contains_points(cz)&~Path(H_[0]).contains_points(cz)]
    o=pb[0]+[0,-.004,.0]; ex=np.array([1.,0,0]); ey=-tb_[0]; ez=nb[0]
    for sg in(1,-1):
        V=o+q[:,:1]*ex+q[:,1:]*ey+ez*.0009*sg; f=F_1.copy(); fn=np.cross(V[f[:,1]]-V[f[:,0]],V[f[:,2]]-V[f[:,0]]); b=(fn@ez)*sg<0; f[b]=f[b][:,::-1]; k.tambah('kabuto_hidung__besi',(V,np.tile(ez*sg,(len(V),1)),f))
    for P_ in(O_,H_[0]): k.pipa('kabuto_hidung__tepi',o+P_[:,:1]*ex+P_[:,1:]*ey,.0009,True,5)
    # penjepit dan sekrup
    i=int(np.argmin(abs(pb[:,1]-.038))); c=pb[i]; 
    for s in(1,-1): k.pipa('kabuto_hidung__tepi',np.stack([[s*.019,.0335,zf-.0005],[s*.0105,.0345,zf+.003],[s*.0095,.0365,c[2]+.004]]),.0024,False,6); kepala(k,'kabuto_hidung__kuningan',np.array([s*.019,.0335,zf+.0008]),np.array([s*.15,0,1.]),.0036)
    k.pipa('kabuto_hidung__tepi',np.array([[-.0095,.0365,c[2]+.004],[0,.0370,c[2]+.0056],[.0095,.0365,c[2]+.004]]),.0024,False,6); kepala(k,'kabuto_hidung__tepi',np.array([0,.0370,c[2]+.0070]),np.array([0,0,1.]),.0050,.7,12); k.pipa('kabuto_hidung__tepi',np.array([[-.0070,.0370,c[2]+.0125],[.0070,.0370,c[2]+.0125]]),.0019,False,6)
    # pelat telinga berlubang dan tali dagu
    Sc=lambda t,y,o=0.:Bs(t,np.asarray(y)*1.,np.asarray(o)+.0025)
    for s in(1,-1):
        tl=np.array([[62,.0215],[106,.0215],[107,-.012],[103,-.030],[96,-.044],[88,-.060],[80,-.078],[74,-.086],[69,-.083],[68,-.066],[66,-.046],[60,-.030],[58,-.010]],float); tl=Cs(np.arange(14),np.r_[tl,tl[:1]])(np.concatenate([[0],np.linspace(1,12.9,44)])); tl[:,1]=np.minimum(tl[:,1],.0215); P_=np.c_[s*R_(tl[:,0]),tl[:,1]]
        cx,cy=s*R_(83.),-.010; L_=[]; a=np.linspace(0,2*np.pi,12,endpoint=False); L_.append(np.c_[cx+.0036*np.cos(a)/.11,cy+.0036*np.sin(a)])
        for i in range(6): th=i*np.pi/3+np.pi/6; L_.append(np.c_[cx+(.0118*np.cos(th)+.0040*np.cos(a))/.11,cy+.0118*np.sin(th)+.0040*np.sin(a)])
        E=lubang('kabuto_telinga',P_,L_,Sc,.0062); k.pipa('kabuto_telinga__tepi',renggang(Sc(E[0][0],E[0][1],.0010),.0034,True),.0011,True,6)
        for e in E[1:]: k.pipa('kabuto_telinga__tepi',renggang(Sc(e[0],e[1],.0014),.003,True),.0006,True,4)
        for i in np.linspace(3,len(P_)-3,9).astype(int): u=P_[i]+(np.array([cx,-.030])-P_[i])*.13; kepala(k,'kabuto_telinga__kuningan',Sc(np.array(u[0]),np.array(u[1]),.0018),u_(Sc(np.array(u[0]),np.array(u[1]),.01)-Sc(np.array(u[0]),np.array(u[1]),0.)),.0028)
    hk=trimesh.Trimesh(v,Fb,process=False); tk_=np.linspace(-1,1,41); 
    p=Bs(tk_*R_(71),-.078-.040*(1-np.abs(tk_)**2.4),-.0010); p[:,2]-=.004*(1-tk_**2); T3=cKDTree(titik_permukaan(v,Fb[(v[Fb][:,:,1].min(1)>-.22)],.0015)); pts=titik_permukaan(v,Fb[(v[Fb][:,:,1].min(1)>-.22)],.0015)
    pus=np.array([0,-.030,.02]); 
    for _ in range(30):   # rebahkan tali ke dagu
        d_,i_=T3.query(p); e=p-pts[i_]; sg=np.sign(((p-pus)*(pts[i_]-pus)).sum(1)/np.linalg.norm(pts[i_]-pus,axis=1)-np.linalg.norm(pts[i_]-pus,axis=1)); g=sg*d_; ar=u_(p-pus); p2=p+ar*(np.clip(.0030-g,-.0025,.004))[:,None]*.6; p2[0],p2[-1]=p[0],p[-1]; p2[1:-1]=(p2[1:-1]*2+p2[:-2]+p2[2:])/4; p=p2
    n_=u_(p-pus); tali(k,'kabuto_telinga__tali',p,n_,.0110,.0024); print('tali dagu mm',(T3.query(p)[0].min()*1000).round(1),(T3.query(p)[0].max()*1000).round(1),p[20].round(3))
    # ekor lobster: lima bilah bertumpuk, melebar ke belakang
    TE=R_(82); NL=5
    def Se(a,q,o=0.):  # a -1..1 dari kiri ke kanan lewat belakang; q 0 atas .. 1 bawah
        t=np.pi+np.asarray(a,float)*TE; q=np.clip(np.asarray(q,float),0,None); t,q=np.broadcast_arrays(t,q); d=So(t,0*t,0.); rh=u_(np.stack([np.sin(t)*.80,0*t,np.cos(t)*1.05],-1)); bl=np.clip(-np.cos(t),0,1); L=.0010+(.016+.060*bl)*q**1.18; p=d+rh*(L+np.asarray(o,float))[...,None]; tr=.090+.044*bl; p[...,1]=y0+.0010-tr*q; p[...,2]-=.0045*np.exp(-(np.abs(p[...,0])/.012))*sm(q/.12); return p
    ld=lambda p:np.stack([p[...,0],0*p[...,1]+.05,p[...,2]+.02],-1); aa=np.linspace(-1,1,53)
    for i in range(NL):
        qa,qb=max(i/NL-.030,0.),(i+1)/NL; S=lambda a,b,i=i,qa=qa,qb=qb:Se(a,qa+(qb-qa)*np.asarray(b,float),.0004+.0024*np.asarray(b,float)-.0009*(NL-1-i)*0); pelat(k,'kabuto_ekor__besi',S,aa,np.linspace(0,1,4),0.,.0017,ld,'d' if i<NL-1 else '',.0009,'kabuto_ekor__tepi')
        for s in(1,-1): paku(k,'kabuto_ekor__kuningan',S,[s*.93],[.55],.0017,ld,.0032)
        if i==NL-1:
            pilin(k,'kabuto_ekor__tepi',S(np.linspace(-1,1,260),np.ones(260))+[0,.0010,0],.0023,False,.0018,.0066); paku(k,'kabuto_ekor__kuningan',S,np.linspace(-.8,.8,9),np.full(9,.72),.0017,ld,.0032)
    U_,V_=np.meshgrid(np.linspace(-.985,.985,49),np.linspace(.02,.985,10),indexing='ij'); m=kisi(Se(U_,V_,-.0016)); s=(m[1]*ld(m[0])).sum()<0; k.tambah('kabuto_ekor__kulit',m if s else (m[0],-m[1],m[2][:,::-1]))
    # lapik kulit di dalam batok
    T_,B_=np.meshgrid(td2,np.linspace(.0,.97,10),indexing='ij'); jh=.0018*np.abs(np.sin(T_*8)); 
    for o,sg in((-.0034,1),(-.0095,-1)): k.tambah('kabuto_lapik__wolgelap',arah(kisi(So(T_,B_,o+(jh if sg<0 else 0))),sg))
    k.pipa('kabuto_lapik__wolgelap',renggang(So(td2,0*td2,-.0062),.005),.0036,True,6)
    TAHAP={'kabuto_hidung':(1,[-.10,.010,.15]),'kabuto_telinga':(2,[0,-.105,.02]),'kabuto_ekor':(3,[0,-.045,-.16]),'kabuto_pinggir':(4,[0,-.045,.07]),'kabuto_batok':(5,[0,.10,-.01]),'kabuto_lapik':(5,[0,0,0])}
[print('NaN',n,i) for n,L in k.Z.items() for i,m in enumerate(L) if not np.isfinite(m[0]).all()]
Z=simpan('helm_'+HLM,k)
hd=trimesh.Trimesh(v,Fb,process=False); V=np.concatenate([m[0] for n,m in Z.items() if 'tali' not in n and 'lapik' not in n]); T3=cKDTree(titik_permukaan(v,Fb[(v[Fb][:,:,1].min(1)>-.2)],.004)); print('jarak ke kepala mm',(T3.query(V[::5])[0].min()*1000).round(1))
bw=[m[:3] for f in('gorget','badan','punggung','bahu') for m in muat(f)[0].values()]; Bz=benda(bw,(-.20,-.30,-.24),(.20,-.05,.20),.0025); kr=np.concatenate([m[0] for n,m in Z.items()]); kr=kr[kr[:,1]<-.06]; d=Bz(kr); print('ke zirah mm',(d.min()*1000).round(1),kr[d.argmin()].round(3),'yang tembus',(d<0).sum(),len(d)); print('batas',V.min(0).round(3),V.max(0).round(3))
# ---- ekspor untuk situs ----
import base64
b64=lambda x:base64.b64encode(x.tobytes()).decode(); Jn={}
for n,m in Z.items():
    P=np.asarray(m[0]); N1=u_(np.asarray(m[1])+1e-12); f=np.asarray(m[2]); 
    for j,idx in enumerate(range(0,1)):
        assert len(P)<65536,(n,len(P)); x=TAHAP[n.split('__')[0]]; Jn[n]=dict(p=b64(np.round(P*32000).astype('<i2')),n=b64(np.c_[np.round(N1*127),np.zeros(len(P))].astype('i1')),i=b64(f.reshape(-1).astype('<u2')),x=[x[0],x[1],0,1])
import os; O_='/home/claude/zirah/src/buku/helmets_kirasir/'; os.makedirs(O_,exist_ok=True); open(O_+HLM+'.json','w').write(json.dumps(dict(skala=32000,jala=Jn),separators=(',',':'))); print(HLM,os.path.getsize(O_+HLM+'.json')//1024,'KB')
