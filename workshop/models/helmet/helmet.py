import numpy as np, cv2, json, struct, sys, io
from shapely.geometry import Polygon, Point, MultiPolygon, box
from shapely.ops import unary_union
from shapely.affinity import scale, translate
from shapely.prepared import prep
from shapely.geometry.polygon import orient
import shapely
import bpy
from mathutils.geometry import delaunay_2d_cdt
V=sys.argv[1]; A=V=='A'
S=.0003; TK=.0014
if A: H,hE,dip=.300,.158,.0106; aT,aE,aB=.088,.105,.107; bT,bE,bB=.108,.128,.131; K,EK=.010,.10
else: H,hE,dip=.285,.155,.026; aT,aE,aB=.083,.102,.099; bT,bE,bB=.102,.124,.122; K,EK=.030,.03
def lerp3(h,t,e,b):
    h=np.asarray(h,float)
    up=e+(t-e)*(h-hE)/(H-hE); lo=e+(b-e)*(hE-h)/hE
    return np.where(h>hE,up,lo)
def sect(th,h):
    s,c=np.sin(th),np.cos(th); a=lerp3(h,aT,aE,aB); b=lerp3(h,bT,bE,bB)
    f=np.clip((c+.15)/1.15,0,1); f=f*f*(3-2*f)
    n=.92 if not A else .97   # sisi sedikit lebih datar daripada elips
    x=a*np.sign(s)*np.abs(s)**n
    z=b*c+K*f*(1-np.sqrt(s*s+EK*EK))*(b/bE)
    return x,z
TH=np.linspace(-np.pi,np.pi,40001); X,Z=sect(TH,hE)
U=np.concatenate([[0],np.cumsum(np.hypot(np.diff(X),np.diff(Z)))]); P=U[-1]; U-=P/2
def ux(x):
    m=np.abs(TH)<1.5; return float(np.interp(x,X[m],U[m]))
def surf0(u,h):
    u=np.asarray(u,float);h=np.asarray(h,float); th=np.interp((u+P/2)%P-P/2,U,TH); x,z=sect(th,h)
    fr=((1+np.cos(th))/2)**1.6
    y=h-dip*fr*np.clip(1-h/hE,0,None)
    return np.stack([x,y,z],-1)
def frame(u,h):
    e=2e-4; tu=surf0(u+e,h)-surf0(u-e,h); e=.004
    tv=surf0(u,h+e)-surf0(u,h-e)
    nz=lambda v:v/np.linalg.norm(v,axis=-1,keepdims=True)
    tu,tv=nz(tu),nz(tv); return tu,tv,nz(np.cross(tu,tv))
def surf(u,h,o): return surf0(u,h)+frame(u,h)[2]*np.asarray(o)[...,None]
# ---------- atlas ----------
T=2048; M=(T-24)/P; HP=int(H*M)+10
R={'steel':(12,8),'brass':(12,HP+12),'cap':(1400,HP+12),'in':(12,2*HP+24),'rim':(860,2*HP+40),'rs':(860,2*HP+110),'rb':(980,2*HP+110)}
UB=.232 if A else .16
def uv_sheet(k,u,h):
    x0,y0=R[k]
    if k=='steel': return x0+(u+P/2)*M, y0+(H-h)*M
    if k=='brass': return x0+(u+UB)*M, y0+(H-h)*M
    m=M*.4; return x0+(u+P/2)*m, y0+(H-h)*m
pos,nor,uvs,idx=[],[],[],[]; nv=0
def add(p,n,uv,f):
    global nv
    pos.append(np.asarray(p,np.float32));nor.append(np.asarray(n,np.float32));uvs.append(np.asarray(uv,np.float32)/T);idx.append(np.asarray(f,np.int64).reshape(-1,3)+nv);nv+=len(p)
def dens(ring,d):
    c=np.asarray(ring.coords)[:-1]; o=[]
    for i in range(len(c)):
        a,b=c[i],c[(i+1)%len(c)]; n=max(1,int(np.ceil(np.linalg.norm(b-a)/d)))
        o+= [a+(b-a)*k/n for k in range(n)]
    return np.array(o)
def inward(c):
    d=np.roll(c,-1,0)-c; d/=np.linalg.norm(d,axis=1,keepdims=True)
    n1=np.stack([-d[:,1],d[:,0]],1); n0=np.roll(n1,1,0); m=n0+n1; q=np.maximum(1+(n0*n1).sum(1),.35)
    return m/q[:,None], m/np.maximum(np.linalg.norm(m,axis=1,keepdims=True),1e-9)
