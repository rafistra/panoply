# Alat tambahan untuk zirah Yunani: helm dari garis tepi, helm taring babi, zirah otot dan lonceng, linothorax, pteruges, aspis, dan perisai kuno.
# Dipakai dari workshop/models/<id>/build.py sesudah eastern/kit.py (baris pertama berkas ini menjalankannya). Semua ukuran dalam meter.
exec(compile(open('/home/claude/zirah/bengkel/eastern/kit.py').read(),'eastern/kit.py','exec'))
from scipy.spatial import Delaunay
BAHAN.update(kulit_perisai=POLA['kulit']('#a98a5c'),kulit_sapi=POLA['bulu']('#8a5f3c'),bulu_putih=_p('#e2dccb',0,.9),bulu_merah=_p('#8e2a22',0,.9),muka=dict(jenis='ubin',peta='shield.jpg',kasar=.55))
g_=lambda d,w=.0065:np.exp(-(np.asarray(d)/w)**2)
q_=lambda t:np.degrees(np.abs(np.mod(np.asarray(t)+np.pi,2*np.pi)-np.pi))      # sudut dari depan, 0..180 derajat
def halus_garis(p,n=8,tutup=False):      # garis lembut (Catmull-Rom) lewat titik-titik; titik ganda menjadi sudut tajam
    p=np.asarray(p,float); pot=[0]+[i for i in range(1,len(p)) if np.allclose(p[i],p[i-1])]+[len(p)]; H=[]
    for a,b in zip(pot[:-1],pot[1:]):
        q=p[a:b]
        if len(q)<3: H.append(q); continue
        e=np.vstack([2*q[0]-q[1],q,2*q[-1]-q[-2]]); t=np.linspace(0,1,n+1)[:-1,None]; H.append(np.concatenate([.5*((2*e[i])+(e[i+1]-e[i-1])*t+(2*e[i-1]-5*e[i]+4*e[i+1]-e[i+2])*t**2+(3*e[i]-e[i-1]-3*e[i+1]+e[i+2])*t**3) for i in range(1,len(e)-2)]+[q[-1:]]))
    H=np.concatenate(H); return H[np.r_[True,np.linalg.norm(np.diff(H,axis=0),axis=1)>1e-6]]
def di_dalam(p,G):      # titik di dalam poligon
    x,y=p[:,0],p[:,1]; a,b=G,np.roll(G,-1,0); h=np.zeros(len(p),int)
    for (x0,y0),(x1,y1) in zip(a,b): k=((y0>y)!=(y1>y)); h+=k&(x<(x1-x0)*(y-y0)/((y1-y0) if y1!=y0 else 1e-12)+x0)
    return h%2==1
def lembar_garis(K,nm,F,garis,teb=.0015,luar=None,rim=None,rr=.0015,h=.006,lewati=None,uv=None,dalam=None):
    """lembar logam dari garis tepi 2D (satuan meter) di permukaan F(a,y,o); o = jarak ke luar. rim = bahan gulungan tepi; lewati(titik tengah ruas) -> ruas tanpa tepi (sambungan)"""
    G=np.asarray(garis,float); G=G if np.sum(G[:,0]*np.roll(G[:,1],-1)-np.roll(G[:,0],-1)*G[:,1])>0 else G[::-1]; E=[]
    for a,b in zip(G,np.roll(G,-1,0)): n=max(1,int(np.ceil(np.linalg.norm(b-a)/h))); E.append(a+(b-a)*np.linspace(0,1,n+1)[:-1,None])
    E=np.concatenate(E); lo,hi=G.min(0),G.max(0); gx,gy=np.meshgrid(np.arange(lo[0],hi[0],h),np.arange(lo[1],hi[1],h*.866),indexing='ij'); gx=gx+(np.arange(gx.shape[1])%2)*h/2; I=np.stack([gx.ravel(),gy.ravel()],1); I=I[di_dalam(I,G)]; I=I[cKDTree(E).query(I)[0]>h*.62]; P2=np.vstack([E,I]); f=Delaunay(P2).simplices; c=P2[f].mean(1); e1,e2=P2[f[:,1]]-P2[f[:,0]],P2[f[:,2]]-P2[f[:,0]]; ar=np.abs(e1[:,0]*e2[:,1]-e1[:,1]*e2[:,0]); f=f[di_dalam(c,G)&(ar>1e-10)]
    e=6e-4; Nn=np.cross(F(P2[:,0]+e,P2[:,1],0.)-F(P2[:,0]-e,P2[:,1],0.),F(P2[:,0],P2[:,1]+e,0.)-F(P2[:,0],P2[:,1]-e,0.)); A=F(P2[:,0],P2[:,1],teb); B_=F(P2[:,0],P2[:,1],0.); lu=luar(B_); Nn=u_(Nn); Nn=Nn*np.sign((Nn*lu).sum(-1,keepdims=True)+1e-12); U=uv(P2) if uv else np.c_[(P2-lo)/(hi-lo)]
    for S,sg in((A,1),(B_,-1)): q=np.cross(S[f[:,1]]-S[f[:,0]],S[f[:,2]]-S[f[:,0]]); b=(q*Nn[f].sum(1)).sum(1)*sg<0; K.tambah(nm if sg>0 or not dalam else dalam,(S,Nn*sg,np.where(b[:,None],f[:,::-1],f),U))
    n=len(E); i=np.arange(n); j=(i+1)%n; mid=(E[i]+E[j])/2; ok=np.ones(n,bool) if lewati is None else ~np.array([bool(lewati(m)) for m in mid]); i,j=i[ok],j[ok]; ar=u_(np.c_[(E[j]-E[i])[:,1],-(E[j]-E[i])[:,0]])*h; kl=u_(F(mid[ok][:,0]+ar[:,0],mid[ok][:,1]+ar[:,1],0.)-F(mid[ok][:,0],mid[ok][:,1],0.)); V=np.stack([A[i],A[j],B_[j],B_[i]],1).reshape(-1,3); k=np.arange(len(i))[:,None]*4; fa=np.concatenate([k+[0,1,2],k+[0,2,3]]); N4=np.repeat(kl,4,0); q=np.cross(V[fa[:,1]]-V[fa[:,0]],V[fa[:,2]]-V[fa[:,0]]); b=(q*N4[fa[:,0]]).sum(1)<0; K.tambah(nm,(V,N4,np.where(b[:,None],fa[:,::-1],fa)))
    if rim:
        M_=F(E[:,0],E[:,1],teb*.5)
        if ok.all(): K.pipa(rim if '__' in str(rim) else nm,M_,rr,True,ns=6)
        else:
            s0=int(np.flatnonzero(~ok)[-1])+1; o=np.roll(ok,-s0); M2=np.roll(M_,-s0,0); ed=np.flatnonzero(np.diff(np.r_[0,o.astype(int),0]))
            for a,b in zip(ed[::2],ed[1::2]): K.pipa(rim if '__' in str(rim) else nm,M2[np.arange(a,b+1)%n],rr,ns=6)
    return E
# ---------------- helm ----------------
RH=.110
def _dinding_garis(s,bahan,garis,lu=None,teb=None,nm='dinding',rim=True,rr=.0016,h=.0055,urut=40,geser=(0,-.05,0),n=6,atas=.0015,relief=None,lapis=None):
    """dinding helm satu lembar di bawah kubah. garis: [(sudut derajat dari belakang 180 ke depan 0, jarak ke bawah m)] tepi bawah sisi kiri; sisi kanan dicerminkan. lu(t,d): geseran ke luar. Titik ganda = sudut tajam"""
    q=s.tahap(nm,urut,geser); teb=teb or getattr(s,'teb',.0014); lu=lu or (lambda t,d:0*t); rl=relief or (lambda t,d:0*t)
    g=halus_garis(garis,n); g=np.c_[W(g[:,0])*RH,-g[:,1]]; kn=g[::-1]*[-1,1]; kn=kn[1:] if np.allclose(kn[0],g[-1]) else kn; top=np.linspace(-np.pi*RH,np.pi*RH,121); G=np.vstack([g,kn,np.c_[top,0*top+atas]])
    def F(a,y,o=0.): a,y,o=np.broadcast_arrays(np.asarray(a,float),np.asarray(y,float),np.asarray(o,float)); t=a/RH; d=np.maximum(-y,0); p=s.dasar(t,0*t); dr=np.stack([np.sin(t),0*t,np.cos(t)],-1); p=p+dr*(lu(t,d)+rl(t,d)+o)[...,None]; p[...,1]=s.Yb+s.rim(t)+y; return p
    s.Fd=F; lembar_garis(s.K,f'{q}__{bahan}',F,G,teb,lambda Q:(Q-[0,0,s.CZ])*[1,0,1],rim=True if rim is True else rim,rr=rr,h=h,lewati=lambda m:abs(abs(m[0])-np.pi*RH)<1e-4 or abs(m[1]-atas)<1e-5)
    s.Gd=(g,F); return s
def _tepi_garis(s,bahan,jarak=.006,r=.0009,nm='tepi',urut=38,geser=(0,-.02,.05),titik=None,o=.0016):      # garis timbul atau deret titik sejajar tepi dinding
    g,F=s.Gd; q=s.tahap(nm,urut,geser); d=np.gradient(g,axis=0); nn=u_(np.c_[-d[:,1],d[:,0]]); c=g+nn*jarak; c2=g-nn*jarak; G=np.vstack([g,[[g[-1,0],.02],[g[0,0],.02]]]); c=c if di_dalam(c,G).mean()>di_dalam(c2,G).mean() else c2; c=c[di_dalam(c,G)&(cKDTree(g).query(c)[0]>jarak*.8)]
    for sg in(1,-1):
        p=F(c[:,0]*sg,c[:,1],o)
        L=np.r_[0,np.linalg.norm(np.diff(p,axis=0),axis=1)]; pot=np.flatnonzero(L>.02); 
        for a in np.split(np.arange(len(p)),pot):
            if len(a)<4: continue
            if titik: L2=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p[a],axis=0),axis=1))]; x=np.arange(0,L2[-1],titik); z=np.stack([np.interp(x,L2,p[a][:,k]) for k in range(3)],1); paku(s.K,f'{q}__{bahan}',z,(z-[0,0,s.CZ])*[1,0,1],r,r*.8)
            else: s.K.pipa(f'{q}__{bahan}',p[a],r,ns=5)
    return s
def _taring(s,bahan='gading',baris=((.02,.30,36),(.32,.58,30),(.60,.84,20)),tali='kulit_sabuk',teb=.0042,lengkung=.42,o=.0015,nm='taring',awal=1,seed=12,arah=None):
    """keping taring babi hutan: sabit bersusun melingkar, arah lengkungnya bergantian tiap baris"""
    q=s.tahap(nm,30,[0,.08,.05]); rng=np.random.default_rng(seed); u=np.linspace(-1,1,7); v=np.linspace(0,1,10); V,U=np.meshgrid(v,u,indexing='ij')
    for j,(f0,f1,n) in enumerate(baris):
        dT_=2*np.pi/n; ar=(arah[j] if arah else awal*(1 if j%2 else -1))
        for i in range(n):
            t0=(i+.5*(j%2))*dT_+rng.normal(0,.008); lb=1+rng.normal(0,.03); w=np.clip(np.minimum(V,1-V)/.07,0,1)**.5*.10+.90; tt=t0+dT_*(.475*lb*U*w+ar*lengkung*((1-(2*V-1)**2)-.5)); tb=o+teb*.45+teb*.55*np.sqrt(np.clip(1-U**2,0,1))*(.75+.25*np.sin(np.pi*V)); tb=np.where(np.abs(U)>.99,o*.4,tb); tb[[0,-1]]=o*.4; S=s(tt,f0+(f1-f0)*V,tb); m=kisi(S); c=S.reshape(-1,3); m=m if (m[1]*s.luar(c)).sum()>0 else (m[0],-m[1],m[2][:,::-1]); s.K.tambah(f'{q}__{bahan}',m[:3])
    if tali:
        q2=s.tahap(nm+'_tali',29,[0,.09,.06]); a=np.linspace(-np.pi,np.pi,121)[:-1]
        for f in [baris[0][0]-.012]+[(x[1]+y[0])/2 for x,y in zip(baris[:-1],baris[1:])]+[baris[-1][1]+.012]: s.K.pipa(f'{q2}__{tali}',s(a,0*a+f,o+.0016),.0026,True,ns=6)
    return s
def _jambul_sikat(s,bahan,tinggi=.060,lebar=.013,f0=.10,ekor=.22,alas='perunggu',dudukan=.008,warna2=None,sampai=1.,n=900,nm='jambul',tiang=0.,seed=2,r=.0020,lengkung=None,maju=0.,t_ekor=None):
    """jambul bulu kuda tebal dengan alas pelat, seperti di lukisan vas. tiang > 0: diangkat pada tiang. warna2: bahan kedua, berselang-seling sepanjang jambul"""
    q=s.tahap(nm,8,[0,.22,0]); t,f=s.garis_puncak(0.,f0,121); k=int(sampai*120)+1; P0=s(t,f,.0016)[:k]; nn=N.gaussian_filter1d(s.n(t,f),4,axis=0,mode='nearest')[:k]; nn[:,0]=0; nn=u_(nn); L=np.linspace(0,1,k); up=tiang+(lengkung(L) if lengkung else 0); P_=P0+nn*(dudukan+up)[:,None] if np.ndim(up) else P0+nn*(dudukan+up)
    if tiang:
        for u in(.30,.62): i=int(u*(k-1)); s.K.pipa(f'{q}__{alas}',np.array([P0[i]-nn[i]*.002,P_[i]]),.0036,ns=8)
    for x in(-lebar,lebar): s.K.isi(f'{q}__{alas}',[Sj.pita(P_+[x,0,0]-nn*dudukan*.45,nn,.0020,dudukan*.60)])
    s.K.isi(f'{q}__{alas}',[Sj.pita(P_-nn*.0005,np.repeat([[1.,0,0]],k,0),.0018,lebar)]); rng=np.random.default_rng(seed); nm_=lambda u:bahan if not warna2 or int(u*9)%2==0 else warna2
    for i in range(n):
        u=rng.uniform(0,1); x=rng.uniform(-.85,.85)*lebar; p=np.array([np.interp(u,L,P_[:,j]) for j in range(3)]); d=u_(np.array([np.interp(u,L,nn[:,j]) for j in range(3)])+[rng.normal(0,.03)+x*2.,0,rng.normal(0,.03)]); h=tinggi*rng.uniform(.93,1.03)*np.interp(u,[0,.08,.9,1],[.80,1,1,.95]); s.K.pipa(f'{q}__{nm_(u)}',np.array([p+[x,0,0],p+[x,0,0]+d*h*.5,p+[x*1.15,0,0]+d*h]),r*np.array([1.,1.2,.7]),ns=3)
    for i in range(int(n*.5) if ekor else 0):
        u=rng.uniform(.84,1.); x=rng.uniform(-.9,.9)*lebar; p=np.array([np.interp(u,L,P_[:,j]) for j in range(3)])+[x,0,0]; l=ekor*rng.uniform(.80,1.03); e=np.linspace(0,1,8)[:,None]; th=np.pi*.45+e*1.35; c=p+np.cumsum(np.r_[[[0,0,0.]],np.c_[0*th[1:]+x*.12,np.cos(th[1:])*l/7,-np.sin(th[1:]-.30)*l/7*np.linspace(1,.12,7)[:,None]]],0); s.K.pipa(f'{q}__{bahan}',c,r*np.linspace(1.15,.55,8),ns=3)
    return s
for _n,_f in dict(dinding_garis=_dinding_garis,tepi_garis=_tepi_garis,taring=_taring,jambul_sikat=_jambul_sikat).items(): setattr(Helm,_n,_f)
# Garis tepi bawah sisi kiri, dari tengkuk (180) ke hidung (0): (sudut, jarak ke bawah dari pangkal kubah)
def garis_korintus(tengkuk=.128,pipi=.168,celah=7.,hidung=.062,mata=(.020,.050),lekuk=.104,sudut_mata=40.,hl=5.,ujung=15.):
    m0,m1=mata; return [(180,tengkuk),(150,tengkuk-.002),(128,tengkuk-.010),(108,lekuk),(108,lekuk),(92,lekuk+.006),(70,lekuk+.020),(45,pipi-.030),(28,pipi-.008),(ujung,pipi),(ujung,pipi),(celah+1,pipi-.020),(celah,pipi-.060),(celah,m1+.022),(celah+1.5,m1+.006),(celah+1.5,m1+.006),(18,m1+.003),(30,m1-.004),(sudut_mata,(m0+m1)/2-.002),(sudut_mata,(m0+m1)/2-.002),(31,m0),(20,m0-.004),(11,m0+.001),(hl+1.,m0+.010),(hl+1.,m0+.010),(hl,m0+.022),(hl*1.15,hidung-.006),(hl*.95,hidung),(hl*.95,hidung),(0,hidung+.002)]
def garis_khalkidia(tengkuk=.100,pipi=.150,telinga_=(104,70,.030),hidung=.040,alis=.012,pipi_d=30.,hl=4.,lebar=72.):
    a,b,c=telinga_; return [(180,tengkuk),(150,tengkuk-.001),(126,tengkuk-.010),(a+8,tengkuk-.030),(a,c+.012),(a-8,c),(b+10,c),(b+3,c+.012),(b+1,c+.030),(b+2,pipi-.055),(b-2,pipi-.030),((b+pipi_d)/2+4,pipi-.006),(pipi_d+8,pipi-.004),(pipi_d-2,pipi-.022),(pipi_d-5,pipi-.050),(pipi_d+2,pipi-.085),(pipi_d+6,alis+.030),(pipi_d+4,alis+.012),(pipi_d-4,alis),(14,alis-.003),(hl+2,alis+.004),(hl+2,alis+.004),(hl,hidung-.008),(hl*.8,hidung),(hl*.8,hidung),(0,hidung+.002)]
