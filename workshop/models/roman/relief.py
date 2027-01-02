# Gambar timbul bertokoh untuk zirah, helm, dan pelindung kaki. Dijalankan dari roman/kit.py.
class Kanvas:
    """kanvas tinggi (abu-abu) dengan lapisan warna. Koordinat meter, pusat (0,0), y ke atas. warna(nama) memilih bahan untuk gambar sesudahnya; None = bahan dasar"""
    def __init__(s,W_,H_,px=2600): s.W_,s.H_=W_,H_; s.w,s.h=int(W_*px),int(H_*px); s.px=px; s.im=Image.new('L',(s.w,s.h),0); s.M={}; s.nm=None
    def warna(s,nm=None): s.nm=nm; nm and s.M.setdefault(nm,Image.new('L',(s.w,s.h),0)); return s
    def _t(s,p): return ((p[0]/s.W_+.5)*s.w,(.5-p[1]/s.H_)*s.h)
    def _semua(s,f,v):
        f(ImageDraw.Draw(s.im),v)
        for k,m in s.M.items(): f(ImageDraw.Draw(m),255 if k==s.nm else 0)
    def poli(s,P,v): q=[s._t(p) for p in P]; s._semua(lambda d,c:d.polygon(q,fill=c),v); return s
    def garis(s,P,t,v):
        t=np.atleast_1d(np.asarray(t,float)); t=np.interp(np.linspace(0,1,len(P)),np.linspace(0,1,len(t)),t) if len(t)>1 else np.full(len(P),t[0]); Q=[s._t(p) for p in P]; r=np.maximum(t*s.px/2,.8)
        def f(d,c):
            for i in range(len(Q)-1):
                (x0,y0),(x1,y1)=Q[i],Q[i+1]; L=np.hypot(x1-x0,y1-y0)+1e-6; nx,ny=-(y1-y0)/L,(x1-x0)/L; d.polygon([(x0+nx*r[i],y0+ny*r[i]),(x1+nx*r[i+1],y1+ny*r[i+1]),(x1-nx*r[i+1],y1-ny*r[i+1]),(x0-nx*r[i],y0-ny*r[i])],fill=c)
            for (x,y),a in zip(Q,r): d.ellipse([x-a,y-a,x+a,y+a],fill=c)
        s._semua(f,v); return s
    def bulat(s,c,r,v,ry=None,rot=0.): a=np.linspace(0,2*np.pi,49); ry=ry or r; cr,sr=np.cos(W(rot)),np.sin(W(rot)); return s.poli([(c[0]+r*np.cos(x)*cr-ry*np.sin(x)*sr,c[1]+r*np.cos(x)*sr+ry*np.sin(x)*cr) for x in a],v)
    def tinggi(s,halus=1.6): a=np.asarray(s.im,float)/255.; a=a*(.45+.55*np.minimum(N.distance_transform_edt(a>.05)/(.0030*s.px),1)**.6); a=N.gaussian_filter(a,halus); return lambda x,y:N.map_coordinates(a,[np.clip((.5-np.asarray(y,float)/s.H_)*(s.h-1),0,s.h-1),np.clip((np.asarray(x,float)/s.W_+.5)*(s.w-1),0,s.w-1)],order=1)
    def topeng(s,nm): a=N.gaussian_filter(np.asarray(s.M[nm],float)/255.,.8); return lambda x,y:N.map_coordinates(a,[np.clip((.5-np.asarray(y,float)/s.H_)*(s.h-1),0,s.h-1),np.clip((np.asarray(x,float)/s.W_+.5)*(s.w-1),0,s.w-1)],order=1)
    def orang(s,c,h,balik=1,v=150,kaki=((-.07,.0),(.09,.0)),lutut=None,kanan=((.15,.60),(.22,.50)),kiri=((-.15,.60),(-.20,.48)),rok=.36,lebar=.10,kepala=(.0,.0),miring=0.,baju=None,kain=None,helm=False,janggut=False,jubah=None,sayap=None,rambut=True,duduk=False):
        """tokoh kecil berdiri setinggi h (meter), telapak di c. Semua titik dalam satuan tinggi badan: (x ke arah hadap, y). kanan/kiri: siku lalu tangan; baju, kain: nama lapisan warna"""
        g=lambda p:(c[0]+(p[0]+miring*p[1])*h*balik,c[1]+p[1]*h); G=lambda P:[g(p) for p in P]; w0=s.nm; t=lambda x:x*h; bd=lambda b:s.warna(b if b else w0)
        pg=(.0,.50); bh=(.0,.80)
        if sayap:
            for k,(a,b) in enumerate(sayap): bd(None); [s.garis(G([(-.03,.74),(a*(.55+.05*i),.74+(b-.74)*(.6-.02*i)),(a*(1-.07*i),b-.085*i)]),[t(.05),t(.06),t(.022)],v-35+6*i) for i in range(6)]
        if jubah: bd(kain); s.poli(G(jubah),v-55); [s.garis(G([jubah[0],tuple(np.array(jubah[len(jubah)//2])*q+np.array(jubah[len(jubah)//2-1])*(1-q))]),t(.010),v-85) for q in(.2,.5,.8)]
        bd(None); ks=[kiri]; [s.garis(G([(-.075,.775)]+list(A)),[t(.060),t(.050),t(.036)],v-15) for A in ks]
        lt=lutut or [((a[0]+pg[0])/2+.035,.27+a[1]*.5) for a in kaki]
        for a,l in zip(kaki,lt): s.garis(G([(pg[0]+.02*np.sign(a[0]-.01),.49),l,(a[0],a[1]+.035)]),[t(.090),t(.064),t(.040)],v-8); s.garis(G([(a[0],a[1]+.02),(a[0]+.065,a[1]+.014)]),t(.032),v-8)
        bd(baju); s.poli(G([(-.125,.80),(-.05,.825),(.05,.825),(.125,.80),(.105,.66),(.085,.55),(.10,.47),(-.10,.47),(-.085,.55),(-.105,.66)]),v)
        if rok is not None: s.poli(G([(-.090,.52),(.090,.52),(lebar+.05,rok),(-lebar-.05,rok)]),v+12); [s.garis(G([(x*.7,.50),(x*1.35,rok+.01)]),t(.008),v-30) for x in np.linspace(-.095,.095,6)]
        bd(None); s.garis(G([(0,.80),(kepala[0],.88+kepala[1])]),t(.055),v); k=(kepala[0]+.005,.925+kepala[1]); s.bulat(g(k),t(.058),v+35,t(.070)); s.garis(G([(k[0]+.045,k[1]+.012),(k[0]+.072,k[1]-.012)]),t(.018),v+35)
        if janggut: s.bulat(g((k[0]+.030,k[1]-.050)),t(.036),v+20,t(.040))
        if helm: bd(helm if isinstance(helm,str) else None); s.bulat(g((k[0]-.008,k[1]+.030)),t(.066),v+50,t(.050)); s.garis(G([(k[0]+.03,k[1]+.10),(k[0]-.03,k[1]+.11),(k[0]-.085,k[1]+.06),(k[0]-.11,k[1]-.03)]),[t(.02),t(.035),t(.035),t(.012)],v+30)
        elif rambut: s.bulat(g((k[0]-.018,k[1]+.018)),t(.058),v+20,t(.060))
        bd(None); s.garis(G([(.085,.775)]+list(kanan)),[t(.062),t(.050),t(.036)],v+25); s.bulat(g(kanan[-1]),t(.026),v+30); s.warna(w0); return g
def relief_warna(K,nm,F,KV,bahan,tinggi=.006,n=(140,165),potong=.10,dasar=None,u=None,v=None,geser=(0,0)):
    """menempelkan Kanvas di permukaan F(x,y,o). Lapisan warna memakai bahannya sendiri, sisanya `bahan`. Tepi gambar dipotong tepat di garisnya"""
    h=KV.tinggi(); a=u or (-KV.W_/2,KV.W_/2); b=v or (-KV.H_/2,KV.H_/2); dasar=.0002-potong*tinggi if dasar is None else dasar; U,V=np.meshgrid(np.linspace(*a,n[0]),np.linspace(*b,n[1]),indexing='ij'); S=F(U+geser[0],V+geser[1],dasar+tinggi*h(U,V)); ref=F(U+geser[0],V+geser[1],.01)-F(U+geser[0],V+geser[1],0.); m=kisi(S); s_=1 if (m[1].reshape(S.shape)*ref).sum()>0 else -1
    def g(f): q=lambda P:f(P[:,0],P[:,1]); q.uv=True; return q
    uv=np.stack([U.ravel(),V.ravel()],1); f=np.asarray(m[2]); f=f if s_>0 else f[:,::-1]; P0=S.reshape(-1,3); N0=np.asarray(m[1]).reshape(-1,3)*s_; B0=np.zeros((len(P0),1)); tp={k:KV.topeng(k) for k in KV.M}; ada=g(lambda x,y:h(x,y)-potong)
    def taruh(nama,syarat):
        r=(P0,N0,B0,uv,f)
        for q in [ada]+syarat:
            if len(r[4]): r=_iris_medan(*r,q)
        len(r[4]) and K.tambah(nama,(r[0],u_(r[1]),r[4]))
    taruh(f'{nm}__{bahan}',[g(lambda x,y,t=t:.5-t(x,y)) for t in tp.values()])
    for k,t in tp.items(): taruh(f'{nm}__{k}',[g(lambda x,y,t=t:t(x,y)-.5)]+[g(lambda x,y,t=t2:.5-t(x,y)) for k2,t2 in list(tp.items())[:list(tp).index(k)]])
def muka_jala(Z,nama,h=.0022,halus=1.6):
    """F(x,y,o) di muka depan bagian yang sudah jadi (misalnya zirah berotot), langsung dari jalanya, bukan dari medan kasar"""
    M=[m for n,m in {**Z.K.hasil(),**Z.J}.items() if n==nama]; P=[]
    for m in M:
        V=np.asarray(m[0]); f=np.asarray(m[2]).reshape(-1,3); nz=np.cross(V[f[:,1]]-V[f[:,0]],V[f[:,2]]-V[f[:,0]]); f=f[(V[f].mean(1)[:,2]>Z.CZ+.02)]; k=int(np.ceil(.004/h*1.5))+2; w=np.array([(i/k,j/k,1-(i+j)/k) for i in range(k+1) for j in range(k+1-i)]); P.append((V[f][:,None]*w[None,:,:,None]).sum(2).reshape(-1,3))
    P=np.concatenate(P); x0,y0=P[:,0].min(),P[:,1].min(); ij=np.round((P[:,:2]-[x0,y0])/h).astype(int); A=np.full(ij.max(0)+1,-9.); np.maximum.at(A,(ij[:,0],ij[:,1]),P[:,2]); k=A<-5; A=A[tuple(N.distance_transform_edt(k,return_distances=False,return_indices=True))]; A=N.gaussian_filter(N.median_filter(A,5),halus); G=RG((x0+h*np.arange(A.shape[0]),y0+h*np.arange(A.shape[1])),A,bounds_error=False,fill_value=None)
    gx,gy=np.gradient(N.gaussian_filter(A,2.),h); nn=u_(np.stack([-gx,-gy,0*gx+1],-1)); Gn=RG((x0+h*np.arange(A.shape[0]),y0+h*np.arange(A.shape[1])),nn,bounds_error=False,fill_value=None); lo=np.array([x0,y0]); hi=lo+h*(np.array(A.shape)-1)
    def F(x,y,o=0.): x,y,o=np.broadcast_arrays(np.asarray(x,float),np.asarray(y,float),np.asarray(o,float)); q=np.stack([np.clip(x,lo[0],hi[0]),np.clip(y,lo[1],hi[1])],-1); return np.stack([x,y,G(q).reshape(x.shape)],-1)+Gn(q).reshape(x.shape+(3,))*o[...,None]
    return F
def sulur(KV,c,L,arah=1,v=120,t=.0045,n=3,naik=.02,daun=True):      # sulur akantus bergelung mendatar mulai dari c sepanjang L ke arah kiri (-1) atau kanan (1)
    e=np.linspace(0,1,40); P=np.stack([c[0]+arah*L*e,c[1]+naik*np.sin(e*n*np.pi)*(1-.25*e)],1); KV.garis(P,t*np.interp(e,[0,1],[1.2,.6]),v)
    for i in range(n):
        q=(i+.5)/n; p=np.array([c[0]+arah*L*q,c[1]+naik*np.sin(q*n*np.pi)*(1-.25*q)]); s_=np.sign(np.sin(q*n*np.pi)); a=np.linspace(0,4.4,20); r=naik*.62*(1-a/5.6); KV.garis(np.stack([p[0]+arah*(r*np.sin(a)),p[1]-s_*(naik*.62-r*np.cos(a))],1),t*.8,v+20); KV.bulat(p-[0,s_*naik*.62],t*1.3,v+60)
        if daun: [KV.garis([p,p+np.array([arah*.012*z,s_*.014])],[t*1.8,t*.3],v+30) for z in(-1,0,1)]
def kuda_(KV,c,h,balik=1,v=150,lari=True,leher=1.):      # kuda tampak samping setinggi h di pundak; c = titik tanah di tengah
    g=lambda P:[(c[0]+x*h*balik,c[1]+y*h) for x,y in P]; KV.bulat(g([(0,.78)])[0],.34*h,v,.20*h); KV.bulat(g([(.26,.82)])[0],.19*h,v,.21*h); KV.bulat(g([(-.27,.80)])[0],.20*h,v,.21*h); KV.garis(g([(.30,.90),(.46,1.16*leher),(.52,1.30*leher)]),[.24*h,.17*h,.12*h],v+15); KV.garis(g([(.50,1.30*leher),(.72,1.14*leher)]),[.13*h,.075*h],v+30); KV.garis(g([(.26,.98),(.38,1.24*leher),(.46,1.38*leher)]),[.03*h,.06*h,.03*h],v+45)
    K_=[((.28,.66),(.52,.50),(.60,.22)),((.22,.64),(.40,.36),(.30,.10)),((-.28,.66),(-.42,.34),(-.66,.14)),((-.24,.64),(-.28,.30),(-.48,.02))] if lari else [((.26,.66),(.28,.34),(.27,.02)),((.20,.66),(.34,.42),(.24,.26)),((-.28,.66),(-.36,.36),(-.30,.02)),((-.20,.66),(-.24,.34),(-.18,.02))]
    [KV.garis(g(P),[.12*h,.065*h,.045*h],v-10) for P in K_]; KV.garis(g([(-.44,.88),(-.60,.80),(-.66,.50)]),[.05*h,.09*h,.03*h],v+15)
def grifin_(KV,c,h,balik=1,v=150):
    g=lambda P:[(c[0]+x*h*balik,c[1]+y*h) for x,y in P]; KV.bulat(g([(0,.42)])[0],.42*h,v,.20*h); [KV.garis(g(P),[.14*h,.07*h,.05*h],v-10) for P in([(.25,.34),(.34,.18),(.30,.02)],[(.30,.36),(.52,.30),(.58,.14)],[(-.28,.34),(-.40,.18),(-.30,.02)],[(-.22,.34),(-.24,.16),(-.14,.02)])]; KV.garis(g([(.30,.50),(.40,.74),(.38,.90)]),[.24*h,.16*h,.13*h],v+15); KV.garis(g([(.40,.90),(.56,.88),(.58,.78)]),[.13*h,.07*h,.02*h],v+35); KV.garis(g([(.34,.96),(.30,1.08)]),[.05*h,.01*h],v+20)
    [KV.garis(g([(.10,.52),(-.04-.05*i,.86-.05*i),(-.30-.06*i,1.10-.12*i)]),[.08*h,.08*h,.03*h],v+10+8*i) for i in range(5)]; KV.garis(g([(-.40,.46),(-.62,.56),(-.56,.78),(-.68,.86)]),[.05*h,.04*h,.04*h,.06*h],v)
def elang_(KV,c,h,v=170,tutup=False):      # elang dari depan dengan sayap terkembang
    g=lambda P:[(c[0]+x*h,c[1]+y*h) for x,y in P]; KV.bulat(g([(0,.42)])[0],.15*h,v,.26*h); KV.bulat(g([(.01,.78)])[0],.085*h,v+30); KV.garis(g([(.06,.79),(.14,.74)]),[.05*h,.01*h],v+40); KV.garis(g([(0,.2),(0,.0)]),[.16*h,.24*h],v-20); [KV.garis(g([(sg*.10,.60),(sg*(.34+.03*i),.72-.05*i),(sg*(.52-.02*i),.56-.13*i)]),[.10*h,.10*h,.03*h],v-10+6*i) for sg in(1,-1) for i in range(5)]
