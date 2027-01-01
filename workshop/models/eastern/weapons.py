# Senjata dan perisai berparameter, dijalankan dari kit.py dengan exec. Ruang benda: y sepanjang gagang (genggaman di 0), x ke arah mata bilah, z ke samping.
def _jalur(YB,RC):      # garis tengah bilah: lurus, atau busur berjari-jari RC yang punggungnya cembung ke -x
    if not RC: return lambda s:(np.stack([0*np.asarray(s,float),YB+np.asarray(s,float),0*np.asarray(s,float)],-1),np.stack([1+0*np.asarray(s,float),0*np.asarray(s,float),0*np.asarray(s,float)],-1))
    def f(s): a=np.asarray(s,float)/RC; return np.stack([-RC*(1-np.cos(a)),YB+RC*np.sin(a),0*a],-1),np.stack([np.cos(a),np.sin(a),0*a],-1)
    return f
def bilah_pedang(K,nm,LB,lebar,tb=.0026,YB=.020,RC=None,jenis='alur',n=40,nu=15,alur=.86):
    """bilah. lebar: [(0..1, setengah lebar)]; jenis: 'alur' (dua mata beralur), 'intan' (dua mata berusuk), 'satu' (satu mata); RC = jari-jari lengkung"""
    g=_jalur(YB,RC); t=np.r_[np.linspace(0,.86,n-14),np.linspace(.86,1,15)[1:]]; w=np.maximum(Pc(*map(np.array,zip(*lebar)))(t),.0003); c,nx=g(t*LB); u=np.linspace(-1,1,nu); th=tb*(1-.45*t)*np.clip(w/.008,.05,1)
    if jenis=='satu': pr=np.broadcast_to(np.interp(u,[-1,-.8,-.35,.1,.6,1],[.95,1.,.72,.78,.45,.02]),(len(t),nu)); ct=-w*0; X=w[:,None]*u
    elif jenis=='intan': pr=np.broadcast_to(1-np.abs(u)*.97,(len(t),nu)); X=w[:,None]*u
    else: pr=(1-np.abs(u)**2.8)[None]-.45*np.exp(-(u/.34)**4)[None]*np.clip((alur-t)/.08,0,1)[:,None]; X=w[:,None]*u
    for sg in(1,-1): S=c[:,None]+nx[:,None]*X[...,None]+np.array([0,0,1.])*(sg*th[:,None]*pr)[...,None]; m=kisi(S); K.tambah(nm,m[:3] if m[1][:,2].sum()*sg>0 else (m[0],-m[1],m[2][:,::-1]))
    if jenis=='satu': S=np.stack([c-nx*w[:,None]+np.array([0,0,1.])*(z*th*.95)[:,None] for z in(-1,1)],1); m=kisi(S); K.tambah(nm,m[:3] if (m[1].reshape(S.shape)*nx[:,None]).sum()<0 else (m[0],-m[1],m[2][:,::-1]))
    return g
def gagang_pedang(K,nm,GP=.046,w=.0132,t=.0092,lilit=.0048,x=0.,bahan2=None,pang=2.3):
    y=np.linspace(-GP,GP,max(24,int(4*GP/lilit*2)) if lilit else 24); r=.0006*np.sin(y*2*np.pi/lilit) if lilit else 0*y; balok(K,nm,y,w-.0016*(y/GP)**2+r,t+r,pang,nn=14,x=x)
def palang_pedang(K,nm,y0,L=.088,h=.0055,t=.0070,turun=0.,ujung=1.15,pang=2.6,n=29,L2=None):      # palang: L setengah panjang; turun > 0 melengkung ke arah bilah; L2 = setengah panjang di sisi punggung bila berbeda
    x=np.linspace(-1,1,n); l=np.where(x<0,L2 or L,L); k=np.sqrt(np.clip((1-np.abs(x))/.06,.02,1)); balok(K,nm,x*1.,h*(.85+.15*x**2*ujung/1.15+np.exp(-(x/.16)**2)*.35)*k,t*(1+.25*np.exp(-(x/.18)**2))*k,pang,nn=14,ke=lambda Q:np.stack([Q[...,1]*np.where(Q[...,1]<0,L2 or L,L),y0+Q[...,0]+turun*Q[...,1]**2,Q[...,2]],-1))
