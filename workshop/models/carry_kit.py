# Tombak di tangan kanan dan perisai di tangan kiri, dipakai bersama oleh paket khmer, bugis, dan moro. Dijalankan dari toolkit.py tiap paket dengan exec, sesudah assemble.py.
def tombak_lengkap(k,YP,YU,LB,r,nama,lilit=(),bentuk=((0,.10,.16,.34,.80,1),(.0062,.0068,.0125,.0165,.0110,.0006)),tebal=.0060,kayu='kayu_tombak',besi='besi_tombak',ikat='rotan'):      # y=0 di genggaman, YP pangkal, YU ujung kayu, LB panjang mata
    n='tombak__'; t=np.linspace(0,1,30); w=np.interp(t,[0,.05,1],[r*.8,r,r*.92]); k.loft(n+kayu,np.linspace(YP,YU,30),0.,w,w,nj=14)
    for y0,m in lilit:
        for i in range(m): e=np.linspace(0,2*np.pi,17)[:-1]; k.pipa(n+ikat,np.stack([(r+.0002)*np.cos(e),np.full(16,y0+i*.0040),(r+.0002)*np.sin(e)],1),.0021,True,ns=5)
    s=np.linspace(0,1,34); w=np.interp(s,*bentuk); tb=np.interp(s,[0,.12,.3,1],[tebal,tebal*.97,tebal*.65,.0008]); YB=YU-.030; S=np.stack([np.stack([w*a,YB+LB*s,tb*z],1) for a,z in((1,0),(.30,.72),(0,1),(-.30,.72),(-1,0),(-.30,-.72),(0,-1),(.30,-.72))],1); k.tambah(n+besi,mrk(S,S.mean(1,keepdims=True),kisi(S,True))[:3])
    q=np.array([r*.55,r*.96,r*1.02,r*1.02,r*1.02,r]); k.loft(n+besi,np.linspace(YP-.012,YP+.05,6),0.,q,q,nj=14); k.loft(n+besi,np.linspace(YU-.055,YU+.004,5),0.,np.array([1.04,1.10,1.06,.95,.6])*r,np.array([1.04,1.10,1.06,.95,.6])*r,nj=14)
def pegang_tombak(TMB,YP,r,NZ,NT,sa,GT=(-.375,-.520,.215),AR=(-.02,1.,.02)):      # hasil: jala di tempatnya, jalur gerak lengan kanan, pose akhir
    G=rancang(r,'tombak'); GT=np.array(GT); AR=u_(np.array(AR)); J_,PA=pegang_kanan(GT,AR,G,NZ,NT,sa); X_=u_(np.cross(AR,[0,0,1.])); R=np.stack([X_,AR,np.cross(X_,AR)],1); T=GT+AR*((yF+.012-GT[1])-YP); return {n:(m[0]@R.T+T,m[1]@R.T,m[2]) for n,m in TMB.items()},J_,PA
def cari_perisai(titik,dalam,ZB,HG,r,NZ,NP,sk,hadap=50,letak=([.34,-.52,.22],[.36,-.55,.20],[.38,-.52,.16],[.32,-.52,.27],[.30,-.50,.31],[.36,-.58,.18],[.40,-.56,.12],[.34,-.56,.26]),poros=([0,1,0],[.12,1,.06],[-.12,1,0],[.05,1,-.12]),putar_=range(-40,81,10)):
    """titik(KI): semua titik yang tidak boleh ditembus pada pose KI; dalam(x,y): apakah titik di dalam garis tepi papan; ZB(x,y): permukaan belakang; HG: letak pegangan (z). Sumbu y papan = arah pegangan. Hasil (R,T,jalur,KI)"""
    GS=rancang(r,'pegangan perisai'); setg(GS); best=None
    for gp in letak:
        for po in poros:
            with contextlib.redirect_stdout(io.StringIO()): r_=ik('ki',gp,po,[[.9,-1,-.1],[1,-.45,-.3],[1,-.3,.1],[.6,-1,-.5]])
            KI={**r_[0],**GS['ki']}; R,T=dunia(KI); i=ix['tangan_ki']; Rh=R[i]; gw=Rh@(GS['CG']-pos[i])+T[i]; Y_=u_(Rh@GS['PX']); Y_=Y_*np.sign(Y_[1]); M0=Rh@GS['PM']; M0=u_(M0-Y_*(M0@Y_)); pts=titik(KI)
            for ro in putar_:
                Z_=sumbu(Y_,ro)@M0; Rm=np.stack([np.cross(Y_,Z_),Y_,Z_],1); Tm=gw-Rm@[0,0,HG]; L=(pts-Tm)@Rm; k=dalam(L[:,0],L[:,1])&(L[:,2]<.12); ms=np.where(k,L[:,2]-ZB(L[:,0],L[:,1]),-1.); masuk=max(ms.max(),0); hd=np.degrees(np.arctan2(Z_[0],Z_[2])); b_=masuk*400+(ms>0).sum()*.03+abs(hd-hadap)*.02+abs(Z_[1])*4+max(0,.32-gp[0])*4
                if best is None or b_<best[0]: best=(b_,gp,po,ro,masuk,(ms>0).sum(),hd,KI,Rm,Tm,r_)
    b_,gp,po,ro,masuk,nl,hd,KI,Rm,Tm,r_=best; print('perisai',gp,po,'putar',ro,'masuk mm',round(masuk*1000,1),'titik',nl,'hadap',round(float(hd)))
    KD_=ik('ki',(np.array(gp)-Rm[:,2]*.07).tolist(),po,[(r_[1]-P['shoulder']).tolist()])[0]; nk={n:I3 for n in GS['ki']}|{'hasta_ki':I3,'tangan_ki':I3}
    return Rm,Tm,[{'t':NZ+.1,'pose':{n:I3 for n in sk}|nk},{'t':NZ+.7,'pose':sk|nk},{'t':NP,'pose':sk|nk},{'t':NP+.45,'pose':KD_|buka(GS['ki'],.35)},{'t':NP+.70,'pose':KI|buka(GS['ki'],.55)},{'t':NP+.9,'pose':KI}],KI
