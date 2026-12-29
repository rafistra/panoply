"""kuda kirasir sekitar 1620: kuda yang sama, 152 cm (15 hand), warna abu-abu; pelana rendah berbantal, alas persegi berpinggir, tali ekor, dan sepasang sarung pistol
menurut Wallhausen 1616 gambar 9.   python3 kirasir_horse.py lihat | buat"""
import sys,os,json,base64; sys.path.insert(0,'/home/claude/zirah/bengkel/horses'); import numpy as np, saddle as Q
from saddle import *; from pose import DIAM; SK=1.016; D_='/home/claude/zirah/bengkel/horses/'
sig=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def lingkar(P,R,arah,ns=20,tutup0=False,tutup1=False):      # tabung bertepi: P (n,3), R (n,2) jari-jari (sumbu a,b), arah = sumbu b
    P=np.asarray(P,float); R=np.asarray(R,float); T=u_(np.gradient(P,axis=0)); b=u_(np.asarray(arah,float)-T*(T@np.asarray(arah,float))[:,None]); a=np.cross(b,T); w=np.linspace(0,2*np.pi,ns+1)[:-1]; G=P[:,None]+a[:,None]*(np.cos(w)[None,:,None]*R[:,None,:1])+b[:,None]*(np.sin(w)[None,:,None]*R[:,None,1:]); v,f=kisi(G,True); m=len(v); i=np.arange(ns); c=[]
    v=np.vstack([v,P[0],P[-1]]); 
    if tutup0: f=np.vstack([f,np.c_[np.full(ns,m),np.roll(i,-1),i]])
    if tutup1: f=np.vstack([f,np.c_[np.full(ns,m+1),m-ns+i,m-ns+np.roll(i,-1)]])
    return v,f
def sarung_pistol(tb,sd):
    """tabung kulit miring di bahu kuda; mulut di samping papan depan. Mengembalikan letak pistol (matriks laras, atas)"""
    a=np.array([.165,1.530,.098]); b=np.array([.235,1.110,.345]); t=np.linspace(0,1,26)[:,None]; g=np.array([sd,1,1.])
    q=(a+(b-a)*t); 
    for _ in range(30):          # geser keluar sampai bebas dari badan kuda, tetap lurus
        d,i=tb.k.t.query(q*g,k=6); n=tb.k.n[i].mean(1); s=((q*g-tb.k.v[i].mean(1))*n).sum(1); kur=np.maximum(.047-.018*t[:,0]-s,0); 
        if kur.max()<.001: break
        w=t[:,0]; a[0]+=(kur*(1-w)).max()*.7; b[0]+=(kur*w).max()*.7; q=a+(b-a)*t
    ax=u_(b-a); L=.500; b=a+ax*L; t=np.linspace(0,1,30); P=(a+(b-a)*t[:,None]); lu=np.array([1.,.15,0]); O={}
    ra=np.interp(t,[0,.10,.34,.55,1],[.043,.043,.034,.027,.0185]); rb=np.interp(t,[0,.10,.34,.55,1],[.034,.035,.030,.025,.0175]); m=lambda v:v*g; fl=lambda f:f if sd>0 else f[:,::-1]
    v,f=lingkar(P,np.c_[ra,rb],lu,22,False,True); vi,fi=lingkar(P[:12],np.c_[ra,rb][:12]-.004,lu,22); O['sarung_pistol']=[(m(v),fl(f)),(m(vi),fl(fi[:,::-1]))]
    r=lingkar(P[:2]+[[0,0,0],[0,0,0]],np.c_[ra,rb][:2],lu,22)
    # kerah kulit terlipat di mulut, ujungnya meruncing di sisi luar
    w=np.linspace(0,2*np.pi,45)[:-1]; T=ax; bb=u_(lu-T*(T@lu)); aa=np.cross(bb,T); G=[]
    for u in np.linspace(0,1,9):
        pj=.060+.050*np.clip(np.sin(w),0,1)**3; s=-.006+u*pj; rr=.0055+.0065*np.sin(np.pi*min(u*1.15,1))**.7; G.append(a+T*s[:,None]+aa*(np.cos(w)*(np.interp(s/L,t,ra)+rr))[:,None]+bb*(np.sin(w)*(np.interp(s/L,t,rb)+rr))[:,None])
    G=np.array(G); v,f=kisi(G,True); v2=np.vstack([G[0],a+(G[0]-a)*.86]); k=len(w); i=np.arange(k); f2=np.c_[i,np.roll(i,-1),np.roll(i,-1)+k]; f3=np.c_[i,np.roll(i,-1)+k,i+k]; O['kerah_sarung']=[(m(v),fl(f[:,::-1])),(m(v2),fl(np.vstack([f2,f3])))]
    O['kerah_sarung'].append((lambda x:(m(x[0]),fl(x[1])))(tabung(G[-1],.0022,True))); O['kerah_sarung'].append((lambda x:(m(x[0]),fl(x[1])))(tabung(G[0]*.5+(a+(G[0]-a)*.86)*.5,.0050,True)))
    # tutup ujung besi
    e=np.linspace(0,1,7); v,f=lingkar(b+ax*(e[:,None]*.030-.022),np.c_[np.interp(e,[0,.7,1],[.0205,.0205,.010]),np.interp(e,[0,.7,1],[.0195,.0195,.010])],lu,18,True,True); O['besi']=[(m(v),fl(f))]
    # tali ke pelana: dari kerah ke papan depan, dan satu sabuk penahan ke tali dada
    p=a+ax*.055+aa*0-bb*.030; q0=np.array([.095,1.590,.030]); c=mulus(np.array([a+ax*.050+[-.030,.022,-.010],(a+q0)/2+[.012,.045,0],q0]),18); O['tali_pistol']=[(lambda x:(m(x[0]),fl(x[1])))(betul(*pita(c,np.tile([.6,.8,0],(18,1)),.020,.004)))]
    for s in(.30,.66): c0=a+ax*L*s; i=np.interp(s,t,ra)+.0012; j=np.interp(s,t,rb)+.0012; O['tali_pistol'].append((lambda x:(m(x[0]),fl(x[1])))(lingkar(np.array([c0-ax*.009,c0-ax*.0085,c0+ax*.0085,c0+ax*.009]),np.array([[i-.003,j-.003],[i+.0022,j+.0022],[i+.0022,j+.0022],[i-.003,j-.003]]),lu,22)))
    return O,(a*g,ax*g,u_(lu)*g)
