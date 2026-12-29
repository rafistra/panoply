import sys
src=open('helmet.py').read(); a=src.index('def lerp3'); b=src.index('hy=lambda')
head=src[:src.index("V=sys.argv[1]")]; exec(head)
from shapely.affinity import rotate
F=int(sys.argv[1]); A=False; TK=.0014
H,hE,dip=.282,.158,.026; aT,aE,aB=.088,.112,.108; bT,bE,bB=.104,.128,.126; K,EK=.030,.03
if F==6: H,hE,dip=.290,.160,.012; aT,aE,aB=.100,.107,.104; bT,bE,bB=.116,.124,.122; K,EK=.022,.05
if F==7: H,hE,dip=.292,.166,.024; aT,aE,aB=.084,.112,.094; bT,bE,bB=.100,.130,.112
chunk=src[a:b].replace("UB=.232 if A else .16","UB=.192").replace("m=M*.4; return","m=M*.1; return")
exec(chunk)
Y0=2*HP+30
R.update({'in':(12,Y0),'rim':(240,Y0),'rs':(12,Y0+110),'rb':(110,Y0+110),'gold':(12,Y0+215),'horn':(240,Y0+62),'snake':(820,Y0+62),'finB':(1360,Y0),'finW':(1700,Y0)})
SZ={'gold':(200,T-Y0-222),'horn':(560,T-Y0-70),'snake':(520,T-Y0-70),'finB':(325,T-Y0-8),'finW':(335,T-Y0-8)}
def ruv(k,s,t):
    x,y=R[k]; w,h=SZ[k]; return np.stack([x+5+np.clip(s,0,1)*(w-10),y+5+np.clip(t,0,1)*(h-10)],-1)
def smooth_n(p,f):
    fn=np.cross(p[f[:,1]]-p[f[:,0]],p[f[:,2]]-p[f[:,0]]); n=np.zeros_like(p); [np.add.at(n,f[:,i],fn) for i in range(3)]
    return n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-15)
def grid(a,b,off=0):
    i,j=np.mgrid[0:a-1,0:b-1]; q=(i*b+j).ravel()+off; return np.concatenate([np.stack([q,q+1,q+b],1),np.stack([q+1,q+b+1,q+b],1)])
def both(p,n,w,f):
    """tambahkan sisi kanan dan cerminannya"""
    p,n,f=np.asarray(p,float),np.asarray(n,float),np.asarray(f); add(p,n,w,f); m=np.array([-1,1,1.]); add(p*m,n*m,w,f[:,::-1])
mir=lambda L:L+[scale(g,-1,1,origin=(0,0)) for g in L]
U_=unary_union
# ================= lubang & celah =================
sw=.0062 if F in(6,7) else .0056
s0,s1={1:(.0115,.098),6:(.0125,.104),7:(.0145,.092)}.get(F,(.0140,.098))
slit=mir([box(s0,hE-sw,s1,hE+sw)]); cuts=[]; paint=None
def dots(L,r=.0031): return [Point(u,h).buffer(r,quad_segs=3) for u,h in L]
def slot(u,h0,h1,w=.0026): return box(u-w,h0,u+w,h1).buffer(.0012,quad_segs=2)
def pattee(L,b,s): 
    bar=Polygon([(-b,0),(-s,-L),(s,-L),(b,0),(s,L),(-s,L)]); return U_([bar,rotate(bar,90,origin=(0,0))])
if F==1:
    c=U_([box(-.0021,-.062,.0021,.036),box(-.031,-.0021,.031,.0021)]); cuts=[translate(c,.088,.092)]+dots([(.020,.070),(.034,.062),(.020,.050),(.047,.050),(.034,.040),(.020,.030)])
if F==2:
    c=U_([box(-.0021,-.0095,.0021,.0095),box(-.0095,-.0021,.0095,.0021),box(-.0046,.0068,.0046,.0095),box(-.0046,-.0095,.0046,-.0068),box(.0068,-.0046,.0095,.0046),box(-.0095,-.0046,-.0068,.0046)])
    cuts=[translate(c,u,h) for u,h in((.053,.108),(.095,.108),(.074,.076),(.053,.044),(.095,.044))]
if F==4: cuts=[slot(u,*r) for u in(.036,.062,.088) for r in((.076,.108),(.026,.058))]
if F==5: cuts=dots([(u,h) for u,L in((.026,(.114,.086,.058,.030)),(.044,(.100,.072,.044)),(.066,(.114,.086,.058)),(.088,(.100,.072,.044)),(.110,(.114,.086))) for h in L])
if F==6: cuts=[slot(u,.078,.118,.0024) for u in(.036,.062,.088)]+dots([(u,h) for u in(.036,.062,.088) for h in(.056,.030)],.0029)
cuts=mir(cuts); CUT=U_(cuts+slit)
uS=.178; ov=.012
for g,o in ((box(-uS,hE-.011,uS,H),1),(box(-uS,0,uS,hE+.011),2)): sheet(g.difference(CUT),o*TK,(o+1)*TK,'steel')
bu=box(uS-ov,hE-.0095,P-uS+ov,H); bl=U_([box(uS,0,P-uS,hE+.0105),box(uS-ov,0,P-uS+ov,hE-.012)])
_uv=uv_sheet
def uv_sheet(k,u,h): return _uv(k,u-P*(np.mean(u)>P/2),h)
for g,o in ((bu,0),(bl,1)):
    for half in (box(0,-1,P/2,1),box(P/2,-1,P,1)): sheet(g.intersection(half),o*TK,(o+1)*TK,'steel',bev=.0004)
