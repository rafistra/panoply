# Alat tambahan untuk kelompok iron (capestrano, galia, hjortspring, pikt): perisai papan berbos kumparan, bos runcing, jubah satu bahu, torque tabung, penutup kepala kulit, cakram bertali.
# Dipakai dari workshop/models/<id>/build.py dengan exec, sesudah baris pertama berkas ini menjalankan kit Yunani. Semua ukuran dalam meter.
exec(compile(open('/home/claude/zirah/bengkel/greek/kit.py').read(),'greek/kit.py','exec'))
import os; AS=lambda Z:(os.makedirs(p:=os.path.join(os.getcwd(),'assets/site/armours',Z.id)+'/',exist_ok=True),p)[1]
from scipy.interpolate import RegularGridInterpolator as RG
_LZ=lambda Q:0*Q+[0,0,1.]
def hadap_luar(m,ref):      # balik segitiga jala bila arah luarnya salah
    ok=(np.asarray(m[1]).reshape(ref.shape)*ref).sum()>0; return (m[0],m[1] if ok else -m[1],m[2] if ok else m[2][:,::-1])+tuple(m[3:])
def ke_paket(s,K2,nm=None,badan=None,halus=0.):
    """pindahkan isi Kaku kecil ke paket dengan bobot kulit terdekat; badan(Q) 0..1 = bagian yang hanya ikut badan; halus = jari-jari (m) perataan bobot supaya kain lebar tidak terlipat menembus dirinya"""
    rata=None
    if halus:
        P=np.concatenate([np.asarray(m[0]) for m in K2.hasil().values()]); P=P[np.unique(np.round(P/.006),axis=0,return_index=True)[1]]; w=bobot_titik(P)
        if badan is not None: q=np.clip(badan(P),0,1)[:,None]; w=w*(1-q)+np.eye(w.shape[1])[:1]*q
        t_=cKDTree(P); rata=lambda Q,w: (lambda d,i:(lambda h:np.einsum('nk,nkb->nb',h/h.sum(1,keepdims=True),w[i]))(np.exp(-(d/halus)**2)+1e-9))(*t_.query(Q,k=90))
        for _ in range(3): w=rata(P,w)
        w_halus=w
    for b,m in K2.hasil().items():
        k=b if '__' in b else f'{nm}__{b}'; w=bobot_titik(m[0])
        if badan is not None: q=np.clip(badan(np.asarray(m[0])),0,1)[:,None]; w=w*(1-q)+np.eye(w.shape[1])[:1]*q
        if rata: w=rata(np.asarray(m[0]),w_halus)
        m=tuple(m[:3])+((m[3] if len(m)>3 and m[3] is not None else np.zeros((len(m[0]),2))),)
        if k in s.J: s.J[k]=sambung([s.J[k][:4],m]); s.W[k]=np.concatenate([s.W[k],w])
        else: s.J[k]=m; s.W[k]=w
# ---------------- perisai ----------------
def papan_bulat(W_,H_,sudut=.07,busur=.0,cekung=.0):
    """permukaan papan persegi panjang bersudut bulat; busur = ujung atas dan bawah yang sedikit melengkung keluar; cekung = lengkung ke samping"""
    def S(u,v):
        u,v=np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float)); a=np.sign(v)*np.abs(v)**.80; h=H_/2-busur; y=a*h; d=np.clip((np.abs(y)-(h-sudut))/sudut,0,1); w=W_/2-sudut*(1-np.sqrt(np.clip(1-d**2,0,1))); x=u*w; y=y+np.sign(v)*busur*(1-(x/(W_/2))**2)*np.abs(a); return np.stack([x,y,-cekung*(x/(W_/2))**2],-1)
    return S
def bos_kumparan(K,nm,S,L=.30,w=.036,h=.042,rusuk=.62):
    """bos kayu berbentuk kumparan berujung runcing atas dan bawah, berusuk tajam di tengah"""
    zf=lambda x,y:float(_zperisai(S,x,y)); v=np.linspace(-1,1,49); a=np.linspace(-1,1,17); A_,V=np.meshgrid(a,v,indexing='ij'); k=np.clip(1-np.abs(V)**1.25,0,1); ww=w*k**.95+.0012; x=A_*ww; z=h*k**1.15*((1-np.abs(A_))*rusuk+(1-rusuk)*np.sqrt(np.clip(1-A_**2,0,1))); Q=np.stack([x,V*L/2,z+zf(0,0)-.0006+.0016*(1-np.abs(A_)**6)],-1); m=kisi(Q); K.tambah(nm,hadap_luar(m,0*Q+[0,0,1.])[:3])
