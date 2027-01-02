# Alat bersama set gladiator dan hiasan kain potongan tepat. Dijalankan dari roman/kit.py.
def _med_kubah(H,f0=0.): return lambda x,y,o=0.: H(np.asarray(x,float)/.112,f0+np.asarray(y,float)/H.LP,o)      # bidang datar (x,y meter) yang ditempelkan di muka depan kubah
def relief_helm(H,KV,bahan,tinggi=.006,f=.35,n=(120,110),nm='hias',warna2=None):
    q=H.tahap(nm,17,(0,.02,.12)); relief_warna(H.K,q,_med_kubah(H,f),KV,bahan,tinggi,n=n); return H
def kisi_mata(H,bahan,t=30.,y=.0,R=.038,jarak=.0118,r=.0011,nm='topeng',bingkai=.0026):
    """dua bundaran kisi dari gelang-gelang kecil yang saling bersilang di depan mata; muka_helm jenis 'bulat' harus sudah melubangi lingkaran yang sama"""
    q=H.tahap(nm,12,[0,-.02,.17]); th=np.linspace(0,2*np.pi,15)[:-1]; n=int(R/jarak)+2
    for sg in(1,-1):
        for j in range(-n,n+1):
            for i in range(-n,n+1):
                a,b=(i+.5*(j%2))*jarak,j*jarak*.866
                if np.hypot(a,b)>R: continue
                x=a+jarak*.62*np.cos(th); z=b+jarak*.62*np.sin(th); k=np.minimum(1,(R+.0005)/np.maximum(np.hypot(x,z),1e-6)); H.K.pipa(f'{q}__{bahan}',H.Fm(sg*(W(t)+x*k/.115),y+z*k,.0006+.0004*(j%2)),r,True,ns=4)
        an=np.linspace(0,2*np.pi,49)[:-1]; H.K.pipa(f'{q}__{bahan}',H.Fm(sg*(W(t)+(R+.0016)/.115*np.cos(an)),y+(R+.0016)*np.sin(an),.0016),bingkai,True,ns=8)
    return H
def kerah_muka(H,bahan,lebar=.030,turun=.018,nm='topeng',tepi=None,sudut=None):      # bibir miring di bawah rahang yang menyambung tepi bawah pelindung muka
    q=H.tahap(nm,12,[0,-.02,.17]); sud,y1,ya=H.batas_m; sud=sudut or sud; F=lambda u,v,o=0.:(lambda t,v,o:H.Fm(t,0*t+y1,.0006)+np.stack([np.sin(t)*lebar*v,-turun*v**1.3+o,np.cos(t)*lebar*v],-1))(*KET(W(sud)*np.asarray(u,float),v,o))
    for o_,s_ in((.0014,1),(0.,-1)):
        S=F(np.linspace(-1,1,73)[:,None],np.linspace(0,1,7)[None],o_); m=kisi(S); H.K.tambah(f'{q}__{bahan}',m if m[1][:,1].sum()*s_>0 else (m[0],-m[1],m[2][:,::-1]))
    e=np.linspace(-1,1,73); H.K.pipa(f'{q}__{tepi or bahan}',F(e,0*e+1,.0007),.0024,ns=7); return H
def helm_pinggiran(Z,bahan,Yt=.176,Yb=.050,AX=.1020,AF=.1200,AB=.1230,depan=.070,samping=.070,belakang=.075,lengkung=.10,turun_b=.25,mata='kisi',t=31.,ym=.006,R=.0385,y1=-.148,dagu=.80,kerah=.026,nm_dinding='topeng',lubang=None):
    """helm gladiator berpinggiran: kubah, pinggiran lebar, pelindung muka dua daun, dinding belakang"""
    H=Helm(Z,AX=AX,AF=AF,AB=AB,Yb=Yb,Yt=Yt,pang=2.1,profil=PROFIL_BULAT); H.kubah(bahan,gulung=.0020); H.pinggiran_gladiator(bahan,depan=depan,samping=samping,belakang=belakang,lengkung=lengkung,turun_b=turun_b); H.leher_gladiator(bahan,panjang=Yb+.060,t0=88,keluar=.018,nm=nm_dinding)
    H.muka_helm(bahan,y1=y1,sudut=94,jenis='bulat',lubang=lubang or [(t,ym,R)],dagu=dagu,hidung_=.014); lubang or kisi_mata(H,bahan,t,ym,R); kerah and kerah_muka(H,bahan,kerah,kerah*.62); return H
