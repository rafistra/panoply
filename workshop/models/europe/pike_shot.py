# Alat tambahan untuk kelompok pike_shot (tercio, reiter, ironside, gustavadolf, sapeur): celana gembung, kaus kaki dan pita lutut, bot bermanset lipat dan taji, kerah ruff, kerah renda,
# kumis dan janggut runcing, topi lebar berbulu, hulu rapier, pistol kunci roda, lempeng bergaris hitam putih, tasset berbilah, dan helm abad ke-16 dan ke-17.
# Dipakai dari workshop/models/<id>/build.py dengan exec; baris pertama berkas ini menjalankan kit Yunani. Semua ukuran dalam meter.
exec(compile(open('/home/claude/zirah/bengkel/greek/kit.py').read(),'greek/kit.py','exec'))
from scipy.interpolate import RegularGridInterpolator as RG
_bc=lambda *a:np.broadcast_arrays(*[np.asarray(x,float) for x in a])
@contextlib.contextmanager
def belang(awalan,jalur,bahan,teb=.0006):      # selama blok ini, tiap lembar yang namanya berawalan `awalan` mendapat pita tipis `bahan` di kolom jalur [(u0,u1)], u = 0..1 menyeberangi lembar
    asli=Kaku.lembar
    def baru(s,nm,S,us,vs,off=0.,t=.002,rujuk=None,**k):
        asli(s,nm,S,us,vs,off,t,rujuk,**k)
        if nm.startswith(awalan) and not nm.endswith(bahan):
            for a,b in jalur: w=us[0]+(us[-1]-us[0])*np.linspace(a,b,max(3,int(abs(b-a)*len(us))+2)); asli(s,f"{nm.split('__')[0]}__{bahan}",S,w,vs,off+t-.0001,teb,rujuk)
    Kaku.lembar=baru
    try: yield
    finally: Kaku.lembar=asli
def tungkai_lebar(Z,y0,y1,lebih=.004,rmaks=.215,halus=(4,3)):      # seperti Z.tungkai, tetapi untuk celana gembung: jari-jari boleh besar, dan kaki sebelah tidak ikut terhitung
    t=lambda y:np.array([np.interp(y,[yA,yK,yH],[J[k][0] for k in('ankle','knee','upper-leg')]),y,np.interp(y,[yA,yK,yH],[J[k][2] for k in('ankle','knee','upper-leg')])]); a,b=t(y0),t(y1); f,u,v=sumbu_anggota(a,b,[.10,0,1.]); U=np.minimum(Z.B,.2); U=np.where((Z.lo[0]+Z.h*np.arange(U.shape[0]))[:,None,None]<.002,.2,U); return TabungAnggota(U,Z.lo,Z.h,a,f,u,v,0.,float(np.linalg.norm(b-a)),lebih,halus=halus,rmaks=rmaks),float(np.linalg.norm(b-a))
def ringankan(Z,aturan):
    """kurangi segitiga menjelang Z.selesai. aturan = [(regex nama jala, bagian yang disisakan)]; lekuk tajam tetap tajam karena normal tiap sudut diambil dari titik asal terdekat yang paling searah dengan bidangnya"""
    import fast_simplification as fs, re as re_
    def satu(m,sisa):
        V0,N0,F0=np.asarray(m[0],float),np.asarray(m[1],float),np.asarray(m[2]).reshape(-1,3); u,g=np.unique(np.round(V0,5),axis=0,return_inverse=True); g=g.ravel(); f=g[F0]; f=f[(f[:,0]!=f[:,1])&(f[:,1]!=f[:,2])&(f[:,0]!=f[:,2])]
        V,F=fs.simplify(u.astype(np.float32),f.astype(np.int32),target_reduction=1-sisa); V,F=np.asarray(V,float),np.asarray(F); fn=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); ok=np.linalg.norm(fn,axis=1)>1e-12; F,fn=F[ok],u_(fn[ok]); _,I=cKDTree(V0).query(V,8); c=F.ravel(); n=np.repeat(fn,3,0); q=N0[I[c]]; D=np.linalg.norm(V0[I[c]]-V[c][:,None],axis=2); w=np.einsum('ijk,ik->ij',q,n)-D*60; k=w.argmax(1); j=I[c,k]; nn=N0[j]; bd=(nn*n).sum(1)<.2; nn[bd]=n[bd]
        key,idx,inv=np.unique(np.c_[c,np.round(nn*50).astype(int)],axis=0,return_index=True,return_inverse=True); W_=[V[c[idx]],u_(nn[idx]),inv.reshape(-1,3)]
        satu.j=j[idx]; return tuple(W_)+tuple(np.asarray(a)[j[idx]] if a is not None and len(np.asarray(a))==len(V0) else a for a in m[3:])
    a=b=0; H_=Z.K.hasil()
    for nm in list(dict.fromkeys(list(Z.J)+list(H_))):
        r=next((s for p,s in aturan if re_.search(p,nm)),None)
        if r is None: continue
        if nm in Z.J: a+=len(Z.J[nm][2]); Z.J[nm]=satu(Z.J[nm],r); b+=len(Z.J[nm][2])
        if nm in Z.J and isinstance(Z.W.get(nm),np.ndarray): Z.W[nm]=Z.W[nm][satu.j]
        if nm in H_: a+=len(H_[nm][2]); Z.K.Z[nm]=[satu(H_[nm],r)]; b+=len(Z.K.Z[nm][0][2])
    print('  ringankan',a,'->',b); return Z
def satu_muka(Z,pola,langkah=.004):
    """buang sisi dalam pelat yang menghadap badan: tidak pernah terlihat, tetapi memakan separuh segitiga. Tepi, gulungan, dan sisi samping tetap ada, dan bahannya digambar dua sisi"""
    import re as re_
    mm=MANEKIN['manekin']; tr=cKDTree(titik_permukaan(np.asarray(mm[0]),np.asarray(mm[2]),.004)); a=b=0; H_=Z.K.hasil()
    for nm in list(dict.fromkeys(list(Z.J)+list(H_))):
        if not re_.search(pola,nm): continue
        for D in(Z.J,H_):
            if nm not in D: continue
            m=D[nm]; V,F=np.asarray(m[0],float),np.asarray(m[2]).reshape(-1,3); c=V[F].mean(1); n=u_(np.asarray(m[1],float)[F].mean(1)); k=~(tr.query(c-n*langkah)[0]-tr.query(c+n*langkah)[0]>langkah*1.1); u,i=np.unique(F[k],return_inverse=True); q=tuple(np.asarray(x)[u] if x is not None and len(np.asarray(x))==len(V) else x for x in m[:2])+(i.reshape(-1,3),)+tuple(np.asarray(x)[u] if x is not None and len(np.asarray(x))==len(V) else x for x in m[3:]); a+=len(F); b+=len(q[2])
            if D is Z.J:
                w=Z.W.get(nm); Z.J[nm]=q
                if isinstance(w,np.ndarray): Z.W[nm]=w[:len(V)][u]      # bobot tulang ikut dipilih
            else: Z.K.Z[nm]=[q]
        bh=nm.split('__')[1]; Z.BH.setdefault(bh,dict(BAHAN.get(bh,{})))['dua']=True
    print('  satu_muka',a,'->',b); return Z
