# Alat tambahan untuk 23 paket Afrika: kain lilit, celemek kulit, umbai, gelang, sorban, bulu, perisai kulit, senapan, jimat, dan sandal.
# Dipakai dari workshop/models/<id>/build.py dengan exec, sama seperti eastern/kit.py yang menjadi dasarnya. Semua ukuran dalam meter.
exec(compile(open('/home/claude/zirah/bengkel/eastern/kit.py').read(),'eastern/kit.py','exec'))
from scipy.interpolate import RegularGridInterpolator as RG
import os; AS=lambda Z:(os.makedirs(p:=os.path.join(os.getcwd(),'assets/site/armours',Z.id)+'/',exist_ok=True),p)[1]
POLA.update(katun=lambda c:_w(c,.045,.40,.95),bulu_pendek=lambda c:_w(c,.055,.9,1.,'fur'),anyaman=lambda c:_w(c,.030,1.1,.92),kulit_mentah=lambda c:_w(c,.14,.6,.78,'steel'))
# ---------------- kain ----------------
def _kain_lilit(s,nm,bahan,atas=-.560,hem=-1.02,**k):
    """kain yang dililitkan di pinggang: sarung, cawat lebar, atau rok. atas dan hem: y tepi atas dan bawah"""
    k={**dict(lengan=0.,tebal=.0050,longgar=.0020,kibar=.030,lipat=.014,kerut=0.,n=14000,miring=0.),**k}; return s.baju(nm,bahan,hem=hem,leher=atas,dekolte=0.,pinggang=atas,**k)
def serong(x0,y0,x1,y1):      # potongan baju menyerong: bagian di atas garis (x0,y0) ke (x1,y1) dibuang, dilihat dari depan; dipakai sebagai potong=
    n=u_(np.array([-(y1-y0),x1-x0,0.])); n=n*np.sign(n[1]); return lambda X,Y,Z:((X-x0)*n[0]+(Y-y0)*n[1]).astype(F4)
def _jatuhan(s,y0,y1,ny=33,sudut=14,susut=.0010,rmaks=.42):      # jari-jari kain yang menggantung dari y0: tidak masuk ke sela kaki, tidak mengikuti lekuk ke dalam
    U=np.minimum(s.B,.2); a=np.linspace(0,2*np.pi,145); y=np.linspace(y0,y1,ny); A,Y=np.meshgrid(a,y,indexing='ij'); d=np.stack([np.sin(A),0*A,np.cos(A)],-1); R=radius(U,s.lo,s.h,np.stack([0*A,Y,0*A+s.CZ],-1),d,rmaks)[:-1]; k=max(1,int(sudut/2.5)); q=N.gaussian_filter1d(N.maximum_filter1d(R,2*k+1,axis=0,mode='wrap'),k*.8,axis=0,mode='wrap'); p=N.gaussian_filter1d(R,1.5,axis=0,mode='wrap'); w=np.clip((y0-y)/.10,0,1); q=np.maximum(p*(1-w)+q*w,R)
    for j in range(1,ny): q[:,j]=np.maximum(q[:,j],q[:,j-1]-susut)
    q=np.maximum(N.gaussian_filter1d(q,1.2,axis=1,mode='nearest'),R); f=RG((a,y[::-1]),np.vstack([q,q[:1]])[:,::-1],bounds_error=False,fill_value=None); return lambda t,y_:(lambda t,y_:f(np.stack([np.mod(t,2*np.pi),np.clip(y_,y1,y0)],-1).reshape(-1,2)).reshape(t.shape))(*np.broadcast_arrays(np.asarray(t,float),np.asarray(y_,float)))
def _celemek(s,nm,bahan,y0=-.600,y1=-.95,t0=0.,lebar=lambda v:.09+0*v,tebal=.0030,ruang=.0030,lipat=.0030,nl=3,bawah=None,tepi=None,tepi_w=.010,rumbai=None,uv=None,nu=33,nv=33,medan=True,sudut=14,cermin_=False,lapis=None,relief=None):
    """lembar kain atau kulit yang menggantung dari sabuk. t0: arah (derajat, 0 = depan, 180 = belakang); lebar(v): setengah lebar dari atas (0) ke bawah (1); bawah(a): tambahan y tepi bawah; rumbai = (bahan, panjang, jumlah)"""
    RJ=s.jatuhan(y0,min(y1,y1+min([0.]+[float(bawah(np.array(q))) for q in np.linspace(-1,1,9)] if bawah else [0.]))-.01,sudut=sudut); ce=np.array([0,0,s.CZ]); Rm=float(np.mean(RJ(np.array([W(t0)]*3),np.linspace(y0,(y0+y1)/2,3)))); lu=lambda Q:(Q-ce)*[1,0,1]
    for sg in((1,-1) if cermin_ else (1,)):
        def F(a,v,o=0.,sg=sg): a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); y=y0+(y1+(bawah(a) if bawah else 0)-y0)*v; t=sg*(W(t0)+a*lebar(v)/Rm); r=RJ(t,y)+ruang+o+lipat*(.5+.5*np.sin(a*nl*np.pi+.8))*np.clip(v*3,0,1)+(relief(a,v) if relief else 0.); return np.stack([r*np.sin(t),y,s.CZ+r*np.cos(t)],-1)
        a,v=np.linspace(-1,1,nu),np.linspace(0,1,nv); s.K.lembar(f'{nm}__{bahan}',F,a,v,0.,tebal,lu,uv=uv)
        if lapis: s.K.lembar(f'{nm}__{lapis}',lambda a,v:F(a*.985,.004+v*.990,-.0006),a,v,0.,.0008,lu)
        if tepi:
            H=abs(y1-y0); s.K.lembar(f'{nm}__{tepi}',lambda a,z:F(a,1-tepi_w*2*(1-z)/H),a,np.linspace(0,1,3),-.0008,tebal+.0016,lu)
            for q in(1,-1): s.K.lembar(f'{nm}__{tepi}',lambda z,v,q=q:F(q*(1-tepi_w*2*(1-z)/np.maximum(lebar(v),.02)),v),np.linspace(0,1,3),v,-.0008,tebal+.0016,lu)
        if rumbai: bh,pj,m=rumbai; [s.K.pipa(f'{nm}__{bh}',np.array([p,p+[.001*np.sin(i*2.1),-pj*.5,.001*np.cos(i)],p+[.004*np.sin(i*1.3),-pj*(.9+.1*np.sin(i*5)),.003*np.cos(i*2)]]),np.array([1.,1.1,.35])*.0019,ns=4) for i,p in enumerate(F(np.linspace(-.985,.985,m),1.,tebal*.5))]
    s.FC=F
    if medan: s.tambah_medan((nm,))
    return s
def _helaian(s,nm,bahan,y0,panjang,n=60,t0=-180.,t1=180.,r=.0040,ruang=.004,acak=.15,lapis=1,ns=4,ujung=.35,pilin=0.,seed=7,sudut=12,tebal_r=None,m=9):
    """helai bulu atau kulit yang menggantung mengelilingi badan, misalnya rok ekor hewan. pilin > 0: helai dipilin (beralur)"""
    RJ=s.jatuhan(y0,y0-panjang*1.15-.01,sudut=sudut); rg=np.random.default_rng(seed)
    for k in range(lapis):
        for i in range(n):
            t=W(t0)+(W(t1)-W(t0))*(i+.5+.5*(k%2)+rg.uniform(-.2,.2))/n; L=panjang*(1+rg.uniform(-acak,acak)); e=np.linspace(0,1,m); y=y0-L*e; tt=t+rg.normal(0,.05)*e+.012*np.sin(e*9+i); rr=RJ(tt,y)+ruang+r*(.9+1.5*k)+rg.uniform(0,.0015); w=r*np.interp(e,[0,.1,.75,1],[.8,1.,.95,ujung])*(1+pilin*np.sin(e*L/.012*np.pi)); s.K.pipa(f'{nm}__{bahan}',np.stack([rr*np.sin(tt),y,s.CZ+rr*np.cos(tt)],1),w,ns=ns)
    return s
# ---------------- gelang, umbai, dan untaian di lengan, kaki, dan leher ----------------
def _lengan_atas(s,x0,x1,lebih=.0015):      # permukaan di sekeliling lengan atas kiri, x dari sendi bahu
    su=np.array([1.,0,0]); su=u_(su-AF1*(su@AF1)); L_=np.where((s.lo[0]+s.h*np.arange(s.L.shape[0]))[:,None,None]>.13,np.minimum(s.L,.2),.2).astype(F4); return TabungAnggota(L_,s.lo,s.h,SH,AF1,su,np.cross(AF1,su),x0,x1,lebih)
def _di_anggota(s,tempat,x0,x1,lebih=.0012):
    """tabung anggota badan kiri. tempat: 'hasta' (x dari siku), 'lengan' (x dari bahu), 'betis' (x0, x1 = y dari atas ke bawah). Hasil (T, pemetaan x, tulang)"""
    if tempat=='betis': T,_=s.tungkai(x0,x1,lebih); return T,(lambda x:x0-x),None
    if tempat=='lengan': return s.lengan_atas(x0-.02,x1+.02,lebih),None,'lengan_'
    return s.lengan_tabung(max(x0-.02,-.05),x1+.02,lebih),None,'hasta_'