# ---------------- zirah badan ----------------
def otot(k=1.,perut=True):
    """relief badan berotot t,y: dada, garis tengah, lengkung iga, perut, belikat"""
    def f(t,y):
        d=np.cos(t)>0; x=np.abs(np.sin(t))*.155; c=np.clip(np.abs(np.cos(t)),0,1); dd=.0105*np.exp(-((x-.062)/.046)**4-((y+.335)/.050)**4); bw=-.0042*g_(y+.388+.018*np.cos(np.clip(x/.11,0,1)*np.pi),.007)*np.clip((.118-x)/.02,0,1); tg=-.0050*g_(x,.0065)*ss((y+.66)/.04)*ss((-.235-y)/.03); yi=-.440-.085*np.clip(x/.100,0,1)**1.35; ig=.0042*g_(y-yi,.011)*np.clip((.115-x)/.02,0,1)*np.clip(x/.018,0,1)
        ab=sum(-.0032*g_(y-yy-.004*np.cos(x*60),.0055)*np.clip((.056-x)/.010,0,1) for yy in(-.462,-.505,-.552)); sm=-.0030*g_(x-.060+.10*np.clip(-.47-y,0,.2)*.3,.006)*ss((-.455-y)/.02)*ss((y+.62)/.03); ps=-.0060*np.exp(-(x/.0055)**2-((y+.566)/.0060)**2); sr=sum(.0022*np.exp(-((x-.118-.006*i)/.011)**2-((y+.405+.034*i)/.011)**2) for i in range(3)); pt=-.0020*np.exp(-((x-.072)/.0040)**2-((y+.362)/.0040)**2)+.0016*np.exp(-((x-.072)/.0075)**2-((y+.362)/.0075)**2)
        b=-.0075*g_(x,.011)*ss((-.20-y)/.05)+.0085*np.exp(-((x-.070)/.040)**2-((y+.300)/.060)**2)-.0030*g_(y+.372+.25*(x-.07)**1*0+.30*np.abs(x-.07),.008)*(x<.12)+.0050*np.exp(-((x-.038)/.020)**2-((y+.52)/.080)**2); return k*c**.4*np.where(d,dd+bw+tg+ig+(ab+sm+ps if perut else 0)+sr+pt,b)
    return f
def lonceng(k=1.):
    """relief zirah lonceng kuno: lengkung dada, lengkung iga, belikat (garis timbul)"""
    def f(t,y): x=np.abs(np.sin(t))*.16; d=np.cos(t)>0; k1=g_(y+.392+.030*np.sin(np.clip(x/.125,0,1)*np.pi),.0055)*np.clip((.135-x)/.02,0,1); k2=g_(y+.455+.110*np.clip(x/.115,0,1)**1.5,.0055)*np.clip((.122-x)/.01,0,1); ot=.008*np.exp(-((x-.065)/.050)**2-((y+.345)/.050)**2); k3=g_(y+.335+.060*np.cos(np.clip((x-.075)/.060,-1,1)*np.pi/2),.0055)*(np.abs(x-.075)<.060); return k*np.where(d,ot+.0042*(k1+k2),.0042*k3+.0070*np.exp(-((x-.075)/.05)**2-((y+.33)/.06)**2)-.004*g_(x,.010)*ss((-.25-y)/.05))
    return f
def _tambah_lapis(s,M):      # jala yang baru dibuat ikut menjadi lapisan terluar badan dan lengan
    s.kunci=hashlib.sha1((s.kunci+'lapis').encode()+b''.join(np.asarray(m[0],np.float32).tobytes() for m in M)).hexdigest(); A=np.concatenate([titik_permukaan(m[0],m[2],.0035) for m in M]); g=Grid(s.lo,s.lo+(np.array(s.B.shape)-.5)*s.h,s.h); ij=np.round((A-g.lo)/g.h).astype(int); ok=((ij>=0)&(ij<np.array(s.B.shape))).all(1); ku=np.zeros(s.B.shape,bool); ku[tuple(ij[ok].T)]=True; e=(N.distance_transform_edt(~ku)*g.h-.002).astype(F4); s.B=np.minimum(s.B,e); s.L=np.minimum(s.L,np.where(s.dA<s.dT+.004,e,.2)); return s
def _lidah_bahu(s,nm,bahan,x=.088,lebar=.032,y0=-.325,a0=6.,a1=158.,teb=.0030,naik=.0026,kaku=.0,bentuk=None,tepi=None,tepi_w=.0045,gulung=None,rg=.0014,na=45,nu=9):
    """lembar selebar 2*lebar dari dada melewati bahu ke punggung, mengikuti lereng bahu. kaku 0..1: makin besar makin datar (logam). bentuk(e): pengali lebar sepanjang lembar. Hasil {sisi: fungsi(u,e,o)}"""
    U=s._licin(np.minimum(s.B,.2),0.).F; a=np.linspace(W(a0),W(a1),na); us=np.linspace(-1,1,nu); E_=np.linspace(0,1,na); LB_=[]; lb=lebar*(bentuk(E_) if bentuk else np.interp(E_,[0,.03,.10,1],[.88,.97,1,1])); H={}
    from scipy.interpolate import RegularGridInterpolator as RG
    for sg in(1,-1):
        d=np.stack([0*a,np.sin(a),np.cos(a)],1); R=np.stack([radius(U,s.lo,s.h,np.stack([sg*(x+q*lb),0*a+y0,0*a-.030],1),d,.17) for q in us],0); R=np.where(R<.02,np.nan,R); m=np.nanmax(R,0); R=np.where(np.isnan(R),m,R); R=np.maximum(R,m-.030)
        if kaku: A_=np.stack([0*us+1,us,us**2],1); ft=A_@np.linalg.lstsq(A_,R,rcond=None)[0]; ft=ft+np.maximum((R-ft).max(0),0); R=R*(1-kaku)+ft*kaku
        if kaku>.3: R=N.gaussian_filter(N.maximum_filter(R,(3,7),mode='nearest'),(1.5,3.5),mode='nearest')
        R=np.maximum(N.gaussian_filter(R,(1.0,1.8),mode='nearest'),R-.0012); P_=np.stack([np.broadcast_to(sg*(x+us[:,None]*lb[None]),R.shape),y0+R*d[:,1],-.030+R*d[:,2]],-1); n_=np.cross(np.gradient(P_,axis=0),np.gradient(P_,axis=1)); n_=u_(n_); n_=n_*np.sign((n_*d[None]).sum(-1,keepdims=True)); n_=u_(N.gaussian_filter(n_,(1,1.5,0),mode='nearest')); IP,IN=RG((us,E_),P_),RG((us,E_),n_)
        F=lambda u,e,o=0.,IP=IP,IN=IN:(lambda u,e,o:(lambda q:IP(q).reshape(u.shape+(3,))+IN(q).reshape(u.shape+(3,))*(o+naik)[...,None])(np.stack([u,e],-1).reshape(-1,2)))(*np.broadcast_arrays(np.clip(np.asarray(u,float),-1,1),np.clip(np.asarray(e,float),0,1),np.asarray(o,float))); H[sg]=F; lu=lambda Q:Q-np.array([sg*x*.6,y0-.05,-.030]); K2=Kaku(); K2.lembar(bahan,lambda u,e,F=F:F(u,e),us,E_,0.,teb,lu)
        if tepi:
            for q in(1,-1): w_=tepi_w/lebar; K2.lembar(tepi,lambda u,e,F=F,q=q:F(q*(1-w_)+w_*np.asarray(u),np.asarray(e)),np.linspace(-1,1,3),E_,teb+.0001,.0008,lu)
            K2.lembar(tepi,lambda u,e,F=F:F(u,.004+np.asarray(e)*tepi_w*2/.30),us,np.linspace(0,1,3),teb+.0002,.0008,lu)
        if gulung: e=np.linspace(0,1,na); v=np.linspace(-1,1,nu)[1:-1]; K2.pipa(gulung,np.concatenate([F(0*e-1,e,teb/2),F(v,0*v+1,teb/2),F(0*e+1,e,teb/2)[::-1],F(-v,0*v,teb/2)]),rg,True,ns=6)
        LB_+=list(K2.hasil().values())
        for bh,m in K2.hasil().items():
            m=(m[0],m[1],m[2],m[3] if len(m)>3 and m[3] is not None else np.zeros((len(m[0]),2))); k=f'{nm}__{bh}'; W_=bobot_titik(m[0])
            if k in s.J: s.J[k]=sambung([s.J[k][:4],m]); s.W[k]=np.concatenate([s.W[k],W_])
            else: s.J[k]=m; s.W[k]=W_
    s.LB_=LB_; return H
def _epomis(s,nm,bahan,x=.082,y0=-.325,lebar=.036,teb=.0045,tepi=None,tepi_w=.0045,ikat=None,cincin='perunggu',pusat=(0.,-.415),a0=6.,a1=160.,hias=None,medan=True,kaku=.45,naik=.0042,**k):
    """pelindung bahu linothorax: dua lidah lebar dari punggung ke dada, diikat ke tengah dada"""
    H=s._lidah_bahu(nm,bahan,x,lebar,y0,a0,a1,teb,tepi=tepi,tepi_w=tepi_w,kaku=kaku,naik=naik,**k); s.EP=H
    if ikat:
        for sg,F in H.items():
            q=F(0.,.045,teb+.0008); n_=u_(F(0.,.045,.01)-F(0.,.045,0.)); paku(s.K,f'{nm}__{cincin}',q[None],n_[None],.0065,.0032); z=s._titik_dada(pusat[0]+sg*.012,pusat[1]); paku(s.K,f'{nm}__{cincin}',z[None]+[0,0,.0006],[[0,.1,1.]],.0055,.0030); e=np.linspace(0,1,15)[:,None]; c=q+(z-q)*e; c[:,2]=[max(r,s._titik_dada(a_,b_)[2]+.0030) for a_,b_,r in c]; s.K.pipa(f'{nm}__{ikat}',N.gaussian_filter1d(c,1.,axis=0,mode='nearest'),.0017,ns=5)
    if hias: hias(s,H)
    if medan: s._tambah_lapis(s.LB_)
    return s
def _titik_dada(s,x,y): U=np.minimum(s.B,.2); c=np.array([[x,y,s.CZ]]); d=np.array([[0,0,1.]]); return c[0]+d[0]*float(radius(U,s.lo,s.h,c,d,.34)[0])
def _pteruges(s,nm,bahan,y0=-.600,panjang=.145,n=26,lapis=2,isi=.90,ruang=.003,teb=.0030,kembang=.012,tepi=None,tepi_h=.012,bulat=.0,sisi=180.,rumbai=None,seli=None):
    """lidah-lidah kulit atau linen di bawah zirah. lapis 2 = dua baris berselang. tepi = bahan pita di ujung; seli = bahan kedua untuk lapis dalam"""
    T=TabungBadan(np.minimum(s.B,.2),s.lo,s.h,s.CZ,y0-panjang-.03,y0+.03,ruang,None,None,halus=(3.,4.)); q=np.linspace(-1,1,5)
    for l in range(lapis):
        y_=y0-.0; pj=panjang*(1+.10*l*0); dl=(lapis-1-l)*(teb+.0008); bh=seli if seli and l==0 else bahan
        for i in range(n):
            t0=-W(sisi)+2*W(sisi)*(i+.5*(l%2)+.25)/n; dt=W(sisi)/n*isi
            def F(a,b,t0=t0,dt=dt,l=l): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); v=np.clip((1-b)/2,0,1.2); y=y_-pj*v; r=T.r(t0+0*a,y)+l*(teb+.0010)+kembang*v**1.3+.0006*(1-a**2); t=t0+dt*a*(T.r(np.array([t0]),np.array([y_]))[0]/np.maximum(r,.05))**.6; return np.stack([r*np.sin(t),y,T.CZ+r*np.cos(t)],-1)
            s.K.lembar(f'{nm}__{bh}',F,q,np.linspace(-1,1,9),0.,teb,T.luar)
            if tepi: s.K.lembar(f'{nm}__{tepi}',lambda a,b,F=F:F(np.asarray(a)*.99,-1+(np.asarray(b)+1)*tepi_h/pj),q,np.linspace(-1,1,3),teb,.0008,T.luar)
            if rumbai:
                for x in np.linspace(-.8,.8,6): p=F(np.array(x),np.array(-1.)); d=u_(T.luar(p)); s.K.pipa(f'{nm}__{rumbai}',np.array([p+d*teb*.5,p+d*teb*.5+[0,-.008,0],p+d*(teb*.5+.0015)+[0,-.016,0]]),[.0012,.0012,.0007],ns=3)
    s.Tp=T; return s
def _pteruges_bahu(s,nm,bahan,s0=.030,s1=.110,n=9,sudut=100.,isi=.88,naik=.0030,teb=.0026,tepi=None,tepi_h=.010,kembang=.010):
    """lidah-lidah pendek di atas lengan atas"""
    U=np.minimum(s.B,s.L); KL=s._licin(U,naik); f,_=s.jalan_lengan(); nb_=7; q=np.linspace(-1,1,3)
    for i in range(n):
        a=W(-sudut)+2*W(sudut)*(i+.5)/n; da=W(sudut)/n*isi; P_=[]; rk=0.
        for v in np.linspace(0,1,nb_):
            x=s0+(s1-s0)*v; c=f(x); t=u_(f(x,1)); u=u_(np.array([.25,1.,0])-t*(t@np.array([.25,1.,0]))); w=np.cross(t,u); b=a+da*q; d=np.cos(b)[:,None]*u+np.sin(b)[:,None]*w; r=radius(KL.F,s.lo,s.h,np.broadcast_to(c,d.shape),d,.20); rk=max(rk,float(r.max())); P_.append(c+d*(np.maximum(r.max(),r)*.5+r*.5+kembang*v**1.4)[:,None])
        if rk>getattr(s,'batas_lengan',9.): continue      # lidah yang jatuh di dada, bukan di lengan
        P_=np.stack(P_,1); ct=f((s0+s1)/2)
        for bh,o,tb,S in [(bahan,0.,teb,P_)]+([(tepi,teb,.0008,P_[:,-2:])] if tepi else []):
            K2=Kaku(); from scipy.interpolate import RegularGridInterpolator as RG; v_=np.linspace(0,1,S.shape[1]); g=RG((q,v_),S,bounds_error=False,fill_value=None); K2.lembar('x',lambda a_,b_:g(np.stack(np.broadcast_arrays(np.asarray(a_,float),np.asarray(b_,float)),-1)),q,v_,o,tb,lambda Q,ct=ct:Q-ct); m=K2.hasil()['x']; m=tuple(m[:3])+(np.zeros((len(m[0]),2)),)
            for sg in(1,-1):
                z=m if sg>0 else cermin([m])[0]; B_=np.repeat(bobot_titik((P_[1,2]*[sg,1,1])[None]),len(z[0]),0); k=f'{nm}__{bh}'
                if k in s.J: s.J[k]=sambung([s.J[k][:4],z]); s.W[k]=np.concatenate([s.W[k],B_])
                else: s.J[k]=z; s.W[k]=B_
    return s
def _telamon(s,KP,g,bahan='tali_kulit',sisi=1,y=-.600,w=.0085,bahu=-.095,teb=.0026,sb=None,**k):
    """menggantung sarung pedang pada tali yang menyeberang dada dari bahu kanan (sisi=1: pedang di pinggul kiri)"""
    K0=s.K; lama=(getattr(s,'Sb',None),getattr(s,'ys',None),getattr(s,'sabuk_teb',None),getattr(s,'luar',None)); s.K=Kaku(); s.sabuk('x',bahan,y=y,w=.008,ujung=0); s.K=K0; nm=next(iter(KP.hasil())).split('__')[0]; R,T=s.gantung(KP,g,sisi=sisi,tali=bahan,tali_w=w*.8,**k); A=sorted([(float(np.arctan2(p[0]*1.,p[2]-s.CZ)),p) for p in [(R@np.asarray(t,float)+T)*[sisi,1,1] for t in g]],key=lambda a:abs(a[0])); S=[s.Sb(a,0.,.004) for a,_ in(A[0],A[-1])]; b=bahu*sisi
    for z,e in((1,S[0]),(-1,S[1])): s.tali_badan(nm,bahan,[[b,-.150,-.020],[b*.86,-.215,.055*z-.010],[b*.45,-.310,.110*z],[-b*.35,-.430,.125*z],[-b*1.25,y+.055,.085*z],list(e)],w=w,teb=teb,n=64,off=.0030)
    if lama[0]: s.Sb,s.ys,s.sabuk_teb,s.luar=lama
    return R,T
for _n,_f in dict(epomis=_epomis,_lidah_bahu=_lidah_bahu,_tambah_lapis=_tambah_lapis,_titik_dada=_titik_dada,pteruges=_pteruges,pteruges_bahu=_pteruges_bahu,telamon=_telamon).items(): setattr(Zirah,_n,_f)
# ---------------- perisai ----------------
def putaran(K,nm,r,z,na=97,keluar=1,uvk=None,R=1.):      # benda putar mengelilingi sumbu z (muka perisai); uvk: koordinat gambar datar
    a=np.linspace(0,2*np.pi,na); A,Rr=np.meshgrid(a,np.asarray(r,float),indexing='ij'); S=np.stack([Rr*np.sin(A),Rr*np.cos(A),np.broadcast_to(z,A.shape)],-1); m=kisi(S); ok=m[1][:,2].sum()*keluar>0; U=np.stack([.5+(uvk or .5)*S[...,0]/R,.5-(uvk or .5)*S[...,1]/R],-1).reshape(-1,2); n_=(m[1] if ok else -m[1]).reshape(S.shape).copy(); n_[0]=n_[-1]=u_(n_[0]+n_[-1]); K.tambah(nm,(m[0],n_.reshape(-1,3),m[2] if ok else m[2][:,::-1],U))