# ---------------- permukaan leher, bahu, dan dada atas ----------------
def atas_bahu(Z,ytop=-.128,pusat=(0.,-.285,-.022),smaks=.26,halus=(3.,3.5),lengan=True,dagu=.30):
    """P(t,s,o): t sudut dari depan (rad), s jarak menyusuri permukaan mulai dari leher (y=ytop) ke luar dan ke bawah"""
    U=np.minimum(np.minimum(Z.B,Z.L) if lengan else Z.B,.2); j=int((ytop-Z.lo[1])/Z.h); j1=int((-.60-Z.lo[1])/Z.h); U=U[:,j1:j+2].copy(); U[:,-1]=.2; yy_=Z.lo[1]+Z.h*np.arange(j1,j1+U.shape[1]); zz_=Z.lo[2]+Z.h*np.arange(U.shape[2]); thr=lambda z:ytop-.006-dagu*np.clip(z+.02,0,.12); U=np.where(yy_[None,:,None]>thr(zz_)[None,None]+.006,.2,U); lo=Z.lo+[0,j1*Z.h,0]; a=np.linspace(-np.pi,np.pi,145); ph=np.linspace(W(6),W(128),110); A,H_=np.meshgrid(a,ph,indexing='ij'); d=np.stack([np.sin(A)*np.sin(H_),np.cos(H_),np.cos(A)*np.sin(H_)],-1); c=np.array(pusat); R=radius(U,lo,Z.h,np.broadcast_to(c,d.shape),d,.30); R=np.maximum(N.gaussian_filter(R,halus,mode=('wrap','nearest')),R-.001); P_=c+d*R[...,None]; s=np.linspace(0,smaks,70); Q=np.zeros((145,70,3))
    for i in range(145):
        h_=P_[i,:,1]-thr(P_[i,:,2]); k=np.flatnonzero(h_<0); k0=max(k[0],1); e=np.clip(h_[k0-1]/max(h_[k0-1]-h_[k0],1e-6),0,1); p=np.vstack([P_[i,k0-1]*(1-e)+P_[i,k0]*e,P_[i,k0:]]); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; Q[i]=np.stack([np.interp(s,L,p[:,m]) for m in range(3)],1)
    Q[0]=Q[-1]=(Q[0]+Q[-1])/2; Q=np.concatenate([Q[:-1]]*3); Q=N.gaussian_filter1d(Q,1.6,axis=0)[144:289]; n=u_(np.cross(np.gradient(Q,axis=0),np.gradient(Q,axis=1))); n=n*np.sign((n*(Q-c)).sum(-1,keepdims=True)); n=u_(N.gaussian_filter(n,(1.5,1.5,0),mode='nearest')); fq,fn=RG((a,s),Q),RG((a,s),n)
    def P(t,s_,o=0.): t,s_,o=_bc(t,s_,o); q=np.stack([np.mod(t+np.pi,2*np.pi)-np.pi,np.clip(s_,0,smaks)],-1).reshape(-1,2); return fq(q).reshape(t.shape+(3,))+fn(q).reshape(t.shape+(3,))*o[...,None]
    P.c=c; return P
def kerah_jatuh(Z,nm,bahan,lebar=lambda t:.075+.030*np.clip(np.cos(t),0,1)**2,celah=(2.,9.),tegak=.014,o=.0042,teb=.0014,renda=None,lb_renda=.022,n=34,ytop=-.128,r=.00075,tali=None,gelombang=.0012):
    """kerah jatuh dari linen di atas pakaian luar; renda = bahan renda timbul berlubang di tepinya; celah = setengah bukaan depan (derajat) di leher dan di tepi"""
    P=atas_bahu(Z,ytop); K=Kaku(); tt=lambda u,v:np.pi+u*(np.pi-W(celah[0]+(celah[1]-celah[0])*np.clip(v,0,1.4)))
    def F(u,v,off=0.): u,v,off=_bc(u,v,off); t=tt(u,v); s=lebar(t)*np.maximum(v,0); p=P(t,s,o+off+.0050*np.exp(-s/.012)+gelombang*np.sin(t*11)*np.clip(v,0,1)); p[...,1]+=tegak*np.clip(1-s/.018,0,1)**2; return p
    lu=lambda Q:Q-(P.c+[0,-.02,0]); u=np.linspace(-1,1,121); v=np.linspace(0,1,15); K.lembar(f'{nm}__{bahan}',F,u,v,0.,teb,lu); K.lembar(f'{nm}__{bahan}',lambda a,b:(lambda q:np.stack([q[...,0]*(1-.10*b),q[...,1]-.020*b,(q[...,2]-P.c[2])*(1-.10*b)+P.c[2]],-1))(F(a,0*np.asarray(a))) if False else F(a,0*np.asarray(b)*0)+np.stack([0*np.asarray(a)*np.asarray(b),-.016*np.asarray(b)+0*np.asarray(a),0*np.asarray(a)*np.asarray(b)],-1),u,np.linspace(0,1,3),-.0012,.0010,lu)
    if renda:
        kn=f'{nm}__{renda}'; e1=F(u,0*u+1.,teb*.5); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(e1,axis=0),axis=1))]; lb=L[-1]/n
        def D(x,y): x,y=_bc(x,y); uu=np.interp(x,L,u); return F(uu,1+y/np.maximum(lebar(tt(uu,1.)),.03),teb*.5)      # x di sepanjang tepi, y ke luar
        K.pipa(kn,D(np.linspace(0,L[-1],200),0*np.linspace(0,1,200)+.0006),r*1.2,ns=4); K.pipa(kn,D(np.linspace(0,L[-1],200),0*np.linspace(0,1,200)+.0050),r,ns=3)
        for i in range(n):
            x0=(i+.5)*lb; q=np.linspace(0,np.pi,15); w=lb*.49; K.pipa(kn,D(x0-w*np.cos(q),.0050+(lb_renda-.005)*np.sin(q)**.8),r*1.35,ns=4); K.pipa(kn,D(x0-w*.72*np.cos(q),.0050+(lb_renda-.009)*np.sin(q)**.8),r,ns=3); a=np.linspace(0,2*np.pi,11)[:-1]; K.pipa(kn,D(x0+.0034*np.cos(a),.0050+lb_renda*.30+.0034*np.sin(a)),r,True,ns=3)
            for b in(.35,.95,1.57,2.19,2.79): K.pipa(kn,D(x0-np.array([.0034,w])*np.cos(b),.0050+np.array([lb_renda*.30*1.+.0034*np.sin(b),(lb_renda-.006)*np.sin(b)**.8])),r,ns=3)
            for b in(.5,1.15,1.99,2.64): K.bola(kn,D(x0-w*np.cos(b),.0050+(lb_renda-.005)*np.sin(b)**.8+.0008),r*1.9,(1,1,1),0)
            for s_ in(1,-1): K.pipa(kn,D(np.array([x0-w,x0+w])[::s_],np.array([.0008,.0050])),r,ns=3)
    if tali:      # tali kecil bersimpul di leher, ujungnya berumbai
        p0=(F(-1.,0.)+F(1.,0.))/2+[0,-.004,.004]
        for sg in(1,-1): e=np.linspace(0,1,12); z=Z._titik_dada(sg*.012,-.215)[2]; K.pipa(f'{nm}__{tali}',np.stack([sg*(.003+.012*e),p0[1]-.075*e,np.maximum(p0[2]+(z+.010-p0[2])*e**.7,0)],1),.0013,ns=5); K.bola(f'{nm}__{tali}',[sg*.015,p0[1]-.078,z+.011],.0042,(1,1.5,1),1)
    for n_,m in K.hasil().items(): Z.K.tambah(n_,m)
    Z.W[nm]='tudung'; return F