def bos_runcing(K,nm,z0=.0,R=.075,h=.085,bibir=.018,ujung=.006,n=8,paku_='besi',lekuk=.55):
    """bos besi: bibir datar berpaku, dinding pendek, lalu kerucut cekung yang meruncing ke depan"""
    r=R-bibir; e=np.linspace(0,1,16); rr=r*(1-e)**(1+lekuk)*.96+ujung*e; zz=.012+(h-.012)*e; pr=np.r_[[[R,0],[R,.0022],[r+.002,.0026],[r,.012]],np.stack([rr,zz],1)[1:],[[ujung*.6,h+.003],[.0003,h+.0042]]]; a=np.linspace(0,2*np.pi,49); S=np.stack([pr[:,None,0]*np.cos(a),pr[:,None,0]*np.sin(a),np.broadcast_to(z0+pr[:,None,1],(len(pr),49))],-1); ref=np.stack([np.broadcast_to(np.cos(a),S.shape[:2]),np.broadcast_to(np.sin(a),S.shape[:2]),0*S[...,0]+.7],-1); K.tambah(nm,hadap_luar(kisi(S),ref)[:3])
    t=(np.arange(n)+.5)*2*np.pi/n; paku(K,f"{nm.split('__')[0]}__{paku_}",np.stack([(R-bibir*.5)*np.cos(t),(R-bibir*.5)*np.sin(t),0*t+z0+.0022],1),[[0,0,1.]],.0048,.0030)
def tanpa_tumit(K,batas=-.3):      # buang selongsong logam di pangkal tombak, bila bendanya tidak pernah ditemukan
    Q=Kaku()
    for n,m in K.hasil().items():
        if '__besi' in n: m=potong_(tuple(m[:3]),np.asarray(m[0])[np.asarray(m[2])][:,:,1].mean(1)>batas)[0][:3]
        Q.tambah(n,m)
    return Q
def dua_berbeda(K,isi,r,polos_=False):
    """dua tombak berlainan digenggam berdampingan: isi = [(fungsi(Kaku), geser y), ...]"""
    for (f,yo),dx in zip(isi,(-r,r)):
        q=Kaku(); f(q); q=tanpa_tumit(q) if polos_ else q; [K.tambah(n,(np.asarray(m[0])+[dx,yo,0],)+tuple(m[1:])) for n,m in q.hasil().items()]
def mata_tulang(K,nm,y0,L=.14,r=.0095,ujung=.0012):      # mata tombak tulang: kerucut licin sedikit melengkung, dipasang dengan pasak
    e=np.linspace(0,1,18); p=np.stack([.006*e**2,y0+L*e,0*e],1); K.pipa(nm,p,r*(1-e)**.75*.98+ujung,ns=12)
