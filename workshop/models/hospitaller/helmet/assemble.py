import sys
src=open('helmet.py').read(); a=src.index('def lerp3'); b=src.index('hy=lambda')
head=src[:src.index("V=sys.argv[1]")]; exec(head)
from shapely.affinity import rotate
F=int(sys.argv[1]); A=F==8; TK=.0014; S=.0003
H,hE,dip=.282,.158,.026; aT,aE,aB=.088,.112,.108; bT,bE,bB=.104,.128,.126; K,EK=.030,.03
if F==6: H,hE,dip=.290,.160,.012; aT,aE,aB=.100,.107,.104; bT,bE,bB=.116,.124,.122; K,EK=.022,.05
if F==7: H,hE,dip=.292,.166,.024; aT,aE,aB=.084,.112,.094; bT,bE,bB=.100,.130,.112
if F==8: H,hE,dip=.300,.158,.0106; aT,aE,aB=.088,.105,.107; bT,bE,bB=.108,.128,.131; K,EK=.010,.10
if F==9: H,hE,dip=.285,.155,.026; aT,aE,aB=.083,.102,.099; bT,bE,bB=.102,.124,.122; K,EK=.030,.03
if F==10: H,hE,dip=.222,.145,.027; aT,aE,aB=.1035,.110,.108; bT,bE,bB=.120,.128,.122; K,EK=.026,.04
DALAM=F<=5   # tutup di dalam pelat atas (abad ke-14); selain itu di luar (sekitar 1250-1300)
chunk=src[a:b].replace("UB=.232 if A else .16","UB=.206 if A else .192").replace("m=M*.4; return","m=M*.1; return")
exec(chunk)
Y0=2*HP+30
# ---------- pencatat part ----------
PT={}; CUR=['x',None]
def part(n,m=None): CUR[0]=n; CUR[1]=m
def put(n,p,nn,w,f,d=None):
    q=PT.setdefault(n,dict(p=[],n=[],w=[],f=[],d=[],v=0)); p=np.asarray(p,np.float64); f=np.asarray(f,np.int64).reshape(-1,3)
    q['p'].append(p);q['n'].append(np.asarray(nn,np.float64));q['w'].append(np.asarray(w,np.float64)/T);q['f'].append(f+q['v']);q['d'].append(np.zeros_like(p) if d is None else np.broadcast_to(d,p.shape));q['v']+=len(p)
def add(p,n,uv,f,d=None): put(CUR[0],p,n,uv,f,d)
def rivet(u,h,o,mat='rs',r=.0029,ht=.0022,inn=-.0006,move=.05):
    c=surf(u,h,o); tu,tv,n=frame(u,h); stud(c,tu,tv,n,mat,r,ht,o-inn,move); RV.append((u,h,o,r))
def stud(c,tu,tv,n,mat,r,ht,L,move=.05,seg=9):
    """paku keling utuh: kepala kubah, batang, ujung yang dipipihkan di sisi dalam"""
    x0,y0=R[mat]; g=np.arange(seg)*2*np.pi/seg; d=np.outer(np.cos(g),tu)+np.outer(np.sin(g),tv)
    rings=[(r,0,1,0),(r*.84,ht*.55,.62,.78),(r*.45,ht*.90,.28,.96)]; p=[];nn=[];w=[];f=[]
    for a,z,k,q in rings: p.append(c+d*a+n*z); nn.append(d*k+n*q); w.append(np.stack([x0+40+30*a/r*np.cos(g),y0+40-30*a/r*np.sin(g)],1))
    p.append((c+n*ht)[None]);nn.append(n[None]);w.append(np.array([[x0+40.,y0+40.]]))
    j=np.arange(seg); k=(j+1)%seg
    for l in(0,1): a,b=l*seg+j,l*seg+k; f+=[np.stack([a,b,a+seg],1),np.stack([b,b+seg,a+seg],1)]
    f.append(np.stack([2*seg+j,2*seg+k,np.full(seg,3*seg)],1)); v=3*seg+1
    s6=6; g=np.arange(s6)*2*np.pi/s6; d=np.outer(np.cos(g),tu)+np.outer(np.sin(g),tv); j=np.arange(s6); k=(j+1)%s6; rs=r*.46
    prof=[(r,0,-1,0),(rs,0,-1,0),(rs,0,0,1),(rs,-L+.0002,0,1),(rs*1.5,-L-.0002,0,1),(rs*1.1,-L-.0010,-.8,.6)]
    for a,z,q,kk in prof: p.append(c+d*a+n*z);nn.append(d*kk+n*q);w.append(np.tile([[x0+40.,y0+58.]],(s6,1)))
    for a,b in((0,1),(2,3),(3,4),(4,5)): a0=v+a*s6;b0=v+b*s6; f+=[np.stack([a0+j,b0+j,a0+k],1),np.stack([a0+k,b0+j,b0+k],1)]
    p.append((c-n*(L+.0012))[None]);nn.append(-n[None]);w.append(np.array([[x0+40.,y0+58.]])); a0=v+5*s6; f.append(np.stack([a0+j,np.full(s6,v+6*s6),a0+k],1))
    p=np.concatenate(p);nn=np.concatenate(nn);nn/=np.linalg.norm(nn,axis=1,keepdims=True); add(p,nn,np.concatenate(w),np.concatenate(f),n*move)
R.update({'in':(12,Y0),'rim':(240,Y0),'rs':(12,Y0+110),'rb':(110,Y0+110),'gold':(12,Y0+215),'horn':(240,Y0+62),'snake':(820,Y0+62),'finB':(1360,Y0),'finW':(1700,Y0)})
R.update({'linen':(R['cap'][0]-286,HP+14),'kulit':(R['cap'][0]-286,2*HP-70)})
SZ={'linen':(276,HP-100),'kulit':(276,72),'gold':(200,T-Y0-222),'horn':(560,T-Y0-70),'snake':(520,T-Y0-70),'finB':(325,T-Y0-8),'finW':(335,T-Y0-8)}
def ruv(k,s,t):
    x,y=R[k]; w,h=SZ[k]; return np.stack([x+5+np.clip(s,0,1)*(w-10),y+5+np.clip(t,0,1)*(h-10)],-1)