def volut_dahi(H,bahan,f=.16,naik=.20,t=70.,nm='hias'): H.dahi_volut(bahan,f=f,naik=naik,t=t,nm=nm,urut=17,r=.0026,volut=.0150); return H
def ocrea_tinggi(Z,nm,bahan,y0=-.985,y1=-1.515,gambar=None,tali='tali_kulit',mekar=.030,lutut=-1.150):
    """pelindung kaki gladiator ringan: tabung di betis, busur tebal di lutut, lempeng yang melebar di depan paha"""
    L=y0-y1; xk=y0-lutut
    def rel(a,x): a_=a*.065; bus=xk+.022*(a/2.)**2; r=mekar*np.clip(1-x/(xk*.95),0,1)**1.35*(1-.25*(a/2.)**2); r=r+.0085*np.exp(-((x-bus)/.0095)**2)+.0025*np.exp(-((x-bus-.017)/.0035)**2)+.0025*np.exp(-((x-bus+.017)/.0035)**2); v=(x-(xk+.05))-.9*np.abs(a_); r=r+.0022*np.exp(-(v/.0030)**2)*(np.abs(a)<1.5)*(x>xk+.035); return r+(gambar(a_,x-xk) if gambar else 0)
    Z.pelindung_kaki(nm,bahan,y0=y0,y1=y1,sudut=116,lebih=.0060,relief=rel,tali=tali,n_tali=3,nu=41,nv=77); return Z
def wajah_bulat(cx,cy,r,h=.010):      # wajah timbul kecil sebagai fungsi (x,y)
    def f(x,y): X,Y=(x-cx)/r,(cy-y)/r; d=np.hypot(X,Y*.85); e=h*np.clip(1-d**2,0,1)**.5; e=e+h*.45*np.exp(-((X/.14)**2+((Y-.05)/.28)**2)); e=e-h*.45*sum(np.exp(-(((X-s*.34)/.15)**2+((Y+.18)/.11)**2)) for s in(1,-1)); e=e-h*.35*np.exp(-((X/.30)**2+((Y-.50)/.08)**2)); return np.where(d<1.,e,0)+h*.30*np.exp(-((d-1.08)/.10)**2)
    return f
# ---------------- hiasan kain: dipotong tepat dari jala kain ----------------
def _iris_medan(V,N_,B,U,F,g):      # sisakan g(V)>=0; bobot dan uv ikut ditafsirkan di garis potong
    d=g(U) if getattr(g,'uv',False) else g(V); k=d[F]>=0; full=k.all(1); none=~k.any(1); out=[F[full]]; F2=F[~full&~none]; k=d[F2]>=0; nV=[V]; nN=[N_]; nB=[B]; nU=[U]; n=len(V)
    for satu in(True,False):
        for i in range(3):
            pil=(k[:,i]==satu)&(k[:,(i+1)%3]!=satu)&(k[:,(i+2)%3]!=satu); f=F2[pil]
            if not len(f): continue
            a,b,c=f[:,i],f[:,(i+1)%3],f[:,(i+2)%3]; t1=(d[a]/(d[a]-d[b]))[:,None]; t2=(d[a]/(d[a]-d[c]))[:,None]; m=len(f)
            for t,q in((t1,b),(t2,c)): nV.append(V[a]+(V[q]-V[a])*t); nN.append(N_[a]+(N_[q]-N_[a])*t); nB.append(B[a]+(B[q]-B[a])*t); nU.append(U[a]+(U[q]-U[a])*t)
            p,q=np.arange(n,n+m),np.arange(n+m,n+2*m); n+=2*m; out+= [np.stack([a,p,q],1)] if satu else [np.stack([p,b,c],1),np.stack([p,c,q],1)]
    V,N_,B,U,F=np.concatenate(nV),np.concatenate(nN),np.concatenate(nB),np.concatenate(nU),np.concatenate(out); pk=np.unique(F); idx=np.full(len(V),-1); idx[pk]=np.arange(len(pk)); return V[pk],N_[pk],B[pk],U[pk],idx[F]