from scipy.interpolate import RegularGridInterpolator as _RG
def pita_leher(Z,nm,bahan,y=-.119,w=.0120,turun=.008,teb=.0032,o=.0010,cz=-.022,lipat=3):
    """pita kain yang melilit leher penuh satu putaran (kravat, stock). turun = bagian depan lebih rendah; lipat = jumlah lipatan mendatar"""
    U=np.minimum(Z.B,.2); a=np.linspace(-np.pi,np.pi,97); d=np.stack([np.sin(a),0*a,np.cos(a)],-1); yc=y-turun*.5*(1+np.cos(a)); h=np.linspace(-1,1,5)
    R=np.array([radius(U,Z.lo,Z.h,np.stack([0*a,yc+w*q,0*a+cz],-1),d,.11) for q in h]); R=N.gaussian_filter1d(R[:,:-1],2.5,axis=1,mode='wrap'); R=np.c_[R,R[:,:1]]; R=np.minimum(R,R[:1]+.0035*(h[:,None]+1)*0+.004); R=N.gaussian_filter1d(R,1.,axis=0,mode='nearest'); f=_RG((a,h),R.T)
    def S(t,v,e=0.): t,v,e=_bc(t,v,e); q=np.stack([np.mod(t+np.pi,2*np.pi)-np.pi,np.clip(v,-1,1)],-1); r=f(q.reshape(-1,2)).reshape(t.shape)+o+.0009*np.abs(np.sin(lipat*np.pi*(v+1)/2+.25*np.sin(2*t)))+e; return np.stack([r*np.sin(t),y-turun*.5*(1+np.cos(t))+w*v,cz+r*np.cos(t)],-1)
    Z.K.lembar(f'{nm}__{bahan}',S,a,np.linspace(-1,1,13),0.,teb,lambda Q:(Q-[0,0,cz])*[1,0,1]); return S
def kerah_ruff(Z,nm,bahan,y=-.120,lebar=.040,tinggi=.0140,n=22,miring=.22,r0=.004,cz=-.022,depan=0.,teb=.0005,b=.72,yr=None):
    """kerah ruff: pita linen berlipat angka delapan mengelilingi leher. miring = tepi depan lebih rendah"""
    U=np.minimum(Z.B,.2); a=np.linspace(-np.pi,np.pi,97); d=np.stack([np.sin(a),0*a,np.cos(a)],-1); R=np.max([radius(U,Z.lo,Z.h,np.broadcast_to([0,q,cz],d.shape),d,.10) for q in(yr or (y-.012,y,y-.006))],0); R=N.gaussian_filter1d(R[:-1],3.,mode='wrap'); R=np.r_[R,R[0]]
    def S(u,s): u,s=_bc(u,s); th=u-b*np.clip(s,0,1)**.7/n*np.sin(2*n*u); r=np.interp(np.mod(th+np.pi,2*np.pi)-np.pi,a,R)+r0+lebar*s*(1+depan*np.cos(th)); return np.stack([r*np.sin(th),y+tinggi*(.30+.70*np.maximum(s,0)**.6)*np.sin(n*u)-miring*(r-.03)*np.cos(th)*.9,cz+r*np.cos(th)],-1)
    u=np.linspace(-np.pi,np.pi,n*16+1); Z.K.lembar(f'{nm}__{bahan}',S,u,np.array([0,.25,.5,.75,1.]),0.,teb,lambda Q:0*Q+[0,1.,0]); Z.K.pipa(f'{nm}__{bahan}',S(u[:-1],0*u[:-1]+1)+[0,teb*.5,0],.0007,True,ns=3)
    def G(t,v): t,v=_bc(t,v); r=np.interp(np.mod(t+np.pi,2*np.pi)-np.pi,a,R)+.0010; return np.stack([r*np.sin(t),y-.014+.026*v-miring*(r-.03)*np.cos(t)*.9,cz+r*np.cos(t)],-1)
    Z.K.lembar(f'{nm}__{bahan}',G,a,np.linspace(0,1,3),0.,r0+.001,lambda Q:(Q-[0,0,cz])*[1,0,1]); return S
# ---------------- kaki: pita lutut, manset bot, taji ----------------
def pita_lutut(Z,nm,bahan,y=-1.165,w=.011,o=.0012,simpul=True,lebih=.002):
    def f(K2):
        T,L=Z.tungkai(y+.05,y-.05,lebih); a=np.linspace(0,2*np.pi,49); K2.lembar(f'{nm}__{bahan}',lambda t,v:T(t,.05+w*np.asarray(v)+0*np.asarray(t),.0010*np.sin(np.asarray(v)*6)),a,np.linspace(-1,1,7),o,.0018,T.luar)
        if simpul:      # simpul pita di sisi luar
            c=T(W(-82),.05,.006); n=u_(T.luar(c[None])[0]*[1,0,1]); x=u_(np.cross([0,1.,0],n)); K2.bola(f'{nm}__{bahan}',c,.0075,(1,1.1,1),2)
            for sg in(1,-1):
                q=np.linspace(0,1,15); lo_=c+n*.002+np.outer(.040*np.sin(np.pi*q)*sg,x)+np.outer(.016*np.sin(2*np.pi*q),[0,1.,0])+np.outer(.006*np.sin(np.pi*q),n); K2.isi(f'{nm}__{bahan}',[Sj.pita(lo_,np.repeat([n],15,0)*.35+np.array([0,.5,0]),.0012,.0075)])
                q=np.linspace(0,1,9); e=c+n*.003+np.outer(sg*(.006+.018*q),x)+np.outer(-.062*q,[0,1.,0]); K2.isi(f'{nm}__{bahan}',[Sj.pita(e,np.repeat([x],9,0),.0012,.0080)])
    Z.tiap_kaki(f); return Z
def manset_bot(Z,nm,bahan,y,prof,teb=.0034,dalam=None,lebih=.0005,keliman=.0026,condong=0.,renda=None,lb_renda=.018,n_renda=18):
    """corong atau lipatan di atas bot. prof = [(turun dari y, jarak ke luar)] menyusuri kulit dari dalam bot ke tepi luar; condong: bagian depan lebih tinggi"""
    pr=np.array(prof,float); l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pr,axis=0),axis=1))]; l/=l[-1]; fx,fo=Pc(l,pr[:,0]),Pc(l,pr[:,1]); x0=min(pr[:,0].min(),0)-.01
    def f(K2):
        T,L=Z.tungkai(y-x0+.02,y-pr[:,0].max()-.03,lebih)
        def S(t,v): t,v=_bc(t,v); x=fx(v); p=T(t,x-x0+.02,fo(v)+.0016*np.sin(t*5+1)*v); p[...,1]+=condong*np.cos(t); p[...,0]=np.maximum(p[...,0],.0045+.0025*v); return p
        a=np.linspace(0,2*np.pi,53); v=np.linspace(0,1,19); K2.lembar(f'{nm}__{bahan}',S,a,v,0.,teb,lambda Q:(Q-T.p)*[1,0,1]); K2.pipa(f'{nm}__{dalam or bahan}',S(a[:-1],0*a[:-1]+1),keliman,True,ns=6)
        if renda: l1=.03; renda_tepi(K2,f'{nm}__{renda}',lambda x,y:(lambda x,y:S(2*np.pi*x,1.)+u_(S(2*np.pi*x,1.)-S(2*np.pi*x,1.-l1))*y[...,None])(*_bc(x,y)),n_renda,lb=lb_renda)
    Z.tiap_kaki(f); return Z