def bonggol(K,nm,y0,jenis='cakram',r=.024,t=.011):      # bonggol di bawah gagang; y0 = tepi atasnya
    if jenis=='cakram':
        R=np.array([[1.,0,0],[0,0,1.],[0,1.,0]]); bubut(K,nm,np.array([-1,-.98,-.62,-.55,0,.55,.62,.98,1])*t,np.array([.0004,.50,.58,.80,1.,.80,.58,.50,.0004])*r,26,R=R.T,T=np.array([0,y0-r*.94,0]))
    elif jenis=='bola': bubut(K,nm,y0-r*.95+np.sin(np.linspace(-np.pi/2,np.pi/2,11))*r,np.maximum(np.cos(np.linspace(-np.pi/2,np.pi/2,11))*r,.0003),22)
    elif jenis=='cuping':
        balok(K,nm,np.linspace(-1,1,21),.0085*np.sqrt(np.clip((1-np.abs(np.linspace(-1,1,21)))/.12,.03,1)),.0100*np.sqrt(np.clip((1-np.abs(np.linspace(-1,1,21)))/.12,.03,1)),2.6,nn=14,ke=lambda Q:np.stack([Q[...,1]*r*1.5,y0-.0085+Q[...,0],Q[...,2]],-1))
        for c,q in((0,1.),(-.68,.76),(.68,.76)): K.bola(nm,[c*r*1.25,y0-.018-.004*q,0],r*.62*q,(.95,1.05,.75),2)
    elif jenis=='kacang': balok(K,nm,y0-np.array([0,.0008,.010,.020,.026,.0268]),np.array([.011,.0135,r,r,.013,.006]),np.array([.0095,.011,t*1.4,t*1.4,.010,.005]),2.2,nn=16)
    elif jenis=='segitiga': balok(K,nm,y0-np.array([0,.0008,.012,.026,.034,.0345]),np.array([.014,.019,r*1.15,r*.80,.008,.002]),np.array([.0095,.0115,t,t*.9,.006,.002]),2.3,nn=16)
def sarung_pedang(K,LB,lebar,YB=.020,RC=None,kulit='kulit_sarung',logam='besi',gelang=(.10,.30),ujung=.070,mulut=.030,tt=.0074,lebih=.0042,n=44,nm='sarung',cincin=True,pang=2.3,gelang_h=.011,ujung_w=.0):
    """sarung mengikuti garis bilah; gelang = letak gelang gantungan (m dari mulut). Hasil: titik gantungan di ruang benda"""
    g=_jalur(YB,RC); fw=Pc(*map(np.array,zip(*lebar)))
    def badan_(nmz,s0,s1,m,tw,tz): s=np.linspace(s0,s1,m); c,nx=g(s); q=np.clip(s/LB,0,1); w=np.maximum(fw(np.minimum(q,.90)),.008)+lebih+tw; e=np.sqrt(np.clip((LB+.016-s)/.040,.03,1)); w=w*e; z=(tt-.0020*q+tz)*(.35+.65*e); a=np.linspace(0,2*np.pi,21)[:-1]; sq=lambda v:np.sign(v)*np.abs(v)**(2/pang); S=c[:,None]+nx[:,None]*(w[:,None]*sq(np.cos(a)))[...,None]+np.array([0,0,1.])*(z[:,None]*sq(np.sin(a)))[...,None]; S=np.concatenate([0*S[:1]+S[:1].mean(1,keepdims=True),S,0*S[-1:]+S[-1:].mean(1,keepdims=True)]); K.tambah(f'{nm}__{nmz}',mrk(S,S.mean(1,keepdims=True),kisi(S,True))[:3])
    badan_(kulit,.001,LB+.013,n,0,0)
    if mulut: badan_(logam,0.,mulut,6,.0013,.0013)
    if ujung: badan_(logam,LB-ujung,LB+.0155,18,.0014+ujung_w,.0014)
    T=[]
    for s0 in gelang:
        badan_(logam,s0-gelang_h,s0+gelang_h,5,.0015,.0015); c0,n0=g(np.array(s0)); w=float(fw(s0/LB))+lebih+.0015; T_=np.array([-n0[1],n0[0],0]); o0=c0-n0*(w+.0050)
        if cincin: e=np.linspace(0,2*np.pi,13)[:-1]; K.pipa(f'{nm}__{logam}',o0+np.outer(np.cos(e)*.0062,n0)+np.outer(np.sin(e)*.0062,T_),.0014,True,ns=6)
        T.append(c0-n0*(w+(.0100 if cincin else .0005)))
    return T
# ---------------- senjata bergagang panjang ----------------
def tongkat(K,nm,y0,y1,r0,r1=None,n=22,bahan='kayu'): t=np.linspace(0,1,n); w=r0+((r1 or r0)-r0)*t; K.loft(f'{nm}__{bahan}',y0+(y1-y0)*t,0.,w,w,nj=14)
def gada(K,nm,jenis='flens',yk=.36,YP=-.16,r=.0115,logam='baja',kayu='kayu',n=7,R=.038,H=.095,emas=None):
    """gada: kepala bersirip ('flens') atau bulat seperti buah pir ('bulawa'); yk = tinggi pusat kepala"""
    tongkat(K,nm,YP,yk,r,r*.9,bahan=kayu); bubut(K,f'{nm}__{logam}',[YP-.004,YP-.002,YP+.022,YP+.024],[.001,r*1.22,r*1.18,r*1.0],16)
    if jenis=='bulawa': a=np.linspace(0,1,17); bubut(K,f'{nm}__{logam}',np.r_[yk-H*.72,yk-H*.5+H*a],np.r_[r*1.05,R*np.maximum(np.sin(np.pi*(a**.86*.90+.07)),.02)],30)
    else:
        bubut(K,f'{nm}__{logam}',[yk-H*.72,yk-H*.70,yk-H*.5,yk+H*.5,yk+H*.62,yk+H*.72],[r,r*1.35,r*1.30,r*1.30,r*1.1,.0006],18)
        for i in range(n): a=i*2*np.pi/n; e=np.array([np.cos(a),0,np.sin(a)]); q=np.array([-np.sin(a),0,np.cos(a)]); P_=np.array([(r*.8,-H*.5),(R*.62,-H*.40),(R,-H*.04),(R*.72,H*.30),(r*.8,H*.5)]); keping(K,f'{nm}__{logam}',P_,-.0017,.0017,lambda Q,e=e,q=q:np.array([0,yk,0])+Q[:,:1]*e+Q[:,1:2]*np.array([0,1.,0])+Q[:,2:]*q,.0006)
    if emas: [bubut(K,f'{nm}__{emas}',[y-.006,y-.0055,y+.0055,y+.006],[r*1.0,r*1.28,r*1.28,r*1.0],16) for y in(YP+.05,yk-H*.85)]