uv_sheet=_uv
# ================= pelat tambahan =================
ov1=[]   # (poligon, dasar, puncak) dalam TK
trims=[]
bz=lambda L:Polygon(L).buffer(0)
sym=lambda q:Polygon(q+[(-x,y) for x,y in q[::-1] if x>1e-9])
rnd=lambda g,r:g.buffer(-r,join_style='mitre').buffer(r,quad_segs=5)
if F in(1,3):
    q=rnd(box(-.150,.0015,.150,hE-.0245),.012); ov1.append((q.difference(CUT),2.9,4.3)); 
    if F==3: paint=q; cross=mir([translate(pattee(.0205,.0028,.0098),.066,.078)])
if F==2: ov1.append((box(-.030,.002,.030,hE-.0225),2.9,4.0))
if F in(1,2,3,4,5):
    bh=.0205; e=.136
    if F==1: band=rnd(box(-.122,hE-bh,.122,hE+bh),.008)
    else: band=sym([(0,hE+bh),(.112,hE+bh),(e-.005,hE+.009),(e-.005,hE-.009),(.112,hE-bh),(0,hE-bh)]) if F!=5 else sym([(0,hE+bh),(.112,hE+bh),(e,hE),(.112,hE-bh),(0,hE-bh)])
    ov1.append((band.difference(CUT),1.02,3.9)); lip=band.difference(band.buffer(-.0042,join_style='mitre')); ov1.append((lip,3.8,5.1))
    for g in slit: ov1.append((g.buffer(.0040,join_style='mitre').difference(g),3.8,5.1))
st={1:[(0,H-.004),(.0052,H-.004),(.0052,hE+.014),(0,hE+.014)],
    2:[(0,hE+.092),(.0085,hE+.080),(.0085,hE+.066),(.0098,hE+.060),(.0098,hE-.030),(0,hE-.030)],
    3:[(0,hE+.066),(.0055,hE+.056),(.0145,hE+.050),(.0098,hE+.036),(.0098,hE-.024),(0,hE-.024)],
    4:[(0,hE+.062),(.0068,hE+.050),(.0112,hE+.040),(.0098,hE+.030),(.0098,hE-.084),(0,hE-.084)],
    5:[(0,hE+.060),(.0110,hE+.046),(.0098,hE+.034),(.0098,hE-.082),(.0120,hE-.092),(0,hE-.098)]}
if F in st: ov1.append((sym(st[F]),4.0 if F!=1 else 3.0,6.0))
if F==6:
    v=[(0,H-.003),(.0165,H-.003)]+bez((.0165,H-.003),(.0125,H-.03),(.0092,hE+.05),(.0088,hE+.02),6)+[(.0088,.080)]+bez((.0088,.080),(.0088,.070),(.0105,.064),(.0178,.0615),5)+bez((.0178,.0615),(.0150,.050),(.0075,.030),(0,.011),6)
    trims=[(U_([sym(v),box(-.118,hE-.0190,.118,hE+.0190)]).difference(U_(slit)),1.02,4.0)]
if F==7:
    v=[(0,H-.004),(.0100,H-.004),(.0100,H-.030)]+bez((.0100,H-.030),(.0110,H-.036),(.0140,H-.040),(.0170,H-.040),4)+bez((.0170,H-.040),(.0130,H-.052),(.0112,H-.064),(.0108,H-.080),5)+[(.0108,.098)]
    v+=bez((.0108,.098),(.0112,.086),(.0140,.076),(.0205,.071),5)+bez((.0205,.071),(.0165,.068),(.0125,.064),(.0118,.056),4)+bez((.0118,.056),(.0110,.042),(.0060,.026),(0,.014),5)
    arm=sym([(0,hE+.0185),(.115,hE+.0165),(.140,hE+.006),(.140,hE-.006),(.115,hE-.0165),(0,hE-.0185)])
    trims=[(U_([sym(v),arm]).difference(U_(slit)),1.02,4.0)]+[(box(s*.166-.009,hE+.012,s*.166+.009,H-.006),1.02,3.4) for s in(1,-1)]
for g,o0,o1 in ov1+trims: sheet(g,o0*TK,o1*TK,'brass',inner=False,bev=.0006,du=.010)
# ================= tutup dan bibir atas =================
def cap(off,dh,drop,sg,n=112):
    us=-P/2+np.arange(n)*P/n; c0=surf(us,np.full(n,H),np.full(n,off)); cen=np.array([0,H,c0[:,2].mean()]); prof=[]
    d=c0.copy(); d[:,1]=H-drop; d1=c0.copy(); d1[:,1]=H-.0004
    for r in [.985,.94,.86,.72,.52,.28]:
        p=cen+(c0-cen)*r; p[:,1]=H+.0012+dh*(1-r**2.4); prof.append(p)
    prof=([d,d1] if drop else [c0])+prof; top=cen.copy(); top[1]=H+.0012+dh; p=np.concatenate(prof+[top[None]]); k=len(prof); f=[]
    for l in range(k-1):
        for j in range(n): a,b=l*n+j,l*n+(j+1)%n; f+=[(a,b,a+n),(b,b+n,a+n)]
    f=np.array(f+[((k-1)*n+j,(k-1)*n+(j+1)%n,k*n) for j in range(n)]); nn=smooth_n(p,f)
    if sg<0: f=f[:,::-1]; nn=-nn
    x0,y0=R['cap'] if sg>0 else R['in']; m=M*.93 if sg>0 else M*.1
    add(p,nn,np.stack([x0+(p[:,0]+.117)*m,y0+(p[:,2]+.125)*m],1),f); return cen