def sheet(poly,o0,o1,k,inner=True,bev=.0005,du=.009,dh=.035,dd=.006):
    """lempeng datar (u,h) -> pelat melengkung dengan tepi miring dan lubang"""
    if isinstance(poly,MultiPolygon):
        for g in poly.geoms: sheet(g,o0,o1,k,inner,bev,du,dh,dd)
        return
    poly=orient(poly); rings=[dens(r,dd) for r in [poly.exterior,*poly.interiors]]
    sm=[np.abs(r[:,0]-P/2)<1e-7 for r in rings]
    ins=[r+np.where(q[:,None],0,inward(r)[0]*bev) for r,q in zip(rings,sm)]
    def face(rs,o,sg,key):
        pts=np.concatenate(rs); ed=[];b=0
        for r in rs: ed+=[(b+i,b+(i+1)%len(r)) for i in range(len(r))]; b+=len(r)
        pg=Polygon(rs[0],rs[1:]).buffer(0); core=prep(pg.buffer(-.0018))
        x0,y0,x1,y1=pg.bounds
        us=np.arange(np.ceil(x0/du),np.floor(x1/du)+1)*du
        us=np.concatenate([us,[-.0045,.0045,-.002,.002]])
        hs=np.unique(np.concatenate([np.arange(np.ceil(y0/dh),np.floor(y1/dh)+1)*dh,[hE]]))
        G=[(u,h) for u in np.unique(us) for h in hs if core.contains(Point(u,h))]
        ks=np.arange(np.ceil(y0/.007),np.floor(y1/.007)+1)*.007; have=set((round(a,6),round(b,6)) for a,b in G)
        G+=[(u,h) for u in (0.,-.0045,.0045,-.002,.002) for h in ks if core.contains(Point(u,h)) and (round(u,6),round(h,6)) not in have]
        al=np.concatenate([pts,np.array(G).reshape(-1,2)])
        vo,_,fo,*_=delaunay_2d_cdt([tuple(p*100) for p in al],ed,[],0,1e-6)
        vo=np.array([tuple(v) for v in vo])/100; fo=np.array([f for f in fo])
        c=vo[fo].mean(1); keep=shapely.contains_xy(pg,c[:,0],c[:,1]); fo=fo[keep]
        n=frame(vo[:,0],vo[:,1])[2]
        a,bb,cc=vo[fo[:,0]],vo[fo[:,1]],vo[fo[:,2]]
        ar=(bb[:,0]-a[:,0])*(cc[:,1]-a[:,1])-(bb[:,1]-a[:,1])*(cc[:,0]-a[:,0])
        ok=np.abs(ar)>1e-10; fo=fo[ok]; ar=ar[ok]
        fl=(ar<0)^(sg<0); fo[fl]=fo[fl][:,::-1]
        add(surf(vo[:,0],vo[:,1],np.full(len(vo),o)),n*sg,np.stack(uv_sheet(key,vo[:,0],vo[:,1]),1),fo)
    face(ins,o1,1,k)
    if inner: face(rings,o0,-1,'in')
    for r,i,q0 in zip(rings,ins,sm):
        out=-inward(r)[1]; tu,tv,n=frame(r[:,0],r[:,1]); sd=tu*out[:,:1]+tv*out[:,1:]
        L=[(i,o1,n),(r,o1-bev,sd*.8+n*.6),(r,o0,sd)]; m=len(r)
        p=np.concatenate([surf(q[:,0],q[:,1],np.full(m,o)) for q,o,_ in L]); nn=np.concatenate([x for *_,x in L]); nn/=np.linalg.norm(nn,axis=1,keepdims=True)
        w=np.stack(uv_sheet(k,i[:,0],i[:,1]),1);
        if k=='steel':
            t=(np.abs(r[:,0]-(uS-ov))<1e-7)|(np.abs(r[:,0]-(P-uS+ov))<1e-7); w[t]=(R['in'][0]+60,R['in'][1]+40)
        f=[]
        for l in range(2):
            for j in range(m):
                a,b=l*m+j,l*m+(j+1)%m
                if q0[j] and q0[(j+1)%m]: continue
                f+=[(a,a+m,b),(b,a+m,b+m)]
        add(p,nn,np.concatenate([w]*3),f)
