exec(open(__import__('os').path.join(__import__('os').path.expanduser('~'),'Documents','Zirah Richard I','rb.py'),encoding='utf-8').read())
from mathutils import Quaternion
bahan2(); D=json.load(open(os.path.join(DIR,'dasar.json'))); sc=bpy.context.scene
qm=lambda q:np.array(Quaternion((q[3],q[0],q[1],q[2])).to_matrix())
Rs,ps_=qm(D['sarung']['q']),np.array(D['sarung']['p']); Rp,pp=qm(D['perisai']['q']),np.array(D['perisai']['p'])
def tempat(o,R,p):   # taruh benda (dibuat di ruang lokal situs) pada letak pakainya
    M=np.array([[1,0,0],[0,0,-1],[0,1,0]],float); A=np.eye(4); A[:3,:3]=M@R@M.T; A[:3,3]=M@p; o.matrix_world=Matrix(A.tolist())
# ---- mantel: terapkan jatuhan, lalu bros dan tali dada
m=bpy.data.objects['mantel']
if any(q.type=='CLOTH' for q in m.modifiers):
    terap(m); m.vertex_groups.clear()
NU,NR=140,92; X=np.empty(len(m.data.vertices)*3); m.data.vertices.foreach_get('co',X); X=B2S(X.reshape(-1,3)).reshape(NU,NR,3)
if '_pose' in bpy.data.objects: bpy.data.objects['_pose'].hide_set(True)
bt=bvh('tudung_rantai','baju_rantai','sarung_tangan'); L=[];E_=[]
b=bvh('mantel')
B0=[]
for i,sg in((3,-1),(NU-4,1)):
    q=X[i,2]; h=b.find_nearest(Vector(q)); n=np.array(h[1]); up=np.array([0,1.,0]); n=n if n@up>0 else -n; c=np.array(h[0])+n*.0035; a1=u_(np.cross(n,[.2,.1,1.])); a2=np.cross(n,a1); B0.append((c,n))
    pr=[(0,.0070),(.007,.0066),(.009,.0038),(.0135,.0044),(.0165,.0036),(.0185,.0008),(.0185,-.0030),(0,-.0030)]; ph=np.arange(28)*2*np.pi/28; S=np.stack([np.stack([c+(a1*math.cos(t)+a2*math.sin(t))*max(r,1e-4)+n*z for t in ph]) for r,z in pr]); L.append(kisi(S,False,True))
    for t in ph[::4]: L.append(bola(c+(a1*math.cos(t)+a2*math.sin(t))*.0112+n*.0046,.0021,seg=8,rg=4))
v,f,_=gab(L); luar(obj('mantel_bros',v,f,None,'emas',sudut=40))
# tali dada dari bros ke bros, melandai di atas tudung rantai
for k,turun in((0,.018),(1,.034)):
    t=np.linspace(0,1,40)[:,None]; p=B0[0][0]*(1-t)+B0[1][0]*t; p[:,1]-=turun*4*(t*(1-t))[:,0]; p[:,1]-=.004*k
    for i in range(1,39):
        h=bt.ray_cast(Vector((p[i,0],p[i,1],.35)),Vector((0,0,-1)),.5); w=min(1,min(i,39-i)/5.); z=h[0].z+.0052 if h[0] is not None else p[i,2]; p[i,2]=p[i,2]*(1-w)+max(z,p[i,2])*w
    for _ in range(4): p[1:-1]=(p[:-2]+2*p[1:-1]+p[2:])/4
    for i in range(1,39):
        h=bt.find_nearest(Vector(p[i])); d=(Vector(p[i])-h[0]).dot(h[1]); 
        if d<.0036: p[i]+=np.array(h[1])*(.0036-d)
    E_.append(pipa(p,.0030,ns=8))