def utas(k,nm,p,r,pilin=.075,n=3,ns=7,tutup=False):      # tali pilin tebal: n utas melingkari garis p
    p=np.asarray(p,float); t=u_(np.roll(p,-1,0)-np.roll(p,1,0)) if tutup else u_(np.gradient(p,axis=0))
    if tutup: p=np.vstack([p,p[:1]]); t=np.vstack([t,t[:1]])      # titik pertama diulang di akhir, supaya sambungannya rapat
    s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; pt=s[-1]/max(1,round(s[-1]/pilin)); a=np.cross(t[0],[.31,.87,.38]); A=[]
    for i in range(len(p)): a=a-t[i]*(a@t[i]); a=a/np.linalg.norm(a); A.append(a)
    A=np.array(A); B_=np.cross(t,A); f0=np.arctan2(A[0]@B_[-1],A[0]@A[-1]) if tutup else 0.
    for j in range(n): w=2*np.pi*s/pt+j*2*np.pi/n+f0*s/s[-1]; k.pipa(nm,p+(A*np.cos(w)[:,None]+B_*np.sin(w)[:,None])*r*.50,r*.56,ns=ns)
def perisai_bundar(k,R,TK,zf,muka,dalam,tepi,rt=.0065,HG=-.046,tali='tali_pegangan',nr=22,na=73,uvk=.5):      # papan bundar, titik nol di tengah muka depan, z keluar; zf(r) = permukaan depan
    a=np.linspace(0,2*np.pi,na); r=np.r_[.0005,np.linspace(0,1,nr)[1:]]*R; S=lambda u,v:np.stack([v*np.sin(u),v*np.cos(u),zf(v)],-1); lr=lambda Q:0*Q+[0,0,1.]
    k.lembar('perisai__'+muka,S,a,r,-.0008,.0010,lr,uv=lambda u,v:np.stack([.5+uvk*v*np.sin(u)/R,.5-uvk*v*np.cos(u)/R],-1),tepi=False); k.lembar('perisai__'+dalam,S,a,r,-TK,TK-.0010,lr)
    e=a[:-1]; k.pipa('perisai__'+tepi,np.stack([R*np.sin(e),R*np.cos(e),0*e+zf(R)-TK/2],1),rt,True,ns=8)
    e=np.linspace(0,1,27); b=ss(np.clip(np.sin(np.pi*e)*2.2,0,1)); y=.082*np.cos(np.pi*e); k.pipa('perisai__'+tali,np.stack([0*e,y,(zf(np.abs(y))-TK-.001)*(1-b)+HG*b],1),.0098,ns=11)
def bulu(k,nm,B0,d0,d1,le,lb,n=11,bagian=((0,1),),na=4):      # satu helai bulu: mulai searah d0 lalu melengkung ke d1. nm = satu nama, atau daftar nama untuk tiap ruas di bagian
    d0,d1=u_(np.asarray(d0,float)),u_(np.asarray(d1,float)); v=np.linspace(0,1,n); d=u_(np.outer(1-v**.9,d0)+np.outer(v**.9,d1)); C=np.asarray(B0,float)+np.cumsum(np.r_[[np.zeros(3)],.5*(d[1:]+d[:-1])],0)*le/(n-1); s=np.cross(d,[.2,.1,1.]); sd=u_(s+1e-6); w=lb*np.interp(v,[0,.12,.45,.8,1],[.15,.8,1.,.75,.05]); nn=u_(np.cross(sd,d))[n//2]
    f=lambda i,q:np.stack([np.interp(i,v,C[:,j]) for j in range(3)],-1)+(np.interp(i,v,w)*np.asarray(q,float))[...,None]*np.stack([np.interp(i,v,sd[:,j]) for j in range(3)],-1)
    for m,(a,b) in zip([nm] if isinstance(nm,str) else nm,bagian): k.lembar(m,f,np.linspace(a,b,max(3,int(np.ceil((b-a)*(n-1)))+1)),np.linspace(-1,1,na),0.,.0006,lambda Q:0*Q+nn,tepi=False)