def kapak(K,nm,yk=.50,YP=-.30,r=.0135,logam='besi',kayu='kayu',depan=.120,atas=.060,bawah=.070,leher=.017,belakang=.022,sudut=0.):
    """kapak: mata menghadap +x sejauh `depan`, tinggi mata = atas + bawah"""
    tongkat(K,nm,YP,yk+.030,r*1.05,r*.95,bahan=kayu); s=np.r_[-belakang,-belakang+.0006,np.linspace(-.020,.018,8),np.linspace(.028,depan-.003,16),depan]; q=np.clip((s-.02)/(depan-.02),0,1); ya=leher+(atas-leher)*q**1.7; yb=-leher-(bawah-leher)*q**1.5; tz=np.interp(s,[-belakang,-.018,0,.018,.034,.6*depan,depan],[.010,.0125,r+.0035,.0130,.0054,.0028,.0002]); u=np.linspace(-1,1,13); lk=.014*(q[:,None]**2)*(1-u**2); c,sn=np.cos(sudut),np.sin(sudut)
    for sg in(1,-1): S=np.stack([s[:,None]+lk,(ya+yb)[:,None]/2+(ya-yb)[:,None]/2*u,sg*tz[:,None]*np.clip((1-np.abs(u)**8),0,1)**.5],-1); S=np.stack([S[...,0]*c-S[...,1]*sn,S[...,0]*sn+S[...,1]*c+yk,S[...,2]],-1); m=kisi(S); K.tambah(f'{nm}__{logam}',m[:3] if m[1][:,2].sum()*sg>0 else (m[0],-m[1],m[2][:,::-1]))
def batang_busur(K,nm,p,wx,wn,ns=12):      # batang pipih menyusuri garis di bidang yz
    p=np.asarray(p,float); t=u_(np.gradient(p,axis=0)); x=np.array([1.,0,0]); nn=np.cross(t,x); a=np.linspace(0,2*np.pi,ns+1)[:-1]; S=p[:,None]+(np.broadcast_to(wx,(len(p),))[:,None]*np.cos(a))[...,None]*x+(np.broadcast_to(wn,(len(p),))[:,None]*np.sin(a))[...,None]*nn[:,None]; S=np.concatenate([0*S[:1]+p[:1,None],S,0*S[-1:]+p[-1:,None]]); K.tambah(nm,mrk(S,np.concatenate([p[:1],p,p[-1:]])[:,None],kisi(S,True))[:3])
def busur(K,nm='busur',T=.62,lekuk=.155,kuk=.085,kayu='tanduk',ikat='urat',tali='tali_busur',regang=True,siah=.10,w=.0150):
    """busur rekurva komposit terpasang tali; tali menghadap pemakai (-z). T = setengah tinggi, siah = ujung kaku"""
    L=[]
    for sg in(1,-1):
        q=np.array([[0,.0],[.060,.006],[.20,.012],[.36,-.030],[T-siah*.95,-lekuk*.86],[T-siah*.30,-lekuk*1.02],[T,-lekuk+kuk*.55]]); e=np.linspace(0,1,34); z=Cs(np.linspace(0,1,7),q)(e); p=np.stack([0*e,sg*z[:,0],z[:,1]],1); batang_busur(K,f'{nm}__{kayu}',p,np.interp(e,[0,.10,.25,.7,.85,1],[.0120,.0125,w*1.18,w,.0085,.0055]),np.interp(e,[0,.10,.25,.7,.85,1],[.0125,.0120,.0066,.0060,.0085,.0060])); L.append(p[-2])
        for a,b in((.72,.80),(.02,.10)): k=(e>=a)&(e<=b); batang_busur(K,f'{nm}__{ikat}',p[k],np.interp(e[k],[0,.10,.25,.7,.85,1],[.0120,.0125,w*1.18,w,.0085,.0055])+.0010,np.interp(e[k],[0,.10,.25,.7,.85,1],[.0125,.0120,.0066,.0060,.0085,.0060])+.0010)
    if regang: K.pipa(f'{nm}__{tali}',np.array([L[0]+[0,-.004,0],(L[0]+L[1])/2,L[1]+[0,.004,0]]),.0013,ns=6)
