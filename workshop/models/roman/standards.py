# Panji, terompet, dan kulit hewan. Dijalankan dari roman/kit.py. Semua panji berdiri di sepanjang y; genggaman di y=0, pangkal di `bawah`.
def tiang(T,nm='panji',bawah=-1.10,atas=1.15,r=.0140,kayu='kayu_tombak',logam='besi',palang=-.86):
    bubut(T,f'{nm}__{kayu}',np.linspace(bawah+.09,atas,40),np.full(40,r),16); bubut(T,f'{nm}__{logam}',bawah+np.array([0,.02,.085,.13,.131]),[.0008,.0060,r*1.05,r*1.16,r],14)
    if palang: T.pipa(f'{nm}__{logam}',np.array([[-.060,palang,0],[.060,palang,0]]),.0055,ns=8)      # palang penahan di pangkal
    return bawah
def _cakram_tiang(T,nm,y,r,teb=.010,isi=None,nm2=None,kepala=False):      # phalera di tiang, muka ke +z dan -z
    for sg in(1,-1):
        R=np.array([[1.,0,0],[0,0,1.*sg],[0,1.,0]]); R=np.stack([[1.,0,0],[0,0,1.*sg],np.cross([1.,0,0],[0,0,1.*sg])],1); q=np.array([0,.0005,teb*.5,teb*.9,teb*.55,teb*.45,teb*.95,teb*1.15]); bubut(T,nm,q,np.array([.0003,1.,1.,.90,.80,.45,.30,.0003])*r,36,R=R,T=np.array([0,y,sg*.010])); a=np.linspace(0,2*np.pi,33)[:-1]; T.pipa(nm2 or nm,np.stack([r*.96*np.cos(a),y+r*.96*np.sin(a),0*a+sg*(.010+teb*.6)],1),.0024,True,ns=6)
        if kepala: T.bola(nm2 or nm,[0,y+.004,sg*(.010+teb)],r*.30,(1,1.3,.6),2); T.bola(nm2 or nm,[0,y-.002,sg*(.010+teb+r*.17)],r*.06,(1,1.8,1),1)
def karangan_tiang(T,nm,y,r,daun='emas_sepuh',pita=None,n=16,pj=.042):      # karangan daun melingkari titik di tiang, bidang xy
    a=np.linspace(0,2*np.pi,49)[:-1]; T.pipa(f'{nm}__{daun}',np.stack([r*np.cos(a),y+r*np.sin(a),0*a],1),.0042,True,ns=7)
    for sg in(1,-1):
        for i in range(n):
            t=-np.pi/2+sg*(np.pi*.96)*(i+.4)/n; p=np.array([r*np.cos(t),y+r*np.sin(t),0]); tg=np.array([-np.sin(t),np.cos(t),0])*sg; out=np.array([np.cos(t),np.sin(t),0])
            for z,k in((1,.5),(-1,.5),(0,-.2)): d=u_(tg+out*(.55*z)+[0,0,k*(1 if i%2 else -1)]); e=np.linspace(0,1,6); T.pipa(f'{nm}__{daun}',p+d*(pj*e)[:,None],np.array([.0012,.0046,.0062,.0052,.0030,.0006]),ns=5)
    if pita: [T.isi(f'{nm}__{pita}',[Sj.pita(np.stack([sg*(r*.25+.030*q),y-r-.110*q,.010+.006*np.sin(q*5)],1),np.repeat([[1.,0,0]],9,0),.0016,.010)]) for sg in(1,-1) for q in[np.linspace(0,1,9)]]
