# Alat bersama zirah Eropa 1280-1390: basinet satu cangkang dengan tirai rantai, moncong runcing, lambang Inggris dan Prancis, sepatu besi runcing, goedendag.
# Dipakai dari workshop/models/<id>/build.py; baris pertama menjalankan europe/plate.py (yang memuat greek/kit.py dan eastern/kit.py). Semua ukuran dalam meter.
exec(compile(open('/home/claude/zirah/bengkel/europe/plate.py').read(),'europe/plate.py','exec'))
_bc2=lambda *a:np.broadcast_arrays(*[np.asarray(x,float) for x in a])
# ---------------- helm ----------------
RUNCING=[(0,1),(.14,.985),(.32,.90),(.52,.74),(.72,.49),(.89,.215),(1,.035)]
class Basinet(Helm):
    """basinet dari satu lembar tanpa sambungan. tepi: [(sudut dari depan, y tepi bawah)]; di bawah Yb dindingnya hampir tegak"""
    def __init__(s,Z,tepi,AX=.1040,AF=.1220,AB=.1290,CZ=-.003,Yb=.042,Yt=.226,pang=2.1,profil=RUNCING,condong=-.016,masuk=.012,leher=.010,teb=.0016):
        super().__init__(Z,AX,AF,AB,CZ,Yb,Yt,profil,pang,None,condong); s.tp=Pc(*map(np.array,zip(*[(float(a),float(b)) for a,b in tepi]))); s.rim=lambda t:s.yb(t)-s.Yb; s.masuk,s.leher,s.teb=masuk,leher,teb
        g=np.linspace(0,1,400); s._vg,s._gg=s.v_(g),g; a=np.linspace(0,180,1441); y=s.tp(a); L=np.r_[0,np.cumsum(np.hypot(np.diff(a)*.0021,np.diff(y)))]; s._ta,s._tl=a,L/L[-1]
    def yb(s,t): return s.tp(np.clip(q_(t),0,180))
    def geser(s,t,d): a=q_(t); return -s.masuk*np.clip(d/.13,0,1)*np.clip((100-a)/45,0,1)+s.leher*np.clip((d-.03)/.10,0,1)**2*ss((a-95)/50)
    def jari(s,t,y):      # jari-jari dinding menurut sudut dan ketinggian
        t,y=_bc2(t,y); d=np.clip(s.Yb-y,0,1); g=np.interp(np.clip((y-s.Yb)/(s.Yt-s.Yb),0,1),s._vg,s._gg); return s.Re(t)*np.maximum(s.r_(g),1e-4)+s.geser(t,d)
    def muka(s,t,y,o=0.): t,y,o=_bc2(t,y,o); r=s.jari(t,y)+o; v=np.clip((y-s.Yb)/(s.Yt-s.Yb),0,1); return np.stack([r*np.sin(t),y,s.CZ+r*np.cos(t)+s.condong*v**1.6],-1)
    def dasar(s,t,f):
        t,f=_bc2(t,f); yb=s.yb(t); dn=np.maximum(s.Yb-yb,0); x=f*(dn+s.LP); low=x<dn; g=np.clip((x-dn)/s.LP,0,1); v=np.where(low,0,s.v_(g)); y=np.where(low,yb+x,s.Yb+(s.Yt-s.Yb)*v); r=np.where(low,s.Re(t)+s.geser(t,s.Yb-y),s.Re(t)*np.maximum(s.r_(g),1e-4)); return np.stack([r*np.sin(t),y,s.CZ+r*np.cos(t)+s.condong*v**1.6],-1)
    def n(s,t,f): e=2e-3; t,f=_bc2(t,f); f=np.clip(f,e,1-3e-3); m=u_(np.cross(s.dasar(t+e,f)-s.dasar(t-e,f),s.dasar(t,f+e)-s.dasar(t,f-e))); return m*np.sign((m*((s.dasar(t,f)-[0,0,s.CZ])*[1,.25,1]-[0,s.Yb*.25,0])).sum(-1,keepdims=True)+1e-9)
    def sudut(s,n=129):      # sudut keliling yang lebih rapat di tempat tepi berbelok
        e=np.linspace(0,1,n//2+1); a=np.interp(e,s._tl*.75+s._ta/180*.25,s._ta); return W(np.r_[-a[::-1],a[1:]])
    def cangkang(s,bahan,nu=113,nv=27,gulung=.0019,jns=None,lapis='linen',nm='kubah'):
        q=s.tahap(nm,50,[0,.14,-.02]); t=s.sudut(nu); f=np.r_[0,np.linspace(.02,1-2e-3,nv-1)]; s.putar(f'{q}__{bahan}',s,t,f,s.teb); gulung and s.K.pipa(f'{q}__{jns or bahan}',s(t[:-1],0*t[:-1],s.teb*.5),gulung,True,ns=7)
        if lapis: q=s.tahap('dalam',90,[0,0,0]); s.putar(f'{q}__{lapis}',lambda a,b,o:s(a,b,o),s.sudut(49),np.linspace(.03,1-4e-3,11),.0016,-.0040)
        return s
    def garis_tepi(s,a0,n,jarak=.007,o=0.,a1=180.):      # titik berjarak sama di sepanjang tepi dari sudut a0 ke belakang, digeser ke dalam; sisi kiri
        a=np.linspace(a0,a1,900); R=.108; x,y=W(a)*R,s.tp(a); L=np.r_[0,np.cumsum(np.hypot(np.diff(x),np.diff(y)))]; e=np.linspace(0,L[-1],n); xi,yi=np.interp(e,L,N.gaussian_filter1d(x,18,mode='nearest')),np.interp(e,L,N.gaussian_filter1d(y,18,mode='nearest')); dx,dy=np.gradient(xi),np.gradient(yi); l=np.hypot(dx,dy); xi,yi=xi-dy/l*jarak,yi+dx/l*jarak; return xi/R,yi
    def aventail(s,bahan='rantai',rb=.165,lubang=((0,-.012),(.060,.072)),tebal=.0044,jarak=.0100,naik=.012,n=16000,tepi=None,pita='kulit_sabuk',paku_='kuningan',a0=47.,jumlah=17,nm='tirai',pusat=-.130,tutup_=.040,bawah=True):
        """tirai rantai yang menempel di luar tepi basinet, membingkai wajah, lalu jatuh ke bahu. lubang: bukaan wajah (pusat, setengah ukuran)"""
        q=s.tahap(nm,18,[0,-.18,-.02]); Z=s.Z; o=Z.iris(-.50); g,X,Y,Zz=o.g,o.X,o.Y,o.Z; t=np.arctan2(X,Zz-s.CZ); ta=np.linspace(0,np.pi,361); yb=s.yb(ta); ya=N.maximum_filter1d(yb,13,mode='nearest')+naik; at_=np.abs(t); yt=np.interp(at_,ta,ya).astype(F4); ye=np.interp(at_,ta,yb).astype(F4)
        rs=s.Re(t)+s.geser(t,np.clip(s.Yb-np.maximum(Y,ye),0,1))+s.teb; hlm=np.maximum(np.hypot(X,Zz-s.CZ)-rs,np.maximum(ye-.004-Y,Y-.075)).astype(F4); hlm=np.where(at_<W(a0-1.),.2,hlm)      # badan helm di ketinggian tepinya
        U=np.minimum(np.minimum(o.B,o.L),hlm); lepas=.0012+.0050*ss((-.105-Y)/.02); f=np.minimum(g.S(g.tutup(U,tutup_,.005,2,True),.007),np.minimum(U,g.S(hlm.astype(F4),.002))+lepas)-tebal-jarak*.5-.0016*ss((-.105-Y)/.02); f=f.astype(F4); (cx,cy),(rx,ry)=lubang; w_=np.where(Zz>-.005,1-np.sqrt((np.abs(X)/rx)**2.4+(np.abs(Y-cy)/ry)**2.4)**(1/1.2),-1.)*min(rx,ry); kl=np.where(Y>pusat+.02,-.05,np.sqrt(X**2+(Y-pusat)**2+(Zz+.01)**2)-rb); dep=np.where((Zz>0)&(at_<W(a0+4)),Y-.030,-1.); bt=mx(w_,Y-yt,kl,dep).astype(F4); Z.kulit(f'{q}__{bahan}',g,mx(f,-(f+tebal),bt),n)
        if tepi: Z.kulit(f'{q}__{tepi}',g,mx(f-.0012,-(f+tebal*.7),np.minimum(np.abs(kl+.004)-.004,np.abs(w_+.0025)-.0025),bt-.0006),5000)
        o.B[...]=np.minimum(o.B,mx(f,bt)); KF=Kulit(np.minimum(Z.B,.2),Z.lo,Z.h)
        if pita:
            tt,yy=s.garis_tepi(a0,61,.006); p=s.muka(tt,yy); d=np.stack([np.sin(tt),0*tt,np.cos(tt)],-1)
            for _ in range(10): h=sampel(np.minimum(Z.B,.2),Z.lo,Z.h,p); p=p+d*np.clip(.0016-h,-.003,.006)[:,None]
            p=N.gaussian_filter1d(p,1.2,axis=0,mode='nearest'); tg=np.gradient(p,axis=0); lb=u_(np.cross(u_(tg),d))
            for sg in(1,-1): M_=np.array([sg,1,1.]); s.K.isi(f'{q}__{pita}',[Sj.pita(p*M_,lb*M_,.0020,.0036)])
            i=np.linspace(1,59,jumlah); ip=lambda A:np.stack([np.interp(i,np.arange(61),A[:,c]) for c in range(3)],-1); P_,D_=ip(p),u_(ip(d))
            for sg in(1,-1):
                for a,b in zip(P_*[sg,1,1],D_*[sg,1,1]): s.K.pipa(f'{q}__{paku_}',np.array([a-b*.004,a+b*.0024]),np.array([.0026,.0024]),ns=7); s.K.bola(f'{q}__{paku_}',a+b*.0028,.0028,(1,1,1),1)
        return s
    def moncong(s,bahan,jarak=.0075,A=90.,atas=((0,.066),(50,.066),(78,.064),(90,.060)),bawah=((0,-.112),(30,-.108),(55,-.078),(76,-.006),(90,.026)),ujung=(-.040,.088),lebar=(.078,.078),mata=(.0060,.0125,.0600,.0026),mulut=(-.066,.016,.046,.0019),lubang=None,teb=.0016,pita=None,paku_='kuningan',engsel='besi_tempa',turun=.014,nu=101,nv=61,nm='topeng',rr=.0017):
        """penutup muka runcing yang berputar di pelipis. mata = (y, x dalam, x luar, setengah tinggi celah); lubang: [(x,y)]; ujung = (y, panjang)"""
        q=s.tahap(nm,12,[0,.02,.17]); ya=Pc(*map(np.array,zip(*[(W(a),b) for a,b in atas]))); yb=Pc(*map(np.array,zip(*[(W(a),b) for a,b in bawah]))); yc,LU=ujung; ax_,ay_=lebar
        def R0(t,y): return s.Re(t)+jarak+.004*np.clip((.02-y)/.10,0,1)
        def rel(x,y): d=np.sqrt((x/ax_)**2+((y-yc)/np.where(y>yc,ay_*1.05,ay_))**2+.0016)-.04; k=np.clip(1-d,0,1); return LU*k**1.06*(.72+.28*k),k
        def P_(t,y,o=0.):
            t,y,o=_bc2(t,y,o); r=R0(t,y); x=r*np.sin(t); h,k=rel(x,y); al=.0042*(np.exp(-((y-mata[0]-.0062)/.0032)**2)+np.exp(-((y-mata[0]+.0062)/.0032)**2))*ss((np.abs(x)-mata[1]+.008)/.010)*ss((mata[2]+.008-np.abs(x))/.012); return np.stack([x,y-turun*k**2,s.CZ+r*np.cos(t)+(h+al)*np.cos(t)**.5*(np.cos(t)>0) if False else s.CZ+r*np.cos(t)+h+al],-1)
        def nr(t,y): e=1.5e-3; m=u_(np.cross(P_(t+e,y)-P_(t-e,y),P_(t,y+e)-P_(t,y-e))); return m*np.sign((m*(P_(t,y)-[0,-.02,-.01])).sum(-1,keepdims=True))
        G=lambda t,y,o=0.:(lambda t,y,o:P_(t,y)+nr(t,y)*o[...,None])(*_bc2(t,y,o)); F=lambda u,v:(lambda t,v:P_(t,yb(np.abs(t))+(ya(np.abs(t))-yb(np.abs(t)))*v))(*_bc2(np.asarray(u,float)*W(A),v)); lu=lambda Q:Q-[0,-.02,-.01]; us=np.linspace(-1,1,nu); us=us*.55+us**3*.45; vs=np.linspace(0,1,nv); pelat(s.K,q,bahan,F,us,vs,teb,lu,rim=bahan,rr=rr); s.Gm=G; x2t=lambda x,y:np.arcsin(np.clip(x/R0(0.,y),-.99,.99))
        def celah(y0,x0,x1,h):
            for sg in(1,-1): s.K.lembar(f'{q}__lubang',lambda u,v:G(x2t(sg*(x0+(x1-x0)*(u+1)/2),y0),y0+h*v*np.sqrt(np.clip(1-np.abs(u)**8,.02,1)),teb+.0004),np.linspace(-1,1,25),np.linspace(-1,1,3),0.,.0002,lu,tepi=False)
        celah(mata[0],mata[1],mata[2],mata[3]); mulut and celah(mulut[0],mulut[1],mulut[2],mulut[3])
        if lubang: L=np.array(lubang,float); tt=x2t(L[:,0],L[:,1]); paku(s.K,f'{q}__lubang',G(tt,L[:,1],teb+.0003),nr(tt,L[:,1]),.0021,.0002)
        if pita:
            w=.0058; tt=W(np.linspace(-A+2,A-2,91))
            for yy in(ya(np.abs(tt))-w-.0016,yb(np.abs(tt))+w+.0016):
                p=G(tt,yy,teb+.0004); wd=u_(G(tt,yy+.002)-G(tt,yy-.002)); s.K.isi(f'{q}__{pita}',[Sj.pita(p,wd,.0010,w)]); e=W(np.linspace(-A+8,A-8,19)); yy2=np.interp(e,tt,yy); paku(s.K,f'{q}__{paku_}',G(e,yy2,teb+.0012),nr(e,yy2),.0019,.0013)
        for sg in(1,-1):      # poros di pelipis
            t0=W(sg*(A-6)); y0=float((ya(W(A-6))+yb(W(A-6)))/2); d=np.array([np.sin(t0),0,np.cos(t0)]); a=s.muka(np.array([t0]),np.array([y0]))[0]; b=G(np.array([t0]),np.array([y0]),teb)[0]; s.K.pipa(f'{q}__{engsel}',np.array([a,b+d*.0012]),.0046,ns=9); s.K.bola(f'{q}__{pita or engsel}',b+d*.0008,.0098,(.34,1,1),2); s.K.bola(f'{q}__{engsel}',b+d*.0038,.0032,(1,1,1),1)
        return s
    def mahkota(s,bahan='emas',y0=.060,tinggi=.016,n=16,batu=('batu_merah','batu_biru'),daun=.030,nm='mahkota'):      # gelang emas berdaun di atas alis
        q=s.tahap(nm,30,[0,.10,0]); t=np.linspace(-np.pi,np.pi,121); M_=lambda t,v:s.muka(t,y0+tinggi*v,s.teb+.0016); K=s.K; K.lembar(f'{q}__{bahan}',M_,t,np.linspace(0,1,5),0.,.0014,lambda Q:(Q-[0,0,s.CZ])*[1,0,1])
        for v in(0.,1.): K.pipa(f'{q}__{bahan}',M_(t[:-1],0*t[:-1]+v),.0017,True,ns=6)
        for i in range(n):
            a=2*np.pi*(i+.5*0)/n; b=M_(np.array([a]),np.array([.5]))[0]; d=np.array([np.sin(a),0,np.cos(a)]); K.bola(f'{q}__{batu[i%2]}',b+d*.0016,.0042,(1,1,1),1); e=np.linspace(0,2*np.pi,13)[:-1]; x=np.array([np.cos(a),0,-np.sin(a)]); K.pipa(f'{q}__{bahan}',b+d*.0016+np.outer(np.cos(e),x)*.0050+np.outer(np.sin(e),[0,1.,0])*.0050,.0009,True,ns=5); am=a+np.pi/n; p=M_(np.array([am]),np.array([.5]))[0]; dm=np.array([np.sin(am),0,np.cos(am)]); [K.bola(f'{q}__mutiara',p+dm*.0012+[0,z,0],.0017,(1,1,1),1) for z in(-.0035,.0035)]
            F=lambda u,v,o=0.:s.muka(a+np.asarray(u)/.100,y0+tinggi+np.asarray(v),s.teb+.0022+np.asarray(o)); h=daun*(1. if i%2==0 else .62)
            keping(K,f'{q}__{bahan}',F,0.,0.,[(x_*h,y_*h) for x_,y_ in((-.12,-.05),(.12,-.05),(.10,.28),(.34,.34),(.38,.55),(.20,.62),(.14,.80),(0,1.),(-.14,.80),(-.20,.62),(-.38,.55),(-.34,.34),(-.10,.28))],o=0.,teb=.0009)
        return s
def topi_bulat(Z,bahan='besi',AX=.100,AF=.120,AB=.122,Yb=.030,Yt=.150,tepi=None,teb=.0016,paku_=None,rim=None,**k):      # topi besi setengah bola
    H=Helm(Z,AX=AX,AF=AF,AB=AB,Yb=Yb,Yt=Yt,rim=tepi,**k); H.kubah(bahan,teb=teb,nu=97,nv=25,gulung=.0026); return H
# ---------------- sepatu besi runcing ----------------
def sabaton_lancip(Z,nm,bahan,n=11,sepatu=None,teb=.0013,ruang=.0034,mulai=.24,sampai=.985,paku_='besi_tempa',jns=None):
    """bilah melintang mengikuti bentuk sepatu runcing yang sudah dibuat"""
    V=np.concatenate([np.asarray(m[0]) for k,m in Z.J.items() if k.split('__')[0]==(sepatu or nm)]); V=V[V[:,0]>0]; p=V[V[:,1]<yF+.050][:,[0,2]]; c0=p.mean(0); w_,e_=np.linalg.eigh(np.cov(p.T)); d=e_[:,1]*np.sign(e_[1,1]); E_=np.array([d[1],-d[0]]); al=(V[:,[0,2]]-c0)@d; la=(V[:,[0,2]]-c0)@E_; a0,a1=((p-c0)@d).min(),((p-c0)@d).max(); L=a1-a0; sv=np.linspace(0,1,49); HW=[];TP=[];BT=[];CL=[]
    for s in sv:
        k=np.abs(al-(a0+L*s))<.007; kb=k&(V[:,1]<yF+.055)
        if kb.sum()<5: HW.append(np.nan);TP.append(np.nan);BT.append(np.nan);CL.append(np.nan); continue
        HW.append(np.ptp(la[kb])/2); CL.append((la[kb].max()+la[kb].min())/2); TP.append(V[k][:,1].max()-yF); BT.append(V[k][:,1].min()-yF)
    isi=lambda a:(lambda a,ok:np.interp(sv,sv[ok],a[ok]))(np.array(a),~np.isnan(a)); G1=lambda a:N.gaussian_filter1d(a,1.3,mode='nearest'); HW,CL,TP,BT=[isi(a) for a in(HW,CL,TP,BT)]; HW=np.maximum(G1(HW),HW-.0005)+ruang; CL=G1(CL); TP=np.maximum(G1(TP),TP-.0005)+ruang; TP=np.minimum(TP,np.interp(sv,[mulai,.40,.58,.78,1.],[.118,.090,.068,.056,.050])+ruang); BT=np.minimum(G1(BT),.030); I=lambda a,s:np.interp(s,sv,a)
    def F(a,s,o=0.):
        a,s,o=_bc2(a,s,o); th=a*np.pi/2; pg=2/2.5; y=np.sign(np.cos(th))*np.abs(np.cos(th))**pg; x=np.sign(np.sin(th))*np.abs(np.sin(th))**pg; hw,tp,cl,bt=I(HW,s)+o,I(TP,s)+o,I(CL,s),I(BT,s)+.003; k=a0+L*s; lt=cl+x*hw; rg=.10*(np.cos(th)**8)*.03; return np.stack([c0[0]+d[0]*k+E_[0]*lt,yF+bt+(tp+rg-bt)*y,c0[1]+d[1]*k+E_[1]*lt],-1)
    lu=lambda Q:(lambda k:np.stack([Q[...,0]-(c0[0]+d[0]*k),Q[...,1]-yF+.01,Q[...,2]-(c0[1]+d[1]*k)],-1))((Q[...,0]-c0[0])*d[0]+(Q[...,2]-c0[1])*d[1])
    def f(K2):
        us=rapat(-1,1,27); se=np.linspace(mulai,sampai,n+1)
        for i in range(n): s0,s1=se[i],min(se[i+1]+.30*(se[1]-se[0]),sampai); pelat(K2,nm,bahan,lambda a,v,s0=s0,s1=s1:F(a,s0+(s1-s0)*np.asarray(v),.0026*(1-np.asarray(v))+.0009*np.sin(np.pi*np.asarray(v))),us,np.linspace(0,1,4),teb,lu,rim=jns if i==0 else None,rr=.0016,sisi='a'); a=np.array([-.84,.84]); q=F(a,0*a+s0+.5*(se[1]-se[0]),.0036); paku_ and paku(K2,f'{nm}__{paku_}',q,lu(q),.0023,.0014)
        q=F(us,0*us+sampai,.0012); K2.pipa(f'{nm}__{bahan}',q,.0024,ns=6); ct=q.mean(0)+np.array([d[0],0,d[1]])*.011; ct[1]=yF+.45*(q[:,1].max()-yF); V_=np.concatenate([q,(q+ct+np.array([d[0],0,d[1]])*.004)/2,ct[None]]); m_=len(q); f_=[t for i in range(m_-1) for t in((i,i+1,m_+i),(i+1,m_+i+1,m_+i),(m_+i,m_+i+1,2*m_))]; f_=np.array(f_); nn=u_(V_-(ct-np.array([d[0],0,d[1]])*.03)); g_f=np.cross(V_[f_[:,1]]-V_[f_[:,0]],V_[f_[:,2]]-V_[f_[:,0]]); b_=(g_f*nn[f_[:,0]]).sum(1)<0; f_=np.where(b_[:,None],f_[:,::-1],f_); K2.tambah(f'{nm}__{bahan}',(V_,nn,f_))      # tutup ujung runcing
    Z.tiap_kaki(f); return F
# ---------------- lambang: gambar di kanvas PIL (satuan piksel) ----------------
def _gp(d,pts,t,w):      # garis tebal dengan ujung bulat; t boleh satu angka atau daftar
    p=halus_garis(pts,8); tt=np.interp(np.linspace(0,1,len(p)),np.linspace(0,1,len(np.atleast_1d(t))),np.atleast_1d(t)); q=np.concatenate([np.linspace(p[i],p[i+1],6) for i in range(len(p)-1)]); r=np.interp(np.linspace(0,1,len(q)),np.linspace(0,1,len(tt)),tt)/2
    for (x,y),e in zip(q,r): d.ellipse([x-e,y-e,x+e,y+e],fill=w)
def singa_jalan(im,c,w,warna='#d9a93f',gelap='#5a2c12',lidah=None):
    """singa berjalan dengan muka menghadap penonton, kaki depan kanan terangkat. c = pusat, w = panjang (piksel); menghadap kiri"""
    d=ImageDraw.Draw(im); P2=lambda q:[(c[0]+x*w,c[1]+y*w) for x,y in q]
    for lw,wr in((.030,gelap),(0.,warna)):
        g=lambda q,t:_gp(d,P2(q),(np.atleast_1d(t)+2*lw)*w if lw else np.atleast_1d(t)*w,wr)
        g([(.30,-.02),(.42,-.06),(.44,-.20),(.34,-.28),(.20,-.25),(.14,-.31)],[.050,.042,.036,.034,.036,.030]); g([(.14,-.31),(.05,-.33)],[.060,.030])
        g([(.28,.02),(.34,.13),(.27,.21),(.29,.28),(.22,.285)],[.15,.10,.058,.05,.05]); g([(.20,.04),(.16,.15),(.10,.21),(.11,.285),(.04,.29)],[.14,.09,.055,.05,.05])
        g([(-.20,.02),(-.17,.15),(-.20,.22),(-.19,.285),(-.26,.29)],[.14,.085,.055,.05,.05]); g([(-.24,.00),(-.36,.03),(-.44,-.03),(-.45,-.10),(-.50,-.12)],[.13,.080,.055,.05,.05])
        g([(-.24,-.06),(-.08,-.01),(.08,.0),(.26,-.01)],[.23,.20,.155,.20]); g([(-.27,-.13),(-.24,-.05)],[.26,.24])
        for a in np.linspace(0,2*np.pi,15)[:-1]: x,y=-.29+.125*np.cos(a),-.17+.125*np.sin(a); g([(-.29+.05*np.cos(a),-.17+.05*np.sin(a)),(x,y)],[.085,.040])
    g=lambda q,t,wr:_gp(d,P2(q),np.atleast_1d(t)*w,wr); k=.085; d.ellipse([c[0]+(-.29-k)*w,c[1]+(-.17-k)*w,c[0]+(-.29+k)*w,c[1]+(-.17+k)*w],fill=warna,outline=gelap,width=max(1,int(w*.012)))
    for x in(-.325,-.255): g([(x,-.19),(x,-.188)],.024,gelap)
    g([(-.29,-.17),(-.29,-.135)],.016,gelap); g([(-.315,-.118),(-.29,-.128),(-.265,-.118)],.012,gelap)
    for q in([(-.13,-.06),(.0,-.035),(.12,-.05)],[(.20,-.06),(.24,.02),(.22,.06)]): g(q,.010,gelap)
def lili(im,c,h,warna='#d9a93f',gelap='#7a5418'):      # bunga lili (fleur-de-lis), tinggi h
    d=ImageDraw.Draw(im); P2=lambda q:[(c[0]+x*h,c[1]+y*h) for x,y in q]; rp=halus_garis([(0,-.50),(0,-.50),(.13,-.26),(.10,-.04),(.05,.10),(.05,.10)],6); d.polygon(P2(list(rp)+[(-x,y) for x,y in rp[::-1]]),fill=warna)
    for s in(1,-1): _gp(d,P2([(s*.05,.10),(s*.10,-.10),(s*.26,-.23),(s*.37,-.12),(s*.32,.0)]),np.array([.07,.11,.14,.10,.04])*h,warna); _gp(d,P2([(s*.04,.12),(s*.08,.26),(s*.20,.30)]),np.array([.08,.07,.03])*h,warna)
    _gp(d,P2([(0,.10),(0,.30),(0,.46)]),np.array([.11,.11,.02])*h,warna); d.rectangle([c[0]-.17*h,c[1]+.07*h,c[0]+.17*h,c[1]+.145*h],fill=warna,outline=gelap)
def prancis_kuno(im,k,h,biru='#1f3a78',geser_=0.,**g):      # biru bertabur lili emas di kotak k=(x0,y0,x1,y1)
    d=ImageDraw.Draw(im); x0,y0,x1,y1=[int(a) for a in k]; q=Image.new('RGB',(x1-x0,y1-y0),biru); dx,dy=h*1.02,h*.80; i=0; y=-h*.05
    while y<y1-y0+h:
        x=(dx/2 if i%2 else 0)+geser_*dx
        while x<x1-x0+dx: lili(q,(x,y),h,**g); x+=dx
        y+=dy; i+=1
    im.paste(q,(x0,y0))
def inggris(im,k,w,merah='#a01f28',jarak=None,tengah=None,**g):      # merah bertiga singa emas berjalan
    d=ImageDraw.Draw(im); x0,y0,x1,y1=k; d.rectangle(k,fill=merah); h=(y1-y0)/3
    for i in range(3): singa_jalan(im,((x0+x1)/2 if tengah is None else tengah,y0+h*(i+.54)),w if np.isscalar(w) else w[i],**g)
def label_perak(im,x0,x1,y,h,w,warna='#dcdcd8',gelap='#77777a'):      # pita mendatar dengan tiga juntai, tanda putra sulung
    d=ImageDraw.Draw(im); d.rectangle([x0,y,x1,y+h],fill=warna)
    for a in(.08,.5,.92): c=x0+(x1-x0)*a; d.polygon([(c-w*.36,y+h-1),(c+w*.36,y+h-1),(c+w*.5,y+h+w*1.7),(c-w*.5,y+h+w*1.7)],fill=warna)
def timbul_benang(im,seed=3,kuat=.10):      # permukaan sulaman dan beludru yang tidak rata
    a=np.asarray(im).astype(float); r=np.random.default_rng(seed); h,w=a.shape[:2]; n1=N.gaussian_filter(r.normal(size=(h,w)),14); n1/=n1.std(); n2=N.gaussian_filter(r.normal(size=(h,w)),(.6,2.5)); n2/=n2.std(); return Image.fromarray(np.clip(a*(1+kuat*.5*n1+kuat*.5*n2)[...,None],0,255).astype('uint8'))
# ---------------- senjata ----------------
def goedendag(K,nm='goedendag',L=1.42,bawah=-.62,r0=.0165,r1=.0300,duri=.125,kayu='kayu_g',besi='besi',gelang='besi_tempa'):
    """gada panjang yang menebal ke atas, berujung duri besi bersegi dengan gelang penahan. genggaman di 0, panjang kayu L"""
    y=np.linspace(0,L,15); q=y/L; r=r0+(r1-r0)*np.clip((q-.10)/.90,0,1)**1.6; r[0]*=.80; K.loft(f'{nm}__{kayu}',np.r_[bawah+y,bawah+L+.003],0.,np.r_[r,.004],np.r_[r,.004]); yt=bawah+L
    for a,h in((-.052,.040),): t=np.array([0,.06,.94,1.]); K.loft(f'{nm}__{gelang}',yt+a+h*t+.010,0.,(r1+.0030)*np.array([.97,1,1,.97]),(r1+.0030)*np.array([.97,1,1,.97]))
    K.loft(f'{nm}__{gelang}',yt+np.array([-.004,.0,.0045,.0050]),0.,np.array([r1+.002,r1+.002,r1*.80,.004]),np.array([r1+.002,r1+.002,r1*.80,.004])); s=np.linspace(0,1,9); R=.0125*(1-s)**.85+.0006; a=np.arange(4)*np.pi/2+np.pi/4
    for i in range(4):      # empat muka duri
        u0,u1=a[i],a[(i+1)%4]; S=np.stack([np.stack([R*np.cos(u),yt+.004+duri*s,R*np.sin(u)],-1) for u in(u0,u1)],1); m=kisi(S); md=(u0+u1+(2*np.pi if u1<u0 else 0))/2; n_=np.array([np.cos(md),.1,np.sin(md)]); ok=(m[1]@n_).sum()>0; K.tambah(f'{nm}__{besi}',(m[0],np.repeat(u_(n_)[None],len(m[0]),0),m[2] if ok else m[2][:,::-1]))
    return bawah
def sabuk_taji(Z,nm,y=-.735,**k): Z.sabuk(nm,'kulit_sabuk',y=y,**k); return Z
# ---------------- barang di sabuk ----------------
def tas_kulit(K,nm,w=.150,h=.150,t=.050,kulit='kulit',tali='tali_kulit',logam=None):
    """tas kulit bertutup lipat; titik gantung di tepi atas (y=0), muka ke +z. Hasil: dua titik gantungan"""
    x=np.linspace(-1,1,25); v=np.linspace(0,1,17); wd=lambda v:w/2*(.86+.14*np.sin(np.pi*np.clip(v*.9+.1,0,1))); tp=lambda a,v:t*.5*np.clip(1-np.abs(a)**3,0,1)**.5*(.35+.65*np.sin(np.pi*np.clip(v*.80+.12,0,1)))
    for sg in(1,-1): K.lembar(f'{nm}__{kulit}',lambda a,v,sg=sg:(lambda a,v:np.stack([a*wd(v),-h*v*(1-.10*np.abs(a)**4),sg*(tp(a,v)+.0006)],-1))(*_bc2(a,v)),x,v,0.,.0018,lambda Q:0*Q+[0,0,float(sg)])
    K.lembar(f'{nm}__{kulit}',lambda a,v:(lambda a,v:np.stack([a*(wd(.0)+.004),.006-h*.58*v*(1-.16*np.abs(a)**2.2),tp(a,v*.58)*1.02+.0034],-1))(*_bc2(a,v)),x,np.linspace(0,1,11),0.,.0020,lambda Q:0*Q+[0,0,1.]); K.pipa(f'{nm}__{kulit}',np.stack([x*(wd(0.)+.002),0*x+.004,0*x],1),.0060,ns=8)
    z=float(tp(0.,.5))+.006; K.pipa(f'{nm}__{tali}',np.array([[0,-h*.50,z],[0,-h*.66,z+.001],[.004,-h*.80,z]]),.0019,ns=6); K.bola(f'{nm}__{tali}',[0,-h*.52,z+.001],.0052,(1,1,.7),1); return [[-w*.28,.006,0],[w*.28,.006,0]]
def zigzag(f,w=900,h=1700,n=9,gel=5,gelap='#1d1b1e',terang='#e6dfcd',tebal=.5,seed=4):      # jalur zigzag mendatar seperti kain di Cantiga 63
    im=Image.new('RGB',(w,h),terang); d=ImageDraw.Draw(im); p=h/n; x=np.linspace(0,w,gel*2+1); a=w/gel/2*.95
    for i in range(-2,n+3): y=i*p; z=[(q,y+(a if k%2 else 0)) for k,q in enumerate(x)]; d.polygon(z+[(q,r+p*tebal) for q,r in z[::-1]],fill=gelap)
    timbul_benang(im,seed,.07).save(f); return im
def hitung(Z,batas=3000):      # jumlah segitiga tiap bagian, yang besar saja
    D={}; [D.__setitem__(n,D.get(n,0)+len(m[2])) for S in(Z.J,Z.K.hasil()) for n,m in S.items()]; print('SEGITIGA',sum(D.values()),sorted([(v,k) for k,v in D.items() if v>batas],reverse=True))
_selesai0=Zirah.selesai
def _selesai_h(s,*a,**k): hitung(s); return _selesai0(s,*a,**k)
Zirah.selesai=_selesai_h
def ikut_badan(Z,nm,y0=-.190,lebar=.055):      # kain tanpa lengan ikut badan, bukan lengan
    W_=np.array(Z.W[nm],float); q=ss((y0-np.asarray(Z.J[nm][0])[:,1])/lebar); W_*=(1-q)[:,None]; W_[:,0]+=q; Z.W[nm]=W_
# cara tanpa tambalan: kain di celah ketiak diangkat kembali ke permukaan badan, lalu bentuk dan bobotnya dihaluskan. Hasilnya satu kain yang menyambung
def _baju_angkat(s,nm,bahan,bagi=False,**k):      # bagi: untuk kain tebal, sisi badan dibiarkan utuh dan celahnya dipindah ke sisi dalam lengan
    import scipy.sparse as sp_
    a=dict(tebal=.0066,jarak=.0016,longgar=.0035,cekik=.0075,ikat=None); a.update({x:k[x] for x in a if x in k}); o=s.iris(-.66); B0=o.B.copy(); g,X,Y=o.g,o.X,o.Y; s.kunci+='angkat'+('lengan' if bagi else ''); te=a['tebal']
    f=np.minimum(g.S(g.tutup(B0,.060,.004,2,True),.010),B0+.004)-(te+a['jarak']+a['longgar'])
    if a['ikat'] is not None: f=f+a['cekik']*np.exp(-((Y-a['ikat'])/.026)**2)-.35*a['cekik']*np.exp(-((Y-a['ikat']-.055)/.030)**2)
    f=f.astype(F4); medan_=[(f,0)]
    if bagi:
        L0=o.L.copy(); sa=sepanjang_lengan(np.abs(X),Y,o.Z); pr=k.get('lengan_prof') or [(0,a['longgar'])]; lo_=np.interp(sa,[x for x,_ in pr],[x for _,x in pr]).astype(F4); off=te+a['jarak']; fs=(g.S(L0,.005)-off-lo_).astype(F4); medan_.append((fs,1))
        o.L[...]=np.maximum(L0,np.where(np.abs(X)>.07,off+lo_+.011-f-.20*ss((Y+.365)/.030),-9.)).astype(F4)
    _baju_asli(s,nm,bahan,**k)
    if bagi: o=s.iris(-.66); o.L[...]=np.minimum(o.L,L0)
    for f_,lengan_ in medan_: _angkat_kain(s,nm,g,f_,te,lengan_,bagi)
    o=s.iris(-.66); o.B[...]=np.minimum(o.B,mx(f,Y+.370,-.600-Y,.070-np.abs(X))).astype(F4); return s
def sembunyi_ketiak(s,grup,penutup,y=(-.56,-.27),x=.085):      # seperti dalam_tertutup, tetapi hanya sekitar ketiak: kain dalam di sana tidak digambar lagi sesudah lapisan penutupnya terpasang, sedangkan kelim dan ujung lengannya tetap terlihat
    baru=grup+'dalam'; ada=False
    for n in [n for n in s.J if n.split('__')[0]==grup]:
        m=s.J[n]; w=s.W.get(n); V=np.asarray(m[0]); F_=np.asarray(m[2]); c_=V[F_].mean(1); k=(c_[:,1]>y[0])&(c_[:,1]<y[1])&(np.abs(c_[:,0])>x)
        if not k.any(): continue
        def ambil(f): u,i=np.unique(f,return_inverse=True); return tuple([V[u],np.asarray(m[1])[u],i.reshape(-1,3)]+[np.asarray(z)[u] for z in m[3:]]),u
        q=n.replace(grup,baru,1); (b,ub),(c,uc)=ambil(F_[k]),ambil(F_[~k]); s.J[q],s.J[n]=b,c; ada=True
        if isinstance(w,np.ndarray): s.W[q],s.W[n]=w[ub],w[uc]
        elif w is not None: s.W[q]=w
    if ada: s.ikut={**getattr(s,'ikut',{}),baru:grup}; s.tertutup={**getattr(s,'tertutup',{}),baru:penutup}; s.kunci+='ketiak'+grup
    return s
def _angkat_kain(s,nm,g,f,te,lengan_,lebar=False):
    import scipy.sparse as sp_
    G_=[x.astype(F4) for x in np.gradient(f,g.h)]; gr=lambda P:u_(np.stack([sampel(x,g.lo,g.h,P) for x in G_],1))
    for n_ in [x for x in s.J if x.split('__')[0]==nm]:
        m=s.J[n_]; V=np.asarray(m[0],float); F=np.asarray(m[2]); W=np.asarray(s.W[n_],float); _,w=np.unique(np.round(V,6),axis=0,return_inverse=True); w=w.ravel(); n=w.max()+1; P=np.zeros((n,3)); P[w]=V; M=np.zeros((n,3)); M[w]=np.asarray(m[1],float); M=u_(M); Q=np.zeros((n,W.shape[1])); Q[w]=W; e=w[F]
        i=np.r_[e[:,0],e[:,1],e[:,2]]; j=np.r_[e[:,1],e[:,2],e[:,0]]; A=sp_.coo_matrix((np.ones(2*len(i)),(np.r_[i,j],np.r_[j,i])),shape=(n,n)).tocsr(); A.data[:]=1; A=sp_.diags(1/np.maximum(np.asarray(A.sum(1)).ravel(),1))@A
        Q0=Q[:,0].copy(); y=P[:,1]; d0=sampel(f,g.lo,g.h,P); d=gr(P); luar=(M*d).sum(1)>0; daerah=ss((-.350-y)/.030)*ss((y+.600)/.040)*ss((np.abs(P[:,0])-.070)/.020)*ss(((1-Q[:,0] if lengan_ else Q[:,0])-.30)/.40); naik=np.where(luar,-d0,-te-d0); naik=np.where(luar,np.clip(naik,0,.05),np.clip(naik,-.02,.05))*daerah
        for _ in range(4): naik=naik*.5+.5*(A@naik)*(daerah>0)
        P1=P+d*naik[:,None]; b=((np.abs(naik)>.0008)&(daerah>0))*1.
        for _ in range(9 if lebar else 4): b=np.maximum(b,(A@b>0)*1.)
        for _ in range(3): b=.5*b+.5*(A@b)
        b*=ss((y+.620)/.040)*ss((-.285-y)/.030)*ss((np.abs(P[:,0])-.060)/.020)
        for _ in range(40 if lebar else 14): P1=P1+(A@P1-P1)*(.55*b)[:,None]; P1=P1-(A@P1-P1)*(.30*b)[:,None]
        for _ in range(70 if lebar else 14): Q=Q+(A@Q-Q)*(.6*b)[:,None]
        if lebar and not lengan_:
            dl=(~luar)*ss((-.320-y)/.025)*ss((y+.600)/.040)*ss((np.abs(P[:,0])-.070)/.020)*ss((Q0-.15)/.25)
            for _ in range(2): dl=np.where(luar,0,.5*dl+.5*(A@dl))
            P1=P1-d*(.026*dl)[:,None]      # muka dalam kain tebal didorong masuk supaya tidak muncul di lipatan
        Q/=Q.sum(1,keepdims=True); N0=np.zeros((n,3)); c=np.cross(P1[e[:,1]]-P1[e[:,0]],P1[e[:,2]]-P1[e[:,0]]); [np.add.at(N0,e[:,q],c) for q in range(3)]; N0=N0/np.maximum(np.linalg.norm(N0,axis=1,keepdims=True),1e-12); t=np.linalg.norm(P1-P,axis=1)>1e-5; N0=N0*np.sign((N0*M).sum(1).mean()); N1=np.asarray(m[1],float).copy(); u=t[w]; N1[u]=N0[w][u]
        s.J[n_]=(P1[w],N1,m[2])+tuple(m[3:]); s.W[n_]=Q[w]; print('  ketiak diangkat','lengan' if lengan_ else 'badan',n_,'titik',int(u.sum()),'paling jauh mm',round(float(np.abs(naik).max())*1000,1))
# kit dasar memberi celah di sisi badan, tempat lengan menempel pada sikap istirahat; celah itu terlihat bila lengan diangkat. Di sini celahnya ditambal dari dalam dengan bahan yang sama
_baju_asli=Zirah.baju
def _baju_rapat(s,nm,bahan,tambal=True,**k):
    if tambal in('angkat','bagi'): return _baju_angkat(s,nm,bahan,tambal=='bagi',**k)
    if not tambal or k.get('lengan',.50)<=.02: return _baju_asli(s,nm,bahan,**k)
    a=dict(tebal=.0066,jarak=.0016,longgar=.0035,cekik=.0075,ikat=None); a.update({x:k[x] for x in a if x in k}); o=s.iris(-.66); B0,L0=o.B.copy(),o.L.copy(); g,X,Y=o.g,o.X,o.Y; aX=np.abs(X); _baju_asli(s,nm,bahan,**k)
    f=g.S(g.tutup(B0,.060,.004,2,True),.012)-(a['tebal']+a['jarak']+a['longgar']+.0024)+.0040*ss((Y+.365)/.030)
    if a['ikat'] is not None: f=f+a['cekik']*np.exp(-((Y-a['ikat'])/.026)**2)-.35*a['cekik']*np.exp(-((Y-a['ikat']-.055)/.030)**2)
    sm=mx(.070-aX,-.610-Y,g.S(L0,.006)-(a['tebal']+a['jarak']+a['longgar']+.036)); rg=np.maximum(sm,Y+.280); f=(f+.0105*ss((sm+.016)/.016)).astype(F4)      # pinggir tambalan menyelam ke bawah kain
    s.kulit('_tambal',g,mx(f,-(f+.0072),rg),1800); m=s.J.pop('_tambal'); s.W.pop('_tambal',None); n=f'{nm}__{bahan}'; v=np.asarray(m[0]); u=np.asarray(s.J[n][0]); wu=np.asarray(s.W[n],float); pilih=np.where((np.abs(u[:,0])<np.maximum(.10,np.interp(u[:,1],[-.60,-.36],[.19,.20])))&(u[:,1]<-.330)&(wu[:,0]>.5))[0]
    w=np.zeros((len(v),wu.shape[1])); w[:,0]=1.
    if len(pilih)>20: d,i=cKDTree(u[pilih]).query(v,k=10); q=1/(d+.004)**2; q/=q.sum(1,keepdims=True); w=(wu[pilih][i]*q[...,None]).sum(1)
    at=ss((v[:,1]+.400)/.030)[:,None]; w=w*(1-at); w[:,:1]+=at      # di atas lekuk ketiak tambalan ikut badan saja
    F0=np.asarray(s.J[n][2]); fu=sampel(f,g.lo,g.h,u); tutup__=(sampel(sm.astype(F4),g.lo,g.h,u)<-.018)&(u[:,1]<getattr(s,'buang_dari',-.434))&(fu>-.022)&(fu<.010)&(wu[:,0]>.55); F0=F0[~tutup__[F0].all(1)]      # sobekan pinggir celah yang sudah tertutup tambalan dibuang
    s.J[n]=sambung([(u,np.asarray(s.J[n][1]),F0),m]); s.W[n]=np.concatenate([wu,w])
    if getattr(s,'isi_medan',False): o=s.iris(-.66); o.B[...]=np.minimum(o.B,np.maximum(f,rg)); s.kunci+='tambal'      # lapisan berikutnya ikut rata di atas tambalan
    return s
Zirah.baju=_baju_rapat
LUBANG_LENGAN=lambda X,Y,Z:np.minimum(.105*(1-np.sqrt(((Y+.265)/.138)**2+((Z+.02)/.100)**2)),np.abs(X)-.128)      # lubang lengan bulat untuk baju tanpa lengan
def bungkus_uv(Z,nm,ulang=3,tinggi=.285,cz=-.015,pipih=.74):      # koordinat gambar yang melingkari badan, supaya motif tidak melar di sisi; ulang harus bilangan bulat
    m=Z.J[nm]; V,N_,F_=[np.asarray(x) for x in m[:3]]; u=np.arctan2(V[:,0],(V[:,2]-cz)/pipih)/(2*np.pi)*ulang; c=u[F_]; geser=(c.max(1)-c.min(1))>ulang/2; F2=F_.copy(); kurang=geser[:,None]&(c<0); lama=np.unique(F_[kurang]); peta=np.full(len(V),-1); peta[lama]=len(V)+np.arange(len(lama)); F2[kurang]=peta[F_[kurang]]
    U=np.stack([np.r_[u,u[lama]+ulang],-np.r_[V[:,1],V[lama,1]]/tinggi],1); Z.J[nm]=(np.r_[V,V[lama]],np.r_[N_,N_[lama]],F2,U); Z.W[nm]=np.concatenate([Z.W[nm],Z.W[nm][lama]]) if isinstance(Z.W.get(nm),np.ndarray) else Z.W.get(nm)
def normal_tenun(f,s=512,n=96,kuat=.35):      # peta timbul tenunan yang bisa diulang
    y,x=np.mgrid[:s,:s]*2*np.pi*n/s; a=np.where(np.sin(x/2)*np.sin(y/2)>0,1,-1); nx=kuat*np.cos(x/1.)*(a>0); ny=kuat*np.cos(y/1.)*(a<0); q=np.stack([nx,ny,1+0*nx],-1); q/=np.linalg.norm(q,axis=-1,keepdims=True); Image.fromarray(((q*.5+.5)*255).astype('uint8')).save(f)
def dua_muka_uv(Z,nm,kotak,cz=-.018):      # gambar depan dan belakang berdampingan: kiri = depan, kanan = belakang; kotak = (x0,x1,y0,y1) dalam meter
    m=Z.J[nm]; V,N_,F_=[np.asarray(x) for x in m[:3]]; x0,x1,y0,y1=kotak; blk=V[F_][:,:,2].mean(1)<cz; baru=np.unique(F_[blk]); peta=np.arange(len(V)); peta[baru]=len(V)+np.arange(len(baru)); F2=np.where(blk[:,None],peta[F_],F_); uv=lambda P,g:np.stack([(np.clip((P[:,0]-x0)/(x1-x0),.004,.996)+g)/2,np.clip((y1-P[:,1])/(y1-y0),.002,.998)],1)
    Z.J[nm]=(np.r_[V,V[baru]],np.r_[N_,N_[baru]],F2,np.r_[uv(V,0),uv(V[baru]*[-1,1,1],1)]); Z.W[nm]=np.concatenate([np.asarray(Z.W[nm]),np.asarray(Z.W[nm])[baru]])
def normal_jahit(f,w,h,jarak,lebar=.16,kuat=.45):      # peta timbul baju berlapis: alur jahitan tegak tiap `jarak` piksel
    p=(np.arange(w)/jarak)%1-.5; nx=-kuat*np.sign(p)*np.exp(-((np.abs(p)-.5)/lebar)**2); q=np.stack([np.broadcast_to(nx,(h,w)),np.zeros((h,w)),np.ones((h,w))],-1); q=q/np.linalg.norm(q,axis=-1,keepdims=True); Image.fromarray(((q*.5+.5)*255).astype('uint8')).save(f)
def halus_dagu(Z,a=(-.122,.056,.032),b=(-.255,.030,.042)):      # kain tudung turun miring dari dagu ke dada, tidak masuk ke lekuk leher. a, b = (y, z, jari-jari) di dagu dan di dada
    o=Z.iris(-.38,.03); X,Y,Zz=o.X,o.Y,o.Z; U=np.minimum(o.B,o.L); t=np.clip((a[0]-Y)/(a[0]-b[0]),0,1); q=np.sqrt(X**2*.72+(Y-(a[0]+(b[0]-a[0])*t))**2+(Zz-(a[1]+(b[1]-a[1])*t))**2)-(a[2]+(b[2]-a[2])*t); k=.030; h=np.clip(.5+.5*(U-q)/k,0,1); c=U*(1-h)+q*h-k*h*(1-h); o.B[...]=np.minimum(o.B,np.where(Y<-.088,c,o.B)).astype(F4); Z.kunci+=f'dagu{a}{b}'; return Z
