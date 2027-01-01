# Alat untuk zirah kuno (tanko, keiko, menko): sisik logam, rok kerucut, sepatu lunak, celana longgar, pedang lurus. Dijalankan dengan exec sesudah domaru_kit.py dan weapons.py
def medan_luar(jala_,lo=(-.36,-.62,-.28),hi=(.36,.22,.28),h=.005):
    with antre(): return Benda([m[:3] for m in jala_],h,lo,hi)
def rebahkan(G,M,jarak,arah_,jauh=.11,halus=(1.5,1.2),n=56):      # kisi G digeser sepanjang arah_(G) sampai lolos dari semua benda di medan M dengan jarak paling sedikit `jarak`. Arahnya tetap, jadi pelat tipis tidak membalik dorongan
    jarak=np.broadcast_to(np.asarray(jarak,float),G.shape[:-1]); d=arah_(G); s=np.linspace(0,jauh,n); kena=np.stack([np.abs(M.at(G+d*x))<jarak for x in s]); kena|=np.stack([M.at(G+d*x)<0 for x in s]); ak=np.where(kena.any(0),s[np.minimum(n-1-np.argmax(kena[::-1],0)+1,n-1)],0.); ak=N.maximum_filter(ak,(3,3),mode='nearest') if min(G.shape[:2])>5 else N.maximum_filter(ak,(3,1),mode='nearest'); return G+d*N.gaussian_filter(ak,halus,mode='nearest')[...,None]
def kisi_S(G):      # kisi titik menjadi fungsi S(a,v), a -1..1, v 0..1
    a=np.linspace(-1,1,G.shape[0]); v=np.linspace(0,1,G.shape[1]); f=[tabel(a,v,G[...,i]) for i in range(3)]; return lambda A,V:np.stack([q(*np.broadcast_arrays(np.asarray(A,float),np.asarray(V,float))) for q in f],-1)
def arah_S(S,A,V,rujuk,e=2e-3): p=S(A,V); du=S(A+e,V)-S(A-e,V); dv=S(A,V+e)-S(A,V-e); n=u_(np.cross(du,dv)+1e-15); s=np.sign((n*rujuk(p)).sum(-1,keepdims=True)); return p,n*np.where(s==0,1,s)
def lamel(k,nm,S,H,nl,rujuk,besi='besi',tali='tali_merah',tumpuk=.0030,tindih=.14,cembung=.0013,jahit=(.16,.84),balik=True,tutup=False,garis_=True,u0=-1.,u1=1.,tebal=.0010):
    """baris sisik tegak: tiap sisik lempeng cembung bersudut bulat, saling tumpang ke samping. H = batas baris (0..1), nl = jumlah sisik per baris (angka atau daftar), jahit = letak lubang dan tali di tiap sisik"""
    E=np.array([-1.,-.45,.45,1.]); Vl=np.array([0.,.10,.5,.90,1.]); bulat=np.array([[.72,.72],[1,1],[1,1],[1,1],[.72,.72]]).mean(1)
    for i in range(len(H)-1):
        a,b=H[i],H[i+1]; t=b-a; n=nl if np.ndim(nl)==0 else nl[i]; w=(u1-u0)/n; c=u0+w*(np.arange(n)+.5); A=c[:,None,None]+E[None,:,None]*w*.60*np.array([.80,1,1,1,.80])[None,None]; V=np.broadcast_to(a+Vl*t*(1+tindih*(i<len(H)-2)),A.shape); A=np.clip(A,u0,u1); p,nn=arah_S(S,A,V,rujuk); o=tumpuk*(1-np.clip((V-a)/t,0,1)*(1 if balik else 0))+cembung*(1-E**2)[None,:,None]+.0009*E[None,:,None]+.0006; q=p+nn*o[...,None]; ny=len(Vl); ne=len(E); base=(np.arange(n)*ne*ny)[:,None,None]; I,J=np.meshgrid(np.arange(ne-1),np.arange(ny-1),indexing='ij'); x=I*ny+J; f=np.stack([np.stack([x,x+ny,x+ny+1],-1),np.stack([x,x+ny+1,x+1],-1)],2).reshape(-1,3); F=(base+f[None]).reshape(-1,3); P_=q.reshape(-1,3); dA=u_(np.gradient(q,axis=1)); dV=u_(np.gradient(q,axis=2)); N_=u_(np.cross(dA,dV)); N_=N_*np.where((N_*nn).sum(-1,keepdims=True)<0,-1,1); N_=N_.reshape(-1,3); fn=np.cross(P_[F[:,1]]-P_[F[:,0]],P_[F[:,2]]-P_[F[:,0]]); bd=(fn*N_[F].mean(1)).sum(1)<0; F[bd]=F[bd][:,::-1]; k.tambah(nm+'__'+besi,(P_,N_,F))
        for s_ in jahit:      # seutas tali mendatar yang tampak di tiap sambungan
            v=a+t*s_; m=max(13,int(n*1.5)|1); A2=np.linspace(u0,u1,m); p,nn=arah_S(S,A2,0*A2+v,rujuk); q=p+nn*(tumpuk*(1-np.clip((v-a)/t,0,1)*(1 if balik else 0))+cembung+.0012)[...,None] if np.ndim(v) else p+nn*(tumpuk*(1-(s_ if balik else 0))+cembung+.0010); k.pipa(nm+'__'+tali,q,.0013,ns=4) if garis_ else None
            A3=c; h_=t*.045; ps=[arah_S(S,A3,0*A3+v+d,rujuk) for d in(-h_,h_)]; oo=tumpuk*(1-(s_ if balik else 0))+cembung+.0016; L0,L1=[pp+nq*oo for pp,nq in ps]; sd=u_(np.cross(ps[0][1],L1-L0))*.0017; Vx=np.stack([L0-sd,L0+sd,L1+sd,L1-sd],1).reshape(-1,3); Nx=np.repeat(ps[0][1],4,0); Fx=(np.arange(n)[:,None,None]*4+np.array([[0,1,2],[0,2,3]])[None]).reshape(-1,3); fn=np.cross(Vx[Fx[:,1]]-Vx[Fx[:,0]],Vx[Fx[:,2]]-Vx[Fx[:,0]]); bd=(fn*Nx[Fx[:,0]]).sum(1)<0; Fx[bd]=Fx[bd][:,::-1]; k.tambah(nm+'__'+tali,(Vx,Nx,Fx))