# ---------------- jubah satu bahu ----------------
def jubah_bahu(s,nm,bahan,hem,t0=-62.,t1=292.,y0=-.142,tebal=.0032,ruang=.008,lipat=.010,nl=9,kembang=.05,na=109,nb_=61,tepi=None,tepi_w=.014,rumbai=None,batas=.30,buka=0.,lipat_depan=.0080,naik=None,halangan=(),badan_y=(-.31,-.40),simetris=False,punggung=(.305,.180),mundur=36.,dasar=.0060,siku=(0.,0.)):
    """jubah persegi yang dikancing di satu bahu: menutup dari sudut t0 lewat depan (0), kiri (90), belakang (180) sampai t1 (derajat). hem(t derajat) = y tepi bawah. Lipatan depan jatuh melengkung seperti huruf U dari bahu ke bahu"""
    U=np.minimum(s.B,s.L); CZ=s.CZ; a=np.linspace(0,1,na); b=np.linspace(0,1,nb_); td=t0+(t1-t0)*a; t=W(td); yh=N.gaussian_filter1d(hem(td),1.6,mode='nearest'); yn=np.full(na,y0)+(naik(td) if naik else 0); Y=yn[None]+(yh-yn)[None]*b[:,None]**1.15; T_=t[None]+W(buka)*ss((y0-.004-Y)/.110)*np.exp(-(a/.10)**2)[None]-(0 if simetris else W(mundur)*ss((-.25-Y)/.16)*np.exp(-((1-a)/.13)**2)[None]); d=np.stack([np.sin(T_),0*T_,np.cos(T_)],-1); c=np.stack([0*Y,Y,0*Y+CZ],-1)
    sud=lambda q:180-np.abs(np.asarray(q)-180) if simetris else np.asarray(q)      # sudut dari depan; simetris: kedua sisi menutup bahu dan lengan
    Tq=sud(np.degrees(T_)); blk=ss((Tq-105)/35)      # 1 = kain yang jatuh di punggung; di depan dan samping kain berada di luar lengan
    r1=radius(U,s.lo,s.h,c,d,.40); r2=radius(s.B,s.lo,s.h,c,d,.40); k=ss((-.30-Y)/.06)*blk; r=np.minimum(r1*(1-k)+r2*k,batas)
    # di punggung kain jatuh lebar dari bahu dan lewat di belakang siku
    kb=ss((Tq-98)/24)*ss((-.25-Y)/.16); el=((np.abs(np.sin(T_))/punggung[0])**2.6+(np.abs(np.cos(T_))/punggung[1])**2.6)**(-1/2.6); r=np.maximum(r,el*kb+r*(1-kb))
    if halangan:
        P=np.concatenate([np.asarray(v[0]).reshape(-1,3) for n,v in s.K.hasil().items() if n.startswith(tuple(halangan))]); ap=np.arctan2(P[:,0],P[:,2]-CZ); rp_=np.hypot(P[:,0],P[:,2]-CZ); q=np.round(np.stack([ap/W(1.5),P[:,1]/.012]),0); _,iv=np.unique(q,axis=1,return_inverse=True); iv=iv.ravel(); R_=np.zeros(iv.max()+1); np.maximum.at(R_,iv,rp_); I=np.zeros(len(R_),int); I[iv]=np.arange(len(iv)); ap,yp_=ap[I],P[I,1]
        da=np.abs((T_[...,None]-ap+np.pi)%(2*np.pi)-np.pi)*.25; dy=np.abs(Y[...,None]-yp_); D=np.hypot(da,dy); r=np.maximum(r,(R_+.006-np.maximum(D-.022,0)*.75).max(-1))
    if max(siku)>0: by=ss((-.28-Y)/.15)*(1-.55*ss((-.66-Y)/.35)); r=r+by*(siku[0]*np.exp(-((Tq-122)/26)**2)+siku[1]*np.exp(-((Tq-238)/26)**2))      # kain terdorong siku yang ditekuk ke belakang
    for i in range(1,nb_): r[i]=np.maximum(r[i],r[i-1]-.030*(np.abs(Y[i]-Y[i-1])/.02))
    rg=r; r=np.maximum(N.gaussian_filter(N.maximum_filter(rg,(5,9),mode='nearest'),(3.2,3.6),mode='nearest'),rg-.0010); q=np.clip(b/.06,0,1)[:,None]; r=r*q+np.maximum(N.gaussian_filter(rg,(1.2,2.4),mode='nearest'),rg-.001)*(1-q);
    for i in np.flatnonzero(a<.16):
        q_=float(np.clip(.011*(nb_-1)/max(float((yn-yh)[i]),.02),1.5,16)); e=np.exp(-(a[i]/.075)**2); r[:,i]=r[:,i]*(1-e)+N.gaussian_filter1d(N.maximum_filter1d(r[:,i],int(q_*2)|1,mode='nearest'),q_,mode='nearest')*e      # tepi di dekat bros dibuat lurus dan licin
    u=np.clip((Tq-t0)/(112-t0),0,1); rent=np.clip((yn-yh)/.24,0,1)[None]; gb=b[:,None]      # lipatan depan: bertemu di bros, lalu terbuka seperti kipas ke bahu seberang
    fd=lipat_depan*(1-blk)*rent*(np.sin(2*np.pi*(3.1*gb+.16*np.sin(u*4.2)))+.45*np.sin(2*np.pi*(5.3*gb-.22*np.sin(u*3.1)+.3)))*np.clip(gb/.10,0,1)*np.interp(u,[0,.10,.35,.75,1],[.05,.40,1,.75,.45])
    fb=blk*lipat*(.5+.6*ss((-.4-Y)/.5))*ss((-.18-Y)/.16)*(np.sin(W(td-105)*nl*.5*2+.7*np.sin(td*.05))+.3*np.sin(td*.11*nl/3))
    r=r+dasar+ruang*ss((y0-.004-Y)/.04)+kembang*blk*ss((-.50-Y)/.6)+fd+fb; S=c+d*r[...,None]; I_=RG((b,a),S); F=lambda p,q:(lambda p,q:I_(np.stack([q,p],-1).reshape(-1,2)).reshape(p.shape+(3,)))(*np.broadcast_arrays(np.clip(np.asarray(p,float),0,1),np.clip(np.asarray(q,float),0,1))); lu=_luar_badan(CZ); K2=Kaku(); K2.lembar(f'{nm}__{bahan}',F,a*.995+.0025 if tepi else a,b*.996 if tepi else b,0.,tebal,lu)
    if tepi:
        L=np.abs(yh-yn); K2.lembar(f'{nm}__{tepi}',lambda p,z:F(p,1-tepi_w*(1-np.asarray(z))/np.interp(np.asarray(p),a,L)),np.linspace(0,1,2*na-1),np.linspace(0,1,4),-.0021,tebal+.0042,lu); bb=np.linspace(0,1,2*nb_-1)
        for sg,k in((0,0),(1,-1)): ls=tepi_w/np.maximum(r[:,k]*W(t1-t0),.01); K2.lembar(f'{nm}__{tepi}',lambda z,e,sg=sg,ls=ls:F(abs(sg-np.interp(np.asarray(e),b,ls)*(1-np.asarray(z))),e),np.linspace(0,1,4),bb,-.0021,tebal+.0042,lu)
    if rumbai: [K2.pipa(f'{nm}__{rumbai}',np.array([p,p+[0,-.014,0],p+[.002*np.sin(i*2.1),-.030,.002*np.cos(i)]]),.0016,ns=4) for i,p in enumerate(F(np.linspace(.004,.996,140),1.)+u_(lu(F(np.linspace(.004,.996,140),1.)))*tebal*.5)]
    ke_paket(s,K2,badan=lambda Q:np.maximum(ss((badan_y[0]-Q[:,1])/(badan_y[0]-badan_y[1]))*(1-np.clip(np.minimum((118-(A_:=sud(np.degrees(np.arctan2(Q[:,0],Q[:,2]-CZ))%360)))/22,(A_-35)/20),0,1)),0),halus=.022); s.FJ=F; s.BT=np.array(s.B); s._tambah_lapis([m for m in K2.hasil().values()]); return F