def taji(Z,nm,bot,logam='besi_tempa',tali='tali_kulit',y=-1.560,roda=.013,L=.050,kupu=True):
    """taji beroda di tumit, tali di atas punggung kaki, dan lembar kulit berbentuk kupu-kupu"""
    V=np.concatenate([np.asarray(m[0]) for n,m in list(Z.J.items())+list(Z.K.hasil().items()) if n.startswith(bot+'__')]); V=V[(V[:,0]>.02)&(np.abs(V[:,1]-y)<.008)]
    def f(K2):
        xt=float(V[V[:,2]<V[:,2].min()+.02][:,0].mean()); cz=float(V[:,2].min()+.055); a=np.linspace(W(95),W(265),25); d=np.stack([np.sin(a),0*a,np.cos(a)],1); tr=cKDTree(V); r=[]
        for q in d: p=V-[xt,y,cz]; s=p@q; t=np.linalg.norm((p-np.outer(s,q))*[1,0,1],axis=1); k=(s>0)&(t<.008); r.append(s[k].max() if k.any() else .03)
        r=N.gaussian_filter1d(N.maximum_filter1d(np.array(r),3),1.5,mode='nearest'); g=np.array([xt,y,cz])+d*(r+.0028)[:,None]; K2.isi(f'{nm}__{logam}',[Sj.pita(g,np.repeat([[0,1.,0]],25,0),.0030,.0045)]); h=g[12]; K2.pipa(f'{nm}__{logam}',np.array([h,h+[0,.004,-L*.5],h+[0,-.002,-L]]),np.array([.0040,.0032,.0030]),ns=7); c=h+[0,-.003,-L-.002]
        for i in range(8): q=i*np.pi/4; K2.pipa(f'{nm}__{logam}',np.array([c,c+roda*np.array([0,np.sin(q),np.cos(q)])]),np.array([.0026,.0006]),ns=4)
        K2.bola(f'{nm}__{logam}',c,.0036,(1.3,1,1),1)
        KF=Kulit(np.minimum(Z.B,.2),Z.lo,Z.h); p0,p1=g[0],g[-1]; q=np.linspace(0,1,23)[:,None]; atas=np.array([xt,y+.055,cz+.045]); c=(1-q)**2*p0+2*q*(1-q)*(2*atas-(p0+p1)/2)+q**2*p1
        for _ in range(16): c=c-KF.n(c)*(sampel(np.minimum(Z.B,.2),Z.lo,Z.h,c)-.0022)[:,None]*.8; c=N.gaussian_filter1d(c,.8,axis=0,mode='nearest')
        c[0],c[-1]=p0,p1; w=np.interp(q[:,0],[0,.3,.5,.7,1],[.007,.010,.028 if kupu else .009,.010,.007]); sm_=u_(np.cross(np.gradient(c,axis=0),KF.n(c)))*w[:,None]; qi=np.linspace(0,1,23); ip=lambda A,u:np.stack([np.interp(u,qi,A[:,k]) for k in range(3)],-1)
        K2.lembar(f'{nm}__{tali}',lambda u,v:(lambda u,v:ip(c,u)+ip(sm_,u)*v[...,None])(*_bc(u,v)),np.linspace(.002,.998,31),np.linspace(-1,1,7),.0006,.0024,lambda Q:Q-np.array([xt,y-.03,cz]))
        K2.bola(f'{nm}__{logam}',p0,.0042,(1,1,.7),1); K2.bola(f'{nm}__{logam}',p1,.0042,(1,1,.7),1)
    Z.tiap_kaki(f); return Z
# ---------------- wajah dan kepala ----------------
def muka_wajah(Z):      # titik permukaan wajah dilihat lurus dari depan
    U=np.minimum(Z.dT,.2)
    def F(x,y,o=0.): x,y,o=_bc(x,y,o); c=np.stack([x,y,0*x],-1).reshape(-1,3); r=radius(U,Z.lo,Z.h,c,np.tile([[0,0,1.]],(len(c),1)),.16).reshape(x.shape); return np.stack([x,y,r+o],-1)
    return F
def kumis_janggut(Z,warna,ym=-.0665,yd=-.103,lebar=.040,naik=.010,janggut=.036,n=150,nj=170,r=.0009,nm='janggut',seed=3,lj=.014,gemuk=1.):
    """kumis yang ujungnya naik dan janggut runcing di dagu, helai demi helai"""
    F=muka_wajah(Z); g=np.random.default_rng(seed); K=Z.K; kn=f'{nm}__{warna}'
    for i in range(n):
        sg=1 if i%2 else -1; u=g.uniform(0,1)**.9; e=np.linspace(0,1,7); x0=.0015+.020*u; x1=min(x0+lebar*.62,lebar*g.uniform(.86,1.03)); x=x0+(x1-x0)*e; y=ym+g.uniform(-.0032,.0036*gemuk)*gemuk*(1-e*.8)-.0022*np.sin(np.pi*np.clip(x/lebar,0,1))+naik*np.clip((x/lebar-.55)/.45,0,1)**1.8; p=F(sg*x,y,.0012+.0030*gemuk*np.sin(np.pi*np.clip(x/lebar,0,1))**.8*g.uniform(.3,1)); p[:,2]=np.maximum(N.gaussian_filter1d(p[:,2],1.2,mode='nearest'),p[:,2]-.0008); K.pipa(kn,p,r*np.array([.8,1.1,1.2,1.2,1.0,.8,.35]),ns=3)
    tip=F(0.,yd,0.)+[0,-janggut,.006]
    for i in range(nj):
        x0=g.uniform(-1,1)*lj; y0=yd+.014+g.uniform(-.020,.010)*(1-abs(x0)/lj*.6); p0=F(x0,y0,.0004); e=np.linspace(0,1,7)[:,None]; ak=tip+np.array([x0*.16,g.uniform(0,1)*janggut*.55,g.uniform(-.004,.003)]); m=(p0+ak)/2+[x0*.25,0,.008]; c=(1-e)**2*p0+2*e*(1-e)*m+e**2*ak; K.pipa(kn,c,r*np.array([.8,1.2,1.3,1.3,1.1,.8,.3]),ns=3)
    return Z
def plum(K,nm,bahan,P_,lebar=.030,n=260,r=.0011,jatuh=.018,bahan2=None,seed=4,arah=(0,1.,0)):
    """bulu burung unta: tulang bulu menyusuri titik P_, serat halus ke dua sisi yang ujungnya jatuh"""
    L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.asarray(P_,float),axis=0),axis=1))]; L/=L[-1]; C=Cs(L,np.asarray(P_,float)); q=np.linspace(0,1,30); K.pipa(f'{nm}__{bahan}',C(q),np.linspace(.0020,.0006,30),ns=5); g=np.random.default_rng(seed); ar=u_(np.array(arah,float))
    for i in range(n):
        s=.04+.96*i/n; p=C(s); t=u_(C(s,1)); b=u_(np.cross(t,ar)); nn=np.cross(b,t); nn=nn*np.sign(nn@ar+1e-9); lb=lebar*np.interp(s,[0,.15,.6,.9,1],[.45,.85,1,.85,.45])*g.uniform(.82,1.08); a=g.uniform(-.25,.9); sg=1 if i%2 else -1; d=u_(b*sg*np.cos(a)+nn*np.sin(a)+t*.55); e=np.array([0,.35,.7,1.]); c=p+np.outer(e*lb,d)+np.outer(-jatuh*e**2.2,[0,1.,0])*(.6+.4*g.random()); K.pipa(f'{nm}__{bahan2 if bahan2 and i%3==0 else bahan}',c,r*np.array([1.,1.5,1.5,.6]),ns=3)
def topi_lebar(Z,bahan,pita,AX=.0920,AF=.1080,AB=.1120,Yb=.050,Yt=.158,tepi=.088,naik=lambda t:0*t,profil=((0,1),(.18,.97),(.50,.89),(.76,.82),(.88,.74),(.96,.52),(1,.004)),turun=.16,teb=.0030,**k):
    """topi kain laken bertepi lebar; naik(t) = tepi yang terangkat (m)"""
    H=Helm(Z,AX=AX,AF=AF,AB=AB,Yb=Yb,Yt=Yt,profil=profil,**k); H.kubah(bahan,teb=teb,gulung=0,lapis=None); H.pinggiran(bahan,lebar=lambda t:tepi*(1+.05*np.cos(t)+.03*np.sin(2*t+1)),turun=lambda t,v:(turun*v-naik(t)/tepi*v**1.7-.03*np.sin(3*t+.5)*v),teb=teb,gulung=.0018,nm='pinggiran',nv=13); H.pita_datar(pita,.03,.17,teb=.0016,nm='pita'); return H