def kerucut(T,y0,mekar,t0=-np.pi,t1=np.pi,y1=-.90,hal=None,ruang=.006,pang=1.):      # rok melebar dari pinggang: S(a,v)
    hl=tabel_luar(batang_tubuh(hal),y0+.02,y1-.03) if hal is not None else None
    def S(a,v):
        a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); t=t0+(t1-t0)*(a+1)/2; y=y0+(y1-y0)*v; b=T(t,np.full_like(t,y0)); r0=np.hypot(b[...,0],b[...,2]+.02); w=np.arctan2(b[...,0],b[...,2]+.02); r=r0+mekar*np.clip(v,0,1.2)**pang
        if hl is not None: r=np.maximum(r,hl(y,w)+ruang+.012*np.clip(v,0,1))
        return np.stack([r*np.sin(w),y,-.02+r*np.cos(w)],-1)
    return S
def sepatu(k,nm,sg,tebal=.0045,sol='sol',atas=-1.548,runcing=0.):      # sepatu kulit lunak tanpa hak yang membungkus kaki manekin. Hasil S(a,v): a keliling, v tumit ke ujung
    V=np.concatenate([titik({'m':MANEKIN['manekin']},.004)]); F=V[(V[:,0]*sg>0)&(V[:,1]<atas-.004)]; z0,z1=F[:,2].min()-tebal,F[:,2].max()+tebal+.004; zg=np.linspace(z0,z1,40); cx=[]; 
    for z in zg: p=F[np.abs(F[:,2]-np.clip(z,z0+.012,z1-.014))<.010]; cx.append((p[:,0].min()+p[:,0].max())/2)
    cx=g1(np.array(cx),3.); cy=-1.618; nt=48; tg=np.linspace(-np.pi,np.pi,nt+1)[:-1]; R=np.zeros((40,nt)); x=F[:,0]-np.interp(F[:,2],zg,cx); y=F[:,1]-cy; th=np.arctan2(x,y); r=np.hypot(x,y)
    for i,z in enumerate(zg):
        kk=np.abs(F[:,2]-np.clip(z,z0+.010,z1-.012))<.010
        for j,t in enumerate(tg): e=kk&(np.abs((th-t+np.pi)%(2*np.pi)-np.pi)<.16); R[i,j]=r[e].max() if e.any() else 0
    R=np.where(R>0,R,np.nanmedian(np.where(R>0,R,np.nan),1)[:,None]); R=np.maximum(R,N.gaussian_filter(R,(1.5,2.),mode=('nearest','wrap'))); R=N.gaussian_filter(R,(1.2,1.2),mode=('nearest','wrap'))+tebal; f=tabel(zg,np.r_[tg,np.pi],np.c_[R,R[:,:1]])
    def S(a,v,o=0.):
        a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); t=(a*np.pi+np.pi)%(2*np.pi)-np.pi; u=np.clip(v,0,1); z=z0+(z1-z0)*u; e=np.minimum(np.sqrt(np.clip(1-(1-np.clip(u/.14,0,1))**2,0,1)),np.sqrt(np.clip(1-(1-np.clip((1-u)/.16,0,1))**2,0,1)))*.985+.015; r=f(z,t)*e+o; X=np.interp(z,zg,cx)+r*np.sin(t); Y=np.clip(cy*1.+r*np.cos(t)-(1-e)*.008,-1.6425,atas); return np.stack([X,Y,z],-1)
    G=S(np.linspace(-1,1,49)[:-1][:,None],np.linspace(0,1,36)[None]); c=np.stack([np.interp(np.linspace(z0,z1,36),zg,cx),np.full(36,-1.61),np.linspace(z0,z1,36)],1); k.tambah(nm,putar_jala(G,lambda Q:Q-c[None])); q=S(np.linspace(-1,1,49)[:-1]*0+np.r_[np.linspace(.62,.62,24),np.linspace(-.62,-.62,24)],np.r_[np.linspace(.02,.985,24),np.linspace(.985,.02,24)]); q[:,1]=-1.6385; k.pipa(nm.split('__')[0]+'__'+sol,q,.0042,True,ns=6); return S