def _bentang(T,nm,ya,L,r=.0075,bahan='kayu_tombak',ujung='emas_sepuh'): T.pipa(f'{nm}__{bahan}',np.array([[-L,ya,0],[L,ya,0]]),r,ns=10); [T.bola(f'{nm}__{ujung}',[sg*(L+.006),ya,0],r*1.7,(1.2,1,1),2) for sg in(1,-1)]
def vexillum(T,nm='panji',ya=.98,W_=.50,H_=.50,kain='kain_vexillum',rumbai='emas_benang',z=.020,kayu='kayu_tombak',logam='emas_sepuh',tali='tali_kulit',pj=.055,n=52):
    """kain persegi berumbai yang digantung pada palang, bergambar (bahan 'ubin' dengan uv)"""
    _bentang(T,nm,ya,W_/2+.03,bahan=kayu,ujung=logam); F=lambda u,v:(lambda u,v:np.stack([u*W_/2*(1-.015*(1-v)),ya-.012-(1-v)/2*H_,z+.012*np.sin(u*7+.6)*(1-v)/2+.008*np.sin(u*13)*(1-v)/2+.010*(1-v)/2],-1))(*KET(u,v)); T.lembar(f'{nm}__{kain}',F,np.linspace(-1,1,41),np.linspace(-1,1,25),-.0008,.0016,lambda Q:0*Q+[0,0,1.],uv=lambda u,v:np.stack([(u+1)/2,(1-v)/2],-1))
    for u in np.linspace(-.98,.98,n): p=F(u,-1.); T.pipa(f'{nm}__{rumbai}',np.array([p,p-[0,pj*.5,-.002*np.sin(u*40)],p-[0,pj,0]]),np.array([.0030,.0034,.0026]),ns=5)
    T.pipa(f'{nm}__{rumbai}',F(np.linspace(-1,1,41),0*np.linspace(-1,1,41)-1),.0042,ns=6)
    for u in np.linspace(-.9,.9,9): p=F(u,1.); a=np.linspace(0,2*np.pi,13)[:-1]; T.pipa(f'{nm}__{tali}',np.stack([0*a+p[0],ya+.0095*np.cos(a)-.001,.0095*np.sin(a)+.002],1),.0022,True,ns=5); T.pipa(f'{nm}__{tali}',np.array([[p[0],ya-.004,.011],p+[0,-.006,.002]]),.0022,ns=5)
    return F