def tambahan(tb,pp):
    O={}; jd=dudukan2(pp); U,V=np.meshgrid(np.linspace(0,1,50),np.linspace(-1,1,91),indexing='ij'); sudut=lambda a,m,k:1-k*(1-np.sqrt(1-((a-m)/(1.0001-m)).clip(0,1)**2))
    F0=lambda u,v,t,l=1.:permukaan(pp,-.275+(.5-u)*.640*sudut(np.abs(v),.93,.07),v*.455,.004+t)
    O['alas']=[lembar(F0,U,V,.010)]
    # pinggiran warna pada alas: pita di tiga sisi tiap belah
    L=[]
    for sd in(1,-1):
        for (u0,u1,v0,v1) in((.015,.075,.36,.985),(.925,.985,.36,.985),(.015,.985,.90,.985)):
            u,v=np.meshgrid(np.linspace(u0,u1,8 if u1-u0<.2 else 50),np.linspace(v0,v1,8 if v1-v0<.2 else 30),indexing='ij'); L.append(lembar(lambda u,v,t:F0(u,v,t+.0085),u,v*sd,.0035) if sd>0 else (lambda x:x)(lembar(lambda u,v,t:F0(u,v,t+.0085),u,v*sd,.0035)))
    O['lis_alas']=L
    def F(u,v,t):
        a=np.abs(v); z=-.243+(.5-u)*.500*(1-.20*((a-.5).clip(0)/.5)**1.5)*sudut(a,.84,.18); kt=.0050*np.abs(np.sin(u*np.pi*7))**.6*np.exp(-(a/.42)**6); return permukaan(pp,z,v*.430,jd(z,v*.430)+t+kt*(t>0))
    O['dudukan']=[lembar(F,U,V,.005)]
    O['busur']=[*busur(pp,jd,.008,.10,.098,.0,t=.036,lebar=.142,bawah=.030),*busur(pp,jd,-.486,-.42,.085,.075,t=.036,lebar=.190,bawah=.020)]; O['busur']=[O['busur'][0],O['busur'][2]]; k_=[busur(pp,jd,.008,.10,.098,.0,t=.036,lebar=.142,bawah=.030)[1],busur(pp,jd,-.486,-.42,.085,.075,t=.036,lebar=.190,bawah=.020)[1]]
    # gulungan bantal di tepi atas papan
    def gul(z0,maju,tinggi,lengkung,lebar,bawah,r):
        P0,_=permukaan(pp,np.array([z0]),np.array([0.]),np.array([0.])); y0=P0[0,1]+jd(np.array([z0]),np.array([0.]))[0]; a=np.linspace(-1,1,60); th=a*np.radians(92); x=np.sin(th)*lebar; y=y0-bawah+np.where(np.cos(th)>0,np.cos(th)*(tinggi+bawah),np.cos(th)*.05); tg=np.clip((y-y0+.02)/tinggi,0,1.2); z=z0+maju*(y-y0).clip(-.05)+np.sign(maju)*.028*tg**3+lengkung*(x/.15)**2; return tabung(np.c_[x,y,z],r*(1-.35*np.abs(a)**4),ns=12)
    O['bantal']=[gul(.008,.10,.098,.0,.142,.030,.0215),gul(-.486,-.42,.085,.075,.190,.020,.0225)]
    a=np.linspace(-1,1,60)
    # tali dada berpaku, sedikit lebih lebar
    p0=np.array([0,1.190,-.03]); p1=np.array([0,1.060,.44]); n=u_(np.cross(p1-p0,[1,0,0])); P,N_=tb.cincin(p0,n,.004,lambda L:(L[:,2]>-.12)&(np.abs(L[:,0])<.34),jml=260); m=P[:,2]>.030; i=np.nonzero(m)[0]; k=np.nonzero(m&~np.roll(m,1))[0][0]; idx=[(k+j)%len(P) for j in range(len(i))]; O['dada']=[betul(*pita(P[idx],N_[idx],.036,.0045))]
    O['kuningan']=[]; S=lur(P[idx],25); 
    from parts import bola
    def paku(p,r=.0085):
        q,nn=tb.k.dorong(np.asarray(p,float)[None],.010); v,f=bola((0,0,0),1.,n=2); v=v*r; h=v@nn[0]; O['kuningan'].append((v-np.outer(h*.45,nn[0])+q[0],f))
    [paku(p) for p in S[1:-1]]
    # tali ekor: tengah punggung ke pangkal ekor, melintang di pinggul, dan mendatar ke bawah ekor
    y=lambda z:float(tb.m.vertices[(np.abs(tb.m.vertices[:,2]-z)<.012)&(np.abs(tb.m.vertices[:,0])<.02)][:,1].max())
    zz=np.linspace(-.53,-1.115,46); c=np.c_[0*zz,[y(z)+.004 for z in zz],zz]; c[:,1]=np.convolve(np.pad(c[:,1],4,mode='edge'),np.ones(9)/9,'valid'); O['tali_ekor']=[betul(*pita(c,np.tile([0,1.,-.1],(46,1)),.030,.005))]
    P,N_=tb.cincin(np.array([0,1.1,-.735]),[0,0,1],.004,lambda L:L[:,1]>.55,jml=300); m=P[:,1]>1.235; i=np.nonzero(m)[0]; k=np.nonzero(m&~np.roll(m,1))[0][0]; idx=[(k+j)%len(P) for j in range(len(i))]; O['tali_ekor'].append(betul(*pita(P[idx],N_[idx],.028,.0045)))
    for sd in(1,-1):
        g=np.array([sd,1,1.]); r0=P[idx][np.argmin(np.where(P[idx][:,0]*sd>0,P[idx][:,1],9))]
        for K in([r0,r0*[1,1,0]+[-.004*sd,.045,-.90],[.150*sd,1.325,-1.085],[.045*sd,1.390,-1.150]],[r0,[.268*sd,1.262,-.660],[.262*sd,1.290,-.590]]):
            q=mulus(np.array(K,float),46); q,nn=tb.k.dorong(q,.0045)
            for _ in range(6): q[1:-1]=(q[:-2]+2*q[1:-1]+q[2:])/4
            q,nn=tb.k.dorong(q,.0045); nn=u_(sum(np.roll(nn,j,0) for j in(-1,0,1))); O['tali_ekor'].append(betul(*pita(q,nn,.026,.0045)))
        q,nn=tb.k.dorong(r0[None],.006); v,f=tabung(np.array([q[0]-nn[0]*.002,q[0]+nn[0]*.006,q[0]+nn[0]*.0085]),np.array([.030,.029,.018]),ns=20); O['kuningan'].append((v,f)); paku(r0,.012)
    PI=[]
    for sd,nm in((1,'ki'),(-1,'ka')):
        o,l=sarung_pistol(tb,sd); [O.setdefault(k,[]).extend(x) for k,x in o.items()]; PI.append((nm,l)); O['pistol_'+nm]=pistol(l,sd)
    return O,jd,PI
