# Alat tambahan untuk prajurit jalan kaki akhir abad pertengahan (landsknecht, swiss, granada, galloglass, maryrose):
# celah kain dengan puff, bulu unta, kepala senjata dari garis tepi, tabung lengan utuh, dan busur panjang. Dijalankan sesudah kit Yunani.
import os
from scipy.interpolate import RegularGridInterpolator as RG
AS=lambda Z:(os.makedirs(p:=os.path.join(os.getcwd(),'assets/site/armours',Z.id)+'/',exist_ok=True),p)[1]
def pasang_lengan(Z,nm,m,pusat,sisi='dua'):
    """jala lepas (ruang lengan kiri) mengikuti kulit lengan: pusat = titik di dekat sumbu lengan untuk tiap titik jala. sisi: dua | kiri | kanan"""
    a=MANEKIN['manekin'][0]; B_=bobot_titik(pusat); L=[]
    if sisi!='kanan': L.append((m,B_))
    if sisi!='kiri':
        C_=B_.copy()
        for n,i in ix.items():
            if n.endswith('ki') and n[:-2]+'ka' in ix: j=ix[n[:-2]+'ka']; C_[:,j]=B_[:,i]; C_[:,i]=B_[:,j]
        L.append((cermin([m])[0],C_))
    for q,b in L:
        q=tuple(q[:4])
        if nm in Z.J: Z.J[nm]=sambung([Z.J[nm],q]); Z.W[nm]=np.concatenate([Z.W[nm],b])
        else: Z.J[nm]=q; Z.W[nm]=b
def tabung_penuh(Z,s0=.02,s1=None,ns_=101,nt=73,halus=(2,2),rmaks=.16):
    """permukaan pakaian di sekeliling lengan kiri dari bahu sampai pergelangan. T(t,s,o): t sudut (0 luar, 90 depan, 180 ke badan, 270 belakang), s = jarak dari sendi bahu"""
    s1=ALL-.010 if s1 is None else s1; s=np.linspace(-.10,ALL+.10,241); c=np.where((s<AL1)[:,None],SH+AF1*s[:,None],EL+AF2*(s-AL1)[:,None]); c=N.gaussian_filter1d(c,.035/(s[1]-s[0]),axis=0,mode='nearest'); d=u_(np.gradient(c,axis=0)); u=np.array([1.,0,0])-d*d[:,:1]; u=u_(u); v=np.cross(d,u)
    ip=lambda A:(lambda q:np.stack([np.interp(q,s,A[:,i]) for i in range(3)],-1)); fc,fu,fv=ip(c),ip(u),ip(v); S_=np.linspace(s0,s1,ns_); t=np.linspace(0,2*np.pi,nt); T_,Q_=np.meshgrid(t,S_,indexing='ij'); D=np.cos(T_)[...,None]*fu(Q_)+np.sin(T_)[...,None]*fv(Q_); P_=fc(Q_)
    U=np.where((Z.lo[0]+Z.h*np.arange(Z.L.shape[0]))[:,None,None]>.13,np.minimum(Z.L,.2),.2).astype(F4); R=radius(U,Z.lo,Z.h,P_.reshape(-1,3),D.reshape(-1,3),rmaks).reshape(T_.shape)
    o=np.linspace(.02,rmaks,48); q=P_[...,None,:]+D[...,None,:]*o[:,None]; b=sampel(np.minimum(Z.B,.2),Z.lo,Z.h,q.reshape(-1,3)).reshape(q.shape[:-1]); dekat=(b<.003)&(np.cumsum(b>.006,-1)>0); mk=np.where(dekat.any(-1),o[np.argmax(dekat,-1)],9.)      # jarak ke badan: kain lengan tidak masuk ke dada
    R[-1]=R[0]; R=np.concatenate([R[:-1]]*3); R=np.maximum(N.gaussian_filter(R,halus,mode='nearest'),R-.0012)[nt-1:2*(nt-1)+1]; g=RG((t,S_),R,bounds_error=False,fill_value=None); gm=RG((t,S_),np.minimum(N.minimum_filter(mk,3,mode='nearest'),9.),bounds_error=False,fill_value=None)
    def r(a,x,o=0.): a,x,o=np.broadcast_arrays(np.asarray(a,float),np.asarray(x,float),np.asarray(o,float)); k=np.stack([np.mod(a,2*np.pi),np.clip(x,s0,s1)],-1).reshape(-1,2); r0=g(k).reshape(a.shape); return np.minimum(r0+o,np.maximum(gm(k).reshape(a.shape),r0))
    def T(a,x,o=0.): a,x,o=np.broadcast_arrays(np.asarray(a,float),np.asarray(x,float),np.asarray(o,float)); return fc(x)+r(a,x,o)[...,None]*(np.cos(a)[...,None]*fu(x)+np.sin(a)[...,None]*fv(x))
    T.r=r; T.pusat=lambda a,x:fc(x)+.35*r(a,x)[...,None]*(np.cos(a)[...,None]*fu(x)+np.sin(a)[...,None]*fv(x)); return T