def aspis(K,R=.45,dalam_=.100,bibir=.045,TK=.011,muka='muka',bibir_b='perunggu',isi='kulit_perisai',porpax='perunggu',tali='tali_pegangan',nm='perisai',anyam=True,tangan=.285,jumbai=True,pang=3.2,rata=.006):
    """perisai Argos: mangkuk kayu dengan bibir datar, gelang lengan (porpax) di tengah dan pegangan (antilabe) di tepi. Muka di z=0, tangan di (-tangan,0)"""
    R1=R-bibir; zf=lambda r:np.where(np.asarray(r)<R1,-dalam_*np.clip(np.asarray(r)/R1,0,1)**pang,-dalam_-rata*np.clip((np.asarray(r)-R1)/bibir,0,1)); r=np.r_[.0005,np.linspace(.04,R1,30)]; putaran(K,f'{nm}__{muka}',r,zf(r),uvk=.5,R=R1); rb=np.r_[R1,R1+.004,np.linspace(R1+.006,R,6)]; zb=zf(rb)+np.r_[0,.0016,np.full(6,.0016)]; putaran(K,f'{nm}__{bibir_b}',rb,zb); putaran(K,f'{nm}__{bibir_b}',[R,R+.0016,R],[zf(R)+.0016,zf(R)-TK*.4,zf(R)-TK*.8]); ri=np.r_[.0005,np.linspace(.04,R,34)]; putaran(K,f'{nm}__{isi}',ri,zf(ri)-TK*np.where(ri>R1,.8,1.),keluar=-1)
    e=np.linspace(0,2*np.pi,97)[:-1]; [K.pipa(f'{nm}__{bibir_b}',np.stack([q*np.sin(e),q*np.cos(e),0*e+float(zf(q))+.0018],1),.0013,True,ns=5) for q in(R1+.006,R-.006)]
    if anyam:
        n=int(2*np.pi*(R-bibir/2)/.030); t=np.linspace(0,2*np.pi,n*8+1)[:-1]
        for ph in(0,np.pi): q=R-bibir/2+bibir*.22*np.cos(t*n/2*1.+ph) if n%2==0 else R-bibir/2+bibir*.22*np.cos(t*(n//2)+ph); K.pipa(f'{nm}__{bibir_b}',np.stack([q*np.sin(t),q*np.cos(t),zf(q)+.0019],1),.0011,True,ns=4)
    zi=lambda x,y:zf(np.hypot(x,y))-TK; y=np.linspace(-1,1,25); gy=.062*y; gz=-TK-.100*np.sqrt(np.clip(1-y**2,0,1))**.9
    K.isi(f'{nm}__{porpax}',[Sj.pita(np.stack([0*y+.0,gy,gz],1),np.repeat([[1.,0,0]],25,0),.0018,.034)]); K.lembar(f'{nm}__{porpax}',lambda u,v:np.stack(np.broadcast_arrays(.042*np.asarray(u),.165*np.asarray(v),-TK-.0008),-1),np.linspace(-1,1,3),np.linspace(-1,1,13),0.,.0012,lambda Q:0*Q-[0,0,1.])
    yy=np.linspace(-1,1,21); hy=.070*yy; hz=zi(-tangan,0)-.050*np.sqrt(np.clip(1-yy**2,0,1)); K.pipa(f'{nm}__{tali}',np.stack([0*yy-tangan,hy,hz],1),.0082,ns=9); [paku(K,f'{nm}__{porpax}',np.array([[-tangan,s_*.070,float(zi(-tangan,.07))]]),[[0,0,-1.]],.011,.005) for s_ in(1,-1)]
    if jumbai:
        for k in range(6):
            a=k*np.pi/3+.52; b=a+np.pi/3; q=np.linspace(a,b,13); rr=(R1-.030)*(1-.05*np.sin((q-a)/(b-a)*np.pi)); K.pipa(f'{nm}__{tali}',np.stack([rr*np.sin(q),rr*np.cos(q),zf(rr)-TK-.004],1),.0026,ns=5)
    _LENGAN.update(siku=(.02,0.,-TK-.045)); HZ=[-tangan,0,float(hz.min())]; return (lambda x,y:np.hypot(x,y)<R+.012),(lambda x,y:zf(np.minimum(np.hypot(x,y),R))-TK-.004),HZ
def perisai_bentuk(K,S,muka='muka',dalam='papan',tepi='tepi_perisai',TK=.007,rt=.005,genggam=.046,nu=45,nv=91,**k):      # hasil: dalam, belakang, titik genggam
    z=float(_zperisai(S,0.,0.)); perisai_papan(K,S,muka=muka,dalam=dalam,tepi=tepi,TK=TK,rt=rt,nu=nu,nv=nv,**{'pegang':('tengah',z-TK-genggam),**k}); D,B_=dalam_dari(S); return D,B_(TK),[0,0,z-TK-genggam]
_cari0=cari_letak; _LENGAN={}
def cari_letak(titik,dalam,ZB,HZ,r,NZ,NP,sk,hadap=50,letak=None,poros=None,putar_=None,nama_='pegangan perisai',bawah=None,tegak=5.):
    """perisai yang dipakai di lengan: siku jatuh di tengah perisai (gelang lengan), tangan di tepinya"""
    if not _LENGAN: return _cari0(titik,dalam,ZB,HZ,r,NZ,NP,sk,hadap=hadap,letak=letak,poros=poros,putar_=putar_ or range(-50,81,10),nama_=nama_,bawah=bawah,tegak=tegak)
    GS=rancang(r,nama_); setg(GS); best=None; HZ=np.asarray(HZ,float); pz=_LENGAN['siku']
    for gp in letak or ([.30,-.50,.30],[.33,-.52,.28],[.27,-.48,.32],[.34,-.48,.30],[.30,-.56,.28],[.36,-.54,.26],[.24,-.46,.34],[.38,-.50,.24]):
        for po in poros or ([0,1,.25],[0,1,0],[-.25,1,.15],[.20,1,.15],[0,1,.50],[-.3,1,.45]):
            with contextlib.redirect_stdout(io.StringIO()): r_=ik('ki',gp,po,[[1,-.6,-.2],[1,-1,-.4],[1,-.2,-.1],[.6,-1,-.6]])
            KI={**r_[0],**GS['ki']}; R,T=dunia(KI); i=ix['tangan_ki']; Rh=R[i]; gw=Rh@(GS['CG']-pos[i])+T[i]; e0=T[ix['siku_ki']] if 'siku_ki' in ix else T[ix['hasta_ki']]; Y_=u_(Rh@GS['PX']); Y_=Y_*np.sign(Y_[1]); ar=e0-gw; x_=u_(ar-Y_*(ar@Y_)); pts=titik(KI)
            for ro in putar_ or (-24,-16,-8,0,8,16):      # sumbu x perisai mengarah dari tangan ke siku
                X_=sumbu(Y_,ro)@x_; Z_=np.cross(X_,Y_); Rm=np.stack([X_,Y_,Z_],1)
                Tm=gw-Rm@HZ; L=(pts-Tm)@Rm; k=(L[:,2]<.12)&(L[:,2]>-.35); k[k]=dalam(L[k,0],L[k,1]); ms=np.full(len(L),-1.); ms[k]=L[k,2]-ZB(L[k,0],L[k,1]); masuk=max(ms.max(),0); hd=np.degrees(np.arctan2(Z_[0],Z_[2])); le=(e0-Tm)@Rm; b=masuk*400+(ms>0).sum()*.03+abs(hd-hadap)*.02+abs(Z_[1])*tegak+np.hypot(le[0]-pz[0],le[1]-pz[1])*14+max(0,abs(le[2]-pz[2])-.02)*20
                if best is None or b<best[0]: best=(b,gp,po,ro,masuk,(ms>0).sum(),hd,KI,Rm,Tm,r_,le)
    b,gp,po,ro,masuk,nl,hd,KI,Rm,Tm,r_,le=best; print('  perisai',gp,po,'putar',ro,'masuk mm',round(masuk*1000,1),'titik',int(nl),'hadap',round(float(hd)),'siku',np.round(le,3))
    KD=ik('ki',(np.array(gp)-Rm[:,2]*.07).tolist(),po,[(r_[1]-P['shoulder']).tolist()])[0]; nk={n:I3 for n in GS['ki']}|{'hasta_ki':I3,'tangan_ki':I3}
    return Rm,Tm,[{'t':NZ+.1,'pose':{n:I3 for n in sk}|nk},{'t':NZ+.7,'pose':sk|nk},{'t':NP,'pose':sk|nk},{'t':NP+.45,'pose':KD|buka(GS['ki'],.35)},{'t':NP+.70,'pose':KI|buka(GS['ki'],.55)},{'t':NP+.9,'pose':KI}],KI
def delapan(W_=.62,H_=1.20,pinggang=.66,bulge=.16):      # perisai angka delapan Mykenai
    def S(u,v): u,v=np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float)); a=np.abs(v); k=np.sqrt(np.clip(1-((a-.50)/.50)**2,.0004,1)); k=np.where(a<.30,np.maximum(k,pinggang+(1-pinggang)*ss((a-.02)/.36)*.92),k); x=u*k*W_/2; z=-bulge*((np.abs(u)*k)**2.2)-bulge*.55*np.clip((a-.48)/.52,0,1)**2.2-.045*np.exp(-(v/.16)**2)*(1-np.abs(u))**0; return np.stack([x,v*H_/2,z],-1)
    return S
def menara(W_=.70,H_=1.25,lengkung=.16,atap=.10):      # perisai menara: setengah tabung dengan tepi atas melengkung
    def S(u,v): u,v=np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float)); th=u*1.15; return np.stack([np.sin(th)/np.sin(1.15)*W_/2,v*H_/2+atap*(1-u**2)*np.clip(v,0,1)**3,-lengkung*(1-np.cos(th))/(1-np.cos(1.15))],-1)
    return S
def dipylon_(W_=.60,H_=.86,pinggang=.34,bulge=.05):      # perisai berpinggang gaya Dipylon
    def S(u,v): u,v=np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float)); a=np.abs(v); k=np.sqrt(np.clip(1-(np.clip(a-.30,0,1)/.70)**2.,.0004,1)); k=k*(1-(1-pinggang)*np.exp(-(a/.24)**2.6)); return np.stack([u*k*W_/2,v*H_/2,-bulge*(u*k)**2-bulge*.8*v**2],-1)
    return S
def lonjong(W_=.60,H_=1.10,bulge=.05,pang=2.,tegak=.02):      # thureos
    def S(u,v): u,v=np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float)); k=np.clip(1-np.abs(v)**pang,.0004,1)**(1/pang); return np.stack([u*k*W_/2,v*H_/2,-bulge*(u*k)**2-tegak*v**2],-1)
    return S
def pelte_(R=.30,gigit=.55,bulge=.03):      # perisai sabit
    def S(u,v): u,v=np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float)); x=u*R; bw=-np.sqrt(np.clip(R**2*1.0001-x**2,0,1)); at=np.minimum(.30*R-gigit*R*np.sqrt(np.clip(1-(u/.86)**2,0,1))+.42*R*np.abs(u)**3,np.sqrt(np.clip(R**2*1.0001-x**2,0,1))); at=np.maximum(at,bw+.0005); y=bw+(at-bw)*(v+1)/2; return np.stack([x,y+.25*R,-bulge*(x**2+y**2)/R**2],-1)
    return S
# ---------------- senjata ----------------
XIPHOS=[(0,.0200),(.12,.0185),(.34,.0150),(.62,.0205),(.80,.0185),(.93,.0100),(1,.0006)]
def sarung_xiphos(KP,LB=.48,lb=XIPHOS,nm='pedang',sarung='kulit_sarung',logam='perunggu',gagang='gading',besi='besi',GP=.046):
    lb2=[(0,.0205),(.5,.0200),(.88,.0180),(.96,.0120),(1,.0006)]; g=sarung_pedang(KP,LB,lb2,kulit=sarung,logam=logam,gelang=(.05,.17),nm=nm,gelang_h=.008,ujung=.040); gagang_pedang(KP,f'{nm}__{gagang}',GP=GP,lilit=0); palang_pedang(KP,f'{nm}__{besi}',.010,L=.038,h=.0065,t=.0095); bonggol(KP,f'{nm}__{besi}',-GP,'kacang',r=.019,t=.011); return g
def sauroter(K,nm,y0,L=.24,r=.0125,bahan='perunggu'): t=np.array([0,.02,.24,.26,.30,.95,1.]); K.loft(f'{nm}__{bahan}',(y0+L-L*t),0.,r*np.array([1.14,1.20,1.16,1.34,1.05,.34,.05]),r*np.array([1.14,1.20,1.16,1.34,1.05,.34,.05]),nj=8)
def dory(K,L_atas=1.25,bawah=-1.10,mata=.27,r=.0122,nm='tombak',besi='besi',kayu='kayu_tombak',tumit='perunggu',bentuk=((0,.16,.28,.46,.80,1),(.0088,.0095,.0170,.0215,.0120,.0006))):
    tombak_lengkap(K,bawah+.20,L_atas,mata,r,nm,bentuk=bentuk,besi=besi,kayu=kayu); sauroter(K,nm,bawah,bahan=tumit,r=r); return bawah
def rusuk_perisai(K,nm,S,w,h,v0=-.97,v1=.97,n=61):      # rusuk tegak (spina) di muka perisai: w(v), h(v) = setengah lebar dan tinggi
    v=np.linspace(v0,v1,n); a=np.linspace(-1,1,9); A_,V=np.meshgrid(a,v,indexing='ij'); ww=w(V); W0=np.ptp(S(np.array([-1.,1.]),np.array([0.,0.]))[:,0])/2; k=np.maximum(np.abs(S(1.+0*V,V)[...,0]),.02); Q=S(np.clip(A_*ww/k,-1,1),V); Q[...,2]+=h(V)*np.sqrt(np.clip(1-A_**2,0,1))+.0004; m=kisi(Q); K.tambah(nm,m[:3] if m[1][:,2].sum()>0 else (m[0],-m[1],m[2][:,::-1]))
def rebah(K,D,B_,HZ):      # putar perisai seperempat putaran di bidangnya, untuk pegangan mendatar: sumbu genggam tetap sumbu y
    R=np.array([[0,1.,0],[-1.,0,0],[0,0,1.]]); K2=Kaku(); [K2.tambah(n,(np.asarray(m[0])@R.T,np.asarray(m[1])@R.T)+tuple(m[2:])) for n,m in K.hasil().items()]; return K2,(lambda x,y:D(-y,x)),(lambda x,y:B_(-y,x)),(R@np.asarray(HZ,float)).tolist()
def halus_sudut(x,y):      # fungsi halus dari sudut 0..180 derajat, simetris kiri dan kanan
    f=Pc(np.r_[-np.array(x[1:4],float)[::-1],x,360-np.array(x[-4:-1],float)[::-1]],np.r_[np.array(y[1:4],float)[::-1],y,np.array(y[-4:-1],float)[::-1]]); return lambda t:f(q_(t))
def _bilah_kaki(s,nm,bahan,y0,y1,n,sudut=165.,teb=.0012,lebih=.0040,ke_atas=True,tumpang=1.35,cembung=.0012,tali=None,relief=None):
    """gelang-gelang pelat bertumpuk di tungkai. ke_atas: gelang bawah menutup gelang atas (celahnya terbuka ke atas)"""
    T,L=s.tungkai(y0,y1,lebih); h=L/n; K2=Kaku(); u=np.linspace(-1,1,25); v=np.linspace(0,1,4)
    for k in range(n):
        def F(a,b,k=k): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); x=np.clip(k*h+b*h*tumpang,0,L); q=T(W(sudut)*a,x); lu=T.luar(q); return q+lu/np.maximum(np.linalg.norm(lu,axis=-1,keepdims=True),1e-9)*(cembung*np.sin(np.pi*b)+teb*2.2*((1-b) if ke_atas else b)+(relief(a,x) if relief else 0))[...,None]
        K2.lembar(f'{nm}__{bahan}',F,u,v,0.,teb,T.luar)
    if tali:
        for a in(.0,.62,-.62): x=np.linspace(.01,L-.01,40); q=T(W(sudut)*a+0*x,x); lu=u_(T.luar(q)); K2.isi(f'{nm}__{tali}',[Sj.pita(q+lu*(teb*3.2+cembung+.0006),np.cross(lu,T.d),.0014,.0045)])
    for n_,m in K2.hasil().items(): s.K.tambah(n_,m); s.K.tambah(n_,cermin([m])[0])
    return s
Zirah.bilah_kaki=_bilah_kaki
AWAL=('linen','kulit_sabuk','tali_kulit','kulit_sepatu','tepi_sepatu','sol')
def _lapis_dari(s,*awalan): s._tambah_lapis([m for n,m in {**s.K.hasil(),**s.J}.items() if n.startswith(awalan)]); return s      # bagian yang sudah jadi (kaku atau lentur) ikut menjadi lapisan terluar
Zirah.lapis_dari=_lapis_dari
def _gelang_lengan(s,nm,bahan,s0,s1,n,sudut=172.,teb=.0013,naik=.0030,tumpang=1.35,cembung=.0012,kembang=.010,rmaks=.085,balik=False,tepi=None,nu=29,nv=4):
    """gelang pelat bertumpuk di sepanjang lengan (manica); jari-jarinya hanya dari lengan, jadi tidak melebar karena pinggul. kembang = corong di ujung atas"""
    from scipy.interpolate import RegularGridInterpolator as RG
    KL=s._licin(s.L,naik); f,_=s.jalan_lengan(); h=(s1-s0)/n; us=np.linspace(-1,1,nu); vs=np.linspace(0,1,nv); xs=np.linspace(s0,s1+h*(tumpang-1),n*3+1); R=[]
    for x in xs:
        c=f(x); t=u_(f(x,1)); u=u_(np.array([.25,1.,0])-t*(t@np.array([.25,1.,0]))); w=np.cross(t,u); d=np.cos(us*W(sudut))[:,None]*u+np.sin(us*W(sudut))[:,None]*w; r=radius(KL.F,s.lo,s.h,np.broadcast_to(c,d.shape),d,rmaks); R.append(np.where(r<.015,np.nan,r))
    R=np.array(R); R=np.where(np.isnan(R),np.nanmedian(R,1,keepdims=True),R); R=np.minimum(R,np.median(R,1,keepdims=True)*1.35); R=np.maximum(N.gaussian_filter(R,(1.5,2.5),mode='nearest'),R-.0015); gR=RG((xs,us),R,bounds_error=False,fill_value=None)
    for k in range(n):
        P_=[]
        for v in vs:
            x=s0+k*h+v*h*tumpang; c=f(x); t=u_(f(x,1)); u=u_(np.array([.25,1.,0])-t*(t@np.array([.25,1.,0]))); w=np.cross(t,u); d=np.cos(us*W(sudut))[:,None]*u+np.sin(us*W(sudut))[:,None]*w; r=gR(np.stack([0*us+min(x,xs[-1]),us],1)); q=(1-v) if balik else v; P_.append(c+d*(r+teb*2.0*q+cembung*np.sin(np.pi*v)+kembang*np.clip(1-(x-s0)/.07,0,1)**2)[:,None])
        P_=np.stack(P_,1); g=RG((us,vs),P_,bounds_error=False,fill_value=None); S=lambda a,b:g(np.stack(np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)),-1)); ct=f(s0+k*h+.5*h); K2=Kaku(); K2.lembar(f'{nm}__{bahan}',S,us,vs,0.,teb,lambda Q,ct=ct:Q-ct)
        if tepi: K2.pipa(f'{nm}__{tepi}',S(us,0*us+(0. if balik else 1.)),.0012,ns=4)
        mid=S(np.array([0.]),np.array([.5]))
        for sg in(1,-1):
            B_=bobot_titik(mid*[sg,1,1])
            for n_,m in K2.hasil().items():
                q=(tuple(m[:3])+(np.zeros((len(m[0]),2)),)); q=q if sg>0 else cermin([q])[0]; w_=np.repeat(B_,len(m[0]),0)
                if n_ in s.J: s.J[n_]=sambung([s.J[n_][:4],q]); s.W[n_]=np.concatenate([s.W[n_],w_])
                else: s.J[n_]=q; s.W[n_]=w_
    return s