def panah_lepas(K,nm,c,L=.72,arah=(0,1.,0),bulu='bulu_panah',kayu='kayu_panah',besi='besi',mata=False,r=.0038,kepala_ke_bawah=True):      # anak panah; c = ujung berbulu
    d=u_(np.array(arah,float)); a=u_(np.cross(d,[.31,.2,.9])); b=np.cross(d,a); c=np.array(c,float); K.pipa(f'{nm}__{kayu}',np.array([c-d*L,c-d*L*.5,c]),r,ns=6)
    for i in range(3): e=np.cos(i*2.094)*a+np.sin(i*2.094)*b; q=np.linspace(0,1,7); S=np.stack([c-d*(.018+.110*q)[:,None]+e*r*.8,c-d*(.018+.110*q)[:,None]+e*(r+.0105*np.sin(np.pi*q**.7)**.6)[:,None]],1); [K.tambah(f'{nm}__{bulu}',m) for m in(kisi(S),(lambda m:(m[0],-m[1],m[2][:,::-1]))(kisi(S)))]
def kotak_pipih(K,nm,tepi_,t0,t1=None,bahan='kulit',pinggir=None,rp=.0024,uv=False):
    """wadah pipih dari garis tepi 2D (m), tebal 2*t0: muka cembung. dipakai untuk tempat busur, gorytos, dan tas"""
    p=np.asarray(tepi_,float); ar=np.sum(p[:,0]*np.roll(p[:,1],-1)-np.roll(p[:,0],-1)*p[:,1]); p=p if ar>0 else p[::-1]; n=160; L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.vstack([p,p[:1]]),axis=0),axis=1))]; q=np.stack([np.interp(np.arange(n)*L[-1]/n,L,np.r_[p[:,i],p[0,i]]) for i in(0,1)],1); ys=np.linspace(q[:,1].min()+1e-4,q[:,1].max()-1e-4,46); kr=[]
    for y in ys:
        a=q; b=np.roll(q,-1,0); k=(a[:,1]-y)*(b[:,1]-y)<0; x=a[k,0]+(y-a[k,1])*(b[k,0]-a[k,0])/(b[k,1]-a[k,1]); kr.append((x.min(),x.max()))
    kr=np.array(kr); u=np.linspace(-1,1,15); c=kr.mean(1); w=(kr[:,1]-kr[:,0])/2
    for sg in(1,-1):
        S=np.stack([c[:,None]+w[:,None]*u,np.repeat(ys[:,None],15,1),sg*t0*np.sqrt(np.clip(1-np.abs(u)**3.2,0,1))[None]*np.clip(np.minimum(ys-ys[0],ys[-1]-ys)[:,None]/.02+.35,0,1)],-1); m=kisi(S); uvq=np.stack([(S[...,0]-q[:,0].min())/np.ptp(q[:,0]),1-(S[...,1]-q[:,1].min())/np.ptp(q[:,1])],-1).reshape(-1,2); ok=m[1][:,2].sum()*sg>0; K.tambah(f'{nm}__{bahan}',(m[0],m[1] if ok else -m[1],m[2] if ok else m[2][:,::-1])+((uvq,) if uv else ()))
    if pinggir: K.pipa(f'{nm}__{pinggir}',np.stack([np.r_[kr[:,0],kr[::-1,1]],np.r_[ys,ys[::-1]],np.zeros(2*len(ys))],1),rp,True,ns=6)
def tabung_panah(K,nm='panah',L=.62,w0=.050,w1=.078,t=.030,bahan='kulit',pinggir='tepi_sepatu',n=9,bulu='bulu_panah',tutup=False,hias=None,LP=.80,tonjol=.13):
    """tabung panah: mulut di y=0, dasar di y=L (digantung dengan _gantung, +y ke bawah). n anak panah berbulu di atas"""
    kotak_pipih(K,nm,[(-w0,0),(w0,0),(w0*1.04,L*.25),(w1,L*.93),(w1*.9,L),(-w1*.9,L),(-w1,L*.93),(-w0*1.04,L*.25)],t,bahan=bahan,pinggir=pinggir)
    rng=np.random.default_rng(4)
    for i in range(n): x=(i/(n-1)-.5)*1.5*w0 if n>1 else 0; panah_lepas(K,nm,[x,-tonjol-rng.uniform(0,.02),(i%3-1)*t*.38],L=tonjol+.05,arah=(0,-1.,0),bulu=bulu)
    if hias:
        for y in(.06,L*.5,L-.05): kotak_pipih(K,nm,[(-w0*1.06-(w1-w0)*max(y/L-.25,0),y-.010),(w0*1.06+(w1-w0)*max(y/L-.25,0),y-.010),(w0*1.06+(w1-w0)*max(y/L-.25,0),y+.010),(-w0*1.06-(w1-w0)*max(y/L-.25,0),y+.010)],t*1.10,bahan=hias)
    return [(-w0-.004,.050,0),(-w0-.010,L*.36,0)]