capd={6:.016,7:.012}.get(F,.008); cen=cap(1.9*TK,capd,.004,1); cap(.2*TK,capd-.0015,0,-1)
def ring(h,o,rn,rv,key,seg=8,n=132,tw=0,amp=0):
    us=-P/2+np.arange(n+1)*P/n; tu,tv,N=frame(us,np.full(n+1,h)); N=N*[1,0,1]; N/=np.linalg.norm(N,axis=1,keepdims=True); tv=np.tile([0,1.,0],(n+1,1)); c=surf(us,np.full(n+1,h),np.full(n+1,o)); c[:,1]=h
    if h<.05: tu,tv,N=frame(us,np.full(n+1,h)); c=surf(us,np.full(n+1,h),np.full(n+1,o))
    g=np.arange(seg+1)*2*np.pi/seg; ii=np.arange(n+1); k=1+amp*(np.abs(np.sin((tw*ii/n*2*np.pi+g[:,None])/2))-.6) if tw else np.ones((seg+1,n+1))
    p=c[None]+k[...,None]*(N[None]*(rn*np.cos(g))[:,None,None]+tv[None]*(rv*np.sin(g))[:,None,None])
    f=grid(seg+1,n+1); q=p.reshape(-1,3); nn=smooth_n(q,f)
    nn=nn.reshape(seg+1,n+1,3); s=nn[0]+nn[-1]; nn[0]=nn[-1]=s; s=nn[:,0]+nn[:,-1]; nn[:,0]=nn[:,-1]=s; nn=nn.reshape(-1,3); nn/=np.linalg.norm(nn,axis=1,keepdims=True)
    if key=='rim': w=np.stack(np.broadcast_arrays(R['rim'][0]+4+ii[None]*(1064/n),R['rim'][1]+4+np.arange(seg+1)[:,None]*(40/seg)),-1).reshape(-1,2)
    else: w=ruv(key,np.broadcast_to(ii/n,(seg+1,n+1)),np.broadcast_to((g/2/np.pi)[:,None],(seg+1,n+1))).reshape(-1,2)
    add(q,nn,w,f)
ring(.0008,1.8*TK,.0021,.0021,'rim',6,120)
if F in(1,4): ring(H+.0030,1.2*TK,.0062,.0066,'finW',9,288,tw=48,amp=.42)
elif F in(2,3): ring(H-.0005,1.7*TK,.0042,.0036,'rim')
elif F==5: ring(H-.0002,1.5*TK,.0036,.0030,'rim')
elif F==6: ring(H-.0010,1.7*TK,.0050,.0056,'gold')
else: ring(H-.0010,1.9*TK,.0056,.0050,'rim')
# ================= paku =================
def rv2(u,h,o,m='rs',**k): rivet(u,h,o*TK,m,**k); rivet(-u,h,o*TK,m,**k)
def topstud(n,mat,r,ht,rad,up):
    for k in range(n):
        an=2*np.pi*(k+.5)/n; us=np.interp(an-np.pi,TH,U); q=surf(us,H,0.)
        p=cen+(q-cen)*rad; p[1]=H+up; dome(p,np.array([1.,0,0]),np.array([0,0,-1.]),np.array([0,1.,0]),mat,r,ht)
for h in (.020,.066,.112): rv2(uS-.006,h,3.0,r=.0029)
if F!=7:
    for h in (hE+.045,hE+.088): rv2(uS-.006,h,2.0,r=.0029)
rv2(uS+.013,hE+.0035,2.0,r=.0028); rv2(P/2-.06,hE+.0035,2.0,r=.0028); rivet(P/2,hE+.0035,2.0*TK,r=.0028)
if F in(2,3): topstud(20,'rs',.0052,.0062,1.0,.0022)
if F==6: topstud(16,'rb',.0030,.0024,1.0,.0044)
if F==1: 
    for u,h in((.139,.125),(.139,.018)): rv2(u,h,4.3,r=.0026)
if F==2:
    for h in(.122,.092,.062,.032): rv2(.0245,h,4.0,r=.0024)
    for h in(.066,.040,-.024): rivet(0,hE+h,6.0*TK,r=.0026)
if F==3:
    rivet(0,hE+.050,6.0*TK,r=.0026); rv2(.138,.122,4.3,r=.0026); rv2(.138,.018,4.3,r=.0026)
if F==4:
    for h in(.044,-.030,-.074): rivet(0,hE+h,6.0*TK,r=.0026)
if F==5:
    for h in(.044,-.030,-.080): rivet(0,hE+h,6.0*TK,r=.0026)
if F in(2,3,4,5): rv2(.119,hE,3.9,r=.0024)
if F==6:
    for h in(H-.022,hE+.050,.110,.058): rivet(0,h,4.0*TK,'rb',r=.0026)
    for u in(.045,.080): 
        for d in(.0128,-.0128): rv2(u,hE+d,4.0,'rb',r=.0021)
if F==7:
    for h in(H-.018,hE+.055,.120,.062): rivet(0,h,4.0*TK,r=.0028)
    for h in np.linspace(hE+.026,H-.022,5): rv2(.166,h,3.4,r=.0030)
    rv2(.108,hE,4.0,r=.0026)