Zirah.gelang_lengan=_gelang_lengan

def _jubah_mulus(s,*a,halus=3.,angkat=.005,**k):      # jubah di atas pelat bahu bertingkat: medannya dilicinkan dulu supaya kain tidak ikut bergerigi
    B0,L0=s.B,s.L; s.B=(N.gaussian_filter(B0,halus)-angkat).astype(F4); s.L=(N.gaussian_filter(L0,halus)-angkat).astype(F4); s.kunci=hashlib.sha1((s.kunci+f'mulus{halus}{angkat}{k.get("halangan",())}').encode()).hexdigest(); s.jubah(*a,**{'tepi_rapat':True,**k}); s.B=np.minimum(s.B,B0); s.L=np.minimum(s.L,L0); return s
Zirah.jubah_mulus=_jubah_mulus
def _potong(s,nama,pilih):      # buang segitiga yang titik tengahnya tidak memenuhi pilih(titik)
    for D in(s.J,s.K.M if hasattr(s.K,'M') else {}):
        if nama in D and not isinstance(D[nama],list):
            m=D[nama]; V=np.asarray(m[0]); F_=np.asarray(m[2]); D[nama]=(m[0],m[1],F_[pilih(V[F_].mean(1))])+tuple(m[3:])
    return s
Zirah.potong=_potong
def _dalam_tertutup(s,grup,penutup,y):      # bagian pakaian dalam di bawah ketinggian y tidak digambar lagi setelah lapisan penutup terpasang, supaya tidak menembus di lipatan ketiak
    baru=grup+'dalam'
    for n in [n for n in s.J if n.split('__')[0]==grup]:
        m=s.J[n]; w=s.W.get(n); V=np.asarray(m[0]); F_=np.asarray(m[2]); k=V[F_][:,:,1].mean(1)<y; q=n.replace(grup,baru,1)
        def ambil(f): u,i=np.unique(f,return_inverse=True); return tuple([V[u],np.asarray(m[1])[u],i.reshape(-1,3)]+[np.asarray(x)[u] for x in m[3:]]),u
        (b,ub),(c,uc)=ambil(F_[k]),ambil(F_[~k]); s.J[q],s.J[n]=b,c
        if isinstance(w,np.ndarray): s.W[q],s.W[n]=w[ub],w[uc]
        elif w is not None: s.W[q]=w
    s.ikut={**getattr(s,'ikut',{}),baru:grup}; s.tertutup={**getattr(s,'tertutup',{}),baru:penutup}; s.kunci=hashlib.sha1((s.kunci+repr(('dalam',grup,y))).encode()).hexdigest(); return s
Zirah.dalam_tertutup=_dalam_tertutup
# ---------------- alas kaki dan kelengkapan badan ----------------
def _sandal(s,nm='sepatu',tali='tali_kulit',sol='sol',naik=.030,lebar=.0050,silang=2,lilit_=0,tutup_tumit=True,tebal=.0026,n=5200):
    """sandal bertali: telapak, tali di jari, tali silang di punggung kaki, gelang di mata kaki. naik = tinggi tali di atas mata kaki; lilit_ = jumlah lilitan di betis"""
    at=yA+max(naik,.02)+.03; o=s.iris(yF-.04,at); g,X,Y,Z_,aX,B=o.g,o.X,o.Y,o.Z,o.aX,o.B; f=g.S(B,.0035)-.0004-tebal; f=np.maximum(f,.003-aX)
    k=(B<0)&(Y<yF+.035)&(X>0)&(s.dT[:,:g.n[1]]<0 if s.dT.shape[1]>=g.n[1] else True); p=np.stack([X[k],Z_[k]],1); c=p.mean(0); w,v=np.linalg.eigh(np.cov(p.T)); d=v[:,1]*np.sign(v[1,1]); e=np.array([d[1],-d[0]]); q=(p-c)@d; a0,a1=np.percentile(q,.3),np.percentile(q,99.7); S_=((aX-c[0])*d[0]+(Z_-c[1])*d[1]-a0)/(a1-a0); T_=((aX-c[0])*e[0]+(Z_-c[1])*e[1]); L=a1-a0
    rendah=Y-(yA-.012); J=[]      # jarak ke tiap tali
    J.append(mx(np.abs(S_-.72)*L-lebar*1.5,Y-(yF+.075)))                                     # tali di pangkal jari
    for i in range(silang): z=.56-.13*i; J+= [mx(np.abs((S_-z)*L+sg*T_*.85)-lebar,Y-(yA+.004),yF+.012-Y,(.30-S_)*L) for sg in(1,-1)]
    J.append(mx(np.abs(Y-(yA+naik-.010)-.10*(S_-.25)*L)-lebar*1.1))                           # gelang mata kaki
    J.append(mx(np.abs((Y-yA-naik*.3)+(S_-.24)*L*1.15)-lebar,(S_-.50)*L,yF+.010-Y))             # tali miring dari mata kaki ke sisi tumit
    if tutup_tumit: J.append(mx((S_-.13)*L,Y-(yF+.052)))
    s.kulit(f'{nm}__{tali}',g,mx(f,-(f+tebal*1.6),mn(*J),Y-at+.012,yF-.002-Y),n)
    fa=np.minimum(B,.03); j0=int((yF-g.lo[1])/g.h); al=fa[:,j0:j0+9].min(1); al=N.gaussian_filter(al,1.5)-.0050; a3=np.repeat(al[:,None,:],g.n[1],1); h=np.abs(Y-(yF-.0005))-.0048; s.kulit(f'{nm}__{sol}',g,np.sqrt(np.maximum(a3+.003,0)**2+np.maximum(h+.003,0)**2)-.003+np.minimum(np.maximum(a3+.003,h+.003),0),2200)
    if lilit_:
        T,Lk=s.tungkai(yA+naik+.10*lilit_*.6,yA+naik-.004,.0016); K2=Kaku(); e_=np.linspace(0,1,40*lilit_)
        for ph in(0,np.pi): K2.pipa(f'{nm}__{tali}',T(np.pi+ph+e_*np.pi*lilit_,Lk*(1-e_)),.0022,ns=5)
        for n_,m in K2.hasil().items(): s.K.tambah(n_,m); s.K.tambah(n_,cermin([m])[0])
    return s
Zirah.sandal=_sandal
def mn(*a): r=a[0]; [r:=np.minimum(r,x) for x in a[1:]]; return r
def _pita_badan(s,nm,bahan,y0,y1,off=.0006,teb=.0010,nv=3,sisi=180.,tengah=0.,uv=None,nu=121):
    """pita yang mengelilingi badan di antara dua ketinggian, menempel di lapisan terluar; sisi < 180 = hanya sebagian. uv = (ulang, ) memberi koordinat gambar"""
    T=TabungBadan(np.minimum(s.B,.2),s.lo,s.h,s.CZ,min(y0,y1)-.03,max(y0,y1)+.03,off,None,None,halus=(2.,2.)); F=lambda u,v:(lambda t,y:np.stack([T.r(t,y)*np.sin(t),y,T.CZ+T.r(t,y)*np.cos(t)],-1))(*np.broadcast_arrays(W(tengah)+W(sisi)*np.asarray(u,float),y0+(y1-y0)*np.asarray(v,float)))
    if uv:
        u=np.linspace(-1,1,nu); v=np.linspace(0,1,max(nv,9)); U,V=np.meshgrid(u,v,indexing='ij'); S=F(U,V); lu=u_(T.luar(S)); S=S+lu*teb; m=kisi(S); ok=(m[1].reshape(S.shape)*lu).sum()>0; C=np.stack([(U+1)/2*uv,1-V] if y1>y0 else [(U+1)/2*uv,V],-1).reshape(-1,2); s.K.tambah(f'{nm}__{bahan}',(m[0],m[1] if ok else -m[1],m[2] if ok else m[2][:,::-1],C))
    else: s.K.lembar(f'{nm}__{bahan}',F,np.linspace(-1,1,nu),np.linspace(0,1,nv),0.,teb,T.luar)
    return F
Zirah.pita_badan=_pita_badan
def _gorget(s,nm,bahan,y0=-.128,y1=-.235,sisi=150.,teb=.0016,ruang=.004,tepi=None,runcing=.55,kerah=.016):
    """pelindung leher: kerah tegak lalu bulan sabit di dada atas"""
    U=s._licin(np.minimum(s.B,.2),ruang).F; us=np.linspace(-1,1,73); vs=np.linspace(0,1,19); P_=[]; cz=s.CZ-.008
    for u in us:
        t=W(sisi)*u; yb=y0+(y1-y0)*np.clip(np.cos(t*runcing*1.15),.18,1); R=[]
        for v in vs:
            y=y0+(yb-y0)*v; c=np.array([[0,y,cz]]); d=np.array([[np.sin(t),0,np.cos(t)]]); R.append(float(radius(U,s.lo,s.h,c,d,.20)[0]))
        P_.append((t,yb,R))
    R=np.array([p[2] for p in P_]); R=np.minimum(R,.155); Ub=np.minimum(s.dT,.2); yv=np.stack([y0+(p[1]-y0)*vs for p in P_]); tt=np.repeat(np.array([p[0] for p in P_])[:,None],len(vs),1); cb=np.stack([0*yv,yv,0*yv+cz],-1).reshape(-1,3); db=np.stack([np.sin(tt),0*tt,np.cos(tt)],-1).reshape(-1,3); Rb=radius(Ub,s.lo,s.h,cb,db,.20).reshape(yv.shape); R=np.where(yv>-.150,np.minimum(R,Rb+.013+ruang),R); R=np.maximum(N.gaussian_filter(N.maximum_filter(R,3),(2.2,1.6),mode='nearest'),R-.001); YB=np.array([p[1] for p in P_]); from scipy.interpolate import RegularGridInterpolator as RG
    g=RG((us,vs),R); yb=lambda u:np.interp(u,us,YB); F=lambda u,v:(lambda u,v:(lambda r,y:np.stack([r*np.sin(W(sisi)*u),y,cz+r*np.cos(W(sisi)*u)],-1))(g(np.stack([u,np.clip(v,0,1)],-1)),y0+(yb(u)-y0)*np.clip(v,0,1)+kerah*np.clip(.18-v,0,1)/.18))(*np.broadcast_arrays(np.clip(np.asarray(u,float),-1,1),np.asarray(v,float)))
    lu=lambda Q:(Q-[0,0,cz])*[1,0,1]+[0,.04,0]; s.K.lembar(f'{nm}__{bahan}',F,us,vs,ruang*.2,teb,lu)
    if tepi: [s.K.pipa(f'{nm}__{tepi}',F(us,0*us+v)+u_(lu(F(us,0*us+v)))*teb,.0022,ns=6) for v in(0,1)]
    return F