def bros_cincin(K,nm,p,n,r=.022,teb=.0030,jarum=.060,ujung=None,celah=18.,arah=-90.,miring=35.):
    """bros cincin terbuka (penanular): cincin bercelah dengan dua ujung melebar, dan jarum panjang yang menyilang"""
    n=u_(np.asarray(n,float)); x=u_(np.cross([0,1.,0],n)); y=np.cross(n,x); p=np.asarray(p,float); t=np.linspace(W(arah+celah),W(arah+360-celah),49); g=p+r*(np.cos(t)[:,None]*x+np.sin(t)[:,None]*y); K.pipa(nm,g,teb,ns=8)
    for q in(g[0],g[-1]): K.bola(f"{nm.split('__')[0]}__{ujung}" if ujung else nm,q,teb*2.1,(1,1,.6),2)
    d=np.cos(W(miring))*x+np.sin(W(miring))*y; K.pipa(nm,np.array([p-d*jarum*.42+n*teb*.8,p+n*teb*1.9,p+d*r+n*teb*1.9,p+d*jarum*.58+n*teb*.4]),np.array([.0022,.0018,.0022,.0006]),ns=7)
def jarum_leher_angsa(K,nm,p,n,L=.105,miring=20.):
    """jarum mantel leher angsa: batang lurus dengan leher melengkung dan kepala bulat"""
    n=u_(np.asarray(n,float)); x=u_(np.cross([0,1.,0],n)); y=np.cross(n,x); d=np.cos(W(miring))*x+np.sin(W(miring))*y; e=np.linspace(0,1,9); K.pipa(nm,np.concatenate([p-d*L*.5+d*(L*.72*e)[:,None]+n*(.0045*np.sin(np.pi*e)-.0010)[:,None],np.array([p+d*L*.27+n*.006,p+d*L*.33+n*.0105,p+d*L*.40+n*.0085])]),np.r_[np.linspace(.0009,.0020,9),.0021,.0022,.0022],ns=7); K.bola(nm,p+d*L*.42+n*.0085,.0048,(1,1,1),2)