def dudukan2(pp):
    ang=lambda z:np.interp(z,[-.500,-.43,-.30,-.18,-.08,.015],[.080,.060,.047,.047,.056,.070])
    def j(z,v): a=np.abs(v); w=np.exp(-(a/.115)**4); return .016+ang(z)*w+.012*np.exp(-((a-.17)/.05)**2)
    return j
KP={'pistol__kayu':(92,56,31),'pistol__tepi':(140,140,142),'pistol__besi':(66,66,70),'pistol__dalam':(28,27,27)}
def pistol(l,sd):                 # pistol kirasir di dalam sarungnya; kunci roda menghadap keluar
    a,ax,lu=l; Z=np.load('/home/claude/zirah/bengkel/kirasir/tmp/pistol.npy',allow_pickle=True)[0]; c,s=np.cos(np.radians(30)),np.sin(np.radians(30)); b0=np.array([0,c,s]); t0=np.array([0,s,-c]); x0=np.cross(b0,t0); out=[]
    # sisi atas pistol menghadap kepala kuda bagian atas; kunci (sisi -x atau +x) keluar
    t1=u_(np.array([0,.55,.84])-ax*(ax@np.array([0,.55,.84]))); x1=np.cross(ax,t1); R=np.outer(ax,b0)+np.outer(t1,t0)+np.outer(x1,x0); B_=np.asarray(Z['pistol__besi'][0]); B_=B_[(B_@b0)>.30]; o=a-ax*.050-t1*float((B_@t0).mean())-x1*float((B_@x0).mean())
    for n,m in Z.items(): out.append(((np.asarray(m[0])@R.T)*1.+o,np.asarray(m[2]),KP[n]))
    return out