Zirah.gorget=_gorget
def _lencana(s,nm,bahan,x,y,w,h,cembung=.004,teb=.0012,n=21):      # lempeng bergambar di dada: koordinat gambar penuh, pusat (x,y), setengah ukuran w,h
    u=np.linspace(-1,1,n); U,V=np.meshgrid(u,u,indexing='ij'); q=np.maximum(np.abs(U),np.abs(V)); rr=np.hypot(U,V)+1e-9; A,B_=U*q/rr,V*q/rr; F_=np.minimum(s.B,.2); c=np.stack([x+A*w,y+B_*h,0*A+s.CZ],-1); z=radius(F_,s.lo,s.h,c.reshape(-1,3),np.broadcast_to([0,0,1.],(n*n,3)),.34).reshape(n,n); z=np.maximum(N.gaussian_filter(z,2.,mode='nearest'),z-.0008); S=c.copy(); S[...,2]+=z+teb+cembung*np.clip(1-q**2,0,1); m=kisi(S); ok=m[1][:,2].sum()>0; C=np.stack([(A+1)/2,(1-B_)/2],-1).reshape(-1,2); s.K.tambah(f'{nm}__{bahan}',(m[0],m[1] if ok else -m[1],m[2] if ok else m[2][:,::-1],C)); return S[n//2,n//2]
Zirah.lencana=_lencana
def _di_punggung(s,S_,y=-.36,miring=0.,jarak=.005,geser=0.,condong=0.):
    """perisai S_ (muka ke +z) digantung di punggung: muka ke belakang, sedekat mungkin tanpa menembus"""
    R=sumbu([1.,0,0],condong)@sumbu([0,1.,0],180)@sumbu([0,0,1.],miring); G=S_.hasil(); A=np.concatenate([titik_permukaan(m[0],m[2],.008) for m in G.values()])@R.T; F_=np.minimum(s.B,s.L); z=-.05
    while z>-.45 and sampel(F_,s.lo,s.h,A+[geser,y,z]).min()<jarak: z-=.003
    T=np.array([geser,y,z]); print('  perisai di punggung z',round(z,3)); [s.K.tambah(n,putar(m,R,T)) for n,m in G.items()]; return lambda p:np.asarray(p,float)@R.T+T
Zirah.di_punggung=_di_punggung
def _tali_silang(s,nm,bahan,titik_,w=.010,teb=.0026,off=.0030,n=64): s.tali_badan(nm,bahan,titik_,w=w,teb=teb,n=n,off=off); return s
Zirah.tali_silang=_tali_silang
# ---------------- perisai Makedonia: cekung bundar tanpa bibir, hiasan timbul ----------------
def perisai_makedonia(K,R=.32,D=.07,TK=.006,muka='perunggu_terang',isi='kulit_perisai',porpax='perunggu',tali='tali_pegangan',nm='perisai',kelompok=6,garis_=4,bintang=16,pusat=.30,bintik=True,tangan=None):
    zf=lambda r:-D*np.clip(np.asarray(r,float)/R,0,1)**2.1; tg=tangan or R-.035; r=np.r_[.0005,np.linspace(.03,R,36)]; putaran(K,f'{nm}__{muka}',r,zf(r)); putaran(K,f'{nm}__{muka}',[R,R+.0022,R],[zf(R),zf(R)-TK*.5,zf(R)-TK]); putaran(K,f'{nm}__{isi}',r,zf(r)-TK,keluar=-1); nz=lambda p:u_(np.stack([2.1*D/R*(p[:,0]/R)*np.clip(np.hypot(p[:,0],p[:,1])/R,1e-3,1)**.1,2.1*D/R*(p[:,1]/R)*np.clip(np.hypot(p[:,0],p[:,1])/R,1e-3,1)**.1,1+0*p[:,0]],1)); e=np.linspace(0,2*np.pi,121)[:-1]; P3=lambda x,y,o=0.:np.stack(np.broadcast_arrays(x,y,zf(np.hypot(x,y))+o),-1)
    ling=lambda q,w=.0016:K.pipa(f'{nm}__{muka}',P3(q*np.sin(e),q*np.cos(e),.0010),w,True,ns=6); rp=R*pusat; [ling(q,w) for q,w in((rp,.0022),(rp+.008,.0014),(R-.006,.0026),(R-.015,.0015))]
    for k in range(bintang):      # sinar bintang: piramida tipis
        a=2*np.pi*k/bintang; b=np.pi/bintang; r0=rp*.34; r1=rp*(.90 if k%2==0 or bintang<12 else .70); q=np.array([P3(r0*np.sin(a-b),r0*np.cos(a-b)),P3(r1*np.sin(a),r1*np.cos(a),.0004),P3(r0*np.sin(a+b),r0*np.cos(a+b)),P3(r0*.95*np.sin(a),r0*.95*np.cos(a),.0042)]); F_=np.array([[0,3,1],[3,2,1]]); V=q[F_].reshape(-1,3); n_=u_(np.cross(V[1::3]-V[0::3],V[2::3]-V[0::3])); n_=n_*np.sign(n_[:,2:]); ok=np.cross(V[1]-V[0],V[2]-V[0])[2]>0; I_=np.arange(6).reshape(-1,3); K.tambah(f'{nm}__{muka}',(V,np.repeat(n_,3,0),I_ if ok else I_[:,::-1]))
    K.bola(f'{nm}__{muka}',P3(0.,0.,.0006),rp*.20,(1,1,.34),3); T_=[]
    for k in range(kelompok):
        a=2*np.pi*(k+.5)/kelompok; c=np.array([np.sin(a),np.cos(a)])*(R-.016); dalam_r=(R-.016-rp-.018)
        for j in range(garis_):
            q=dalam_r*(1-.17*j); t=np.linspace(-1.75,1.75,41); x=c[0]-q*np.sin(a+t*.98); y=c[1]-q*np.cos(a+t*.98); ok=np.hypot(x,y)<R-.017; K.pipa(f'{nm}__{muka}',P3(x[ok],y[ok],.0012),.0021,ns=6)
        z=c*(1-.30*dalam_r/R); T_.append(np.r_[z,.0075])
        a2=2*np.pi*k/kelompok
        if bintik: T_+=[np.r_[np.array([np.sin(a2+d),np.cos(a2+d)])*q,.0045] for q,d in((rp+.030,0),(rp+.058,0),(R-.034,.11),(R-.034,-.11),(R-.055,0))]
    for t in T_: p=np.array([[t[0],t[1],float(zf(np.hypot(t[0],t[1])))]]); paku(K,f'{nm}__{muka}',p,nz(p[:,:2]),t[2],t[2]*.5)
    if bintik: a=np.linspace(0,2*np.pi,49)[:-1]; p=P3((rp+.0165)*np.sin(a),(rp+.0165)*np.cos(a)); paku(K,f'{nm}__{muka}',p,nz(p[:,:2]),.0032,.0018)
    y=np.linspace(-1,1,25); K.isi(f'{nm}__{porpax}',[Sj.pita(np.stack([0*y+.02,.062*y,-TK-.100*np.sqrt(np.clip(1-y**2,0,1))**.9],1),np.repeat([[1.,0,0]],25,0),.0018,.030)]); [paku(K,f'{nm}__{porpax}',np.array([[.02+dx,s_*.064,-TK-.0008]]),[[0,0,-1.]],.006,.003) for s_ in(1,-1) for dx in(-.018,.018)]
    hz=float(zf(tg))-TK-.050*np.sqrt(np.clip(1-y**2,0,1)); K.pipa(f'{nm}__{tali}',np.stack([0*y-tg,.060*y,hz],1),.0070,ns=8); _LENGAN.update(siku=(.02,0.,-TK-.045)); return (lambda x,y:np.hypot(x,y)<R+.010),(lambda x,y:zf(np.minimum(np.hypot(x,y),R))-TK-.004),[-tg,0,float(hz.min())]
def linotoraks(Z,nm='zirah',bahan='linen_putih',tepi='biru',ikat='tali_kulit',y0=-.610,y_leher=-.235,y_ketiak=-.390,teb=.0050,ptera=True,warna_ptera=None,panjang=.150,n=24,lapis=2,tepi_ptera=None,rumbai=None,seli=None,epomis=True,kembang=.006,**k):
    """zirah tabung berlapis dengan dua lidah bahu dan rumbai"""
    if ptera: Z.pteruges(nm,warna_ptera or bahan,y0=y0+.020,panjang=panjang,n=n,lapis=lapis,tepi=tepi_ptera or tepi,rumbai=rumbai,seli=seli)
    Z.zirah_dada(nm,bahan,y0=y0,y_leher=y_leher,y_ketiak=y_ketiak,ruang=.006,teb=teb,tepi=.0026,jns_tepi=tepi,kembang=kembang); Z.tambah_medan((nm+'__',))
    if epomis: Z.epomis(nm,bahan,tepi=tepi,ikat=ikat,**k)
    return Z
def otot_perunggu(Z,nm='zirah',bahan='perunggu_terang',y0=-.600,ptera='kulit',panjang=.150,n=24,lapis=2,bahu=True,ptera_bahu=True,turun=.055,tepi_ptera=None,k=1.,y_leher=-.245,lidah=None):
    """zirah berotot dua lembar dengan rumbai pinggul dan bahu"""
    if ptera: Z.pteruges(nm,ptera,y0=y0-.010,panjang=panjang,n=n,lapis=lapis,tepi=tepi_ptera)
    Z.zirah_dada(nm,bahan,y0=y0,y_leher=y_leher,y_ketiak=-.395,ruang=.007,relief=otot(k),kembang=.016,tepi=.0030,nu=getattr(Z,'otot_nu',97),nv=getattr(Z,'otot_nv',81),bawah=lambda t:-turun*np.clip(np.cos(t),0,1)**3); Z.tambah_medan((nm+'__',))
    if ptera and ptera_bahu: Z.pteruges_bahu(nm,ptera,tepi=tepi_ptera)
    if bahu: Z._lidah_bahu(nm,bahan,x=.092,lebar=.030,y0=-.275,a0=24,a1=150,teb=.0016,kaku=.6,gulung=bahan,bentuk=lidah or(lambda e:1-.25*np.sin(e*np.pi)))
    return Z
def jambul_tinggi(H,bahan,logam='perunggu_terang',tiang=.10,busur=.100,lebar=.020,bulu=.050,miring=-12.,paku_=True,nm='jambul',n=46):
    """penyangga jambul helm kerucut: tabung bercincin, busur tapal kuda, dan bulu kuda di tepi luarnya"""
    q=H.tahap('penyangga',16,[0,.10,.02]); K=H.K; p0=H(0.,1.,0.)*[0,1,1]; ro=sumbu([1.,0,0],miring); pr=ro@np.array([0,1.,0]); P0=p0+[0,-.010,0]
    bubut(K,f'{q}__{logam}',[0,.006,.010,.030,.050,.056,.062,tiang-.016,tiang-.010,tiang-.002,tiang+.004],[.013,.0135,.0085,.0080,.0080,.0115,.0080,.0078,.0120,.0120,.006],16,T=P0)
    a=np.linspace(W(-112),W(112),61); c=P0+[0,tiang+.004-.0,0]; R_=busur; ct=c-np.array([0,R_,0]); ar=np.stack([0*a,np.cos(a),np.sin(a)],1)@ro.T; L=ct+ar*R_; u=np.linspace(-1,1,5); S=np.stack([L+np.array([x*lebar,0,0]) for x in u],1)
    K.lembar(f'{q}__{logam}',lambda A,B:(lambda A,B:np.stack([B*lebar,np.interp(A,a,L[:,1]),np.interp(A,a,L[:,2])],-1))(*np.broadcast_arrays(np.asarray(A,float),np.asarray(B,float))),a,u,0.,.0022,lambda Q:(Q-ct)*[0,1,1])
    for s_ in(1,-1): K.pipa(f'{q}__{logam}',L+ar*.002+[s_*lebar,0,0],.0019,ns=6)
    if paku_: [paku(K,f'{q}__{logam}',(L[i]+[s_*(lebar),0,0])[None],[[s_,0,0]],.0045,.0028) for i in range(4,61,6) for s_ in(1,-1)]
    r=np.random.default_rng(3); g=H.tahap(nm,18,[0,.14,.02])
    for i in range(n):
        t=a[0]+(a[-1]-a[0])*(i+.5)/n; d=np.array([0,np.cos(t),np.sin(t)])@ro.T; tg=np.array([0,-np.sin(t),np.cos(t)])@ro.T
        for j in range(5): x=(j/4-.5)*1.5*lebar; h=bulu*r.uniform(.88,1.04); p=ct+d*(R_+.002)+[x,0,0]; K.pipa(f'{g}__{bahan}',np.array([p,p+d*h*.5+tg*r.normal(0,.0015),p+d*h+tg*r.normal(0,.004)+[x*.25,0,0]]),np.array([.0026,.0026,.0010]),ns=4)
def _tali_miring(s,nm,bahan,A,S,w=.0090,teb=.0026,off=.0012,arah=1,n=57,kendur=.010,bawah=0.,mentah=False):
    """setengah tali bahu: dari puncak bahu (titik A di dalam badan) lewat dada (arah=1) atau punggung (-1) ke titik S di pinggul, mengikuti permukaan terluar dan teregang di atas lekukan"""
    F_=np.minimum(s.B,.2); A,S=np.asarray(A,float),np.asarray(S,float); C=(A*.55+S*.45)*[1,1,0]+[0,0,A[2]*.55+s.CZ*.45]; e1=u_(A-C); q=S-C; e2=u_(q*[0,0,1.]-e1*(e1@(q*[0,0,1.]))) if False else u_(np.array([0,0,float(arah)])-e1*(e1[2]*arah)); N_=np.cross(e1,e2); sd=q-N_*(q@N_); aS=np.arctan2(sd@e2,sd@e1); aS=aS if aS>0 else aS+2*np.pi; a=np.linspace(0,aS,n); ds=q@N_; us=np.linspace(-1,1,5); P_=[]; k=ss(a/aS)
    for u in us:
        d=np.cos(a)[:,None]*e1+np.sin(a)[:,None]*e2; c=C+N_*(u*w)+k[:,None]*N_*ds; r=radius(F_,s.lo,s.h,c,d,.45); x,y=r*np.cos(a),r*np.sin(a)
        rr=r.copy()      # selubung cembung di sekitar: tali teregang, tetapi paling jauh `kendur` dari permukaan
        for i in range(n):
            for j in range(max(0,i-9),i):
                for l in range(i+1,min(n,i+10),2):
                    den=(x[l]-x[j])*np.sin(a[i])-(y[l]-y[j])*np.cos(a[i])
                    if abs(den)>1e-9: t=(x[l]-x[j])*y[j]-(y[l]-y[j])*x[j]; rr[i]=max(rr[i],min(t/den if t/den>0 else 0,r[i]+kendur))
        P_.append((c,d,rr))
    R=np.stack([p[2] for p in P_],1); g0=N.gaussian_filter(R,(2.6,1.6),mode='nearest'); ft=g0+np.clip(N.gaussian_filter(N.maximum_filter(R-g0,size=(7,3)),(2.2,1.),mode='nearest'),0,1); G=np.stack([p[0]+p[1]*ft[:,i:i+1] for i,p in enumerate(P_)],1); from scipy.interpolate import RegularGridInterpolator as RG
    if mentah: return G
    g=RG((np.linspace(0,1,n),us),G); lu=lambda Q:(Q-(A*.5+S*.5)*[1,1,0]-[0,0,s.CZ]); K2=Kaku(); K2.lembar(f'{nm}__{bahan}',lambda p,u:g(np.stack(np.broadcast_arrays(np.clip(np.asarray(p,float),0,1),np.clip(np.asarray(u,float),-1,1)),-1)),np.linspace(0,1,n),us,off,teb,lu); [s.K.tambah(n_,m) for n_,m in K2.hasil().items()]; s.Gt=(g,lu,off+teb); return G[-1,2]
Zirah.tali_miring=_tali_miring
def _tali_penuh(s,nm,bahan,A,S1,S2,w=.0090,teb=.0026,off=.0012,kendur=.010,n=57,hias=None,b=8):
    """tali bahu utuh: dari pinggul (S2) lewat punggung, puncak bahu (di atas A), dada, sampai pinggul (S1). Dua paruh tali_miring disambung mulus di puncak bahu"""
    from scipy.interpolate import RegularGridInterpolator as RG
    G1=s.tali_miring(nm,bahan,A,S1,w=w,arah=1,kendur=kendur,n=n,mentah=True); G2=s.tali_miring(nm,bahan,A,S2,w=w,arah=-1,kendur=kendur,n=n,mentah=True)
    if (G1[b,4]-G1[b,0])@(G2[b,4]-G2[b,0])<0: G2=G2[:,::-1]
    G=np.concatenate([G2[::-1],G1]); m=len(G); i0,i1=n-1-b,n+b; k=np.r_[np.arange(i0-7,i0+1),np.arange(i1,i1+8)]; c=G[:,2]; L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c[k],axis=0),axis=1))]; j=np.arange(i0,i1+1); q=(j-i0)/(i1-i0); l=L[7]+(L[8]-L[7])*q; cs=Cs(L,c[k]); p=cs(l); t=u_(cs(l,1)); sd=lambda i:(G[i,4]-G[i,0])/2; v=sd(i0)[None]*(1-q)[:,None]+sd(i1)[None]*q[:,None]; v=v-t*(v*t).sum(1,keepdims=True); v=u_(v)*w
    Q=p[:,None]+v[:,None]*np.linspace(-1,1,5)[None,:,None]; F_=np.minimum(s.B,.2); C=np.array([A[0],-.235,A[2]]); d=Q-C; r0=np.linalg.norm(d,axis=-1); d=d/r0[...,None]; sj=np.linspace(.022,-.045,68); P3=C+d[...,None,:]*(r0[...,None]+sj)[...,None]; f3=N.map_coordinates(F_,np.moveaxis((P3-s.lo)/s.h,-1,0),order=1,mode='nearest')<0; r=np.where(f3.any(-1),r0+sj[np.argmax(f3,-1)],r0); g0=N.gaussian_filter(r,(2.2,1.2),mode='nearest'); r=g0+np.clip(N.gaussian_filter(N.maximum_filter(r-g0,size=(5,3)),(1.6,.8),mode='nearest'),0,1); w_=np.clip(np.minimum(q,1-q)*(i1-i0)/3,0,1)[:,None,None]; G[j]=(C+d*r[...,None])*w_+G[j]*(1-w_)
    gs=N.gaussian_filter1d(G,1.2,axis=0,mode='nearest'); f=np.exp(-((np.arange(m)-(n-.5))/(b*.9))**4)[:,None,None]; G=G*(1-f)+gs*f+0; us=np.linspace(-1,1,5); S0=(np.asarray(S1,float)+np.asarray(S2,float))/2; lu=lambda X:X-np.array([(A[0]*.5+S0[0]*.5),(A[1]*.5+S0[1]*.5),s.CZ]); K2=Kaku(); g=RG((np.linspace(0,1,m),us),G); K2.lembar(f'{nm}__{bahan}',lambda p,u:g(np.stack(np.broadcast_arrays(np.clip(np.asarray(p,float),0,1),np.clip(np.asarray(u,float),-1,1)),-1)),np.linspace(0,1,m),us,off,teb,lu); [s.K.tambah(n_,x) for n_,x in K2.hasil().items()]
    if hias:
        for z,H_ in((1,G[n:]),(-1,G[:n][::-1])): hias((RG((np.linspace(0,1,n),us),H_),lu,off+teb),z)
Zirah.tali_penuh=_tali_penuh
def _telamon(s,KP,g,bahan='tali_kulit',sisi=1,y=-.600,w=.0085,bahu=-.095,teb=.0026,sb=None,nm_tali=None,hias=None,off=.0012,**k):
    """menggantung sarung pedang pada tali yang menyeberang dada dari bahu kanan (sisi=1: pedang di pinggul kiri)"""
    K0=s.K; lama=(getattr(s,'Sb',None),getattr(s,'ys',None),getattr(s,'sabuk_teb',None),getattr(s,'luar',None)); s.K=Kaku(); s.sabuk('x',bahan,y=y,w=.008,ujung=0); s.K=K0; nm=next(iter(KP.hasil())).split('__')[0]; R,T=s.gantung(KP,g,sisi=sisi,tali=bahan,tali_w=min(w*.8,.0085),**k); A=sorted([(float(np.arctan2(p[0]*1.,p[2]-s.CZ)),p) for p in [(R@np.asarray(t,float)+T)*[sisi,1,1] for t in g]],key=lambda a:abs(a[0])); S=[s.Sb(a,0.,.0) for a,_ in(A[0],A[-1])]; b=bahu*sisi
    s.tali_penuh(nm_tali or nm,bahan,[b,-.180,-.015],S[0],S[1],w=w,teb=teb,hias=hias,off=off)
    if lama[0]: s.Sb,s.ys,s.sabuk_teb,s.luar=lama
Zirah.telamon=_telamon

class HelmFrigia(Helm):
    """helm berpuncak tinggi yang menekuk ke depan: di atas yp garis tengahnya melengkung dengan kelengkungan kap (1/m)"""
    def __init__(s,Z,yp=.13,kap=8.,**k): s.yp,s.kap=yp,kap; super().__init__(Z,**k)
    def dasar(s,t,f):
        q=super().dasar(t,f); h=np.maximum(q[...,1]-s.yp,0); hs=h-np.minimum(h,.02)*.5*np.exp(-h/.03); th=hs*s.kap; z=q[...,2]-s.CZ; return np.stack([q[...,0],np.where(h>0,s.yp+(h-hs)+np.sin(th)/s.kap-z*np.sin(th),q[...,1]),s.CZ+np.where(h>0,(1-np.cos(th))/s.kap+z*np.cos(th),z)],-1)
    def n(s,t,f):
        e=2e-3; t,f=np.broadcast_arrays(np.asarray(t,float),np.asarray(f,float)); f=np.minimum(f,1-3e-3); m=u_(np.cross(s.dasar(t+e,f)-s.dasar(t-e,f),s.dasar(t,f+e)-s.dasar(t,f-e))); r=np.cross(s.dasar(1+e,.2)-s.dasar(1-e,.2),s.dasar(1.,.2+e)-s.dasar(1.,.2-e)); return m*np.sign(r@(s.dasar(1.,.2)-[0,s.Yb,s.CZ]))
def kopis(K,nm='pedang',LB=.50,besi='besi',gagang='gagang',RC=-.75):      # pedang lengkung bermata satu, gagang berkepala burung; hasil lebar bilah
    lb=[(0,.0150),(.18,.0140),(.45,.0190),(.70,.0255),(.88,.0190),(1,.0006)]; bilah_pedang(K,f'{nm}__{besi}',LB,lb,tb=.0034,RC=RC,jenis='satu'); gagang_burung(K,nm,gagang); return lb
def gagang_burung(K,nm,bahan='gagang',GP=.050):      # gagang yang menekuk menutup jari, berujung kepala burung
    e=np.linspace(0,1,26); p=Cs(range(6),np.array([[0,.022,0],[0,-.010,0],[-.002,-GP,0],[.006,-GP-.030,0],[.030,-GP-.040,0],[.046,-GP-.022,0]]))(e*5); r=np.interp(e,[0,.1,.5,.72,.84,.93,1],[.0165,.0125,.0125,.0150,.0140,.0075,.0015]); K.pipa(f'{nm}__{bahan}',p,r,ns=12); K.bola(f'{nm}__{bahan}',p[0],.0165,(1.25,.45,.75),2)