def _pasang_anggota(s,K2,tulang,sisi='dua'):
    if tulang: 
        if sisi=='dua': s._anggota(K2,tulang)
        else:
            for n,m in K2.hasil().items():
                q=m if sisi=='kiri' else cermin([m])[0]; B_=np.zeros((len(m[0]),nb)); B_[:,ix[tulang+('ki' if sisi=='kiri' else 'ka')]]=1; q=sambung([q[:4]])
                if n in s.J: s.J[n]=sambung([s.J[n],q]); s.W[n]=np.concatenate([s.W[n],B_])
                else: s.J[n]=q; s.W[n]=B_
    else: [(sisi!='kanan' and s.K.tambah(n,m),sisi!='kiri' and s.K.tambah(n,cermin([m])[0])) for n,m in K2.hasil().items()]
def _gelang(s,nm,bahan,tempat='hasta',x=.20,n=1,r=.0032,jarak=None,sisi='dua',lebih=.0006,pang=(1.,1.),ns=8,bahan2=None,manik=False):
    """n gelang berderet di lengan atau kaki kiri dan kanan; sisi: dua | kiri | kanan. pang: (tebal ke luar, tinggi). manik: untaian butir, bukan cincin"""
    jarak=jarak or r*2*pang[1]*1.04; x1=x+jarak*n if tempat!='betis' else x-jarak*n; T,ke,tl=s.di_anggota(tempat,x,x1,lebih); K2=Kaku(); t=np.linspace(0,2*np.pi,41)[:-1]
    for i in range(n):
        xx=jarak*(i+.5) if tempat=='betis' else x+jarak*(i+.5); b=bahan2 if bahan2 and i%2 else bahan; c=T(t,0*t+xx,r*pang[0]); c=c.mean(0)+(c-c.mean(0)); R_=np.linalg.norm(T.luar(c),axis=1); k=np.maximum(N.gaussian_filter1d(R_,4,mode='wrap'),R_-.0006)/R_; c=c+T.luar(c)*(k-1)[:,None]
        if manik: L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.vstack([c,c[:1]]),axis=0),axis=1))]; m=max(8,int(L[-1]/(r*2.1))); q=np.arange(m)*L[-1]/m; p=np.stack([np.interp(q,L,np.r_[c[:,j],c[0,j]]) for j in range(3)],1); [K2.bola(f'{nm}__{b}',v,r,(1,1,1),1) for v in p]
        elif pang==(1.,1.): K2.pipa(f'{nm}__{b}',c,r,True,ns=ns)
        else:      # penampang pipih
            a=np.linspace(0,2*np.pi,ns+1)[:-1]; n_=u_(T.luar(c)); S=c[:,None]+n_[:,None]*(r*pang[0]*np.cos(a))[None,:,None]+T.d*(r*pang[1]*np.sin(a))[None,:,None]; S=np.concatenate([S,S[:1]]); S=np.concatenate([S,S[:,:1]],1); m=kisi(S); V=m[1]; kb=((m[0].reshape(S.shape)-np.r_[c,c[:1]][:,None]).reshape(-1,3)*V).sum()>0; K2.tambah(f'{nm}__{b}',(m[0],V if kb else -V,m[2] if kb else m[2][:,::-1]))
    s.pasang_anggota(K2,tl,sisi); return s
def _umbai(s,nm,bahan,tempat='betis',x=-1.16,panjang=.20,n=90,r=.0030,ruang=.0015,kembang=.018,ikat=None,ikat_h=.006,sisi='dua',seed=5,lapis=2,t0=-180.,t1=180.,ns=3,ujung=.3):
    """umbai bulu (misalnya ekor sapi) yang diikat melingkar di bawah lutut atau di lengan dan jatuh menutupinya"""
    x1=x-panjang if tempat=='betis' else x+panjang; T,ke,tl=s.di_anggota(tempat,x,x1,ruang); K2=Kaku(); rg=np.random.default_rng(seed); x_=0. if tempat=='betis' else x; e=np.linspace(0,1,7)
    for k in range(lapis):
        for i in range(n):
            t=W(t0)+(W(t1)-W(t0))*(i+.5*k+rg.uniform(-.3,.3))/n; L=panjang*(1-.06*k)*rg.uniform(.82,1.); o=r*(.6+k)+kembang*(.25+.75*k/max(lapis-1,1))*np.sin(e*np.pi*.62)*rg.uniform(.7,1.1); K2.pipa(f'{nm}__{bahan}',T(t+.10*rg.normal()*e,x_+L*e,o),r*np.interp(e,[0,.15,.7,1],[.8,1.1,.9,ujung]),ns=ns)
    if ikat: t=np.linspace(0,2*np.pi,37)[:-1]; [K2.pipa(f'{nm}__{ikat}',T(t,0*t+x_+q*ikat_h,r*1.9),ikat_h*.55,True,ns=7) for q in(-.1,.9)]
    s.pasang_anggota(K2,tl,sisi); return s
def _kalung_manik(s,nm,bahan,y=-.150,r=.0030,n=1,jarak=.007,turun=.030,bahan2=None,acak=False,ruang=.0008,jns=None,seed=3,medan=False):
    """untaian manik mengikuti pangkal leher dan dada. turun: panjang lengkung ke dada; jns: daftar bahan yang diulang sepanjang untaian"""
    U=np.minimum(s.B,s.L); rg=np.random.default_rng(seed)
    for k in range(n):
        t=np.linspace(0,2*np.pi,121); td=turun+jarak*k*1.6; yy=y-jarak*.25*k-td*(.5+.5*np.cos(t))**2.2+.010*(.5-.5*np.cos(t)); d=np.stack([np.sin(t),0*t,np.cos(t)],-1); R=radius(U,s.lo,s.h,np.stack([0*t,yy,0*t+s.CZ+.010],-1),d,.26); R=np.maximum(N.gaussian_filter1d(R[:-1],3,mode='wrap'),R[:-1]-.0015); R=np.r_[R,R[0]]; c=np.stack([0*t,yy,0*t+s.CZ+.010],-1)+d*(R+r+ruang)[:,None]
        L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))]; m=int(L[-1]/(r*2.05)); q=np.arange(m)*L[-1]/m; p=np.stack([np.interp(q,L,c[:,j]) for j in range(3)],1); pl=jns or [bahan2 if bahan2 and k%2 else bahan]
        for i,v in enumerate(p): s.K.bola(f'{nm}__{pl[rg.integers(len(pl)) if acak else i%len(pl)]}',v,r,(1,1,1),1)
    if medan: s.tambah_medan((nm,))
    return s
def _tali_sudut(s,nm,bahan,titik_,**k):      # seperti tali_badan, tetapi titiknya (derajat, y); arah dihitung dari sumbu badan
    U=np.minimum(s.B,.2); q=np.array(titik_,float); d=np.stack([np.sin(W(q[:,0])),0*q[:,0],np.cos(W(q[:,0]))],1); c=np.stack([0*q[:,0],q[:,1],0*q[:,0]+s.CZ],1); r=radius(U,s.lo,s.h,c,d,.42); return s.tali_badan(nm,bahan,c+d*(r+.002)[:,None],**k)
# ---------------- kepala ----------------
def lipatan(n=6,dalam=.0065,miring=.55,kusut=.0010,f0=.03,f1=.97):      # relief lilitan sorban: pita kain yang bersilang di dahi
    def f(t,g): t,g=np.broadcast_arrays(np.asarray(t,float),np.asarray(g,float)); u=n*g+miring*np.abs(np.sin(t/2))*1.6+.12*np.sin(3*t+g*5); q=np.abs(np.sin(np.pi*u))**.55; return dalam*(q-.6)*np.clip((g-f0)/.05,0,1)*np.clip((f1-g)/.06,0,1)+kusut*np.sin(t*17+g*23)*np.sin(g*31+t*3)
    return f
def _sorban(s,bahan,AX=.1180,AF=.1360,AB=.1400,Yb=.026,Yt=.158,n=6,dalam=.0065,miring=.55,profil=((0,.93),(.10,1.02),(.30,1.07),(.55,1.02),(.76,.84),(.90,.52),(1,.04)),rim=lambda t:.004*np.cos(t)-.006*np.clip(-np.cos(t),0,1),nu=145,nv=61,teb=.0030,lapis='linen',nm='kubah',pang=2.1,condong=0.,**k):
    """sorban yang dililit; hasilnya Helm, jadi hiasan lain bisa ditempel padanya"""
    H=Helm(s,AX=AX,AF=AF,AB=AB,Yb=Yb,Yt=Yt,profil=list(profil),rim=rim,relief=lipatan(n,dalam,miring,**k),pang=pang,condong=condong); H.kubah(bahan,teb=teb,nu=nu,nv=nv,nm=nm,gulung=0,lapis=lapis); return H