def wadah_busur(K,nm='wadah',L=.60,w0=.085,t=.016,bahan='kulit',pinggir='tepi_sepatu',busur_=True,hias=None,lengkung=.10,kayu='tanduk'):
    """wadah busur berbentuk setengah busur: mulut di y=0, ujung bawah di y=L; busur menyembul dari mulut"""
    e=np.linspace(0,1,14); c=lengkung*np.sin(np.pi*e*.85)-.02*e; w=np.interp(e,[0,.15,.6,.92,1],[w0,w0*.96,w0*.72,w0*.50,w0*.34]); a=np.stack([c+w*.55,e*L],1); b=np.stack([c-w*.9,e*L],1); b[0,1]+=.045; kotak_pipih(K,nm,np.r_[a,b[::-1]],t,bahan=bahan,pinggir=pinggir)
    if busur_:
        q=np.array([[0,.06],[.004,-.03],[-.012,-.14],[-.060,-.25],[-.082,-.335],[-.060,-.395]]); p=Cs(np.linspace(0,1,6),q)(np.linspace(0,1,26)); p3=np.stack([p[:,0],p[:,1],0*p[:,0]],1); t_=u_(np.gradient(p3,axis=0)); z=np.array([0,0,1.]); nn=np.cross(t_,z); aa=np.linspace(0,2*np.pi,11)[:-1]; wz=np.interp(np.linspace(0,1,26),[0,.5,.75,1],[.0135,.0145,.0080,.0055]); wn=np.interp(np.linspace(0,1,26),[0,.5,.75,1],[.0095,.0065,.0080,.0058]); S=p3[:,None]+(wz[:,None]*np.cos(aa))[...,None]*z+(wn[:,None]*np.sin(aa))[...,None]*nn[:,None]; S=np.concatenate([0*S[:1]+p3[:1,None],S,0*S[-1:]+p3[-1:,None]]); K.tambah(f'{nm}__{kayu}',mrk(S,np.concatenate([p3[:1],p3,p3[-1:]])[:,None],kisi(S,True))[:3]); K.pipa(f'{nm}__tali_busur',np.array([p3[-2],[-.015,-.12,0],[.02,.05,0]]),.0013,ns=5)
    if hias:
        for y,x in((.10,lengkung*.4),(.28,lengkung*.9),(.45,lengkung*.75)): bubut(K,f'{nm}__{hias}',[t-.004,t+.0018,t+.0030],[.017,.0165,.0004],18,R=np.array([[1.,0,0],[0,0,1.],[0,1.,0]]).T,T=np.array([x-.01,y,0]))
    return [(-w0*.9-.004,.075,0),(lengkung*.55-w0*.80,L*.36,0)]
def panji(K,nm,y0,y1,P,bahan='kain_panji',ekor=2,r=.012,arah=-1,uv=False):
    """kain panji di batang: y0..y1 tinggi, P panjang, ekor = jumlah ujung"""
    def F(a,b):
        a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); x=np.clip((a+1)/2,0,1); q=np.abs(((b+1)/2*ekor)%1-.5)*2 if ekor else 0*b; L=P*(1-.42*q) if ekor else P+0*b; yy=(y0+y1)/2+(y1-y0)/2*b*(1-.10*x)-.05*P*x**1.5; return np.stack([arah*(r+x*L),yy,.016*np.sin(x*7+b*.9)*x+.010*np.sin(x*13+1)*x],-1)
    nb_=max(9,ekor*8+1); K.lembar(f'{nm}__{bahan}',F,np.linspace(-1,1,31),np.linspace(-1,1,nb_),-.0006,.0012,lambda Q:0*Q+[0,0,1.],uv=(lambda u,v:np.stack([(u+1)/2,(1-v)/2],-1)) if uv else None)