def rumbai_kuning(): pass
# ---------------- perlengkapan hoplites yang dipakai banyak set ----------------
def betis_hoplit(Z,bahan='perunggu_terang',y0=-1.050,y1=-1.505,lutut=.035,nm='betis',k=1.,tepi=None,**a):      # pelindung betis berotot, menjepit tanpa tali
    r=lambda q,x:.30*np.clip(-x,0,1)+k*(.0045*g_(q,.10)+.0045*np.exp(-((x-.022)/.030)**2)*np.exp(-(q/.45)**2)+.0028*(np.exp(-((np.abs(q)-.48-.35*x)/.060)**2)+np.exp(-((np.abs(q)-.72-.25*x)/.055)**2))*ss((x-.08)/.05)*ss((.36-x)/.08)); Z.pelindung_kaki(nm,bahan,y0=y0,y1=y1,sudut=150,lebih=.0035,lutut=lutut,relief=r,tepi=.0016,jns_tepi=tepi,**{**dict(nu=45,nv=61),**a}); return Z
def helm_korintus(Z,bahan='perunggu_terang',garis=None,Yt=.166,bulu='bulu_kuda',warna2=None,tinggi=.060,ekor=.22,tiang=0.,tepi='garis',lengkung_=1.,helai=900,**k):
    H=Helm(Z,AX=.1010,AF=.1230,AB=.1250,Yb=.040,Yt=Yt,pang=2.1,profil=[(0,1),(.20,.985),(.42,.905),(.62,.77),(.80,.56),(.92,.34),(1,.03)]); H.kubah(bahan,gulung=0)
    H.dinding_garis(bahan,garis or garis_korintus(**k),lu=lambda t,d:lengkung_*(.020*np.clip((d-.095)/.04,0,1)**2*(q_(t)>95)-.012*np.sin(np.clip(d/.11,0,1)*np.pi)*np.clip((q_(t)-100)/40,0,1))+.010*np.clip(1-q_(t)/50,0,1)*np.clip(d/.06,0,1))
    H.tepi_garis(bahan,jarak=.005,**(dict(titik=.0075,r=.0015) if tepi=='titik' else {}))
    if bulu: H.jambul_sikat(bulu,tinggi=tinggi,warna2=warna2,ekor=ekor,tiang=tiang,n=helai)
    return H
def helm_pilos(Z,bahan='perunggu_terang',tumpul=.0,tepi=.0,Yt=.242,tali='tali_kulit'):      # helm kerucut: bibir melebar dengan satu lekuk di atasnya
    H=Helm(Z,AX=.1000,AF=.1200,AB=.1230,Yb=.040,Yt=Yt,pang=2.1,profil=[(0,1),(.10,.975),(.30,.84+.04*tumpul),(.52,.62+.10*tumpul),(.74,.37+.12*tumpul),(.90,.17+.10*tumpul),(.97,.08+.07*tumpul),(1,.02)],relief=lambda t,f:.0030*np.clip(1-f/.05,0,1)-.0018*np.exp(-((f-.085)/.020)**2)); H.kubah(bahan,gulung=.0020)
    if tepi: H.pinggiran(bahan,lebar=lambda t:tepi+0*t,turun=lambda t,v:.45*v)
    if tali:
        for sg in(1,-1): p=Cs(range(4),np.array([H(W(88),.03,.002),[.089,-.055,.030],[.050,-.108,.058],[0,-.122,.066]]))(np.linspace(0,3,24))*[sg,1,1]; Z.K.pipa(H.tahap('tali',4,[0,.0,.0])+f'__{tali}',p,.0018,ns=5)
    return H
def exomis(Z,nm,bahan,hem=-.985,tepi=None,ikat=-.600,A=(.050,-.178,-.015),S=(-.160,-.395),**k):
    """tunik satu bahu: bahu dan dada kanan pemakai terbuka. Dijahit sebagai tunik tanpa lengan, lalu dipotong sepanjang bidang dari bahu kiri ke bawah ketiak kanan"""
    B0,L0=s_B(Z); Z.baju(nm,bahan,hem=hem,leher=-.135,lengan=.0,**{**dict(longgar=.006,kibar=.050,lipat=.027,cekik=.012,leher_lebar=.02,ikat=ikat,tepi=tepi,tepi_w=.008,tepi_di=('hem',)),**k})
    A=np.array(A); S=np.array([S[0],S[1],Z.CZ]); d=u_((A-S)*[1,1,0]); N_=np.array([-d[1],d[0],0.])      # arah ke sisi telanjang
    P0=np.array([A[0],-.118,0.]); d2=u_(P0-S*[1,1,0]); N_=np.array([-d2[1],d2[0],0.]); N_=N_*np.sign(N_@(np.array([-.12,-.14,0])-P0))
    Z.potong_bidang((nm,),P0,N_)
    Z.tali_penuh(nm,tepi or bahan,[P0[0]-N_[0]*.004,-.165,-.015],[S[0]+.004,S[1],Z.CZ],[S[0]+.004,S[1],Z.CZ],w=.0065,teb=.0042,off=-.0030,kendur=.004)
    g=Grid(Z.lo,Z.lo+(np.array(Z.B.shape)-.5)*Z.h,Z.h); T=((g.X-P0[0])*N_[0]+(g.Y-P0[1])*N_[1])>.006; Z.B=np.where(T,np.minimum(Z.B+.0,B0),Z.B).astype(F4) if False else np.where(T,B0,Z.B).astype(F4); Z.L=np.where(T,L0,Z.L).astype(F4); Z.kunci=hashlib.sha1((Z.kunci+'exomis').encode()).hexdigest(); return Z
def s_B(Z): return np.array(Z.B),np.array(Z.L)
def potong_bidang(m,P0,N_):      # buang sisi (p-P0).N > 0, segitiga di garis potong dipotong tepat
    V=np.asarray(m[0],float); F_=np.asarray(m[2]); ex=[V,np.asarray(m[1],float)]+[None if q is None else np.asarray(q,float) for q in m[3:]]; d=(V-P0)@N_; k=d[F_]>0; c=k.sum(1); out=[F_[c==0]]; baru=[[] for _ in ex]; nv=len(V)
    for j in np.flatnonzero((c==1)|(c==2)):
        f=F_[j]; r=next(i for i in range(3) if (k[j][i] if c[j]==1 else not k[j][i])); a,b,e=f[r],f[(r+1)%3],f[(r+2)%3]; t1=d[a]/(d[a]-d[b]); t2=d[a]/(d[a]-d[e])
        for q,x in zip(baru,ex):
            if x is not None: q.append(x[a]+(x[b]-x[a])*t1); q.append(x[a]+(x[e]-x[a])*t2)
        p,q_i=nv,nv+1; nv+=2; out.append(np.array([[p,b,e],[p,e,q_i]] if c[j]==1 else [[a,p,q_i]]))
    ex=[None if x is None else (np.vstack([x,np.array(q)]) if q else x) for x,q in zip(ex,baru)]; F2=np.vstack(out); u,f2=np.unique(F2,return_inverse=True); ex=[None if x is None else x[u] for x in ex]; return (ex[0],ex[1],f2.reshape(-1,3))+tuple(ex[2:])
def _potong_bidang(s,grup,P0,N_):      # memotong bagian yang mengikuti tulang beserta bobotnya
    for n in [n for n in s.J if n.split('__')[0] in grup]:
        m=s.J[n]; w=s.W.get(n); ada=isinstance(w,np.ndarray)
        q=potong_bidang(tuple(m)+((w,) if ada else ()),np.asarray(P0,float),np.asarray(N_,float)); s.J[n]=q[:-1] if ada else q
        if ada: s.W[n]=q[-1]
    q=s.W.get('_badan')      # kulit manekin yang terbuka oleh potongan harus tampak lagi
    if q and q[0] in grup: v=np.asarray(MANEKIN['manekin'][0]); s.W['_badan']=(q[0],q[1]&(((v-np.asarray(P0,float))@np.asarray(N_,float))<-.006))
    s.kunci=hashlib.sha1((s.kunci+repr(('potong3',grup,list(map(float,P0)),list(map(float,N_))))).encode()).hexdigest(); return s
Zirah.potong_bidang=_potong_bidang
def rambut_panjang(Z,warna='rambut_kepala',y0=-.045,y1=-.275,n=30,sisi=82,nm='rambut',r=.0062,pusat=180,naik=.004,hulu=.070,awal=1.):      # untaian rambut panjang yang keluar dari bawah helm ke bahu dan punggung
    F_=np.minimum(Z.B,.2); rg=np.random.default_rng(7); sm=Kaku()
    for i in range(n):
        t0=W(pusat-sisi+2*sisi*(i+.5)/n+rg.normal(0,1.)); L=y1*(1-.20*abs((i+.5)/n-.5)*2)*rg.uniform(.94,1.04); y=np.linspace(y0,L,22); q=(y0-y)/(y0-y1); t=t0+.035*np.sin(q*9+i*1.7)*q; d=np.stack([np.sin(t),0*t,np.cos(t)],1); c=np.stack([0*t,y,0*t-.010],1); R=radius(F_,Z.lo,Z.h,c,d,.16); R=np.maximum(np.where(R<.03,hulu,R),hulu); R=np.minimum.accumulate(R[::-1])[::-1] if False else np.maximum(N.gaussian_filter1d(R,1.6,mode='nearest'),R-.001); w=np.interp(q,[0,.1 if awal==1. else .3,.8,1],[awal,1,.8,.15]); p=c+d*(R+naik+r*.55+.0016*np.cos(q*22+i))[:,None]; sm.pipa(f'{nm}__{warna}',p,r*w,ns=6)
    for n_,m in sm.hasil().items(): Z.K.tambah(n_,m)
    return Z
def meander(f,dasar='#e6dec9',garis_='#2b2a2a',n=8,h=96,bingkai=True,kotak=None):      # gambar pita meander berulang, dipakai lewat pita_badan(uv=..)
    im=kanvas(h*n,h,dasar); d=ImageDraw.Draw(im); H_=im.height; t=max(int(H_*.085),2); g0=H_*.20; s_=H_*.60
    for i in range(n+1):
        x=i*H_; P_=[(0,1),(0,0),(.78,0),(.78,.74),(.30,.74),(.30,.38),(.52,.38)]; d.line([(x+a*s_*1.05+.02*H_,g0+b*s_) for a,b in P_],fill=garis_,width=t); d.line([(x+.02*H_,g0+s_),(x+H_+.02*H_,g0+s_)],fill=garis_,width=t) if False else None; d.line([(x+.78*0+.02*H_+.0,g0+s_),(x-.22*H_*.85,g0+s_)],fill=garis_,width=t)
    if bingkai: [d.rectangle([0,a*H_,im.width,(a+.055)*H_],fill=garis_) for a in(.035,.91)]
    simpan_cat(im,f,aus=.25)
def rel_spiral(K,nm,F,a0,y0,R=.022,putar_=2.1,sisi=1,w0=.0050,w1=.0016,o=.002,arah=1,n=46):      # tanduk atau pilin timbul di dinding helm
    e=np.linspace(0,1,n); r=R*(1-e)**.8+.002; th=arah*e*2*np.pi*putar_; K.pipa(nm,F((a0+r*np.cos(th)/1.)*sisi,y0+r*np.sin(th),o),np.interp(e,[0,1],[w0,w1]),ns=7)
# ---------------- gambar timbul dari peta tinggi ----------------
def peta_tinggi(im,halus=2.2):      # gambar abu-abu (kanvas 'L') menjadi fungsi tinggi h(x,y), x dan y -1..1, y ke atas, hasil 0..1
    a=N.gaussian_filter(np.asarray(im,float)/255.,halus*im.width/512.); H_,W_=a.shape; return lambda x,y:N.map_coordinates(a,[np.clip((1-np.asarray(y,float))/2*(H_-1),0,H_-1),np.clip((np.asarray(x,float)+1)/2*(W_-1),0,W_-1)],order=1)
def kanvas_abu(w=768,h=768,v=0): return Image.new('L',(w,h),v)
def lukis(im,c=(.5,.5),s=1.,rot=0.):      # pelukis di ruang -1..1 (y ke atas): poli, bulat, garis; rot dalam derajat
    d=ImageDraw.Draw(im); W_,H_=im.size; cr,sr=np.cos(W(rot)),np.sin(W(rot)); m=lambda p:((c[0]+s*(p[0]*cr-p[1]*sr)/2)*W_,(c[1]-s*(p[0]*sr+p[1]*cr)/2)*H_)
    class P: pass
    o=P(); o.poli=lambda q,v:d.polygon([m(p) for p in q],fill=v); o.bulat=lambda p,r,v,ry=None:d.polygon([m((p[0]+r*np.cos(a),p[1]+(ry or r)*np.sin(a))) for a in np.linspace(0,2*np.pi,41)],fill=v)
    def garis_(q,t,v): r=t*s*W_/4; z=[m(p) for p in q]; d.line(z,fill=v,width=max(int(2*r),1),joint='curve'); [d.ellipse([x-r,y-r,x+r,y+r],fill=v) for x,y in z]
    o.garis=garis_; return o
def gorgon(im,c=(.5,.5),s=1.,ular=14,lidah=True,rambut=True):      # wajah Gorgon dari depan, jari-jari wajah sekitar 0.62 dari s
    o=lukis(im,c,s); A_=np.linspace(0,2*np.pi,ular,endpoint=False)
    for i,a in enumerate(A_):
        q=np.linspace(0,1,16); o.garis([(np.cos(a+.45*np.sin(t*5.5+i))*(.62+.34*t),np.sin(a+.45*np.sin(t*5.5+i))*(.62+.34*t)) for t in q],.045,120); e=(np.cos(a+.45*np.sin(5.5+i))*.96,np.sin(a+.45*np.sin(5.5+i))*.96); o.bulat(e,.050,150)
    o.bulat((0,0),.68,110); o.bulat((0,-.02),.62,150,.66); o.bulat((0,-.05),.50,172,.55)
    if rambut: [o.bulat((.60*np.sin(a),.02+.56*np.cos(a)),.070,205) for a in np.linspace(-1.25,1.25,13)]; [o.bulat((.60*np.sin(a),.02+.56*np.cos(a)),.030,120) for a in np.linspace(-1.25,1.25,13)]
    for sg in(1,-1):
        o.garis([(sg*.06,.20),(sg*.20,.30),(sg*.38,.24)],.060,225); o.bulat((sg*.215,.115),.125,120,.085); o.bulat((sg*.215,.115),.085,222,.066); o.bulat((sg*.215,.115),.030,140); o.bulat((sg*.33,-.14),.13,215,.12); o.bulat((sg*.62,.02),.075,190,.12)
        o.garis([(sg*.40,-.42),(sg*.30,-.58),(sg*.12,-.68)],.050,190); o.garis([(sg*.50,-.28),(sg*.46,-.48),(sg*.34,-.66)],.040,160)
    o.poli([(-.045,.16),(.045,.16),(.13,-.08),(-.13,-.08)],235); o.bulat((0,-.07),.12,245,.065)
    o.poli([(-.40,-.24),(.40,-.24),(.33,-.40),(0,-.45),(-.33,-.40)],70); [o.poli([(-.34+.085*k,-.255),(-.27+.085*k,-.255),(-.27+.085*k,-.33),(-.34+.085*k,-.33)],215) for k in range(9)]; [o.poli([(sg*.27,-.25),(sg*.33,-.25),(sg*.30,-.41)],240) for sg in(1,-1)]
    if lidah: o.poli([(-.10,-.33),(.10,-.33),(.085,-.56),(0,-.62),(-.085,-.56)],230); o.garis([(0,-.36),(0,-.56)],.012,170)
    return im
def timbul(K,nm,F,h,tinggi,u=(-1,1),v=(-1,1),nu=90,nv=90,dasar=.0006,topeng_=None,luar=None):      # lembar di atas permukaan F(u,v,o) dengan tonjolan h(u,v)*tinggi; topeng_(u,v): bagian yang dibuang
    U,V=np.meshgrid(np.linspace(*u,nu),np.linspace(*v,nv),indexing='ij'); S=F(U,V,dasar+tinggi*h(U,V)); m=kisi(S); ref=F(U,V,dasar+.01)-F(U,V,dasar); ok=(m[1].reshape(S.shape)*ref).sum()>0; f=np.asarray(m[2]); 
    if topeng_ is not None: cu=U.ravel()[f].mean(1); cv=V.ravel()[f].mean(1); f=f[~topeng_(cu,cv)]
    K.tambah(nm,(m[0],m[1] if ok else -m[1],f if ok else f[:,::-1]))
def cakram_timbul(K,nm,R,zf,h,tinggi,nr=60,na=180,r0=.0,dasar=.0006,skala=1.,topeng_=None):      # piringan di muka perisai dengan relief h(x/R,y/R)
    F=lambda a,r,o:np.stack([r*np.sin(a),r*np.cos(a),zf(r)+o],-1); timbul(K,nm,F,lambda a,r:h(r*np.sin(a)/R*skala,r*np.cos(a)/R*skala),tinggi,(0,2*np.pi),(max(r0,.0005),R),na,nr,dasar,topeng_=None if topeng_ is None else (lambda a,r:topeng_(r*np.sin(a)/R,r*np.cos(a)/R)))
def _tempel_tulang(s,K2,pusat,sisi=(1,-1)):      # benda kecil kaku sisi kiri yang mengikuti lengan (dan kembarannya)
    for sg in sisi:
        B_=bobot_titik((np.asarray(pusat)*[sg,1,1])[None])
        for n_,m in K2.hasil().items():
            q=tuple(m[:3])+(np.zeros((len(m[0]),2)),); q=q if sg>0 else cermin([q])[0]; w_=np.repeat(B_,len(m[0]),0)
            if n_ in s.J: s.J[n_]=sambung([s.J[n_][:4],q]); s.W[n_]=np.concatenate([s.W[n_],w_])
            else: s.J[n_]=q; s.W[n_]=w_
Zirah.tempel_tulang=_tempel_tulang
def _satu_sisi(s,awalan,sisi=-1):      # sisakan hanya sisi kanan (-1) atau kiri (1) pemakai
    for D in(s.J,):
        for n in [n for n in D if n.startswith(awalan)]: m=D[n]; V=np.asarray(m[0]); F_=np.asarray(m[2]); k=V[F_][...,0].mean(1)*sisi>0; q,u=potong_(m,k); D[n]=tuple(q); isinstance(s.W.get(n),np.ndarray) and s.W.__setitem__(n,s.W[n][u])
    return s