def _bulu_hias(s,bahan,daftar,nm='bulu',urut=6,geser=(0,.20,.02),n=11,na=4,o=.004):
    """bulu burung di helm atau ikat kepala. daftar: (t derajat, f, panjang, setengah lebar, condong ke luar 0..1, lengkung ke luar 0..1[, bahan])"""
    q=s.tahap(nm,urut,geser)
    for t,f,le,lb,c0,c1,*b in daftar: p=s(W(t),f,o); ke=u_(np.array([np.sin(W(t)),0,np.cos(W(t))])); up=np.array([0,1.,0]); bulu(s.K,f'{q}__{b[0] if b else bahan}',p,u_(up*(1-c0)+ke*c0),u_(up*(1-c1)+ke*c1),le,lb,n,na=na)
    return s
def _rambut_keriting(s,bahan='rambut_kepala',garis=((0,.066),(.55,.062),(.95,.042),(1.25,-.004),(1.50,.012),(1.75,-.020),(2.10,-.085),(3.15,-.098)),tebal=.0070,ikal=.0016,n=9000,nm='rambut',tinggi=0.):
    """rambut keriting pendek atau mengembang. tebal: tebal di sisi; tinggi: tambahan di puncak"""
    o=s.iris(-.20,.20); g,X,Y,Z,dT=o.g,o.X,o.Y,o.Z,o.dT; th=np.arctan2(X,Z+.012); al=ikal*(np.sin(X*430+2*np.sin(Y*210))*np.sin(Y*410+Z*130)+np.sin(Z*420+1.3*np.sin(X*190))*np.sin(Y*380)); ga=np.interp(np.abs(th),*zip(*garis)); rb=np.minimum(g.S(g.tutup(dT,.030,.004,1,True),.004),dT+.001)-tebal-tinggi*ss((Y-.02)/.12)-al; f=np.maximum(rb,ga-Y); f=np.maximum(f,-(rb+tebal+tinggi+.004)); s.kulit(f'{nm}__{bahan}',g,f.astype(F4),n); o.B[...]=np.minimum(o.B,np.maximum(rb,ga-Y)); return s
def _ikat_kepala(s,bahan,y=.062,w=.011,teb=.0026,condong=.006,nm='ikat',urut=8,geser=(0,.06,.02),o=.0006,simpul=None,ujung=.10,garis=None,ny=5,z0=-.010):
    """pita kain melingkari kepala di luar rambut. y: tinggi tengah pita; condong: naik di depan; simpul: panjang ekor pita di belakang"""
    U=np.minimum(s.B,.2); q='kabuto_'+nm; s.HT.setdefault(q,(urut,list(geser),0,1)); a=np.linspace(0,2*np.pi,97); V=np.linspace(-1,1,ny); A,VV=np.meshgrid(a,V,indexing='ij'); Y=y+condong*np.cos(A)+w*VV; d=np.stack([np.sin(A),0*A,np.cos(A)],-1); R=radius(U,s.lo,s.h,np.stack([0*A,Y,0*A+z0],-1),d,.2); R=np.maximum(N.gaussian_filter1d(R[:-1],3,axis=0,mode='wrap'),R[:-1]); R=np.repeat(R.max(1,keepdims=True)*.6+.4*R,1,1); R=np.maximum(R,0); R=np.vstack([R,R[:1]]); f=RG((a,V),R,bounds_error=False,fill_value=None)
    def F(t,v,o_=0.): t,v=np.broadcast_arrays(np.asarray(t,float),np.asarray(v,float)); r=f(np.stack([np.mod(t,2*np.pi),np.clip(v,-1,1)],-1).reshape(-1,2)).reshape(t.shape)+o+o_; return np.stack([r*np.sin(t),y+condong*np.cos(t)+w*v,z0+r*np.cos(t)],-1)
    lu=lambda Q:(Q-[0,0,z0])*[1,0,1]; s.K.lembar(f'{q}__{bahan}',F,a,V,0.,teb,lu)
    if garis: s.K.lembar(f'{q}__{garis}',lambda t,v:F(t,v*.34),a,V,.0002,teb,lu)
    if simpul:
        p=F(np.pi,0.,teb); s.K.bola(f'{q}__{bahan}',p,w*.95,(1.25,.9,.6),2)
        for sg in(1,-1): e=np.linspace(0,1,12); c=np.stack([sg*(.005+.022*e+.004*np.sin(e*5)),p[1]-simpul*e,p[2]-.004-.016*np.sin(e*1.6)],1); s.K.isi(f'{q}__{bahan}',[Sj.pita(c,np.repeat([[1.,0,0]],12,0),.0016,w*1.3)])
    return F
def _umbai_badan(s,nm,bahan,P,panjang,r=.0016,naik=.006,acak=.25,seed=3,ns=3,m=7,medan_=None):
    """helai yang jatuh mengikuti permukaan badan atau baju, mulai dari titik-titik P"""
    KL=Kulit(np.minimum(s.B,s.L) if medan_ is None else medan_,s.lo,s.h); rg=np.random.default_rng(seed); e=np.linspace(0,1,m)
    for p in np.atleast_2d(P): L=panjang*rg.uniform(1-acak,1.05); q=p+np.stack([.010*rg.normal()*e,-L*e,0*e],1); d=sampel(KL.F,KL.lo,KL.h,q); k=d<naik*.5; q=np.where(k[:,None],KL.tempel(q,naik*.6,6),q); q=q+KL.n(q)*(naik*np.sin(e*2.4)*rg.uniform(.5,1.2))[:,None]; q=N.gaussian_filter1d(q,.8,axis=0,mode='nearest'); s.K.pipa(f'{nm}__{bahan}',q,r*np.interp(e,[0,.5,1],[1,1,.3]),ns=ns)
    return s
def _tudung_turun(s,nm,bahan,y0=-.145,panjang=.27,lebar=.125,gembung=.030,tebal=.0040,rumbai=None,ruang=.006):
    """tudung burnus yang terkulai di punggung; meruncing ke bawah"""
    U=np.minimum(getattr(s,'BT',s.B),s.L); A=np.linspace(-1,1,33); V=np.linspace(0,1,33); a,v=np.meshgrid(A,V,indexing='ij'); lb=lambda v:lebar*np.interp(v,[0,.15,.45,.8,1],[.80,1.,.86,.40,.10]); x=a*lb(v); y=y0-panjang*v+.030*(1-v)*a**2; r=radius(U,s.lo,s.h,np.stack([x,y,0*x+.01],-1),np.repeat(np.repeat([[[0,0,-1.]]],33,0),33,1),.38); z=N.gaussian_filter(.01-r,1.,mode='nearest')-ruang-gembung*np.sin(np.clip(v,0,1)*np.pi)**.8*(1-a**2)**.7-.010*(1-v)*(1-a**2); f=RG((A,V),z,bounds_error=False,fill_value=None)
    F=lambda a,v:(lambda a,v:np.stack([a*lb(v),y0-panjang*v+.030*(1-v)*a**2,f(np.stack([np.clip(a,-1,1),np.clip(v,0,1)],-1).reshape(-1,2)).reshape(a.shape)+.004*np.sin(a*6+v*3)],-1))(*np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float))); s.K.lembar(f'{nm}__{bahan}',F,np.linspace(-1,1,41),V,0.,tebal,lambda Q:0*Q-[0,0,1.]); p=F(0.,1.)
    if rumbai: rg=np.random.default_rng(2); s.K.bola(f'{nm}__{rumbai}',p-[0,.004,.004],.0075,(1,1,1),2); [s.K.pipa(f'{nm}__{rumbai}',np.array([p-[0,.006,.004],p+[.006*np.sin(i),-.04,-.006+.006*np.cos(i)],p+[.011*np.sin(i),-.085*rg.uniform(.85,1),-.006+.009*np.cos(i)]]),.0013,ns=3) for i in range(46)]
    return s
def jambul_bulat(K,nm,bahan,pusat,sumbu,R,n=900,r=.0010,sebar_=1.9,seed=4,jatuh=.25,bahan2=None,isi2=.3):
    """gumpal helai yang memancar dari satu titik, seperti bola bulu. sebar_: sudut terbuka (radian) dari sumbu"""
    rg=np.random.default_rng(seed); k=u_(np.array(sumbu,float)); a=u_(np.cross(k,[.3,.2,.9])); b=np.cross(k,a); e=np.linspace(0,1,6)[:,None]
    for i in range(n): th=sebar_*np.sqrt(rg.uniform(0,1)); ph=rg.uniform(0,6.283); d=k*np.cos(th)+(a*np.cos(ph)+b*np.sin(ph))*np.sin(th); L=R*rg.uniform(.75,1.04); K.pipa(f'{nm}__{bahan2 if bahan2 and rg.random()<isi2 else bahan}',np.array(pusat)+d*L*e+np.array([0,-jatuh*L,0])*e**2,r*np.array([1.2,1,1,.9,.6,.25]),ns=3)