# ---------------- perisai ----------------
def perisai_papan(K,S,muka='muka',dalam='papan',tepi='tepi_perisai',TK=.008,nu=33,nv=49,rt=.0055,uv=None,pegang=('tengah',-.050),tali='tali_pegangan',bantal=None,bundar=False,paku_=None,umbo=None,umbo_r=.075,umbo_h=.055,nm='perisai',paku_pegang=None):
    """perisai dari permukaan depan S(u,v), u dan v -1..1, z keluar. pegang: ('tengah', z) gagang tegak di tengah, atau ('tali', z, x tangan) dua tali lengan"""
    a=np.linspace(-1,1,nu); b=np.linspace(-1,1,nv); lr=lambda Q:0*Q+[0,0,1.]; uv=uv or (lambda u,v:np.stack([u*.5+.5,.5-v*.5],-1)); K.lembar(f'{nm}__{muka}',S,a,b,-.0008,.0010,lr,uv=uv,tepi=False); K.lembar(f'{nm}__{dalam}',S,a,b,-TK,TK-.0010,lr,uv=uv)
    e=np.linspace(-1,1,nv); f=np.linspace(-1,1,nu)[1:-1]; kl=np.concatenate([S(0*e-1,e),S(f,0*f+1),S(0*e+1,e)[::-1],S(-f,0*f-1)]); d=np.linalg.norm(np.diff(kl,axis=0),axis=1); kl=kl[np.r_[True,d>1e-4]]
    if tepi: K.pipa(f'{nm}__{tepi}',kl-[0,0,TK/2],rt,True,ns=8)
    if paku_: L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.vstack([kl,kl[:1]]),axis=0),axis=1))]; x=np.linspace(0,L[-1],int(L[-1]/.055))[:-1]; p=np.stack([np.interp(x,L,np.r_[kl[:,i],kl[0,i]]) for i in range(3)],1); c=kl.mean(0); p=p+u_((c-p)*[1,1,0])*.016; paku(K,f'{nm}__{paku_}',p+[0,0,.0035],[[0,0,1.]],.0042,.0028)
    z0=lambda x,y:float(_zperisai(S,x,y))
    if umbo: q=np.array([[1.30,.0004],[1.29,.0026],[1.02,.0030],[1.,.0060],[.96,.30],[.82,.62],[.58,.86],[.30,.97],[.005,1.]]); r=q[:,0]*umbo_r; h=np.where(q[:,1]<.01,q[:,1],q[:,1]*umbo_h); bubut(K,f'{nm}__{umbo}',h[::-1],r[::-1],40,R=np.array([[1.,0,0],[0,0,-1.],[0,1.,0]])@np.diag([1,1,1.]),T=np.array([0,0,z0(0,0)])); th=np.arange(6)*np.pi/3+.3; paku(K,f'{nm}__{umbo}',np.stack([umbo_r*1.16*np.sin(th),umbo_r*1.16*np.cos(th),0*th+z0(umbo_r,0)+.003],1),[[0,0,1.]],.0042,.0028)
    if pegang[0]=='tengah':
        e=np.linspace(0,1,27); b_=ss(np.clip(np.sin(np.pi*e)*2.2,0,1)); y=.085*np.cos(np.pi*e); K.pipa(f'{nm}__{tali}',np.stack([0*e,y,(np.array([z0(0,q) for q in y])-TK-.001)*(1-b_)+pegang[1]*b_],1),.0098,ns=11)
        for q in(1,-1): paku_pegang is not False and paku(K,f'{nm}__{paku_pegang or tepi or dalam}',np.array([[0,q*.084,z0(0,q*.084)+.001]]),[[0,0,1.]],.0060,.0026)
    else:
        _,hz,xh=pegang; e=np.linspace(0,1,23); b_=ss(np.clip(np.sin(np.pi*e)*2.2,0,1)); y=.075*np.cos(np.pi*e); K.pipa(f'{nm}__{tali}',np.stack([0*e+xh,y,(np.array([z0(xh,q) for q in y])-TK-.001)*(1-b_)+hz*b_],1),.0092,ns=10)
        if bantal: p=np.linspace(-1,1,9); S2=lambda u,v:np.stack([xh+.02+(.17)*(np.asarray(u)+1)/2,.055*np.asarray(v),np.vectorize(z0)(xh+.02+.17*(np.asarray(u)+1)/2,.055*np.asarray(v))-TK-.006*np.clip(1-np.maximum(np.abs(u),np.abs(v))**6,0,1)],-1); K.lembar(f'{nm}__{bantal}',S2,p,p,0.,.0010,lambda Q:0*Q-[0,0,1.])
def _zperisai(S,x,y):      # tinggi permukaan depan di titik (x,y), dicari dengan kisi kasar yang disimpan
    k=id(S)
    if not hasattr(_zperisai,'c') or _zperisai.c[0]!=k: a=np.linspace(-1,1,61); U,V=np.meshgrid(a,a,indexing='ij'); Q=S(U,V).reshape(-1,3); _zperisai.c=(k,cKDTree(Q[:,:2]),Q)
    _,t,Q=_zperisai.c; d,i=t.query([[x,y]],k=4); w=1/(d+1e-4); return (Q[i,2]*w).sum()/w.sum()
def dalam_dari(S,lebih=.010):      # fungsi dalam(x,y) dan belakang(x,y) untuk pencarian letak perisai
    a=np.linspace(-1,1,91); U,V=np.meshgrid(a,a,indexing='ij'); Q=S(U,V).reshape(-1,3); t=cKDTree(Q[:,:2]); D=lambda x,y:t.query(np.stack([x,y],-1))[0]<lebih; B_=lambda TK:lambda x,y:Q[t.query(np.stack([x,y],-1))[1],2]-TK-.004; return D,B_