body_v,body_i=nv,len(idx)
# ================= hiasan (tanduk, sirip, ular) =================
def cr(P_,n):
    P_=np.asarray(P_,float); Q=np.concatenate([[2*P_[0]-P_[1]],P_,[2*P_[-1]-P_[-2]]]); o=[]
    for i in range(1,len(Q)-2):
        t=np.linspace(0,1,40,endpoint=False)[:,None]; a,b,c,d=Q[i-1:i+3]; o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    o=np.concatenate(o+[P_[-1:]]); s=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(o,axis=0),axis=1))]); q=np.linspace(0,s[-1],n)
    return np.stack([np.interp(q,s,o[:,k]) for k in range(o.shape[1])],1),s[-1]
zc=cen[2]-.004
def horn(pts,rad,key,n=40,seg=14,tipcap=True):
    c2,L=cr(pts,n); c=np.stack([c2[:,0],H+c2[:,1],np.full(n,zc)],1); t=np.gradient(c,axis=0); t/=np.linalg.norm(t,axis=1,keepdims=True)
    bz_=np.array([0,0,1.]); o=np.cross(t,bz_); s=np.linspace(0,1,n); r=np.interp(s,*zip(*rad)); g=np.arange(seg+1)*2*np.pi/seg
    d=o[None]*np.cos(g)[:,None,None]+bz_*np.sin(g)[:,None,None]; dr=np.gradient(r)/np.maximum(np.linalg.norm(np.gradient(c,axis=0),axis=1),1e-9)
    p=c[None]+d*r[None,:,None]; nn=d-t[None]*dr[None,:,None]; nn/=np.linalg.norm(nn,axis=-1,keepdims=True)
    w=ruv(key,np.broadcast_to(s,(seg+1,n)),np.broadcast_to((g/2/np.pi)[:,None],(seg+1,n)))
    f=grid(seg+1,n); q=p.reshape(-1,3); tst=np.cross(q[f[0,1]]-q[f[0,0]],q[f[0,2]]-q[f[0,0]])@nn.reshape(-1,3)[f[0,0]]
    if tst<0: f=f[:,::-1]
    both(q,nn.reshape(-1,3),w.reshape(-1,2),f)
    if tipcap: ball(c[-1],r[-1]*1.02,key,6,4)
    return c,t,o,r
def ball(c,r,key,seg=16,ns=10,sc=(1,1,1)):
    g=np.arange(seg+1)*2*np.pi/seg; h=np.linspace(-np.pi/2,np.pi/2,ns+1); d=np.stack([np.cos(h)[:,None]*np.cos(g),np.broadcast_to(np.sin(h)[:,None],(ns+1,seg+1)),-np.cos(h)[:,None]*np.sin(g)],-1)
    f=grid(ns+1,seg+1); both(c+(d*r*np.array(sc)).reshape(-1,3),(lambda n:n/np.linalg.norm(n,axis=1,keepdims=True))((d/np.array(sc)).reshape(-1,3)),ruv(key,np.broadcast_to(.2+.6*g/2/np.pi,(ns+1,seg+1)),np.broadcast_to((.2+.6*(h/np.pi+.5))[:,None],(ns+1,seg+1))).reshape(-1,2),f)
def collar(c,t,o,r,key='gold',rt=.0048,wd=1.5,n=28,seg=8):
    g=np.arange(n+1)*2*np.pi/n; e=np.arange(seg+1)*2*np.pi/seg; b=np.array([0,0,1.]); d=o*np.cos(g)[:,None]+b*np.sin(g)[:,None]
    p=c+d[None]*(r+rt*np.cos(e))[:,None,None]+t*(wd*rt*np.sin(e))[:,None,None]; nn=d[None]*np.cos(e)[:,None,None]+t*np.sin(e)[:,None,None]/wd; nn/=np.linalg.norm(nn,axis=-1,keepdims=True)
    f=grid(seg+1,n+1); q=p.reshape(-1,3); m=nn.reshape(-1,3); fn=np.cross(q[f[:,1]]-q[f[:,0]],q[f[:,2]]-q[f[:,0]]); 
    if (fn*m[f[:,0]]).sum()<0: f=f[:,::-1]
    both(q,m,ruv(key,np.broadcast_to(g/2/np.pi,(seg+1,n+1)),np.broadcast_to((e/2/np.pi)[:,None],(seg+1,n+1))).reshape(-1,2),f)
def fin(c,r,sa,sb,ang,wid,ns,keys,sc=2,dep=.13,pl=.0075,nt=8,nr=4):
    """sirip berlipit: ujung bergerigi, warna berselang, dua sisi"""
    N=len(c); S_=np.linspace(0,1,N); at=lambda s:np.stack([np.interp(s,S_,c[:,k]) for k in range(3)],-1)
    for j in range(ns):
        t=np.linspace(0,1,nt+1); s=sa+(sb-sa)*(j+t)/ns; q=(s-sa)/(sb-sa); a=np.radians(np.interp(q,*zip(*ang))); W=np.interp(q,*zip(*wid))*(1-dep*np.abs(np.sin(np.pi*sc*t))**.8)
        d=np.stack([np.cos(a),np.sin(a),0*a],-1); p0=at(s)+d*(np.interp(s,S_,r)*.55)[:,None]; tri=1-2*np.abs(((j+t)%2)-1)
        rr=np.linspace(0,1,nr+1); mid=p0[None]+d[None]*(rr[:,None]*W)[...,None]; mid[...,2]+=pl*rr[:,None]**.8*tri
        f=grid(nr+1,nt+1); q0=mid.reshape(-1,3); n0=smooth_n(q0,f); 
        if n0[:,2].mean()<0: f=f[:,::-1]; n0=-n0
        w=ruv(keys[j%len(keys)],np.broadcast_to(t,(nr+1,nt+1)),np.broadcast_to(rr[:,None],(nr+1,nt+1))).reshape(-1,2); th=.0008
        both(q0+n0*th,n0,w,f); both(q0-n0*th,-n0,w,f[:,::-1])
        e=np.arange(nr*(nt+1),(nr+1)*(nt+1)); k=len(e); ps=np.concatenate([q0[e]+n0[e]*th,q0[e]-n0[e]*th]); dn=np.concatenate([d,d]); f2=grid(2,k)
        fn=np.cross(ps[f2[:,1]]-ps[f2[:,0]],ps[f2[:,2]]-ps[f2[:,0]]); 
        if (fn*dn[f2[:,0]]).sum()<0: f2=f2[:,::-1]
        both(ps,dn,np.concatenate([w[e],w[e]]),f2)
