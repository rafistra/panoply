# Pakaian kain bersama: pita yang menempel di badan (kerah, tasuki), lengan baju longgar, lipit hakama, rambut. Dijalankan dengan exec sesudah toolkit.py dan helmet.py
def geser(m,o): return (np.asarray(m[0])+u_(np.asarray(m[1]))*(o if np.ndim(o)==0 else np.asarray(o)[:,None]),)+tuple(m[1:3])
class Tempel:
    """permukaan kain yang sudah ada, sebagai titik dan arah; T(p,o) memindahkan titik p ke jarak o di atasnya"""
    def __init__(s,*jala): V=[];A=[]; [(V.extend([m[0],np.asarray(m[0])[m[2]].mean(1)]),A.extend([u_(np.asarray(m[1])),u_(np.asarray(m[1])[m[2]].mean(1))])) for m in jala]; s.V,s.A=np.concatenate(V),np.concatenate(A); s.t=cKDTree(s.V)
    def arah(s,p,k=10): d,i=s.t.query(p,k=k); w=1/(d+.002)**2; return u_((s.A[i]*w[...,None]).sum(-2)),s.V[i],s.A[i],w
    def __call__(s,p,o=.002,ulang=8):
        p=np.array(p,float)
        for _ in range(ulang): n,v,a,w=s.arah(p); h=(((p[...,None,:]-v)*a).sum(-1)*w).sum(-1)/w.sum(-1); p=p+n*(o-h)[...,None]
        return p
def pita_badan(k,nm,T,titik_,w=.020,o=.0025,teb=.0018,tutup=False,n=60,lipat=0.,b=(-1,-.5,0,.5,1)):
    """pita selebar 2w mengikuti titik_ di permukaan T; hasil garis tengahnya. w dan o boleh fungsi letak 0..1 di sepanjang pita"""
    o=np.broadcast_to(o(np.linspace(0,1,n)) if callable(o) else o,(n,)); w=w(np.linspace(0,1,n)) if callable(w) else w
    q=np.array(titik_,float); q=np.vstack([q,q[:1]]) if tutup else q; s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]; c=Cs(s,q,bc_type='periodic' if tutup else 'not-a-knot')(np.linspace(0,s[-1],n)); c=T(c,o)
    for _ in range(3): c=T(np.stack([g1(c[:,i],1.5,mode='wrap') if tutup else np.r_[c[0,i],g1(c[:,i],1.5)[1:-1],c[-1,i]] for i in range(3)],1),o)
    if tutup: c[-1]=c[0]
    t=np.gradient(c,axis=0); t=u_((t+np.roll(t[:-1],0,0)[[0]]*0)) ; 
    if tutup: t[0]=t[-1]=u_(t[0]+t[-1])
    nn=T.arah(c)[0]; sd=u_(np.cross(nn,t)); ww=w if np.ndim(w) else np.full(n,w); B_=np.array(b); A_=np.stack([T(c+sd*(x*ww)[:,None],o+lipat*np.cos(x*5)) for x in B_]); N_=np.stack([T.arah(a)[0] for a in A_]); G=np.concatenate([A_+N_*teb,(A_+N_*.0002)[::-1]]); k.tambah(nm,_putar(G,lambda Q:Q-c[None]+nn[None]*.004)); return c,nn,sd