def smooth_n(p,f):
    fn=np.cross(p[f[:,1]]-p[f[:,0]],p[f[:,2]]-p[f[:,0]]); n=np.zeros_like(p); [np.add.at(n,f[:,i],fn) for i in range(3)]
    return n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-15)
def grid(a,b,off=0):
    i,j=np.mgrid[0:a-1,0:b-1]; q=(i*b+j).ravel()+off; return np.concatenate([np.stack([q,q+1,q+b],1),np.stack([q+1,q+b+1,q+b],1)])
def both(p,n,w,f):
    """tambahkan sisi kanan dan cerminannya"""
    p,n,f=np.asarray(p,float),np.asarray(n,float),np.asarray(f); put(CUR[0],p,n,w,f); m=np.array([-1,1,1.]); put(CUR[1] or CUR[0],p*m,n*m,w,f[:,::-1])
mir=lambda L:L+[scale(g,-1,1,origin=(0,0)) for g in L]
U_=unary_union
# ================= lubang & celah =================
sw=.0060 if F in(6,7,10) else .0056
s0,s1={1:(.0115,.098),6:(.0125,.104),7:(.0145,.092),8:(ux(.0130),ux(.0845)),9:(.0165,.092),10:(.0135,.096)}.get(F,(.0140,.098)); sw={8:.0063,9:.0072}.get(F,sw)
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
if F==8:
    hw=.0205; YE,YB=518,562; hy=lambda y:(hE+(YE-y)*S if y<YE else hE*(1-(y-YE)/YB)); L1,L2,b_,s_=.0185,.0290,.0023,.0072
    bar=lambda L:Polygon([(-b_,-L+.010),(-s_,-L),(s_,-L),(b_,-L+.010),(b_,L-.010),(s_,L),(-s_,L),(-b_,L-.010)])
    cuts=[translate(U_([bar(L2),rotate(bar(L1),90,origin=(0,0))]),ux(.0835),hy(824))]
if F==9:
    YE,YB=475,600; hy=lambda y:hE*(1-(y-YE)/YB)
    cuts=dots([(u,hy(y)) for u,ys in [(.029,[565,645,722,797,877,953]),(.054,[605,688,770,843,916]),(.079,[645,717,795,876]),(.104,[678,755,832]),(.127,[707,800])] for y in ys],.0034)
if F==10: cuts=[slot(u,.084,.116,.0023) for u in(.034,.056,.078,.100)]+dots([(u,h) for u in(.034,.056,.078,.100) for h in(.066,.048,.030)],.0029)
cuts=mir(cuts); CUT=U_(cuts+slit)
uS=.222 if F==8 else .178; ov=.012; ovh=.011
cU=U_(mir([box(s0,hE-.05,s1,hE+sw)])); cL=U_(cuts+mir([box(s0,hE-sw,s1,hE+.05)]))
part('muka_atas'); sheet(box(-uS,hE-ovh,uS,H).difference(cU),1*TK,2*TK,'steel')
part('muka_bawah'); sheet(box(-uS,0,uS,hE+ovh).difference(cL),2*TK,3*TK,'steel')
bu=box(uS-ov,hE-.0095,P-uS+ov,H); bl=U_([box(uS,0,P-uS,hE+.0105),box(uS-ov,0,P-uS+ov,hE-.012)])
_uv=uv_sheet
def uv_sheet(k,u,h): return _uv(k,u-P*(np.mean(u)>P/2),h)
for nm,g,o in (('belakang_atas',bu,0),('belakang_bawah',bl,1)):
    part(nm)
    for half in (box(0,-1,P/2,1),box(P/2,-1,P,1)): sheet(g.intersection(half),o*TK,(o+1)*TK,'steel',bev=.0004)
uv_sheet=_uv
# ================= pelat tambahan =================
ov1=[]   # (poligon, dasar, puncak) dalam TK
trims=[]
bz=lambda L:Polygon(L).buffer(0)
sym=lambda q:Polygon(q+[(-x,y) for x,y in q[::-1] if x>1e-9])
rnd=lambda g,r:g.buffer(-r,join_style='mitre').buffer(r,quad_segs=5)
if F in(1,3):
    q=rnd(box(-.150,.0015,.150,hE-.0245),.012); ov1.append((q.difference(CUT),2.95,4.3,'pelat_penguat')); 
    if F==3: paint=q; cross=mir([translate(pattee(.0205,.0028,.0098),.066,.078)])
if F==2: ov1.append((box(-.030,.002,.030,hE-.0225),2.95,4.0,'pelat_penguat'))
if F in(1,2,3,4,5):
    bh=.0205; e=.136
    if F==1: band=rnd(box(-.122,hE-bh,.122,hE+bh),.008)
    else: band=sym([(0,hE+bh),(.112,hE+bh),(e-.005,hE+.009),(e-.005,hE-.009),(.112,hE-bh),(0,hE-bh)]) if F!=5 else sym([(0,hE+bh),(.112,hE+bh),(e,hE),(.112,hE-bh),(0,hE-bh)])
    ov1.append((band.difference(CUT),1.95,3.9,'bingkai_mata')); lip=band.difference(band.buffer(-.0042,join_style='mitre')); ov1.append((lip,3.8,5.1,'bingkai_mata'))
    for g in slit: ov1.append((g.buffer(.0040,join_style='mitre').difference(g),3.8,5.1,'bingkai_mata'))
st={1:[(0,H-.0145),(.0052,H-.0145),(.0052,hE+.014),(0,hE+.014)],
    2:[(0,hE+.092),(.0085,hE+.080),(.0085,hE+.066),(.0098,hE+.060),(.0098,hE-.030),(0,hE-.030)],
    3:[(0,hE+.066),(.0055,hE+.056),(.0145,hE+.050),(.0098,hE+.036),(.0098,hE-.024),(0,hE-.024)],
    4:[(0,hE+.062),(.0068,hE+.050),(.0112,hE+.040),(.0098,hE+.030),(.0098,hE-.084),(0,hE-.084)],
    5:[(0,hE+.060),(.0110,hE+.046),(.0098,hE+.034),(.0098,hE-.082),(.0120,hE-.092),(0,hE-.098)]}