# ---------------- pedang dan pistol ----------------
def lengkung(p,n=15): p=np.array(p,float); l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; return Cs(l/l[-1],p)(np.linspace(0,1,n))      # titik sedikit menjadi lengkung halus
def hulu_rapier(K,nm,y0,logam='besi',gagang='gagang',jenis='sapu',GP=.100,L=.092,bonggol_r=.017,kawat=None,sisi=1):
    """hulu pedang abad ke-16 dan ke-17. y0 = tempat palang; bilah ke +y, gagang ke -y; +x = sisi buku jari. jenis: 'sapu' (rapier), 'mangkuk' (pelindung cekung bertiga batang), 'palang'"""
    a=f'{nm}__{logam}'; q=Kaku(); gagang_pedang(q,'g',GP=GP/2,w=.0112,t=.0092,lilit=.0042); [K.tambah(f'{nm}__{gagang}',(np.asarray(m[0])+[0,y0-.004-GP/2,0],)+tuple(m[1:])) for m in q.hasil().values()]; yb=y0-.004-GP
    for y in(y0-.008,yb+.004): bubut(K,f'{nm}__{kawat or logam}',[y-.0035,y-.003,y+.003,y+.0035],[.0098,.0118,.0118,.0098],14)
    bubut(K,a,yb+np.array([0,-.002,-.008,-.018,-.028,-.034,-.038,-.040]),np.array([.008,.0085,.013,bonggol_r,bonggol_r*.96,.010,.0055,.0004]),18); e=np.linspace(0,1,21); s=np.sin(np.pi*e)
    bow=np.stack([.012+.046*s**.55*np.interp(e,[0,.5,1],[1.,1.,.9]),y0-.002+(yb-y0-.010)*e,0*e],1); bow[-1]=[.006,yb-.016,0]; K.pipa(a,bow,np.interp(e,[0,.5,1],[.0036,.0030,.0030]),ns=7)
    if jenis!='mangkuk': K.pipa(a,np.array([[-L,y0+.004,0],[-L*.5,y0,0],[0,y0,0],[L*.5,y0,0],[L,y0-.003,0]]),np.array([.0036,.0032,.0060,.0032,.0036]),ns=8); [K.bola(a,[g*L,y0+(.004 if g<0 else -.003),0],.0062,(1,1,1),2) for g in(1,-1)]
    if jenis=='sapu':
        for z,rr in((1,.046),(-1,.034)): t=np.linspace(0,np.pi,17); K.pipa(a,np.stack([.032*np.cos(t),y0+.001+0*t,z*rr*np.sin(t)],1),.0028,ns=7)
        for g in(1,-1): t=np.linspace(0,np.pi,13); K.pipa(a,np.stack([g*(.006+.018*np.sin(t)**.8),y0+.034*(1-np.cos(t))/2,0*t],1),.0026,ns=6)
        t=np.linspace(0,np.pi,17); K.pipa(a,np.stack([.026*np.cos(t),y0+.030+0*t,.036*np.sin(t)],1),.0024,ns=6)
        [K.pipa(a,lengkung(q),.0024,ns=6) for q in([[-.030,y0,.006],[-.006,y0-.014,.038],[.030,y0-.034,.032],[.056,y0-.050,0.]],[[-.028,y0,-.004],[.004,y0-.018,-.030],[.056,y0-.056,0.]])]
    if jenis=='mangkuk':
        R=lambda u,v:np.stack([.006+(.058*np.cos(u)+.004)*v,y0+.004-.016*v**2,.046*np.sin(u)*v],-1); K.lembar(a,lambda u,v:R(*_bc(u,v)),np.linspace(0,2*np.pi,41),np.linspace(.10,1,11),0.,.0016,lambda Q:0*Q+[0,1.,0]); K.pipa(a,R(np.linspace(0,2*np.pi,41)[:-1],np.ones(40)),.0022,True,ns=6); K.pipa(a,lengkung([[-.046,y0-.010,0],[-.070,y0-.007,0],[-.080,y0+.010,0]],9),np.linspace(.0034,.0048,9),ns=7)
        for z in(1,-1): K.pipa(a,np.stack([.030-.018*e,y0-.008+(yb-y0-.004)*e,z*(.037*np.cos(np.pi/2*e)**.6)],1)[:-1],.0027,ns=7); K.pipa(a,lengkung([[.057,y0-.046,0],[.046,y0-.042,z*.022],[.0265,y0-.036,z*.0345]],7),.0023,ns=6)
    return yb
def pistol_roda(KX,nm,kayu='kayu',besi='besi',hias='gading',jenis='bola',L=.515,LL=.310,genggam=True,sudut=None,roda=.0185,kait=False):
    """pistol kunci roda. Laras ke +y dan popor ke +x bawah; dengan genggam=True diputar supaya sumbu popor = sumbu y dan genggaman di 0 (laras condong ke +x). Hasil sudut popor"""
    K=Kaku(); bola=jenis=='bola'; th=W(sudut if sudut is not None else (40 if bola else 27)); gd=np.array([np.sin(th),-np.cos(th),0.]); Lp=L-LL-.005 if not bola else .165; a,b,c=f'{nm}__{kayu}',f'{nm}__{besi}',f'{nm}__{hias}'; e=np.linspace(0,1,30); kn=.045
    p=np.concatenate([[gd*(Lp-(.030 if bola else 0))*q for q in np.linspace(1,.18,12)],[np.array([0,y,0.]) for y in np.linspace(.030,LL-(.034 if bola else .020),14)]]); p[:,0]+=.004; p=N.gaussian_filter1d(p,1.2,axis=0,mode='nearest'); s=np.linspace(0,1,len(p)); r=np.interp(s,[0,.10,.30,.45,.55,.75,1],[.0135,.0138,.0150,.0190,.0185,.0125,.0105] if bola else [.0155,.0118,.0120,.0165,.0165,.0115,.0095]); K.pipa(a,p,r,ns=12)
    if bola: cb=gd*(Lp-.006)+[.004,0,0]; K.bola(a,cb,.0295,(1,1,1),3); [K.pipa(c,cb+.0297*(np.cos(q)[:,None]*gd+np.sin(q)[:,None]*(np.cos(k)*np.array([0,0,1.])+np.sin(k)*np.cross(gd,[0,0,1.]))),.0009,ns=4) for k in np.arange(8)*np.pi/4 for q in[np.linspace(.35,2.5,13)]]; K.bola(c,cb+gd*.0285,.0060,(1,1,1),2); K.pipa(c,np.array([gd*(Lp-.040),gd*(Lp-.034)])+[.004,0,0],.0168,ns=14)
    else: ce=gd*Lp+[.004,0,0]; x_=np.cross(gd,[0,0,1.]); K.bola(a,ce-gd*.006,.0165,(1,1,1.0),2); t=np.linspace(0,2*np.pi,25)[:-1]; K.pipa(c,ce+np.outer(np.cos(t)*.0170,x_)+np.outer(np.sin(t)*.0165,[0,0,1.]),.0026,True,ns=6); K.pipa(a,np.array([ce-gd*.030,ce-gd*.010,ce+gd*.001]),np.array([.0125,.0158,.0172]),ns=12)
    K.pipa(b,np.array([[-.0135,-.018,0],[-.0135,LL*.35,0],[-.0135,LL-.018,0]]),np.array([.0112,.0098,.0084]),ns=14); K.pipa(b,np.array([[-.0135,LL-.030,0],[-.0135,LL-.018,0]]),.0108,ns=14); K.pipa(f'{nm}__besi_gelap',np.array([[-.0135,LL-.0178,0],[-.0135,LL-.0170,0]]),.0052,ns=10); K.pipa(a,np.array([[.0125,.10,0],[.0115,LL-.026,0]]),.0028,ns=6); K.pipa(c,np.array([[.0115,LL-.032,0],[.0115,LL-.022,0]]),.0036,ns=7)
    P2=np.array([(-.010,-.040),(.006,-.046),(.018,-.020),(.026,.010),(.024,.040),(.010,.060),(.008,.118),(-.006,.128),(-.010,.100)]); lembar_garis(K,b,lambda x,y,o=0.:np.stack(_bc(x,y,.0172+np.asarray(o)),-1),P2,.0022,lambda Q:0*Q+[0,0,1.]); Rz=np.array([[1.,0,0],[0,0,-1.],[0,1.,0]]); cw=np.array([.008,.018,.0190]); bubut(K,b,[0,.0030,.0042,.0050],[roda,roda,roda*.86,.0004],28,R=Rz,T=cw); bubut(K,c if not bola else b,[.0044,.0062,.0066],[roda*.34,roda*.30,.0004],14,R=Rz,T=cw); K.pipa(b,cw+np.array([[0,0,.004],[0,0,.0095]]),.0030,ns=4)
    K.pipa(b,np.array([[.004,.100,.0200],[-.006,.088,.0235],[-.022,.068,.0250],[-.034,.052,.0230],[-.030,.040,.0200]]),np.array([.0042,.0036,.0034,.0046,.0034]),ns=7); K.bola(b,[.004,.100,.0205],.0062,(1,1,.7),1); K.bola(b,[-.030,.042,.0190],.0062,(1.1,.8,.9),1); K.pipa(b,np.array([[-.012,.004,.0185],[-.012,.040,.0185]]),.0046,ns=6)
    q=np.linspace(0,np.pi,15); K.pipa(b,np.stack([.014+.024*np.sin(q)**.8,.012-.040*np.cos(q),0*q],1),.0024,ns=7); K.pipa(b,np.array([[.014,.008,0],[.024,.004,0],[.031,-.006,0]]),.0020,ns=5)
    for y in np.linspace(.10,LL-.07,3): t=np.linspace(-1.9,1.9,11); K.pipa(c,np.stack([.003+.0135*np.cos(t),0*t+y,.0135*np.sin(t)],1),.0009,ns=4)
    if kait: K.isi(b,[Sj.pita(np.array([[.003,.165,-.0125],[.003,.150,-.0178],[.003,.060,-.0190],[.003,-.005,-.0192],[.003,-.018,-.0178]]),np.repeat([[1.,0,0]],5,0),.0020,.0052)]); K.bola(b,[.003,.158,-.0150],.0040,(1,1,.7),1)      # kait sabuk dari baja pegas di sisi belakang
    G=K.hasil(); R=np.eye(3); T0=np.zeros(3)
    if genggam: C_,S_=np.cos(th),np.sin(th); R=np.array([[C_,S_,0],[-S_,C_,0],[0,0,1.]]); T0=-(R@(gd*(Lp*.46)+[.004,0,0]))
    for n_,m in G.items(): KX.tambah(n_,(np.asarray(m[0])@R.T+T0,np.asarray(m[1])@R.T)+tuple(m[2:]))
    return th