# ---------------- perisai ----------------
def garis_lonjong(a,b,p=2.): return lambda y:a*np.clip(1-np.abs(np.asarray(y)/b)**p,0,1)**(1/p)
def bentuk_garis(lebar,y0,y1,cekung=.040,tulang=0.,lengkung=0.,tw=.016,relief=None):
    """muka perisai dari setengah lebar(y) antara y0 (bawah) dan y1 (atas). cekung: sisi mundur; lengkung: ujung atas dan bawah mundur; tulang: rusuk tegak di tengah"""
    m,h=(y0+y1)/2,(y1-y0)/2; wm=max(float(np.max(lebar(np.linspace(y0,y1,99)))),1e-3)
    def S(u,v): u,v=np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float)); y=m+h*np.sin(np.pi/2*np.clip(v,-1,1)); w=np.maximum(lebar(y),.0008); x=u*w; return np.stack([x,y,-cekung*(x/wm)**2-lengkung*((y-m)/h)**2+tulang*np.exp(-(x/tw)**2)+(relief(x,y) if relief else 0)],-1)
    S.kotak=(wm,y0,y1); return S
def perisai_kulit(K,S,TK=.006,**k):
    """perisai dari bentuk_garis; gambar muka dipetakan datar: x -wm..wm menjadi 0..1, y atas ke bawah menjadi 0..1. Hasil (dalam, belakang)"""
    wm,y0,y1=S.kotak; uv=lambda u,v:(lambda q:np.stack([.5+q[...,0]/(2*wm),(y1-q[...,1])/(y1-y0)],-1))(S(u,v)); perisai_papan(K,S,TK=TK,**{**dict(nu=33,nv=57,uv=uv),**k}); D,B_=dalam_dari(S); return D,B_(TK)
# ---------------- sisik berusuk dan rambut lebat ----------------
RUSUK=[0.]      # tinggi rusuk tegak di tengah sisik; diisi sebelum memanggil badan_lempeng, lalu dikembalikan ke 0
_s=open('/home/claude/zirah/bengkel/guanyu/toolkit.py').read(); _s=_s[_s.index('def lempeng('):_s.index('def sebar(')]; _a='cembung*(1-A**2)+miring*A'; assert _s.count(_a)==1; exec(compile(_s.replace(_a,'cembung*(1-A**2)+RUSUK[0]*(np.maximum(0,1-np.abs(A)/.45)[None,:]*np.clip(T*6,0,1)[:,None]*np.clip((1-T)*6,0,1)[:,None])[None]+miring*A'),'lempeng berusuk','exec'))
def rambut_sisi(H,bahan,turun,keluar=lambda t,v:.012*v,t0=58.,alur=46,dalam=.0016,ikal=0.,teb=.0060,nm='rambut_sisi',nu=181,nv=33,rapat=.0048,urut=1,geser=(0,.02,0)):
    """rambut lebat di bawah kubah rambut: dari t0 (derajat) lewat belakang ke sisi lain. turun(t): panjang; alur: jumlah helai"""
    q=H.tahap(nm,urut,geser); lu=lambda Q:(Q-[0,0,H.CZ])*[1,0,1]
    def F(a,v,g=1.): a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); t=W(t0)+(2*np.pi-2*W(t0))*(a+1)/2; p=H(t,0*t,rapat); d=np.stack([np.sin(t),0*t,np.cos(t)],-1); o=keluar(t,np.clip(v,0,1))+g*dalam*np.abs(np.sin(t*alur/2+ikal*np.sin(v*40)))*np.clip(v*5,0,1); p=p+d*o[...,None]; p[...,1]-=turun(t)*v-.004; return p
    H.Z.K.lembar(f'{q}__{bahan}',lambda a,v:F(a,v,0.),np.linspace(-1,1,49),np.linspace(0,1,9),-teb,teb-.0006,lu); H.Z.K.lembar(f'{q}__{bahan}',F,np.linspace(-1,1,nu),np.linspace(0,1,nv),-.0006,.0006,lu,tepi=False); return F
def rambut_gumpal(H,bahan,turun,luar,dalam=-.045,t0=62.,naik=.012,alur=46,ikal=.0035,nm='rambut_sisi',nu=181,nv=49,urut=1,geser=(0,.02,0)):
    """gumpalan rambut tebal di bawah kubah rambut, dari t0 (derajat) lewat belakang ke sisi lain: satu badan tertutup dengan kedua ujung membulat. turun(t): tinggi gumpalan; luar(t): tebal ke luar"""
    q=H.tahap(nm,urut,geser); a=np.linspace(-1,1,nu); f=np.linspace(0,2*np.pi,nv)[:-1]; A_,F_=np.meshgrid(a,f,indexing='ij'); t=W(t0)+(2*np.pi-2*W(t0))*(A_+1)/2; s_=np.sqrt(np.clip(1-np.abs(A_)**14,0,1))
    c,s=np.cos(F_),np.sin(F_); kotak=(np.abs(c)**2.6+np.abs(s)**2.6)**(-1/2.6); h=turun(t)/2; w=(luar(t)-dalam)/2; gel=ikal*np.clip(c+.35,0,1)*(np.sin(t*alur/2+1.9*np.sin(s*9))*np.sin(s*13+t*5)+.5*np.sin(t*alur*1.1+s*17))
    p=H(t,0*t,0.); d=np.stack([np.sin(t),0*t,np.cos(t)],-1); p=p+d*((luar(t)+dalam)/2+(w*c*kotak+gel)*s_)[...,None]; p[...,1]+=naik-h+h*s*kotak*s_
    n_=len(f); i,j=np.meshgrid(np.arange(nu-1),np.arange(n_),indexing='ij'); v=lambda i,j:(i*n_+j%n_).ravel(); I=np.concatenate([np.stack([v(i,j),v(i+1,j),v(i,j+1)],1),np.stack([v(i+1,j),v(i+1,j+1),v(i,j+1)],1)]); Q=p.reshape(-1,3); fn=np.cross(Q[I[:,1]]-Q[I[:,0]],Q[I[:,2]]-Q[I[:,0]]); N_=np.zeros_like(Q); [np.add.at(N_,I[:,k_],fn) for k_ in range(3)]; C_=np.repeat(p.mean(1,keepdims=True),n_,1).reshape(-1,3)
    if (N_*(Q-C_)).sum()<0: I=I[:,::-1]; N_=-N_
    H.Z.K.tambah(f'{q}__{bahan}',(Q,u_(N_+1e-12),I))
def _permukaan_kepala(s): return Kulit(np.minimum(s.B,.2),s.lo,s.h)
def _busur_wajah(s,KL,phi,geser=0.,o=0.,turun=.0):
    """garis bingkai wajah: phi 0 = di atas dahi, 90 = depan telinga, 130 = rahang; geser = mundur dari garis itu (m)"""
    phi=np.asarray(phi,float); a=W(phi); p=np.stack([.092*np.sin(a),.000+.078*np.cos(a)-turun,.088-.078*np.sin(a)**2-.015*np.clip(-np.cos(a),0,1)],-1); ke=u_(np.stack([.15*np.sin(a),.75*np.clip(np.cos(a),0,1),0*a-.70],-1)); return KL.tempel(p+ke*np.asarray(geser)[...,None],o,8)
def _pita_wajah(s,bahan,phi=118.,g0=0.,g1=.03,o=.001,teb=.0014,nm='pita_wajah',urut=5,geser=(0,.03,.08),nu=61,nv=7,turun=0.,relief=None,bentuk=None):
    """pita yang membingkai wajah dari rahang lewat dahi ke rahang lain"""
    KL=s.permukaan_kepala(); q='kabuto_'+nm; s.HT.setdefault(q,(urut,list(geser),0,1)); A=np.linspace(-phi,phi,nu); V=np.linspace(0,1,nv); P=np.stack([s.busur_wajah(KL,A,0*A+g0+(g1-g0)*v,o,turun) for v in V],1); P=N.gaussian_filter1d(P,1.2,axis=0,mode='nearest'); f=RG((A/phi,V),P,bounds_error=False,fill_value=None); F=lambda a,v:(lambda a,v:f(np.stack([a,v],-1).reshape(-1,2)).reshape(a.shape+(3,)))(*np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float))); s.K.lembar(f'{q}__{bahan}',F,A/phi,V,0.,teb,lambda Q:Q-[0,0,-.02]); return F,KL