v,f,_=gab(E_); luar(obj('mantel_tali',v,f,None,'sutra',sudut=0))
# ---- PEDANG: bilah beralur lebar, silang lurus, hulu cakram (stempel 1198; bandingan pedang kaisar Otto IV)
YB,LB=.065,.750; y=np.concatenate([np.linspace(YB-.004,YB+LB*.90,40),YB+LB*(.90+.10*np.linspace(0,1,13)[1:])]); s=(y-YB)/LB; w=.0268*(1-.40*np.clip(s,0,1)); k=np.clip((s-.90)/.10,0,1); w=w*np.sqrt(np.clip(1-k**2.1,0,1))+.0004; t=.00255*(1-.45*np.clip(s,0,1))*(1-k*.6); al=.40*(1-ss((s-.70)/.10)); S=[]
for i in range(len(y)):
    X_=np.array([-1,-.72,-.46,-.40,-.2,0,.2,.40,.46,.72,1]); z=np.array([.05,.62,1,.92,.55,.45,.55,.92,1,.62,.05]) if al[i]>.02 else np.array([.05,.42,.72,.78,.92,1,.92,.78,.72,.42,.05]); g=al[i]/.40; z=np.array([.05,.62,1,.92,.55,.45,.55,.92,1,.62,.05])*g+np.array([.05,.42,.72,.78,.92,1,.92,.78,.72,.42,.05])*(1-g); P=[[x*w[i],y[i],zz*t[i]] for x,zz in zip(X_,z)]+[[x*w[i],y[i],-zz*t[i]] for x,zz in zip(X_[::-1][1:-1],z[::-1][1:-1])]; S.append(P)
S=np.array(S); v,f=kisi(S,False,True); nr=S.shape[1]; f+=[tuple(range(nr)),tuple((len(y)-1)*nr+i for i in range(nr))[::-1]]; luar(obj('pedang_bilah',v,f,None,'baja',sudut=24))
L=[]; xs=np.linspace(-.108,.108,25); h=.0062+.0016*(np.abs(xs)/.108)**2; dz=.0078-.0022*(np.abs(xs)/.108); pr=[(-1,-.6),(-1,.6),(-.6,1),(.6,1),(1,.6),(1,-.6),(.6,-1),(-.6,-1)]; S=np.stack([np.stack([xs,.0605+a*h,b*dz],-1) for a,b in pr],1); v,f=kisi(S,False,True); f+=[tuple(range(8)),tuple(24*8+i for i in range(8))[::-1]]; L.append((v,f))
for sx in(1,-1): L.append(bola([sx*.109,.0605,0],.0082,(.62,1,.86),seg=12,rg=8))
for sx in np.linspace(-.075,.075,7):
    for sz in(1,-1): L.append(bola([sx,.0605,sz*(.0078-.0022*abs(sx)/.108)],.0017,seg=6,rg=4))
pr=[(0,.0100),(.010,.0098),(.0135,.0074),(.0165,.0078),(.0215,.0062),(.0245,.0034),(.0250,0)]; pr=pr+[(r,-z) for r,z in pr[::-1][1:]]; ph=np.arange(36)*2*np.pi/36; cy=-.0545-.0225; S=np.stack([np.stack([np.stack([max(r,1e-4)*np.cos(ph),cy+max(r,1e-4)*np.sin(ph),np.full(36,z)],-1)],0)[0] for r,z in pr]); L.append(kisi(S,False,True)); L.append(bola([0,cy-.0262,0],.0042,(1,.8,1),seg=10,rg=6))
for y0 in(-.0535,.0520): v,f=pipa(np.stack([.0158*np.cos(ph),np.full(36,y0),.0124*np.sin(ph)],1),.0022,True,ns=6); L.append((v,f))
v,f,_=gab(L); luar(obj('pedang_hulu',v,f,None,'emas',sudut=38))
y=np.linspace(-.0545,.0545,24); S=np.stack([np.stack([(.0148+.0016*math.cos((q)/.0545*np.pi/2))*np.cos(ph),np.full(36,q),(.0112+.0012*math.cos(q/.0545*np.pi/2))*np.sin(ph)],-1) for q in y]); v,f=kisi(S,False,True); luar(obj('pedang_gagang',v,f+[tuple(range(36)),tuple(23*36+i for i in range(36))[::-1]],None,'sutra'))
tt=np.linspace(0,1,190); an=tt*2*np.pi*8.5; yy=-.050+.100*tt; q=np.cos(yy/.0545*np.pi/2); v,f=pipa(np.stack([(.0151+.0016*q)*np.cos(an),yy,(.0115+.0012*q)*np.sin(an)],1),.00095,ns=5); luar(obj('pedang_kawat',v,f,None,'emas',sudut=0))
# ---- SARUNG bersisik perak
y=np.linspace(.0705,.826,46); s=(y-.0705)/.7555; w=.0318*(1-.32*s); d=.0088*(1-.15*s); k=np.clip((s-.93)/.07,0,1); w=w*np.sqrt(np.clip(1-.72*k**2,0,1)); nn=40; ph=np.arange(nn+1)*2*np.pi/nn; S=np.stack([np.stack([w[i]*np.sign(np.cos(ph))*np.abs(np.cos(ph))**.9,np.full(nn+1,y[i]),d[i]*np.sin(ph)],-1) for i in range(len(y))]); uv=np.stack([np.broadcast_to(ph/(2*np.pi)*.130/.052,(len(y),nn+1)),np.broadcast_to((-y/.052)[:,None],(len(y),nn+1))],-1); v,f=kisi(S); o=luar(obj('sarung_sisik',v,f,uv.reshape(-1,2),'sisik',sudut=0))
if np.array(o.data.polygons[5].normal)@np.array(S2B(np.array([v[f[5][0]][0],0,v[f[5][0]][2]])))<0: luar(o,True)
L=[]
for sx in(1,-1): L.append(pipa(np.stack([sx*(w+.0004),y,0*y],1),.0026,ns=6))
def cincin(y0,y1,tb):
    ph=np.arange(40)*2*np.pi/40; A_=[]
    for a,bb in((y0,0),(y0,tb),(y0+.002,tb+.0008),(y1-.002,tb+.0008),(y1,tb),(y1,0)): ww,dd=np.interp(a,y,w),np.interp(a,y,d); A_.append(np.stack([(ww+.0018+bb)*np.cos(ph),np.full(40,a),(dd+.0004+bb)*np.sin(ph)],-1))
    return kisi(np.array(A_),False,True)