def _bagi_segitiga(V,N_,B,U,F):      # tiap segitiga menjadi empat
    e=np.sort(np.vstack([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]),1); u,iv=np.unique(e,axis=0,return_inverse=True); iv=iv.reshape(-1); n=len(F); m=lambda A:np.concatenate([A,(A[u[:,0]]+A[u[:,1]])/2]); a,b,c=(len(V)+iv[:n],len(V)+iv[n:2*n],len(V)+iv[2*n:])
    return m(V),m(N_),m(B),m(U),np.vstack([np.stack([F[:,0],a,c],1),np.stack([a,F[:,1],b],1),np.stack([c,b,F[:,2]],1),np.stack([a,b,c],1)])
def _hias_kain(s,nama,bahan,*syarat,o=.0009,halus=True,bagi=0):
    """menempelkan corak di kain: bagian jala `nama` yang memenuhi semua syarat(P)>=0 disalin, diangkat sedikit, dan diberi `bahan` lain. Tepinya tajam"""
    grup=nama.split('__')[0]; m=s.J[nama]; V,N_,F=np.asarray(m[0],float),np.asarray(m[1],float),np.asarray(m[2]).reshape(-1,3); U=np.asarray(m[3]) if len(m)>3 else np.zeros((len(V),2)); nama in s.W or s.W.__setitem__(nama,bobot_titik(V)); B=np.asarray(s.W[nama],float)
    for _ in range(bagi):
        ok=np.ones(len(F),bool)
        for g in syarat: d=g(U) if getattr(g,'uv',False) else g(V); ok&=(d[F]>-.012).any(1)
        F=F[ok]; pk,iv=np.unique(F,return_inverse=True); V,N_,B,U,F=_bagi_segitiga(V[pk],N_[pk],B[pk],U[pk],iv.reshape(-1,3))
    for g in syarat:
        if not len(F): break
        V,N_,B,U,F=_iris_medan(V,N_,B,U,F,g)
    if not len(F): print('  corak kosong',bahan); return s
    N_=u_(N_); q=f'{grup}__{bahan}'; baru=(V+N_*o,N_,F,U)
    if q in s.J: a=s.J[q]; s.J[q]=sambung([tuple(a[:3])+(np.asarray(a[3]) if len(a)>3 else np.zeros((len(a[0]),2)),),baru]); s.W[q]=np.concatenate([s.W[q],B])
    else: s.J[q]=baru; s.W[q]=B
    return s
Zirah.hias_kain=_hias_kain
def luar_kain(P): return 1.+0*P[:,0]
def pita_x(x0,x1): return (lambda P:np.abs(P[:,0])-x0,lambda P:x1-np.abs(P[:,0]))
def pita_y(a,b): return (lambda P:P[:,1]-min(a,b),lambda P:max(a,b)-P[:,1])
def lingkar(c,r,sumbu_=2,sisi=0):      # bundaran di kain: c = (x,y) untuk depan/belakang (sumbu 2) atau (z,y) untuk samping (sumbu 0)
    i=0 if sumbu_==2 else 2; return lambda P:r-np.hypot((np.abs(P[:,i]) if sumbu_==2 else P[:,i])-c[0],P[:,1]-c[1])
def _clavi(s,nama,bahan,x=.075,w=.016,y0=-9.,y1=9.): return s.hias_kain(nama,bahan,lambda P:np.abs(P[:,0])-(x-w/2),lambda P:(x+w/2)-np.abs(P[:,0]),lambda P:P[:,1]-y0,lambda P:y1-P[:,1])
Zirah.clavi=_clavi