WR=dict(alas=(34,50,92),lis_alas=(176,140,72),dudukan=(74,44,30),busur=(52,32,23),bantal=(88,54,36),dada=(48,31,23),tali_ekor=(48,31,23),sarung_pistol=(66,42,28),kerah_sarung=(98,62,38),tali_pistol=(44,29,21),kuningan=(170,134,66),besi=(150,148,145))
if __name__=='__main__' and sys.argv[1:]==['lihat']:
    from view import lukis2,jejer; v0,f0,_=utuh(); tb=Tubuh(v0,f0); pp=penampang(tb); O,jd,_=tambahan(tb,pp); Z=np.load(D_+'hasil_diam.npz'); L=[(Z[k+'|v'],Z[k+'|f'].astype(int),(150,150,155) if k=='kuda' else (90,90,95)) for k in('kuda','rambut','kuku','mata','perut','tali_kaki','sanggurdi','kekang','besi_kekang','kendali')]
    for k,x in O.items():
        for p in x: L.append((p[0],p[1],np.array(p[2] if len(p)>2 else WR[k])[::-1]))
    print({k:sum(len(p[1]) for p in x) for k,x in O.items()}); jejer([lukis2(L,np.pi/2),lukis2(L,.75),lukis2(L,2.4),lukis2(L,np.pi/2,c=(0,1.4,.05),t=1.1),lukis2(L,.5,.25,c=(0,1.45,.0),t=1.0),lukis2(L,2.6,.4,c=(0,1.4,-.4),t=1.3)],3,'/tmp/k.png')