v,f,_=gab(L); luar(obj('sarung_tepi',v,f,None,'perak',sudut=0)); L=[cincin(.0675,.092,.0016),cincin(.196,.210,.0014),cincin(.775,.827,.0014)]; L.append(bola([0,.829,0],.0072,(2.0,.62,1.05),seg=14,rg=8)); v,f,_=gab(L); luar(obj('sarung_emas',v,f,None,'emas',sudut=40))
for n in('pedang_bilah','pedang_hulu','pedang_gagang','pedang_kawat','sarung_sisik','sarung_tepi','sarung_emas'): tempat(bpy.data.objects[n],Rs,ps_)
# ---- SABUK sutra: mengikuti baju rantai, menyangga sarung di dua titik
bj=bvh('baju_rantai'); T1,T2=[Rs@np.array([0,q,0])+ps_ for q in(.107,.182)]; CZ_=-.03
def keliling(y_at,off,nm=180):
    P=[]
    for t in np.arange(nm)*2*np.pi/nm:
        d=Vector((math.sin(t),0,math.cos(t))); y=y_at(t); R=.40; lim=min(R,(.205 if y>-.72 else .232)/max(abs(d.x),1e-6)); h=bj.ray_cast(Vector((0,y,CZ_))+d*lim,-d,lim); r=lim-h[3] if h[0] is not None else np.nan; P.append(r)
    r=np.array(P); id_=np.arange(nm); ok=np.isfinite(r); r=np.interp(id_,id_[ok],r[ok],period=nm)
    r=np.max([np.roll(r,k) for k in range(-3,4)],0)
    for _ in range(6): r=(np.roll(r,1)+2*r+np.roll(r,-1))/4
    t=id_*2*np.pi/nm; return np.stack([np.sin(t)*(r+off),np.array([y_at(q) for q in t]),CZ_+np.cos(t)*(r+off)],1)
ta=math.atan2(T1[0],T1[2]-CZ_); yb=lambda t:-.634-.030*math.cos(t-ta); P=keliling(yb,.0032); w_=.030
v,f=pita(P,[0,1,0],w_,.0042,True); L=[(v,f)]
i0=int(round((ta%(2*np.pi))/(2*np.pi)*180))
rk=np.array([np.linalg.norm(P[(i0+k)%180]-T1) for k in range(-12,13)]); 
def lilit(T,arah0,arah1):   # tali dari sabuk memeluk sarung
    ww=np.interp(T,y,w)+.0052; dd=np.interp(T,y,d)+.0036; ph=np.arange(36)*2*np.pi/36; q=np.stack([ww*np.cos(ph),np.full(36,T),dd*np.sin(ph)],-1)@Rs.T+ps_; return pita(q,Rs@np.array([0,1.,0]),.017,.0030,True),q