if F in st: ov1.append((sym(st[F]),(4.0 if F!=1 else 2.0) if F!=5 else 3.95,6.0,'strip_tegak'))
if F==6:
    v=[(0,H-.0135),(.0145,H-.0135)]+bez((.0145,H-.0135),(.0125,H-.03),(.0092,hE+.05),(.0088,hE+.02),6)+[(.0088,.080)]+bez((.0088,.080),(.0088,.070),(.0105,.064),(.0178,.0615),5)+bez((.0178,.0615),(.0150,.050),(.0075,.030),(0,.011),6)
    trims=[(U_([sym(v),box(-.118,hE-.0190,.118,hE+.0190)]).difference(U_(slit)),1.95,4.0,'salib')]
if F==7:
    v=[(0,H-.0135),(.0100,H-.0135),(.0100,H-.030)]+bez((.0100,H-.030),(.0110,H-.036),(.0140,H-.040),(.0170,H-.040),4)+bez((.0170,H-.040),(.0130,H-.052),(.0112,H-.064),(.0108,H-.080),5)+[(.0108,.098)]
    v+=bez((.0108,.098),(.0112,.086),(.0140,.076),(.0205,.071),5)+bez((.0205,.071),(.0165,.068),(.0125,.064),(.0118,.056),4)+bez((.0118,.056),(.0110,.042),(.0060,.026),(0,.014),5)
    arm=sym([(0,hE+.0185),(.115,hE+.0165),(.140,hE+.006),(.140,hE-.006),(.115,hE-.0165),(0,hE-.0185)])
    trims=[(U_([sym(v),arm]).difference(U_(slit)),1.95,4.0,'salib')]+[(box(s*.166-.009,hE+.0125,s*.166+.009,H-.0135),1.95,3.4,'strip_samping') for s in(1,-1)]
if F==10:
    trims=[(U_([box(-.0105,.012,.0105,H-.0185),box(-.119,hE-.0185,.119,hE+.0185)]).difference(U_(slit)),1.95,4.0,'salib')]
if F==8:
    def finial(tip,w):
        q=[(0,0)]+bez((0,0),(12,14),(30,38),(43,52),5)+[(43,92)]+bez((43,92),(45,135),(78,163),(105,175),7)+bez((105,175),(107,130),(140,w/S+4),(235,w/S),10)
        return [(tip-a*S,b*S) for a,b in q]
    up=[(b,a) for a,b in finial(hy(85),hw)]; lo=[(b,-a) for a,b in finial(-hy(1004),hw)]; half=up+lo[::-1]; vert=Polygon(half+[(-b,a) for b,a in half[::-1][1:-1]]).buffer(0)
    uT=.200; bh=.0243; e=finial(uT,bh); arm=[(0,bh)]+e[::-1]; arm=Polygon([(a,hE+b) for a,b in arm]+[(a,hE-b) for a,b in arm[::-1]]).buffer(0)
    trims=[(U_([vert,arm,scale(arm,-1,1,origin=(0,0))]).buffer(.0016,join_style='round',quad_segs=3).buffer(-.0016,join_style='mitre').difference(U_(slit)),1.95,4.1,'salib')]
if F==9:
    q=[(0,H-.0135),(.0165,H-.030),(.0135,hE+.02),(.0135,hE-.05),(.0155,.020),(0,.003)]; vert=Polygon(q+[(-a,b) for a,b in q[::-1][1:-1]])
    bh=.0225; uE=.132; pl=[Point(uE-.013,s*.0185).buffer(.0105,quad_segs=5) for s in(1,-1)]+[Point(uE,0).buffer(.0115,quad_segs=5),Polygon([(uE-.045,bh),(uE-.022,.022),(uE-.006,.018),(uE+.004,0),(uE-.006,-.018),(uE-.022,-.022),(uE-.045,-bh)])]
    arm=translate(U_(pl+[box(0,-bh,uE-.034,bh)]),0,hE).buffer(.002,quad_segs=3).buffer(-.002,quad_segs=3)
    trims=[(U_([arm,scale(arm,-1,1,origin=(0,0))]).simplify(.0001).difference(U_(slit)),1.95,4.0,'salib'),(vert,3.95,5.1,'strip_tegak')]
for g,o0,o1,nm in ov1+trims: part(nm); sheet(g,o0*TK,o1*TK,'brass',inner=True,bev=.0006,du=.010,dh=.05)
# ================= tutup =================
nU=112; usC=-P/2+np.arange(nU)*P/nU
cen=np.array([0,H,surf(usC,np.full(nU,H),0*usC)[:,2].mean()])
def loft(prof,keyf,top=None,flip=False):
    """sambung deretan cincin tertutup; normal dihitung halus"""
    p=np.concatenate(prof+([top[None]] if top is not None else [])); k=len(prof); j=np.arange(nU); jj=(j+1)%nU; f=[]
    for l in range(k-1): a,b=l*nU+j,l*nU+jj; f+=[np.stack([a,b,a+nU],1),np.stack([b,b+nU,a+nU],1)]
    if top is not None: f.append(np.stack([(k-1)*nU+j,(k-1)*nU+jj,np.full(nU,k*nU)],1))
    f=np.concatenate(f); n=smooth_n(p,f)
    if flip: f=f[:,::-1]; n=-n
    add(p,n,keyf(p),f)
def capuv(m,k): x0,y0=R[k]; return lambda p:np.stack([x0+(p[:,0]+.117)*m,y0+(p[:,2]+.125)*m],1)
PW=1.72 if F==10 else 2.4
capd={10:.110,6:.016,7:.012,8:.016,9:.007}.get(F,.009); part('tutup')
def capface(off,drop,base,dh,flip,uvf):
    c0=surf(usC,np.full(nU,H),np.full(nU,off)); lo=surf(usC,np.full(nU,H-drop),np.full(nU,off)); prof=[lo]
    a=c0.copy(); a[:,1]=base-.0010; prof.append(a)
    for q in ([.985,.94,.86,.72,.52,.28] if F!=10 else [.985,.95,.90,.82,.72,.61,.49,.37,.25,.15,.07]): p=cen+(c0-cen)*q; p[:,1]=base+dh*(1-q**PW); prof.append(p)
    t=cen.copy(); t[1]=base+dh; loft(prof,uvf,t,flip); return lo