class Lengan:
    """lengan kiri: garis bahu, siku, pergelangan. s = jarak (m) dari sendi bahu, th = sudut (0 = luar, 90 = depan). S(a,v) = selubung titik Q"""
    def __init__(s,Q,s0,s1,nt=40,ns=34,halus=1.3):
        a,b,c=[P[n] for n in('shoulder','elbow','hand')]; pts=np.array([a-(b-a)*.3,a,a+(b-a)*.5,b-(b-a)*.12,b+(c-b)*.12,b+(c-b)*.55,c,c+(c-b)*.3]); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))]; L-=L[1]; s.g=Cs(L,pts); s.s0,s.s1=s0,s1; u=np.linspace(s0-.03,s1+.03,ns); s.u=u
        C_,F_,E1,E2=s.kerangka(u); i=cKDTree(C_).query(Q)[1]; d=Q-C_[i]; h=(d*F_[i]).sum(1); k=np.abs(h)<(u[1]-u[0])*.8; i,d=i[k],d[k]; x,y=(d*E1[i]).sum(1),(d*E2[i]).sum(1); r=np.hypot(x,y); ok=r<.095; i,x,y,r=i[ok],x[ok],y[ok],r[ok]; th=np.arctan2(y,x)%(2*np.pi); R=np.zeros((ns,nt)); np.maximum.at(R,(i,(th/(2*np.pi/nt)).astype(int)%nt),r)
        R=N.maximum_filter(R,(3,3),mode=('nearest','wrap')); m=np.where(R>0,R,np.nan); R=np.where(R>0,R,np.nanmedian(m,1)[:,None]); R=N.gaussian_filter(R,(halus,halus),mode=('nearest','wrap')); s.R=tabel(u,np.arange(nt+1)*2*np.pi/nt,np.concatenate([R,R[:,:1]],1))
    def kerangka(s,u): c=s.g(u); f=u_(s.g(u,1)); e1=np.array([1.,.25,0])+0*f; e1=u_(e1-f*(e1*f).sum(-1,keepdims=True)); return c,f,e1,np.cross(f,e1)*np.array(1.)
    def S(s,o=lambda u,t:.004):
        def F(a,v): a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); u=s.s0+(s.s1-s.s0)*v; t=(a*np.pi)%(2*np.pi); c,f,e1,e2=s.kerangka(u); r=s.R(u,t)+o(u,t); return c+e1*(r*np.cos(t))[...,None]+e2*(r*np.sin(t))[...,None]
        return F
    def tabung(s,k,nm,F,na=49,nv=26,teb=.0016,tepi=.0024):
        a=np.linspace(-1,1,na)[:-1]; v=np.linspace(0,1,nv); G=F(a[:,None],v[None]); c=s.g(s.s0+(s.s1-s.s0)*v); k.tambah(nm,_putar(G,lambda Q:Q-c[None])); n=u_(G-c[None]); k.tambah(nm,_putar(G-n*teb,lambda Q:c[None]-Q)); q=G[:,-1]-n[:,-1]*teb*.5; k.pipa(nm,q,tepi,True,ns=6); return G
def halus_normal(v,f,ruj):      # arah permukaan dihitung ulang sesudah titiknya digeser; ruj = arah lama
    f=np.asarray(f); _,i=np.unique(np.round(v,5),axis=0,return_inverse=True); i=i.ravel(); N_=np.zeros((i.max()+1,3)); c=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]); s=np.sign((c*ruj[f].mean(1)).sum(1,keepdims=True)); [np.add.at(N_,i[f[:,j]],c*s) for j in range(3)]; return u_(N_[i])
def terbesar(m,k,n=1):      # dari segitiga pilihan k, hanya n potongan tersambung yang terbesar
    import scipy.sparse as sp_; from scipy.sparse.csgraph import connected_components as cc
    _,g=np.unique(np.round(m[0],5),axis=0,return_inverse=True); f=g.ravel()[np.asarray(m[2])[k]]; e=np.concatenate([f[:,[0,1]],f[:,[1,2]]]); z=g.max()+1; l=cc(sp_.coo_matrix((np.ones(len(e)),e.T),(z,z)),False)[1][f[:,0]]; u,c=np.unique(l,return_counts=True); o=np.zeros(len(k),bool); o[np.where(k)[0][np.isin(l,u[np.argsort(-c)[:n]])]]=True; return o
def terluar(m,*atas,jauh=.018):      # buang segitiga m yang berada di bawah permukaan lain
    c=np.asarray(m[0])[m[2]].mean(1); k=np.ones(len(c),bool)
    for a in atas: q=np.asarray(a[0])[a[2]].mean(1); n=u_(np.asarray(a[1])[a[2]].mean(1)); d,i=cKDTree(q).query(c); k&=~((d<jauh)&(((c-q[i])*n[i]).sum(1)<.0005))
    return potong(m,k)