def snake_head(c,t,o,r):
    """kepala ular: rahang atas dan bawah terbuka, mata, bagian dalam mulut"""
    up=-o if (-o)[1]>0 else o; b=np.array([0,0,1.])
    def jaw(L,top,wid,sgn,ang,key,bend=0):
        ca,sa=np.cos(ang),np.sin(ang); f_=t*ca+up*sa*1; u_=up*ca-t*sa
        s=np.linspace(0,1,13); hh=np.interp(s,*zip(*top)); ww=np.interp(s,*zip(*wid)); g=np.linspace(0,np.pi,11)
        x=c+f_*(s*L)[:,None]+u_*(bend*s**2)[:,None]
        p=x[:,None]+b*(ww[:,None]*np.cos(g))[...,None]+u_*(sgn*hh[:,None]*np.sin(g)**.8)[...,None]
        f=grid(13,11); q=p.reshape(-1,3); n=smooth_n(q,f); cc=np.repeat(x,11,0)
        if ((q-cc)*n).sum()<0: f=f[:,::-1]; n=-n
        both(q,n,ruv(key,np.broadcast_to((.05+.25*s)[:,None],(13,11)),np.broadcast_to(g/np.pi*.5,(13,11))).reshape(-1,2),f)
        # langit-langit / dasar mulut
        m=np.stack([x+b*ww[:,None],x-u_*(sgn*-1*hh*.12)[:,None],x-b*ww[:,None]],1).reshape(-1,3); f=grid(13,3); n=smooth_n(m,f)
        if (n@(-sgn*u_)).sum()<0: f=f[:,::-1]; n=-n
        both(m,n,np.tile(np.array(R['in'])+[68,102],(len(m),1)).astype(float),f)
        return x,f_,u_,hh,ww,s
    x,f_,u_,hh,ww,s=jaw(.062,[(0,r*1.0),(.18,r*1.12),(.42,r*1.02),(.7,r*.62),(.9,r*.42),(1,.002)],[(0,r),(.2,r*1.16),(.45,r*1.05),(.75,r*.72),(.92,r*.5),(1,.003)],1,.10,'snake')
    jaw(.052,[(0,r*1.0),(.2,r*.80),(.5,r*.42),(.85,r*.28),(1,.002)],[(0,r),(.2,r*1.06),(.5,r*.85),(.8,r*.6),(.93,r*.42),(1,.003)],-1,-.44,'snake')
    for sg in(1,-1):
        q=x[5]+b*sg*ww[5]*.80+u_*hh[5]*.66; ball(q,.0043,'eye',10,6); ball(x[10]+b*sg*ww[10]*.45+u_*hh[10]*.86,.0014,'eye',6,4)
        for k,L in((10,.0075),(8,.0045)):   # taring
            base=x[k]+b*sg*ww[k]*.78; g=np.arange(7)*np.pi/3; ringp=base+(b*np.cos(g)[:,None]+f_*np.sin(g)[:,None])*.0014; p=np.concatenate([ringp,[base-u_*L]]); f=np.array([(i,i+1,7) for i in range(6)]); n=smooth_n(p,f)
            if ((p-base)*n)[:7].sum()<0: f=f[:,::-1]; n=-n
            both(p,n,ruv('finW',np.full(8,.5),np.full(8,.5)),f)
R['eye']=(12,Y0+100); SZ['eye']=(30,12)
if F==1:
    c,t,o,r=horn([(.078,-.052),(.120,-.066),(.166,-.040),(.194,.020),(.197,.080),(.172,.136),(.130,.168),(.098,.178)],[(0,.0265),(.3,.0275),(.7,.0245),(1,.0200)],'snake',46,18,False); collar(c[4],t[4],o[4],r[4]+.001,rt=.0055); snake_head(c[-1],t[-1],o[-1],r[-1])
if F in(2,3):
    c,t,o,r=horn([(.076,-.050),(.108,-.034),(.143,.008),(.162,.060),(.165,.112),(.150,.164),(.119,.207),(.088 if F==2 else .072,.233 if F==2 else .238)],[(0,.0255),(.25,.0235),(.6,.0165),(.85,.0092),(1,.0050 if F==2 else .0016)],'horn'); collar(c[3],t[3],o[3],r[3]+.0012,rt=.0056,wd=1.7)
    if F==2: ball(c[-1]+t[-1]*.011,.0145,'gold',20,14)
    fin(c,r,.20,.90,[(0,-52),(.5,5),(1,72)],[(0,.054),(.3,.064),(.75,.060),(1,.046)],11,['finB','finW'])