def _surai(s,bahan,n=1500,phi=(-128,128),g=(.010,.045),panjang=lambda p:.15+0*p,keluar=1.,naik=.35,maju=.10,jatuh=.35,r=.0011,nm='surai',urut=4,geser=(0,.08,-.05),seed=4,bahan2=None,isi2=.3,o=.002,turun=0.,acak=.16,m=6):
    """helai surai yang memancar mengelilingi wajah. phi dalam derajat; g = jarak mundur dari garis wajah"""
    KL=s.permukaan_kepala(); q='kabuto_'+nm; s.HT.setdefault(q,(urut,list(geser),0,1)); rg=np.random.default_rng(seed); ph=rg.uniform(*phi,n); gg=rg.uniform(*g,n); P=s.busur_wajah(KL,ph,gg,o,turun); n_=KL.n(P); a=W(ph); rad=np.stack([np.sin(a),np.cos(a),0*a],1); d=u_(n_*keluar*.6+rad*keluar+np.array([0,naik,maju])+rg.normal(0,acak,(n,3))); L=panjang(ph)*rg.uniform(.72,1.05,n); e=np.linspace(0,1,m)
    for i in range(n): s.K.pipa(f'{q}__{bahan2 if bahan2 and rg.random()<isi2 else bahan}',P[i]+d[i]*(L[i]*e)[:,None]+np.array([0,-1.,-.15])*(jatuh*L[i]*e**2)[:,None],r*np.interp(e,[0,.5,1],[1.,.85,.25]),ns=3)
    return s
def tirai_tengkuk(H,bahan,lebar,panjang,relief=None,nm='tengkuk',teb=.0040,ruang=.007,o=.004,nu=81,nv=81,urut=3,geser=(0,-.03,-.06),y0=None,lipat=0.,nl=5):
    """juluran dari tepi belakang helm yang jatuh di tengkuk dan punggung, selalu di luar pakaian. lebar(v): setengah lebar"""
    s=H.Z; q=H.tahap(nm,urut,geser); U=np.minimum(s.B,.2); pb=H(np.pi,.04,o); y0=pb[1] if y0 is None else y0; A=np.linspace(-1,1,33); V=np.linspace(0,1,45); a,v=np.meshgrid(A,V,indexing='ij'); x=a*lebar(v); y=y0-panjang*v; r=radius(U,s.lo,s.h,np.stack([x,y,0*x+.01],-1),np.repeat(np.repeat([[[0,0,-1.]]],33,0),45,1),.36); z=.01-r-ruang; z=np.where(r<1e-4,np.nan,z); m=np.where(np.isfinite(z),z,0.).min(0); z=np.where(np.isfinite(z),z,m[None]+.02)
    zh=np.stack([H(np.pi-a_*.085/H.AX*.9,.04,o)[2] for a_ in A]); k=np.clip(v/.16,0,1); z=np.minimum(z,zh[:,None]*(1-k)+z*k); z[:,0]=zh
    for j in range(1,45): z[:,j]=np.minimum(z[:,j],z[:,j-1]+.0042)
    g=N.gaussian_filter(z,(1.5,2.),mode='nearest'); g[:,1:]=np.minimum(g,z+.0035)[:,1:]; f=RG((A,V),g,bounds_error=False,fill_value=None)
    def F(a,v,o_=0.): a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); zz=f(np.stack([np.clip(a,-1,1),np.clip(v,0,1)],-1).reshape(-1,2)).reshape(a.shape); return np.stack([a*lebar(v),y0-panjang*v,zz-o_-(relief(a,v) if relief else 0.)-lipat*(.5+.5*np.sin(a*nl*np.pi))*np.clip(v*4,0,1)],-1)
    s.K.lembar(f'{q}__{bahan}',F,np.linspace(-1,1,nu),np.linspace(0,1,nv),0.,teb,lambda Q:0*Q-[0,0,1.]); return F
# ---------------- lukisan kulit berbintik dan gulungan kain ----------------
def cat_kulit(w,h,dasar,bintik=None,n=420,besar=(5,10),seed=3,roset=True,tepi_gelap=0.,bulu_=26000,perut=None,ragam=11):
    """gambar kulit berbulu pendek: dasar (r,g,b), bintik gelap berbentuk roset. perut: warna di kedua sisi"""
    rng=np.random.default_rng(seed); im=kanvas(w,h,tuple(dasar)); d=ImageDraw.Draw(im); W_,H_=im.size; D0=np.array(dasar,float)
    for _ in range(bulu_): x,y=rng.uniform(0,W_),rng.uniform(0,H_); q=abs(x/W_-.5)*2; c=D0*(1-tepi_gelap*q**2) if perut is None else D0*(1-q**3)+np.array(perut)*q**3; c=c+rng.normal(0,ragam); d.line([x,y,x+rng.normal(0,2.5),y+rng.uniform(8,20)],fill=tuple(int(np.clip(v,0,255)) for v in c),width=2)
    if bintik:
        T=[]
        for _ in range(n*30):
            x,y=rng.uniform(0,W_),rng.uniform(0,H_); r=rng.uniform(*besar)*2
            if all((x-a)**2+(y-b)**2>((r+c)*1.22)**2 for a,b,c in T): T.append((x,y,r))
            if len(T)>=n: break
        for x,y,r in T:
            if roset:
                d.ellipse([x-r*.62,y-r*.62,x+r*.62,y+r*.62],fill=tuple(int(v*.78) for v in dasar)); k=rng.integers(3,5); a0=rng.uniform(0,6.28)
                for i in range(k): a=a0+i*2*np.pi/k; rr=r*rng.uniform(.30,.42); cx,cy=x+np.cos(a)*r*.66,y+np.sin(a)*r*.66; d.ellipse([cx-rr*1.15,cy-rr,cx+rr*1.15,cy+rr],fill=bintik)
            else: d.ellipse([x-r*.55,y-r*.5,x+r*.55,y+r*.5],fill=bintik)
    return im
def _peta_silinder(s,nama_,y0,y1):      # koordinat gambar mengelilingi badan: u 0..1 dari punggung lewat kanan pemakai, dada = .5; v 0 di y1 (atas)
    for n in nama_:
        m=s.J[n]; V,Nn,F_=np.asarray(m[0]),np.asarray(m[1]),np.asarray(m[2]); w=s.W.get(n); u=.5+np.arctan2(V[:,0],V[:,2]-s.CZ)/(2*np.pi); v=np.clip((y1-V[:,1])/(y1-y0),0,1); uf=u[F_]; jl=(uf.max(1)-uf.min(1))>.5; G=F_.copy(); k=G[jl]; kiri_=u[k]<.5; id_=np.unique(k[kiri_]); pt=np.full(len(V),-1); pt[id_]=len(V)+np.arange(len(id_)); k=np.where(kiri_,pt[k],k); G[jl]=k; u2=np.r_[u,np.ones(len(id_))]; s.J[n]=(np.vstack([V,V[id_]]),np.vstack([Nn,Nn[id_]]),G,np.stack([u2,np.r_[v,v[id_]]],1)); s.W[n]=np.concatenate([w,w[id_]]) if isinstance(w,np.ndarray) else w
    return s
def _gulungan(s,nm,bahan,y,n=3,r=.014,jarak=.018,seed=2,pang=1.,kusut=.0025,medan=True,t_simpul=None):
    """kain yang dililit tebal di pinggang: n gulungan bertumpuk, sedikit bersilang"""
    T=TabungBadan(np.minimum(s.B,.2),s.lo,s.h,s.CZ,y-jarak*n-.06,y+.06,.0,None,None); a=np.linspace(0,2*np.pi,73)[:-1]; rg=np.random.default_rng(seed)
    for i in range(n): f=rg.uniform(0,6.28); yy=y-jarak*(i+.5)+.28*jarak*np.sin(a+f); rr=T.r(a,yy)+r*.72+kusut*np.sin(a*7+f)*np.sin(a*3+f*2); s.K.pipa(f'{nm}__{bahan}',np.stack([rr*np.sin(a),yy,T.CZ+rr*np.cos(a)],1),r*(1+.10*np.sin(a*5+f)),True,ns=10)
    if t_simpul is not None: q=np.array([W(t_simpul)]); yy=y-jarak*n/2; R=float(T.r(q,np.array([yy]))[0]); s.K.bola(f'{nm}__{bahan}',np.array([(R+r*1.5)*np.sin(q[0]),yy,T.CZ+(R+r*1.5)*np.cos(q[0])]),r*1.6,(1.2,.9,.9),2)
    if medan: s.tambah_medan((nm,))
    return s
def _bahu_atas(s,x,z,o=0.):      # titik di permukaan bahu, dicari dari bawah ke atas pada denah (x,z)
    U=np.minimum(s.B,.2); x,z=np.broadcast_arrays(np.asarray(x,float),np.asarray(z,float)); r=radius(U,s.lo,s.h,np.stack([x,0*x-.30,z],-1),np.repeat([[0,1.,0]],len(x),0),.24); return np.stack([x,-.30+r+o,z],-1)