Zirah.satu_sisi=_satu_sisi
def permukaan_helm(H,t0,t1,f0,f1): return lambda u,v,o:H(t0+(t1-t0)*(np.asarray(u)+1)/2,f0+(f1-f0)*(np.asarray(v)+1)/2,o)
# ---------------- permukaan badan dan gambar kecil ----------------
def _muka_badan(s,depan=1,lebih=0.,U=None):      # F(x,y,o): permukaan pakaian terluar dilihat lurus dari depan (1) atau belakang (-1)
    U=np.minimum(s.B,.2) if U is None else U; CZ=s.CZ
    def F(x,y,o=0.): x,y,o=np.broadcast_arrays(np.asarray(x,float),np.asarray(y,float),np.asarray(o,float)); c=np.stack([x,y,0*x+CZ],-1).reshape(-1,3); d=np.tile([[0,0,float(depan)]],(len(c),1)); r=radius(U,s.lo,s.h,c,d,.34).reshape(x.shape); return np.stack([x,y,CZ+depan*(r+lebih+o)],-1)
    return F
Zirah.muka_badan=_muka_badan
def _keliling_badan(s,y0,y1,lebih=.001,halus=(1.5,1.5),U=None):      # F(t,y,o): permukaan pakaian terluar mengelilingi badan
    T=TabungBadan(np.minimum(s.B,.2) if U is None else U,s.lo,s.h,s.CZ,y0,y1,lebih,None,None,halus=halus); F=lambda t,y,o=0.:(lambda t,y,o:(lambda r:np.stack([r*np.sin(t),y,T.CZ+r*np.cos(t)],-1))(T.r(t,y)+o))(*np.broadcast_arrays(np.asarray(t,float),np.asarray(y,float),np.asarray(o,float))); F.T=T; return F
Zirah.keliling_badan=_keliling_badan
def keping(K,nm,F,a0,y0,pts,o=.0016,teb=.0007):      # keping datar kecil menurut poligon pts (m) di permukaan F(a,y,o)
    p=np.array(pts,float); V=F(a0+p[:,0],y0+p[:,1],o); c=F(np.array([a0]),np.array([y0]),o+.0004); ref=(F(np.array([a0]),np.array([y0]),o+.01)-F(np.array([a0]),np.array([y0]),o))[0]; n_=u_(ref); V=np.vstack([V,c]); m=len(p); I_=np.array([[i,(i+1)%m,m] for i in range(m)]); t=np.cross(V[I_[0,1]]-V[I_[0,0]],V[m]-V[I_[0,0]])@n_; K.tambah(nm,(V,np.repeat(n_[None],m+1,0),I_ if t>0 else I_[:,::-1])); K.pipa(nm,V[:-1]-n_*.0002,teb,True,ns=4)
def roset(K,nm,F,a0,y0,R=.018,n=12,o=.001,nm2=None,r=None):      # bunga timbul berkelopak n
    for i in range(n): a=2*np.pi*i/n; q=np.linspace(.30,.96,5); K.pipa(nm,F(a0+R*q*np.cos(a),y0+R*q*np.sin(a),o),R*np.array([.05,.11,.15,.15,.05])*(12/n)**.8,ns=6)
    p=F(np.array([a0]),np.array([y0]),o)[0]; e=F(np.array([a0]),np.array([y0]),o+.01)[0]-p; K.bola(nm2 or nm,p,R*.22,(1,1,1),2); q=np.linspace(0,2*np.pi,33)[:-1]; K.pipa(nm2 or nm,F(a0+R*np.cos(q),y0+R*np.sin(q),o),r or R*.055,True,ns=5)
def hewan(im,c,s,rot=0.,jenis='anjing',v=200,balik=1):      # hewan berlari tampak samping, ke arah +x
    o=lukis(im,c,s,rot); B_=balik; g=lambda q,t:o.garis([(x*B_,y) for x,y in q],t,v); o.bulat((0,0),.42,v,.15); o.bulat((.30*B_,.05),.20,v,.17); o.bulat((-.30*B_,.02),.18,v,.17)
    g([(.34,.0),(.58,-.24),(.80,-.30)],.060); g([(.28,-.04),(.46,-.34),(.66,-.42)],.055); g([(-.36,.0),(-.52,-.24),(-.80,-.36)],.065); g([(-.30,-.04),(-.40,-.30),(-.62,-.44)],.060)
    if jenis=='kuda': g([(.38,.10),(.60,.42)],.13); g([(.60,.44),(.80,.28)],.085); g([(.56,.50),(.58,.60)],.035); g([(-.44,.08),(-.66,.10),(-.80,-.12)],.045)
    elif jenis=='kijang': g([(.38,.10),(.58,.38)],.080); g([(.58,.40),(.74,.32)],.060); g([(.56,.44),(.44,.66),(.46,.82)],.026); g([(.50,.56),(.60,.70)],.022); g([(-.46,.08),(-.54,.16)],.040)
    elif jenis=='kelinci': g([(.42,.08),(.54,.16)],.110); g([(.50,.22),(.24,.40)],.045); g([(-.44,.10),(-.52,.16)],.050)
    elif jenis=='singa': o.bulat((.46*B_,.14),.20,v,.21); o.bulat((.62*B_,.10),.12,v,.12); g([(-.44,.06),(-.66,.10),(-.74,.36),(-.60,.48)],.038)
    else: g([(.40,.08),(.58,.18)],.085); g([(.58,.18),(.80,.10)],.055); g([(.54,.24),(.44,.34)],.040); g([(-.44,.06),(-.66,.22),(-.78,.40)],.036)
def singa_tegak(im,c,s,balik=1,v=210):      # singa berdiri dengan dua kaki depan terangkat
    o=lukis(im,c,s); g=lambda q,t,w=v:o.garis([(x*balik,y) for x,y in q],t,w); g([(-.20,-.40),(-.05,.0),(.10,.30)],.30); g([(-.22,-.45),(-.05,-.62),(-.16,-.92),(.02,-.94)],.12); g([(-.30,-.45),(-.36,-.70),(-.44,-.92),(-.28,-.94)],.12); g([(.12,.28),(.42,.30),(.56,.44)],.10); g([(.10,.16),(.42,.08),(.58,.18)],.10); o.bulat((.14*balik,.52),.24,v,.24); o.bulat((.34*balik,.50),.13,min(v+25,255),.12); g([(-.34,-.42),(-.62,-.30),(-.62,.10),(-.46,.22)],.055)
_b=lambda x:np.asarray(x,float)
def relief_di(K,nm,F,h,a0,y0,w,tg,tinggi,n=60,ny=None,dasar=.0008,potong=.02):      # gambar timbul seukuran (w,tg) meter berpusat di (a0,y0) pada permukaan F(a,y,o); yang datar dibuang
    G=lambda u,v,o:F(a0+np.asarray(u)*w/2,y0+np.asarray(v)*tg/2,o); timbul(K,nm,G,h,tinggi,nu=n,nv=ny or max(int(n*tg/w),8),dasar=dasar,topeng_=(lambda u,v:h(u,v)<potong) if potong else None)
def _lembar_tangan(s,nm,bahan,sisi=-1,L=.040,w=.028,jarak=.062,angkat=.0010,jari=None):      # lembar tipis yang melekat di punggung tangan, diambil dari jala tangan manekin
    m=MANEKIN['tangan']; V=np.asarray(m[0]); Nn=np.asarray(m[1]); F_=np.asarray(m[2]); M_=np.array([sisi,1,1.]); ax=AF2*M_; out=np.array([sisi,0,0.]); out=u_(out-ax*(out@ax)); sd=np.cross(ax,out); c=V[F_].mean(1)-HD*M_; nf=u_(np.cross(V[F_[:,1]]-V[F_[:,0]],V[F_[:,2]]-V[F_[:,0]])); nf=nf*np.sign((nf*Nn[F_[:,0]]).sum(1,keepdims=True)); ok=(c@out>-.02)&((nf@out)>.30)&(((c@ax-jarak)/L)**2+((c@sd)/w)**2<1)&(V[F_][...,0].mean(1)*sisi>0); q,u=potong_((V+Nn*angkat,Nn,F_),ok); k=f'{nm}__{bahan}'; s.J[k]=tuple(q); s.W[k]=np.asarray(BOBOT_M['tangan'])[u]; print('  lembar tangan segitiga',int(ok.sum())); return s
Zirah.lembar_tangan=_lembar_tangan
def _dua_tombak(K,nm='tombak',bawah=-.96,L=1.14,mata=.28,r=.0100,beda=.08,besi='besi',kayu='kayu_tombak',**k):      # sepasang tombak digenggam bersama
    for dx,dz,yo in((-r*1.02,0,.0),(r*1.02,.002,-beda)): q=Kaku(); tombak_lengkap(q,bawah+yo,L+yo,mata,r,nm,besi=besi,kayu=kayu,**k); [K.tambah(n_.replace('tombak__',nm+'__',1),(np.asarray(m[0])+[dx,0,dz],)+tuple(m[1:])) for n_,m in q.hasil().items()]
    return bawah-beda

# ---------------- Zaman Perunggu ----------------
def rok(Z,nm,bahan,hem,y0=-.598,**k):      # kilt: bagian bawah sebuah tunik, dipotong tepat di pinggang dan ditutup sabuk
    B0,L0=s_B(Z); Z.baju(nm,bahan,hem=hem,lengan=0,leher=-.135,**{**dict(longgar=.004,kibar=.040,lipat=.020,ikat=-.60,cekik=.010),**k}); Z.potong_bidang((nm,),[0,y0,0],[0,1.,0]); g=Grid(Z.lo,Z.lo+(np.array(Z.B.shape)-.5)*Z.h,Z.h); T=g.Y>y0; Z.B=np.where(T,B0,Z.B).astype(F4); Z.L=np.where(T,L0,Z.L).astype(F4); Z.kunci=hashlib.sha1((Z.kunci+'rok').encode()).hexdigest(); return Z
def _tiap_kaki(s,buat):      # buat(K2) di kaki kiri, lalu dicerminkan; buat boleh memakai s.tungkai
    K2=Kaku(); buat(K2)
    for n_,m in K2.hasil().items(): s.K.tambah(n_,m); s.K.tambah(n_,cermin([m])[0])
Zirah.tiap_kaki=_tiap_kaki
def pembalut(Z,nm,bahan,y0,y1,tali=None,putaran_=6.,lebih=.0035,tebal=.0030,tepi=None,gelang=(),relief=None,w=.0035):      # kain atau kulit yang membungkus betis, dengan lilitan tali
    def f(K2):
        T,L=Z.tungkai(y0,y1,lebih); a=np.linspace(-np.pi,np.pi,49); v=np.linspace(0,1,33); r=relief or (lambda p,x:0*p); F=lambda p,q,o=0.:(lambda p,q:(lambda S:S+u_(T.luar(S))*(r(p,q*L)+o)[...,None])(T(p,q*L)))(*np.broadcast_arrays(np.asarray(p,float),np.asarray(q,float))); K2.lembar(f'{nm}__{bahan}',F,a,v,0.,tebal,T.luar)
        for q in(0.,1.): K2.pipa(f'{nm}__{tepi or bahan}',F(a[:-1],0*a[:-1]+q,tebal*.5),.0022,True,ns=6)
        if tali: e=np.linspace(0,1,int(40*putaran_)); th=e*2*np.pi*putaran_; p=F((th+np.pi)%(2*np.pi)-np.pi,.03+.94*e,tebal+.0006); d=np.gradient(p,axis=0); lu=u_(T.luar(p)); K2.isi(f'{nm}__{tali}',[Sj.pita(p,u_(np.cross(u_(d),lu)),.0016,w)])
        for q,b_,w_ in gelang: p=F(a,0*a+q,tebal+.0008); K2.isi(f'{nm}__{b_}',[Sj.pita(p,np.repeat([[0,1.,0]],len(a),0),.0020,w_)])
        Z.Fk=F
    Z.tiap_kaki(f); return Z
def helm_babi(Z,baris=4,n=25,AX=.1040,AF=.1230,AB=.1250,Yb=.040,Yt=.232,alas='kulit_topi',gading='gading_babi',pita=('kulit_topi',),pipi=True,tepi_pipi=None,miring_=.34,lubang=True,profil=((0,1),(.14,.985),(.34,.90),(.55,.735),(.74,.525),(.89,.30),(.97,.12),(1,.03))):
    """topi kulit atau kempa berlapis keping gading babi hutan; arah lengkung keping berganti di tiap baris"""
    H=Helm(Z,AX=AX,AF=AF,AB=AB,Yb=Yb,Yt=Yt,pang=2.1,profil=list(profil)); H.kubah(alas,gulung=.0026); q=H.tahap('gading',30,[0,.10,.02]); fs=np.array([.012,.245,.465,.670,.850]) if baris==4 else np.linspace(.012,.86,baris+1); us=np.linspace(-1,1,5); vs=np.linspace(0,1,7)
    for k in range(baris):
        f0,f1=fs[k]+.008,fs[k+1]-.010; fm=(f0+f1)/2; rk=float(H.r_(fm)); m=max(int(round(n*rk**.92)),6); dt=2*np.pi/m; sg=1 if k%2 else -1
        for i in range(m):
            t0=i*dt+(k%2)*dt/2; F=lambda u,v,t0=t0:(lambda u,v:H(t0+dt*(.47*u*(1-.10*(2*v-1)**2)+sg*miring_*(1-(2*v-1)**2)-sg*miring_*.5),f0+(f1-f0)*v,.0016+.0034*(1-u**2)*(.6+.4*np.sin(np.pi*v))))(*np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float))); K=Z.K; K.lembar(f'{q}__{gading}',F,us,vs,0.,.0010,H.luar)
            if lubang and k<3: p=F(np.zeros(2),np.array([.07,.93])); paku(K,f'{q}__{alas}',p+u_(H.luar(p))*.0012,H.luar(p),.0013,.0005)
        if k and pita:
            for j,b_ in enumerate(pita): w=.016/len(pita); ff=fs[k]+(j-(len(pita)-1)/2)*w; a=np.linspace(0,2*np.pi,73)[:-1]; Z.K.pipa(f'{q}__{b_}',H(a,0*a+ff,.0020),.0024 if len(pita)==1 else .0020,True,ns=5)
    a=np.linspace(0,2*np.pi,73)[:-1]; Z.K.pipa(f'{q}__{(pita or (alas,))[0]}',H(a,0*a+fs[-1]+.004,.0016),.0026,True,ns=5)
    if pipi:
        def dek(Kc,G,qq):
            for j in range(7):
                b0=.90-.262*j; b=lambda v:b0-.235*v; Kc.lembar(f'{qq}__{gading}',lambda u,v:(lambda u,v:G(.86*u,b(v)-.05*(1-u**2)))(*np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float))),np.linspace(-1,1,9),np.linspace(0,1,4),.0018,.0026,lambda Q:Q*[1,0,0]+[0,0,.3])
        H.pipi(alas,engsel=alas,panjang=.140,tepi=tepi_pipi or alas,dekor=dek,profil=((0,.026),(.12,.032),(.40,.034),(.70,.031),(.90,.024),(1,.014)),tengah=((0,.000),(.5,.006),(1,.020)))
    return H
Helm.pusat=lambda s,o=0.: (s(0.,1.,o)+s(np.pi,1.,o))/2      # titik tengah puncak helm, juga bila lengkungnya berakhir datar
def ekor_puncak(H,bahan,L=.36,n=150,r=.0021,angkat=.055,maju=0.,nm='jambul',pangkal=.0,warna2=None,seed=5,sebar=.018,jatuh=1.):      # jambul rambut panjang dari puncak helm, melengkung ke belakang lalu jatuh
    q=H.tahap(nm,8,[0,.22,0]); p0=H.pusat()+[0,pangkal,0]; g=np.random.default_rng(seed); e=np.linspace(0,1,13)
    for i in range(n):
        a=g.uniform(0,2*np.pi); rr=g.uniform(0,1)**.5; l=L*g.uniform(.84,1.04); x=np.cos(a)*rr; z=np.sin(a)*rr; th=np.radians(78+10*z)-e*np.radians(150+22*z)*jatuh; d=np.stack([x*.25+0*e,np.sin(th),-np.cos(th)-.12],1); d=u_(d); c=p0+np.array([x*.006,0,z*.006])+(np.cumsum(d,0)-d[0])*l/12; c[:,0]+=x*sebar*e; k=c[:,2]-H.CZ; batas=H(np.pi,np.clip(1-(p0[1]-c[:,1])/H.LP,0,1),0.)[:,2]-.006-.020*(1-rr)*e; c[:,2]=np.where((c[:,1]<p0[1]-.01),np.minimum(c[:,2],batas),c[:,2]); H.K.pipa(f'{q}__{warna2 if warna2 and i%3==0 else bahan}',c,r*np.interp(e,[0,.2,.8,1],[.8,1.1,1.,.4]),ns=4)
    return H
def pedang_perunggu(KP,LB,lebar,nm='pedang',sarung='kulit_sarung',logam='perunggu',gagang='gading',GP=.046,bahu=.034,pangkal='bola',gelang=(.05,),ujung=.030,tanduk=0.,bilah='perunggu_terang',r=.0145,hiasan=None):      # pedang Zaman Perunggu dalam sarung, bahu membulat atau bertanduk
    g=sarung_pedang(KP,LB,lebar,kulit=sarung,logam=logam,gelang=gelang,nm=nm,gelang_h=.008,ujung=ujung); gagang_pedang(KP,f'{nm}__{gagang}',GP=GP,lilit=0); palang_pedang(KP,f'{nm}__{bilah}',.009,L=bahu,h=.0085,t=.0080,turun=-.016 if tanduk else .010); paku(KP,f'{nm}__emas',np.array([[x*bahu,.010+(.010*x*x if not tanduk else -.016*x*x),z*.0100] for x in(-.55,0,.55) for z in(1,-1)]),[[0,0,z*1.] for x in range(3) for z in(1,-1)],.0038,.0022); bonggol(KP,f'{nm}__{gagang}',-GP,pangkal,r=r); return g