def leher_sepatu(k,nm,KK,y0=-1.575,y1=-1.505,o=.0045): S=lambda a,v:KK(np.asarray(a,float)*np.pi,y0+(y1-y0)*np.asarray(v,float),o+.003*np.asarray(v,float)); k.lembar(nm,S,np.linspace(-1,1,33),np.linspace(0,1,5),0.,.0020,KK.luar); q=S(np.linspace(-1,1,33)[:-1],1.); k.pipa(nm,q,.0026,True,ns=6)
def celana_longgar(KN,k,nm,bahan,tali,yi=-1.235,y1=-1.515,besar=.030,lipat=9):      # kaki celana longgar: kembung di lutut, diikat di bawahnya, lalu melebar lagi sampai mata kaki. Mengganti bagian bawah hakama
    m=KN[nm+'__'+bahan]; Qk=titik({'h':m}|saring(KN,'kyahan','tabi')|{'m':MANEKIN['manekin']},.005); H_=[]
    from scipy.interpolate import LinearNDInterpolator,NearestNDInterpolator
    vh=np.asarray(sisi_luar(m)[0])
    for sg in(1,-1):
        KK=Kaki(Qk,sg,-1.60,-1.02); H_.append(KK); ya=-1.06; h=vh[(vh[:,0]*sg>0)&(vh[:,1]<-1.00)&(vh[:,1]>-1.17)]; ch=np.stack([sg*KK.c(h[:,1])[:,0],h[:,1],KK.c(h[:,1])[:,1]],1); dh=h-ch; th_=np.arctan2(sg*dh[:,0],dh[:,2]); rh=np.hypot(dh[:,0],dh[:,2]); X_=np.concatenate([np.stack([th_+p,h[:,1]*4],1) for p in(-2*np.pi,0,2*np.pi)]); R_=np.tile(rh,3); li,ne_=LinearNDInterpolator(X_,R_),NearestNDInterpolator(X_,R_)
        def atas_(t,y,li=li,ne_=ne_,KK=KK,sg=sg): x=np.stack([(t+np.pi)%(2*np.pi)-np.pi,y*4],-1); r=li(x); r=np.where(np.isnan(r),ne_(x),r)+.0006; cc=KK.c(y.ravel()); return np.stack([sg*(cc[:,0].reshape(y.shape)+r*np.sin(t)),y,cc[:,1].reshape(y.shape)+r*np.cos(t)],-1)
        f=lambda y:np.interp(y,[y1,y1+.05,-1.34,yi-.030,yi,yi+.030,-1.16,-1.10,ya],[.016,.022,besar*.85,besar*.50,.0030,besar*.55,besar*.75,besar*.40,.0006]); g=lambda y:np.interp(y,[y1,-1.34,yi-.02,yi,yi+.03,-1.14,ya],[1,1,.9,.35,.9,.6,0]); S=lambda a,v:(lambda t,y:KK(t,y,f(y)+.0048*g(y)*np.cos(t*lipat+2*np.sin(y*14))))(np.asarray(a,float)*np.pi,ya+(y1-ya)*np.asarray(v,float)); A0,V0=np.meshgrid(np.linspace(-1,1,73)[:-1],np.linspace(0,1,40),indexing='ij'); G=S(A0,V0); Y0=ya+(y1-ya)*V0; w0=ss((ya-.005-Y0)/.075)[...,None]; G=atas_(A0*np.pi,Y0)*(1-w0)+G*w0; y=ya+(y1-ya)*np.linspace(0,1,40); c=np.stack([sg*KK.c(y)[:,0],y,KK.c(y)[:,1]],1); k.tambah(nm+'__'+bahan,putar_jala(G,lambda Q:Q-c[None])); k.pipa(nm+'__'+bahan,G[:,-1],.0024,True,ns=5); t=np.linspace(-np.pi,np.pi,41)[:-1]
        for d in(0,.0075): k.pipa(nm+'__'+tali,KK(t,yi+d,.0072),.0034,True,ns=6)
        simpul(k,nm+'__'+tali,KK(W(25),yi+.003,.0115),KK.luar(KK(W(25),np.array([yi])))[0],[0,1,0],.030,.0030,1.5,6)
    v=np.asarray(m[0]); KN[nm+'__'+bahan]=potong(m,v[np.asarray(m[2])][:,:,1].max(1)>-1.072); return H_