def buat(tg,tapak):
    """tg: tangan kiri, tapak: telapak; koordinat kuda sebelum diperbesar"""
    src=open(D_+'export_model.py').read(); src=src[:src.index("if __name__=='__main__':")].replace("wr=dict(","wr=dict(").replace("    for k,L in O.items():\n        for a,g in L:","    wr.update(WR17,pistol_ki=(1,1,1),pistol_ka=(1,1,1))\n    for k,L in O.items():\n        for a,g in L:"); import types
    E=types.ModuleType('eks17'); E.WR17=WR; exec(src,E.__dict__); asli=E.semua; sudah=[0]
    def semua17(vb,fb,kepala=lambda P:P,**k):
        O,r=asli(vb,fb,kepala,**k); [O.pop(x,None) for x in('alas','dudukan','busur','dada')]; T,_,PI=tambahan(Tubuh(vb,fb),r[1]); 
        for x,L in T.items(): O.setdefault(x,[]).extend([p[:2] for p in L])
        return O,r
    E.semua=semua17
    d='/tmp/k17/'; os.makedirs(d,exist_ok=True); E.KL=d; h=D_+'hasil_diam.npz'; import shutil; shutil.copy(h,d+'simpan.npz'); shutil.copy(h,d+'asli.npz')
    # pistol membawa warnanya sendiri: tulis() memecah a,g saja, jadi warna disisipkan lewat derau
    E.__dict__['_pst']=None
    try: E.tulis('diam',DIAM,tg,tapak); shutil.move(h,D_+'hasil_k_diam.npz')
    finally: shutil.copy(d+'simpan.npz',h)
    Z=dict(np.load(D_+'hasil_k_diam.npz')); [Z.__setitem__(k,Z[k]*SK) for k in Z if k.endswith('|v')]; np.savez(D_+'hasil_k_diam.npz',**Z)
    J=json.load(open(d+'stand.json')); ga=lambda b,t:np.frombuffer(base64.b64decode(b),t); r3=np.random.default_rng(9)
    from scipy.ndimage import gaussian_filter, map_coordinates as mc; R3=gaussian_filter(r3.normal(size=(40,80,80)),1.6); R3/=R3.std(); dr=lambda p,s:mc(R3,((p+[.6,.1,1.5])/s%np.array(R3.shape)).T,order=1,mode='wrap')
    for k,b in J['bagian'].items():
        p=ga(b['p'],'<i2').reshape(-1,3)/8000.*SK; c=ga(b['c'],np.uint8).reshape(-1,3).astype(float); x,y,z=p.T
        if k=='kuda':      # abu-abu bertotol; kaki, moncong, dan lutut lebih gelap
            L=(c.mean(1)/54.).clip(.05,1.7); terang=np.array([128,125,121.]); q=terang*L[:,None]**.38; kaki=1-sig(.42,.86,y+.02*dr(p,.05)); q=q*(1-kaki[:,None]*.56)+np.array([58,56,56.])*kaki[:,None]*.30
            tot=np.clip(dr(p,.030)*.9,-1,1.6); m=sig(.75,1.05,y)*(1-sig(.10,.45,z))*sig(-1.35,-.95,-abs(z+.62)-.6); q=q*(1+.24*(np.clip(tot,-.7,1.4)*m)[:,None]); q=q*(1-.16*(sig(.55,.95,y)*(1-sig(1.0,1.25,y)))[:,None]); q=q*(1+.05*dr(p,.012))[:,None]; c=q
        if k=='rambut': L=(c.mean(1)/22.).clip(.4,1.7)[:,None]; ek=sig(.0,.35,(z<-.8)*(1.35-y))[:,None]; c=(np.array([74,71,70.])*(1-ek)+np.array([126,122,116.])*ek)*L**.7
        if k=='kuku': c=c*1.15
        if k.startswith('pistol_'):
            nm=T_pistol(); o=0; L=[]
            d_,i_=nm[k].query(p); c=nm['w'][k][i_]*(1+.05*dr(p,.01))[:,None]
        b.update(p=b64_(np.round(p*8000).astype('<i2')),c=b64_(np.round(np.clip(c,0,255)).astype(np.uint8)))
    f='/home/claude/zirah/page/horses/kirasir_stand.json'; json.dump(J,open(f,'w'),separators=(',',':')); print('k_diam',os.path.getsize(f)//1000,'KB',{k:len(b['i']) for k,b in J['bagian'].items()}); v=Z['kuda|v']; print('gumba',v[np.abs(v[:,2]-.05)<.1][:,1].max().round(3))
b64_=lambda a:base64.b64encode(a.tobytes()).decode(); _TP={}
def T_pistol():
    if _TP: return _TP
    from scipy.spatial import cKDTree; v0,f0,_=utuh(); tb=Tubuh(v0,f0); _TP['w']={}
    for sd,nm in((1,'ki'),(-1,'ka')):
        _,l=sarung_pistol(tb,sd); P=[];W=[]
        for v,f,w in pistol(l,sd): c=v[f]; q=np.concatenate([v,c.mean(1)]); P.append(q*SK); W.append(np.tile(np.array(w,float),(len(q),1)))
        _TP['pistol_'+nm]=cKDTree(np.vstack(P)); _TP['w']['pistol_'+nm]=np.vstack(W)
    return _TP