(l1,q1),(l2,q2)=lilit(.107,0,0),lilit(.182,0,0); L+=[l1,l2]
def sambung(a,b,w0):
    t=np.linspace(0,1,14)[:,None]; p=a*(1-t)+b*t; 
    for i in range(14):
        h=bj.find_nearest(Vector(p[i])); d_=(Vector(p[i])-h[0]).dot(h[1]); 
        if d_<.0042: p[i]+=np.array(h[1])*(.0042-d_)
    return pita(p,[0,1,0],w0,.0032)
info={}
for q,off,nm_ in((q1,14,'depan'),(q1,-14,'belakang'),(q2,-26,'bawah')):
    tj=P[(i0+off)%180]; j=np.argmin(np.linalg.norm(q-tj,axis=1)); L.append(sambung(tj,q[j],.018)); info[nm_]=round(float(np.linalg.norm(tj-q[j])),3)
v,f,_=gab(L); luar(obj('sabuk_sutra',v,f,None,'sutra',sudut=50))
# gesper emas, lidah, ujung sabuk, dan hiasan
G=[]; ig=(i0-34)%180
def bingkai(i): p=P[i%180]; tg=u_(P[(i+1)%180]-P[(i-1)%180]); n=u_(np.array([p[0],0,p[2]-CZ_])); n=u_(n-tg*(n@tg)); return p,tg,n,np.cross(n,tg)
p,tg,n,bb=bingkai(ig); bb=bb if bb[1]>0 else -bb; ph=np.arange(28)*2*np.pi/28; c=p+n*.0040; G.append(pipa(np.stack([c+tg*.017*np.sign(math.cos(a))*abs(math.cos(a))**.7+bb*.0225*np.sign(math.sin(a))*abs(math.sin(a))**.7 for a in ph]),.0028,True,ns=8)); G.append(pipa(np.stack([c-tg*.017+n*.0012,c+tg*.0+n*.0030,c+tg*.018+n*.0018]),.0017,ns=6))
for k in range(0,180,9):
    if min((k-ig)%180,(ig-k)%180)<5 or min((k-i0)%180,(i0-k)%180)<13: continue
    p,tg,n,bb=bingkai(k); c=p+n*.0022
    S=np.stack([np.stack([c+n*z+(tg*math.cos(a)+bb*math.sin(a))*max(r,1e-4)*(1+.16*math.cos(8*a)) for a in np.arange(32)*2*np.pi/32]) for r,z in((0,.0034),(.0042,.0030),(.0052,.0016),(.0085,.0014),(.0092,-.0012))]); G.append(kisi(S,False,True))
v,f,_=gab(G); luar(obj('sabuk_emas',v,f,None,'emas',sudut=40))
# ujung sabuk menjuntai di depan
p,tg,n,bb=bingkai(ig-3); kk=np.linspace(0,1,16); q=np.stack([p+n*.006+np.array([0,-1.,0])*k*.21+tg*0 for k in kk])
for i in range(16):
    h=bj.ray_cast(Vector(q[i]+n*.2),Vector(-n),.4); 
    if h[0] is not None: q[i]=np.array([q[i][0],q[i][1],q[i][2]])+n*((np.array(h[0])-q[i])@n+.0050)
for _ in range(3): q[1:-1]=(q[:-2]+2*q[1:-1]+q[2:])/4
v,f=pita(q,tg,.024,.0034); luar(obj('sabuk_ujung',v,f,None,'sutra',sudut=50)); v,f=pita(np.stack([q[-1]+np.array([0,.010,0]),q[-1],q[-1]+np.array([0,-.014,0]),q[-1]+np.array([0,-.022,0])]),tg,[.0262,.0262,.022,.004],.0056); luar(obj('sabuk_ujung_emas',v,f,None,'emas'))
# ---- TAJI runcing berlapis emas
ck=bvh('celana_rantai'); An=np.array(D['J']['ankle']); L=[];K=[]
def kaki(y,t,c,out=.16): d=Vector((math.sin(t),0,math.cos(t))); h=ck.ray_cast(Vector((c[0],y,c[2]))+d*out,-d,out); return out-h[3] if h[0] is not None else np.nan
arah=np.array([.30,0,.954])    # arah telapak kiri (keluar sedikit)
cs=[]; 
for y in(-1.60,): 
    zz=np.array([[kaki(y,t,An,.10)] for t in np.linspace(0,2*np.pi,72,endpoint=False)])[:,0]