# ---------------- lengan, dada, dan celemek (capestrano) ----------------
def pita_lengan(s,nm,bahan,x0,x1,sisi=(1,-1),teb=.0022,naik=.0006,kembang=0.,n=41,nv=5,tepi=None):
    """gelang pipih di lengan atas, x0..x1 = jarak dari sendi bahu; sisi 1 = kiri, -1 = kanan. Hasil F(t,v,o) untuk lengan kiri"""
    f,_=s.jalan_lengan(); t=np.linspace(0,2*np.pi,n); xs=np.linspace(x0,x1,nv); R=[]; c0=f((x0+x1)/2); ax=u_(f((x0+x1)/2,1)); u=u_(np.array([1.,.3,0])-ax*(ax@np.array([1.,.3,0]))); w=np.cross(ax,u); d=np.cos(t)[:,None]*u+np.sin(t)[:,None]*w
    for x in xs: c=c0+ax*(x-(x0+x1)/2); R.append(radius(np.minimum(s.L,.2),s.lo,s.h,np.broadcast_to(c,d.shape),d,.10))
    R=np.array(R); R=np.maximum(N.gaussian_filter(R,(1.,2.),mode=('nearest','wrap')),R-.0004)+naik; R[:,-1]=R[:,0]; I_=RG((xs,t),R,bounds_error=False,fill_value=None)
    def F(a,v,o=0.): a,v,o=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float),np.asarray(o,float)); x=x0+(x1-x0)*v; r=I_(np.stack([x,np.mod(a,2*np.pi)],-1).reshape(-1,2)).reshape(a.shape)+o; return c0+ax*(x-(x0+x1)/2)[...,None]+(np.cos(a)[...,None]*u+np.sin(a)[...,None]*w)*r[...,None]
    K2=Kaku(); lu=lambda Q:Q-c0-((Q-c0)@ax)[...,None]*ax; K2.lembar(f'{nm}__{bahan}',F,t,np.linspace(0,1,nv),0.,teb,lu)
    if tepi: [K2.pipa(f'{nm}__{tepi}',F(t[:-1],0*t[:-1]+v,teb*.6),.0019,True,ns=6) for v in(0.,1.)]
    K3=Kaku()
    for sg in sisi: [K3.tambah(k,m if sg>0 else cermin([m])[0]) for k,m in K2.hasil().items()]
    ke_paket(s,K3); return F
def tali_dada(s,nm,bahan,titik,w=.009,teb=.0024,off=.0008,tali=0,bahan_tali=None,r=.0024,n=70):
    """tali di atas kulit atau kain lewat titik (x,y,z), dengan bobot kulit; tali > 0: deret tali bulat di atasnya"""
    K0=s.K; s.K=Kaku(); c,N_=s.tali_badan(nm,bahan,titik,w=w,teb=teb,off=off,n=n)
    if tali: sb=u_(np.cross(np.gradient(c,axis=0),N_)); [s.K.pipa(f'{nm}__{bahan_tali or bahan}',c+sb*q+N_*(teb*.5+r*.35),r,ns=6) for q in np.linspace(-w+r,w-r,tali)]
    K2=s.K; s.K=K0; ke_paket(s,K2); s._tambah_lapis(list(K2.hasil().values())); return c,N_
_KUNCI=np.array([[1,1,1,0,0,0],[1,0,1,0,0,0],[1,0,1,0,0,0],[1,0,1,0,0,0],[1,0,1,1,1,1]],bool)
def gambar_celemek(f,lebar,H_,dasar='#b0895a',pita='#e4d6b4',garis='#8e2f22',d0=.005,d1=.022,P_=.0235,N_=640,atas=False):
    """gambar lempeng bertepi meander: koordinat u = -1..1 selebar lempeng, v = atas ke bawah. Pita mengikuti sisi dan tepi bawah"""
    from PIL import ImageColor; rgb=lambda q:np.array(ImageColor.getrgb(q),float); u=(np.arange(N_)+.5)/N_*2-1; v=(np.arange(N_)+.5)/N_; U,V=np.meshgrid(u,v); X=U*lebar(V); Y=-V*H_; e=np.linspace(0,1,1500); sisi=np.stack([lebar(e),-e*H_],1); alas=np.stack([np.linspace(1,-1,200)*lebar(np.array(1.)),0*np.linspace(0,1,200)-H_],1); G=np.concatenate([sisi,alas,(sisi*[-1,1])[::-1]]); L=np.r_[0,np.cumsum(np.hypot(*np.diff(G,axis=0).T))]; d,i=cKDTree(G).query(np.stack([X.ravel(),Y.ravel()],1)); d=d.reshape(X.shape); s=L[i].reshape(X.shape); m=round(L[-1]/P_); P=L[-1]/m; r=np.random.default_rng(3); q=N.gaussian_filter(r.normal(size=X.shape),14); q/=q.std(); q2=N.gaussian_filter(r.normal(size=X.shape),1.2); q2/=q2.std(); C=rgb(dasar)*np.ones(X.shape+(3,)); k=(d>d0)&(d<d1); C[k]=rgb(pita); j=np.clip(((d-d0-.0014)/(d1-d0-.0028)*5).astype(int),0,4); g=k&(d>d0+.0014)&(d<d1-.0014)&_KUNCI[j,np.clip(((s/P)%1*6).astype(int),0,5)]; C[g]=rgb(garis); C[(np.abs(d-d0)<.0008)|(np.abs(d-d1)<.0008)]=rgb(garis); C=C*(1+.045*q+.022*q2)[...,None]; Image.fromarray(np.clip(C,0,255).astype(np.uint8)).save(f,quality=90)
