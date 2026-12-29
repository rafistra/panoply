"""bagian bersama kedua paket: kain hasil simulasi -> jala, benda pinjaman dari ksatria lama, sabuk, perisai"""
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel/teutonik'); from clothsim import *; from my_helmet import helm,atlas
def rapikan_tepi(d,pilih,D=None,gap=.004,n=14,cincin=6,tahan=None):
    """tepi kain (leher) yang bergerigi diluruskan; geserannya diteruskan pelan ke dalam kain. pilih(X)->topeng titik tepi; tahan: titik yang tidak boleh pindah"""
    X,F=d['X'].copy(),d['F']; E,_,_,bt=rusuk(F); X0=X.copy(); tepi=np.zeros(len(X),bool); tahan=np.zeros(len(X),bool) if tahan is None else tahan
    for l in lingkar(bt):
        w=(pilih(X[l])&~tahan[l]).astype(float)[:,None]; tepi[l]=w[:,0]>0
        for _ in range(n):
            for q in(.5,-.52): p=X[l]; X[l]=p+w*q*((np.roll(p,1,0)+np.roll(p,-1,0))/2-p)
        for _ in range(3): p=X[l]; X[l]=p+w*.5*((np.roll(p,1,0)+np.roll(p,-1,0))/2-p)
    A=sp.coo_matrix((np.ones(len(E)*2),(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),shape=(len(X),)*2).tocsr(); g=np.maximum(np.asarray(A.sum(1)).ravel(),1)[:,None]; g0=X-X0; G=g0.copy()
    for _ in range(cincin): G=np.where(tepi[:,None],g0,(A@G)/g*.92); G[tahan]=0
    X=X0+G
    if D is not None: m=np.abs(G).max(1)>1e-5; [X.__setitem__(m,X[m]+D.grad(X[m])*np.clip(gap-D.at(X[m]),0,.004)[:,None]) for _ in range(4)]
    print('   tepi dirapikan, geser maks mm',round(np.linalg.norm(X-X0,axis=1).max()*1000,1)); return {**d,'X':X}
def ratakan(d,wil,D,gap=.0055,n=150,tarik=1.):
    """daerah kecil yang terlipat balik (sudut mantel yang tertarik tali) diregangkan rata, tepinya tetap"""
    X,F=d['X'].copy(),d['F']; E,_,_,bt=rusuk(F); m=wil(d); m[bt.ravel()]=False; A=sp.coo_matrix((np.ones(len(E)*2),(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),shape=(len(X),)*2).tocsr()[m]; g=np.asarray(A.sum(1)).ravel()[:,None]
    for i in range(n):
        X[m]=(A@X)/g
        if i%3==2 or i>n-8: X[m]+=D.grad(X[m])*np.clip(gap-D.at(X[m]),0,.012)[:,None]
    X=d['X']+(X-d['X'])*tarik
    print('   diratakan',int(m.sum()),'titik'); return {**d,'X':X}
def dorong_rantai(d,jalur,ts,sela=.0028,wil=lambda X:(X[:,1]>-.31),tahan=None,nama=('tudung_rantai','baju_rantai'),maks=.016):
    """kain bahu didorong keluar supaya tidak ditembus tudung dan baju rantai saat lengan bergerak (ts: waktu)"""
    M,Bb,_,_=lama(); L=[M[n] for n in nama]
    for t in ts:
        ps=pose_pada(jalur,t)
        for n in nama:
            q=posekan('_x',M[n],ps,bobot_untuk('x',M[n],Bb[n])); f=M[n][2]; c=q[0][f].mean(1); w=bobot_untuk('x',M[n],Bb[n])[:,0][f].mean(1); ok=(c[:,1]>-.34)&(w>(.05 if n[0]=='t' else .35)); L.append((q[0],q[1],f[ok]))
    with antre(): D=padat(Benda(L,.004,(-.36,-.42,-.30),(.36,.0,.30)),.003)
    X=d['X'].copy(); m=wil(X)
    if tahan is not None: m&=~tahan
    E,_,_,_=rusuk(d['F']); A=sp.coo_matrix((np.ones(len(E)*2),(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),shape=(len(X),)*2).tocsr(); g=np.maximum(np.asarray(A.sum(1)).ravel(),1)
    for _ in range(10):
        s=np.zeros(len(X)); s[m]=np.clip(sela-D.at(X[m]),0,.003); s=np.maximum(s,(A@s)/g*.8*m); X+=D.grad(X)*s[:,None]
        z=X-d['X']; l=np.linalg.norm(z,axis=1); X=d['X']+z*np.minimum(1,maks/np.maximum(l,1e-9))[:,None]
    print('   bahu didorong maks mm',round(np.linalg.norm(X-d['X'],axis=1).max()*1000,1),'titik',int((np.abs(X-d['X']).max(1)>5e-4).sum()),'masih di dalam mm',round(float(-D.at(X[m]).min()*1000),1)); return {**d,'X':X}
def lengan_ke_tangan(batas=.62):
    """kulit lengan dan badan manekin dipindah ke jala 'tangan' supaya ikut tersembunyi sesudah tertutup baju dan sarung tangan"""
    m,h=MANEKIN['manekin'],MANEKIN['tangan']; Bm,Bh=BOBOT_M['manekin'],BOBOT_M['tangan']; c=m[0][m[2]].mean(1)[:,1]; p=(Bm[:,0][m[2]].mean(1)<batas)|((c<-.215)&(c>-.80))   # badan di bawah leher sampai selangkangan ikut
    def ambil(F): u=np.unique(F); r=np.full(len(m[0]),-1); r[u]=np.arange(len(u)); return u,r[F]
    u,Fu=ambil(m[2][~p]); w,Fw=ambil(m[2][p]); return {'manekin':(m[0][u],m[1][u],Fu),'tangan':(np.r_[h[0],m[0][w]],np.r_[h[1],m[1][w]],np.r_[h[2],Fw+len(h[0])])},{'manekin':Bm[u],'tangan':np.r_[Bh,Bm[w]]}
GARIS=lambda d:(np.abs(d['X'][:,0])<.050)&(d['X'][:,1]<-.46)&(d['X'][:,1]>-.72)&(d['U'][:,1]<.60)   # lipatan jepit di garis tengah pinggang
LEHER=lambda X:((X[:,1]>-.24)&(np.abs(X[:,0])<.135))|((X[:,1]>-.44)&(np.abs(X[:,0])>.12))
def tekan_bawah(da,lu,badan,sela=.0032,sisa=.0010,jauh=.014,n=8,wil=lambda X:X[:,1]>-.62):
    """titik kain dalam (da) yang terlalu dekat atau menembus kain luar (lu) ditekan ke arah badan; badan: Benda rantai"""
    X=da['X'].copy(); t=trimesh.Trimesh(lu['X'],lu['F'],process=False); nl=nor(lu['X'],lu['F']); w=np.where(wil(X))[0]; E,_,_,_=rusuk(da['F']); A=sp.coo_matrix((np.ones(len(E)*2),(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),shape=(len(X),)*2).tocsr(); g=np.maximum(np.asarray(A.sum(1)).ravel(),1); _,_,_,bt=rusuk(lu['F']); tp=np.zeros(len(nl),bool); tp[bt.ravel()]=True
    if (nl*badan.grad(lu['X'])).sum()<0: nl=-nl
    for it in range(n):
        Q,j,ti=trimesh.proximity.closest_point(t,X[w]); f=lu['F'][ti]; b=trimesh.triangles.points_to_barycentric(lu['X'][f],Q); nn=u_((nl[f]*b[...,None]).sum(1)); h=((X[w]-Q)*nn).sum(1); samping=np.linalg.norm((X[w]-Q)-h[:,None]*nn,axis=1); m=(j<jauh)&(samping<.004)&(h>-sela); s=np.zeros(len(X)); s[w]=np.where(m,h+sela,0); s=np.maximum(s,(A@s)/g*.75); gr=badan.grad(X); s=np.clip(np.minimum(s,badan.at(X)-sisa),0,.006); X-=gr*s[:,None]
    print('   kain dalam ditekan maks mm',round(np.linalg.norm(X-da['X'],axis=1).max()*1000,1),'sisa titik',int(m.sum())); return {**da,'X':X}
def lambang_halus(d,poli,sisi=0,a=.0065,angkat=.0016,derajat=5):
    """lambang dari pola: letak tiap titiknya lewat peta halus pola -> badan lalu dijatuhkan tegak ke kain, supaya tepinya lurus walau kain berkerut"""
    X,F,U=d['X'],d['F'],d['U']; s=d['s'] if 's' in d else np.zeros(len(X)); V2,F2=jala_pola(rapat(poli,a*.9),a); c=(poli.min(0)+poli.max(0))/2; r=(poli.max(0)-poli.min(0)).max()/2
    m=(s==sisi)&(np.abs(U-c).max(1)<r*1.25); basis=lambda u:np.stack([((u-c)/r)[:,0]**p*((u-c)/r)[:,1]**q for p in range(derajat+1) for q in range(derajat+1-p)],1); K=np.linalg.lstsq(basis(U[m]),X[m],rcond=None)[0]; Pp=basis(V2)@K; print('   lambang: simpangan peta mm',np.percentile(np.linalg.norm(basis(U[m])@K-X[m],axis=1)*1000,[50,99]).round(1))
    f=F[m[F].any(1)]; t=trimesh.Trimesh(X,f,process=False); nV=nor(X,F); Q,_,ti=trimesh.proximity.closest_point(t,Pp); b=trimesh.triangles.points_to_barycentric(X[f[ti]],Q); n=u_((nV[f[ti]]*b[...,None]).sum(1)); Q=Q+n*angkat; fn=np.cross(Q[F2[:,1]]-Q[F2[:,0]],Q[F2[:,2]]-Q[F2[:,0]]); 
    if (fn*n[F2[:,0]]).sum()<0: F2=F2[:,::-1]
    return Q,n,F2
def teduh(d,D,kuat=.95,warna=(.36,.29,.23)):
    """warna per titik: lekuk lipatan dan sela antarlapis sedikit gelap (cahaya sekitar terhalang), dihitung dari medan jarak D"""
    X=d['X']; n=nor(X,d['F']); o=[]
    for sg in(1,-1):
        z=0;w=0
        for k,l in((.010,1.),(.022,.8),(.045,.6),(.080,.4)): z=z+l*np.clip(1-D.at(X+sg*n*k)/k,0,1); w+=l
        o.append(z/w)
    o=np.minimum(*o); E,_,_,_=rusuk(d['F']); A=sp.coo_matrix((np.ones(len(E)*2),(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),shape=(len(X),)*2).tocsr(); g=np.maximum(np.asarray(A.sum(1)).ravel(),1)
    for _ in range(2): o=(o+(A@o)/g)/2
    o=np.clip((o-np.percentile(o,8))/(np.percentile(o,97)-np.percentile(o,8)),0,1)*kuat; return 1-o[:,None]*(1-np.array(warna))
def kain_jala(d,nm,bahan='wol',tebal=.0012,rim=.0014,lamb='lambang',angkat=.0016,D=None,sisi=0):
    """kain satu lapis dua sisi + tepi yang digulung; lambang = kain kedua yang dijahit di atasnya. D: medan jarak untuk bayangan lipatan"""
    X,F=d['X'],d['F']; n=nor(X,F); k=Kaku(); C=teduh(d,D) if D is not None else np.ones((len(X),3)); k.tambah(f'{nm}__{bahan}',(X,n,F,None,C))
    def tepian(F_,X_,n_,r,bh,ns=5,geser=0.,C_=None):
        *_,bt=rusuk(F_)
        for l in lingkar(bt):
            L=pipa(X_[l]+n_[l]*geser,r,True,ns)
            for m in L: q=np.repeat(np.r_[l,l[:1]],ns); k.tambah(f'{nm}__{bh}',tuple(m[:3])+(None,C_[q[:len(m[0])]] if C_ is not None and len(q)==len(m[0]) else None))
    tepian(F,X,n,rim,bahan,C_=C)
    if len(d['lamb']): Q,nq,fq=lambang_halus(d,d['lamb'],sisi,angkat=angkat); k.tambah(f'{nm}__{lamb}',(Q,nq,fq)); tepian(fq,Q,nq,.0009,lamb,5,-.0004)
    return k.hasil()
NAMA={'celana_rantai':'celana__rantai','ikat_lutut':'celana__tali','gambeson':'gambeson__lapis','baju_rantai':'baju__rantai','sarung_tangan':'mitten__rantai','telapak':'mitten__kulit','topi_kain':'topi__lapis','tudung_rantai':'tudung__rantai','sabuk_pedang':'sarung_sabuk__sabuk','pedang_bilah':'pedang__bilah','pedang_logam':'pedang__besi','pedang_gagang':'pedang__gagang','sarung_kulit':'sarung__kulit','sarung_logam':'sarung__logam','sarung_tali':'sarung__sabuk','perisai_belakang':'perisai__kayu','perisai_tepi':'perisai__tepi','perisai_tali':'perisai__sabuk','perisai_paku':'perisai__paku','perisai_muka':'perisai__muka'}
def pinjam(nama=NAMA):
    M,B,_,_=lama(); J={}; Bo={}
    for n,k in nama.items(): J[k]=M[n]; 
    for n,k in nama.items():
        if n in B: Bo[k]=B[n]
    return J,Bo
def sabuk_pinggang(k,D,grup,bahan,y=None,lb=.0125,teb=.003,jarak=.0012,ujung=.24,xg=.026,logam='besi'):
    """sabuk kulit di pinggang mengikuti kain D (Benda), gesper berbingkai di depan, ujungnya terjuntai"""
    y=yW if y is None else y; q=np.linspace(0,2*np.pi,121)[:-1]; r=np.arange(.40,.05,-.0008); R=[]
    for a in q:
        d=np.array([np.sin(a),0,np.cos(a)]); m=[]
        for dy in(-lb*.8,0,lb*.8): f=D.at(np.array([0,y+dy,-.01])+r[:,None]*d); i=np.where(f<jarak+.0004)[0]; m.append(r[i[0]] if len(i) else np.nan)
        R.append(np.nanmax(m))
    R=N.gaussian_filter1d(np.array(R),1.6,mode='wrap'); p=np.stack([(R+teb/2)*np.sin(q),np.full(120,y),-.01+(R+teb/2)*np.cos(q)],1); p=np.r_[p,p[:1]]
    k.tambah(f'{grup}__{bahan}',Sj.pita(p,[0,1,0],teb,lb)); a0=xg/R[0]; g=lambda a,o=0.:np.array([(np.interp(a%(2*np.pi),np.r_[q,2*np.pi],np.r_[R,R[0]])+teb+o)*np.sin(a),y,-.01+(np.interp(a%(2*np.pi),np.r_[q,2*np.pi],np.r_[R,R[0]])+teb+o)*np.cos(a)])
    # gesper: bingkai D dan lidah
    c=g(a0,.0012); t=u_(g(a0+.05)-g(a0-.05)); h=lb+.0045; s_=np.linspace(0,2*np.pi,28,endpoint=False); br=np.stack([np.sign(np.cos(s_))*np.abs(np.cos(s_))**.6*.0125,np.sign(np.sin(s_))*np.abs(np.sin(s_))**.6*h],1); nr=np.cross(t,[0,1,0]); nr*=np.sign(nr[2]); k.pipa(f'{grup}__{logam}',c+br[:,:1]*t+br[:,1:]*np.array([0,1,0])+nr*.0012,.0021,True,8); k.pipa(f'{grup}__{logam}',np.array([c-t*.0125+nr*.0034,c+nr*.0040,c+t*.0130+nr*.0036]),.0015,False,6)
    # ujung sabuk: melipat di atas sabuk lalu turun di atas kain
    p0=g(a0-.0125/R[0],.0018); P=[g(a0+.004/R[0],.0022),g(a0-.016/R[0],.0024),g(a0-.030/R[0],.0024)+[0,-.004,0]]; x=P[-1][0]-.004; z=P[-1][2]
    for i,yy in enumerate(np.linspace(y-lb-.012,y-ujung,9)): P.append(np.array([x-.002*i*.6,yy,z]))
    P=np.array(P); L=Cs(np.arange(len(P)),P)(np.linspace(0,len(P)-1,60)); L[14:,0]=np.linspace(L[14,0],L[14,0]-.004,46); zr=np.arange(.26,.0,-.0006)
    zp=np.array([max(zr[np.argmax(D.at(np.stack([np.full(len(zr),p[0]+dx),np.full(len(zr),p[1]),zr],1))<.0022)] for dx in(-lb*.8,0,lb*.8)) for p in L[10:]])
    for i in range(1,len(zp)): zp[i]=max(zp[i],zp[i-1]-.0006)       # tergantung tegak, tidak ikut masuk ke lekuk kain
    zp=np.maximum(N.gaussian_filter1d(N.maximum_filter1d(zp,5),2.5,mode='nearest'),zp); w=ss((np.arange(50))/8.); L[10:,2]=L[10:,2]*(1-w)+zp*w; L[11:-1]=(L[11:-1]*2+L[10:-2]+L[12:])/4
    tn=np.gradient(L,axis=0); lbv=np.cross(tn,[0,0,1.]); lbv=u_(lbv); lbv*=np.sign((lbv@np.array([1,1.,0])))[:,None]; w=ss((np.arange(60)-0)/14)[:,None]; lbv=u_(np.array([0,1.,0])*(1-w)+np.array([1,0,0])*w)
    k.tambah(f'{grup}__{bahan}',Sj.pita(L,lbv,.0026,lb*.88)); e=L[-1]; k.pipa(f'{grup}__{logam}',np.array([e+[-lb*.9,0,.0004],e+[lb*.9,0,.0004]]),.0024,False,6)
def perisai_tekstur(f,dasar,salib_poli,warna,lb=824,tg=1024,rng=np.random.default_rng(7),lapuk=.5):
    """muka perisai: kain dicat, gambar RGB; poligon dalam meter di ruang perisai (x kanan gambar = kiri pemakai, y ke atas)"""
    im=np.ones((tg,lb,3),np.float32)*np.array(dasar,np.float32)
    def ke(p): p=np.asarray(p,float); return np.round(np.stack([(p[:,0]/(2*Sj.W_)+.5)*lb,(Sj.YT-p[:,1])/Sj.H_*tg],1)*16).astype(np.int32)
    m=np.zeros((tg,lb),np.uint8); [cv2.fillPoly(m,[ke(p)],255,cv2.LINE_AA,4) for p in salib_poli]; ma=cv2.GaussianBlur(m,(0,0),.7).astype(np.float32)[...,None]/255; im=im*(1-ma)+np.array(warna,np.float32)*ma
    tp=cv2.morphologyEx(m,cv2.MORPH_GRADIENT,np.ones((3,3),np.uint8)).astype(np.float32)[...,None]/255; im*=1-.10*tp
    d=lambda s,a:(lambda x:x/x.std()*a)(cv2.GaussianBlur(rng.standard_normal((tg,lb)).astype(np.float32),(0,0),s)); im*=(1+d(70,.045)+d(9,.018)+d(1.1,.020))[...,None]
    yy,xx=np.mgrid[0:tg,0:lb]; kain=.012*(np.sin(xx*2.1)+np.sin(yy*2.1)); im*=1+kain[...,None]
    ker=np.clip((d(5,1.)+.7*d(22,1.)-2.35)/.5,0,1)*lapuk; im=im*(1-ker[...,None])+np.array([.62,.53,.40])*ker[...,None]     # cat terkelupas
    g=np.zeros((tg,lb),np.uint8)
    for _ in range(34): x0,y0=rng.uniform(0,lb),rng.uniform(0,tg*.85); a=rng.normal(.9,.6); l=rng.uniform(15,110); cv2.line(g,(int(x0),int(y0)),(int(x0+l*np.cos(a)),int(y0+l*np.sin(a))),int(rng.uniform(60,170)),1,cv2.LINE_AA)
    q=(g/255.)[...,None]*.8; im=im*(1-q)+np.array([.55,.47,.36])*q
    cv2.imwrite(f,(np.clip(im,0,1)*255).astype(np.uint8)[...,::-1],[1,90])