RV=[]
def rivet(u,h,o,mat='rs',r=.0034,ht=.0024):
    c=surf(u,h,o); tu,tv,n=frame(u,h); dome(c,tu,tv,n,mat,r,ht); RV.append((u,h,o,r))
def dome(c,tu,tv,n,mat,r,ht,seg=10):
    p,nn,w,f=[],[],[],[]; x0,y0=R[mat]
    for k,ph in enumerate([-.0,.55,1.05]):
        for j in range(seg):
            a=2*np.pi*j/seg; d=tu*np.cos(a)+tv*np.sin(a)
            p.append(c+d*r*np.cos(ph)+n*ht*np.sin(ph)); q=d*np.cos(ph)/r+n*np.sin(ph)/ht; nn.append(q/np.linalg.norm(q)); w.append((x0+40+36*np.cos(ph)*np.cos(a),y0+40-36*np.cos(ph)*np.sin(a)))
    p.append(c+n*ht);nn.append(n);w.append((x0+40,y0+40))
    for k in range(2):
        for j in range(seg):
            a,b=k*seg+j,k*seg+(j+1)%seg; f+=[(a,b,a+seg),(b,b+seg,a+seg)]
    f+=[(2*seg+j,2*seg+(j+1)%seg,3*seg) for j in range(seg)]
    add(p,nn,w,f)
def tube(h,o,r,seg=8,n=132):
    us=-P/2+np.arange(n+1)*P/n; tu,tv,N=frame(us,np.full(n+1,h)); c=surf(us,np.full(n+1,h),np.full(n+1,o)); p,nn,w,f=[],[],[],[]
    for j in range(seg+1):
        a=2*np.pi*j/seg; d=N*np.cos(a)+tv*np.sin(a); p.append(c+d*r);nn.append(d); w.append(np.stack([R['rim'][0]+4+np.arange(n+1)*8.0, np.full(n+1,R['rim'][1]+4+j*5.0)],1))
    for j in range(seg):
        for i in range(n): a=j*(n+1)+i; f+=[(a,a+1,a+n+1),(a+1,a+n+2,a+n+1)]
    add(np.concatenate(p),np.concatenate(nn),np.concatenate(w),f)
def bez(p0,p1,p2,p3,n=9):
    t=np.linspace(0,1,n+1)[1:,None]; p0,p1,p2,p3=map(np.array,(p0,p1,p2,p3)); return [tuple(q) for q in (1-t)**3*p0+3*(1-t)**2*t*p1+3*(1-t)*t*t*p2+t**3*p3]
hy=lambda y:(hE+(YE-y)*S if y<YE else hE*(1-(y-YE)/YB))
crs=[];holes=[];slits=[]
if A:
    YE,YB=518,562; hw=.0205
    def finial(tip,w,s=S):  # ujung mekar: koordinat (jarak dari pusat, lateral)
        q=[(0,0)]+bez((0,0),(12,14),(30,38),(43,52),5)+[(43,92)]+bez((43,92),(45,135),(78,163),(105,175),7)+bez((105,175),(107,130),(140,w/s+4),(235,w/s),10)
        q=[(tip-a*s,b*s) for a,b in q]; return q
    def vpiece(q): return [(b,a) for a,b in q]
    up=vpiece(finial(hy(85),hw)); lo=[(b,a) for a,b in finial(-hy(1004),hw)]; lo=[(b,-a) for b,a in lo]
    half=up+lo[::-1]; vert=Polygon(half+[(-b,a) for b,a in half[::-1][1:-1]]).buffer(0)
    uT=.200; bh=.0243; e=finial(uT,bh); e=[(a,b) for a,b in e]
    arm=[(0,bh)]+e[::-1]; arm=Polygon([(a,hE+b) for a,b in arm]+[(a,hE-b) for a,b in arm[::-1]]).buffer(0)
    brassP=unary_union([vert,arm,scale(arm,-1,1,origin=(0,0))]).buffer(.0016,join_style='round',quad_segs=3).buffer(-.0016,join_style='mitre')
    slits=[box(ux(.0130),hE-.0063,ux(.0845),hE+.0063)]
    uc,hc=ux(.0835),hy(824); L1,L2,b,s=.0185,.0290,.0023,.0072
    def bar(L): return Polygon([(-b,-L+.010),(-s,-L),(s,-L),(b,-L+.010),(b,L-.010),(s,L),(-s,L),(-b,L-.010)])
    from shapely.affinity import rotate
    crs=[translate(unary_union([bar(L2),rotate(bar(L1),90,origin=(0,0))]),uc,hc)]
    uS=.222; tb=[(brassP,3.0,False)]