def elang(T,nm='panji',y=1.15,sk=1.,bahan='emas_sepuh',petir='emas_sepuh',naik=True,karangan=True,dudukan='perunggu',buka_=1.):
    """elang legiun (aquila): berdiri di atas kilat, sayap terangkat"""
    N_=f'{nm}__{bahan}'; G=lambda a,b,c:np.array([a,b,c],float)*sk+[0,y,0]; bubut(T,f'{nm}__{dudukan}',y+sk*np.array([-.020,-.019,0,.006,.022,.026]),sk*np.array([.016,.026,.030,.042,.042,.020]),4,sisi=2.)
    T.pipa(f'{nm}__{petir}',np.array([G(x,.040,0) for x in np.linspace(-.095,.095,15)]),sk*.011*np.interp(np.linspace(-1,1,15),[-1,-.7,-.3,0,.3,.7,1],[.15,.9,.8,1.15,.8,.9,.15]),ns=8); [T.pipa(f'{nm}__{petir}',np.array([G(sg*.060,.040,0),G(sg*.085,.040+k*.016,0),G(sg*.110,.040+k*.010,0)]),sk*np.array([.004,.0035,.0008]),ns=6) for sg in(1,-1) for k in(1,-1)]
    e=np.linspace(0,1,16); b=Cs(range(6),np.array([G(0,.075,-.075),G(0,.085,-.045),G(0,.118,-.008),G(0,.160,.018),G(0,.196,.026),G(0,.214,.040)]))(e*5); T.pipa(N_,b,sk*np.interp(e,[0,.15,.40,.60,.80,.92,1],[.012,.026,.040,.036,.021,.019,.013]),ns=14); T.bola(N_,G(0,.214,.036),.0205*sk,(.92,.90,1.1),2); T.pipa(N_,np.array([G(0,.215,.052),G(0,.214,.066),G(0,.206,.073),G(0,.198,.072)]),sk*np.array([.0095,.0070,.0042,.0008]),ns=8); [T.bola(f'{nm}__gelap',G(sg*.0155,.219,.046),.0028*sk,(1,1,1),1) for sg in(1,-1)]
    for i in range(5): x=(i-2)*.012; T.pipa(N_,np.array([G(x*.5,.086,-.060),G(x*1.2,.070,-.100),G(x*1.8,.058,-.135)]),sk*np.array([.0060,.0080,.0045]),ns=6)
    for sg in(1,-1):
        T.pipa(N_,np.array([G(sg*.018,.100,0),G(sg*.022,.070,.006),G(sg*.022,.052,.008)]),sk*np.array([.016,.009,.0055]),ns=8); [T.pipa(N_,np.array([G(sg*.022,.054,.008),G(sg*(.022+k*.010),.050,.020),G(sg*(.022+k*.012),.040,.024)]),sk*np.array([.0042,.0036,.0010]),ns=6) for k in(-1,0,1)]
        a0=np.array([.030,.165,-.004]); th=W(62 if naik else 12); pj=np.array([np.cos(th),np.sin(th),-.10]); T.pipa(N_,np.array([G(sg*a0[0],a0[1],a0[2])]+[G(sg*(a0[0]+pj[0]*.115*q),a0[1]+pj[1]*.115*q,a0[2]-.012*q) for q in(.35,.7,1.)]),sk*np.array([.016,.0150,.0120,.0080]),ns=9)
        for j in range(10):      # bulu sayap
            q=j/9; c=np.array([a0[0]+pj[0]*.118*q,a0[1]+pj[1]*.118*q,a0[2]-.012*q]); an=th+W(np.interp(q,[0,1],[-128,-4])) ; l=np.interp(q,[0,.5,1],[.060,.085,.110])*buka_; d=np.array([np.cos(an),np.sin(an),-.12]); T.pipa(N_,np.array([G(sg*(c[0]+d[0]*l*s_),c[1]+d[1]*l*s_,c[2]+d[2]*l*s_-.0015*(j%2)) for s_ in(0,.35,.75,1.)]),sk*np.array([.0060,.0080,.0078,.0018]),ns=6)
    if karangan: a=np.linspace(0,2*np.pi,25)[:-1]; T.pipa(N_,np.array([G(.0+.030*np.cos(t),.226+.004*np.sin(2*t),.030+.030*np.sin(t)) for t in a]),.0038*sk,True,ns=6) if False else None
def tangan_panji(T,nm,y,bahan='emas_sepuh',sk=1.):      # telapak tangan terbuka di puncak signum
    N_=f'{nm}__{bahan}'; bubut(T,N_,y+np.array([-.03,-.029,0,.004]),[.010,.016,.016,.012],14); balok(T,N_,y+sk*np.array([0,.004,.030,.062,.078,.084]),sk*np.array([.014,.019,.022,.030,.032,.026]),sk*np.array([.009,.011,.012,.012,.011,.006]),2.6,nn=16)
    for x,l,a in((-.0240,.058,7),(-.0085,.068,2),(.0080,.064,-3),(.0235,.050,-8)): T.pipa(N_,np.array([[x*sk,y+.076*sk,0],[(x-np.sin(W(a))*l*.5)*sk,y+(.076+l*.5)*sk,0],[(x-np.sin(W(a))*l)*sk,y+(.076+l)*sk,.002]]),sk*np.array([.0082,.0076,.0052]),ns=9)
    T.pipa(N_,np.array([[.024*sk,y+.026*sk,0],[.044*sk,y+.050*sk,.002],[.052*sk,y+.082*sk,.003]]),sk*np.array([.0095,.0088,.0055]),ns=9)