c=An.copy(); yt=-1.588; t0=math.atan2(arah[0],arah[2])+np.pi   # tumit
th=np.linspace(-1.62,1.62,41); r=np.array([kaki(yt+.010*(abs(a)/1.62)**2,t0+a,c,.13) for a in th]); ok=np.isfinite(r); r=np.interp(th,th[ok],r[ok]); 
for _ in range(4): r[1:-1]=(r[:-2]+2*r[1:-1]+r[2:])/4
U=np.stack([[c[0]+math.sin(t0+a)*(q+.0036),yt+.012*(abs(a)/1.62)**2,c[2]+math.cos(t0+a)*(q+.0036)] for a,q in zip(th,r)]); L.append(pita(U,[0,1,0],.010-.003*np.abs(th/1.62),.0034))
tm=U[20]; bk=np.array([math.sin(t0),0,math.cos(t0)]); lh=np.stack([tm-bk*.001,tm+bk*.012+[0,.001,0],tm+bk*.026+[0,-.001,0]]); L.append(pipa(lh,[.0046,.0036,.0034],ns=10)); L.append(bola(tm+bk*.028+[0,-.0012,0],.0072,seg=12,rg=8)); L.append(pipa(np.stack([tm+bk*.031+[0,-.0014,0],tm+bk*.038+[0,-.002,0],tm+bk*.050+[0,-.003,0]]),[.0052,.0036,.0004],ns=10))
for e in(0,-1): L.append(bola(U[e]+(U[e]-c)*[1,0,1]*.05,.0058,(1,1,1),seg=10,rg=6))
# tali kulit lewat punggung kaki dan bawah telapak
def cari(p0,ar,jauh=.2): h=ck.ray_cast(Vector(p0-np.array(ar)*jauh),Vector(ar),jauh*1.6); return np.array(h[0]) if h[0] is not None else None
ax_s=u_(U[-1]-U[0]); mid=(U[0]+U[-1])/2; fw=arah
def busur(atas):
    Q=[]; 
    for a in np.linspace(0,np.pi,31):
        dr=ax_s*math.cos(a)*-1+(np.array([0,.80,0])+fw*.60 if atas else np.array([0,-1.,0])+fw*.12)*math.sin(a); dr=u_(dr); h=ck.ray_cast(Vector(mid+dr*.16),Vector(-dr),.16); Q.append(np.array(h[0])+dr*.0030 if h[0] is not None else mid+dr*.04)
    Q=np.array(Q); Q[0]=U[0]+(U[0]-c)*[1,0,1]*.02; Q[-1]=U[-1]+(U[-1]-c)*[1,0,1]*.02
    for _ in range(3): Q[1:-1]=(Q[:-2]+2*Q[1:-1]+Q[2:])/4
    lb=u_(np.cross(np.gradient(Q,axis=0),Q-mid)); return Q,lb
for at in(True,False): Q,lb=busur(at); K.append(pita(Q,lb,.0125,.0026))
Q,_=busur(True); 
cm=lambda L:[(np.asarray(v)*[-1,1,1],[q[::-1] for q in f]) for v,f in L]
v,f,_=gab(L+cm(L)); luar(obj('taji_emas',v,f,None,'emas',sudut=40)); v,f,_=gab(K+cm(K)); luar(obj('taji_kulit',v,f,None,'kulit',sudut=50))
# ---- PERISAI: melengkung, sudut atas bulat, tiga singa timbul
W,YT,YBt,RC=.268,.235,-.555,.60; cam=lambda x:np.sqrt(RC**2-np.clip(x,-RC,RC)**2)-RC
def tepi_w(y):
    k=np.clip((.09-y)/(.09-YBt),0,1); w=W*(1-k**2.25)**.92; a=np.clip((y-(YT-.085))/.085,0,1); return w-(1-np.sqrt(np.clip(1-a**2,0,1)))*.085