else:
    YE,YB=475,600
    q=[(0,H-.004),(.0165,H-.023),(.0135,hE+.02),(.0135,hE-.05),(.0155,.020),(0,.003)]
    vert=Polygon(q+[(-a,b) for a,b in q[::-1][1:-1]])
    bh=.0225; uE=.132; ln=[Point(uE-.013,s*.0185).buffer(.0105,quad_segs=5) for s in(1,-1)]+[Point(uE,0).buffer(.0115,quad_segs=5),Polygon([(uE-.045,bh),(uE-.022,.022),(uE-.006,.018),(uE+.004,0),(uE-.006,-.018),(uE-.022,-.022),(uE-.045,-bh)])]
    arm=translate(unary_union(ln+[box(0,-bh,uE-.034,bh)]),0,hE).buffer(.002,quad_segs=3).buffer(-.002,quad_segs=3)
    band=unary_union([arm,scale(arm,-1,1,origin=(0,0))]).simplify(.0001)
    slits=[box(.0165,hE-.0072,.092,hE+.0072)]
    for u,ys in [(.029,[565,645,722,797,877,953]),(.054,[605,688,770,843,916]),(.079,[645,717,795,876]),(.104,[678,755,832]),(.127,[707,800])]:
        holes+=[Point(u,hy(y)).buffer(.0034,quad_segs=3) for y in ys]
    uS=.178; tb=[(band,3.0,False),(vert,4.0,False)]
mir=lambda L:L+[scale(g,-1,1,origin=(0,0)) for g in L]
slits=mir(slits);cuts=unary_union(mir(crs)+mir(holes)+slits)
for k,(g,o,i) in enumerate(tb): tb[k]=(g.difference(unary_union(slits)) if k==0 else g,o,i)
ov=.012
pl=[ (box(-uS,hE-.011,uS,H),1),(box(-uS,0,uS,hE+.011),2) ]
back=[]
for sx in (1,): pass
# pelat belakang ditulis pada u di luar +-uS (melewati jahitan u=+-P/2)
bu=box(uS-ov,hE-.0095,P-uS+ov,H)
bl=unary_union([box(uS,0,P-uS,hE+.0105),box(uS-ov,0,P-uS+ov,hE-.012)])
_uv=uv_sheet
for g,o in pl: sheet(g.difference(cuts),o*TK,(o+1)*TK,'steel')
def uvb(k,u,h):   # bagian belakang dibelah di u=P/2 supaya UV tidak meloncat
    return _uv(k,u-P*(np.mean(u)>P/2),h)
uv_sheet=uvb
for g,o in ((bu,0),(bl,1)):
    for half in (box(0,-1,P/2,1),box(P/2,-1,P,1)): 
        sheet(g.intersection(half),o*TK,(o+1)*TK,'steel',bev=.0004)
uv_sheet=_uv
for g,o,_ in tb: sheet(g,1.02*TK,(o+1.1)*TK,'brass',inner=False,bev=.0007)
# ---------- tutup atas ----------
def cap(off,dome_h,drop,sg,n=120):
    us=-P/2+np.arange(n)*P/n; c0=surf(us,np.full(n,H),np.full(n,off)); N=frame(us,np.full(n,H))[2]
    prof=[]; cen=np.array([0,H,c0[:,2].mean()])
    for r in [1,.985,.94,.86,.72,.52,.28]:
        p=cen+(c0-cen)*r; p[:,1]=H+.0012+dome_h*(1-r**2.4); prof.append(p)
    if drop: 
        d=c0.copy(); d[:,1]=H-drop; d1=c0.copy(); d1[:,1]=H-.0004; prof=[d,d1]+prof[1:]
    top=cen.copy(); top[1]=H+.0012+dome_h
    p=np.concatenate(prof+[top[None]]); f=[];k=len(prof)
    for l in range(k-1):
        for j in range(n): a,b=l*n+j,l*n+(j+1)%n; f+=[(a,b,a+n),(b,b+n,a+n)]
    f+=[((k-1)*n+j,(k-1)*n+(j+1)%n,k*n) for j in range(n)]; f=np.array(f)
    fn=np.cross(p[f[:,1]]-p[f[:,0]],p[f[:,2]]-p[f[:,0]]); nn=np.zeros_like(p); [np.add.at(nn,f[:,i],fn) for i in range(3)]
    nn/=np.linalg.norm(nn,axis=1,keepdims=True)
    if sg<0: f=f[:,::-1]; nn=-nn
    x0,y0=R['cap'] if sg>0 else R['in']; m=M if sg>0 else M*.4
    w=np.stack([x0+(p[:,0]+.115)*m,y0+(p[:,2]+.115)*m],1); add(p,nn,w,f); return cen