def bundar(R,cembung=0.,tepi=0.,pang=2.): return lambda u,v:(lambda u,v:(lambda a,r:np.stack([R*r*np.sin(a),R*r*np.cos(a),-cembung*r**pang+tepi*r**8],-1))(np.arctan2(u,v)+0.,np.maximum(np.abs(u),np.abs(v))))(*np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float)))
# cetakan bujur sangkar -> lingkaran di atas punya sudut; gunakan perisai_lingkar untuk papan bundar
def perisai_lingkar(K,R=.43,cembung=.0,TK=.008,muka='muka',dalam='papan',tepi='tepi_perisai',rt=.0055,pang=2.,umbo=None,umbo_r=.070,umbo_h=.060,pegang=('tengah',-.046),tali='tali_pegangan',paku_=None,bantal=None,hias=None,nm='perisai',paku_pegang=None,uvk=.5,relief=None):
    """papan bundar; titik nol di tengah muka depan. relief(a,r 0..1): tonjolan muka"""
    zf=lambda r:-cembung*(np.asarray(r)/R)**pang; a=np.linspace(0,2*np.pi,97); r=np.r_[.0005,np.linspace(0,1,26)[1:]]*R; rl=relief or (lambda u,v:0*u); S=lambda u,v,q=1:np.stack([v*np.sin(u),v*np.cos(u),zf(v)+q*rl(u,v/R)],-1); lr=lambda Q:0*Q+[0,0,1.]; uv=lambda u,v:np.stack([.5+uvk*v*np.sin(u)/R,.5-uvk*v*np.cos(u)/R],-1)
    K.lembar(f'{nm}__{muka}',S,a,r,-.0008,.0010,lr,uv=uv,tepi=False); K.lembar(f'{nm}__{dalam}',lambda u,v:S(u,v,0),a,r,-TK,TK-.0010,lr,uv=uv,tepi=False); e=a[:-1]
    if tepi: K.pipa(f'{nm}__{tepi}',np.stack([R*np.sin(e),R*np.cos(e),0*e+zf(R)-TK/2],1),rt,True,ns=8)
    if paku_: m=int(2*np.pi*R/.045); t=np.arange(m)*2*np.pi/m; q=R-.014; paku(K,f'{nm}__{paku_}',np.stack([q*np.sin(t),q*np.cos(t),0*t+zf(q)],1),[[0,0,1.]],.0040,.0028)
    if umbo:
        q=np.array([[1.30,.0002],[1.29,.0026],[1.04,.0030],[1.,.0060],[.96,.30],[.82,.62],[.58,.86],[.30,.97],[.005,1.]]); rr=q[:,0]*umbo_r; h=np.where(q[:,1]<.01,q[:,1],q[:,1]*umbo_h)+zf(np.minimum(rr,umbo_r*.5)); A,Rr=np.meshgrid(np.linspace(0,2*np.pi,49),rr,indexing='ij'); S3=np.stack([Rr*np.sin(A),Rr*np.cos(A),np.broadcast_to(h,A.shape)],-1); m=kisi(S3); K.tambah(f'{nm}__{umbo}',m[:3] if m[1][:,2].sum()>0 else (m[0],-m[1],m[2][:,::-1])); t=np.arange(6)*np.pi/3+.3; paku(K,f'{nm}__{umbo}',np.stack([umbo_r*1.16*np.sin(t),umbo_r*1.16*np.cos(t),0*t+zf(umbo_r)+.003],1),[[0,0,1.]],.0042,.0028)
    if pegang[0]=='tengah': e=np.linspace(0,1,27); b=ss(np.clip(np.sin(np.pi*e)*2.2,0,1)); y=.085*np.cos(np.pi*e); K.pipa(f'{nm}__{tali}',np.stack([0*e,y,(zf(np.abs(y))-TK-.001)*(1-b)+pegang[1]*b],1),.0098,ns=11); [paku_pegang is not False and paku(K,f'{nm}__{paku_pegang or tepi or dalam}',np.array([[0,q*.084,zf(.084)+.0006]]),[[0,0,1.]],.0060,.0026) for q in(1,-1)]
    else:
        _,hz,xh=pegang; e=np.linspace(0,1,23); b=ss(np.clip(np.sin(np.pi*e)*2.2,0,1)); y=.075*np.cos(np.pi*e); K.pipa(f'{nm}__{tali}',np.stack([0*e+xh,y,(zf(np.hypot(xh,y))-TK-.001)*(1-b)+hz*b],1),.0092,ns=10)
        if bantal: p=np.linspace(-1,1,9); S2=lambda u,v:(lambda x,y:np.stack([x,y,zf(np.hypot(x,y))-TK-.006*np.clip(1-np.maximum(np.abs(u),np.abs(v))**6,0,1)],-1))(*np.broadcast_arrays(xh+.10+.075*np.asarray(u),.055*np.asarray(v))); K.lembar(f'{nm}__{bantal}',S2,p,p,0.,.0010,lambda Q:0*Q-[0,0,1.])
    return (lambda x,y:np.hypot(x,y)<R+.012),(lambda x,y:zf(np.minimum(np.hypot(x,y),R))-TK-.004)