def celemek_keras(s,nm,bahan,muka,lebar,y0,y1,t0=0.,ruang=.0035,teb=.0026,relief=None):
    """lempeng kaku di depan atau belakang pinggul, muka depannya bergambar (bahan muka memakai peta gambar_celemek)"""
    s.lempeng_badan(nm,bahan,lebar,y0,y1,t0=t0,ruang=ruang,teb=teb,tepi=.0019,nu=33,nv=33,relief=relief); F=s.GP; T=s.T_ if hasattr(s,'T_') else None; a=np.linspace(-.992,.992,41); b=np.linspace(-.995,.995,41); U,V=np.meshgrid(a,b,indexing='ij'); S=F(U,V); n=np.cross(np.gradient(S,axis=0),np.gradient(S,axis=1)); n=u_(n); ar=S-np.array([0,0,s.CZ]); n=n*np.sign((n*ar*[1,0,1]).sum(-1,keepdims=True)); m=kisi(S+n*(teb+.0006)); ok=(m[1].reshape(S.shape)*n).sum()>0; f=m[2] if ok else m[2][:,::-1]; s.K.tambah(f'{nm}__{muka}',(m[0],m[1] if ok else -m[1],f,np.stack([(U+1)/2,(1-V)/2],-1).reshape(-1,2))); return F
def pasang_dada(s,KP,P0,P1,jarak=.0016,sudut=range(-26,27,2),muka=1.,angkat=.0):
    """benda panjang (y = arah ujung, titik 0 di genggaman) dipasang miring di dada dari P0 ke P1 (x,y): didorong ke depan sampai tidak menembus apa pun. Hasil R,T"""
    G=KP.hasil(); A=np.concatenate([titik_permukaan(m[0],m[2],.006) for m in G.values()]); U=np.minimum(s.B,.2); P0,P1=np.array(P0,float),np.array(P1,float); d2=P1-P0; best=None
    for a in sudut:
        y=u_(np.array([d2[0],d2[1],np.hypot(*d2)*np.tan(W(a))])); n=u_(np.array([0,0,muka])-y*(y[2]*muka)); x=np.cross(y,n); R=np.stack([x,y,n],1); q=A@R.T+np.array([P0[0],P0[1],0]); z=.0
        lo,hi=-.05,.35
        for _ in range(18):
            z=(lo+hi)/2; k=sampel(U,s.lo,s.h,q+[0,0,z*muka]).min()>jarak; lo,hi=(lo,z) if k else (z,hi)
        c=hi+.5*np.hypot(*d2)*np.tan(W(a))*muka
        if best is None or c<best[0]: best=(c,a,R,np.array([P0[0],P0[1],hi*muka]))
    _,a,R,T=best; print('  pasang dada sudut',a,'z',round(float(T[2]),3)); [s.K.tambah(k,(np.asarray(m[0])@R.T+T,np.asarray(m[1])@R.T)+tuple(m[2:])) for k,m in G.items()]; return R,T
def topi_lebar(H,bahan,R=.325,teb=.012,tepi=None,bawah=None,turun=.004,y=None,rusuk=0.,lurus=None):
    """pinggiran topi datar dan sangat lebar: cincin dari dasar kubah sampai jari-jari R, menipis ke tepi"""
    q=H.tahap('pinggiran',40,[0,-.05,0]); t=np.linspace(-np.pi,np.pi,121); p0=H.dasar(t,0*t); c=np.array([0,0,H.CZ]); yb=p0[:,1].mean() if y is None else y; v=np.linspace(0,1,15); d=np.stack([np.sin(t),0*t,np.cos(t)],-1); r0=np.hypot(p0[:,0],p0[:,2]-H.CZ)-.0012
    def F(i,v,sg): r=r0[:,None]+(R-r0)[:,None]*v; tb=teb/2*np.sqrt(np.clip(1-v**6,0,1))*(1-.25*v); z=yb-turun*v**2+sg*tb+(.0007*np.sin(r*2*np.pi/.028) if sg<0 else rusuk*np.sin(r*2*np.pi/.045)); return np.stack([d[:,None,0]*r,np.broadcast_to(z,r.shape),H.CZ+d[:,None,2]*r],-1)
    for sg,b in((1,bahan),(-1,bawah or bahan)): S=F(None,v,sg); m=kisi(S); ok=m[1][:,1].sum()*sg>0; H.K.tambah(f'{q}__{b}',(m[0],m[1] if ok else -m[1],m[2] if ok else m[2][:,::-1]))
    pr=np.stack([d[:,0]*R,0*t+yb-turun,H.CZ+d[:,2]*R],-1); H.K.pipa(f'{q}__{tepi or bahan}',pr[:-1],.0036,True,ns=8); return yb