capd=.016 if A else .007
cen=cap(2.05*TK if not A else 1.6*TK,capd,.009 if not A else .002,1); cap(.2*TK,capd-.0015,0,-1)
if A: tube(H-.0005,1.9*TK,.0036); tube(.0015,2.2*TK,.0036)
else: tube(.0005,1.6*TK,.0019,6)
# ---------- paku keling ----------
def rv2(u,h,o,m='rs',**k): rivet(u,h,o,m,**k); rivet(-u,h,o,m,**k)
if A:
    b=4.05*TK
    for y in (128,228,382,660,827,962): rivet(0,hy(y),b)
    rv2(ux(115*S),hy(163),b); rv2(ux(117*S),hy(918),b)
    for x in (108,255):
        for d in (.0152,-.0142): rv2(ux(x*S),hE+d,b)
    for t,l in ((.012,0),(.0235,.035),(.0235,-.035),(.062,0)): rv2(uT-t,hE+l,b)
    for h in (.022,.066,.108,.212,.250,.284): rv2(uS-.006,h,(2 if h>hE else 3)*TK)
    capr=[(np.pi*2*k/12) for k in range(12)]
else:
    b=4.05*TK
    rivet(0,H-.021,5.05*TK,'rb'); rivet(0,.021,5.05*TK,'rb'); rv2(.0088,hy(620),5.05*TK,'rb',r=.0030)
    for d in (.0152,-.0152): rv2(.050,hE+d,b,'rb',r=.0030)
    rv2(uE-.014,hE+.0195,b,'rb',r=.0030); rv2(uE-.014,hE-.0195,b,'rb',r=.0030); rv2(uE+.001,hE,b,'rb',r=.0030)
    for h in (.018,.066,.112,.200,.255): rv2(uS-.006,h,(2 if h>hE else 3)*TK,r=.0030)
    rv2(uS+.012,hE+.0035,2.0*TK,r=.0030); rivet(P/2,hE+.0035,2.0*TK,r=.003); rv2(P/2-.06,hE+.0035,2.0*TK,r=.003)
    capr=[]
for a in capr:
    x,z=.88*(aT)*np.sin(a),.88*bT*np.cos(a); r=.89
    dome(np.array([x,H+.0010+capd*(1-r**2.4),z+cen[2]]),np.array([1.,0,0]),np.array([0,0,-1.]),np.array([0,1.,0]),'rs',.0034,.0026)
# ---------- tekstur ----------
rng=np.random.default_rng(7)
def wrap(n):
    t=np.linspace(0,1,80,dtype=np.float32); xa=12; xb=12+int(round(P*M)); n=n.copy(); n[:HP+6,xa:xa+80]=n[:HP+6,xb:xb+80]*(1-t)+n[:HP+6,xa:xa+80]*t; return n[:,:T]
def nz(sx,sy,s=T):
    n=rng.standard_normal((s,s+100)).astype(np.float32); n=cv2.GaussianBlur(n,(0,0),sigmaX=sx,sigmaY=sy); return wrap(n/n.std())
def ras(poly,k):
    m=np.zeros((T,T),np.uint8)
    for g in getattr(poly,'geoms',[poly]):
        for r,c in [(g.exterior,255)]+[(i,0) for i in g.interiors]:
            q=np.asarray(r.coords); x,y=uv_sheet(k,q[:,0],q[:,1]); cv2.fillPoly(m,[np.round(np.stack([x,y],1)*16).astype(np.int32)],c,cv2.LINE_AA,4)
    return m