if F==8: oO,oI,dr,bs=2.0*TK,1.0*TK,.0010,H+.0016
elif DALAM: oO,oI,dr,bs=-.05*TK,-1.05*TK,.0150,H-.0012
elif F==10: oO,oI,dr,bs=3.0*TK,2.0*TK,.0175,H+.0014
else: oO,oI,dr,bs=3.0*TK,2.0*TK,.0120,H+.0014
a=capface(oO,dr,bs,capd,False,capuv(M*.93,'cap')); b=capface(oI,dr,bs-TK,capd,True,capuv(M*.1,'in')); loft([b,a],capuv(M*.93,'cap'))
def lidah(u0,u1,o,n):   # F.8: tepi atas pelat ditekuk ke dalam, tutup ditumpangkan di atasnya
    us=np.linspace(u0,u1,n); c0=surf(us,np.full(n,H),np.full(n,o)); qs=(1,.96,.88,.80); y=lambda q:H+.0002+capd*(1-q**2.4)
    for sg,dy in((1,0),(-1,-TK)):
        pr=[]
        for q in qs: p=cen+(c0-cen)*q; p[:,1]=y(q)+dy; pr.append(p)
        p=np.concatenate(pr); f=grid(4,n); nn=smooth_n(p,f)
        if (nn[:,1].mean()<0)==(sg>0): f=f[:,::-1]; nn=-nn
        add(p,nn,capuv(M*.93,'cap')(p) if sg>0 else capuv(M*.1,'in')(p),f)
if F==8: part('muka_atas'); lidah(-uS,uS,1.6*TK,60); part('belakang_atas'); lidah(uS-ov,P-uS+ov,.6*TK,50)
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
def bead(u0,u1,h,o,r,n,seg=6):   # tepi yang digulung, milik satu pelat
    us=np.linspace(u0,u1,n+1); tu,tv,N=frame(us,np.full(n+1,h)); c=surf(us,np.full(n+1,h),np.full(n+1,o)); g=np.arange(seg+1)*2*np.pi/seg
    d=N[None]*np.cos(g)[:,None,None]+tv[None]*np.sin(g)[:,None,None]; p=c[None]+d*r; f=grid(seg+1,n+1); q=p.reshape(-1,3); m=d.reshape(-1,3)
    fn=np.cross(q[f[:,1]]-q[f[:,0]],q[f[:,2]]-q[f[:,0]]); f=f[:,::-1] if (fn*m[f[:,0]]).sum()<0 else f
    w=np.stack(np.broadcast_arrays(R['rim'][0]+4+np.arange(n+1)[None]*(1060/n),R['rim'][1]+4+np.arange(seg+1)[:,None]*(40/seg)),-1).reshape(-1,2); add(q,m,w,f)
    for e,sg in((0,-1),(n,1)):
        qq=np.concatenate([p[:seg,e],c[e][None]]); ff=np.array([(k,(k+1)%seg,seg) for k in range(seg)]); nn=np.tile(tu[e]*sg,(seg+1,1)); fn=np.cross(qq[ff[:,1]]-qq[ff[:,0]],qq[ff[:,2]]-qq[ff[:,0]])
        if (fn@nn[0]).sum()<0: ff=ff[:,::-1]
        add(qq,nn,np.tile(w[:1],(seg+1,1)),ff)
br={8:.0034}.get(F,.0021)
part('muka_bawah'); bead(-uS,uS,.0012,2.5*TK,br,60); part('belakang_bawah'); bead(uS,P-uS,.0012,1.5*TK,br,60)
if F in(2,3,5): part('muka_atas'); bead(-uS,uS,H-.0008,1.5*TK,.0019,60); part('belakang_atas'); bead(uS,P-uS,H-.0008,.7*TK,.0019,60)
if F in(1,4): part('gelungan'); ring(H+.0036,1.1*TK,.0062,.0066,'finW',9,288,tw=48,amp=.42)
if F==6: part('bibir_kuningan'); ring(H-.0010,2.6*TK,.0052,.0058,'gold')
if F==7: part('tutup'); ring(H-.0004,2.6*TK,.0046,.0042,'rim')
if F==8: part('tutup'); ring(H+.0004,1.7*TK,.0036,.0034,'rim')
# ================= paku =================
def rv2(u,h,o,m='rs',**k): rivet(u,h,o*TK,m,**k); rivet(-u,h,o*TK,m,**k)
iS=uS-.006
part('paku_samping')
for h in np.linspace(.016,hE-.022,5): rv2(iS,h,3.0,inn=TK*.9)
for h in np.linspace(hE+.022,H-.024,4 if F!=10 else 2): rv2(iS,h,2.0,inn=-TK*.1)
part('paku_sabuk_belakang')
for u in np.linspace(uS+.013,P-uS-.013,9): rivet(u if u<=P/2 else u-P,hE+.0035,2.0*TK,'rs',.0028,inn=-TK*.1)
part('paku_sabuk_depan')
if F!=8: rv2(uS-.0225,hE+.0012,3.0,r=.0028,inn=TK*.9)
part('paku_tutup'); nr={10:20,2:20,3:20,6:18,7:18,9:18}.get(F,16)
if F==8:
    for k in range(12):
        an=2*np.pi*k/12; q=surf(float(np.interp(an-np.pi,TH,U)),H,1.0*TK); rr=.885; p=cen+(q-cen)*rr; p[1]=bs+capd*(1-rr**2.4); stud(p,np.array([1.,0,0]),np.array([0,0,-1.]),np.array([0,1.,0]),'rs',.0034,.0026,2.2*TK)