def selip_sabuk(Z,KP,pv,arah,maju=.018,sebar=(-.04,.20),muka=1):
    """menyelipkan pistol (laras ke +y) di balik sabuk: pv = (x,y) titik di sabuk, arah = arah laras di bidang dada; muka = 1 depan, -1 punggung"""
    Fv=Z.muka_badan(muka); dn=u_(np.array([arah[0],arah[1],0.])); s_=np.linspace(*sebar,12); P2=np.array(pv)+np.outer(s_,dn[:2]); z=Fv(P2[:,0],P2[:,1],0.)[:,2]; cz=np.polyfit(s_,z,1); up=(muka*(z-np.polyval(cz,s_))).max(); Y_=u_(np.array([dn[0],dn[1],cz[0]])); Nz=u_(np.array([0,0,float(muka)])-Y_*Y_[2]*muka); X_=np.cross(Y_,Nz); M3=np.stack([X_,Y_,Nz],1); fl=-1. if X_[1]<0 else 1.
    for n_,m in KP.hasil().items(): V=np.asarray(m[0])*[fl,1,1]; Nn=np.asarray(m[1])*[fl,1,1]; f=np.asarray(m[2]); f=f if fl>0 else f[:,::-1]; Z.K.tambah(n_,(V@M3.T+[pv[0],pv[1],cz[1]+muka*(up+maju)],Nn@M3.T,f))
# ---------------- pelat ----------------
def paha_bilah(Z,nm,bahan,y0,y1,n,pusat=-22.,sudut=(78.,70.),teb=.0014,lebih=.0060,lame=.0026,jns_tepi=None,paku_=None,tali=None,lutut=False,tepi_bawah=.0026,jalur=None,jns_jalur=None):
    """tasset berbilah yang mengikuti paha: n bilah bertumpuk ke atas dari y0 sampai y1. sudut = setengah lebar di atas dan di bawah (derajat); jalur = pita [(u0,u1)] berbahan jns_jalur"""
    def f(K2):
        T,L=tungkai_lebar(Z,y0,y1,lebih); a=np.linspace(-1,1,29); h=1/n; t_=lambda u,q:W(pusat)+W(sudut[0]+(sudut[1]-sudut[0])*q)*u
        def S(u,q,o=0.): u,q,o=_bc(u,q,o); p=T(t_(u,np.clip(q,0,1)),L*q,o); p[...,0]=np.maximum(p[...,0],.006); return p
        for k in range(n):
            F=lambda u,v,k=k:S(u,np.minimum(k*h+np.asarray(v)*h*1.16,1.),lame*np.asarray(v)+.0016*np.sin(np.pi*np.clip(v,0,1))); v=np.linspace(0,1,5); K2.lembar(f'{nm}__{bahan}',F,a,v,0.,teb,T.luar); K2.pipa(f'{nm}__{jns_tepi or bahan}',F(a,0*a+1)+u_(T.luar(F(a,0*a+1)))*teb*.5,.0014 if k<n-1 else tepi_bawah,ns=5)
            [K2.pipa(f'{nm}__{jns_tepi or bahan}',F(0*v+sg,v)+u_(T.luar(F(0*v+sg,v)))*teb*.5,.0017,ns=5) for sg in(1,-1)]
            if jalur:
                for u0,u1 in jalur: w=-1+2*np.linspace(u0,u1,4); K2.lembar(f'{nm}__{jns_jalur}',F,w,v,teb-.0001,.0006,T.luar)
            if paku_: x=np.array([-.84,.84]); q=F(x,0*x+.55); paku(K2,f'{nm}__{paku_}',q+u_(T.luar(q))*teb,u_(T.luar(q)),.0030,.0018)
        hasil.append(S)
    hasil=[]; Z.tiap_kaki(f); return hasil[0]
def gauntlet(Z,bahan,nm='gauntlet',kulit='kulit',x0=.118,corong=.024,lebih=.0072,jalur=None,jns_jalur=None,paku_='besi_tempa',L=.055,sisi=None,sarung=True,lengan=.03):
    """gauntlet: sarung tangan kulit, manset pelat melebar ke siku, dan pelat bertumpuk di punggung tangan"""
    if sarung: Z.sarung_tangan(nm,kulit,tebal=.0022,lengan=lengan)
    b=belang((nm,),jalur,jns_jalur) if jalur else contextlib.nullcontext()
    with b: Z.pelindung_lengan(nm,bahan,x0=x0,x1=AL2-.004,penuh=True,tali=None,teb=.0015,tepi=.0020,lebih=lebih,relief=lambda a,x:corong*np.clip((x0+.10-x)/.10,0,1)**1.35+.0035*np.clip((x-AL2+.045)/.045,0,1))
    punggung_tangan(Z,nm,bahan)
    if sisi: Z.satu_sisi((f'{nm}__',),sisi)
    return Z
