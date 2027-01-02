# Helm bertopeng kavaleri. Dijalankan dari roman/kit.py.
def topeng_wajah(H,bahan,y0=-.128,y1=.060,sudut=90.,k=1.,alis=1.,mata=((.0325,-.002),(.0150,.0048)),iris=False,engsel='besi',nm='topeng',tepi=None,jarak=.0070,relief=None,telinga=False,**a):
    """topeng wajah pemuda menurut muka manekin dengan alis, kelopak, hidung, dan bibir yang dipertegas"""
    H.topeng(bahan,y0=y0,y1=y1,sudut=sudut,jarak=jarak,mata=mata,relief=lambda x,y:muka_topeng(x,y,k,alis)+(relief(x,y) if relief else 0),engsel=engsel,tepi=tepi or bahan,nm=nm,nu=a.get('nu',105),nv=a.get('nv',89)); q=H.tahap(nm,12,[0,0,.16]); ex,ey=mata[0]; rx,ry=mata[1]
    M=lambda t,y,o=0.:(lambda t,y,o:(lambda r:np.stack([r*np.sin(t),y,-.010+r*np.cos(t)],-1))(H.ff(np.stack([t,y],-1).reshape(-1,2)).reshape(np.shape(t))+.0016+o))(*KET(t,y,o)); H.Mu=M; az=lambda x,y:np.arcsin(np.clip(x/np.maximum(H.ff(np.array([[np.arcsin(np.clip(x/.10,-1,1)),y]]))[0],.05),-.98,.98))
    if iris:
        for sg in(1,-1): t=az(sg*ex,ey); th=np.linspace(0,2*np.pi,25)[:-1]; r=.0046; c=M(t,ey,-.0010); u=u_(np.array([np.cos(t),0,-np.sin(t)])); H.K.pipa(f'{q}__{bahan}',c+r*np.cos(th)[:,None]*u+r*np.sin(th)[:,None]*np.array([0,1.,0]),.0011,True,ns=5); H.K.pipa(f'{q}__{bahan}',np.array([c+u*rx*.98,c+u*r]),.0009,ns=4); H.K.pipa(f'{q}__{bahan}',np.array([c-u*rx*.98,c-u*r]),.0009,ns=4)
    if telinga:
        for sg in(1,-1):
            t=sg*W(telinga if telinga is not True else 84); e=np.linspace(-2.5,1.9,23); c=M(t,-.006,.0025); u=u_(np.array([np.cos(t),0,-np.sin(t)]))*sg; n_=u_(np.array([np.sin(t),0,np.cos(t)])); P=c+(.0115*np.cos(e))[:,None]*u*1.+(.0230*np.sin(e)*(1-.12*np.sin(e)))[:,None]*np.array([0,1.,0])+n_*.004; H.K.pipa(f'{q}__{bahan}',P,.0036,ns=7); H.K.pipa(f'{q}__{bahan}',c+(.0060*np.cos(e))[:,None]*u+(.0130*np.sin(e))[:,None]*np.array([0,1.,0])+n_*.002,.0026,ns=6); H.K.bola(f'{q}__{bahan}',c+[0,-.022,0]+n_*.003,.0055,(1,1.1,.7),1)
    return M