def sisi_luar(m):      # baju dasar berlapis dua (luar dan dalam); ambil yang menghadap menjauhi kulit
    a,na=np.asarray(MANEKIN['manekin'][0]),u_(np.asarray(MANEKIN['manekin'][1])); f=np.asarray(m[2]); c=np.asarray(m[0])[f].mean(1); v=np.asarray(m[0])[f]; n=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]); n*=np.sign((n*np.asarray(m[1])[f].mean(1)).sum(1,keepdims=True)); i=cKDTree(a).query(c,k=6)[1]; return potong(m,(u_(n)*u_(na[i].mean(1))).sum(1)>-.05)
def rapatkan(m):      # tiap segitiga menjadi empat
    v,n,f=np.asarray(m[0],float),u_(np.asarray(m[1])),np.asarray(m[2]); g,i=np.unique(np.round(v,6),axis=0,return_index=True,return_inverse=True)[1:]; i=i.ravel(); v,n,f=v[g],n[g],i[f]; e=np.sort(np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]),1); q,k=np.unique(e,axis=0,return_inverse=True); k=k.reshape(3,-1).T+len(v); return np.concatenate([v,v[q].mean(1)]),np.concatenate([n,u_(n[q].mean(1))]),np.concatenate([np.stack(x,1) for x in((f[:,0],k[:,0],k[:,2]),(k[:,0],f[:,1],k[:,1]),(k[:,2],k[:,1],f[:,2]),(k[:,0],k[:,1],k[:,2]))])
def lipit(m,dalam=.012,n=10,y0=-.575,y1=-.66,y2=-1.13,y3=-1.19,x0=.185):      # lipit tegak di kaki celana; ke luar saja
    m=rapatkan(m); v,nn=m[0].copy(),m[1]; sg=np.sign(v[:,0]); t=np.arctan2(v[:,0]-sg*x0,v[:,2]+.01)*sg; w=ss((y0-v[:,1])/(y0-y1))*ss((v[:,1]-y3)/(y2-y3)); luar=ss((np.abs(v[:,0])-.035)/.05); g=np.abs(np.mod(t*n/(2*np.pi),1)*2-1)**1.3; v=v+nn*(dalam*w*luar*g)[:,None]; return v,halus_normal(v,m[2],nn),m[2]
def rambut(k,nm='rambut__rambut',sanggul=True,tebal=.0055):      # rambut disisir ke belakang dan diikat (sohatsu); bentuknya perkiraan
    V,A,F=[np.asarray(x) for x in MANEKIN['manekin'][:3]]; c=V[F].mean(1); yb=np.interp(c[:,2],[-.10,-.03,.0,.045,.075,.12],[-.055,-.030,.012,.030,.066,.070]); ka=(c[:,1]>yb)&(np.abs(c[:,0])<.12)&(c[:,1]>-.06)&~((np.abs(c[:,0])>.072)&(c[:,1]<.022)&(c[:,2]>-.035)); m=potong((V,A,F),ka); d=m[0][:,1]-np.interp(m[0][:,2],[-.10,-.03,.0,.045,.075,.12],[-.055,-.030,.012,.030,.066,.070]); ph=np.arctan2(m[0][:,0],m[0][:,1]-.02); k.tambah(nm,geser(m,tebal*ss(d/.014)+.0006+.0011*np.cos(ph*46)*ss(d/.02)))
    if sanggul:
        T_=Tempel((V,A,F)); p=T_(np.array([0,.085,-.085]),tebal); q=Cs(np.arange(5),np.array([p-[0,.004,-.006],p+[0,.012,-.014],p+[0,.034,-.012],p+[0,.046,.016],p+[0,.040,.046]]))(np.linspace(0,4,26)); k.pipa(nm,q,np.interp(np.linspace(0,1,26),[0,.15,.3,.75,1],[.012,.0085,.0095,.0115,.0060]),ns=10); k.pipa(nm.split('__')[0]+'__tali_putih',q[3:7],.0102,ns=10)