# ---------------- helm ----------------
def sisir(H,bahan,tinggi=lambda s:.040*np.sin(np.pi*s)**.6,pangkal=.0055,ujung=.0012,f0=.10,f1=.10,nm='sisir',gulung=.0016,jns=None,n=61,turun=.0010,urut=48,geser=(0,.14,0)):
    """jengger pelat yang menyatu dengan kubah, dari dahi (f0) lewat puncak ke tengkuk (f1). tinggi(s), s 0..1"""
    q=H.tahap(nm,urut,geser); s=np.linspace(0,1,n); m=n//2+1; fa=np.linspace(f0,1-1e-3,m); fb=np.linspace(1-1e-3,f1,n-m+1)[1:]; P_=np.concatenate([H(0.,fa,0.),H(np.pi,fb,0.)]); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P_,axis=0),axis=1))]; P_=np.stack([np.interp(s*L[-1],L,P_[:,i]) for i in range(3)],1); tg=u_(np.gradient(P_,axis=0)); nr=u_(np.stack([0*s,tg[:,2]*-1.,tg[:,1]],1)); c=np.array([0,H.Yb+.02,H.CZ]); nr=nr*np.sign((nr*(P_-c)).sum(1,keepdims=True)); nr=u_(N.gaussian_filter1d(nr,3,axis=0,mode='nearest')); t=tinggi(s); I=lambda A:RG((s,),A)
    for sg in(1,-1):
        def F(a,b): a,b=_bc(a,b); g=a.reshape(-1,1); p=I(P_)(g).reshape(a.shape+(3,)); k=I(nr)(g).reshape(a.shape+(3,)); return p+k*(-turun+(I(t)(g).reshape(a.shape)+turun)*b)[...,None]+np.stack([sg*(ujung+(pangkal-ujung)*(1-b)**2.2),0*b,0*b],-1)
        G=F(*np.meshgrid(s,np.linspace(0,1,9),indexing='ij')); mm=kisi(G); ok=(mm[1][:,0]*sg).sum()>0; H.K.tambah(f'{q}__{bahan}',(mm[0],mm[1] if ok else -mm[1],mm[2] if ok else mm[2][:,::-1]))
    H.K.pipa(f'{q}__{jns or bahan}',P_+nr*t[:,None],gulung,ns=7); return P_+nr*t[:,None]
def jeruji(H,bahan,sudut=(-27.,0.,27.),y1=-.120,lebar=.0042,teb=.0030,z0=None,maju=.030,nm='jeruji',ikat=-.118,urut=36):
    """batang pelindung wajah yang turun dari tepi pet dan bertemu di bawah dagu"""
    q=H.tahap(nm,urut,(0,.02,.12)); K=H.K; yp=[]; bw=np.array([0.,ikat,H.CZ+H.AF+maju-.006])
    for a in sudut:
        t=W(a); p0=H.Fp(np.array([t]),np.array([.80]),0.)[0]; e=np.linspace(0,1,23); x=p0[0]*(1-e**2.4*(1. if a else 0)); y=p0[1]+(bw[1]-p0[1])*e; z=p0[2]+(bw[2]-p0[2])*e+.012*np.sin(np.pi*e)*(1 if a==0 else .8); c=np.stack([x,y,z],1); K.isi(f'{q}__{bahan}',[Sj.pita(c,np.repeat([[np.cos(t),0,-np.sin(t)]],23,0),teb,lebar)]); K.bola(f'{q}__{bahan}',p0+[0,.0006,0],.0052,(1,.6,1),1)
    K.pipa(f'{q}__{bahan}',np.array([bw+[0,.006,.001],bw+[0,-.006,.0006],bw+[0,-.014,-.006]]),np.array([.0046,.0042,.0026]),ns=7); return bw
def celana_kembung(Z,nm,bahan,y0=-.690,y1=-1.130,puff=((0,.004),(.12,.014),(.35,.034),(.62,.044),(.82,.038),(.94,.020),(1,.003)),n=16,lipat=.0042,lajur=None,lebar_lajur=.56,pita=None,dalam=.42,nu=97,nv=35,teb=.0016,lebih=.0030,kelim=None,fase=.1,selang=1):
    """celana lutut gembung: tiap kaki satu tabung kain yang dikerut di pinggang dan di ikatan lutut. n = jumlah lipatan; lajur = bahan pita kain yang menutupi tiap lipatan; dalam = bagian gembung yang tersisa di sisi dalam paha; pita = bahan ban lutut; kelim = bahan galon di sisi luar"""
    fo=Pc(*map(np.array,zip(*puff))); q=Z.celana(nm,bahan,bawah=max(y1,-1.10),prof=((-.72,.003),(-.95,.004),(-1.15,.002)),lipat=.001,n=5200); S_=[]
    def f(K2):
        T,L=tungkai_lebar(Z,y0,y1,lebih); R0=T.R.copy()
        def S(t,v,o=0.):
            t,v,o=_bc(t,v,o); vv=np.clip(v,0,1); m=dalam+(1-dalam)*(.5-.5*np.sin(t))**.8; g=np.sin(t*n/2+fase)**2; uj=.45+.55*np.abs(2*vv-1)**1.5; am=lipat*uj*ss(vv/.04)*ss((1.02-vv)/.06); p=T(t,L*vv,fo(vv)*m-(.010+.019*(.5-.5*np.sin(t)))*(1-ss(vv/.10))+am*(g*2-1)+.0016*np.sin(3*t+9*vv)*np.sin(np.pi*vv)+o)
            p[...,1]-=.010*np.sin(np.pi*vv)**2*np.sin(t*2+.6); p[...,0]=np.maximum(p[...,0],.0042+.0010*(g)); return p
        a=np.linspace(0,2*np.pi,nu); v=(1-np.cos(np.linspace(0,np.pi,nv)))/2*.5+np.linspace(0,1,nv)*.5; K2.lembar(f'{nm}__{bahan}',S,a,v,0.,teb,T.luar); S_.append((S,T,L))
        if lajur:
            for i in range(n):
                t0=(np.pi/2+i*np.pi-fase)*2/n; w=2*np.pi/n*lebar_lajur/2
                if i%selang==0: K2.lembar(f'{nm}__{lajur}',lambda u,v,t0=t0:S(t0+w*u,v,.0016),np.linspace(-1,1,6),v[1:-1] if nv<30 else np.r_[v[1:9],v[9:-1:2]],0.,.0014,T.luar)
        if kelim:
            for t0 in(-1.66,-1.50): K2.lembar(f'{nm}__{kelim}',lambda u,v,t0=t0:S(t0+.055*u,v,.0006),np.linspace(-1,1,4),v[::2],0.,.0016,T.luar)
        if pita: K2.lembar(f'{nm}__{pita}',lambda t,v:S(t,1.+0*np.asarray(v),.0012)+np.asarray(v)[...,None]*T.d*.016+0*np.asarray(t)[...,None],a[::2],np.linspace(-.6,1,4),0.,.0022,T.luar)
    Z.tiap_kaki(f); Z.tambah_medan((f'{nm}__',)); return S_[0]
def gantungan_tasset(Z,nm,tali,logam,S,u=(-.5,.5),y=-.604,turun=.10,w=.0068,o=.0030):
    """tali kulit bergesper dari rok pelat (y) ke bilah pertama tasset; S = hasil paha_bilah"""
    F=Z.muka_badan(1)
    def f(K2):
        for a in u:
            e=np.linspace(0,1,13); b=S(np.full(5,a),np.linspace(.02,turun,5),.0042); x=b[0,0]; yy=np.linspace(y,b[0,1],8)[:-1]; A_=F(0*yy+x,yy,o); p=np.concatenate([A_,b]); p[:,2]=np.maximum(p[:,2],N.gaussian_filter1d(p[:,2],1.5,mode='nearest')); n=u_(np.cross([1.,0,0],np.gradient(p,axis=0))); n=n*np.sign(n[:,2:]+1e-9); K2.isi(f'{nm}__{tali}',[Sj.pita(p+n*.0006,np.repeat([[1.,0,0]],len(p),0),.0024,w)]); m=p[5]; t=u_(p[6]-p[4]); k=n[5]; X=np.array([1.,0,0]); h=w+.003
            K2.pipa(f'{nm}__{logam}',np.array([m+X*sx*h+t*st*.0075+k*.0026 for sx,st in((-1,-1),(1,-1),(1,1),(-1,1))]),.0014,True,ns=5); [K2.bola(f'{nm}__{logam}',p[i]+n[i]*.0022,.0036,(1,1,.7),1) for i in(1,-2)]
    Z.tiap_kaki(f)