if F==4:
    c,t,o,r=horn([(.034,-.004),(.050,.022),(.078,.078),(.086,.128),(.066,.186),(.035,.242),(.022,.300),(.033,.380)],[(0,.0225),(.35,.0190),(.7,.0125),(.9,.0065),(1,.0014)],'horn',46)
    fin(c,r,.10,.86,[(0,-8),(.45,12),(1,48)],[(0,.100),(.2,.104),(.45,.078),(.7,.050),(1,.006)],10,['finW'],sc=1,dep=.10,pl=.0045,nt=6)
    g=np.arange(41)*2*np.pi/40; prof=[(1.0,.004),(1.10,.006),(1.10,.011),(1.0,.013),(1.0,.021),(1.10,.023),(1.10,.028),(.96,.030),(0,.031)]
    p=np.array([[(.052*a*np.cos(q),H+h,cen[2]-.004-.032*a*np.sin(q)) for q in g] for a,h in prof]).reshape(-1,3); f=grid(9,41); n=smooth_n(p,f)
    if (n*(p-[0,H,cen[2]])).sum()<0: f=f[:,::-1]; n=-n
    add(p,n,ruv('gold',np.tile(g/2/np.pi,9),np.repeat(np.linspace(0,1,9),41)),f)
if F==5: horn([(.076,-.054),(.106,-.044),(.125,.004),(.122,.056),(.092,.112),(.064,.160),(.055,.202),(.068,.250)],[(0,.0265),(.35,.0225),(.7,.0140),(.9,.0070),(1,.0014)],'horn',44)
crest=nv>body_v
# ================= tekstur =================
rng=np.random.default_rng(11+F)
def wrap(n):
    t=np.linspace(0,1,80,dtype=np.float32); xa=12; xb=12+int(round(P*M)); n=n.copy(); n[:HP+6,xa:xa+80]=n[:HP+6,xb:xb+80]*(1-t)+n[:HP+6,xa:xa+80]*t; return n[:,:T]
def nz(sx,sy):
    n=rng.standard_normal((T,T+100)).astype(np.float32); n=cv2.GaussianBlur(n,(0,0),sigmaX=sx,sigmaY=sy); return wrap(n/n.std())
def ras(poly,k):
    m=np.zeros((T,T),np.uint8)
    for g in getattr(poly,'geoms',[poly]):
        for r,c in [(g.exterior,255)]+[(i,0) for i in g.interiors]:
            q=np.asarray(r.coords); x,y=uv_sheet(k,q[:,0],q[:,1]); cv2.fillPoly(m,[np.round(np.stack([x,y],1)*16).astype(np.int32)],c,cv2.LINE_AA,4)
    return m
near=lambda m,s:np.clip(cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),s),0,1)
brush=.65*nz(26,.6)+.35*nz(9,.5); cloud=nz(70,60); bandn=nz(38,320); fine=nz(1.2,1.2)
scr=np.zeros((T,T),np.float32)
for _ in range(700):
    x,y=rng.integers(0,T,2); a=rng.normal(0,.5) if rng.random()<.6 else rng.uniform(0,np.pi); l=rng.exponential(48)+8
    cv2.line(scr,(int(x),int(y)),(int(x+l*np.cos(a)),int(y+l*np.sin(a))),float(rng.uniform(.25,1)),1,cv2.LINE_AA)
steel=np.array([.235,.240,.252],np.float32); light=np.array([.50,.505,.515],np.float32); gold=np.array([.87,.60,.22],np.float32)
base=np.zeros((T,T,3),np.float32)+steel; rough=np.full((T,T),.36,np.float32); met=np.ones((T,T),np.float32); aom=np.ones((T,T),np.float32)
X0,Yb=R['brass']; tr=np.s_[Yb-8:Yb+HP,0:int(12+2*UB*M+8)]
base[tr]=gold if F==6 else light; rough[tr]=.24 if F==6 else .29
def rc(k,pad=0): x,y=R[k]; w,h=SZ[k]; return np.s_[max(y-pad,0):min(y+h+pad,T),max(x-pad,0):min(x+w+pad,T)]
x,y=R['rb']; base[y-4:y+84,x-4:x+84]=gold; rough[y-4:y+84,x-4:x+84]=.22
occ=np.zeros((T,T),np.float32)
allov=U_([g for g,*_ in ov1+trims]) if ov1+trims else Polygon(); sl=U_(slit)
mS=ras(allov.union(sl),'steel'); occ=np.maximum(occ,np.clip(near(mS,6)*1.5,0,1)*.98*(1-mS/255.)+mS/255.*.9)
order=ov1+trims
for i in range(1,len(order)):   # bayangan pelat atas pada pelat di bawahnya
    if order[i][1]>=3: m=ras(order[i][0],'brass'); occ=np.maximum(occ,np.clip(near(m,3.5)*1.4,0,1)*(1-m/255.)*.9)
if cuts: 
    for k in('steel','brass'): occ=np.maximum(occ,near(ras(U_(cuts).intersection(box(-UB,0,UB,H)),k),3)*.6)
ln=np.zeros((T,T),np.uint8)
def seg_(u0,h0,u1,h1):
    a=uv_sheet('steel',u0,h0);b_=uv_sheet('steel',u1,h1);cv2.line(ln,tuple(int(round(v)) for v in a),tuple(int(round(v)) for v in b_),255,3,cv2.LINE_AA)