s=np.linspace(0,1,125); ya=YT-(YT-YBt)*(.5*(1-np.cos(np.pi*np.clip(s,0,1)))*.35+s*.65); ya[0]-=.0006; wv=np.maximum(tepi_w(ya),.0015); xs=np.linspace(-1,1,85); X_=wv[:,None]*xs[None]; Y_=np.broadcast_to(ya[:,None],X_.shape)
im=gb('perisai.jpg'); nm=gb('perisai_r.jpg'); wi,hi=nm.size; px=np.empty(wi*hi*4,np.float32); nm.pixels.foreach_get(px); px=px.reshape(hi,wi,4)[...,2]
for _ in range(3): px=(np.roll(px,1,0)+np.roll(px,-1,0)+np.roll(px,1,1)+np.roll(px,-1,1)+px)/5
uu=np.clip(X_/.54+.5,0,1); vv=np.clip(1-(YT-Y_)/.84,0,1); rel=px[np.clip((vv*(hi-1)).astype(int),0,hi-1),np.clip((uu*(wi-1)).astype(int),0,wi-1)]
Z=cam(X_)+.0030*ss(rel*1.3)+.0; S=np.stack([X_,Y_,Z],-1); v,f=kisi(S); o=obj('perisai_muka',v,f,np.stack([uu,vv],-1).reshape(-1,2),'perisai',sudut=0)
if o.data.polygons[4000].normal.y>0: luar(o,True)
i_=np.linspace(0,124,40).astype(int); j_=np.linspace(0,84,25).astype(int); S=np.stack([X_[np.ix_(i_,j_)],Y_[np.ix_(i_,j_)],cam(X_[np.ix_(i_,j_)])-.0105],-1); v,f=kisi(S); o=obj('perisai_belakang',v,f,None,'kulit',sudut=0)
if o.data.polygons[400].normal.y<0: luar(o,True)
kn=np.concatenate([S_:=np.stack([wv,ya],1),S_[::-1]*[-1,1]]); e=[kn[0]]
for q in kn[1:]:
    if np.linalg.norm(q-e[-1])>.006: e.append(q)
e=np.array(e); ln=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.r_[e,e[:1]],axis=0),axis=1))]; g=np.linspace(0,ln[-1],220,endpoint=False); e=np.stack([np.interp(g,ln,np.r_[e[:,k],e[0,k]]) for k in(0,1)],1)
for _ in range(2): e=(np.roll(e,1,0)+4*e+np.roll(e,-1,0))/6
c3=np.stack([e[:,0],e[:,1],cam(e[:,0])-.0050],1); tg=u_(np.roll(c3,-1,0)-np.roll(c3,1,0)); nz=u_(np.stack([e[:,0]/RC,0*e[:,0],np.ones(len(e))],1)); ot=u_(np.cross(tg,nz)); ot*=np.sign((ot*(c3-[0,-.1,0])).sum(1))[:,None]; pr=[(-.0085,.0052),(-.0085,.0082),(-.004,.0098),(.0012,.0090),(.0040,.0050),(.0040,-.0045),(.0012,-.0084),(-.0085,-.0078),(-.0085,-.0056)]; S=np.stack([c3+ot*a+nz*bb for a,bb in pr],1); L=[kisi(S,True,True)]
for k in range(0,220,10): L.append(bola(c3[k]-ot[k]*.0035+nz[k]*.0096,.0030,seg=8,rg=4))
v,f,_=gab(L); luar(obj('perisai_tepi',v,f,None,'emas',sudut=45))
for n in('perisai_muka','perisai_belakang','perisai_tepi'): tempat(bpy.data.objects[n],Rp,pp)
bpy.context.view_layer.update(); r_=[round(float(q),3) for q in(T1[0],T1[1],T1[2])]
KL=('manekin','tubuh','tangan','celana','ikat','tunik_rok','mantel','baju','tudung','sarung','kabuto','sabuk','taji','pedang')
potret('lihat_k1.jpg',[(20,5,-.72,2.1),(-60,5,-.72,2.1),(40,5,-.68,.62,.05),(80,5,-.68,.62,.1),(20,25,-.25,.6),(150,8,-1.56,.36,.2),(60,12,-1.56,.36,.2),(180,5,-.72,2.1)],N=480,k=4,hanya=KL)
bpy.ops.wm.save_mainfile(); result={'sambung':info,'T1':r_,'rk':round(float(rk.min()),3),**{o.name:len(o.data.polygons) for o in bpy.data.collections['Richard'].objects}}