def pedang_lurus(nm,L=.74,LT=.155,sarung='lak',besi='besi',gagang='kayu_gagang',tanduk='tanduk',lilit_='tali_hitam',cincin_=(.05,.20,.42,.64)):      # pedang lurus dalam sarungnya, ruang sendiri: y=0 di mulut sarung, gagang ke -y. Hasil (jala, tk) untuk tachi(mentah=...)
    k=Kaku(); tk=lambda y,x=0.,z=0.:np.stack(np.broadcast_arrays(np.asarray(x,float),np.asarray(y,float),np.asarray(z,float)),-1); lf=lambda b,y,w,t,nj=16:k.loft(nm+'__'+b,np.array(y,float),0.,np.array(w,float),np.array(t,float),nj=nj)
    lf(sarung,[0,.001,L*.5,L-.012,L-.002,L],[.0165,.0182,.0176,.0170,.0162,.001],[.0095,.0110,.0104,.0100,.0092,.001]); [lf(besi,[y-.010,y-.009,y+.009,y+.010],[.0178,.0196,.0196,.0178],[.0104,.0122,.0122,.0104]) for y in cincin_]; lf(besi,[L-.040,L-.039,L-.001,L+.002,L+.0025],[.0168,.0186,.0178,.0160,.001],[.0098,.0114,.0108,.0092,.001]); lf(besi,[-.008,-.0075,-.0005,0],[.016,.0215,.0215,.016],[.010,.0150,.0150,.010]); lf(gagang,[-LT,-LT+.002,-LT*.5,-.008],[.0115,.0132,.0120,.0134],[.0078,.0092,.0086,.0094]); a=np.linspace(0,2*np.pi*22,300); y=np.linspace(-LT+.022,-.012,300); k.pipa(nm+'__'+lilit_,np.stack([.0134*np.cos(a),y,.0098*np.sin(a)],1),.0016,ns=4); lf(tanduk,[-LT-.040,-LT-.038,-LT-.022,-LT-.004,-LT+.018,-LT+.020],[.004,.0175,.0240,.0200,.0148,.012],[.003,.0095,.0125,.0120,.0105,.008]); return {n:m[:3] for n,m in k.hasil().items()},tk
class Proyeksi:      # untuk bentuk Helm apa pun: titik di ruang ditarik ke permukaan B(t,f)
    def __init__(s,H): s.H=H
    def __call__(s,Q,o=0.):
        H=s.H; d=np.asarray(Q,float)-H.C; t=np.arctan2(d[...,0],d[...,2]); e=np.arctan2(d[...,1],np.hypot(d[...,0],d[...,2])); lo,hi=np.zeros_like(t),np.full_like(t,np.pi/2)
        for _ in range(40): f=(lo+hi)/2; p=H.B(t,f)-H.C; x=np.arctan2(p[...,1],np.hypot(p[...,0],p[...,2])); lo,hi=np.where(x<e,f,lo),np.where(x<e,hi,f)
        q=H.B(t,(lo+hi)/2); return q+u_(q-H.C)*o