# ---------------- menggantung sarung, kapak, tempat busur di sabuk ----------------
def _gantung(s,KP,titik_,sisi=1,pit=(50,58,66),yaw=(-12,-4,4),zz=(-.02,.01,.04),dy=-.012,jarak=.0038,tali='tali_kulit',logam=None,balik=False,x0=.13,tali_w=.0062,lengan_=True,lebar_tali=.0022,rel=None,luar=0.):
    """cari letak benda KP di pinggul (sisi 1 = kiri, -1 = kanan) supaya tidak menembus baju dan jauh dari lengan; titik_ = titik gantungan di ruang benda, masing-masing diberi tali ke sabuk. pit = kemiringan dari mendatar (90 = tegak); luar = ujung bawah menjauh dari badan (derajat), mengikuti rok yang melebar"""
    G=KP.hasil(); A=np.concatenate([titik_permukaan(m[0],m[2],.008) for m in G.values()]); T0=np.asarray(titik_[0],float); FB=np.minimum(s.B,.2); m_=np.array([sisi,1,1.]); best=None
    AR_=[m[0] for n,m in s.J.items() if isinstance(s.W.get(n),np.ndarray)]+[MANEKIN['tangan'][0],MANEKIN['manekin'][0]]; v=np.concatenate([np.asarray(a) for a in AR_]); v=v[(v[:,0]>.20)&(v[:,1]<-.30)&(v[:,1]>-1.)]; sa=(v-SH)@AF1; d=np.linalg.norm(v-(SH+np.clip(((v-SH)@AF1),0,AL1)[:,None]*AF1),axis=1); pr=(v-EL)@AF2; d2=np.linalg.norm(v-(EL+np.clip(pr,0,AL2+.15)[:,None]*AF2),axis=1); v=v[np.minimum(d,d2)<.11]; pr=(v-EL)@AF2; Ra,Rb=sumbu([0,0,1],16),sumbu([0,0,1],-8); bw=np.clip(pr/.04+.5,0,1)[:,None]; q=v-EL; q=(q@Rb.T*bw+q*(1-bw)+EL-SH)@Ra.T+SH; ka=cKDTree(q)
    for yw in yaw:
        for pt in pit:
            dr=np.array([np.sin(W(yw))*np.cos(W(pt)),-np.sin(W(pt)),-np.cos(W(yw))*np.cos(W(pt))]); up=u_(np.array([0,1.,0])-dr*dr[1]) if pt<89 else np.array([0,0,1.]); up=-up if not balik else up; R=np.stack([up,dr,np.cross(up,dr)],1); R=sumbu([0,0,1],luar)@R if luar else R
            for z in zz:
                for x in np.arange(x0,.46,.005):
                    T_=np.array([x,s.ys+dy,z])-R@T0; Q=A@R.T+T_; d=sampel(FB,s.lo,s.h,Q*m_)
                    if d.min()>jarak: break
                else: continue
                dl=ka.query(Q,distance_upper_bound=.2)[0]; dl=np.minimum(dl,.2).min() if lengan_ else .1; low=Q[:,1].min(); b=x+max(0,.014-dl)*60+max(0,yF+.08-low)*5+abs(pt-pit[len(pit)//2])*.0005+abs(z-zz[len(zz)//2])*.1+abs(yw)*.0004
                if best is None or b<best[0]: best=(b,yw,pt,z,x,R,T_,dl,low)
    assert best is not None,'tidak ada letak gantungan yang bebas'; _,yw,pt,z,x,R,T_,dl,low=best; print('  gantungan yaw',yw,'miring',pt,'z',z,'x',round(float(x),3),'lengan mm',round(dl*1000,1),'ujung y',round(float(low),3))
    for n,m in G.items(): m=putar(m,R,T_); s.K.tambah(n,m if sisi>0 else cermin([m])[0])
    for t in titik_:
        p1=(R@np.asarray(t,float)+T_)*m_; a=np.arctan2(p1[0],p1[2]-s.CZ); o=s.sabuk_teb; p0,pb,p00=s.Sb(a,.85,o+.0026),s.Sb(a,-.2,o+.0028),s.Sb(a,-1.35,o+.0020); c=Cs(range(5),np.array([p0,pb,p00,(p00+p1)/2+u_(s.luar(p1))*.004,p1]))(np.linspace(0,4,24))
        for _ in range(24): f=sampel(FB,s.lo,s.h,c); c=c+u_(s.luar(c))*(N.gaussian_filter1d(np.maximum(.0036-f,0)*(np.arange(24)>9),1.2)*.9)[:,None]
        nm=next(iter(G)).split('__')[0]; s.K.isi(f'{nm}__{tali}',[Sj.pita(c,np.repeat([[np.cos(a),0,-np.sin(a)]],24,0),lebar_tali,tali_w)])
        if logam: paku(s.K,f'{nm}__{logam}',s.Sb(a,.35,o+.0040),s.luar(s.Sb(a,.35)),.0040,.0022)
    return R,T_
Zirah.gantung=_gantung