# ---------------- jimat, sandal, senapan ----------------
def _jimat(s,nm,bahan,daftar,tb=.0070,tepi=None,medan=False,luar_lengan=False):
    """kotak kulit berisi tulisan doa yang dijahit di baju. daftar: (t derajat, y, setengah lebar, setengah tinggi[, putar derajat])"""
    U=np.minimum(s.B,s.L) if luar_lengan else np.minimum(s.B,.2)
    for t,y,w,h,*pt in daftar:
        d=np.array([np.sin(W(t)),0,np.cos(W(t))]); c=np.array([0,y,s.CZ]); p=c+d*float(radius(U,s.lo,s.h,c[None],d[None],.42)[0]); g=lambda q:u_(np.mean([np.stack([sampel(U,s.lo,s.h,q+e+b)-sampel(U,s.lo,s.h,q-e+b) for e in np.eye(3)*.010],-1) for b in np.array([[0,0,0],[0,.5*h,0],[0,-.5*h,0]])],0)+1e-9)
        n=g(p); u=u_(np.cross([0,1.,0],n)); v=np.cross(n,u)
        if pt: cs,sn=np.cos(W(pt[0])),np.sin(W(pt[0])); u,v=u*cs+v*sn,v*cs-u*sn
        q=np.array([p+u*a*w*.9+v*b*h*.9 for a in(-1,0,1) for b in(-1,0,1)]); dd=-sampel(U,s.lo,s.h,q).min(); p=p+n*(max(dd*.75,0)+.0006); ke=lambda Q,p=p,u=u,v=v,n=n:p+Q[:,:1]*u+Q[:,1:2]*v+Q[:,2:]*n; keping(s.K,f'{nm}__{bahan}',bulatkan(w*2,h*2,min(w,h)*.22),-.003,tb,ke,min(.0016,min(w,h)*.17))
        if tepi: e=np.array(bulatkan(w*1.72,h*1.72,min(w,h)*.2)); s.K.pipa(f'{nm}__{tepi}',ke(np.c_[e,0*e[:,0]+tb]),.0008,True,ns=4)
    if medan: s.tambah_medan((nm,))
    return s
def _punggung_kaki(s,x,z,o=.0015):      # titik di atas kaki kiri pada denah (x,z), diangkat o
    U=np.minimum(s.B,.2); x,z=[np.atleast_1d(np.asarray(q,float)) for q in(x,z)]; r=radius(U,s.lo,s.h,np.stack([x,0*x+yF-.004,z],-1),np.repeat([[0,1.,0]],len(x),0),.115); return np.stack([x,yF-.004+r+o,z],-1)
def _denah_kaki(s):      # denah telapak kiri: pusat x tiap z, tumit, dan ujung jari
    k=int((yF+.012-s.lo[1])/s.h); M=np.asarray(s.dT[:,k])<0; i,j=np.nonzero(M); x=s.lo[0]+s.h*i; z=s.lo[2]+s.h*j; q=x>.01; x,z=x[q],z[q]; return x,z
def _sandal(s,nm,sol='sol',tali='tali_kulit',tebal=.0060,lebih=.0050,jenis='jepit',lebar=.0060,ikat=0,logam=None):
    """sandal kulit. jenis: 'jepit' (tali di antara dua jari) atau 'silang' (dua tali bersilang); ikat = jumlah lilitan tali di pergelangan"""
    o=s.iris(yF-.04,yF+.06); g=o.g; j0=int((yF-g.lo[1])/g.h); al=N.gaussian_filter(np.minimum(o.B,.2)[:,j0:j0+9].min(1),1.6)-lebih; a3=np.repeat(al[:,None,:],g.n[1],1); q=np.abs(o.Y-(yF+.0005-tebal/2))-tebal/2; s.kulit(f'{nm}__{sol}',g,(np.sqrt(np.maximum(a3+.003,0)**2+np.maximum(q+.002,0)**2)-.0025+np.minimum(np.maximum(a3+.003,q+.002),0)).astype(F4),4200)
    x,z=s.denah_kaki(); z0,z1=z.min(),z.max(); L=z1-z0; px=lambda f,b:(lambda m:(x[m].min()+(x[m].max()-x[m].min())*b))(np.abs(z-(z0+L*f))<.006); K2=Kaku()
    def tali_(P_,w=lebar,tb=.0022): p=np.array([s.punggung_kaki(px(f,b) if 0<=b<=1 else px(f,.5)+(b-.5)*(px(f,1.)-px(f,0.)),z0+L*f)[0] if h is None else [px(f,min(max(b,0),1))+(b-min(max(b,0),1))*.03,yF+h,z0+L*f] for f,b,h in P_]); c=Cs(np.linspace(0,1,len(p)),p)(np.linspace(0,1,34)); U=np.minimum(s.B,.2); gr=lambda q:u_(np.stack([sampel(U,s.lo,s.h,q+e)-sampel(U,s.lo,s.h,q-e) for e in np.eye(3)*.005],-1)+1e-9); [c.__iadd__(gr(c)*np.clip(.0022-sampel(U,s.lo,s.h,c),-.004,.01)[:,None]*.8) for _ in range(14)]; n_=N.gaussian_filter1d(gr(c),2,axis=0,mode='nearest'); K2.isi(f'{nm}__{tali}',[Sj.pita(c,u_(np.cross(np.gradient(c,axis=0),n_)),tb,w)]); return c
    if jenis=='jepit': [tali_([(.79,.30 if True else b,None),(.66,.5+(b-.5)*.55,None),(.50,b,None),(.40,1.06 if b>.5 else -.06,.004)]) for b in(.96,.04)]; c=s.punggung_kaki(px(.79,.30),z0+L*.79)[0]; K2.pipa(f'{nm}__{tali}',np.array([c+[0,.001,0],c*[1,0,1]+[0,yF+.002,.004]]),.0026,ns=6)
    else: [tali_([(.72,1.06-b*1.12,.004),(.66,.98-b*.96,None),(.55,.5,None),(.44,.02+b*.96,None),(.38,-.06+b*1.12,.004)]) for b in(0.,1.)]
    if ikat:
        T,_=s.tungkai(yA+.075,yA+.010,.0014); t=np.linspace(0,2*np.pi,37)[:-1]; [K2.isi(f'{nm}__{tali}',[Sj.pita(np.vstack([(p:=T(t,0*t+.012+.018*i,.0004)),p[:1]]),np.repeat(T.d[None],37,0),.0022,lebar)]) for i in range(ikat)]
    for n,m in K2.hasil().items(): s.K.tambah(n,m); s.K.tambah(n,cermin([m])[0])
    return s
