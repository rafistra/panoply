# Helm berparameter, dijalankan dari kit.py dengan exec. Semua bagian bernama kabuto_<x>__<bahan> dan punya urutan bongkar sendiri.
# t = sudut dari depan (kiri pemakai positif), f = 0 di tepi bawah kubah sampai 1 di puncak, menyusuri garis profilnya.
from scipy.interpolate import PchipInterpolator as Pc
SETENGAH_BOLA=[(np.sin(a),np.cos(a)) for a in np.linspace(0,np.pi/2,9)]
class Helm:
    def __init__(s,Z,AX=.1000,AF=.1180,AB=.1200,CZ=-.003,Yb=.014,Yt=.150,profil=SETENGAH_BOLA,pang=2.1,rim=None,condong=0.,relief=None):
        """profil: [(tinggi 0..1, jari-jari 0..1)]; rim(t): geseran tepi bawah (m); condong: puncak maju (m); relief(t,f): tonjolan (m)"""
        s.Z=Z; s.K=Z.K; s.AX,s.AF,s.AB,s.CZ,s.Yb,s.Yt,s.pang=AX,AF,AB,CZ,Yb,Yt,pang; s.rim=rim or (lambda t:0*t); s.condong=condong; s.relief=relief or (lambda t,f:0*t)
        p=np.array(profil,float); H=Yt-Yb; L=np.r_[0,np.cumsum(np.hypot(np.diff(p[:,0])*H,np.diff(p[:,1])*.11))]; L/=L[-1]; s.v_,s.r_=Pc(L,p[:,0]),Pc(L,p[:,1]); s.LP=float(np.sum(np.hypot(np.diff(s.v_(np.linspace(0,1,80)))*H,np.diff(s.r_(np.linspace(0,1,80)))*.11))); Z.helm=s
    def Re(s,t): a,c=np.abs(np.sin(t)),np.cos(t); return ((a/s.AX)**s.pang+(np.abs(c)/np.where(c>0,s.AF,s.AB))**s.pang)**(-1/s.pang)
    def dasar(s,t,f):
        t,f=np.broadcast_arrays(np.asarray(t,float),np.asarray(f,float)); g=np.clip(f,0,1); v=s.v_(g); r=s.Re(t)*np.maximum(s.r_(g),1e-4); y=s.Yb+(s.Yt-s.Yb)*v+s.rim(t)*np.clip(1-g/.40,0,1)**1.5+np.minimum(f,0)*s.LP; return np.stack([r*np.sin(t),y,s.CZ+r*np.cos(t)+s.condong*v**1.6],-1)
    def n(s,t,f): e=2e-3; t,f=np.broadcast_arrays(np.asarray(t,float),np.asarray(f,float)); f=np.minimum(f,1-3e-3); m=np.cross(s.dasar(t+e,f)-s.dasar(t-e,f),s.dasar(t,f+e)-s.dasar(t,f-e)); q=s.dasar(t,f)-[0,s.Yb,s.CZ]; m=u_(m); return m*np.sign((m*q).sum(-1,keepdims=True)+1e-9)
    def __call__(s,t,f,o=0.): t,f,o=np.broadcast_arrays(np.asarray(t,float),np.asarray(f,float),np.asarray(o,float)); return s.dasar(t,f)+s.n(t,f)*(o+s.relief(t,f))[...,None]
    def luar(s,Q): return Q-[0,s.Yb-.02,s.CZ]
    def tahap(s,nm,urut,geser): s.Z.HT.setdefault('kabuto_'+nm,(urut,list(geser),0,1)); return 'kabuto_'+nm
    def putar(s,nm,F,us,vs,teb=.0014,o=0.):      # cangkang dua sisi mengelilingi kepala, sambungannya halus
        U,V=np.meshgrid(us,vs,indexing='ij')
        for q,sg in((o+teb,1),(o,-1)):
            S=F(U,V,q); m=kisi(S); m=m if (m[1].reshape(S.shape)*s.luar(S)).sum()*sg>0 else (m[0],-m[1],m[2][:,::-1]); n=m[1].reshape(S.shape).copy()
            if abs(us[-1]-us[0])>6.28: n[0]=n[-1]=u_(n[0]+n[-1])
            s.K.tambah(nm,(m[0],n.reshape(-1,3),m[2],np.stack([(U-us[0])/(us[-1]-us[0]),(V-vs[0])/(vs[-1]-vs[0])],-1).reshape(-1,2)))
        S=np.stack([F(us,0*us+vs[0],o+teb),F(us,0*us+vs[0],o)],1); m=kisi(S); s.K.tambah(nm,m if m[1][:,1].sum()<0 else (m[0],-m[1],m[2][:,::-1]))
    def kubah(s,bahan,teb=.0014,nu=97,nv=25,nm='kubah',gulung=.0016,lapis='linen'):
        q=s.tahap(nm,50,[0,.13,0]); t=np.linspace(-np.pi,np.pi,nu); s.putar(f'{q}__{bahan}',s,t,np.linspace(0,1-2e-3,nv),teb); s.teb=teb
        if gulung: s.K.pipa(f'{q}__{bahan}',s(t[:-1],0*t[:-1],teb*.5),gulung,True,ns=6)
        if lapis: q=s.tahap('dalam',90,[0,0,0]); s.putar(f'{q}__{lapis}',lambda a,b,o:s(a,b,o),np.linspace(-np.pi,np.pi,49),np.linspace(.03,1-4e-3,13),.0022,-.0052)
        return s
    def pita_tegak(s,bahan,n=4,w0=.012,w1=.006,f0=.0,f1=.97,teb=.0014,fase=0.,paku_=None,jarak=.024,nm='pita',bentuk=None,tepi=None,o=.0002,cembung=.0012,sudut=None):
        """n pita dari tepi ke puncak; w0, w1 = setengah lebar bawah dan atas; bentuk(v) mengalikan lebar; sudut = daftar sudut sendiri (derajat)"""
        q=s.tahap(nm,30,[0,.10,.02]); T_=[fase+i*2*np.pi/n for i in range(n)] if sudut is None else [W(a) for a in sudut]
        for t0 in T_:
            def F(a,b,t0=t0): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); v=(b+1)/2; f=f0+(f1-f0)*v; w=(w0+(w1-w0)*v)*(bentuk(v) if bentuk else 1); r=np.maximum(s.Re(t0)*s.r_(np.clip(f,0,1)),.004); return s(t0+np.clip(a*w/r,-1.4,1.4),f,cembung*(1-a**2))
            s.K.lembar(f'{q}__{bahan}',F,np.linspace(-1,1,7),np.linspace(-1,1,25),o+getattr(s,'teb',.0014),teb,s.luar)
            if tepi: [s.K.pipa(f'{q}__{tepi}',F(0*v+sg,v)+s.n(t0,f0+(f1-f0)*(v+1)/2)*(o+getattr(s,'teb',.0014)+teb*.7),.0010,ns=5) for sg in(-1,1) for v in[np.linspace(-.99,.99,30)]]
            if paku_:
                m=max(2,int(s.LP*(f1-f0)/jarak)); v=np.linspace(-.93,.86,m); ts=(0,) if w0<.011 else (-.62,.62)
                for x in ts: p=F(0*v+x,v); N_=s.n(t0+0*v,f0+(f1-f0)*(v+1)/2); paku(s.K,f'{q}__{paku_}',p+N_*(o+getattr(s,'teb',.0014)+teb),N_,.0024,.0016)
        return s
    def pita_datar(s,bahan,f0=.0,f1=.14,teb=.0014,paku_=None,jarak=.026,nm='dahi',tepi=None,o=.0,gigi=0,gigi_h=.0,mutiara=None,nu=121,urut=20,geser=(0,.05,.03),baris=1):
        """pita melingkar. gigi > 0: tepi atas bergerigi atau berlekuk sebanyak itu"""
        q=s.tahap(nm,urut,geser); t=np.linspace(-np.pi,np.pi,nu); ob=getattr(s,'teb',.0014)+o; F=lambda a,b,oo=0.:s(a,f0+(f1-f0)*b+(gigi_h*np.abs(np.cos(np.asarray(a)*gigi/2))**.8*np.clip(b,0,1)**3 if gigi else 0),oo); s.putar(f'{q}__{bahan}',F,t,np.linspace(0,1,7),teb,ob)
        p=F(t,0*t+1,ob+teb*.5); s.K.pipa(f'{q}__{tepi or bahan}',p[:-1],.0012,True,ns=5); s.K.pipa(f'{q}__{tepi or bahan}',F(t[:-1],0*t[:-1],ob+teb*.5),.0013,True,ns=5); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(F(t,0*t+.5),axis=0),axis=1))]
        if paku_:
            m=int(L[-1]/jarak); a=np.interp(np.arange(m)*L[-1]/m,L,t)
            for b in((.5,) if baris==1 else (.22,.78)): paku(s.K,f'{q}__{paku_}',F(a,0*a+b,ob+teb),s.n(a,f0+(f1-f0)*b+0*a),.0026,.0018)
        if mutiara:
            m=int(L[-1]/.0075); a=np.interp(np.arange(m)*L[-1]/m,L,t)
            for b in(.12,.88): paku(s.K,f'{q}__{mutiara}',F(a,0*a+b,ob+teb),s.n(a,f0+(f1-f0)*b+0*a),.0019,.0016)
        return s
    def puncak(s,bahan,profil=((0,.014),(.004,.012),(.012,.006),(.030,.005),(.048,.0006)),nm='puncak',sisi=2.,ns=20):
        """benda putar di puncak: [(tinggi, jari-jari)] dari permukaan kubah"""
        q=s.tahap(nm,10,[0,.20,0]); c=s(0.,1-3e-3); y=np.array([a for a,_ in profil],float); r=np.array([b for _,b in profil],float); z=s.CZ+s.condong; bubut(s.K,f'{q}__{bahan}',np.r_[c[1]-.006,c[1]+y],np.r_[r[0]*.98,r],ns,T=np.array([0,0,z]),sisi=sisi); s.ya=float(c[1]+y[-1]); s.za=z; return s
    def tempel(s,bahan,poli,t0=0.,f0=.3,teb=.0012,nm='hias',o=None,urut=17,geser=(0,.02,.12),cermin_=False,skala=1.,tepi=None,cembung=0.):
        """lempeng hias dari garis tepi 2D (m; x ke kiri pemakai, y ke puncak) yang mengikuti permukaan kubah"""
        q=s.tahap(nm,urut,geser); p=np.asarray(poli,float)*skala; ar=np.sum(p[:,0]*np.roll(p[:,1],-1)-np.roll(p[:,0],-1)*p[:,1]); p=p if ar>0 else p[::-1]; o=getattr(s,'teb',.0014) if o is None else o; R=max(float(s.Re(t0)*s.r_(np.clip(f0,0,1))),.02)
        ke=lambda a,z,t0=t0:s(t0+a[:,0]/R,f0+a[:,1]/s.LP,z); f=telinga(p); V=np.c_[p,np.zeros(len(p))]; M=trimesh.Trimesh(V,f,process=False); va,fa=trimesh.remesh.subdivide_to_size(M.vertices,M.faces,.007,max_iter=12); d=np.linalg.norm(np.roll(p,-1,0)-p,axis=1); e=np.concatenate([a+(b-a)*np.linspace(0,1,max(2,int(l/.006)+1))[:-1,None] for a,b,l in zip(p,np.roll(p,-1,0),d)])
        for T_ in((t0,-t0) if cermin_ else (t0,)):
            sg=1 if T_==t0 else -1; k=lambda a,z:ke(a,z)*[sg,1,1]; A=k(va,0*va[:,0]+o+teb); N_=s.n(t0+va[:,0]/R,f0+va[:,1]/s.LP)*[sg,1,1]; c=np.cross(A[fa[:,1]]-A[fa[:,0]],A[fa[:,2]]-A[fa[:,0]]); b=(c*N_[fa[:,0]]).sum(1)<0; g=fa.copy(); g[b]=g[b][:,::-1]; s.K.tambah(f'{q}__{bahan}',(A,N_,g)); S=np.stack([k(e,0*e[:,0]+o-.001),k(e,0*e[:,0]+o+teb)],1); S=np.concatenate([S,S[:1]]); m=kisi(S); ct=k(p.mean(0,keepdims=True),np.array([o]))[0]; s.K.tambah(f'{q}__{bahan}',m if (m[1]*(m[0]-ct)).sum()>0 else (m[0],-m[1],m[2][:,::-1]))
            if tepi: s.K.pipa(f'{q}__{tepi}',k(e,0*e[:,0]+o+teb),.0008,True,ns=5)
        return s
    def rumbai(s,bahan,n=110,panjang=.16,r=.0020,buka=.45,jatuh=.9,nm='rumbai',y=None,lurus=.02,warna=None,seed=3,arah=None):
        """jambul bulu kuda: helai tipis yang keluar dari ujung puncak lalu jatuh. arah: sudut tengah (derajat) bila hanya ke satu sisi"""
        q=s.tahap(nm,5,[0,.26,0]); y0=(s.ya if y is None else y)-.004; rng=np.random.default_rng(seed)
        for i in range(n):
            a=rng.uniform(0,2*np.pi) if arah is None else W(arah)+rng.normal(0,.5); b=buka*rng.uniform(.25,1.); e=np.linspace(0,1,9); L=panjang*rng.uniform(.8,1.05); th=b+(np.pi*jatuh-b)*ss(e*1.25-.05); d=np.stack([np.sin(th)*np.sin(a),np.cos(th),np.sin(th)*np.cos(a)],1); p=np.array([0,y0,s.za])+np.array([0,1.,0])*lurus*0+np.cumsum(np.r_[[np.zeros(3)],d[1:]*L/8],0); s.K.pipa(f'{q}__{bahan}',p,r*np.interp(e,[0,.2,.8,1],[.8,1.1,.8,.2]),ns=4)
        return s
    def hidung(s,bahan,w=.009,panjang=.062,teb=.0026,f0=.16,ujung=1.5,nm='hidung',bentuk=None,tepi=None,maju=.004,paku_=None,alis=None):
        """pelindung hidung lurus dari dahi; w setengah lebar, ujung = pelebaran di bawah. alis = bahan lengkung di atas mata"""
        q=s.tahap(nm,15,[0,-.02,.12]); yt=float(s(0.,f0)[1]); yr=float(s(0.,0.)[1]); yb=yr-panjang; z0=float(s(0.,0.)[2]); ob=getattr(s,'teb',.0014)+.0012
        def F(a,b):
            a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); v=(1-b)/2; y=yt+(yb-yt)*v; lb=w*(bentuk(v) if bentuk else np.interp(v,[0,.3,1],[1.,1.,ujung])); ft=np.clip((y-yr)/max(yt-yr,1e-6),0,1)*f0; z=np.where(y>yr,s(0*y,ft)[...,2],z0+maju*np.clip((yr-y)/.03,0,1)); x=a*lb; return np.stack([x,y,z+ob-x**2/.20-.0016*a**2],-1)
        pelat_tepi(s.K,q,F,0.,lambda Q:0*Q+[0,0,1.],bahan,nu=11,nv=31,sudut=(.0,.06),teb=teb,gulung=.0012,jns_gulung=tepi); s.Fh=F
        if paku_: v=np.array([.92,.74]); p=F(0*v,v); paku(s.K,f'{q}__{paku_}',p+[0,0,teb],[[0,.1,1.]],.0028,.0018)
        if alis:
            for sg in(1,-1): t=np.linspace(.04,.98,26); y=yr+.004+.020*np.sin(np.clip(t,0,1)*np.pi*.92)**.8; f=np.clip((y-yr)/s.LP,0,1); s.K.pipa(f'{q}__{alis}',s(sg*t*.80,f,ob+.0012),np.interp(t,[0,.3,1],[.0034,.0036,.0012]),ns=7)
        return s
    def dinding(s,bahan,turun,luar_=None,t0=40.,t1=None,teb=.0015,nm='dinding',nu=81,nv=13,urut=40,geser=(0,-.05,0),gulung=.0018,jns_gulung=None,cermin_=False):
        """dinding di bawah tepi kubah (pelindung pipi menyatu, leher, atau tepi bascinet). turun(t): panjang ke bawah (m), luar_(t,v): geseran ke luar; t0..t1 derajat, lewat belakang"""
        q=s.tahap(nm,urut,geser); t1=360-t0 if t1 is None else t1; lu=luar_ or (lambda t,v:0*t)
        def F(a,b): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); t=W(t0)+(W(t1)-W(t0))*(a+1)/2; v=(1-b)/2; p=s.dasar(t,0*t); d=np.stack([np.sin(t),0*t,np.cos(t)],-1); p=p+d*lu(t,v)[...,None]; p[...,1]-=turun(t)*v-.002; return p
        s.GD=pelat_tepi(s.K,q,F,0.,lambda Q:(Q-[0,0,s.CZ])*[1,0,1],bahan,nu=nu,nv=nv,sudut=(.0,.0),teb=teb,gulung=gulung,jns_gulung=jns_gulung); return s
    def pinggiran(s,bahan,lebar=lambda t:.045+0*t,turun=lambda t,v:.35*v,teb=.0015,nm='pinggiran',nu=97,nv=9,gulung=.0024,t0=-180.,t1=180.,urut=40,geser=(0,-.05,0),f0=0.,jns_gulung=None):
        """pinggiran topi baja, pet, atau ekor sallet. lebar(t) ke luar (m); turun(t,v) = turun per satuan lebar"""
        q=s.tahap(nm,urut,geser); t=np.linspace(W(t0),W(t1),nu)
        def F(a,b,o=0.): a,b,o=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float),np.asarray(o,float)); p=s.dasar(a,0*a+f0); d=np.stack([np.sin(a),0*a,np.cos(a)],-1); l=lebar(a)*b; p=p+d*l[...,None]; p[...,1]+=-turun(a,b)*lebar(a)+o; return p
        v=np.linspace(0,1,nv); U,V=np.meshgrid(t,v,indexing='ij')
        for o,sg in((teb,1),(0,-1)): S=F(U,V,o); m=kisi(S); s.K.tambah(f'{q}__{bahan}',(m[0],m[1],m[2]) if m[1][:,1].sum()*sg>0 else (m[0],-m[1],m[2][:,::-1]))
        p=F(t,0*t+1,teb*.5); s.K.pipa(f'{q}__{jns_gulung or bahan}',p[:-1] if t1-t0>359 else p,gulung,t1-t0>359,ns=7); s.Fp=F; return s
    def pipi(s,bahan,panjang=.118,profil=((0,.030),(.12,.040),(.40,.043),(.70,.034),(.88,.021),(1,.007)),tengah=((0,-.006),(.5,.004),(1,.026)),teb=.0016,tepi=None,engsel='kulit',paku_=None,y0=None,nm='pipi',dekor=None,mutiara=None,rapat=.010,lebar_x=.0965,gulung=.0018):
        """pelindung pipi berengsel. profil: (v dari atas 0 ke bawah 1, setengah lebar); tengah: (v, z garis tengah)"""
        q=s.tahap(nm,25,[0,-.14,.02]); y0=(float(s(np.pi/2,0.)[1])-.006) if y0 is None else y0; KP=s.K; Kc=Kaku(); pv,pw=zip(*profil); tv,tz=zip(*tengah)
        def F(a,b): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); v=(1-b)/2; y=y0-panjang*v; z=np.interp(v,tv,tz)-a*np.interp(v,pv,pw); zz=np.clip((z-s.CZ)/.130,-1,1); x=lebar_x*np.sqrt(np.clip(1-zz**2,.02,1))-rapat*v-rapat*v**2; return np.stack([x+.004,y,z],-1)
        G=pelat_tepi(Kc,q,F,0.,lambda Q:Q*[1,0,0]+[0,0,.3],bahan,nu=21,nv=31,sudut=(.0,.0),teb=teb,gulung=gulung,jns_gulung=tepi)
        for z in(.014,-.022):
            a=(tz[0]-z)/pw[0]; p=F(np.array(a),np.array(.93)); k=s(np.arctan2(1.,(z-s.CZ)/.10),.05,.0030); Kc.isi(f'{q}__{engsel}',[Sj.pita(np.array([k,[p[0]+.0030,(k[1]+p[1])/2,z],p+[.0030,-.004,0]]),np.repeat([[0,0,1.]],3,0),.0020,.0070)])
            if paku_: paku(Kc,f'{q}__{paku_}',np.array([k+[.0012,-.001,0],p+[.0042,-.003,0]]),[[1.,0,0]],.0026,.0018)
        if dekor: dekor(Kc,G,q)
        if mutiara:
            A,B_=garis_tepi(G,40); p=G(A*.90,B_*.93); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; x=np.linspace(0,L[-1],int(L[-1]/.0078)); p=np.stack([np.interp(x,L,p[:,i]) for i in range(3)],1); paku(Kc,f'{q}__{mutiara}',p+[teb+.0004,0,0],[[1.,0,0]],.0019,.0016)
        for n,m in Kc.hasil().items(): KP.tambah(n,m); KP.tambah(n,cermin([m])[0])
        return s
    def tengkuk(s,bahan,n=4,w=66.,h=.0265,luar_=.044,teb=.0014,paku_=None,tepi=None,nm='tengkuk',y0=None):
        """bilah pelindung tengkuk bersusun (seperti ekor udang)"""
        q=s.tahap(nm,28,[0,-.06,-.12]); WN=W(w); y0=float(s(np.pi,0.)[1])+.012 if y0 is None else y0; rh=lambda Q:Q-[0,.02,s.CZ]
        for i in range(n):
            y1=y0-h*i
            def F(a,b,i=i,y1=y1): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); t=np.pi+WN*a; v=(1-b)/2; k=np.clip((i+v)/n,0,None); r=s.Re(t); return np.stack([r*np.sin(t)*(1+.05*k),y1-(h+.0075)*v-.006*(1-a**2),s.CZ+(r+.0040+.0011*i+luar_*k**1.35*(1-.45*a**2))*np.cos(t)],-1)
            G=pelat_tepi(s.K,q,F,0.,rh,bahan,nu=37,nv=6,sudut=(.0,.0),teb=teb,gulung=.0012 if i<n-1 else .0021,jns_gulung=tepi if i==n-1 else None)
            if paku_: a=np.array([-.90,-.45,.45,.90]); p=G(a,0*a+.45); paku(s.K,f'{q}__{paku_}',p+u_(rh(p))*teb,rh(p),.0030,.0022)
        return s
    def tirai(s,bahan='rantai',rb=.146,buka=66.,muka=None,tebal=.0050,mk=.10,nm='tirai',n=12000,turun=0.,cincin=None,pusat=-.130,tepi=None):
        """tirai rantai dari tepi helm ke bahu. buka = setengah bukaan wajah (derajat); muka = y tepi atas di depan wajah bila tirai tertutup; rb = jangkauan dari leher"""
        q=s.tahap(nm,18,[0,-.18,-.03]); Z=s.Z; o=Z.iris(-.46); g,X,Y,Zz,aX=o.g,o.X,o.Y,o.Z,o.aX; t=np.arctan2(X,Zz-s.CZ); at_=np.abs(t); y0=(s.Yb+s.rim(t)-turun-.002).astype(F4); dy=np.clip(y0-Y,0,.3); m_=.0015+mk*dy+.18*np.clip(dy-.05,0,1)*np.where(Zz<0,1,.6); R=s.Re(t); co=(np.hypot(X,Zz-s.CZ)-R-m_-.0012*np.sin(t*13)*np.clip(dy/.08,0,1)).astype(F4)
        U=np.minimum(o.B,o.L); bj=(np.minimum(g.S(g.tutup(U,.035,.005,2,True),.006),U+.001)-tebal-.0040).astype(F4); k=.030; h=np.clip(.5+.5*(co-bj)/k,0,1); un=co*(1-h)+bj*h-k*h*(1-h); un=np.minimum(g.S(un.astype(F4),.004),bj+.0004); kl=np.sqrt(X**2+(Y-pusat)**2+(Zz+.01)**2)-rb; kl=np.where(Y>pusat+.02,-.05,kl)
        dep=np.where(Zz>-.01,W(buka)+.55*np.clip(dy,0,.12)*(1 if buka<80 else 0)-at_,-1.)*.09 if buka and muka is None else np.full(g.n,-1.) if muka is None else np.where((Zz>0)&(at_<W(70)),Y-muka,-1.); f=mx(un,-(un+tebal),Y-y0,kl,dep).astype(F4); Z.HT[q]=Z.HT[q]; s.Z.kulit(f'{q}__{bahan}',g,f,n)
        if tepi: s.Z.kulit(f'{q}__{tepi}',g,mx(un-.0014,-(un+tebal*.8),np.abs(kl+.004)-.004,dep-.0008).astype(F4),3000)
        if cincin:
            a=np.linspace(W(buka or 0),2*np.pi-W(buka or 0),25 if buka else 30); e=np.linspace(0,2*np.pi,11)[:-1]
            for x in a: p=s(x,0.,.0007)+[0,-.001,0]; n_=u_(np.array([np.sin(x),0,np.cos(x)])); s.K.pipa(f'{q}__{cincin}',p+np.outer(np.cos(e),n_)*.0044+np.outer(np.sin(e),[0,1,0])*.0044,.0010,True,ns=4)
        o.B[...]=np.minimum(o.B,mx(un,Y-y0,kl,dep)); return s
    def tali_dagu(s,bahan='kulit',nm='tali',turun=.118,z=.030,w=.0085):
        q=s.tahap(nm,80,[0,-.10,.02]); a=np.linspace(-1,1,41); p=np.stack([np.sin(a*np.pi*.5)*(s.AX-.020),-turun+(.070+s.Yb)*np.abs(a)**1.5,z-.006*(1-np.abs(a))],1); U=np.minimum(s.Z.B,.2)
        for _ in range(12): d=sampel(U,s.Z.lo,s.Z.h,p); g_=np.stack([sampel(U,s.Z.lo,s.Z.h,p+e)-sampel(U,s.Z.lo,s.Z.h,p-e) for e in np.eye(3)*.004],-1); p=p+u_(g_+1e-9)*np.clip(.0026-d,-.004,.01)[:,None]*.7; p=N.gaussian_filter1d(p,1.,axis=0,mode='nearest')
        p[0]=s(-np.pi/2,.02,-.0030); p[-1]=s(np.pi/2,.02,-.0030); s.K.isi(f'{q}__{bahan}',[Sj.pita(N.gaussian_filter1d(p,.8,axis=0,mode='nearest'),np.repeat([[0,0,1.]],41,0),.0020,w)]); return s
    def topeng(s,bahan,y0=-.122,y1=.022,sudut=64.,jarak=.0075,teb=.0016,mata=((.032,-.004),(.0155,.0068)),relief=None,nm='topeng',tepi='besi',gulung=.0016,engsel=None,nu=97,nv=81,tutup_=.030):
        """topeng logam mengikuti muka. mata = (titik tengah x,y), (setengah lebar, setengah tinggi); relief(x,y) dalam meter"""
        q=s.tahap(nm,12,[0,0,.16]); Z=s.Z; o=Z.iris(-.20); g=o.g; F_=np.minimum(g.S(g.tutup(o.dT,tutup_,.004,2,True),.006),o.dT+.001); a=np.linspace(-W(sudut),W(sudut),nu); y=np.linspace(y0,y1,nv); A,Y=np.meshgrid(a,y,indexing='ij'); d=np.stack([np.sin(A),0*A,np.cos(A)],-1); c=np.stack([0*A,Y,0*A-.010],-1); R=radius(F_,g.lo,g.h,c,d,.20); R=N.gaussian_filter(R,(2.,2.),mode='nearest')+jarak; rl=relief or (lambda x,y:0*x); x_=R*np.sin(A); R=R+rl(x_,Y); k=np.clip((np.abs(A)/W(sudut)),0,1); by=y0+.030*k**2.4; Y2=by+(y1-by)*(Y-y0)/(y1-y0); P_=c*[1,0,1]+d*R[...,None]; P_[...,1]=Y2; (ex,ey),(rx,ry)=mata; lub=lambda Q:((np.abs(Q[...,0])-ex)/rx)**2+((Q[...,1]-ey)/ry)**2<1
        for o_,sg in((teb,1),(0,-1)):
            S=P_+d*o_; m=kisi(S); f=m[2]; f=f[~lub(m[0][f].mean(1))]; nr=m[1]; kb=(nr*d.reshape(-1,3)).sum()*sg>0; s.K.tambah(f'{q}__{bahan}',(m[0],nr if kb else -nr,f if kb else f[:,::-1],np.stack([(A/W(sudut)+1)/2,(Y-y0)/(y1-y0)],-1).reshape(-1,2)))
        from scipy.interpolate import RegularGridInterpolator as RG; ff=RG((a,y),R,bounds_error=False,fill_value=None); th=np.linspace(0,2*np.pi,33)[:-1]
        for sg in(1,-1):      # bibir lubang mata
            xy=np.stack([sg*(ex+rx*1.02*np.cos(th)),ey+ry*1.05*np.sin(th)],1); az=np.arcsin(np.clip(xy[:,0]/.095,-1,1));
            for _ in range(8): r=ff(np.stack([az,xy[:,1]],1)); az=np.arcsin(np.clip(xy[:,0]/r,-.98,.98))
            r=ff(np.stack([az,xy[:,1]],1))+teb*.6; s.K.pipa(f'{q}__{bahan}',np.stack([r*np.sin(az),xy[:,1],-.010+r*np.cos(az)],1),.0014,True,ns=6)
        e=np.concatenate([P_[:,0],P_[-1,1:],P_[::-1,-1][1:],P_[0,::-1][1:-1]])+np.concatenate([d[:,0],d[-1,1:],d[::-1,-1][1:],d[0,::-1][1:-1]])*teb*.5; s.K.pipa(f'{q}__{tepi}',e[::2],gulung,True,ns=6); s.PT=P_; s.dT_=d; s.ff=ff
        if engsel: p=P_[nu//2,-1]; n_=np.array([0,0,1.]); s.K.pipa(f'{q}__{engsel}',np.array([p+[-.014,.002,.003],p+[.014,.002,.003]]),.0034,ns=8); [s.K.isi(f'{q}__{engsel}',[Sj.pita(np.array([p+[x,.002,.0045],p+[x,.030,.0060]]),np.repeat([[1.,0,0]],2,0),.0018,.0046)]) for x in(-.008,.008)]
        return s
def _tudung(s,nm,bahan,tebal=.0052,jarak=.0012,rb=.150,muka=((0,-.030),(.056,.074)),tutup_=.030,n=14000,tepi=None,pusat=-.130,bawah_dagu=True,lipat=0.,atas=None,miring=0.,potong=None,gepeng=1.,tepi_w=.004):
    """tudung yang membungkus kepala dan jatuh ke bahu (rantai atau kain). muka = (pusat x,y), (setengah lebar, setengah tinggi) bukaan wajah; rb = jangkauan dari leher; atas = potong di atas y ini; miring = tepi atas turun ke depan supaya dagu bebas"""
    o=s.iris(-.48); g,X,Y,Z,aX=o.g,o.X,o.Y,o.Z,o.aX; U=np.minimum(o.B,o.L); f=np.minimum(g.S(g.tutup(U,tutup_,.005,2,True),.006),U+.0015)-tebal-jarak-lipat*(.5+.5*np.sin(np.arctan2(X,Z+.01)*9+Y*20))*ss((-.10-Y)/.06); f=f.astype(F4); (cx,cy),(rx,ry)=muka; q=np.where(Z>.0,1-np.sqrt((X/rx)**2+((Y-cy)/ry)**2),-1.)*min(rx,ry); kl=np.where(Y>pusat+.02,-.05,np.sqrt((X*gepeng)**2+(Y-pusat)**2+(Z+.01)**2)-rb); q=np.maximum(q,potong(X,Y,Z)) if potong else q; bt=mx(q,kl,Y-atas+miring*np.clip(Z+.01,0,.12) if atas is not None else -1.+0*Y).astype(F4); s.kulit(f'{nm}__{bahan}',g,mx(f,-(f+tebal),bt),n)
    if tepi: s.kulit(f'{nm}__{tepi}',g,mx(f-.0016,-(f+tebal*.8),np.minimum(np.abs(q+tepi_w)-tepi_w,np.abs(kl+tepi_w)-tepi_w),bt-.0008),int(n*.35))
    o.B[...]=np.minimum(o.B,mx(f,bt)); s.W[nm]='tudung'; return s
def _rambut(s,warna_rambut='rambut_kepala',garis=((0,.064),(.55,.060),(.95,.040),(1.25,-.012),(1.50,.010),(1.75,-.030),(2.10,-.095),(3.15,-.108)),tebal=.0050,janggut=True,n=5000,nm='janggut'):
    """rambut kepala dan janggut pendek. garis: (sudut dari depan, y batas bawah)"""
    o=s.iris(-.20); g,X,Y,Z,dT=o.g,o.X,o.Y,o.Z,o.dT; th=np.arctan2(X,Z+.012); al=.0012*np.sin(th*40+3*np.sin(Y*34))+.0008*np.sin(th*83+2+Y*60); ga=np.interp(np.abs(th),*zip(*garis)); rb=np.minimum(g.S(g.tutup(dT,.030,.004,1,True),.004),dT+.001)-tebal-al; s.kulit(f'{nm}__{warna_rambut}',g,mx(rb,-(rb+tebal+.003),ga-Y),n); o.B[...]=np.minimum(o.B,np.maximum(rb,ga-Y))
    if janggut:
        import fast_simplification as fs; j=json.load(open('/home/claude/zirah/page/data/beard.json')); b=lambda a,t:np.frombuffer(base64.b64decode(a),t); V=b(j['p'],'<i2').reshape(-1,3)/1e5+j['o']; F=b(j['i'],'<u2').reshape(-1,3).astype(int); c_=b(j['c'],'u1')/255.; c0=cKDTree(V); V,F=fs.simplify(V.astype(np.float32),F.astype(np.int32),target_reduction=.35); c_=c_.ravel()[c0.query(V)[1]]; t=trimesh.Trimesh(V,F,process=False); s.K.tambah(f'{nm}__rambut',(V,np.array(t.vertex_normals),F,None,np.repeat(c_[:,None],3,1)))
    return s
Zirah.tudung=_tudung; Zirah.rambut=_rambut