else:
    for k in range(nr):
        u=-P/2+(k+.5)*P/nr; fr=abs(u)<uS; o=(2.0 if fr else 1.0) if DALAM else 3.0; big=F in(2,3)
        rivet(u,H-(.0070 if DALAM else .0095 if F==10 else .0062),o*TK,'rb' if F==6 else 'rs',.0046 if big else .0028,.0050 if big else .0022,inn=-1.1*TK if DALAM else (.9 if fr else -.1)*TK)
hL=hE+{8:.034,10:.026}.get(F,.0275); part('paku_lapisan')
for u in(.030,.062,.094): rv2(u,hL,2.0,r=.0024,inn=-.0034,move=.035)
for u in(uS+.030,P/2-.040): rv2(u,hL,1.0,r=.0024,inn=-.0034,move=.035)
L6=dict(r=.0026,inn=TK*.9)
part('paku_penguat')
if F==1:
    for h in(.125,.018): rv2(.139,h,4.3,**L6)
if F==2:
    for h in(.122,.092,.062,.032): rv2(.0245,h,4.0,r=.0024,inn=TK*1.9)
if F==3:
    for h in(.122,.018): rv2(.138,h,4.3,**L6)
part('paku_list')
if F==1: rv2(.112,hE,3.9,r=.0024,inn=TK*.9); rivet(0,hE+.036,6.0*TK,r=.0022,inn=TK*.9)
if F==2:
    for h in(.066,.040,0,-.024): rivet(0,hE+h,6.0*TK,**L6)
if F==3:
    for h in(.050,0): rivet(0,hE+h,6.0*TK,**L6)
if F==4:
    for h in(.044,0,-.030,-.074): rivet(0,hE+h,6.0*TK,**L6)
if F==5:
    for h in(.044,0,-.030,-.080): rivet(0,hE+h,6.0*TK,**L6)
if F in(2,3,4,5): rv2(.119,hE,3.9,r=.0024,inn=TK*.9)
if F==6:
    for h in(H-.026,hE+.050,.110,.058): rivet(0,h,4.0*TK,'rb',**L6)
    for u in(.045,.080):
        for d in(.0128,-.0128): rv2(u,hE+d,4.0,'rb',r=.0021,inn=TK*.9)
    rv2(.111,hE,4.0,'rb',r=.0021,inn=TK*.9)
if F==10:
    for h in(H-.030,.112,.066,.026): rivet(0,h,4.0*TK,**L6)
    for u in(.048,.082):
        for d in(.0128,-.0128): rv2(u,hE+d,4.0,r=.0021,inn=TK*.9)
    rv2(.1125,hE,4.0,r=.0024,inn=TK*.9)
if F==7:
    for h in(H-.024,hE+.055,.120,.062): rivet(0,h,4.0*TK,r=.0028,inn=TK*.9)
    for h in np.linspace(hE+.026,H-.022,5): rv2(.166,h,3.4,r=.0030,inn=TK*.9)
    rv2(.108,hE,4.0,r=.0026,inn=TK*.9)
if F==8:
    k8=dict(r=.0034,ht=.0024,inn=TK*.9)
    for y in (128,228,382,660,827,962): rivet(0,hy(y),4.1*TK,**k8)
    rv2(ux(115*S),hy(163),4.1,**k8); rv2(ux(117*S),hy(918),4.1,**k8)
    for x in(108,255):
        for d in(.0152,-.0142): rv2(ux(x*S),hE+d,4.1,**k8)
    for t,l in((.012,0),(.0235,.035),(.0235,-.035),(.062,0)): rv2(uT-t,hE+l,4.1,**k8)
if F==9:
    k9=dict(r=.0030,ht=.0023,inn=TK*.9); rivet(0,H-.030,5.1*TK,'rb',**k9); rivet(0,.021,5.1*TK,'rb',**k9); rv2(.0088,hy(620),5.1,'rb',**k9)
    for d in(.0152,-.0152): rv2(.050,hE+d,4.0,'rb',**k9)
    for u,d in((uE-.014,.0195),(uE-.014,-.0195),(uE+.001,0)): rv2(u,hE+d,4.0,'rb',**k9)
# ================= lapisan dalam =================
def lp(h,off): 
    a=surf(usC,np.full(nU,h),np.zeros(nU)+off); return a
