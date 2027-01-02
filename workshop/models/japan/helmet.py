# helm Jepang bersama: mangkuk bersekat, pelindung dahi, pelindung leher, sayap, hiasan, lapisan dalam, tali dagu. Dijalankan dengan exec sesudah toolkit.py
def _putar(G,rj): G=np.concatenate([G,G[:1]]); m=kisi(G); n=m[1].reshape(G.shape).copy(); n[0]=n[-1]=u_(n[0]+n[-1]); s=np.sign((n*rj(G)).sum()); return (m[0],n.reshape(-1,3)*s,m[2] if s>0 else m[2][:,::-1])
putar_jala=_putar
class Helm:
    """mangkuk lonjong: ax setengah lebar, azf/azb depan/belakang, yp puncak, yb tepi bawah. Semua jala bernama kabuto_<bagian>__<bahan>"""
    def __init__(s,ax=.108,azf=.121,azb=.124,yp=.190,yb=.022,yc=.044,pang=(2.15,1.95),naik_belakang=0.): s.K=Kaku(); s.C=np.array([0,yc,-.006]); s.ax,s.azf,s.azb,s.ay,s.yb,s.pang,s.nb=ax,azf,azb,yp-yc-.003,yb,pang,naik_belakang
    def r(s,H_): return (1-np.clip(H_,0,1)**s.pang[0])**(1/s.pang[1])
    def B(s,t,f,o=0.): t,f=np.broadcast_arrays(np.asarray(t,float),np.asarray(f,float)); H_=np.sin(f); r=s.r(H_); az=np.where(np.cos(t)>0,s.azf,s.azb); c=np.cos(f)**.5; return np.stack([(s.ax*r+o*c)*np.sin(t),s.C[1]+(s.ay+o)*H_+s.nb*(1-np.cos(t))/2*H_,s.C[2]+(az*r+o*c)*np.cos(t)],-1)
    def luar(s,Q): return Q-s.C-[0,.02,0]
    def mangkuk(s,n=32,rusuk=.0030,bahan='lak',tepi='tepi_lak',paku_=0,tinggi_paku=.0022,bahan_paku=None,rusuk_bahan=None,puncak=83,dalam=True):      # n bidang bertepi rusuk (suji), atau berderet paku (hoshi)
        f0=W(puncak); fs=np.r_[np.linspace(W(1),W(62),13),W(np.linspace(66,puncak,5))]; fd=np.clip((W(84)-fs)/W(12),0,1)**.6
        if rusuk: fr=np.array([0,.30,.62,.88,.945,.965,.99]); hg=np.array([0,.0003,.0004,.0006,rusuk,rusuk*1.05,rusuk*.8])
        else: fr=np.array([0,.33,.66,.97]); hg=np.array([0,.0003,.0004,.0006])
        tp=((np.arange(n)[:,None]+fr[None])*2*np.pi/n).ravel(); G=s.B(tp[:,None],fs[None]); s.K.tambah('kabuto_batok__'+bahan,_putar(G+u_(s.luar(G))*(np.tile(hg,n)[:,None]*fd[None])[...,None],s.luar)); t6=np.linspace(0,2*np.pi,49)[:-1]
        if dalam: s.K.tambah('kabuto_batok__'+bahan,_putar(s.B(t6[:,None],np.linspace(0,f0,10)[None],-.0026),lambda Q:-s.luar(Q)))
        for i in range(n if paku_ else 0):
            for f in np.linspace(W(7),W(66),paku_): q=s.B(i*2*np.pi/n+W(1),f,.0006); d=u_(s.luar(q)); s.K.pipa('kabuto_batok__'+(bahan_paku or bahan),np.array([q-d*.001,q+d*tinggi_paku*.6,q+d*tinggi_paku]),[.0026,.0023,.0006],ns=5)
    def lubang(s,bahan='emas',r=.0155,susun=((.0040,1.),(.0034,.80),(.0030,.62))):      # tehen: cincin hias bertingkat di puncak
        yt=float(s.B(0.,W(83))[1]); c=np.array([0,yt+.0005,s.C[2]]); a=np.linspace(0,2*np.pi,33)[:-1]; y=0.
        for rr,k in susun: s.K.pipa('kabuto_batok__'+bahan,c+np.stack([r*k*np.sin(a),0*a+y+rr*.5,r*k*np.cos(a)],1),rr,True,ns=7); y+=rr*.95
        s.K.bola('kabuto_batok__lak',c+[0,y*.3,0],r*.66,(1,.25,1),2)
    def ikat(s,bahan='lak',tepi='tepi_lak',atas=.052):      # koshimaki
        S=lambda a,v:s.B(a,0*np.asarray(a,float))*[1,0,1]+np.stack(np.broadcast_arrays(np.sin(a)*.0014,atas-(atas-s.yb)*np.asarray(v,float),np.cos(a)*.0014),-1); rs=lambda Q:(Q-s.C)*[1,0,1]; a=np.linspace(0,2*np.pi,65); s.K.lembar('kabuto_batok__'+bahan,S,a,np.linspace(0,1,4),-.0030,.0056,rs,uv=None)
        for v_ in(0,1.): q=S(a[:-1],v_); s.K.pipa('kabuto_batok__'+tepi,q+u_(rs(q))*.0018,.0018,True,ns=6)
        s.SK=S
    def visor(s,bahan='lak',tepi='tepi_lak',turun=1.02,keluar=.95,panjang=.060,sudut=66,y=.004,paku_='lak',tb=.0022,ujung=.35):      # mabizashi
        def S(a,v): a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); t=a*W(sudut); q=s.B(t,0*t,.0032); d=u_(np.stack([np.sin(t)*keluar*.62,-turun+0*t,np.cos(t)*keluar],-1)); return q+[0,y,0]+d*(v*panjang*(ujung+(1-ujung)*np.cos(a*1.20)**.6))[...,None]+np.stack([0*t,.005*np.sin(np.pi*v),0*t],-1)
        rv=lambda Q:np.array([0,1,.4])+0*Q; us=np.linspace(-1,1,41); vs=np.linspace(0,1,8); s.K.lembar('kabuto_visor__'+bahan,S,us,vs,0.,tb,rv); A_,V_=tepian(S,us,vs); q,_=tata(S,A_,V_,tb*.5,rv); s.K.pipa('kabuto_visor__'+tepi,q,.0021,True,ns=6); s.SV=S
        if paku_:
            for a in(-.72,-.36,0,.36,.72): q,_=tata(S,a,.14,tb,rv); s.K.bola('kabuto_visor__'+paku_,q,.0034,(1,1,1),1)
    def leher(s,cara,n=5,lebar=.190,turun=.115,buka_=60,belakang=.016,depan=.148,blk=None,y=-.006,pang=.95):      # shikoro: cara(k,nama,S,n,rujuk) mengisi permukaannya (sisik atau papan)
        TS=W(buka_); C=s.C; blk=blk or lebar+.004
        def S(a,v):
            a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); t=np.pi+a*(np.pi-TS+W(4)*v); e=np.sin(np.clip(v,0,1.12)/1.12*np.pi/2)**pang; yy=C[1]+y-turun*v-belakang*v*(1-np.cos(t))/2; rx=s.ax-.002+(lebar-s.ax)*e; rf=s.azf-.002+(depan-s.azf)*e; rb=s.azb-.002+(blk-s.azb)*e; return np.stack([rx*np.sin(t),yy,C[2]+np.where(np.cos(t)>0,rf,rb)*np.cos(t)],-1)
        rs=lambda Q:Q-np.array([0,-.30,0]); cara(s.K,'kabuto_shikoro',S,n,rs); s.SS=S
        for a in np.linspace(-.92,.92,9): q,_=tata(S,a,.045,.0080,rs); s.K.bola('kabuto_shikoro__lak',q,.0030,(1,1,1),1)
    def sayap(s,muka_,tepi='emas',w=.046,p=.062,tebal=.0026,v0=.02,hadap=.20,naik=.010,bulat=.35,lengkung=.012,hias=None,uv=True):      # fukigaeshi: ujung depan pelindung leher yang dilipat ke luar
        for sg in(1,-1):
            E=s.SS(-sg*1.,np.array(v0)); mj=u_(np.array([sg*.90,.05,hadap])); at_=np.array([0,1.,0]); at_=u_(at_-mj*(at_@mj)); nr=np.cross(mj,at_); nr=nr*np.sign(nr[2])
            def S(a,v,E=E,mj=mj,at_=at_,nr=nr): a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); ww=w*(.62+.38*ss(v/.35))*np.sqrt(np.clip(1-bulat*np.clip((v-.72)/.28,0,1)**2,.05,1)); return E+mj*(p*v)[...,None]+at_*(a*ww-w*.45+naik*v)[...,None]+nr*(.003+lengkung*np.sin(np.clip(v*1.1,0,1)*np.pi/2))[...,None]
            rf=lambda Q,nr=nr:nr+0*Q; us=np.linspace(-1,1,11); vs=np.linspace(0,1,11); s.K.lembar('kabuto_fukigaeshi__'+muka_,S,us,vs,0.,tebal,rf,uv=lambda U,V:np.stack([V,.5-U/2],-1)); A_,V_=tepian(S,us,vs); q,_=tata(S,A_,V_,tebal*.5,rf); s.K.pipa('kabuto_fukigaeshi__'+tepi,q,.0020,True,ns=6)
            if hias: q,n=tata(S,0.,.52,tebal+.001,rf); hias(s.K,'kabuto_fukigaeshi',q,n,sg)
    def dalam(s,bahan='kain_gading',j=.0042):
        t6=np.linspace(0,2*np.pi,49)[:-1]
        for o,rj in((-j-.0028,lambda Q:-s.luar(Q)),(-j,s.luar)): s.K.tambah('kabuto_dalam__'+bahan,_putar(s.B(t6[:,None],np.linspace(W(1),W(89.6),9)[None],o),rj))
        s.K.pipa('kabuto_dalam__'+bahan,s.B(t6,0*t6+W(1),-j-.0014),.0022,True,ns=6)
    def dagu(s,Q,bahan='tali_putih',r=.0034):      # tali dagu (shinobi-no-o): dari tepi dalam mangkuk, lewat belakang rahang, disimpul di bawah dagu. Q = titik kulit atau kain kepala
        kq=cKDTree(Q); A=np.array([.097,s.yb+.004,.020]); PT=np.array([A,[.086,-.030,.016],[.070,-.082,.030],[.040,-.118,.062],[.0,-.128,.084]])
        def luar_(p): return p
        p=Cs(np.arange(5),PT)(np.linspace(0,4,30)); c=np.array([0,-.03,-.01])
        for _ in range(30):
            d,i=kq.query(p); arah_=u_(p-c); m=((p-Q[i])*arah_).sum(1); g=np.where(d<r+.0010,r+.0012-np.minimum(d,np.where(m<0,0,d)),0); p[1:]=(p+arah_*g1(g,1.)[:,None])[1:]
            if g.max()<3e-4: break
        p[0]=A
        for sg in(1,-1): s.K.pipa('kabuto_dalam__'+bahan,p*[sg,1,1],r,ns=7)
        simpul(s.K,'kabuto_dalam__'+bahan,p[-1]+[0,-.002,.002],[0,-.35,1],[0,1,0],.022,r*.85,1.,6)
    def kuwagata(s,bahan='emas',tinggi=.20,bentang=.115,lebar=.019,y=.070,pusat=True):      # sepasang tanduk pipih, dan pangkalnya di dahi
        z0=s.C[2]+s.azf*float(s.r((y-s.C[1])/s.ay)); k=s.K; rj=lambda Q:0*Q+[0,0,1.]
        for sg in(1,-1):
            T=np.array([[.012,y-.012],[.040,y+.004],[.066,y+.050],[bentang*.80,y+.110],[bentang,y+tinggi]]); c=Cs(np.linspace(0,1,5),T); wd=Cs([0,.25,.6,.88,1.],np.array([.40,.62,.90,1.05,.55])*lebar)
            def S(a,v,sg=sg): a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); q=c(v); d=u_(c(np.clip(v+.01,0,1.01))-c(np.clip(v-.01,-.01,1))); n=np.stack([d[...,1],-d[...,0]],-1); cel=np.clip((v-.86)/.14,0,1)*(1-np.abs(a)); x=q+n*(a*wd(v))[...,None]-d*(cel*.020)[...,None]; return np.stack([sg*x[...,0],x[...,1],z0+.006+.012*np.sin(np.pi*np.clip(v,0,1)*.5)],-1)
            us=np.linspace(-1,1,9); vs=np.linspace(0,1,26); k.lembar('kabuto_tanduk__'+bahan,S,us,vs,0.,.0018,rj); A_,V_=tepian(S,us,vs); q,_=tata(S,A_,V_,.0009,rj); k.pipa('kabuto_tanduk__'+bahan,q,.0012,True,ns=5)
        if pusat:      # dudukan di dahi
            f=lambda x:s.C[2]+s.azf*np.sqrt(np.clip(1-(x/s.ax)**2,0,1))*float(s.r((y-s.C[1])/s.ay)); S=lambda a,v:np.stack(np.broadcast_arrays(a*.040*(1-.25*v),y+.014-.034*np.asarray(v,float),f(np.asarray(a,float)*.040)+.0035+0*np.asarray(v,float)),-1); k.lembar('kabuto_tanduk__'+bahan,S,np.linspace(-1,1,13),np.linspace(0,1,4),0.,.0022,rj)
            for sg in(1,-1): k.pipa('kabuto_tanduk__'+bahan,np.array([S(sg*.35,.3),S(sg*.35,.3)+[0,0,.006]]),.0036,ns=8)
    def hasil(s): return {n:m for n,m in s.K.hasil().items()}
URUT_HELM=dict(tanduk=[0,.16,.10],hias=[0,.14,.10],fukigaeshi=[0,0,.16],shikoro=[0,-.17,-.02],visor=[0,-.02,.13],pipi=[0,-.02,.13],batok=[0,.15,0],dalam=[0,0,0])
def tahap(JL,*urut): ada=[u for u in(urut or URUT_HELM) if any(n.startswith('kabuto_'+u+'__') for n in JL)]; return {'kabuto_'+u:(i+1,URUT_HELM[u],0,1) for i,u in enumerate(ada)}