def jambul_kipas(H,bahan,alas,y0,R,tinggi=.075,w=.011,muka=None,nm='jambul',n=121):
    """jambul dari tepi belakang pinggiran lewat puncak kubah ke tepi depan: pita alas bergambar dan kipas berusuk di atasnya"""
    q=H.tahap(nm,8,[0,.24,0]); z=np.linspace(-R*.985,R*.985,n); tp,fp=H.garis_puncak(0.,0.,161); P=H(tp,fp,.0016); k=np.argsort(P[:,2]); yk=np.interp(z+H.CZ,P[k,2],P[k,1],left=-9,right=-9); dasar=N.gaussian_filter1d(np.maximum(yk,y0),1.2); band=.020; h_=np.maximum((yk.max()-y0+tinggi)*np.clip(1-np.abs(z/R)**2.2,0,1)**.85+y0-dasar-band,.010)
    def bidang_(ya,yb,wa,wb,nmz,rus=0.,nv=9,uv=False):
        v=np.linspace(0,1,nv)
        for sg in(1,-1):
            x=sg*((wa+(wb-wa)*v)[None]*np.ones((n,1))+rus*np.sin(z[:,None]*2*np.pi/.0095)*np.clip(v*4,0,1)); Y=ya[:,None]+(yb-ya)[:,None]*v; S=np.stack([x,Y,np.broadcast_to((z+H.CZ)[:,None],x.shape)],-1); m=kisi(S); ok=m[1][:,0].sum()*sg>0; U=np.stack([np.broadcast_to((z/.16)[:,None],x.shape),np.broadcast_to(1-v,x.shape)],-1).reshape(-1,2); H.K.tambah(f'{q}__{nmz}',(m[0],m[1] if ok else -m[1],m[2] if ok else m[2][:,::-1])+((U,) if uv else ()))
        for y,wq,sg in((yb,wb,1),(ya,wa,-1)): S=np.stack([np.stack([0*z+s_*(wq+(rus*np.sin(z*2*np.pi/.0095) if sg>0 else 0)),y,z+H.CZ],-1) for s_ in(-1,1)],1); m=kisi(S); ok=m[1][:,1].sum()*sg>0; H.K.tambah(f'{q}__{nmz if not uv else alas}',(m[0],m[1] if ok else -m[1],m[2] if ok else m[2][:,::-1])+((np.zeros((len(m[0]),2)),) if uv and False else ()))
        for i in(0,-1): S=np.stack([np.stack([s_*(wa+(wb-wa)*v),ya[i]+(yb-ya)[i]*v,0*v+z[i]+H.CZ],-1) for s_ in(-1,1)],0); m=kisi(S); ok=m[1][:,2].sum()*(1 if i else -1)>0; H.K.tambah(f'{q}__{nmz if not uv else alas}',(m[0],m[1] if ok else -m[1],m[2] if ok else m[2][:,::-1]))
    bidang_(dasar-.002,dasar+band,w,w,muka or alas,nv=4,uv=bool(muka)); bidang_(dasar+band,dasar+band+h_,w*.80,w*.42,bahan,rus=.0016,nv=11)
def rambut_bahu(Z,warna='rambut_kepala',y0=.030,y1=-.185,n=64,sisi=118,nm='rambut',r=.0060,pusat=180,naik=.0015,tirus=.16,seed=7):
    """rambut lurus tergerai: untaian keluar halus dari rambut kepala, lalu jatuh ke bahu dan berhenti di atas kain"""
    F_=np.minimum(Z.B,.2); rg=np.random.default_rng(seed); sm=Kaku()
    for lap,(dn,dr,dy) in enumerate(((0,0.,0.),(.5,-.0045,.012))):
        for i in range(n):
            t0=W(pusat-sisi+2*sisi*(i+.5+dn)/n+rg.normal(0,1.2)); L=(y1+dy)*rg.uniform(.90,1.05); y=np.linspace(y0+rg.uniform(-.006,.010),L,26); q=(y[0]-y)/(y[0]-L); t=t0+.030*np.sin(q*6+i*1.7)*q; d=np.stack([np.sin(t),0*t,np.cos(t)],1); c=np.stack([0*t,y,0*t-.010],1); R=radius(F_,Z.lo,Z.h,c,d,.16); R=np.where(R<.03,np.nanmax(R),R); R=np.maximum(R,np.maximum.accumulate(R)-.012*q); R=np.maximum(N.gaussian_filter1d(R,2.,mode='nearest'),R-.001); p=c+d*(R+naik+dr+r*.5-.0085*(1-ss(q/tirus))+.0014*np.cos(q*17+i))[:,None]; sm.pipa(f'{nm}__{warna}',p,r*np.interp(q,[0,.12,.75,1],[.55,1,.9,.12]),ns=6)
    for n_,m in sm.hasil().items(): Z.K.tambah(n_,m)
    return Z