def senapan(T,nm,yb=-.98,yt=.50,jenis='lontak',kayu='kayu_popor',laras='besi_gelap',logam='kuningan',kunci='besi',gelang=3,popor_hias=None,penusuk=True,paku_=None,bayonet=False):
    """senapan tegak: pangkal popor di yb, moncong di yt, genggaman di y=0, pelatuk ke +x. jenis: 'sumbu', 'batu' (kunci batu api), 'lontak' (kunci tutup), 'balok' (Remington rolling block), 'baut' (Gras), 'arab' (moukahla: popor pipih, banyak gelang)"""
    yk=yb+.40; xl=-.0150; ar=jenis=='arab'; yp=yt-(.10 if jenis not in('balok',) else .22)
    if ar: T.loft(f'{nm}__{kayu}',[yb+.004,yb+.03,yb+.12,yb+.24,yb+.33,yk,yk+.08,yk+.22,yp],[.040,.036,.022,.006,.0,.0,0,0,0],[.060,.056,.038,.0200,.0190,.0210,.0190,.0150,.0115],[.0135,.0135,.0130,.0145,.0165,.0185,.0165,.0140,.0115],nj=16,pang=3.); T.loft(f'{nm}__{popor_hias or logam}',[yb-.012,yb-.010,yb+.006,yb+.008],[.041,.041,.040,.040],[.058,.063,.0625,.060],[.013,.0155,.0150,.0130],nj=16,pang=3.)
    else: T.loft(f'{nm}__{kayu}',[yb+.003,yb+.03,yb+.12,yb+.21,yb+.27,yb+.335,yk,yk+.10,yk+.25,yp],[.050,.047,.034,.015,.005,.001,0,0,0,0],[.0580,.0570,.0480,.0290,.0215,.0230,.0240,.0200,.0160,.0115],[.0185,.0195,.0190,.0165,.0155,.0185,.0200,.0175,.0150,.0115],nj=18,pang=2.6); T.loft(f'{nm}__{logam}',[yb-.002,yb,yb+.004,yb+.005],[.0505,.0505,.050,.050],[.0560,.0590,.0585,.0560],[.0170,.0192,.0190,.0175],nj=18,pang=2.6)
    T.loft(f'{nm}__{laras}',[yk-.035,yk-.033,yk+.02,yk+.20,yt-.004,yt,yt-.0005,yt-.03],xl,[.0100,.0150,.0150,.0128,.0098,.0094,.0066,.0060],[.0100,.0150,.0150,.0128,.0098,.0094,.0066,.0060],nj=16); T.loft(f'{nm}__{laras}',[yt-.045,yt-.043,yt-.036,yt-.034],xl-.0105,[.0010,.0035,.0035,.0010],.0016,nj=8)
    for i in range(gelang): q=(i+.5)/gelang if ar else (i+1)/(gelang+.15); y=yk+.10+(yp-yk-.10)*q-(0 if ar else .012); wy=np.interp(y,[yk+.10,yk+.25,yp],[.0200,.0160,.0115] if not ar else [.0185,.0150,.0115]); h=.0045 if ar else .0085; T.loft(f'{nm}__{logam}',[y-h,y-h+.0008,y+h-.0008,y+h],-.0075,np.array([.94,1,1,.94])*(wy*.5+.0195),np.array([.94,1,1,.94])*(max(wy,.0125)+.0016),nj=18,pang=2.5)
    if penusuk: T.pipa(f'{nm}__{laras}',np.array([[.0135,yk+.16,0],[.0105,yp-.02,0],[.0030,yt-.012,0]]),.0030,ns=6); T.bola(f'{nm}__{laras}',[.0030,yt-.010,0],.0046,(1,1.4,1),1)
    # kunci di sisi kanan, pelindung pelatuk, dan pelatuk
    sz=1; z0=.0185 if not ar else .0170; datar=lambda Q:np.stack([Q[:,0],Q[:,1]+yk,sz*(z0+Q[:,2])],1)
    if jenis in('lontak','batu','arab','sumbu'): keping(T,f'{nm}__{kunci}',[(-.012,-.070),(.006,-.078),(.012,-.045),(.012,.030),(.004,.052),(-.012,.046)],-.003,.0034,datar,.0010)
    if jenis=='lontak': keping(T,f'{nm}__{kunci}',[(-.003,-.026),(.007,-.022),(.002,-.004),(-.014,.004),(-.034,-.004),(-.040,-.020),(-.033,-.022),(-.026,-.010),(-.014,-.010)],.0036,.0095,datar,.0012); T.bola(f'{nm}__{kunci}',[xl-.014,yk-.002,z0-.002],.0050,(1,1,1),1)
    if jenis in('batu','arab'): keping(T,f'{nm}__{kunci}',[(-.002,-.030),(.008,-.026),(.003,-.006),(-.016,.000),(-.030,.006),(-.040,.002),(-.041,-.008),(-.028,-.010),(-.016,-.014)],.0036,.0092,datar,.0012); keping(T,f'{nm}__{kunci}',[(-.012,.018),(-.006,.018),(-.006,.034),(-.014,.036),(-.040,.028),(-.041,.021)],.0036,.0110,datar,.0010); T.bola(f'{nm}__batu_api',[-.037,yk+.006,z0+.0065],.0042,(.7,1.4,.7),1)
    if jenis=='sumbu': T.pipa(f'{nm}__{kunci}',np.array([[.002,yk-.050,z0+.006],[-.020,yk-.046,z0+.006],[-.040,yk-.024,z0+.006],[-.036,yk+.004,z0+.006]]),.0032,ns=7)
    if jenis=='balok': T.loft(f'{nm}__{laras}',[yk-.085,yk-.082,yk-.01,yk+.022,yk+.024],-.006,[.020,.0265,.0265,.0250,.020],[.0165,.0200,.0205,.0200,.0165],nj=16,pang=4.); [keping(T,f'{nm}__{kunci}',[(-.022,y-.012),(-.022,y+.010),(-.046,y+.002),(-.052,y-.012),(-.046,y-.016)],-.0065,.0065,lambda Q:np.stack([Q[:,0],Q[:,1]+yk,Q[:,2]],1),.0012) for y in(-.050,-.020)]
    if jenis=='baut': T.loft(f'{nm}__{laras}',[yk-.120,yk-.117,yk-.02,yk+.03,yk+.032],xl,[.0110,.0150,.0158,.0158,.0130],[.0110,.0150,.0158,.0158,.0130],nj=14); T.pipa(f'{nm}__{kunci}',np.array([[xl,yk-.050,.010],[xl+.004,yk-.050,.034],[xl+.014,yk-.050,.050]]),.0042,ns=7); T.bola(f'{nm}__{kunci}',[xl+.018,yk-.050,.055],.0088,(1,1,1),2)
    T.pipa(f'{nm}__{logam}',np.array([[.021,yk-.115,0],[.040,yk-.098,0],[.046,yk-.066,0],[.042,yk-.036,0],[.021,yk-.022,0]]),.0028,ns=6); T.pipa(f'{nm}__{kunci}',np.array([[.018,yk-.062,0],[.030,yk-.066,0],[.038,yk-.058,0]]),.0022,ns=6)
    if paku_: q=np.array([[x,y] for y in np.linspace(yb+.03,yb+.19,9) for x in np.linspace(-.5,.5,3)]); cx=np.interp(q[:,1],[yb,yb+.12,yb+.21],[.050,.034,.015]); wx=np.interp(q[:,1],[yb,yb+.12,yb+.21],[.050,.040,.022]); zz=np.interp(q[:,1],[yb,yb+.12,yb+.21],[.0190,.0188,.0165]); [paku(T,f'{nm}__{paku_}',np.stack([cx+q[:,0]*wx,q[:,1],sg*(zz-.0009)],1),np.repeat([[0,0,sg*1.]],len(q),0),.0030,.0014) for sg in(1,-1)]
    if bayonet: T.loft(f'{nm}__{kunci}',[yt-.055,yt-.053,yt+.004,yt+.006],xl,[.0115,.0125,.0125,.0115],[.0115,.0125,.0125,.0115],nj=12); T.loft(f'{nm}__{kunci}',[yt-.02,yt+.02,yt+.05,yt+.44,yt+.47],[xl+.020,xl+.024,xl+.022,xl+.020,xl+.020],[.004,.005,.0085,.0055,.0005],[.003,.0035,.0040,.0025,.0005],nj=8)
for _n,_f in dict(ikat_kepala=_ikat_kepala,umbai_badan=_umbai_badan,tudung_turun=_tudung_turun,permukaan_kepala=_permukaan_kepala,busur_wajah=_busur_wajah,pita_wajah=_pita_wajah,surai=_surai,peta_silinder=_peta_silinder,gulungan=_gulungan,bahu_atas=_bahu_atas,tali_sudut=_tali_sudut,kain_lilit=_kain_lilit,jatuhan=_jatuhan,celemek=_celemek,helaian=_helaian,lengan_atas=_lengan_atas,di_anggota=_di_anggota,pasang_anggota=_pasang_anggota,gelang=_gelang,umbai=_umbai,kalung_manik=_kalung_manik,sorban=_sorban,rambut_keriting=_tembolok('rambut_keriting',_rambut_keriting),jimat=_jimat,punggung_kaki=_punggung_kaki,denah_kaki=_denah_kaki,sandal=_sandal).items(): setattr(Zirah,_n,_f)
Helm.bulu_hias=_bulu_hias
# ---------------- kain tempelan, pita lebar, petak kain, dan pedang kaskara ----------------
Zirah.mulut=True
def _jalur_kain(s,nm,bahan,t0,x,w,y0,y1,off=.0010,teb=.0018,nu=9,nv=None,halus=(.8,.8),sudut=0.):
    """kain yang dijahit di permukaan baju, jatuh lurus. t0: arah pandang (derajat); x: geseran ke samping (angka atau fungsi y); w: setengah lebar; sudut: miring (derajat)"""
    U=np.minimum(s.B,.2) if abs(np.sin(W(t0)))>.8 else np.minimum(s.B,s.L); d=np.array([np.sin(W(t0)),0,np.cos(W(t0))]); u=np.array([d[2],0,-d[0]]); fx=x if callable(x) else (lambda y:x+0*y); A=np.linspace(-1,1,nu); V=np.linspace(0,1,nv or max(5,int(abs(y1-y0)/.008))); a,v=np.meshgrid(A,V,indexing='ij'); y=y0+(y1-y0)*v; o=fx(y)[...,None]*u+(a*w)[...,None]*u+np.stack([0*y,y+a*w*np.tan(W(sudut)),0*y+s.CZ],-1); D=np.broadcast_to(d,o.shape).copy(); r=radius(U,s.lo,s.h,o,D,.42); r=np.maximum(N.gaussian_filter(r,halus,mode='nearest'),r-.0008)+off; I_=RG((A,V),o+D*r[...,None],bounds_error=False,fill_value=None)
    s.K.lembar(f'{nm}__{bahan}',lambda p,q:(lambda p,q:I_(np.stack([p,q],-1).reshape(-1,2)).reshape(p.shape+(3,)))(*np.broadcast_arrays(np.asarray(p,float),np.asarray(q,float))),A,V,0.,teb,lambda Q:0*Q+d); return s
def halus_tetap(c,sig):      # haluskan di sepanjang sumbu 0, tetapi kedua ujungnya tidak memendek
    k=min(int(4*sig+1),len(c)-1); q=np.concatenate([2*c[:1]-c[k:0:-1],c,2*c[-1:]-c[-2:-k-2:-1]]); return N.gaussian_filter1d(q,sig,axis=0,mode='nearest')[k:-k]