def tile(k,rep): 
    x0,y0=R[k]; w,h=SZ[k]
    return lambda p:np.stack([x0+4+(w-8)*(1-np.abs(((np.tile(np.arange(nU),len(p)//nU+1)[:len(p)]*rep/nU)%2)-1)),y0+4+(h-8)*np.clip((H+.014-p[:,1])/(H+.014-hE-.012),0,1)],1)
part('pita_kulit')
def kulituv(p): x0,y0=R['kulit']; w,h=SZ['kulit']; k=len(p)//nU; return np.stack([x0+4+(w-8)*(1-np.abs(((np.tile(np.arange(nU),k)*8/nU)%2)-1)),y0+4+(h-8)*np.repeat(np.linspace(0,1,k),nU)],1)
h0,h1=hL-.0085,hL+.0085; loft([lp(h0,-.0018),lp(h1,-.0018)],kulituv); loft([lp(h1,-.0018),lp(h1,-.0034)],kulituv); loft([lp(h1,-.0034),lp(h0,-.0034)],kulituv); loft([lp(h0,-.0034),lp(h0,-.0018)],kulituv)
part('bantalan'); q4=.0030*np.abs(np.sin(np.arange(nU)*np.pi*28/nU))**.6; hs=np.linspace(hL-.012,H-.020,7); luv=tile('linen',14)
Lh=lambda t:H-.020+.012*t
outer=[lp(h,-.0068+q4) for h in hs]; cT=lp(H-.020,-.0068+q4)
for q in(.93,.80,.60,.36): p=cen+(cT-cen)*[q,1,q]; p[:,1]=H-.020+(.0135+capd*(.80 if F==10 else .5))*(1-q**(1.9 if F==10 else 2.6)); outer.append(p)
t=cen.copy(); t[1]=H-.020+.0135+capd*(.80 if F==10 else .5); loft(outer,luv,t)
inn_=[p.copy() for p in outer]
for p in inn_: p[:]=cen+(p-cen)*[.93,1,.93]; p[:,1]-=.004
t2=t.copy(); t2[1]-=.004; loft(inn_,luv,t2,True); loft([inn_[0],outer[0]],luv)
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
    b0=np.concatenate([p[:seg,0],c[:1]]); f=np.array([(k,(k+1)%seg,seg) for k in range(seg)]); m=np.tile(-t[0],(seg+1,1)); fn=np.cross(b0[f[:,1]]-b0[f[:,0]],b0[f[:,2]]-b0[f[:,0]]); f=f[:,::-1] if (fn@-t[0]).sum()<0 else f; both(b0,m,np.tile(np.array(R['kulit'])+[30,20],(seg+1,1)).astype(float),f)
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
R['eye']=(12,Y0+100); SZ['eye']=(30,12); LH=[]; CH=[]
def tali(S0,n0,E,cen_):
    """tali kulit dari sepasang lubang di pelat ke gelang dudukan"""
    e=(E-cen_)/np.linalg.norm(E-cen_); C,_=cr([S0-n0*.002,S0+n0*.0030+(E-S0)*.10,S0+n0*.0058+(E-S0)*.55,E+e*.0022],9); t=np.gradient(C,axis=0); t/=np.linalg.norm(t,axis=1,keepdims=True)
    a=np.cross(t,n0+1e-3); a/=np.linalg.norm(a,axis=1,keepdims=True); b=np.cross(t,a); g=np.arange(7)*np.pi/3; d=a[None]*np.cos(g)[:,None,None]+b[None]*np.sin(g)[:,None,None]
    q=(C[None]+d*.0017).reshape(-1,3); m=d.reshape(-1,3); f=grid(7,9); fn=np.cross(q[f[:,1]]-q[f[:,0]],q[f[:,2]]-q[f[:,0]]); f=f[:,::-1] if (fn*m[f[:,0]]).sum()<0 else f
    both(q,m,ruv('kulit',np.full(len(q),.5),np.full(len(q),.5)),f); ball(C[-1],.0029,'kulit',7,5)
def ikat(c,rc_,hc):
    part('tali_kiri','tali_kanan'); uq=float(np.interp(np.pi/2,TH,U))
    for du,dh in((.040,.010),(-.040,.010),(.034,-.030),(-.034,-.030)):
        u,h=uq+du,min(hc+dh,H-.018); fr=u<uS; S0=surf(u,h,(2.0 if fr else 1.0)*TK); S1=surf(u+.007,h,(2.0 if fr else 1.0)*TK); n0=frame(u,h)[2]
        for Q in(S0,S1): v=Q-c; v/=np.linalg.norm(v); tali(Q,n0,c+v*rc_,c)
        LH.extend([(u,h),(u+.007,h),(-u,h),(-u-.007,h)])
part('hiasan_kiri','hiasan_kanan')
if F==1:
    c,t,o,r=horn([(.078,-.052),(.120,-.066),(.166,-.040),(.194,.020),(.197,.080),(.172,.136),(.130,.168),(.098,.178)],[(0,.0265),(.3,.0275),(.7,.0245),(1,.0200)],'snake',46,18,False); collar(c[4],t[4],o[4],r[4]+.001,rt=.0055); snake_head(c[-1],t[-1],o[-1],r[-1]); ikat(c[4],r[4]+.004,H-.052)
if F in(2,3):
    c,t,o,r=horn([(.076,-.050),(.108,-.034),(.143,.008),(.162,.060),(.165,.112),(.150,.164),(.119,.207),(.088 if F==2 else .072,.233 if F==2 else .238)],[(0,.0255),(.25,.0235),(.6,.0165),(.85,.0092),(1,.0050 if F==2 else .0016)],'horn'); collar(c[3],t[3],o[3],r[3]+.0012,rt=.0056,wd=1.7)
    if F==2: ball(c[-1]+t[-1]*.011,.0145,'gold',20,14)
    fin(c,r,.20,.90,[(0,-52),(.5,5),(1,72)],[(0,.054),(.3,.064),(.75,.060),(1,.046)],11,['finB','finW']); ikat(c[3],r[3]+.004,H-.044)
if F==4:
    c,t,o,r=horn([(.034,-.004),(.050,.022),(.078,.078),(.086,.128),(.066,.186),(.035,.242),(.022,.300),(.033,.380)],[(0,.0225),(.35,.0190),(.7,.0125),(.9,.0065),(1,.0014)],'horn',46)
    fin(c,r,.10,.86,[(0,-8),(.45,12),(1,48)],[(0,.100),(.2,.104),(.45,.078),(.7,.050),(1,.006)],10,['finW'],sc=1,dep=.10,pl=.0045,nt=6)
    part('dudukan'); g=np.arange(41)*2*np.pi/40; prof=[(1.0,.004),(1.10,.006),(1.10,.011),(1.0,.013),(1.0,.021),(1.10,.023),(1.10,.028),(.96,.030),(0,.031)]
    p=np.array([[(.052*a*np.cos(q),H+h,cen[2]-.004-.032*a*np.sin(q)) for q in g] for a,h in prof]).reshape(-1,3); f=grid(9,41); n=smooth_n(p,f)
    if (n*(p-[0,H,cen[2]])).sum()<0: f=f[:,::-1]; n=-n
    add(p,n,ruv('gold',np.tile(g/2/np.pi,9),np.repeat(np.linspace(0,1,9),41)),f)
    part('tali_kiri','tali_kanan')
    for a in(35,145):
        for da in(-5,5):
            q=np.radians(a+da); E=np.array([.0572*np.cos(q),H+.0255,cen[2]-.004-.0352*np.sin(q)]); S0=np.array([.074*np.cos(q),0,cen[2]-.004-.062*np.sin(q)]); S0[1]=bs+capd*(1-.75**2.4)+.0004; tali(S0,np.array([0,1.,0]),E,np.array([0,H+.0255,cen[2]-.004])); CH.extend([(S0[0],S0[2]),(-S0[0],S0[2])])
if F==5: c,t,o,r=horn([(.076,-.054),(.106,-.044),(.125,.004),(.122,.056),(.092,.112),(.064,.160),(.055,.202),(.068,.250)],[(0,.0265),(.35,.0225),(.7,.0140),(.9,.0070),(1,.0014)],'horn',44); collar(c[3],t[3],o[3],r[3]+.0006,'horn',rt=.0042,wd=1.6); ikat(c[3],r[3]+.0036,H-.046)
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
steel=np.array([.235,.240,.252] if F<8 else [.40,.406,.418],np.float32); light=np.array([.50,.505,.515],np.float32); gold=np.array([.87,.60,.22],np.float32)
base=np.zeros((T,T,3),np.float32)+steel; rough=np.full((T,T),.36,np.float32); met=np.ones((T,T),np.float32); aom=np.ones((T,T),np.float32)
X0,Yb=R['brass']; tr=np.s_[Yb-8:Yb+HP,0:int(12+2*UB*M+8)]
base[tr]=gold if F in(6,8,9) else light; rough[tr]=.24 if F in(6,8,9) else .29
def rc(k,pad=0): x,y=R[k]; w,h=SZ[k]; return np.s_[max(y-pad,0):min(y+h+pad,T),max(x-pad,0):min(x+w+pad,T)]
x,y=R['rb']; base[y-4:y+84,x-4:x+84]=gold; rough[y-4:y+84,x-4:x+84]=.22
occ=np.zeros((T,T),np.float32)
allov=U_([g for g,*_ in ov1+trims]); sl=U_(slit)
mS=ras(allov.union(sl),'steel'); occ=np.maximum(occ,np.clip(near(mS,6)*1.5,0,1)*.98*(1-mS/255.)+mS/255.*.45)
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
inn2=inn; base[inn2]=(.040,.038,.037); met[inn2]=.5; rough[inn2]=.70; aom[inn2]=np.linspace(.18,.50,100)[:,None]
for k_,c_ in(('linen',(.52,.44,.31)),('kulit',(.115,.055,.028))):
    q_=rc(k_,3); base[q_]=np.array(c_)*(1+.05*cloud[q_]+.05*fine[q_])[...,None]; met[q_]=0; rough[q_]=.88 if k_=='linen' else .60; aom[q_]=.9; hgt[q_]=fine[q_]*(.35 if k_=='linen' else .22)
(x,y),(w,h)=R['linen'],SZ['linen']; hgt[y:y+h,x:x+w]+=.5*np.sin(np.arange(w)*2.1)[None]+.5*np.sin(np.arange(h)*2.1)[:,None]
for k_ in(x+4,x+w-5): base[y:y+h,k_-2:k_+3]*=.55
(x,y),(w,h)=R['kulit'],SZ['kulit']
for yy_ in(y+12,y+h-13): base[yy_-1:yy_+2,x:x+w][:,(np.arange(w)//5)%2==0]=(.42,.34,.22)
def lubang(x,y,rad):
    x,y=int(round(x)),int(round(y)); q=int(rad*2)+2; xa,xb,ya,yb=max(x-q,0),min(x+q,T),max(y-q,0),min(y+q,T)
    if xb<=xa or yb<=ya: return
    Y_,X_=np.mgrid[ya:yb,xa:xb]; k=np.clip(rad+.5-np.hypot(X_-x,Y_-y),0,1)[...,None]; q=np.s_[ya:yb,xa:xb]; base[q]=base[q]*(1-k)+.006*k; met[q]*=1-k[...,0]; rough[q]=rough[q]*(1-k[...,0])+.95*k[...,0]; aom[q]*=1-.8*k[...,0]
for u,h,_,rd in RV+[(u,h,0,.0042) for u,h in LH]:
    for k_ in('steel','brass'):
        if k_=='brass' and abs(u)>UB-.004: continue
        for uu in({u,u-P} if u>P/2-.02 else {u}): lubang(*uv_sheet(k_,uu,h),rd*.52*M)
for x_,z_ in CH: lubang(R['cap'][0]+(x_+.117)*M*.93,R['cap'][1]+(z_+.125)*M*.93,.0022*M)
ms=np.s_[iy+97:iy+108,ix+50:ix+90]; base[ms]=(.16,.018,.016); rough[ms]=.45; met[ms]=0; aom[ms]=.8
gx=cv2.Sobel(hgt.astype(np.float32),cv2.CV_32F,1,0,ksize=3)/8; gy=cv2.Sobel(hgt.astype(np.float32),cv2.CV_32F,0,1,ksize=3)/8
N=np.stack([-gx*.16*1.6,gy*.16*1.6,np.ones_like(gx)],-1); N/=np.linalg.norm(N,axis=-1,keepdims=True)
srgb=lambda c:np.where(c<=.0031308,c*12.92,1.055*np.clip(c,1e-6,1)**(1/2.4)-.055); u8=lambda a:np.clip(a*255+.5,0,255).astype(np.uint8)
ims=[u8(srgb(np.clip(base,0,1))),u8(np.stack([aom,np.clip(rough,.08,1),met],-1)),u8(N*.5+.5)]
J=[cv2.imencode('.jpg',i[...,::-1],[cv2.IMWRITE_JPEG_QUALITY,q,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444])[1].tobytes() for i,q in zip(ims,(91,89,92))]
if len(sys.argv)>2: cv2.imwrite(f'atlas{F}.jpg',cv2.resize(ims[0][...,::-1],(1024,1024),interpolation=cv2.INTER_AREA))
# ================= GLB =================
NM={1:'ular_emas',2:'tanduk_bola_emas',3:'tanduk_bersirip',4:'tanduk_kipas_putih',5:'tanduk_lengkung',6:'salib_emas',7:'salib_baja'}
name={10:'helm_kerucut',8:'helm_salib_kuningan',9:'helm_lubang_napas'}.get(F) or f'helm_f{F}_{NM[F]}'
Z=(0,0,0)
# nama: (geseran saat dibongkar dalam meter, tahap, mulai, selesai)
CF={'tali_kanan':((-.12,.03,0),0,0,.5),'tali_kiri':((.12,.03,0),0,0,.5),'hiasan_kanan':((-.15,.13,0),0,.35,1),'hiasan_kiri':((.15,.13,0),0,.35,1),'gelungan':((0,.21,0),0,.35,1),'dudukan':((0,.27,0),0,.35,1),
 'paku_list':((0,0,.31),1,0,.6),'strip_tegak':((0,0,.36),1,.3,1),'bingkai_mata':((0,0,.30),1,.4,1),'salib':((0,0,.30),1,.4,1),'strip_samping':((0,.05,.24),1,.4,1),
 'paku_penguat':((0,-.08,.25),2,0,.6),'pelat_penguat':((0,-.08,.24),2,.4,1),
 'paku_tutup':((0,.12,0),3,0,.6),'bibir_kuningan':((0,.20,0),3,0,.7),'tutup':((0,.14,0),3,.4,1),
 'paku_samping':(Z,4,0,.45),'paku_lapisan':(Z,4,0,.45),'paku_sabuk_depan':((0,0,.16),4,0,.45),'muka_bawah':((0,-.08,.16),4,.3,.8),'muka_atas':((0,.04,.16),4,.5,1),
 'paku_sabuk_belakang':((0,0,-.16),5,0,.45),'belakang_bawah':((0,-.08,-.16),5,.3,.8),'belakang_atas':((0,.04,-.16),5,.5,1),
 'pita_kulit':((0,-.075,0),6,0,1),'bantalan':((0,.01,0),6,0,1)}
if F==4: CF['hiasan_kanan']=((-.10,.27,0),0,.35,1); CF['hiasan_kiri']=((.10,.27,0),0,.35,1); CF['tali_kanan']=((-.10,.10,0),0,0,.5); CF['tali_kiri']=((.10,.10,0),0,0,.5)
if F in(1,4): CF['tutup']=((0,.12,0),3,.4,1)
mn=min(np.concatenate(PT[k]['p'])[:,1].min() for k in PT); ch=[];acc=[];mesh=[];nodes=[];tot=0;lo,hi=[],[]; bad=0
def ac(b,ct,n,ty,**k): acc.append({'bufferView':b,'componentType':ct,'count':n,'type':ty,**k}); return len(acc)-1
mm=lambda p:dict(min=[float(v) for v in p.min(0)],max=[float(v) for v in p.max(0)])
tg=[]
for nme in CF:
    if nme not in PT: continue
    q=PT[nme]; p=np.concatenate(q['p']);n=np.concatenate(q['n']);w=np.concatenate(q['w']);f=np.concatenate(q['f']);d=np.concatenate(q['d']).astype(np.float32); p[:,1]-=mn
    n=n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9); n[np.linalg.norm(n,axis=1)<.5]=[0,1,0]
    fn=np.cross(p[f[:,1]]-p[f[:,0]],p[f[:,2]]-p[f[:,0]]); ok=np.linalg.norm(fn,axis=1)>1e-12; f=f[ok];fn=fn[ok]; b_=((fn*n[f].mean(1)).sum(1)<0).sum(); bad+=b_
    if b_>5: print('  terbalik',nme,b_,len(f))
    assert len(p)<65535 and w.min()>=0 and w.max()<=1,(nme,w.min(),w.max()); p4=p.astype('<f4'); i0=len(ch)
    ch+=[p4.tobytes(),n.astype('<f4').tobytes(),w.astype('<f4').tobytes(),f.astype('<u2').tobytes()]; tg+=[34962]*3+[34963]
    pr={'attributes':{'POSITION':ac(i0,5126,len(p),'VEC3',**mm(p4)),'NORMAL':ac(i0+1,5126,len(p),'VEC3'),'TEXCOORD_0':ac(i0+2,5126,len(p),'VEC2')},'indices':ac(i0+3,5123,f.size,'SCALAR'),'material':0}
    me={'name':nme,'primitives':[pr]}; g_,th,m0,m1=CF[nme]; ex={'geser':list(g_),'tahap':th,'mulai':m0,'selesai':m1}
    if np.abs(d).max()>0: ch.append(d.astype('<f4').tobytes()); tg.append(34962); pr['targets']=[{'POSITION':ac(i0+4,5126,len(p),'VEC3',**mm(d))}]; me['weights']=[0]; me['extras']={'targetNames':['lepas']}
    nodes.append({'mesh':len(mesh),'name':nme,'extras':ex}); mesh.append(me); tot+=len(f); lo.append(p.min(0));hi.append(p.max(0))
print({k:sum(len(x) for x in PT[k]['f']) for k in PT},'terbalik',bad)
ng=len(ch); ch+=J; bv=[];bb=b''
for i,c in enumerate(ch):
    e={'buffer':0,'byteOffset':len(bb),'byteLength':len(c)}
    if i<ng: e['target']=tg[i]
    bv.append(e); bb+=c+b'\0'*(-len(c)%4)
g={'asset':{'version':'2.0','generator':'assemble.py'},'scene':0,'scenes':[{'nodes':[len(nodes)]}],'nodes':nodes+[{'name':name,'children':list(range(len(nodes)))}],'meshes':mesh,
 'materials':[{'name':'helm','pbrMetallicRoughness':{'baseColorTexture':{'index':0},'metallicRoughnessTexture':{'index':1}},'occlusionTexture':{'index':1},'normalTexture':{'index':2}}],
 'textures':[{'source':i,'sampler':0} for i in range(3)],'samplers':[{'magFilter':9729,'minFilter':9987,'wrapS':33071,'wrapT':33071}],
 'images':[{'bufferView':ng+i,'mimeType':'image/jpeg','name':q} for i,q in enumerate(('warna','ao_kasar_logam','normal'))],'accessors':acc,'bufferViews':bv,'buffers':[{'byteLength':len(bb)}]}
js=json.dumps(g,separators=(',',':')).encode(); js+=b' '*(-len(js)%4)
open(f'out3/{name}.glb','wb').write(struct.pack('<III',0x46546C67,2,28+len(js)+len(bb))+struct.pack('<II',len(js),0x4E4F534A)+js+struct.pack('<II',len(bb),0x004E4942)+bb)
print(name,'total',tot,'KB',(len(js)+len(bb))//1024,'dim',(np.max(hi,0)-np.min(lo,0)).round(3))