for s in (1,-1): seg_(s*(uS+.0009),0,s*(uS+.0009),H); seg_(s*uS,hE+.0117,s*P/2,hE+.0117)
seg_(-uS,hE+.0122,uS,hE+.0122); occ=np.maximum(occ,np.clip(near(ln,3.2)*3.2,0,.9))
for u,h,o_,r in RV:
    for k in ('steel','brass'):
        if k=='brass' and abs(u)>UB-.004: continue
        for uu in ({u,u-P} if u>P/2-.02 else {u}):
            x,y=uv_sheet(k,uu,h); q=int(r*M*2.6); x,y=int(round(x)),int(round(y)); xa,xb,ya,yb=max(x-q,0),min(x+q,T),max(y-q,0),min(y+q,T)
            if xb<=xa or yb<=ya: continue
            yy,xx=np.mgrid[ya:yb,xa:xb]; d=np.hypot(xx-x,yy-y)/(r*M); occ[ya:yb,xa:xb]=np.maximum(occ[ya:yb,xa:xb],np.clip(1.75-d,0,1)*.85)
y0=R['steel'][1]; yy=np.arange(T,dtype=np.float32)[:,None]
for yc in (y0+2,y0+H*M-3): occ[:HP+4]=np.maximum(occ[:HP+4],(.75*np.exp(-np.abs(yy-yc)/8)*np.ones((1,T),np.float32))[:HP+4])
if F in(1,2,3,5):  # bayangan di pangkal tanduk
    for s in(1,-1):
        us=float(np.interp(s*np.pi/2,TH,U)); x,y=uv_sheet('steel',us,H-.046); q=np.zeros((T,T),np.uint8); cv2.circle(q,(int(x),int(y)),int(.030*M),255,-1); occ=np.maximum(occ,near(q,10)*.9)
occ=np.clip(occ,0,1); grime=np.clip(occ*(.55+.15*cloud+.1*fine),0,1)
if paint is not None:   # f.3: pelat muka putih, salib pattee hitam
    pm=ras(paint,'brass')/255.; chip=np.clip((nz(3.0,2.2)+.75*nz(12,9)-2.9)*4,0,1)*(1-0); q=paint.boundary.buffer(.0012); edge=near(ras(q.intersection(box(-UB,0,UB,H)),'brass'),2.2)*(nz(5,5)>-.2)
    wear=np.clip(chip+edge*.9,0,1); cm=ras(U_(cross),'brass')/255.; w=pm*(1-wear)
    col=np.array([.70,.68,.63])*(1+.04*cloud)[...,None]*(1-cm[...,None])+np.array([.018,.017,.018])*cm[...,None]
    base=base*(1-w[...,None])+col*w[...,None]; met*=1-w; rough=rough*(1-w)+.58*w
base*=np.clip(1+.012*brush+.015*bandn+.018*cloud,.7,1.2)[...,None]*1.0
def fill(k,col,ro,me,n):
    s=rc(k,3); base[s]=np.array(col,np.float32)*n[s][...,None]; rough[s]=ro; met[s]=me; grime[s]=0; occ[s]=0
hgt=.030*brush-.22*scr
fill('horn',(.030,.029,.031),.44,0,np.clip(1+.25*cloud+.35*nz(3,30),.4,2.2)); fill('gold',gold,.24,1,1+.03*cloud)
fill('snake',(.84,.56,.19),.31,1,1+.04*cloud); fill('eye',(.01,.008,.008),.15,0,np.ones((T,T)))
fill('finB',(.026,.025,.028),.62,0,1+.12*fine); fill('finW',(.74,.72,.67),.66,0,1+.02*fine+.03*cloud)
for k in('finB','finW'):
    (x,y),(w,h)=R[k],SZ[k]; v=np.linspace(0,1,h)[:,None]; aom[y:y+h,x:x+w]=.45+.55*np.clip(v*3,0,1); base[y:y+h,x:x+w]*=(.62+.38*np.clip(v*3.5,0,1))[...,None]
    for i in range(1,8): xx=x+int(w*i/8); hgt[y:y+h,xx-2:xx+3]+=np.array([.25,.7,1,.7,.25])*(1.0 if i%4 else 2.0); base[y:y+h,xx-1:xx+2]*=.86