def _tali_badan_utuh(s,nm,bahan,titik_,w=.008,teb=.0024,off=.0012,n=50):
    """tali kulit yang menempel di permukaan lewat titik-titik; ujungnya tepat di titik pertama dan terakhir, supaya dua bagian tali bertemu di bahu"""
    p=np.array(titik_,float); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; c=Cs(L,p)(np.linspace(0,L[-1],n)) if len(p)>2 else p[0]+(p[1]-p[0])*np.linspace(0,1,n)[:,None]; U=np.minimum(getattr(s,'BT',s.B),s.L); g=lambda q:u_(np.stack([sampel(U,s.lo,s.h,q+e)-sampel(U,s.lo,s.h,q-e) for e in np.eye(3)*.006],-1)+1e-9)
    for _ in range(25): c=c-g(c)*(np.clip(sampel(U,s.lo,s.h,c)-off-teb/2,-.03,.03))[:,None]*.8; c=halus_tetap(c,1.)
    N_=N.gaussian_filter1d(g(c),2,axis=0,mode='nearest'); s.K.isi(f'{nm}__{bahan}',[Sj.pita(c,u_(np.cross(np.gradient(c,axis=0),N_)),teb,w)]); return c,N_
def _pita_lebar(s,nm,bahan,titik_,w=.030,off=.0016,teb=.0026,nu=7,n=70,lipat=0.,garis=None):
    """pita kain lebar yang melilit badan lewat titik-titik (derajat, y) atau (x, y, z); tiap sisinya menempel di permukaan. garis=(bahan, a0, a1): jalur warna lain"""
    K0=s.K; s.K=Kaku(); c,N_=(s.tali_badan if len(titik_[0])==3 else s.tali_sudut)('_','_',titik_,w=w*2,teb=teb,off=off,n=n); s.K=K0; U=np.minimum(getattr(s,'BT',s.B),s.L); g=lambda q:u_(np.stack([sampel(U,s.lo,s.h,q+e)-sampel(U,s.lo,s.h,q-e) for e in np.eye(3)*.006],-1)+1e-9); sb=u_(np.cross(np.gradient(c,axis=0),N_)); A=np.linspace(-1,1,nu); Q=c[None]+sb[None]*(A*w)[:,None,None]
    for _ in range(18): Q=Q-g(Q)*np.clip(sampel(U,s.lo,s.h,Q)-off,-.02,.02)[...,None]*.7; Q=halus_tetap(N.gaussian_filter1d(Q,.5,axis=0,mode='nearest').swapaxes(0,1),1.).swapaxes(0,1)
    d=sampel(U,s.lo,s.h,Q); Q=Q+g(Q)*np.maximum(off-d,0)[...,None]; n3=N.gaussian_filter(g(Q),(1.,2.,0),mode='nearest'); Q=Q+n3*(lipat*(.5+.5*np.sin(A*7)))[:,None,None]; V=np.linspace(0,1,n); I_=RG((A,V),Q,bounds_error=False,fill_value=None); F=lambda p,q:(lambda p,q:I_(np.stack([p,q],-1).reshape(-1,2)).reshape(p.shape+(3,)))(*np.broadcast_arrays(np.asarray(p,float),np.asarray(q,float)))
    def pasang(b,a,o,tb): U_,V_=np.meshgrid(a,V,indexing='ij'); S=F(U_,V_); m=normal(F,U_,V_); k=-1. if (m*RG((A,V),n3,bounds_error=False,fill_value=None)(np.stack([U_,V_],-1).reshape(-1,2)).reshape(S.shape)).sum()<0 else 1.; s.K.lembar(f'{nm}__{b}',F,a,V,o,tb,lambda Q,m=m*k:m)
    pasang(bahan,A,0.,teb)
    if garis: pasang(garis[0],np.linspace(garis[1],garis[2],3),.0004,teb)
    return c,N_
def _peta_kain(s,nama_,petak):
    """koordinat gambar berulang untuk baju: petak = ukuran satu gambar (m). Badan dipetakan mengelilingi sumbunya, lengan mengelilingi lengan"""
    for n in nama_:
        m=s.J[n]; V,Nn,F_=np.asarray(m[0]),np.asarray(m[1]),np.asarray(m[2]); w=s.W.get(n); q=V*np.array([1,1,1]); aX=np.abs(V[:,0]); sg=np.where(V[:,0]<0,-1.,1.); Q=np.stack([aX,V[:,1],V[:,2]],1); k1=np.clip((Q-SH)@AF1,0,AL1); k2=np.clip((Q-EL)@AF2,0,AL2); d1=np.linalg.norm(Q-SH-k1[:,None]*AF1,axis=1); d2=np.linalg.norm(Q-EL-k2[:,None]*AF2,axis=1); dk=d2<d1; ax=np.where(dk[:,None],AF2,AF1); pg=np.where(dk[:,None],EL,SH); al=np.where(dk,AL1+k2,(Q-SH)@AF1); su=u_(np.array([1.,0,0])-ax*ax[:,:1]); sv=np.cross(ax,su); r=Q-pg; th=np.arctan2((r*sv).sum(1),(r*su).sum(1)); lengan_=(np.minimum(d1,d2)<.115)&(aX>.172)&(al>.035); lengan_&=~((V[:,1]<-.56)&((u_(r-ax*(r*ax).sum(1)[:,None])*Nn*np.stack([sg,0*sg+1,0*sg+1],1)).sum(1)<.25))      # rok di dekat tangan menghadap ke lengan: itu badan, bukan lengan
        t=np.arctan2(V[:,0],V[:,2]-s.CZ); mB=max(1,round(2*np.pi*.150/petak)); mL=max(1,round(2*np.pi*.062/petak)); ub,vb=t/(2*np.pi)*mB,-V[:,1]/petak; ul,vl=sg*th/(2*np.pi)*mL,al/petak; tl=lengan_[F_].sum(1)>=2; u=np.where(tl[:,None],ul[F_],ub[F_]); v=np.where(tl[:,None],vl[F_],vb[F_]); M=np.where(tl,mL,mB)[:,None]; u=u-M*np.round((u-u[:,:1])/M)
        kk=np.stack([F_.ravel(),np.round(u.ravel()*64).astype(int),np.repeat(tl,3).astype(int)],1); _,i0,iv=np.unique(kk,axis=0,return_index=True,return_inverse=True); id_=F_.ravel()[i0]; s.J[n]=(V[id_],Nn[id_],iv.reshape(-1,3),np.stack([u.ravel()[i0],v.ravel()[i0]],1)); s.W[n]=w[id_] if isinstance(w,np.ndarray) else w
        if s.W[n] is None: del s.W[n]
    return s
def _kaskara(s,nm,kulit='kulit_sarung',logam='kuningan',besi='besi',tali='tali_kulit',gagang_='gagang',bahu=-1,**k):
    """pedang kaskara dalam sarung yang melebar seperti daun (Penn AF3365), disandang dari satu bahu ke pinggul seberang"""
    K0=s.K; s.K=Kaku(); s.sabuk('_','_',y=getattr(s,'ys',-.600),w=.0120,tebal=.0010,ujung=0); s.K=K0      # garis bantu tempat tali bahu bertemu sarung, tidak terlihat
    LB=.895; KP=Kaku(); g=sarung_pedang(KP,LB,[(0,.0200),(.45,.0210),(.66,.0265),(.80,.0345),(.88,.0290),(.90,.0265),(1,.0120)],kulit=kulit,logam=logam,gelang=(.12,.32),nm=nm,gelang_h=.008,ujung=.050,lebih=.0022,tt=.0070,mulut=.040)
    for s0 in np.r_[np.arange(.060,.105,.011),np.arange(.145,.300,.011)]: w=.0222; KP.pipa(f'{nm}__{kulit}',np.stack([np.linspace(-w,w,9),.020+s0+.0035*np.array([0,1,0,1,0,1,0,1,0]),0*np.linspace(0,1,9)+.0078],1),.0011,ns=4)
    gagang_pedang(KP,f'{nm}__{gagang_}',GP=.050,w=.0125,t=.0098); palang_pedang(KP,f'{nm}__{besi}',.012,L=.078,h=.0062,t=.0078); KP.loft(f'{nm}__{besi}',[-.0610,-.0600,-.0540,-.0500,-.0490],0.,[.0060,.0195,.0205,.0120,.0110],[.0060,.0195,.0205,.0110,.0100],nj=22)
    akhir=k.pop('akhir',None); s.gantung(KP,g,sisi=1,**{**dict(pit=(56,62,68),yaw=(-12,-4,4),zz=(-.02,.02,.05),tali=tali,logam=logam),**k}); [s.pita_lebar(nm,tali,[(bahu*.100,-.140,-.004*z),(bahu*.064,-.230,.112*z),(-bahu*.050,-.410,.135*z),*([(-bahu*.140,-.545,.075*z),(-bahu*.168,-.600,.028*z)] if akhir is None else [(-bahu*.145,-.535,.080),(-bahu*.172,-.580,.0),akhir] if z>0 else [(-bahu*.110,-.505,-.125),akhir])],w=.0140,off=.0016,teb=.0030,n=50) for z in(1,-1)]; return s
for _n,_f in dict(tali_badan=_tali_badan_utuh,jalur=_jalur_kain,pita_lebar=_pita_lebar,peta_kain=_peta_kain,kaskara=_kaskara).items(): setattr(Zirah,_n,_f)