near=lambda m,s:np.clip(cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),s),0,1)
steel=np.array([.50,.507,.52]); brass=np.array([.86,.64,.30])   # linear
rg=np.zeros((T,T),np.uint8); x0,y0=R['brass']; rg[y0-8:y0+HP,0:int(12+2*UB*M+8)]=1; x0,y0=R['rb']; rg[y0-4:y0+84,x0-4:x0+84]=1
B=rg[...,None].astype(np.float32)
brush=.65*nz(26,.6)+.35*nz(9,.5); cloud=nz(70,60); band=nz(38,320); fine=nz(1.2,1.2)
ham=nz(20,20)
scr=np.zeros((T,T),np.float32)
for _ in range(620):
    x,y=rng.integers(0,T,2); a=rng.normal(0,.5) if rng.random()<.7 else rng.uniform(0,np.pi); l=rng.exponential(48)+8
    cv2.line(scr,(int(x),int(y)),(int(x+l*np.cos(a)),int(y+l*np.sin(a))),float(rng.uniform(.25,1)),1,cv2.LINE_AA)
occ=np.zeros((T,T),np.float32)
ab=unary_union([g for g,*_ in tb]); mS=ras(ab.union(unary_union(slits)),'steel'); occ=np.maximum(occ,near(mS,5)*.95*(1-mS/255.)+mS/255.*.9)
if not A:  # bayangan strip tegak di atas pita
    mv=ras(tb[1][0],'brass'); mb=ras(tb[0][0].difference(tb[1][0]),'brass'); occ=np.maximum(occ,near(mv,4)*(mb/255.)*.9)
if A: pass
hl=ras(unary_union(mir(crs)+mir(holes)),'steel') if (crs or holes) else np.zeros((T,T),np.uint8); occ=np.maximum(occ,near(hl,3)*.6)
# sambungan pelat depan-belakang dan atas-bawah
ln=np.zeros((T,T),np.uint8)
def seg(u0,h0,u1,h1):
    a=uv_sheet('steel',u0,h0);b_=uv_sheet('steel',u1,h1);cv2.line(ln,tuple(int(round(v)) for v in a),tuple(int(round(v)) for v in b_),255,3,cv2.LINE_AA)
for s in (1,-1): seg(s*(uS+.0009),0,s*(uS+.0009),H); seg(s*uS,hE+.0117,s*P/2,hE+.0117)
seg(-uS,hE+.0122,uS,hE+.0122)
occ=np.maximum(occ,np.clip(near(ln,3.2)*3.2,0,.9))
for u,h,o,r in RV:
    for k in ('steel','brass'):
        if k=='brass' and abs(u)>UB-.004: continue
        m=np.zeros((T,T),np.uint8) if False else None
        for uu in ({u,u-P} if u>P/2-.02 else {u}):
            x,y=uv_sheet(k,uu,h); q=int(r*M*2.6); x,y=int(round(x)),int(round(y)); xa,xb,ya,yb=max(x-q,0),min(x+q,T),max(y-q,0),min(y+q,T)
            if xb<=xa or yb<=ya: continue
            yy,xx=np.mgrid[ya:yb,xa:xb]; d=np.hypot(xx-x,yy-y)/(r*M); occ[ya:yb,xa:xb]=np.maximum(occ[ya:yb,xa:xb],np.clip(1.75-d,0,1)*.85)