def mangkuk_halus(H,bahan='besi',dalam='besi',grup='kabuto_batok',nt=73,nf=22): t6=np.linspace(0,2*np.pi,nt)[:-1]; fs=np.linspace(0,W(89.4),nf); H.K.tambah(grup+'__'+bahan,putar_jala(H.B(t6[:,None],fs[None]),H.luar)); H.K.tambah(grup+'__'+dalam,putar_jala(H.B(t6[:,None],fs[None],-.0024),lambda Q:-H.luar(Q)))
# ---------- busur di tangan kiri, anak panah, tempat panah ----------
def busur(k,nm,y0,y1,yg,D=.15,r=.0125,kayu='kayu_busur',tali='tali_busur',ikat='tali_merah',arah=1.):      # busur terpasang tali; genggaman di (0,yg,0), tali di sisi x positif (atau negatif)
    y=np.linspace(y0,y1,70); L=np.where(y<yg,yg-y0,y1-yg); u=np.abs(y-yg)/L; X=lambda u:arah*D*(u**1.75-.10*np.clip(u-.86,0,1)**1.2*6); k.pipa(nm+'__'+kayu,np.stack([X(u),y,0*y],1),r*(1-.50*u**1.6),ns=10); [k.bola(nm+'__'+kayu,np.array([X(np.array(1.)),e,0.]),r*.56,(1,1,1),1) for e in(y0,y1)]
    a=np.array([X(np.array(.955)),y0+(yg-y0)*.045,0.]); b=np.array([X(np.array(.955)),y1-(y1-yg)*.045,0.]); k.pipa(nm+'__'+tali,np.linspace(a,b,9),.0016,ns=5)
    for e,sg in((a,1),(b,-1)): k.pipa(nm+'__'+ikat,np.array([e+[0,sg*.0,0]+[r*.75*np.cos(t),.0012*i-.008,r*.75*np.sin(t)] for i,t in enumerate(np.linspace(0,8*np.pi,42)*1.)])*[1,1,1],.0016,ns=4)
    z=np.linspace(0,2*np.pi*16,200); k.pipa(nm+'__'+ikat,np.stack([(r+.0008)*np.cos(z)+arah*D*.012,yg+np.linspace(-.060,.060,200),(r+.0008)*np.sin(z)],1),.0019,ns=4)
def anak_panah(k,nm,p0,p1,mata='besi_panah',batang_='bambu',bulu=None,r=.0036,panjang_mata=.052,lebar_=.0105,hadap=(0,0,1.)):      # p0 = pangkal (nock), p1 = ujung batang; matanya di luar p1
    p0,p1=np.array(p0,float),np.array(p1,float); d=u_(p1-p0); k.pipa(nm+'__'+batang_,np.linspace(p0,p1,4),r,ns=6)
    if mata: e=u_(np.cross(d,hadap)); n=np.cross(e,d); R=np.stack([e,d,n],1); m=Kaku(); m.loft('a__a',np.array([-.012,0,.010,.022,panjang_mata]),0.,np.array([r*1.25,r*1.25,r*.9,lebar_,.0006]),np.array([r*1.25,r*1.25,r*.8,.0022,.0006]),nj=8); k.tambah(nm+'__'+mata,(lambda q:(np.asarray(q[0])@R.T+p1,np.asarray(q[1])@R.T,q[2]))(m.hasil()['a__a']))
    if bulu:
        for j in range(3): a=2*np.pi*j/3; e=u_(np.cross(d,[.3,.2,1.])); f=np.cross(d,e); w=e*np.cos(a)+f*np.sin(a); S=lambda A,V:p0+d*(.030+.13*np.asarray(V,float))[...,None]+w*(r*.8+(np.asarray(A,float)+1)/2*.011*np.sin(np.pi*np.clip(.12+.80*np.asarray(V,float),0,1))**.5)[...,None]; k.lembar(nm+'__'+bulu,S,np.array([-1.,1.]),np.linspace(0,1,5),0.,.0006,lambda Q:np.cross(d,w)+0*Q)
def kotak(k,nm,S,us,vs,teb,rujuk): k.lembar(nm,S,us,vs,0.,teb,rujuk)