def bulan_panji(T,nm,y,bahan='perunggu_terang',r=.060): a=np.linspace(W(-205),W(25),33); T.pipa(f'{nm}__{bahan}',np.stack([r*np.cos(a),y+r*np.sin(a)+r*.2,0*a],1),.011*np.interp(np.linspace(0,1,33),[0,.5,1],[.10,1,.10]),ns=9)
def papan_nama(T,nm,y,bahan='papan_nama',W_=.30,H_=.075,logam='emas_sepuh'):      # papan bertulis (tabula ansata) bergambar
    F=lambda u,v:(lambda u,v:np.stack([u*W_/2,y+v*H_/2,0*u+.019],-1))(*KET(u,v)); T.lembar(f'{nm}__{bahan}',F,np.linspace(-1,1,9),np.linspace(-1,1,5),-.006,.006,lambda Q:0*Q+[0,0,1.],uv=lambda u,v:np.stack([(u+1)/2,(1-v)/2],-1)); e=np.array([[-1,-1],[1,-1],[1,1],[-1,1]]); q=np.concatenate([e[i]+(e[(i+1)%4]-e[i])*np.linspace(0,1,9)[:-1,None] for i in range(4)]); T.pipa(f'{nm}__{logam}',F(q[:,0],q[:,1])+[0,0,.0006],.0040,True,ns=6); [_keping_ms(T,f'{nm}__{logam}',np.array([(sg*W_/2,y),(sg*(W_/2+.034),y+.026),(sg*(W_/2+.034),y-.026)]),.013,.019,lambda Q:Q,.0006) for sg in(1,-1)]
def potret(T,nm,y,bahan='emas_sepuh',sk=1.,z=.030,daun=None,bingkai=.085,rambut=True):
    """potret kaisar timbul dalam bingkai bundar (imago)"""
    N_=f'{nm}__{bahan}'; G=lambda a,b,c:np.array([a*sk,y+b*sk,z+c*sk]); R=np.stack([[1.,0,0],[0,0,1.],np.cross([1.,0,0],[0,0,1.])],1); r=bingkai*sk; bubut(T,N_,[-.012,-.0118,.000,.006,.004,.0035],[.0003,r,r*1.02,r*.94,r*.86,.0003],40,R=R,T=np.array([0,y,z-.006])); T.bola(N_,G(0,.012,.014),.030*sk,(.82,1.18,.95),3); T.bola(N_,G(0,.004,.044),.0052*sk,(.9,2.1,1.1),2); T.bola(N_,G(0,-.010,.040),.0042*sk,(1.9,.55,.8),2); T.bola(N_,G(0,-.019,.037),.0062*sk,(1.1,.8,.8),2)
    for sg in(1,-1): T.bola(N_,G(sg*.0105,.011,.038),.0036*sk,(1.5,.75,.6),2); T.pipa(N_,np.array([G(sg*.004,.0185,.0415),G(sg*.011,.0205,.0405),G(sg*.018,.0170,.035)]),sk*np.array([.0016,.0019,.0010]),ns=5); T.bola(N_,G(sg*.0250,.008,.012),.0055*sk,(.5,1.3,.8),2)
    T.pipa(N_,np.array([G(0,-.018,.010),G(0,-.040,.008)]),sk*np.array([.0165,.0185]),ns=12); T.bola(N_,G(0,-.058,.004),.030*sk,(1.55,.62,.55),3)
    if rambut: [T.pipa(N_,np.array([G(np.sin(t)*.018,.030+.012*np.cos(t),.026),G(np.sin(t)*.022,.022+.010*np.cos(t),.036),G(np.sin(t)*.022+.004,.014+.012*np.cos(t),.039)]),sk*np.array([.0048,.0044,.0014]),ns=6) for t in np.linspace(-1.5,1.5,9)]
    if daun: [T.pipa(f'{nm}__{daun}',np.array([G(sg*(.002+.0060*i),.040-.0016*i*i*.5,.030-.0030*i),G(sg*(.008+.0062*i),.046-.0018*i*i*.5,.030-.0034*i)]),sk*np.array([.0034,.0006]),ns=5) for sg in(1,-1) for i in range(5)]