x0,y0=R['steel']; yy=np.arange(T,dtype=np.float32)[:,None]
for yc in (y0+2,y0+(H)*M-3): occ[:HP+4]=np.maximum(occ[:HP+4],(.75*np.exp(-np.abs(yy-yc)/7)*np.ones((1,T),np.float32))[:HP+4])
occ=np.clip(occ,0,1)
grime=np.clip(occ*(.55+.25*cloud*.6+.1*fine),0,1)
var=1+.012*brush+.015*band+.018*cloud
base=(steel*(1-B)+brass*B)*np.clip(var,.7,1.2)[...,None]
base=base*(1-.62*grime[...,None])+np.array([.10,.075,.05])*.35*grime[...,None]
warm=np.clip(cloud-.9,0,1)[...,None]*.10; base=base*(1-warm*np.array([.2,.5,1.]))
rough=(.30*(1-rg)+.215*rg)+.010*brush+.022*cloud+.010*band+.05*scr+.35*grime
aom=1-.72*occ; met=np.ones_like(aom)
ix0,iy0=R['in']; inn=np.s_[iy0-8:T,0:int(12+P*M*.4+10)]
base[inn]=np.array([.020,.017,.015])*(1+.15*cloud[inn][...,None]); rough[inn]=.85; g=np.linspace(.28,.62,aom[inn].shape[0],dtype=np.float32)[:,None]; aom[inn]=g; met[inn]=0
hgt=.030*brush-.22*scr
gx=cv2.Sobel(hgt,cv2.CV_32F,1,0,ksize=3)/8; gy=cv2.Sobel(hgt,cv2.CV_32F,0,1,ksize=3)/8
k=.16; N=np.stack([-gx*k,gy*k,np.ones_like(gx)],-1); N/=np.linalg.norm(N,axis=-1,keepdims=True)
srgb=lambda c:np.where(c<=.0031308,c*12.92,1.055*np.clip(c,1e-6,1)**(1/2.4)-.055)
u8=lambda a:np.clip(a*255+.5,0,255).astype(np.uint8)
ims=[u8(srgb(np.clip(base,0,1))),u8(np.stack([aom,np.clip(rough,.08,1),met],-1)),u8(N*.5+.5)]
J=[cv2.imencode('.jpg',i[...,::-1],[cv2.IMWRITE_JPEG_QUALITY,q+4,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444])[1].tobytes() for i,q in zip(ims,(88,86,90))]
# ---------- GLB ----------
p=np.concatenate(pos);n=np.concatenate(nor);w=np.concatenate(uvs);f=np.concatenate(idx)
p[:,1]+=dip-(surf0(0.,0.)[1]+dip); mn=p[:,1].min(); p[:,1]-=mn
n/=np.linalg.norm(n,axis=1,keepdims=True)
fn=np.cross(p[f[:,1]]-p[f[:,0]],p[f[:,2]]-p[f[:,0]]); ok=np.linalg.norm(fn,axis=1)>1e-12; f=f[ok];fn=fn[ok]
bad=(fn*n[f].mean(1)).sum(1)<0; print('segitiga terbalik:',bad.sum(),'dari',len(f))
name='helm_salib_kuningan' if A else 'helm_lubang_napas'
ch=[p.astype('<f4').tobytes(),n.astype('<f4').tobytes(),w.astype('<f4').tobytes(),f.astype('<u2' if len(p)<65535 else '<u4').tobytes()]+J
bv=[];bb=b''
for i,c in enumerate(ch):
    e={'buffer':0,'byteOffset':len(bb),'byteLength':len(c)}
    if i<4: e['target']=34963 if i==3 else 34962
    bv.append(e); bb+=c+b'\0'*(-len(c)%4)
g={'asset':{'version':'2.0','generator':'helmet.py'},'scene':0,'scenes':[{'nodes':[0]}],'nodes':[{'mesh':0,'name':name}],
 'meshes':[{'name':name,'primitives':[{'attributes':{'POSITION':0,'NORMAL':1,'TEXCOORD_0':2},'indices':3,'material':0}]}],
 'materials':[{'name':'baja_dan_kuningan','pbrMetallicRoughness':{'baseColorTexture':{'index':0},'metallicRoughnessTexture':{'index':1}},'occlusionTexture':{'index':1},'normalTexture':{'index':2}}],
 'textures':[{'source':i,'sampler':0} for i in range(3)],'samplers':[{'magFilter':9729,'minFilter':9987,'wrapS':33071,'wrapT':33071}],
 'images':[{'bufferView':4+i,'mimeType':'image/jpeg','name':q} for i,q in enumerate(('warna','ao_kasar_logam','normal'))],
 'accessors':[{'bufferView':0,'componentType':5126,'count':len(p),'type':'VEC3','min':[float(x) for x in p.min(0)],'max':[float(x) for x in p.max(0)]},{'bufferView':1,'componentType':5126,'count':len(p),'type':'VEC3'},{'bufferView':2,'componentType':5126,'count':len(p),'type':'VEC2'},{'bufferView':3,'componentType':5123 if len(p)<65535 else 5125,'count':f.size,'type':'SCALAR'}],
 'bufferViews':bv,'buffers':[{'byteLength':len(bb)}]}
js=json.dumps(g,separators=(',',':')).encode(); js+=b' '*(-len(js)%4)
open(f'out/{name}.glb','wb').write(struct.pack('<III',0x46546C67,2,28+len(js)+len(bb))+struct.pack('<II',len(js),0x4E4F534A)+js+struct.pack('<II',len(bb),0x004E4942)+bb)
print(name,'verts',len(p),'tris',len(f),'KB',(len(js)+len(bb))//1024,[len(j)//1024 for j in J],'dim',p.max(0)-p.min(0),'P',P,'atlas bawah',2*HP+24+H*M*.4, 'uv',w.min(),w.max())