def ikal_bingkai(H,bahan,kolom=(60,71,82),y0=.052,y1=-.112,n=9,r=.0068,tebal=.0026,nm='topeng',dahi=True,jenis='spiral',dahi_y=(.050,.060),seed=5,t_dahi=56):
    """ikal rambut yang membingkai topeng: spiral rapat (Crosby Garrett) atau ikal S tebal (Straubing)"""
    q=H.tahap(nm,12,[0,0,.16]); M=H.Mu; K=H.K; rg=np.random.default_rng(seed)
    def satu(t,y,arah,skala=1.):
        c=M(t,y,.0015); u=u_(np.array([np.cos(t),0,-np.sin(t)])); n_=u_(np.array([np.sin(t),0,np.cos(t)])); v=np.array([0,1.,0]); R=r*skala
        if jenis=='spiral': e=np.linspace(0,1,24); a=arah*e*4.1*np.pi+rg.uniform(0,.5); rr=R*(1-.86*e); P=c+(rr*np.cos(a))[:,None]*u+(rr*np.sin(a))[:,None]*v+(.0012+.0042*e)[:,None]*n_; K.pipa(f'{q}__{bahan}',P,tebal*skala*np.interp(e,[0,1],[1.,.62]),ns=6)
        else: e=np.linspace(-1,1,15); P=c+(R*.95*np.sin(e*np.pi)*arah)[:,None]*u+(R*1.9*e)[:,None]*v+(.0016+.0032*np.cos(e*np.pi/2))[:,None]*n_; K.pipa(f'{q}__{bahan}',P,tebal*1.5*np.interp(np.abs(e),[0,.7,1],[1,.9,.35]),ns=7); K.pipa(f'{q}__{bahan}',P+u*tebal*1.6+n_*-.0008,tebal*.95*np.interp(np.abs(e),[0,.7,1],[1,.9,.35]),ns=6)
    for sg in(1,-1):
        for j,t in enumerate(kolom):
            for i in range(n): y=y0+(y1-y0)*(i+.5*(j%2))/n; satu(sg*W(t),y,sg*(1 if (i+j)%2 else 1))
    if dahi:
        for j,y in enumerate(dahi_y): m=int(2*t_dahi/(r*2/.105*57.3)); [satu(W(-t_dahi+2*t_dahi*(i+.5*(j%2))/m),y+.004*np.cos(W(-t_dahi+2*t_dahi*i/m)),1 if i<m/2 else -1) for i in range(m+1)]
    return H
def griffin_duduk(K,nm,p,sk=1.,kendi=True):      # griffin kecil duduk menghadap +z, kaki depan kanan di bibir kendi
    G=lambda a,b,c:np.asarray(p,float)+sk*np.array([a,b,c]); P=lambda L,r,ns=9:K.pipa(nm,np.array([G(*q) for q in L]),sk*np.array(r) if np.ndim(r) else sk*r,ns=ns)
    K.bola(nm,G(0,.014,-.014),.0165*sk,(.95,.95,1.15),3); P([(0,.014,-.016),(0,.028,-.006),(0,.042,.004),(0,.052,.008)],[.0140,.0145,.0125,.0095],12); kepala_griffin(K,nm,G(0,.056,.008),[0,-.05,1.],[0,1.,0],sk=.80*sk)
    for s in(1,-1): P([(s*.012,.012,-.016),(s*.016,.016,.004),(s*.013,.004,.012),(s*.012,.002,.022)],[.0085,.0085,.0055,.0045]); 
    P([(.008,.040,.010),(.009,.022,.019),(.009,.004,.022),(.009,.002,.029)],[.0058,.0048,.0040,.0040]); P([(-.008,.040,.010),(-.010,.030,.026),(-.010,.034,.036)],[.0058,.0046,.0038]); P([(0,.008,-.030),(.010,.004,-.040),(.020,.006,-.030),(.026,.010,-.022)],[.0034,.0030,.0030,.0046])
    for s in(1,-1):
        for i in range(6): e=np.linspace(0,1,7); K.pipa(nm,np.stack([p[0]+sk*s*(.009+(.016+.005*i)*e),p[1]+sk*(.040+(.040-.0065*i)*np.sin(e*1.6)),p[2]+sk*(.000-(.010+.003*i)*e)],1),sk*np.array([.0035,.0048,.0050,.0046,.0038,.0028,.0006]),ns=6)
    if kendi: bubut(K,nm,sk*np.array([0,.001,.004,.014,.022,.026,.030,.0305]),sk*np.array([.0005,.0055,.0050,.0098,.0078,.0045,.0068,.0005]),14,T=G(-.010,0,.036))