def celah(F,a0,b0,L,w,h,arah=0.,fa=1.,fb=1.,nu=13,nv=7,kerut=3.,benih=0,bentuk=.55,rb=.0011,ob=.0006):
    """satu celah berisi puff kain. F(a,b,o) permukaan; fa,fb = meter per satuan a dan b di titik itu; arah = sudut celah dari sumbu b (derajat).
    Hasil (puff, [bibir]): jala puff yang mengembung keluar dan dua tepi celah"""
    rg=np.random.default_rng(benih); ph=rg.uniform(0,6.28,3); c_,s_=np.cos(W(arah)),np.sin(W(arah)); ke=lambda x,y,o:F(a0+(x*c_+y*s_)/fa,b0+(-x*s_+y*c_)/fb,o)
    p=np.sin(np.linspace(-np.pi/2,np.pi/2,nu)); c=np.sin(np.linspace(-np.pi/2,np.pi/2,nv)); A,C=np.meshgrid(c,p); lb=np.clip(1-np.abs(C)**2.2,0,1)**bentuk; x=A*w*lb*(1+.10*np.sin(C*kerut*2+ph[0])); y=C*L/2; tg=np.sqrt(np.clip(1-A**2,0,1)); o=-.0012+(h+.0012)*tg*lb**.8*(1+.22*np.sin(C*kerut*np.pi+ph[1]+A*1.3)+.10*np.sin(C*kerut*5.3+ph[2]-A*2)); S=ke(x,y,o); m=kisi(S); ref=ke(x,y,o+.01)-S; ok=(m[1].reshape(S.shape)*ref).sum()>0; uv=np.stack([y,x],-1).reshape(-1,2)*6
    puff=(m[0],m[1] if ok else -m[1],m[2] if ok else m[2][:,::-1],uv); k=Kaku(); e=np.linspace(-1,1,max(5,nu*3//5)); e=np.sin(e*np.pi/2); l=np.clip(1-np.abs(e)**2.2,0,1)**bentuk
    for sg in(1,-1): k.pipa('b',ke(sg*w*l,e*L/2,ob+0*e),rb,ns=4)
    return puff,k.hasil()['b']
def celah_banyak(Z,nm,puff,bibir,F,daftar,lengan=None,sisi='dua',K=None,**k):
    """daftar: (a, b, panjang, setengah lebar, tinggi, arah). lengan = T dari tabung_penuh: jalanya ikut lengan; kalau tidak, kaku di badan atau kaki. sisi kaki: 'kiri' | 'kanan' | 'dua' (cermin)"""
    e=1e-3; P1,B1,C1,D1=[],[],[],[]
    for i,(a,b,L,w,h,ar) in enumerate(daftar):
        a_,b_=np.array([a]),np.array([b]); fa=np.linalg.norm(F(a_+e,b_,0.)-F(a_-e,b_,0.))/(2*e); fb=np.linalg.norm(F(a_,b_+e,0.)-F(a_,b_-e,0.))/(2*e); p,q=celah(F,a,b,L,w,h,ar,fa,fb,benih=i,**k); P1.append(p); B1.append((q[0],q[1],q[2],np.zeros((len(q[0]),2)) if len(q)<4 or q[3] is None else q[3]))
        if lengan is not None: P0=lengan.pusat(a_,b_)[0]; d=u_(lengan.pusat(a_,b_+.02)[0]-P0); C1+=[P0+((x[0]-P0)@d)[:,None]*d+.45*((x[0]-P0)-((x[0]-P0)@d)[:,None]*d) for x in(p,)]; D1+=[P0+((x[0]-P0)@d)[:,None]*d+.45*((x[0]-P0)-((x[0]-P0)@d)[:,None]*d) for x in(q,)]
    for n,ms,cs in((f'{nm}__{puff}',P1,C1),(f'{nm}__{bibir}' if bibir else None,B1,D1)):
        if not n: continue
        m=sambung(ms)
        if lengan is not None: pasang_lengan(Z,n,m,np.concatenate(cs),sisi)
        else:
            T=K or Z.K
            if sisi!='kanan': T.tambah(n,m)
            if sisi!='kiri': T.tambah(n,cermin([m])[0])
def jaga_jarak(daftar,F,r):      # buang celah yang terlalu dekat satu sama lain atau tersangkut di lekuk
    P_=[];H_=[]
    for d in daftar:
        p=F(np.array([d[0]]),np.array([d[1]]),0.)[0]
        if all(np.linalg.norm(p-q)>r for q in P_): P_.append(p); H_.append(d)
    return H_
# ---------------- bulu unta ----------------
def bulu_unta(K,nm,titik_,w,atas=(0,1,0),n=64,benih=0,turun=.45,batang=None,tebal=1.):
    """satu helai bulu unta: batang melengkung lewat titik_, umbai lembut di dua sisi yang terkulai di ujungnya. w = setengah lebar; atas = arah muka bulu. Bahannya harus dua sisi: Z.BH[bahan]['dua']=True"""
    rg=np.random.default_rng(benih); q=np.array(titik_,float); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]; f=Cs(L,q) if len(q)>2 else (lambda x:q[0]+(q[1]-q[0])*(np.asarray(x)/L[-1])[...,None]); s=np.linspace(0,L[-1],25); c=f(s); K.pipa(batang or nm,c,np.interp(s/L[-1],[0,.7,1],[.0016,.0011,.0005]),ns=4); d=u_(np.gradient(c,axis=0)); up=np.array(atas,float); sb=u_(np.cross(d,up)); mk=np.cross(sb,d); LB=[]
    for i in range(n):
        x=.06+.94*(i+.5)/n; cc=f(x*L[-1]); j=min(int(x*24),24); lb=w*np.interp(x,[0,.10,.35,.75,.93,1],[.35,.75,1.,1.,.85,.55])
        for sg in(1,-1):
            l=lb*rg.uniform(.84,1.08); m_=rg.uniform(.45,.75)*(1+.9*max(x-.8,0)/.2); e=np.linspace(0,1,5); p=cc+(sg*sb[j]*l*np.sin(e*1.25)[:,None]/np.sin(1.25)+d[j]*(l*m_*e**1.2)[:,None]+mk[j]*(l*(.30*np.sin(e*2.2)-turun*e**2.4+.06*rg.normal()*e))[:,None]); t=np.gradient(p,axis=0); lbr=np.array([.0022,.0036,.0040,.0032,.0008])*tebal*(.9+.35*rg.random())*max(1.,64/n); ar=u_(np.cross(u_(t),mk[j])); Q=np.stack([p-ar*lbr[:,None],p+mk[j]*.0009,p+ar*lbr[:,None]],1); a=kisi(Q); k=(a[1]*mk[j]).sum()>0; LB.append((a[0],a[1] if k else -a[1],a[2] if k else a[2][:,::-1]))
    K.isi(nm,LB)
# ---------------- senjata ----------------
def bilah_garis(K,nm,garis,tajam,tb=.0030,lereng=.16,h=.0055,teb=.0003,tinggi=None):
    """kepala senjata pipih dari garis tepi (x,y). tajam: daftar ruas [(p,q),...] yang diasah tipis; tinggi(x,y): tulang atau soket tambahan (m). Dua muka simetris di z"""
    def jr(x,y):
        r=np.full(np.shape(x),9.)
        for a,b in tajam: a,b=np.array(a,float),np.array(b,float); ab=b-a; t=np.clip(((x-a[0])*ab[0]+(y-a[1])*ab[1])/(ab@ab),0,1); r=np.minimum(r,np.hypot(x-a[0]-t*ab[0],y-a[1]-t*ab[1]))
        return r
    tz=lambda x,y:.0002+tb*(1-np.exp(-1.25*lereng*jr(x,y)/tb))+(tinggi(x,y) if tinggi else 0)
    for sg in(1,-1): lembar_garis(K,nm,lambda x,y,o=0.,sg=sg:np.stack(np.broadcast_arrays(x,y,sg*(tz(np.asarray(x,float),np.asarray(y,float))+np.asarray(o))),-1),garis,teb,lambda Q,sg=sg:0*Q+[0,0,sg*1.],h=h)
    g=np.asarray(garis,float); g2=np.roll(g,-1,0); A,B=[],[]      # tutup sisi tumpul
    for a,b in zip(g,g2):
        n=max(2,int(np.hypot(*(b-a))/h)); e=np.linspace(0,1,n+1)[:,None]; p=a+(b-a)*e; z=tz(p[:,0],p[:,1])+teb; S=np.stack([np.c_[p,-z],np.c_[p,z]],1); m=kisi(S); nr=np.array([b[1]-a[1],-(b[0]-a[0]),0.]); luas=((g[:,0]*g2[:,1]-g2[:,0]*g[:,1]).sum()); nr=nr*np.sign(luas); k=(m[1]*nr).sum()>0; A.append((m[0],m[1] if k else -m[1],m[2] if k else m[2][:,::-1]))
    K.isi(nm,A)
def busur_panjang(B,T_=.99,tinggi=.150,tanduk='tanduk',kayu='kayu_yew',kayu2='gubal',tali='tali_busur'):
    """busur panjang yew bertali: punggung (kayu muda yang pucat) menjauhi pemakai (+z), tali lurus di belakang (-z). Genggaman di 0"""
    n=97; t=np.linspace(-1,1,n); k=1.72; z=(np.cos(np.abs(t)**1.12*np.arccos(0)*.62)-1); z=z/(z[-1])*-tinggi; y=np.cumsum(np.r_[0,np.sqrt(np.maximum((2*T_/(n-1))**2-np.diff(z)**2,1e-9))]); y-=y.mean(); p=np.stack([0*y,y,z],1); a=np.abs(t); wx=np.interp(a,[0,.15,.5,.8,.97,1],[.0175,.0172,.0150,.0115,.0070,.0062]); wn=np.interp(a,[0,.15,.5,.8,.97,1],[.0165,.0162,.0138,.0108,.0068,.0062]); tt=u_(np.gradient(p,axis=0)); nn=u_(np.cross([1.,0,0],tt)); nn=nn*np.sign(nn[:,2:3])      # nn ke punggung busur (+z)
    def setengah(nm,e,f): S=p[:,None]+(wx[:,None]*np.cos(e))[...,None]*np.array([1.,0,0])+(wn[:,None]*f(e))[...,None]*nn[:,None]; S=np.concatenate([S,S[:,:1]],1); m=kisi(S); V=m[1]; kb=((m[0].reshape(S.shape)-p[:,None]).reshape(-1,3)*V).sum()>0; B.tambah(nm,(m[0],V if kb else -V,m[2] if kb else m[2][:,::-1]))
    setengah(f'busur__{kayu}',np.linspace(0,2*np.pi,15)[:-1],lambda e:np.where(np.sin(e)>0,.52*np.sin(e),np.sin(e))); e=np.linspace(.12,np.pi-.12,9); S=p[:,None]+(wx[:,None]*1.012*np.cos(e))[...,None]*np.array([1.,0,0])+(wn[:,None]*(.56*np.sin(e)+.015))[...,None]*nn[:,None]; m=kisi(S); V=m[1]; kb=(V.reshape(S.shape)*nn[:,None]).sum()>0; B.tambah(f'busur__{kayu2}',(m[0],V if kb else -V,m[2] if kb else m[2][:,::-1]))
    for i,sg in((-1,1),(0,-1)):      # ujung tanduk bertakik
        q=p[i]; d=tt[i]*sg; B.pipa(f'busur__{tanduk}',np.array([q-d*.040,q-d*.020,q,q+d*.018,q+d*.034-nn[i]*.004]),[.0072,.0080,.0078,.0058,.0012],ns=10); B.pipa(f'busur__{tali}',q-d*.004+.0082*(np.cos(np.linspace(0,2*np.pi,15)[:-1])[:,None]*np.array([1.,0,0])+np.sin(np.linspace(0,2*np.pi,15)[:-1])[:,None]*nn[i]),.0013,True,ns=5)
    a_,b_=p[0]+tt[0]*.004-nn[0]*.0082,p[-1]-tt[-1]*.004-nn[-1]*.0082; B.pipa(f'busur__{tali}',np.array([a_,(a_+b_)/2,b_]),.0015,ns=6); m_=(a_+b_)/2; B.pipa(f'busur__{tali}',np.array([m_-[0,.055,0],m_,m_+[0,.055,0]]),.0021,ns=6); return p
# ---------------- Irlandia ----------------
def pedang_cincin(K,nm='pedang',GP=.060,logam='besi_tempa',gagang='gagang'):
    """gagang pedang Irlandia: bonggol berupa cincin terbuka dengan tangkai bilah yang lewat di tengahnya, palang berujung pipih melebar"""
    gagang_pedang(K,f'{nm}__{gagang}',GP=GP,w=.0130,t=.0098); e=np.linspace(0,2*np.pi,41)[:-1]; R=.0245; c=np.array([0,-GP-R-.001,0]); S=c+R*(np.cos(e)[:,None]*[1.,0,0]+np.sin(e)[:,None]*[0,1.,0]); a=np.linspace(0,2*np.pi,9)[:-1]; n=(S-c)/R; G=S[:,None]+n[:,None]*(.0042*np.cos(a))[None,:,None]+np.array([0,0,1.])*(.0070*np.sin(a))[None,:,None]; G=np.concatenate([G,G[:1]]); G=np.concatenate([G,G[:,:1]],1); m=kisi(G); kb=((m[0].reshape(G.shape)-np.r_[S,S[:1]][:,None]).reshape(-1,3)*m[1]).sum()>0; K.tambah(f'{nm}__{logam}',(m[0],m[1] if kb else -m[1],m[2] if kb else m[2][:,::-1]))
    K.pipa(f'{nm}__{logam}',np.array([[0,-GP+.004,0],[0,-GP-.02,0],[0,-GP-2*R-.004,0],[0,-GP-2*R-.011,0]]),[.0052,.0040,.0046,.0030],ns=8)
    x=np.linspace(-1,1,33); h=.0052+.0085*np.clip((np.abs(x)-.66)/.34,0,1)**1.2+.0030*np.exp(-(x/.12)**2); t=.0078-.0044*np.clip((np.abs(x)-.60)/.40,0,1); ujung=np.sqrt(np.clip((1-np.abs(x))/.03,.03,1)); balok(K,f'{nm}__{logam}',x*1.,h*ujung,t*ujung,3.2,nn=14,ke=lambda Q:np.stack([Q[...,1]*.098,.008+Q[...,0]+.006*Q[...,1]**2,Q[...,2]],-1))
def kapak_sparth(K,nm,yk,YP,r=.0150,logam='baja',kayu='kayu_tombak',hias='besi_tempa'):
    """kapak galloglass: mata panjang yang hampir lurus di punggung dan melengkung di sisi tajam, bertangkai sepanjang orang"""
    y=np.linspace(YP,yk+.050,40); K.loft(f'{nm}__{kayu}',y,0.,r*np.interp(y,[YP,YP+.03,yk],[.95,1.04,.98]),r*np.interp(y,[YP,YP+.03,yk],[.95,1.04,.98]),nj=14)
    a=np.linspace(-1,1,25); mata=[(.118-.052*abs(q)**2.1*(1 if q>0 else .80),(.150 if q>0 else .135)*q) for q in a]; atas=[(.060,.118),(.040,.072),(.026,.040),(.012,.030)]; bawah=[(.012,-.030),(.026,-.036),(.044,-.062),(.062,-.100)]; g=[(-.016,-.030)]+bawah+mata+atas+[(-.016,.030)]
    bilah_garis(K,f'{nm}__{logam}',[(x,y+yk) for x,y in g],[((mata[i][0],mata[i][1]+yk),(mata[i+1][0],mata[i+1][1]+yk)) for i in range(len(mata)-1)],tb=.0042,lereng=.11,h=.0060)
    bubut(K,f'{nm}__{logam}',[yk-.031,yk-.030,yk+.030,yk+.031],[r,r+.0042,r+.0042,r],22); bubut(K,f'{nm}__{hias}',[YP-.002,YP-.001,YP+.05,YP+.051],[.0006,r*1.02+.0016,r*1.04+.0016,r],18)
    for s_ in(1,-1): K.lembar(f'{nm}__{hias}',lambda u,v,s_=s_:np.stack(np.broadcast_arrays(.0065*np.asarray(u),yk-.030-.20*np.asarray(v),s_*(r*1.03+.0006)*np.sqrt(1-(.0065*np.asarray(u)/r)**2)),-1),np.linspace(-1,1,5),np.linspace(0,1,13),0.,.0016,lambda Q,s_=s_:0*Q+[0,0,s_]); paku(K,f'{nm}__{logam}',np.array([[0,yk-.030-q,s_*(r*1.03+.0022)] for q in(.05,.11,.17)]),np.array([[0,0,s_*1.]]*3),.0034,.0018)
# ---------------- Mary Rose ----------------
def anak_panah_mr(T,nm='anak',L=.78):
    """anak panah perang: batang poplar 78 cm menebal ke dada, bulu angsa panjang, mata besi kecil berkait; dipegang di tengah, mata ke bawah"""
    q=Kaku(); c=np.array([0,.30,0]); q.pipa(f'{nm}__kayu_panah',np.array([c,c-[0,L*.3,0],c-[0,L*.8,0],c-[0,L,0]]),[.0042,.0048,.0062,.0052],ns=8); q.pipa(f'{nm}__tanduk',np.array([c-[0,.045,0],c-[0,.001,0]]),.0045,ns=8)
    for i in range(3): e=np.array([np.cos(i*2.094),0,np.sin(i*2.094)]); u=np.linspace(0,1,9); S=np.stack([c-[0,.026,0]-np.array([0,1,0])*(.180*u)[:,None]+e*.0038,c-[0,.026,0]-np.array([0,1,0])*(.180*u)[:,None]+e*(.0045+.0125*np.clip(1-u,0,1)**.55*np.clip(u/.05,.2,1))[:,None]],1); m=kisi(S); q.isi(f'{nm}__bulu_panah',[m[:3],(m[0],-m[1],m[2][:,::-1])])
    for y in np.linspace(.030,.200,15): e=np.linspace(0,2*np.pi,9)[:-1]; q.pipa(f'{nm}__madder',np.stack([.0048*np.cos(e),0*e+.30-y,.0048*np.sin(e)],1),.0005,True,ns=3)
    yb=.30-L; g=[(0,-.046),(.0062,-.012),(.0125,.012),(.0125,.016),(.0045,.002),(-.0045,.002),(-.0125,.016),(-.0125,.012),(-.0062,-.012)]; bilah_garis(q,f'{nm}__besi_tempa',[(x,y+yb-.010) for x,y in g],[((0,yb-.056),(.0125,yb+.004)),((0,yb-.056),(-.0125,yb+.004))],tb=.0028,lereng=.5,h=.0035); q.pipa(f'{nm}__besi_tempa',np.array([[0,yb-.030,0],[0,yb-.005,0],[0,yb+.030,0]]),[.0022,.0050,.0062],ns=8)
    [T.tambah(n,m) for n,m in q.hasil().items()]
def kantong_panah(K,nm='panah',R=.068,L=.52,n=24,tonjol=.27,benih=5):
    """24 anak panah menembus cakram kulit berlubang; di bawahnya kantong kain berserut yang diikat. Mulut di y=0, dasar di +y (digantung terbalik)"""
    rg=np.random.default_rng(benih); P_=[(0,0)]+[(R*.34*np.cos(a),R*.34*np.sin(a)) for a in np.arange(5)*2*np.pi/5]+[(R*.62*np.cos(a),R*.62*np.sin(a)) for a in np.arange(8)*2*np.pi/8+.3]+[(R*.86*np.cos(a),R*.86*np.sin(a)) for a in np.arange(10)*2*np.pi/10]; P_=P_[:n]
    for x,z in P_:
        y0=-tonjol-rg.uniform(0,.015); c=np.array([x*1.10,y0,z*1.10]); d=u_(np.array([x,.02,z])-c); K.pipa(f'{nm}__kayu_panah',np.array([c,c+(np.array([x,.02,z])-c)*.5,[x,.02,z]]),[.0040,.0046,.0050],ns=5); a=u_(np.cross(d,[.3,.1,.9])); b=np.cross(d,a); f0=rg.uniform(0,2)
        for i in range(3): e=np.cos(f0+i*2.094)*a+np.sin(f0+i*2.094)*b; u=np.linspace(0,1,5); q=c+d*(.022+.165*u)[:,None]; S=np.stack([q+e*.0036,q+e*(.0042+.0115*np.clip(1-u,0,1)**.55*np.clip(u/.05,.3,1))[:,None]],1); m=kisi(S); K.isi(f'{nm}__bulu_panah',[m[:3],(m[0],-m[1],m[2][:,::-1])])
    bubut(K,f'{nm}__kulit_cakram',[-.0030,-.0028,.0028,.0030],[.0005,R,R,.0005],40); e=np.linspace(0,2*np.pi,49)[:-1]; K.pipa(f'{nm}__tepi_sepatu',np.stack([R*np.cos(e),0*e,R*np.sin(e)],1),.0034,True,ns=6)
    for x,z in P_: e=np.linspace(0,2*np.pi,9)[:-1]; K.pipa(f'{nm}__tepi_sepatu',np.stack([x+.0058*np.cos(e),0*e-.0032,z+.0058*np.sin(e)],1),.0009,True,ns=3)
    y=np.linspace(.002,L,34); u=y/L; r=np.interp(u,[0,.05,.5,.86,.90,.93,1],[R*1.01,R*1.03,R*.98,R*.80,R*.34,R*.24,R*.46]); a=np.linspace(0,2*np.pi,49); k=r[:,None]*(1+(.030*np.sin(a*9+2*u[:,None]*3)+.02*np.sin(a*4+5*u[:,None]))*ss((u-.06)/.3)[:,None]+.10*np.sin(a*12)*np.exp(-((u-.93)/.06)**2)[:,None]); S=np.stack([k*np.cos(a),np.repeat(y[:,None],49,1),k*np.sin(a)],-1); m=kisi(S); ok=(m[1]*(m[0]*[1,0,1])).sum()>0; K.isi(f'{nm}__kantong',[(m[0],m[1] if ok else -m[1],m[2] if ok else m[2][:,::-1]),(m[0],-m[1] if ok else m[1],m[2][:,::-1] if ok else m[2])])
    for y_,rr in((.016,R*1.03),(L*.925,R*.27)): K.pipa(f'{nm}__tali_kulit',np.stack([rr*np.cos(e),0*e+y_,rr*np.sin(e)],1),.0026,True,ns=6)
def belati_ballock(K,nm='belati',LB=.27,GP=.050,kayu='boxwood'):
    """belati berpegangan kayu dengan dua bulatan di pangkal; sarung kulit dengan pisau kecil di saku luarnya"""
    g=sarung_pedang(K,LB,[(0,.0135),(.5,.0105),(.9,.0050),(1,.0006)],logam='besi_tempa',gelang=(.030,),nm=nm,gelang_h=.005,ujung=.028)
    for s_ in(1,-1): K.bola(f'{nm}__{kayu}',np.array([s_*.0125,.0035,0]),.0145,(1.,.95,.92),2)
    y=np.linspace(-GP*2,.006,26); u=(y+GP*2)/(GP*2); w=np.interp(u,[0,.06,.16,.45,.85,1],[.0040,.0155,.0160,.0112,.0108,.0125]); balok(K,f'{nm}__{kayu}',y,w,w*.90,2.,nn=14); bubut(K,f'{nm}__kuningan',[-GP*2-.0035,-GP*2-.003,-GP*2+.001],[.0006,.0062,.0070],12)
    K.pipa(f'{nm}__boxwood',np.array([[-.004,.030,.0125],[-.004,-.006,.0150],[-.004,-.040,.0160]]),[.0030,.0042,.0050],ns=8); K.pipa(f'{nm}__kulit_sarung',np.array([[-.004,.022,.0110],[-.004,.05,.0108],[-.003,.12,.0085]]),[.0066,.0060,.0030],ns=8); return g
# ---------------- landsknecht ----------------
def gagang_katzbalger(K,nm='katzbalger',GP=.045):
    """gagang Katzbalger: palang besi berpilin berbentuk huruf S (hampir angka delapan), bonggol kuningan melebar seperti ekor ikan"""
    gagang_pedang(K,f'{nm}__gagang',GP=GP*.86,w=.0125,t=.0100); y0=.010; e=np.linspace(0,1,64)
    for sg in(1,-1):      # satu busur tiap sisi: keluar sepanjang x lalu membelok kembali ke belakang bilah
        a=np.pi*1.72*e; r=.0385; x=sg*(.0385-.0385*np.cos(a)); z=sg*r*np.sin(a)*.92; p=np.stack([x,y0+0*a,z],1); d=u_(np.gradient(p,axis=0)); u=np.array([0,1.,0]); v=np.cross(d,u); ph=e*26; S=p[:,None]+sum((lambda ang:.0036*(1+.20*np.cos(3*(ang-ph[:,None])))[...,None]*(np.cos(ang)[...,None]*u+np.sin(ang)[...,None]*v[:,None]))(np.linspace(0,2*np.pi,13)[None]+0*e[:,None]) for _ in(0,)); m=kisi(S); kb=((m[0].reshape(S.shape)-p[:,None]).reshape(-1,3)*m[1]).sum()>0; K.tambah(f'{nm}__besi_tempa',(m[0],m[1] if kb else -m[1],m[2] if kb else m[2][:,::-1])); K.bola(f'{nm}__besi_tempa',p[-1],.0066,(1,1,1),1)
    K.bola(f'{nm}__besi_tempa',[0,y0,0],.0100,(1.5,.62,1.15),2); bubut(K,f'{nm}__besi_tempa',[-GP*.86-.004,-GP*.86-.003,-GP*.86+.003,-GP*.86+.004],[.0090,.0118,.0118,.0090],16)
    yb=-GP*.86-.004; u=np.linspace(0,1,20); hw=np.interp(u,[0,.15,.45,.75,.92,1],[.0108,.0104,.0118,.0230,.0330,.0345]); tt=np.interp(u,[0,.4,.8,1],[.0096,.0092,.0110,.0120]); a=np.linspace(0,2*np.pi,41); sq=lambda v,p:np.sign(v)*np.abs(v)**p; L_=.058
    S=np.stack([hw[:,None]*sq(np.cos(a),.85),yb-L_*u[:,None]-.012*np.clip(np.abs(np.cos(a)),0,1)**2*u[:,None]**4*-1+.0*a,(tt[:,None]*(1+.10*np.cos(a*14)*u[:,None]**2))*sq(np.sin(a),.85)],-1); S=np.concatenate([S,(S[-1:]*[.0,1,.0]+[0,-.003,0])*1.]); m=kisi(S); c=S.mean(1,keepdims=True); kb=((S-c).reshape(-1,3)*m[1]).sum()>0; K.tambah(f'{nm}__kuningan',(m[0],m[1] if kb else -m[1],m[2] if kb else m[2][:,::-1])); K.bola(f'{nm}__kuningan',[0,yb-L_+.002,0],.0058,(1,.9,1),1)
def pedang_dua_tangan(K,nm='pedang',LB=1.16,YB=.085,YP=-.335):
    """pedang dua tangan sekitar 1525: gagang panjang, palang melengkung berujung gulung, dua kait tangkis di pangkal bilah. Tangan kanan di 0"""
    lb=[(0,.0200),(.10,.0200),(.13,.0265),(.6,.0235),(.92,.0190),(.975,.0110),(1,.0004)]; bilah_pedang(K,f'{nm}__baja',LB,lb,tb=.0034,YB=YB,jenis='intan',n=60); y=np.linspace(YB-.006,YB+.150,24); balok(K,f'{nm}__gagang',y,.0188+0*y,.0066+.0003*np.sin(y*900),2.6,nn=14)
    yk=YB+.160      # kait tangkis
    for sg in(1,-1): g=[(0,-.012),(.014,-.012),(.030,.002),(.052,.030),(.030,.022),(.016,.018),(0,.018)]; bilah_garis(K,f'{nm}__baja',[(sg*x,y_+yk) for x,y_ in g],[((sg*.014,yk-.012),(sg*.030,yk+.002)),((sg*.030,yk+.002),(sg*.052,yk+.030)),((sg*.052,yk+.030),(sg*.030,yk+.022))],tb=.0042,lereng=.35,h=.006)
    e=np.linspace(-1,1,61); x=.150*e; yy=YB-.010+.040*e**2; p=np.stack([x,yy,0*x],1); K.pipa(f'{nm}__besi_tempa',p,np.interp(np.abs(e),[0,.08,.5,1],[.0092,.0074,.0060,.0052]),ns=10); K.bola(f'{nm}__besi_tempa',[0,YB-.008,0],.0135,(1.5,.95,1.05),2)
    for sg in(1,-1): a=np.linspace(0,2*np.pi*1.15,26); r=.0135*(1-a/a[-1]*.62); c=p[-1 if sg>0 else 0]; q=np.stack([c[0]-sg*(.0135-r*np.cos(a)*1.)+sg*0,c[1]+r*np.sin(a),0*a],1); K.pipa(f'{nm}__besi_tempa',q,np.interp(a/a[-1],[0,1],[.0052,.0036]),ns=8); th=np.linspace(0,2*np.pi,29)[:-1]; K.pipa(f'{nm}__besi_tempa',np.stack([0*th+.0,YB-.008+.030*np.cos(th)*.5,sg*(.030+.0*th)+sg*.022*np.sin(th)],1),.0036,True,ns=6)      # cincin samping
    y=np.linspace(YP,YB-.014,90); u=(y-YP)/(YB-YP); w=np.interp(u,[0,.35,.45,.55,1],[.0118,.0132,.0168,.0145,.0140])+.0005*np.sin(y*1250); balok(K,f'{nm}__gagang',y,w,w*.90,2.,nn=14)
    for y_ in(YP+.14,YP+.19): bubut(K,f'{nm}__tali_kulit',[y_-.006,y_-.004,y_+.004,y_+.006],[.0160,.0192,.0192,.0160],16)
    y=np.linspace(0,1,16); bubut(K,f'{nm}__besi_tempa',YP+.004-.058*y,np.interp(y,[0,.08,.3,.6,.85,.93,1],[.0120,.0130,.0215,.0235,.0130,.0070,.0006]),18); return lb
def topi_landsknecht(H,topi,kain1,kain2,bulu1,bulu2,batang,haube='linen',R0=.098,R1=.215,miring=(-15.,13.),ns_=10,nm='topi'):
    """topi lebar: piringan kain bercelah yang dipakai miring di atas topi dalam, dengan bulu unta berkeliling. miring = (ke belakang, ke samping) derajat"""
    K=H.Z.K; H.kubah(haube,teb=.0022,gulung=.0022,lapis=None,nm='haube'); q=H.tahap(nm,30,[0,.14,-.03]); a,b=W(miring[0]),W(miring[1]); Rx=np.array([[1,0,0],[0,np.cos(a),-np.sin(a)],[0,np.sin(a),np.cos(a)]]); Rz=np.array([[np.cos(b),-np.sin(b),0],[np.sin(b),np.cos(b),0],[0,0,1]]); M=Rz@Rx; c=np.array([0,H.Yb+.040,H.CZ-.012]); ke=lambda P_:np.asarray(P_,float)@M.T+c
    dasar=lambda t,r:.010*np.sin(3*t+.7)*(r/R1)**2+.006*np.sin(7*t)*(r/R1)**3-.10*np.clip(r-R0,0,1)**1.3      # piringan bergelombang, tepinya sedikit turun
    def cakram(bh,o,sg,r0,r1,t0,t1,nt,nr): t,r=np.meshgrid(np.linspace(t0,t1,nt),np.linspace(r0,r1,nr),indexing='ij'); S=ke(np.stack([r*np.sin(t),dasar(t,r)+o*sg+0*r,r*np.cos(t)],-1)); m=kisi(S); k=((m[1]@M)[:,1].sum())*sg>0; K.tambah(f'{q}__{bh}',(m[0],m[1] if k else -m[1],m[2] if k else m[2][:,::-1],np.stack([r*np.sin(t),r*np.cos(t)],-1).reshape(-1,2)*6)); return t,r
    cakram(topi,.0020,1,.0,R0+.004,0,2*np.pi,61,7); cakram(topi,.0020,-1,.060,R0+.004,0,2*np.pi,61,5)
    for i in range(ns_):      # juring kain bergantian dua warna, tepinya membulat, dengan celah di antaranya
        t0,t1=2*np.pi*(i+.045)/ns_,2*np.pi*(i+.955)/ns_; bh=kain1 if i%2 else kain2; ta=np.linspace(0,1,17); ra=np.linspace(0,1,9); A,B_=np.meshgrid(ta,ra,indexing='ij'); t=t0+(t1-t0)*A; rm=R1*(1-.16*np.abs(2*A-1)**3.2+.006*np.sin(i*2.1)); r=R0-.004+(rm-R0+.004)*B_; an=.0045*np.sin(np.pi*A)*B_+.0016*(i%2)
        for sg in(1,-1):
            S=ke(np.stack([r*np.sin(t),dasar(t,r)+an+sg*.0019,r*np.cos(t)],-1)); m=kisi(S); k=((m[1]@M)[:,1].sum())*sg>0; K.tambah(f'{q}__{bh}',(m[0],m[1] if k else -m[1],m[2] if k else m[2][:,::-1],np.stack([r*np.sin(t),r*np.cos(t)],-1).reshape(-1,2)*6))
        E=np.r_[np.c_[0*ra,ra],np.c_[ta,0*ta+1][1:],np.c_[0*ra+1,ra[::-1]][1:]]; t=t0+(t1-t0)*E[:,0]; rm=R1*(1-.16*np.abs(2*E[:,0]-1)**3.2+.006*np.sin(i*2.1)); r=R0-.004+(rm-R0+.004)*E[:,1]; an=.0045*np.sin(np.pi*E[:,0])*E[:,1]+.0016*(i%2); K.pipa(f'{q}__{topi}',ke(np.stack([r*np.sin(t),dasar(t,r)+an,r*np.cos(t)],-1)),.0026,ns=6)
    t=np.linspace(0,2*np.pi,73); v=np.linspace(0,1,13); A,V=np.meshgrid(t,v,indexing='ij'); rr=(R0-.010)*np.interp(V,[0,.15,.45,.70,.88,1],[.96,1.06,1.10,.96,.62,.0])*(1+.020*np.sin(A*11)*np.sin(np.pi*V)); S=ke(np.stack([rr*np.sin(A),.001+.074*np.interp(V,[0,.15,.45,.70,.88,1],[0,.25,.66,.92,1.02,1.03])+.004*np.sin(2*A+1)*V,rr*np.cos(A)],-1)); m=kisi(S); k=((m[1]@M)[:,1].sum())>0; K.tambah(f'{q}__{topi}',(m[0],m[1] if k else -m[1],m[2] if k else m[2][:,::-1],np.stack([A*.095,V*.1],-1).reshape(-1,2)*6))
    e=np.linspace(0,2*np.pi,61)[:-1]; K.pipa(f'{q}__{kain2}',ke(np.stack([(R0-.004)*np.sin(e),.0075+0*e,(R0-.004)*np.cos(e)],1)),.0050,True,ns=7)
    q=H.tahap('bulu',20,[0,.22,-.04]); up=M@np.array([0,1.,0])
    for i in range(11):      # bulu unta melingkari tepi topi, ujungnya terkulai keluar
        t0=2*np.pi*i/11+.15; dt=.62; P_=[]
        for s_,(r,h) in zip((0,.25,.5,.75,1.),((R0-.006,.012),(R0+.040,.024),(R0+.082,.028),(R1-.004,.020),(R1+.030,-.012))): tt=t0+dt*s_; P_.append([r*np.sin(tt),h+float(dasar(tt,min(r,R1))),r*np.cos(tt)])
        bulu_unta(K,f'{q}__{bulu2 if i%3==1 else bulu1}',ke(P_),.038,atas=up,n=44,benih=i,batang=f'{q}__{batang}',turun=.55)
# ---------------- Swiss ----------------
def gagang_degen(K,nm='degen',GP=.048,kayu='kayu_gg',logam='besi_tempa'):
    """gagang baselard atau Schweizerdegen: kayu berbentuk huruf I, palang atas dan bawah melengkung berlapis besi"""
    y=np.linspace(-GP,GP+.004,30); u=np.abs(y/GP); w=.0112+.0040*np.clip(u-.62,0,1)**1.2*3; balok(K,f'{nm}__{kayu}',y,w,.0095+.0012*np.clip(u-.6,0,1)*2,2.6,nn=16); paku(K,f'{nm}__{logam}',np.array([[0,q,s_*.0095] for q in(-.020,.020) for s_ in(1,-1)]),np.array([[0,0,s_*1.] for q in(1,2) for s_ in(1,-1)]),.0028,.0014)
    for y0,sg,L_ in((GP+.006,1,.040),(-GP-.006,-1,.034)):
        x=np.linspace(-1,1,25); uj=np.sqrt(np.clip((1-np.abs(x))/.08,.05,1))
        balok(K,f'{nm}__{kayu}',x*1.,.0060*uj,.0100*uj,2.8,nn=14,ke=lambda Q,y0=y0,sg=sg,L_=L_:np.stack([Q[...,1]*L_,y0+Q[...,0]-sg*.009*Q[...,1]**2,Q[...,2]],-1)); balok(K,f'{nm}__{logam}',x*1.,.0016*uj,.0104*uj,2.8,nn=12,ke=lambda Q,y0=y0,sg=sg,L_=L_:np.stack([Q[...,1]*L_*1.02,y0+sg*.0070+Q[...,0]-sg*.009*Q[...,1]**2,Q[...,2]],-1))
def halberd(K,nm,yk,YP,r=.0150,kayu='kayu_tombak',logam='baja',hias='besi_tempa'):
    """halberd Swiss akhir abad ke-15 menurut Met 48.149.34: kepala 33 cm, mata trapesium miring, ujung tusuk tegak, kait segitiga di punggung. yk = pangkal kepala"""
    y=np.linspace(YP,yk+.010,40); K.loft(f'{nm}__{kayu}',y,0.,r*np.interp(y,[YP,YP+.042,YP+.075,yk-.06,yk],[.78,.94,1.02,.94,.86]),r*np.interp(y,[YP,YP+.042,YP+.075,yk-.06,yk],[.78,.94,1.02,.94,.80]),nj=8,pang=3.)
    s=.329/5.45; P=lambda x,y_:(x*s,y_*s+yk-.055)      # satuan gambar: lihat notes.md; x ke arah mata
    g=[P(-.33,0),P(.33,0),P(.34,.22),P(1.0,.12),P(2.18,-.02+.10),P(2.22,1.2),P(2.05,2.6),P(1.70,4.0-.55),P(.42,3.25),P(.37,3.6),P(.25,4.6),P(.02,5.45),P(-.16,4.6),P(-.50,3.35),P(-.86,2.62),P(-.80,2.50),P(-2.35,1.45),P(-1.10,1.42),P(-.98,1.2),P(-.96,.42),P(-.62,.22),P(-.34,.10)]
    tj=[(P(2.18,.08),P(2.22,1.2)),(P(2.22,1.2),P(2.05,2.6)),(P(2.05,2.6),P(1.70,3.45)),(P(.42,3.25),P(.37,3.6)),(P(.37,3.6),P(.25,4.6)),(P(.25,4.6),P(.02,5.45)),(P(.02,5.45),P(-.16,4.6)),(P(-.16,4.6),P(-.50,3.35)),(P(-.80,2.50),P(-2.35,1.45)),(P(-2.35,1.45),P(-1.10,1.42))]
    rusuk=lambda x,y_:np.interp(y_,[yk-.055,yk+.05,yk+.16,yk+.275],[.0050,.0050,.0042,.0008])*np.exp(-(x/np.interp(y_,[yk-.055,yk+.05,yk+.16,yk+.275],[.0140,.0130,.0085,.0040]))**2)
    bilah_garis(K,f'{nm}__{logam}',g,tj,tb=.0034,lereng=.13,h=.0050,tinggi=rusuk)
    K.loft(f'{nm}__{logam}',[yk-.056,yk-.055,yk-.030,yk+.030,yk+.080,yk+.115,yk+.135],0.,[r*.95,r+.0036,r+.0032,r+.0016,.0125,.0072,.0010],[r*.95,r+.0036,r+.0032,r+.0006,.0110,.0062,.0010],nj=20)      # soket: selongsong yang menyempit jadi tulang ujung tusuk
    c=np.array(P(1.35,.95)); u=np.linspace(0,2*np.pi,5)
    for s_ in(1,-1):      # salib kecil yang dilubangi di mata (di sini: cekungan gelap)
        for w,h_ in((.0088,.0030),(.0030,.0088)): K.lembar(f'{nm}__besi_gelap',lambda a,b,w=w,h_=h_,s_=s_:np.stack(np.broadcast_arrays(c[0]+w*np.asarray(a),c[1]+h_*np.asarray(b),s_*(.0038+(.00005 if w>h_ else 0))),-1),np.linspace(-1,1,3),np.linspace(-1,1,3),0.,.0003,lambda Q,s_=s_:0*Q+[0,0,s_])
    for s_ in(1,-1):      # bilah besi panjang yang dipaku sepanjang tangkai
        K.lembar(f'{nm}__{hias}',lambda u_1,v,s_=s_:np.stack(np.broadcast_arrays(s_*(r*.93+.0008)*np.ones_like(np.asarray(u_1)*1.),yk-.050-.36*np.asarray(v),.0062*np.asarray(u_1)*(1-.3*np.asarray(v))),-1),np.linspace(-1,1,3),np.linspace(0,1,13),0.,.0018,lambda Q,s_=s_:0*Q+[s_,0,0]); paku(K,f'{nm}__{logam}',np.array([[s_*(r*.93+.0024),yk-.070-q,0] for q in(0,.10,.20,.31)]),np.array([[s_*1.,0,0]]*4),.0034,.0018)
    bubut(K,f'{nm}__{hias}',[YP-.045,YP-.040,YP-.002,YP+.040,YP+.041],[.0006,.0045,.0135,r*1.13,r*1.00],16)
# ---------------- Granada ----------------
def email_bulat(K,q,p,n_,r,warna='email_hijau',isi=True,dudukan='email_merah',puncak=None,panjang=1.):
    """keping enamel kecil: dudukan merah, muka hijau, titik putih segitiga di tengah. puncak = arah ujung runcing (bentuk tetes)"""
    a=u_(np.cross(n_,[0,1.,0] if abs(n_[1])<.9 else [1.,0,0])) if puncak is None else u_(puncak-n_*(puncak@n_)); b=np.cross(n_,a); e=np.linspace(0,2*np.pi,15)[:-1]; rr=np.ones(14) if puncak is None else 1+.55*np.exp(-((np.mod(e+np.pi,2*np.pi)-np.pi)/.38)**2); rr=rr*1.
    def cakram(k,o,bh): P_=p+n_*o+(r*k*rr*np.cos(e))[:,None]*a*panjang+(r*k*np.sin(e))[:,None]*b; V=np.vstack([P_,p+n_*(o+r*.07)]); i=np.arange(14); f=np.c_[i,(i+1)%14,0*i+14]; s=np.cross(V[1]-V[0],V[14]-V[0])@n_; K.tambah(f'{q}__{bh}',(V,np.repeat(n_[None],15,0),f if s>0 else f[:,::-1])); return P_
    P_=cakram(1.,.0008,dudukan); K.pipa(f'{q}__{dudukan}',P_,.0008,True,ns=4); cakram(.76,.0011,warna)
    if isi: [K.bola(f'{q}__email_putih',p+n_*.0017+r*.36*(np.cos(t)*a+np.sin(t)*b),r*.15,(1,1,1),0) for t in np.arange(3)*2.094+.5]; K.bola(f'{q}__email_putih',p+n_*.0017,r*.11,(1,1,1),0)
def bunga_email(H,daftar,nm='enamel',urut=14):
    """bunga enamel di kubah: (sudut derajat, tinggi f, jumlah kelopak, jari-jari m). Kelopak berbentuk tetes yang ujungnya ke tengah"""
    K=H.Z.K; q=H.tahap(nm,urut,[0,.05,.12])
    for t,f,n,R in daftar:
        ke=di_atas(lambda a,b:H(a,b),W(t),f,0.,lambda Q:Q-[0,H.Yb,H.CZ]); n_=u_(H.n(np.array([W(t)]),np.array([f])))[0]; c=ke(np.array([0,0,.0008])); email_bulat(K,q,c,n_,.0085,'email_hijau')
        for i in range(n): a=2*np.pi*i/n; p=ke(np.array([R*.80*np.cos(a),R*.80*np.sin(a),.0010])); n2=ke(np.array([R*.8*np.cos(a),R*.8*np.sin(a),.011]))-p; email_bulat(K,q,p,u_(n2),.0062 if n<10 else .0056,'email_hijau' if i%3 else 'email_biru',puncak=c-p)
        e=np.linspace(0,2*np.pi,49)[:-1]; K.pipa(f'{q}__emas_helm',ke(np.stack([R*1.16*np.cos(e)*(1+.045*np.cos(n*e)),R*1.16*np.sin(e)*(1+.045*np.cos(n*e)),0*e+.0008],1)),.0006,True,ns=4)
def email_tunggal(H,daftar,nm='enamel',urut=14):
    K=H.Z.K; q=H.tahap(nm,urut,[0,.05,.12])
    for i,(t,f) in enumerate(daftar): p=H(np.array([W(t)]),np.array([f]),.0008)[0]; email_bulat(K,q,p,u_(H.n(np.array([W(t)]),np.array([f])))[0],.0072,'email_hijau' if i%2==0 else 'email_merah',dudukan='email_merah' if i%2==0 else 'email_hijau')
def pedang_jineta(K,nm,LB,lb,GP=.048,bilah=True):
    """pedang jineta: bilah lurus beralur, pelindung tangan yang lengannya turun sejajar bilah, gagang tiga bagian dengan gading di tengah, bonggol buah pir"""
    if bilah: bilah_pedang(K,f'{nm}__baja',LB,lb,tb=.0028,jenis='alur')
    balok(K,f'{nm}__gading',np.linspace(-GP*.60,GP*.55,16),.0112+.0016*np.cos(np.linspace(-2,2,16)),.0098,2.,nn=16)
    for y0,y1 in((-GP,-GP*.60),(GP*.55,GP+.004)): bubut(K,f'{nm}__emas',[y0,y0+.002,(y0+y1)/2,y1-.002,y1],[.0110,.0135,.0124,.0135,.0110],18)
    y=-GP-np.array([0,.004,.010,.022,.034,.043,.050,.062,.076,.082]); bubut(K,f'{nm}__emas',y,[.0070,.0085,.0150,.0215,.0195,.0120,.0068,.0052,.0035,.0006],22)
    for k in range(8): a=k*np.pi/4; e=np.linspace(.008,.040,7); rr=np.interp(e,[.010,.022,.034,.043],[.0150,.0215,.0195,.0120])+.0004; K.pipa(f'{nm}__email_hijau' if k%2 else f'{nm}__email_merah',np.stack([rr*np.cos(a),-GP-e,rr*np.sin(a)],1),.0011,ns=4)
    yb=GP+.004; g=[(0,yb),(.016,yb),(.030,yb+.006),(.040,yb+.018),(.045,yb+.036),(.049,yb+.062),(.050,yb+.088),(.046,yb+.098),(.036,yb+.098),(.033,yb+.088),(.0315,yb+.060),(.0295,yb+.048),(.014,yb+.046),(.0,yb+.056)]; G=g+[(-x,y_) for x,y_ in g[::-1] if x>0]
    tb=lambda x,y_:.0108+.0012*np.cos(np.asarray(x)*400)*np.cos(np.asarray(y_)*330)
    for s_ in(1,-1): lembar_garis(K,f'{nm}__emas',lambda x,y_,o=0.,s_=s_:np.stack(np.broadcast_arrays(x,y_,s_*(tb(x,y_)+np.asarray(o))),-1),G,.0006,lambda Q,s_=s_:0*Q+[0,0,s_*1.],rim=True,rr=.0011,h=.0050)
    P_=np.array(G); E=np.concatenate([a+(b-a)*np.linspace(0,1,5)[:-1,None] for a,b in zip(P_,np.roll(P_,-1,0))]); E=np.vstack([E,E[:1]]); S=np.stack([np.c_[E,0*E[:,0]-.0108],np.c_[E,0*E[:,0]+.0108]],1); m=kisi(S); K.isi(f'{nm}__emas',[m[:3],(m[0],-m[1],m[2][:,::-1])])
    for s_ in(1,-1):      # bintang dan keping enamel
        n_=np.array([0,0,s_*1.])
        for x,y_,r,b in((0,yb+.026,.0095,'email_hijau'),(.022,yb+.030,.0055,'email_merah'),(-.022,yb+.030,.0055,'email_merah'),(.041,yb+.060,.0055,'email_hijau'),(-.041,yb+.060,.0055,'email_hijau'),(.042,yb+.080,.0042,'email_merah'),(-.042,yb+.080,.0042,'email_merah')): email_bulat(K,nm,np.array([x,y_,s_*(float(tb(x,y_))+.0008)]),n_,r,b,dudukan='email_merah' if b!='email_merah' else 'email_hijau')
def adarga(S,A=.375,B1=.445,TK=.006,nm='perisai'):
    """perisai kulit dua cuping: dua elips bertumpuk dengan lekuk di tengah atas dan bawah, tulang tegak di tengah. Ukuran menurut KHM C 195: 89 x 75 cm"""
    a=np.linspace(0,2*np.pi,181)[:-1]; c0,ax=.110,A-.110; el=lambda x,y:np.minimum(((x-c0)/ax)**2,((x+c0)/ax)**2)+0*y
    def r_(t):      # tepi luar gabungan dua elips dalam arah t
        q=[]
        for s_ in(1,-1):
            dx,dy=np.sin(t),np.cos(t); bb=B1*1.0; AA=(dx/ax)**2+(dy/bb)**2; BB=-2*dx*s_*c0/ax**2; CC=(c0/ax)**2-1; d=BB**2-4*AA*CC; q.append((-BB+np.sqrt(np.maximum(d,0)))/(2*AA))
        return np.maximum(*q)
    r=r_(a)*(1+.030*np.cos(a)*np.abs(np.sin(a))); G=np.stack([r*np.sin(a),r*np.cos(a)],1); z=lambda x,y:-.060*(np.asarray(x)/A)**2-.020*(np.asarray(y)/B1)**2+.011*np.exp(-(np.asarray(x)/.016)**2)
    F=lambda x,y,o=0.:np.stack(np.broadcast_arrays(x,y,z(x,y)+np.asarray(o)),-1); lembar_garis(S,f'{nm}__adarga',lambda x,y,o=0.:F(x,y,np.asarray(o)-TK),G,TK,lambda Q:0*Q+[0,0,1.],h=.019); E=F(G[:,0],G[:,1],-TK/2); S.pipa(f'{nm}__adarga_tepi',E,.0058,True,ns=8)
    for k,rr,b in((.955,.0011,'sulam'),(.925,.0008,'sulam')): S.pipa(f'{nm}__{b}',F(G[:,0]*k,G[:,1]*k,.0008),rr,True,ns=4)
    y=np.linspace(-.36,.36,61)
    for sg in(1,-1): S.pipa(f'{nm}__sulam',F(0*y+sg*.020,y,.0006),.0008,ns=4)
    for sg in(1,-1):      # empat simpul tali pegangan yang tembus ke muka, dengan rumbai
        for y0 in(.075,-.075):
            p=F(np.array([sg*.052]),np.array([y0]),.001)[0]; bubut(S,f'{nm}__emas',[.0,.0016,.0040,.0052],[.0135,.0135,.0075,.0006],18,R=np.array([[1.,0,0],[0,0,-1.],[0,1.,0]]),T=p)
            if y0<0: bulu_t=[S.pipa(f'{nm}__rumbai',np.array([p+[0,-.004,.004],p+[x*.3,-.030,.006],p+[x,-.075,.004+.002*(i%2)]]),[.0022,.0016,.0010],ns=4) for i,x in enumerate(np.linspace(-.012,.012,9))]
    zb=lambda x,y:z(x,y)-TK; q=np.linspace(-1,1,41)      # sisi dalam: bingkai sulaman geometris dan dua pegangan berbantal
    for w_,h_ in((.115,.155),(.105,.145)): P_=np.array([(-w_,h_),(w_,h_),(w_*.72,-h_),(-w_*.72,-h_)]); L=np.concatenate([u+(v-u)*np.linspace(0,1,12)[:-1,None] for u,v in zip(P_,np.roll(P_,-1,0))]); S.pipa(f'{nm}__sulam',np.stack([L[:,0],L[:,1],zb(L[:,0],L[:,1])-.0006],1),.0012,True,ns=4)
    for k in(.90,.80,.70): S.pipa(f'{nm}__sulam',np.stack([G[:,0]*k,G[:,1]*k,zb(G[:,0]*k,G[:,1]*k)-.0006],1),.0011,True,ns=4)
    for t in np.arange(0,2*np.pi,np.pi/12):
        rr=float(r_(np.array([t]))[0])*.85; cx,cy=rr*np.sin(t),rr*np.cos(t)
        for f0 in(0,np.pi/4): e=np.arange(5)*np.pi/2+f0+.0; L=np.stack([cx+.017*np.cos(e),cy+.017*np.sin(e)],1); L=np.concatenate([u+(v-u)*np.linspace(0,1,4)[:-1,None] for u,v in zip(L[:-1],L[1:])]); S.pipa(f'{nm}__sulam',np.stack([L[:,0],L[:,1],zb(L[:,0],L[:,1])-.0006],1),.0008,True,ns=4)
    yy=np.linspace(-1,1,25)
    for sg in(1,-1): gz=zb(sg*.052,0)-.002-.058*np.sqrt(np.clip(1-yy**2,0,1))**.8; S.pipa(f'{nm}__tali_pegangan',np.stack([sg*(.052-.050*np.sqrt(np.clip(1-yy**2,0,1))**.8),.078*yy,gz+sg*.0],1),.0068,ns=9)
    D=lambda x,y:di_dalam(np.stack([np.ravel(x),np.ravel(y)],1)*.98,G).reshape(np.shape(x)); return D,(lambda x,y:zb(np.clip(x,-A,A),np.clip(y,-B1,B1))-.004)
# ---------------- pelat dan pita di dada yang mulus ----------------
def muka_halus(Z,depan=1,x1=.15,y0=-.62,y1=-.17,halus=(3.,3.),lebih=0.):
    """seperti muka_badan, tetapi permukaannya dihaluskan dan tidak pernah masuk ke bawah lapisan di bawahnya: untuk pelat tumpuk dan pita kain. F(x,y,o) dengan o sepanjang arah luar"""
    F=Z.muka_badan(depan); x=np.linspace(-x1,x1,61); y=np.linspace(y0,y1,91); X,Y=np.meshgrid(x,y,indexing='ij'); z=F(X,Y,0.)[...,2]*depan; g=N.gaussian_filter(z,halus,mode='nearest'); g=g+N.gaussian_filter(N.maximum_filter(np.maximum(z-g,0),5),halus,mode='nearest')+lebih; I=RG((x,y),g,bounds_error=False,fill_value=None); e=1e-3
    def H(a,b,o=0.):
        a,b,o=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float),np.asarray(o,float)); k=lambda p,q:I(np.stack([p,q],-1).reshape(-1,2)).reshape(p.shape); n=u_(np.stack([-(k(a+e,b)-k(a-e,b))/(2*e),-(k(a,b+e)-k(a,b-e))/(2*e),0*a+1],-1)); p=np.stack([a,b,k(a,b)],-1)+n*o[...,None]; p[...,2]*=depan; return p
    return H
