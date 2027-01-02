# Alat bersama set Romawi akhir: kain bermotif, permata, bros, sabuk berbatu, patung Viktoria. Dijalankan dari roman/kit.py.
from scipy.spatial import cKDTree as Tree
def ubin_kain(Z,f,dasar,warna,jenis='roset',w=768,seed=4):      # gambar kain yang menyambung di keempat sisinya
    from PIL import ImageDraw
    S_=2; im=Image.new('RGB',(w*S_,w*S_),dasar); d=ImageDraw.Draw(im); M=w*S_
    def gar(P,t):
        for ox in(-1,0,1):
            for oy in(-1,0,1): d.line([((x+ox)*M,(y+oy)*M) for x,y in P],fill=warna,width=max(1,int(t*M)),joint='curve')
    def ling(x,y,r,t): gar([(x+r*np.cos(a),y+r*np.sin(a)) for a in np.linspace(0,2*np.pi,49)],t)
    def spiral(x,y,r,a0,arah=1,t=.012): e=np.linspace(0,1,40); gar([(x+r*(1-.9*q)*np.cos(a0+arah*q*9),y+r*(1-.9*q)*np.sin(a0+arah*q*9)) for q in e],t)
    if jenis=='roset':      # roset besar berisi spiral, bergantian
        for x,y in((.25,.25),(.75,.75)): ling(x,y,.215,.016); ling(x,y,.185,.007); [gar([(x+.17*np.cos(a-.25)*q,y+.17*np.sin(a-.25)*q) for q in(0,.6,1)]+[(x+.17*np.cos(a+.25)*q,y+.17*np.sin(a+.25)*q) for q in(1,.6,0)],.010) for a in np.arange(8)*np.pi/4]; ling(x,y,.035,.03)
        for x,y in((.75,.25),(.25,.75)): [spiral(x+.085*np.cos(a),y+.085*np.sin(a),.075,a,1,.011) for a in np.arange(4)*np.pi/2+np.pi/4]
    elif jenis=='spiral':      # lingkaran dan spiral bersambung
        for x in(.0,.5):
            for y in(.0,.5): ling(x+.25,y+.25,.205,.014); spiral(x+.25,y+.25,.165,x*9+y*5,1 if x==y else -1,.013); gar([(x+.25+.205,y+.25),(x+.75-.205,y+.25)],.014); gar([(x+.25,y+.25+.205),(x+.25,y+.75-.205)],.014)
    elif jenis=='belah': [gar([(i/4-.5,0),(i/4+.5,1)],.02) for i in range(8)]; [gar([(i/4+.5,0),(i/4-.5,1)],.02) for i in range(8)]
    px=np.asarray(im.resize((w,w),Image.LANCZOS)).astype(float); g=np.random.default_rng(seed).normal(0,4,(w,w,1)); yy,xx=np.mgrid[:w,:w]; px=px+g+4*(((xx//3+yy//3)%2)*2-1)[...,None]; Image.fromarray(np.clip(px,0,255).astype('u1')).save(AS(Z)+f,quality=88); return f
def permata(K,nm_emas,nm_batu,p,n,r=.006,kotak_=False,h=.004,atas=(0,1.,0)):      # batu dalam bingkai emas di titik p dengan arah keluar n
    n=u_(np.asarray(n,float)); u=u_(np.cross(atas,n)); v=np.cross(n,u); rx,ry=(r if np.ndim(r) else (r,r)); a=np.linspace(0,2*np.pi,29)[:-1]; e=(lambda c:np.sign(c)*np.abs(c)**.28) if kotak_ else (lambda c:c); G=lambda k,z:np.asarray(p,float)+n*z+(rx*k*e(np.cos(a)))[:,None]*u+(ry*k*e(np.sin(a)))[:,None]*v
    K.pipa(nm_emas,G(1.,h*.35),min(rx,ry)*.20,True,ns=6); S=np.stack([G(.92,0),G(.86,h*.6),G(.62,h*.95),G(.02,h*1.05)]); S=np.concatenate([S,S[:,:1]],1); m=kisi(S); ok=(m[1]@n).sum()>0; K.tambah(nm_batu,m if ok else (m[0],-m[1],m[2][:,::-1]))
def _sabuk_permata(s,nm,emas,batu,y=-.500,w=.030,n=22,tebal=.0042):      # sabuk emas dengan batu persegi dan bulat bergantian
    s.sabuk(nm,emas,y=y,w=w,tebal=tebal,ujung=0); [s.K.pipa(f'{nm}__{emas}',s.Sb(np.linspace(0,2*np.pi,145)[:-1],v,tebal+.0006),.0024,True,ns=6) for v in(-.92,.92)]
    for i in range(n): t=2*np.pi*i/n; p=s.Sb(t,0.,tebal); k=i%2; permata(s.K,f'{nm}__{emas}',f'{nm}__{batu[i%len(batu)]}',p,s.luar(p),r=(w*.56,w*.62) if k else w*.50,kotak_=bool(k))
    return s
Zirah.sabuk_permata=_sabuk_permata
def _bulatan(s,nama,warna,dalam,bahu=.075,bawah=.065,yb=-.960,xb=.115,ys=-.215,xs=.118):      # bundaran tenun di bahu dan di dekat kelim tunik akhir
    for c,r in(((xs,ys),bahu),((xb,yb),bawah)):
        if not r: continue
        s.hias_kain(nama,warna,lingkar(c,r),bagi=1); q=f"{nama.split('__')[0]}__{warna}"; L=[(.80,.70),(.52,.44)]
        for a,b in L: s.hias_kain(nama,dalam,lingkar(c,r*a),lambda P,c=c,b=b,r=r:np.hypot(np.abs(P[:,0])-c[0],P[:,1]-c[1])-r*b,o=.0016,bagi=1)
        for k in range(4): an=k*np.pi/4; s.hias_kain(nama,dalam,lingkar(c,r*.44),lambda P,c=c,an=an,r=r:r*.040-np.abs((np.abs(P[:,0])-c[0])*np.sin(an)-(P[:,1]-c[1])*np.cos(an)),o=.0016,bagi=2)
    return s
Zirah.bulatan=_bulatan
def bros_silang(K,nm,p,n,arah,sk=1.):      # bros busur silang: tiga kenop, busur, kaki ke arah `arah`
    n=u_(np.asarray(n,float)); a=u_(np.asarray(arah,float)-n*(np.asarray(arah,float)@n)); u=np.cross(n,a); G=lambda x,y,z:np.asarray(p,float)+sk*(u*x+a*y+n*z); K.pipa(nm,np.array([G(-.022,0,.004),G(.022,0,.004)]),.0034*sk,ns=10); [K.bola(nm,G(x,y,.004),.0062*sk,(1,1,1),2) for x,y in((-.027,0),(.027,0),(0,-.010))]
    K.pipa(nm,np.array([G(0,-.004,.005),G(0,.008,.016),G(0,.020,.015),G(0,.030,.005)]),np.array([.0038,.0042,.0042,.0036])*sk,ns=10); K.pipa(nm,np.array([G(0,.028,.004),G(0,.058,.004)]),.0044*sk,ns=8); [K.bola(nm,G(x,.034+.007*i,.006),.0021*sk,(1,1,1),1) for i in range(4) for x in(-.0035,.0035)]
def viktoria(T,nm,y,sk=1.,muka_=(0,0,1.)):      # dewi kemenangan kecil bersayap dengan karangan daun dan pelepah
    f=u_(np.asarray(muka_,float)); x=np.cross([0,1.,0],f); G=lambda a,b,c=0.:np.array([0,y,0])+sk*(a*x+np.array([0,b,0])+c*f); R=np.stack([x,[0,1.,0],f],1); q=Kaku(); balok(q,nm,np.array([0,.02,.10,.155,.175,.20,.235,.255,.262]),np.array([.052,.045,.036,.030,.026,.031,.036,.020,.011]),np.array([.040,.036,.029,.023,.020,.024,.024,.015,.010]),2.,nn=18)
    [q.pipa(nm,np.array([[.046*np.cos(a),.004,.036*np.sin(a)],[.032*np.cos(a),.10,.025*np.sin(a)],[.024*np.cos(a),.17,.018*np.sin(a)]]),np.array([.0052,.0038,.0015]),ns=5) for a in np.linspace(.2,np.pi-.2,7)]; q.pipa(nm,np.array([[0,.258,0],[0,.276,0]]),.0085,ns=8); q.bola(nm,[0,.290,.002],.0165,(.88,1.1,1),2); q.bola(nm,[0,.302,-.010],.0110,(1,.9,1),2); q.bola(nm,[0,.316,-.006],.0065,(1,1,1),1)
    q.pipa(nm,np.array([[.032,.238,0],[.058,.222,.030],[.070,.250,.068]]),np.array([.0095,.0080,.0055]),ns=8); q.pipa(nm,np.array([[-.032,.238,0],[-.058,.205,.006],[-.046,.172,.030]]),np.array([.0095,.0080,.0055]),ns=8); a=np.linspace(0,2*np.pi,25)[:-1]; q.pipa(nm,np.stack([.070+.030*np.cos(a),.268+.030*np.sin(a),.074+0*a],1),.0062+.0022*np.cos(a*8),True,ns=6); q.pipa(nm,np.array([[-.046,.150,.032],[-.056,.24,.020],[-.082,.325,.002]]),np.array([.0030,.0100,.0012]),ns=6)
    for sg in(1,-1):
        for i in range(6): e=np.linspace(0,1,6); q.pipa(nm,np.stack([sg*(.012+(.055+.010*i)*np.sin(e*1.5)),.225+(.115-.026*i)*e+.03*np.sin(e*3),-.022-.030*e],1),np.array([.0060,.0085,.0085,.0075,.0055,.0012]),ns=6)
    for n_,m in q.hasil().items(): T.tambah(n_,(np.asarray(m[0])@R.T*sk+[0,y,0],np.asarray(m[1])@R.T)+tuple(m[2:]))
def kalung_batang(Z,nm,bahan,y=-.150,r=.0052,condong=.030,celah=14.,pilin=.0012,kenop=.0088,o=.0010):      # kalung batang logam yang duduk di atas pakaian
    U=np.minimum(Z.B,.2); a=np.linspace(W(celah),2*np.pi-W(celah),121); Y=y-condong*np.cos(a); d=np.stack([np.sin(a),0*a,np.cos(a)],-1); R=np.max([radius(U,Z.lo,Z.h,np.stack([0*a,Y+k*r,0*a-.012],-1),d,.24) for k in(-.9,0,.9)],0); R=N.gaussian_filter1d(N.maximum_filter1d(R,5,mode='nearest'),3,mode='nearest')+r+o; c=np.stack([R*np.sin(a),Y,-.012+R*np.cos(a)],1); Z.K.pipa(f'{nm}__{bahan}',c,r+pilin*np.sin(a*46),ns=10); [Z.K.bola(f'{nm}__{bahan}',c[i],kenop,(1,1,1),2) for i in(0,-1)]; return c
def huruf(K,nm,F,teks,x0,y0,h,r=.0007,sela=.28):      # tulisan dari garis di permukaan F(x,y)
    B={'A':[[(0,0),(.5,1),(1,0)],[(.2,.4),(.8,.4)]],'B':[[(0,0),(0,1),(.8,.9),(.8,.6),(0,.5),(.9,.4),(.9,.1),(0,0)]],'E':[[(1,0),(0,0),(0,1),(1,1)],[(0,.5),(.8,.5)]],'I':[[(.5,0),(.5,1)]],'L':[[(0,1),(0,0),(1,0)]],'S':[[(1,.9),(.5,1),(0,.8),(.1,.6),(.9,.4),(1,.2),(.5,0),(0,.1)]],'T':[[(0,1),(1,1)],[(.5,1),(.5,0)]],'V':[[(0,1),(.5,0),(1,1)]]}; x=x0
    for c in teks:
        w=h*(.30 if c=='I' else .62)
        if c in B: [K.pipa(nm,F(x+np.array([a for a,_ in q])*w,y0+np.array([b for _,b in q])*h),r,ns=4) for q in B[c]]
        x+=w+h*sela
    return x
BAHAN.update(bulu_topi=BAHAN.get('bulu_topi',_p('#4a3526',0,1.)))
def gelang_tangan(Z,nm,bahan,s=None,r=.0032,sisi=-1,batu=None,lebar=0.):      # gelang di pergelangan; s = jarak dari bahu menyusuri lengan
    s=ALL-.022 if s is None else s; f,_=Z.jalan_lengan(); c=f(s); t=u_(f(s,1)); u=u_(np.array([.2,1.,0])-t*(t@np.array([.2,1.,0]))); v=np.cross(t,u); a=np.linspace(0,2*np.pi,49)[:-1]; d=np.cos(a)[:,None]*u+np.sin(a)[:,None]*v; m=np.array([sisi,1,1.]); K2=Kaku()
    for o in((-lebar,0,lebar) if lebar else (0,)): R=radius(np.minimum(Z.L,.2),Z.lo,Z.h,np.broadcast_to((c+t*o)*m,d.shape).copy(),d*m,.09); R=N.gaussian_filter1d(N.maximum_filter1d(R,5,mode='wrap'),2,mode='wrap')+r*.9; P_=(c+t*o+d*R[:,None])*m; K2.pipa(f'{nm}__{bahan}',P_,r*(1.25 if o==0 and lebar else 1),True,ns=8)
    if batu:
        for i in range(0,48,8): permata(K2,f'{nm}__{bahan}',f'{nm}__{batu}',(c+d[i]*(R[i]+r*.8))*m,d[i]*m,r=.0042,h=.0024)
    Z.pasang_lentur(K2,cerminkan=False); return Z
def cincin_jari(Z,nm,bahan,ke=2,sisi=1,t0=.086,r=.0013,batu=None):      # cincin di pangkal jari; ke: 0 telunjuk .. 3 kelingking
    """irisan bidang dengan kulit tangan, dipisah menjadi lingkar tiap jari lewat segitiga yang bersebelahan"""
    from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
    V=[];F_=[];o=0
    for m in MANEKIN.values(): v=np.asarray(m[0],float); V.append(v); F_.append(np.asarray(m[2]).reshape(-1,3)+o); o+=len(v)
    V=np.concatenate(V); F_=np.concatenate(F_); _,i0,inv=np.unique(np.round(V,5),axis=0,return_index=True,return_inverse=True); V=V[i0]*[sisi,1,1]; F_=inv.reshape(-1)[F_]; t=(V-HD)@AF2; dk=np.linalg.norm(V-HD-np.outer(t,AF2),axis=1)<.075; F_=F_[dk[F_].all(1)]; best=None
    for x in(t0,t0-.005,t0+.005,t0-.010,t0+.010,t0-.015,t0+.015,t0+.020):
        E={}; I_=[];J_=[];Q=[]
        for f in F_[((t[F_]>x).sum(1)%3)>0]:
            k=[]
            for a_,b_ in((0,1),(1,2),(2,0)):
                p,q=sorted((f[a_],f[b_]))
                if (t[p]>x)!=(t[q]>x):
                    if (p,q) not in E: E[p,q]=len(Q); Q.append(V[p]+(V[q]-V[p])*(x-t[p])/(t[q]-t[p]))
                    k.append(E[p,q])
            I_.append(k[0]); J_.append(k[1])
        if not Q: continue
        Q=np.array(Q); n,l=connected_components(coo_matrix((np.ones(len(I_)),(I_,J_)),(len(Q),len(Q)))); G=[Q[l==i] for i in range(n)]; G=sorted([q for q in G if len(q)>5 and np.ptp(q,0).max()<.032],key=lambda q:-q[:,2].mean()); print('   jari',round(x,3),[(len(q),np.round(np.ptp(q,0).max()*1e3).tolist()) for q in G])
        if best is None or len(G)>len(best): best=G
        if len(G) in(4,5): break
    G=best; q=G[-4:][ke] if len(G)>=4 else G[min(ke,len(G)-1)]; c=(q.max(0)+q.min(0))/2; D=q-c; D=D-np.outer(D@AF2,AF2); u=u_(np.cross(AF2,[1.,0,0])); v=np.cross(AF2,u); a=np.linspace(0,2*np.pi,25)[:-1]; R=np.linalg.norm(D,axis=1).max()+r*.4; K2=Kaku(); m=np.array([sisi,1,1.]); K2.pipa(f'{nm}__{bahan}',(c+R*(np.cos(a)[:,None]*u+np.sin(a)[:,None]*v))*m,r,True,ns=7); w=v if abs(v[0])>abs(u[0]) else u; w=w*np.sign(w[0]); K2.bola(f'{nm}__{batu or bahan}',(c+w*(R+r*.6))*m,.0038,(1,1,.8),2); Z.pasang_lentur(K2,cerminkan=False); return Z
def ekor_sabuk(Z,nm,bahan,t0,t1,y0,sag=.045,juntai=.0,w=.0100,teb=.0028,logam=None,belah=False,ruang=.005):      # ujung sabuk panjang: melengkung longgar dari sudut t0 ke t1, lalu menjuntai
    T=TabungBadan(np.minimum(Z.B,.2),Z.lo,Z.h,Z.CZ,y0-sag-max(juntai,.02)-.06,y0+.03,ruang,None,None,halus=(3.,4.)); G=lambda t,y,o=0.:(lambda r:np.stack([r*np.sin(t),y,T.CZ+r*np.cos(t)],-1))(T.r(t,y)+o)
    e=np.linspace(0,1,41); t=W(t0+(t1-t0)*e); y=y0-sag*4*e*(1-e); C=G(t,y); n_=u_(T.luar(C)); tg=u_(np.gradient(C,axis=0)); Z.K.isi(f'{nm}__{bahan}',[Sj.pita(C,np.cross(tg,n_),teb,w)])
    if juntai:
        for k in((1,-1) if belah else (0,)):
            e=np.linspace(0,1,21); yy=y0+.004-juntai*e; tt=W(t1)+k*np.clip(e*3-.4,0,1)*w*.75/.16; C=G(tt,yy,teb*.9); n_=u_(T.luar(C)); tg=u_(np.gradient(C,axis=0)); Z.K.isi(f'{nm}__{bahan}',[Sj.pita(C,np.cross(tg,n_),teb,w*(.62 if k else 1))])
            if logam: p=C[-1]; q=n_[-1]; u=u_(np.cross([0,1.,0],q)); [Z.K.pipa(f'{nm}__{logam}',np.array([p+[0,.006,0],p+u*a*.55+np.array([0,-.010+b*.3,0]),p+u*a+np.array([0,-.020+b,0])])+q*.001,np.array([.0030,.0058,.0010]),ns=7) for a,b in((.011,.006),(-.011,.006),(0.,-.012))]
    return T
def titik_tali(Z,awalan,y):      # titik tengah tali di dada pada ketinggian y, dan arah keluarnya
    V=np.concatenate([np.asarray(m[0]) for n,m in Z.K.hasil().items() if n.startswith(awalan)]); k=(np.abs(V[:,1]-y)<.022)&(V[:,2]>.02); Q=V[k]; x=Q[:,0].mean(); F=Z.muka_badan(1); q=F(np.array([x-.01,x+.01,x,x]),np.array([y,y,y-.01,y+.01]),0.); n_=u_(np.cross(q[1]-q[0],q[3]-q[2])); R=Q[np.hypot(Q[:,0]-x,Q[:,1]-y)<.016]; R=R if len(R) else Q; c=np.array([x,y,0.]); c[2]=((R-c)@n_).max()/max(n_[2],.3); return c,n_
def cakram_di(K,nm,p,n,r,profil=None,ns=32):      # cakram logam di titik p menghadap n
    n=u_(np.asarray(n,float)); u=u_(np.cross([0,1.,0],n)); pr=profil or ((-.002,.0),(0.,1.),(.0035,1.),(.0045,.86),(.0028,.78),(.0028,.34),(.0060,.26),(.0072,.0)); bubut(K,nm,[a for a,_ in pr],[max(b*r,.0002) for _,b in pr],ns,R=np.stack([u,n,np.cross(u,n)],1),T=p)
def topeng_terbuka(H,bahan,dalam,d,y0=-.142,y1=.060,sudut=88.,k=.5,nm='topeng',nu=181,nv=131,teb=.0016):      # topeng dengan satu lubang: d(t,y)>0 di dalam lubang; hasil M(t,y,o)
    K0=H.K; H.K=Kaku(); M=topeng_wajah(H,bahan,y0=y0,y1=y1,sudut=sudut,k=k,alis=.4,engsel='besi',nm=nm,nu=97,nv=81); H.K=K0; q=f'kabuto_{nm}'; W_=W(sudut); t=np.linspace(-W_,W_,nu); y=np.linspace(y0,y1,nv); A,Y=np.meshgrid(t,y,indexing='ij'); bw=lambda t:y0+.052*(np.abs(t)/W_)**2.4
    def g(U): return np.minimum(-d(U[:,0],U[:,1]),U[:,1]-bw(U[:,0]))
    g.uv=True
    for b_,o,sg in((bahan,teb,1),(dalam,0.,-1)):
        S=M(A,Y,o); m=kisi(S); ok=(np.asarray(m[1]).reshape(S.shape)*np.stack([np.sin(A),0*A,np.cos(A)],-1)).sum()*sg>0; N_=np.asarray(m[1])*(1 if ok else -1); f=np.asarray(m[2]); f=f if ok else f[:,::-1]; V,N2,_,U,F_=_iris_medan(np.asarray(m[0],float),N_,np.zeros((A.size,1)),np.stack([A.ravel(),Y.ravel()],1),f,g); K0.tambah(f'{q}__{b_}',(V,u_(N2),F_))
    e=np.linspace(-W_,W_,61); v=np.linspace(0,1,17); K0.pipa(f'{q}__{bahan}',np.concatenate([M(e,bw(e),teb*.5),M(0*v+W_,bw(W_)+(y1-bw(W_))*v,teb*.5)[1:],M(e[::-1],0*e+y1,teb*.5)[1:],M(0*v-W_,y1+(bw(W_)-y1)*v,teb*.5)[1:-1]]),.0018,True,ns=7); return M
def bros_bahu(Z,kain,nm,sk=1.,x=(-.135,-.095),arah=(.05,.75,-.66),n=(-.20,.70,.68)):      # bros busur silang yang rebah di punggung bahu kanan, menempel pada kain jubah `kain`
    m=Z.J[kain] if kain in Z.J else Z.K.hasil()[kain]; V=np.asarray(m[0]); Nn=np.asarray(m[1]); n=u_(np.asarray(n,float)); k=(V[:,0]>x[0])&(V[:,0]<x[1])&(V[:,1]>-.26)
    if not k.any(): raise ValueError('bros_bahu: kain tidak ada di bahu kanan')
    V,Nn=V[k],Nn[k]; s=V@n; i=int(np.argmax(s)); p=V[i]; a=u_(np.asarray(arah,float)-n*(np.asarray(arah,float)@n)); bros_silang(Z.K,nm,p-a*.030*sk-n*.0035,n,arah,sk=sk); return Z