def naga(T,nm='panji',y=1.02,logam='perunggu_terang',kain=('kain_merah','kain_putih'),L=1.05,r=.060,gigi='perak',arah=-1,buka_=.55):
    """draco: kepala naga berongga di puncak tiang dengan kantong kain yang berkibar. arah -1: kepala menghadap +x? kepala ke +z, ekor ke -z"""
    N_=f'{nm}__{logam}'; f=np.array([0,.06,1.]); f=u_(f); up=u_(np.array([0,1.,0])-f*f[1]); x=np.array([1.,0,0]); G=lambda a,b,c=0.:np.array([0,y,0])+f*a+up*b+x*c; n=33; t=np.linspace(0,2*np.pi,n)
    def cangkang(a0,a1,F_,m=15,bahan=N_,ujung=True):
        s_=np.linspace(0,1,m); S=np.stack([np.stack([G(a0+(a1-a0)*q,*F_(q,tt)) for tt in t]) for q in s_]); c=S[:,:-1].mean(1,keepdims=True)
        for sg in(1,-1): Q=c+(S-c)*(1. if sg>0 else .955); M=kisi(Q); ok=((Q-c)*M[1].reshape(Q.shape)).sum()*sg>0; T.tambah(bahan,(M[0],M[1],M[2]) if ok else (M[0],-M[1],M[2][:,::-1]))
        return S
    kep=lambda q,tt:(.010*q+r*np.interp(q,[0,.3,.6,1],[.92,1.08,.98,.72])*np.sin(tt)*(1.0),r*np.interp(q,[0,.3,.6,1],[.92,1.05,.85,.62])*np.cos(tt)); cangkang(-.050,.045,kep,11); rg=np.linspace(0,1,13)
    for sg,ja in((1,1),(-1,-1)):      # rahang atas dan bawah
        def rh(q,a): w=r*np.interp(q,[0,.5,.9,1],[.68,.56,.40,.20]); h=r*np.interp(q,[0,.5,.85,1],[.58,.46,.42,.18]); return w*np.cos(a),h*np.sin(a)
        S=np.stack([np.stack([G(.040+.115*q+.0*a,(rh(q,a)[1]*ja*.9)+ja*(.006+buka_*.085*q*(.75 if ja>0 else 1.)),rh(q,a)[0]) for a in np.linspace(0,np.pi,17)]) for q in rg]); c=S.mean(1,keepdims=True)-up*ja*.02
        for s2 in(1,-1): Q=c+(S-c)*(1. if s2>0 else .93); M=kisi(Q); ok=((Q-c)*M[1].reshape(Q.shape)).sum()*s2>0; T.tambah(N_,(M[0],M[1],M[2]) if ok else (M[0],-M[1],M[2][:,::-1]))
        bd=np.concatenate([S[:,0],S[-1],S[::-1,-1]]); T.pipa(N_,bd,.0028,ns=6)
        for i in range(2,12,2):
            for k in(0,-1): p=S[i,k]; T.pipa(f'{nm}__{gigi}',np.array([p,p-up*ja*(.016 if i<9 else .024)+f*.002]),np.array([.0044,.0006]),ns=6)
    for c in(1,-1): T.bola(N_,G(.030,r*.66,c*r*.52),.0135,(1,1,1),2); T.bola(f'{nm}__gelap',G(.040,r*.68,c*r*.60),.0070,(1,1,1),2); T.pipa(N_,np.array([G(.0,r*.80,c*r*.55),G(-.030,r*1.30,c*r*.75),G(-.060,r*1.55,c*r*.80)]),np.array([.010,.0075,.0010]),ns=8)
    for i in range(7): q=i/6; T.pipa(N_,np.array([G(.055-.11*q,r*1.00,0),G(.040-.11*q,r*1.00+.030,0)]),np.array([.0075,.0008]),ns=6)
    T.pipa(f'{nm}__merah_lidah',np.array([G(.040,-.004,0),G(.10,-.010,0),G(.15,.004,0),G(.165,.016,0)]),np.array([.009,.0085,.006,.001]),ns=7); bubut(T,N_,y-r+np.array([-.085,-.083,0,.012]),[.0155,.0190,.0190,.012],16)
    m=72; s_=np.linspace(0,1,m); pu=np.stack([0*s_+.020*np.sin(s_*9)*s_,y-.004-.34*s_**1.7+.045*np.sin(s_*10)*s_,-.045-L*s_*.86],1); tg=u_(np.gradient(pu,axis=0)); xx=np.broadcast_to(x,tg.shape); uu=u_(np.cross(tg,xx)); rr=r*np.interp(s_,[0,.05,.18,.6,.92,1],[.90,1.0,1.18,.80,.34,.10])*(1+.05*np.sin(s_*60)); S=pu[:,None]+(rr[:,None]*np.cos(t))[...,None]*xx[:,None]+(rr[:,None]*np.sin(t)*(1-.18*s_[:,None]))[...,None]*uu[:,None]; k=6
    for j in range(0,m-1,k):
        b=kain[(j//k)%len(kain)]; Q=S[j:j+k+1]; c=pu[j:j+k+1][:,None]
        for sg in(1,-1): Q2=c+(Q-c)*(1. if sg>0 else .97); M=kisi(Q2); ok=((Q2-c)*M[1].reshape(Q2.shape)).sum()*sg>0; T.tambah(f'{nm}__{b}',(M[0],M[1],M[2]) if ok else (M[0],-M[1],M[2][:,::-1]))
    for c,w in((1,.0),(-1,.0)): e=np.linspace(0,1,14); p0=pu[-1]; q=np.stack([c*(.008+.030*e),p0[1]-.16*e+.02*np.sin(e*6),p0[2]-.13*e],1); T.isi(f'{nm}__{kain[0]}',[Sj.pita(q,np.repeat([[1.,0,0]],14,0),.0016,.012)])
    return G
BAHAN.update(emas_benang=_w('#c69a45',.02,.9,.6),kain_merah=_w('#8f2f28',.032,.5,.9),kain_putih=_w('#ddd2b8',.032,.5,.9),merah_lidah=_w('#9a2a22',.03,.4,.8))
def cornu(T,nm='terompet',bahan='perunggu_terang',R=.50,palang='kayu_tombak',kenop='perunggu',r0=.0060,r1=.0150,corong=.060,a0=-196,a1=92,L0=None):
    """terompet melingkar: pipa perunggu hampir satu lingkaran dengan palang kayu. Genggaman di tengah palang (y = arah palang)"""
    a=np.linspace(W(a0),W(a1),110); e=np.linspace(0,1,110); p=np.stack([R*np.sin(a)*0+0*a,R*np.cos(a),R*np.sin(a)],1); r=r0+(r1-r0)*e**1.4+(corong-r1)*np.clip((e-.90)/.10,0,1)**2.6; N_=f'{nm}__{bahan}'; t=u_(np.gradient(p,axis=0)); x=np.array([1.,0,0]); n_=np.cross(t,x); q=np.linspace(0,2*np.pi,17); k=len(a)
    for sg,f in((1,1.),(-1,.90)):
        m0=0 if sg>0 else 96; S=p[m0:,None]+(r[m0:,None]*f*np.cos(q))[...,None]*x+(r[m0:,None]*f*np.sin(q))[...,None]*n_[m0:,None]; M=kisi(S); ok=((S-p[m0:,None])*M[1].reshape(S.shape)).sum()*sg>0; T.tambah(N_,(M[0],M[1],M[2]) if ok else (M[0],-M[1],M[2][:,::-1]))
    T.pipa(N_,p[-1]+(r[-1]*np.cos(q[:-1]))[:,None]*x+(r[-1]*np.sin(q[:-1]))[:,None]*n_[-1],.0034,True,ns=7); bubut(T,N_,[0,.004,.020,.030],[.0150,.0160,.0075,r0],16,R=np.stack([x,t[0],np.cross(x,t[0])],1),T=p[0]-t[0]*.030)
    y=np.array([-R,-R+.030,-R+.060,R-.060,R-.030,R]); T.pipa(f'{nm}__{palang}',np.stack([0*y,y,0*y],1),np.array([.0085,.0125,.0140,.0140,.0125,.0085]),ns=12)      # palang kayu lurus dari sisi ke sisi lingkaran
    for i in(18,40,62,84): T.pipa(f'{nm}__{kenop}',p[i]+(r[i]*1.25*np.cos(q[:-1]))[:,None]*x+(r[i]*1.25*np.sin(q[:-1]))[:,None]*n_[i],.0034,True,ns=6)
    return p
def kulit_hewan(Z,H,jenis='serigala',bahan=None,nm='kulit',hidung='gelap',gading='gading',panjang=-.62,sisir=True,moncong=.075,bahu=.165,mulut_atas=True,mata='gelap',lepas=False):
    """kulit hewan di atas helm: kepala binatang di kubah, kulitnya jatuh ke bahu dan punggung, kedua kaki depan diikat di dada"""
    B=bahan or {'serigala':'bulu_serigala','beruang':'bulu_beruang','singa':'bulu_singa'}[jenis]; K=Z.K; H2=Helm(Z,AX=H.AX+.010,AF=H.AF+.010,AB=H.AB+.012,CZ=H.CZ,Yb=H.Yb+.030,Yt=H.Yt+.013,pang=H.pang,profil=PROFIL_BULAT,rim=lambda t:-.055*ss((q_(t)-62)/45)+.022*np.clip(1-q_(t)/60,0,1),relief=lambda t,f:.0016*np.sin(t*41+f*9)*np.sin(f*37+t*3)); Z.helm=H; t=np.linspace(-np.pi,np.pi,121); q=nm if lepas else 'kabuto_kulit'; lepas or Z.HT.setdefault(q,(2,[0,.24,0],0,1)); H2.putar(f'{q}__{B}',H2,t,np.linspace(0,1-2e-3,31),.0050)
    besar={'serigala':1.,'beruang':1.12,'singa':1.18}[jenis]; f=u_(np.array([0,-.10,1.])); p0=H2(0.,.22,.004); g=lambda a,b,c=0.:p0+f*a*besar+np.array([0,1.,0])*b*besar+np.array([c*besar,0,0]); m=moncong/.075; e=np.linspace(0,1,12); w=dict(serigala=(.046,.034,.024,.020,.012),beruang=(.050,.040,.032,.027,.016),singa=(.052,.044,.036,.032,.018))[jenis]; c=np.array([g(-.035,.026),g(.010,.020),g(.045*m,.008),g(.070*m,.002),g(.082*m,-.002)])
    for i in range(1): T_=Cs(range(5),c)(e*4); rr=np.interp(e*4,range(5),w)*besar; t_=u_(np.gradient(T_,axis=0)); x=np.array([1.,0,0]); u=u_(np.cross(t_,np.broadcast_to(x,t_.shape))*-1); a=np.linspace(0,2*np.pi,25); S=T_[:,None]+(rr[:,None]*np.cos(a)*1.12)[...,None]*x+(rr[:,None]*np.sin(a)*.82)[...,None]*u[:,None]; S=np.concatenate([S,0*S[-1:]+T_[-1]]); M=mrk(S,np.r_[T_,T_[-1:]][:,None],kisi(S)); K.tambah(f'{q}__{B}',M[:3])
    K.bola(f'{q}__{hidung}',g(.083*m,.004),.0115*besar,(1.25,.8,.8),2)
    for sg in(1,-1):
        K.bola(f'{q}__{mata}',g(.022,.040,sg*.026),.0062*besar,(1,.85,.9),2); K.pipa(f'{q}__{B}',np.array([g(.004,.046,sg*.034),g(.024,.051,sg*.027),g(.042,.040,sg*.016)]),np.array([.0055,.0068,.0030])*besar,ns=7)
        ea=H2(W(sg*62),.56,.004); n_=H2.n(W(sg*62),.56); l,b=dict(serigala=(.062,.022),beruang=(.034,.023),singa=(.032,.022))[jenis]; d=u_(np.array([sg*.42,1.,.10])); sd=np.array([0,0,1.]); z=np.linspace(0,1,9); wd=b*(np.sqrt(np.clip(1-z**2.2,0,1)) if jenis!='serigala' else (1-z**1.5)); q0=ea-d*.006+d*(l*z)[:,None]; S=np.stack([q0+u_(np.cross(d,[sg*1.,0,0]))*wd[:,None]*k+n_*(-.006*(1-k*k))*1. for k in np.linspace(-1,1,9)],1); up=u_(np.cross(d,u_(np.cross(d,[sg*1.,0,0]))))
        for s_ in(1,-1): Q=S+up*(.0028*s_); M=kisi(Q); ok=(M[1]@up).sum()*s_>0; K.tambah(f'{q}__{B}',(M[0],M[1],M[2]) if ok else (M[0],-M[1],M[2][:,::-1]))
        K.pipa(f'{q}__{B}',np.concatenate([S[:,0],S[::-1,-1]]),.0038,ns=6)
        if mulut_atas: [K.pipa(f'{q}__{gading}',np.array([g(aa*m,-.004+.004*(aa<.03),sg*cc*.90),g(aa*m+.002,-.016-ll,sg*cc*.92)]),np.array([.0034,.0006])*besar,ns=7) for aa,cc,ll in((.066,.014,.018),(.052,.019,.009),(.038,.022,.009),(.024,.025,.008))]
    # kulit di bahu dan punggung
    U=np.minimum(Z.B,Z.L)
    Z.jubah(nm,B,y1=panjang,y0=-.118,tebal=.0075,ruang=.008,lipat=.006,nl=5,kembang=.02,profil=([.118,.165,.22,.30,.42,-panjang],[168,140,98,70,56,30]),batas=bahu+.07)
    for sg in(1,-1): _kaki_hewan(Z,nm,B,sg,gading)
    if jenis=='singa': _surai_singa(Z,H2,q)
    return H2
def _kaki_hewan(Z,nm,B,sg,gading,y=-.300):      # kaki depan yang ditarik ke dada dan disilangkan
    e=np.linspace(0,1,18); F=Z.muka_badan(1); x=sg*np.interp(e,[0,.5,1],[.112,.060,-.020]); yy=np.interp(e,[0,.5,1],[-.175,-.245,-.325-.020*sg]); P=F(x,yy,.0090+.0045*(sg>0)); P[:,2]=np.maximum(N.gaussian_filter1d(P[:,2],3,mode='nearest'),P[:,2]-.002); r=np.interp(e,[0,.3,.75,.9,1],[.026,.019,.015,.021,.013]); t=u_(np.gradient(P,axis=0)); n_=np.array([0,0,1.]); s_=u_(np.cross(t,np.broadcast_to(n_,t.shape))); a=np.linspace(0,2*np.pi,15); S=P[:,None]+(r[:,None]*np.cos(a))[...,None]*s_[:,None]+(r[:,None]*.42*np.sin(a))[...,None]*n_; S=np.concatenate([0*S[:1]+P[0],S,0*S[-1:]+P[-1]]); M=mrk(S,np.r_[P[:1],P,P[-1:]][:,None],kisi(S)); Z.K.tambah(f'{nm}__{B}',M[:3]); d=t[-1]
    for k in(-1.1,-.4,.4,1.1): p=P[-1]+s_[-1]*k*.011+n_*.002; Z.K.pipa(f'{nm}__{gading}',np.array([p-d*.004,p+d*.008+n_*.002,p+d*.015-n_*.002]),np.array([.0030,.0024,.0005]),ns=6)
def _surai_singa(Z,H2,q,bahan='bulu_surai'):      # surai pendek mengelilingi muka
    rg=np.random.default_rng(8)
    for i in range(420): t=rg.uniform(W(40),W(320)); f=rg.uniform(.04,.62); p=H2(t,f,.003); n_=H2.n(t,f); d=u_(n_*.45+np.array([0,-1.,0])*.9+rg.normal(0,.25,3)); l=rg.uniform(.022,.040); Z.K.pipa(f'{q}__{bahan}',np.array([p,p+u_(n_+d)*l*.5,p+u_(n_*.5+d)*l]),np.array([.0036,.0034,.0008]),ns=4)
BAHAN.update(bulu_surai=_p('#6e4a28',0,.92))