def gambar_papan(f,W_=.50,H_=.88,batas=(-.118,.096),warna=('#b2905c','#a98653','#bb9a66'),px=1100,seed=5):
    """papan kayu belah: serat memanjang, tiap papan sedikit beda warna, sambungan gelap tipis"""
    from PIL import ImageColor; rgb=lambda q:np.array(ImageColor.getrgb(q),float); nx,ny=int(px*W_),int(px*H_); r=np.random.default_rng(seed); x=(np.arange(nx)+.5)/nx*W_-W_/2; C=np.zeros((ny,nx,3)); tp=(-W_/2,)+tuple(batas)+(W_/2,)
    for i in range(len(tp)-1):
        k=(x>=tp[i])&(x<=tp[i+1]); m=int(k.sum()); g=N.gaussian_filter(r.normal(size=(ny,m)),(90,1.3)); g/=g.std(); h=N.gaussian_filter(r.normal(size=(ny,m)),(170,9)); h/=h.std(); l=N.gaussian_filter(r.normal(size=(ny,m)),(60,40)); l/=l.std(); cin=np.sin((h*1.1+np.arange(m)[None]*.16)*2.1); C[:,k]=rgb(warna[i%len(warna)])*(1+.050*g+.055*cin+.035*l)[...,None]
    for b in batas: j=int((b+W_/2)/W_*nx); C[:,j-1:j+2]*=.45; C[:,j+2:j+5]*=.82
    Image.fromarray(np.clip(C,0,255).astype(np.uint8)).save(f,quality=90)
def tali_mata_kaki(s,nm,bahan,y0=.030,y1=.057,r=.0023,off=.0026,simpul=True):
    """tali sandal di atas mata kaki: dua gelang tertutup yang dihubungkan dua silangan, dengan simpul di sisi luar; y0 dan y1 = tinggi di atas mata kaki"""
    T,Lk=s.tungkai(yA+y1+.03,yA+y0-.02,off); e=np.linspace(0,2*np.pi,49); l=np.linspace(0,Lk,40); ym=np.array([T(e[:-1],0*e[:-1]+q)[:,1].mean() for q in l]); o=np.argsort(ym); lq=lambda y:float(np.interp(y,ym[o],l[o])); K2=Kaku(); a,b=lq(yA+y0),lq(yA+y1)
    for q in(b,lq(yA+y1-2*r*1.02)): K2.pipa(f'{nm}__{bahan}',T(e[:-1],0*e[:-1]+q),r,True,ns=7)
    z=np.linspace(0,1,41)
    for ph in(0.,np.pi): K2.pipa(f'{nm}__{bahan}',T(ph+z*np.pi,a+(b-a)*z),r,ns=7); K2.pipa(f'{nm}__{bahan}',T(ph-z*np.pi,a+(b-a)*z),r*.98,ns=7)
    if simpul:
        P=T(e[:-1],0*e[:-1]+b); i=int(np.argmax(P[:,0]+P[:,2]*.5)); c=P[i]; n_=u_((c-P.mean(0))*[1,0,1]); x=u_(np.cross([0,1.,0],n_)); K2.bola(f'{nm}__{bahan}',c+n_*.0016,.0042,(1,1,1),2)
        for sg in(1,-1):
            k=np.linspace(0,1,25); tx=sg*.024*np.sin(np.pi*k); ty=-.010*k*(1-k)*4*.55+.0055*np.sin(2*np.pi*k); Q=c+n_*.0020+np.outer(tx,x)+np.outer(ty,[0,1.,0]); K2.pipa(f'{nm}__{bahan}',_tempel(s,Q,r*.8+.0008),r*.8,ns=6)
            Q=c+n_*.0018+np.outer(sg*.011*k,x)+np.outer(-.026*k**1.2,[0,1.,0]); K2.pipa(f'{nm}__{bahan}',_tempel(s,Q,r*.8+.0008),r*.8,ns=6)
    for n_,m in K2.hasil().items(): s.K.tambah(n_,m); s.K.tambah(n_,cermin([m])[0])
def _tempel(s,Q,o):
    """dorong titik sampai tepat o meter di luar tubuh"""
    Q=np.array(Q,float)
    for _ in range(12):
        d=sampel(s.B,s.lo,s.h,Q); G=np.stack([sampel(s.B,s.lo,s.h,Q+np.eye(3)[j]*.002)-sampel(s.B,s.lo,s.h,Q-np.eye(3)[j]*.002) for j in range(3)],1); Q=Q+u_(G)*np.clip(o-d,-.004,.01)[:,None]*.8
    return Q