def tali_perisai(S_,SP,W_,H_,nm='perisai',bahan='tali_kulit',x=.55,y=.62,TK=.012,jatuh=.16,w=.0090):      # tali bahu yang menjuntai di balik perisai
    e=np.linspace(-1,1,41); X=e*x; Y=y-jatuh/(H_/2)*(1-e**2); p=SP(X,Y); p=p-[0,0,TK]-np.stack([0*e,0*e,.010*(1-e**2)],1); S_.isi(f'{nm}__{bahan}',[Sj.pita(p,np.repeat([[0,1.,0]],41,0),.0026,w)]); paku(S_,f'{nm}__{bahan}',p[[1,-2]],[[0,0,-1.]]*2,.010,.004)

def roset_tali(K,nm,bahan,bahan2=None,r=.013,jarak=.040,mulai=.06,sampai=.97):      # deret bunga timbul di tali bahu, dipakai sebagai telamon(hias=...)
    def f(Gt,z):
        g,lu,o=Gt; e=np.linspace(mulai,sampai,200); P_=g(np.stack([e,0*e],1)); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P_,axis=0),axis=1))]
        for x in np.arange(jarak/2,L[-1],jarak):
            i=int(np.searchsorted(L,x)); p=P_[i]; n_=u_(lu(p[None])[0]); t=u_(P_[min(i+1,199)]-P_[i-1]); n_=u_(n_-t*(n_@t)); q=np.cross(n_,t); p=p+n_*o
            for k in range(8): a=k*np.pi/4; d=t*np.cos(a)+q*np.sin(a); K.pipa(f'{nm}__{bahan}',p+np.outer(r*np.array([.25,.6,.95]),d)+n_*.0003,r*np.array([.12,.24,.14]),ns=5)
            K.bola(f'{nm}__{bahan2 or bahan}',p+n_*.0004,r*.26,(1,1,1),1)
    return f
def simpan_gigi(f,atas='#26211f',bawah='#e4dbc6',n=8,garis_=None,tajam=.86):      # pita bergigi segitiga
    im=kanvas(96*n,128,bawah); [poli(im,[(i/n,0),((i+1)/n,0),((i+.5)/n,tajam)],atas) for i in range(n)]; poli(im,[(0,0),(1,0),(1,.06),(0,.06)],atas); garis_ and garis(im,[(0,.97),(1,.97)],garis_,4); simpan_cat(im,f,aus=.15)

def _motif_ubin(m,skala):
    V=np.asarray(m[0]); F_=np.asarray(m[2]); n_=np.cross(V[F_[:,1]]-V[F_[:,0]],V[F_[:,2]]-V[F_[:,0]]); ax=np.argmax(np.abs(n_)*[1.,.45,1.],1); idx=[];F2=[];uv=[];o=0
    for k,(a,b) in enumerate(((2,1),(0,2),(0,1))):
        f=F_[ax==k]
        if not len(f): continue
        u,iv=np.unique(f,return_inverse=True); idx.append(u); F2.append(iv.reshape(-1,3)+o); o+=len(u); uv.append(np.stack([V[u,a],-V[u,b]],1)/skala)
    idx=np.concatenate(idx); return (V[idx],np.asarray(m[1])[idx],np.vstack(F2),np.vstack(uv),np.asarray(m[4])[idx] if len(m)>4 else None),idx
def _motif_kain(s,nm_bahan,skala=.27):      # gambar ubin pada kain lentur: tiap segitiga memakai proyeksi dari sumbu terdekat
    if nm_bahan not in s.J and nm_bahan in s.K.Z: m=s.K.hasil()[nm_bahan]; s.K.Z[nm_bahan]=[_motif_ubin(m,skala)[0]]; return s
    for D in(s.J,):
        m=D[nm_bahan]; V=np.asarray(m[0]); F_=np.asarray(m[2]); n_=np.cross(V[F_[:,1]]-V[F_[:,0]],V[F_[:,2]]-V[F_[:,0]]); ax=np.argmax(np.abs(n_)*[1.,.45,1.],1); idx=[];F2=[];uv=[];o=0
        for k,(a,b) in enumerate(((2,1),(0,2),(0,1))):
            f=F_[ax==k]
            if not len(f): continue
            u,iv=np.unique(f,return_inverse=True); idx.append(u); F2.append(iv.reshape(-1,3)+o); o+=len(u); uv.append(np.stack([V[u,a],-V[u,b]],1)/skala)
        idx=np.concatenate(idx); D[nm_bahan]=(V[idx],np.asarray(m[1])[idx],np.vstack(F2),np.vstack(uv)); w=s.W.get(nm_bahan)
        if isinstance(w,np.ndarray): s.W[nm_bahan]=w[idx]
    s.kunci=hashlib.sha1((s.kunci+'motif'+nm_bahan).encode()).hexdigest(); return s
Zirah.motif_kain=_motif_kain
# ---------------- zirah pelat abad ke-15 dan ke-16, pakaian abad ke-19 ----------------
def _kaki_pelat(Z,bahan='baja',paha='paha',betis='betis',y0=-.800,logam='besi_tempa',tali='tali_kulit',sayap=.050,y_kaki=-1.545,lame=1,sayap_bentuk='ginjal'):
    """pelindung paha, tempurung lutut bersayap, dan pelindung betis dua pelat yang menutup penuh"""
    def f(K2):
        T,L=Z.tungkai(y0,-1.050,.0085); u=np.linspace(-1,1,31); v=np.linspace(0,1,17); F=lambda p,q,o=0.:(lambda p,q:(lambda S:S+u_(T.luar(S))*(.0030*np.exp(-(p/.07)**2)+o)[...,None])(T(W(98)*p,L*q+.018*p**2*(1-q)*0)))(*np.broadcast_arrays(np.asarray(p,float),np.asarray(q,float)))
        K2.lembar(f'{paha}__{bahan}',F,u,v,0.,.0015,T.luar); K2.pipa(f'{paha}__{bahan}',np.concatenate([F(u,0*u),F(0*v+1,v),F(u[::-1],0*u+1),F(0*v-1,1-v)]),.0024,True,ns=7); K2.lembar(f'{paha}__{bahan}',lambda p,q:F(p,.0+.13*np.asarray(q),.0020),u,np.linspace(0,1,4),0.,.0014,T.luar); K2.pipa(f'{paha}__{bahan}',F(u,0*u+.13,.0030),.0016,ns=5)
        for x in(.28,.78): a=np.linspace(W(96),W(264),21); p=T(a,0*a+L*x); K2.isi(f'{paha}__{tali}',[Sj.pita(p-u_(T.luar(p))*.0060,np.repeat([[0,1.,0]],21,0),.0024,.0090)]); paku(K2,f'{paha}__{logam}',F(np.array([.93,-.93]),np.array([x,x]),.0016),T.luar(F(np.array([.93,-.93]),np.array([x,x]))),.0040,.0022)
        T2,L2=Z.tungkai(-1.020,-1.190,.0110); dm=lambda p,x:.017*np.exp(-((x-.085)/.040)**2)*np.clip(1-np.abs(p)**2.4,0,1)+.0030*np.exp(-(p/.06)**2)*np.exp(-((x-.085)/.05)**2); G=lambda p,q,o=0.:(lambda p,q:(lambda S:S+u_(T2.luar(S))*(dm(p,q*L2)+o)[...,None])(T2(W(96)*p,L2*q)))(*np.broadcast_arrays(np.asarray(p,float),np.asarray(q,float))); v2=np.linspace(0,1,23)
        K2.lembar(f'{paha}__{bahan}',G,u,v2,0.,.0015,T2.luar); K2.pipa(f'{paha}__{bahan}',np.concatenate([G(u,0*u),G(0*v2+1,v2),G(u[::-1],0*u+1),G(0*v2-1,1-v2)]),.0020,True,ns=6)
        for q in(.19,.81): K2.pipa(f'{paha}__{bahan}',G(u,0*u+q,.0008),.0017,ns=5); paku(K2,f'{paha}__{logam}',G(np.array([.80,-.80]),np.array([q,q]),.0016),T2.luar(G(np.array([.80,-.80]),np.array([q,q]))),.0036,.0020)
        c=T2(np.array([W(-88)]),np.array([.085]))[0]; n_=u_(T2.luar(c[None])[0]*[1,0,1]); d=np.array([0,-1.,0]); t_=np.cross(d,n_); t_=t_*np.sign(t_[2])
        def Sy(r,a,o=0.):
            r,a=np.broadcast_arrays(np.asarray(r,float),np.asarray(a,float)); k=1-.26*np.exp(-((np.cos(a)+1)/.16)**2)*(sayap_bentuk=='ginjal'); R_=sayap*k*(1+.12*np.cos(a)); return c+(r*R_*np.cos(a))[...,None]*t_+(r*R_*1.12*np.sin(a))[...,None]*d+(.0035+.0100*r**2+.0030*np.exp(-((r-.55)/.10)**2)+o)[...,None]*n_
        ra=np.linspace(.02,1,11); an=np.linspace(0,2*np.pi,37); K2.lembar(f'{paha}__{bahan}',lambda r,a:Sy(r,a),ra,an,0.,.0014,lambda Q:0*Q+n_); K2.pipa(f'{paha}__{bahan}',Sy(0*an[:-1]+1,an[:-1]),.0018,True,ns=6)
        T3,L3=Z.tungkai(-1.185,y_kaki,.0080); a=np.linspace(-np.pi,np.pi,57); v3=np.linspace(0,1,27); B_=lambda p,q,o=0.:(lambda p,q:(lambda S:S+u_(T3.luar(S))*(.0030*np.exp(-(p/.10)**2)+.0050*np.clip((q-.90)/.10,0,1)**2+o)[...,None])(T3(p,L3*(q*(1-.05*np.cos(p)*q)))))(*np.broadcast_arrays(np.asarray(p,float),np.asarray(q,float)))
        K2.lembar(f'{betis}__{bahan}',B_,a,v3,0.,.0015,T3.luar); [K2.pipa(f'{betis}__{bahan}',B_(a[:-1],0*a[:-1]+q),.0022,True,ns=6) for q in(0.,1.)]
        for t in(W(92),W(-92)): K2.pipa(f'{betis}__{bahan}',B_(0*v3+t,v3,.0012),.0015,ns=5)
        for q in(.18,.80): e=np.linspace(W(-112),W(-62),9); p=B_(e,0*e+q,.0024); K2.isi(f'{betis}__{tali}',[Sj.pita(p,np.repeat([[0,1.,0]],9,0),.0020,.0070)]); gs=B_(np.array([W(-80)]),np.array([q]),.0044)[0]; K2.pipa(f'{betis}__{logam}',gs+np.array([[0,y,z] for y,z in((-.009,-.006),(.009,-.006),(.009,.006),(-.009,.006))]),.0014,True,ns=5); paku(K2,f'{betis}__{logam}',B_(e[[0,-1]],0*e[[0,-1]]+q,.0036),T3.luar(B_(e[[0,-1]],0*e[[0,-1]]+q)),.0040,.0020)
        for t in(W(84),): [K2.pipa(f'{betis}__{logam}',B_(np.array([t,t]),np.array([q-.025,q+.025]),.0030),.0026,ns=7) for q in(.20,.78)]
    Z.tiap_kaki(f); Z.tambah_medan((f'{paha}__',f'{betis}__')); return Z
Zirah.kaki_pelat=_kaki_pelat
def _belah_depan(s,nm,c):      # membuka bagian depan pakaian selebar 2c; z depan saja
    for n in [n for n in s.J if n.split('__')[0]==nm]:
        m=tuple(s.J[n]); w=s.W.get(n); ada=isinstance(w,np.ndarray); M_=m+((w,) if ada else ()); z0=s.CZ
        A=potong_bidang(M_,np.array([0,0,z0]),np.array([0,0,1.])); B_=potong_bidang(M_,np.array([0,0,z0]),np.array([0,0,-1.])); P1=potong_bidang(B_,np.array([c,0,0.]),np.array([-1.,0,0])); P2=potong_bidang(B_,np.array([-c,0,0.]),np.array([1.,0,0])); out=[]; o=0; F_=[]
        for q in(A,P1,P2): F_.append(np.asarray(q[2])+o); o+=len(q[0])
        q=[None if x is None else np.concatenate([np.asarray(y[i]) for y in(A,P1,P2)]) for i,x in enumerate(A) if i!=2]; r=(q[0],q[1],np.vstack(F_))+tuple(q[2:]); s.J[n]=r[:-1] if ada else r
        if ada: s.W[n]=r[-1]
    s.kunci=hashlib.sha1((s.kunci+f'belah{c}').encode()).hexdigest(); return s
Zirah.belah_depan=_belah_depan
def rok_lipit(Z,nm,bahan,y0=-.590,y1=-1.160,n=40,kembang=.14,dalam_=.016,garis_=None,hem=None,teb=.0016):      # foustanella: kerucut kain berlipit
    T=TabungBadan(np.minimum(Z.B,.2),Z.lo,Z.h,Z.CZ,-.84,y0+.02,.004,None,None,halus=(3.,3.)); nt=n*8; a=np.linspace(-np.pi,np.pi,nt+1); v=np.linspace(0,1,15); yy=y0+(y1-y0)*v; R=np.array([T.r(a,0*a+max(y,-.80)) for y in yy]).T; R=np.maximum.accumulate(R,1); R=N.gaussian_filter(R,(6,1),mode=('wrap','nearest')); R=R+.004+kembang*v**1.15*.75; ph=(a[:,None]*n/(2*np.pi))%1; tri=np.abs(2*((ph+.25*v[None]*0)%1)-1); R=R+dalam_*np.clip(.25+v[None]*1.1,0,1)*(tri-.35)
    from scipy.interpolate import RegularGridInterpolator as RG; g=RG((a,v),R,bounds_error=False,fill_value=None); F=lambda t,q,o=0.:(lambda t,q:(lambda r:np.stack([r*np.sin(t),y0+(y1-y0)*q,T.CZ+r*np.cos(t)],-1))(g(np.stack([t,q],-1))+o))(*np.broadcast_arrays(np.asarray(t,float),np.asarray(q,float))); lu=lambda Q:(Q-[0,0,T.CZ])*[1,0,1]; Z.K.lembar(f'{nm}__{bahan}',F,a,v,0.,teb,lu)
    if garis_:
        for k in range(n): t=-np.pi+2*np.pi*(k+.0)/n+.0; p=F(0*v+t,v,teb+.0004); Z.K.isi(f'{nm}__{garis_}',[Sj.pita(p[1:],np.repeat([[np.cos(t),0,-np.sin(t)]],len(v)-1,0),.0008,.0026)])
    if hem: p=F(a[:-1],0*a[:-1]+.985,teb+.0006); Z.K.pipa(f'{nm}__{hem}',p,.0016,True,ns=4)
    return F
def pistol(K,nm,kayu='kayu_pistol',emas='emas_ukir',besi='besi',L=.45):      # pistol batu api: laras ke arah +y, gagang melengkung ke +x di pangkal
    e=np.linspace(0,1,26); yb=np.interp(e,[0,.16,.34,.5,1],[-.085,-.050,.0,.06,L-.14]); xb=np.interp(e,[0,.16,.34,.5,1],[.060,.030,.006,0,0]); xb=N.gaussian_filter1d(xb,1.6,mode='nearest'); r=np.interp(e,[0,.12,.30,.45,.8,1],[.0170,.0135,.0165,.0160,.0125,.0105]); K.pipa(f'{nm}__{emas}',np.stack([xb,yb,0*e],1),r,ns=12); K.bola(f'{nm}__{emas}',[.066,-.092,0],.0235,(1,.9,1),2)
    for k in range(8): a=k*np.pi/4; q=np.linspace(.3,2.6,7); ax=u_(np.array([.8,-.6,0])); b1=np.array([0,0,1.]); b2=np.cross(ax,b1); K.pipa(f'{nm}__{emas}',np.array([.066,-.092,0])+.0236*(np.cos(q)[:,None]*ax+np.sin(q)[:,None]*(np.cos(a)*b1+np.sin(a)*b2)),.0016,ns=4)
    K.pipa(f'{nm}__{besi}',np.array([[-.0125,-.005,0],[-.0125,L-.10,0]]),np.array([.0100,.0078]),ns=12); K.pipa(f'{nm}__{emas}',np.array([[-.0125,L-.104,0],[-.0125,L-.098,0]]),.0098,ns=12); [K.pipa(f'{nm}__{emas}',np.array([[-.004,y-.006,0],[-.004,y+.006,0]]),.0180,ns=14) for y in(.10,.20)]
    K.lembar(f'{nm}__{besi}',lambda u,v:(lambda u,v:np.stack([.002+.0095*u*(1-.3*v**2),.015+.052*v,0*u+.0158],-1))(*np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float))),np.linspace(-1,1,5),np.linspace(-1,1,9),0.,.0022,lambda Q:0*Q+[0,0,1.]); K.pipa(f'{nm}__{besi}',np.array([[-.004,-.012,.020],[-.018,-.020,.021],[-.030,-.008,.021],[-.026,.008,.020]]),np.array([.0038,.0046,.0044,.0052]),ns=7); K.bola(f'{nm}__{besi}',[-.028,.010,.020],.0062,(1,1.2,.8),1); K.lembar(f'{nm}__{besi}',lambda u,v:(lambda u,v:np.stack([-.016-.012*v,.032+.004*v+0*u,.0185+.006*u],-1))(*np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float))),np.linspace(-1,1,3),np.linspace(0,1,4),0.,.0026,lambda Q:0*Q+[0,1.,0]); K.bola(f'{nm}__{besi}',[-.006,.030,.019],.0070,(.7,1.3,.8),1)
    q=np.linspace(0,np.pi,13); K.pipa(f'{nm}__{emas}',np.stack([.013+.020*np.sin(q),.012-.032*np.cos(q),0*q],1),.0022,ns=6); K.pipa(f'{nm}__{besi}',np.array([[.012,.010,0],[.022,.006,0],[.028,.000,0]]),.0018,ns=5)