def pasang_hasta(Z,K2,sisi='kiri'):
    """benda kaku di lengan bawah kiri (atau cerminnya di kanan), ikut tulang hasta. Salinan kecil dari africa/kit.py, karena kit itu tidak bisa dimuat bersama kit Yunani tanpa akal-akalan"""
    for n,m in K2.hasil().items():
        q=sambung([(m if sisi=='kiri' else cermin([m])[0])[:4]]); B_=np.zeros((len(m[0]),nb)); B_[:,ix['hasta_'+('ki' if sisi=='kiri' else 'ka')]]=1
        if n in Z.J: Z.J[n]=sambung([Z.J[n],q]); Z.W[n]=np.concatenate([Z.W[n],B_])
        else: Z.J[n]=q; Z.W[n]=B_
def telapak(Z,nm,bahan,tinggi=.030):
    """bagian kaki dari celana ketat yang bertelapak: dipanggil sebelum Z.celana, supaya kulit manekin tidak terlihat di bukaan sepatu. Kembalikan topeng kulit, pasang lagi ke Z.W['_kaki'] sesudah Z.sepatu"""
    Z.sepatu(nm,bahan,tinggi=tinggi,tebal=.0054,jarak=.0008,miring=-.004,n=5200); Z.J.pop(f'{nm}__sol',None); return Z.W['_kaki']
def rapatkan_telapak(Z,nm,bahan,tinggi):
    """dipanggil sesudah Z.sepatu: muka luar telapak di bawah bukaan sepatu ditarik ke kaki, supaya tidak berbintik di kulit sepatu. tinggi = tinggi sepatu dari mata kaki"""
    k=f'{nm}__{bahan}'; m=Z.J[k]; v=np.array(m[0],float); n_=np.asarray(m[1],float); naik_=np.stack([sampel(Z.dT,Z.lo,Z.h,v+e)-sampel(Z.dT,Z.lo,Z.h,v-e) for e in np.eye(3)*.004],-1); naik_/=np.maximum(np.linalg.norm(naik_,axis=1,keepdims=True),1e-9)
    tarik=.0042*ss((yA+tinggi-.004-v[:,1])/.007)*((n_*naik_).sum(1)>.2); print('rapatkan telapak',nm,'titik',int((tarik>0).sum()),'dari',len(v)); Z.J[k]=(v-n_*tarik[:,None],)+tuple(m[1:])