def cincin_kaki(k,nm,m,y,r=.0026,o=.002,n=40,w=.010):      # tali yang melingkari kaki celana
    v=np.asarray(m[0]); 
    for sg in(1,-1):
        q=v[(v[:,0]*sg>0)&(np.abs(v[:,1]-y)<w)]; c=(q.max(0)+q.min(0))/2; t=np.arctan2(q[:,0]-c[0],q[:,2]-c[2]); R=np.hypot(q[:,0]-c[0],q[:,2]-c[2]); a=np.linspace(0,2*np.pi,n+1)[:-1]; x=np.array([R[np.abs((t-b+np.pi)%(2*np.pi)-np.pi)<.25].max() for b in a]); x=g1(x,1.5,mode='wrap')+o+r; k.pipa(nm,np.stack([c[0]+x*np.sin(a),y+0*a,c[2]+x*np.cos(a)],1),r,True,ns=6)
def baju_lengan(KN,bahan='kain_baju',longgar=.014,o=.0036,ujung=None,lipat=.0035,pergelangan=.35,y0=-.50):
    """ganti baju dasar di KN (sesudah siap_kain) dengan badan satu lapis dan lengan utuh sampai pergelangan, tanpa celah di ketiak dan siku.
    longgar = tambahan jarak lengan (m), pergelangan = bagian kelonggaran yang tersisa di ujung. Di bawah y0 baju kembali rapat supaya muat di dalam celana. Pakai bobot_lengan_longgar untuk lengandalam"""
    A_=P['shoulder']; f_=u_(P['elbow']-A_); La=np.linalg.norm(P['elbow']-A_); Lb=np.linalg.norm(P['hand']-P['elbow']); ujung=ujung or La+Lb-.012; sb=lambda v:(np.abs(v)*[1,0,0]+v*[0,1,1]-A_)@f_
    l=sisi_luar(sambung([KN.pop('shitagi__'+bahan),KN.pop('lengandalam__'+bahan)])); c=np.asarray(l[0])[np.asarray(l[2])].mean(1); b=potong(l,(sb(c)<.125)|(np.abs(c[:,0])<.172)); q=titik({'a':l}); ql=titik({'m':MANEKIN['manekin'],'t':MANEKIN['tangan']}); ql=ql[(ql[:,0]>.14)&(sb(ql)>.10)&(ql[:,1]>-.92)]; q=np.concatenate([q[q[:,0]>.14],ql]); L=Lengan(q,.030,ujung); K=Kaku()
    r=lambda u:ss((u-.02)/.14)*(1-(1-pergelangan)*ss((u-La)/(Lb*.95))); F=L.S(lambda u,t:o+.0012+r(u)*(longgar+lipat*np.cos(t*5+u*26)+lipat*.6*np.cos(t*3+1+u*48))*(.5+.5*ss((np.cos(t)+1.)/.8))); L.tabung(K,'lengandalam__'+bahan,F,49,34); k2=Kaku(); duakali(k2,K); KN|={n:m[:3] for n,m in k2.hasil().items()}
    KN['shitagi__'+bahan]=geser(b,o*ss((np.asarray(b[0])[:,1]-y0+.05)/.06)); n_='shitagi__kain_kerah'; KN[n_]=geser(KN[n_],o) if n_ in KN else None; return L,F
def rata_bawah(KN,y=-.637,nama='shitagi__kain_baju'):
    """potong baju lurus di ketinggian y, untuk zirah yang bajunya tampil sebelum celana dipakai. Pilih y tepat di atas celana dalam"""
    v,n,f=[np.asarray(a) for a in KN[nama][:3]]; V,A,F=list(v),list(n),[]; tepi={}
    def belah(i,j):
        k=(min(i,j),max(i,j))
        if k not in tepi: a,b=k; w=(y-v[a,1])/(v[b,1]-v[a,1]); tepi[k]=len(V); V.append(v[a]+(v[b]-v[a])*w); A.append(u_(n[a]+(n[b]-n[a])*w))
        return tepi[k]
    for s in f:
        p=[]
        for i,j in zip(s,np.roll(s,-1)):
            if v[i,1]>=y: p.append(i)
            if (v[i,1]>=y)!=(v[j,1]>=y): p.append(belah(i,j))
        F+=[(p[0],p[k],p[k+1]) for k in range(1,len(p)-1)]
    KN[nama]=(np.array(V),np.array(A),np.array(F))