(x,y),(w,h)=R['horn'],SZ['horn']; g=np.sin(np.linspace(0,1,w)**1.1*np.pi*2*34)*np.linspace(1,0,w)**.7; hgt[y:y+h,x:x+w]+=1.1*g[None]; rough[y:y+h,x:x+w]+=.05*g[None]
(x,y),(w,h)=R['snake'],SZ['snake']; X_,Y_=np.meshgrid(np.arange(w),np.arange(h)); cw,chh=13.,h/20.; row=np.floor(Y_/chh); fx=((X_/cw+.5*(row%2))%1)-.5; fy=(Y_/chh)%1-.5; sc_=np.clip(1-(fx*fx+fy*fy)*3.6,0,1); hgt[y:y+h,x:x+w]+=2.4*sc_; gr=np.clip(.32-sc_,0,1)*2.2; base[y:y+h,x:x+w]*=(1-.6*gr)[...,None]; rough[y:y+h,x:x+w]+=.25*gr
base=base*(1-.62*grime[...,None])+np.array([.10,.075,.05])*.35*grime[...,None]
rough=rough+.010*brush+.022*cloud+.05*scr+.33*grime; aom=aom*(1-.72*occ)
ix,iy=R['in']; inn=np.s_[iy-6:iy+94,0:226]; base[inn]=(.020,.017,.015); rough[inn]=.85; met[inn]=0; aom[inn]=np.linspace(.28,.62,100)[:,None]
ms=np.s_[iy+97:iy+108,ix+50:ix+90]; base[ms]=(.16,.018,.016); rough[ms]=.45; met[ms]=0; aom[ms]=.8
gx=cv2.Sobel(hgt.astype(np.float32),cv2.CV_32F,1,0,ksize=3)/8; gy=cv2.Sobel(hgt.astype(np.float32),cv2.CV_32F,0,1,ksize=3)/8
N=np.stack([-gx*.16*1.6,gy*.16*1.6,np.ones_like(gx)],-1); N/=np.linalg.norm(N,axis=-1,keepdims=True)
srgb=lambda c:np.where(c<=.0031308,c*12.92,1.055*np.clip(c,1e-6,1)**(1/2.4)-.055); u8=lambda a:np.clip(a*255+.5,0,255).astype(np.uint8)
ims=[u8(srgb(np.clip(base,0,1))),u8(np.stack([aom,np.clip(rough,.08,1),met],-1)),u8(N*.5+.5)]
J=[cv2.imencode('.jpg',i[...,::-1],[cv2.IMWRITE_JPEG_QUALITY,q,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444])[1].tobytes() for i,q in zip(ims,(91,89,92))]
if len(sys.argv)>2: cv2.imwrite(f'atlas{F}.jpg',cv2.resize(ims[0][...,::-1],(1024,1024),interpolation=cv2.INTER_AREA))
# ================= GLB =================
NM={1:'ular_emas',2:'tanduk_bola_emas',3:'tanduk_bersirip',4:'tanduk_kipas_putih',5:'tanduk_lengkung',6:'salib_emas',7:'salib_baja'}
name=f'helm_f{F}_{NM[F]}'
parts=[('badan',pos[:body_i],nor[:body_i],uvs[:body_i],idx[:body_i],0)]+([('hiasan',pos[body_i:],nor[body_i:],uvs[body_i:],idx[body_i:],body_v)] if crest else [])
mn=np.concatenate(parts[0][1])[:,1].min(); ch=[];acc=[];mesh=[];nodes=[];tot=0;lo,hi=[],[]
for nme,ps,ns_,ws,ix_,off in parts:
    p=np.concatenate(ps).astype(np.float64);n=np.concatenate(ns_);w=np.concatenate(ws);f=np.concatenate(ix_)-off; p[:,1]-=mn
    n=n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9); n[np.linalg.norm(n,axis=1)<.5]=[0,1,0]
    fn=np.cross(p[f[:,1]]-p[f[:,0]],p[f[:,2]]-p[f[:,0]]); ok=np.linalg.norm(fn,axis=1)>1e-12; f=f[ok];fn=fn[ok]; bad=((fn*n[f].mean(1)).sum(1)<0).sum()
    i0=len(ch); ch+=[p.astype('<f4').tobytes(),n.astype('<f4').tobytes(),w.astype('<f4').tobytes(),f.astype('<u2').tobytes()]; assert len(p)<65535
    p4=p.astype(np.float32); acc+=[{'bufferView':i0,'componentType':5126,'count':len(p),'type':'VEC3','min':[float(v) for v in p4.min(0)],'max':[float(v) for v in p4.max(0)]},{'bufferView':i0+1,'componentType':5126,'count':len(p),'type':'VEC3'},{'bufferView':i0+2,'componentType':5126,'count':len(p),'type':'VEC2'},{'bufferView':i0+3,'componentType':5123,'count':f.size,'type':'SCALAR'}]
    nodes.append({'mesh':len(mesh),'name':nme}); mesh.append({'name':nme,'primitives':[{'attributes':{'POSITION':i0,'NORMAL':i0+1,'TEXCOORD_0':i0+2},'indices':i0+3,'material':0}]}); tot+=len(f); lo.append(p.min(0));hi.append(p.max(0)); print(nme,len(f),'terbalik',bad,'uv',w.min().round(4),w.max().round(4),end=' | ')
ng=len(ch); ch+=J; bv=[];bb=b''
for i,c in enumerate(ch):
    e={'buffer':0,'byteOffset':len(bb),'byteLength':len(c)}
    if i<ng: e['target']=34963 if i%4==3 else 34962
    bv.append(e); bb+=c+b'\0'*(-len(c)%4)
g={'asset':{'version':'2.0','generator':'teu.py'},'scene':0,'scenes':[{'nodes':[len(nodes)]}],'nodes':nodes+[{'name':name,'children':list(range(len(nodes)))}],'meshes':mesh,
 'materials':[{'name':'helm','pbrMetallicRoughness':{'baseColorTexture':{'index':0},'metallicRoughnessTexture':{'index':1}},'occlusionTexture':{'index':1},'normalTexture':{'index':2}}],
 'textures':[{'source':i,'sampler':0} for i in range(3)],'samplers':[{'magFilter':9729,'minFilter':9987,'wrapS':33071,'wrapT':33071}],
 'images':[{'bufferView':ng+i,'mimeType':'image/jpeg','name':q} for i,q in enumerate(('warna','ao_kasar_logam','normal'))],'accessors':acc,'bufferViews':bv,'buffers':[{'byteLength':len(bb)}]}
js=json.dumps(g,separators=(',',':')).encode(); js+=b' '*(-len(js)%4)
open(f'out2/{name}.glb','wb').write(struct.pack('<III',0x46546C67,2,28+len(js)+len(bb))+struct.pack('<II',len(js),0x4E4F534A)+js+struct.pack('<II',len(bb),0x004E4942)+bb)
print(name,'total',tot,'KB',(len(js)+len(bb))//1024,'dim',(np.max(hi,0)-np.min(lo,0)).round(3))