def potong_iso(m,nilai,bobot=None):      # jala dipotong tepat di garis nilai=0; yang dipakai nilai>0. Hasil (v,n,f) dan bobot
    V,Nn,F=[np.asarray(q) for q in m[:3]]; V,Nn,w=V.astype(float),Nn.astype(float),np.asarray(nilai,float); B=None if bobot is None else np.asarray(bobot,float); v,n,b,f=list(V),list(Nn),[] if B is None else list(B),[]; tt={}
    def titik(i,j):
        k=(min(i,j),max(i,j))
        if k not in tt: i,j=k; e=w[i]/(w[i]-w[j]); tt[k]=len(v); v.append(V[i]*(1-e)+V[j]*e); n.append(Nn[i]*(1-e)+Nn[j]*e); b.append(B[i]*(1-e)+B[j]*e) if B is not None else None
        return tt[k]
    for t in F:
        p=w[t]>0; c=p.sum()
        if c==3: f.append(tuple(t))
        elif c:
            i=int(np.flatnonzero(p if c==1 else ~p)[0]); a,d,e=t[i],t[(i+1)%3],t[(i+2)%3]; x,y=titik(a,d),titik(a,e); f+= [(a,x,y)] if c==1 else [(x,d,e),(x,e,y)]
    f=np.array(f); u,g=np.unique(f,return_inverse=True); return (np.array(v)[u],u_(np.array(n)[u]),g.reshape(-1,3)),None if B is None else np.array(b)[u]
def punggung_tangan(Z,nm,bahan,tebal=.0036,ambang=-.05,bilah=.0125,tangga=.0013,dari=-.012,tepi=.0016):
    """pelat bertumpuk di punggung tangan dan jari: kulit tangan yang digembungkan, dipotong di sisi telapak, dengan undakan tiap bilah"""
    m,B=sarung_kulit(tebal,None,.03); v,n,f=[np.asarray(a,float) for a in m[:2]]+[np.asarray(m[2])]; kiri=v[:,0]>0; J_,W_=[],[]
    for sg,k in((1,kiri),(-1,~kiri)):
        h=np.asarray(MANEKIN['tangan'][0]); h=h[h[:,0]*sg>0]; c=h.mean(0); ax=AF2*[sg,1,1]; e,w=np.linalg.eigh(np.cov((h-c).T)); out=w[:,0]; out=u_(out-ax*(out@ax)); out=out*np.sign(out[0]*sg); ok=k[f].all(1); u,f2=np.unique(f[ok],return_inverse=True); f2=f2.reshape(-1,3); V,Nn,Bb=v[u],n[u],np.asarray(B)[u]; s=(V-HD*[sg,1,1])@ax; q=np.mod(s/bilah,1.); nn=Nn@out; V=V+Nn*(tangga*(q)+.0003)[:,None]*np.clip(nn*2,0,1)[:,None]; val=np.minimum(nn-ambang,(s-dari)*60); r,b=potong_iso((V,Nn,f2),val,Bb); J_.append(r); W_.append(b)
    k=f'{nm}__{bahan}'; m=sambung(J_); w=np.concatenate(W_); m=(m[0],m[1],m[2],np.zeros((len(m[0]),2)))
    if k in Z.J: Z.J[k]=sambung([tuple(Z.J[k][:3])+((Z.J[k][3] if len(Z.J[k])>3 and Z.J[k][3] is not None else np.zeros((len(Z.J[k][0]),2))),),m]); Z.W[k]=np.concatenate([Z.W[k],w])
    else: Z.J[k]=m; Z.W[k]=w
def renda_tepi(K,nm,G,n,lb=.016,r=.00075,tutup=True,o=.0006):
    """renda timbul di sepanjang tepi: G(x,y) dengan x 0..1 keliling dan y meter ke luar dari tepi"""
    K.pipa(nm,G(np.linspace(0,1,n*4+1)[:-1 if tutup else None],0*np.linspace(0,1,n*4+1)[:-1 if tutup else None]+.0036),r,tutup,ns=3)
    for i in range(n):
        x0=(i+.5)/n; w=.5/n*.98; q=np.linspace(0,np.pi,9); K.pipa(nm,G(x0-w*np.cos(q),lb*np.sin(q)**.8),r*1.3,ns=3); K.pipa(nm,G(x0-w*.62*np.cos(q),lb*.62*np.sin(q)**.8),r,ns=3)
        for b in(.5,1.57,2.64): K.pipa(nm,G(x0-w*np.array([.05,1.])*np.cos(b),lb*np.array([.05,1.])*np.sin(b)**.8),r,ns=3)
def sulur(K,nm,F,L,w,o=0.,r=.0006,ulang=None):
    """hiasan garis sulur di dalam satu pita: F(u,v,o) dengan u -1..1 menyeberangi pita dan v 0..1 sepanjang pita; L, w = panjang dan setengah lebar (m)"""
    n=ulang or max(1,int(round(L/(w*3.6)))); v=np.linspace(0,1,n*16+1); [K.pipa(nm,F(0*v+sg*.86,v,o),r,ns=3) for sg in(1,-1)]; K.pipa(nm,F(.42*np.sin(2*np.pi*n*v),v,o),r*1.15,ns=3)
    for i in range(2*n):
        c=(i+.5)/(2*n); sg=-1 if i%2==0 else 1; a=np.linspace(0,1.55*np.pi*2,13); q=np.linspace(1,.18,13); K.pipa(nm,F(sg*(.18+.40*q*np.cos(a))*1.,np.clip(c+.40*q*np.sin(a)*w/L*1.,0,1),o),r,ns=3)
def pita_lempeng(K,nm,bahan,G,garis,w,off,teb=.0006,hias=None,lu=None,n=41,hitam=None):
    """pita terang di atas lempeng: garis = [(a,b), ...] pada permukaan G(a,b); w = setengah lebar dalam satuan a. hias = bahan garis sulur"""
    g=np.array(garis,float); e=np.r_[0,np.cumsum(np.hypot(*np.diff(g,axis=0).T))]; e/=e[-1]; fa,fb=Pc(e,g[:,0]),Pc(e,g[:,1]); tegak=np.ptp(g[:,1])>=np.ptp(g[:,0])
    def F(u,v,o=0.):
        u,v,o=_bc(u,v,o); v=np.clip(v,0,1); ww=w(v) if callable(w) else w; a,b=fa(v)+(u*ww if tegak else 0),fb(v)+(0 if tegak else u*ww); a,b=np.clip(a,-.985,.985),np.clip(b,-.985,.985); p=G(a,b); m=u_(np.cross(G(a+.004,b)-G(a-.004,b),G(a,b+.004)-G(a,b-.004))); m=m*np.sign((m*lu(p)).sum(-1,keepdims=True)); return p+m*(off+o)[...,None]
    lu=lu or (lambda Q:(Q-[0,0,-.015])*[1,0,1]); K.lembar(f'{nm}__{bahan}',F,np.linspace(-1,1,7),np.linspace(0,1,n),0.,teb,lu)
    if hias: L=float(np.linalg.norm(np.diff(F(0*e+0.,e),axis=0),axis=1).sum()); wm=float(np.linalg.norm(F(np.array([1.]),np.array([.5]))-F(np.array([-1.]),np.array([.5]))))/2; sulur(K,f'{nm}__{hias}',F,L,wm,o=teb)
    return F
