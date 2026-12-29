"""perisai layang-layang dan tombak (ruang lokal). Perisai: titik nol di tengah umbo, X kiri pemakai, Y atas, Z keluar"""
from helpers import *
W_,H_,YT,RC,TK=.56,1.10,.270,.50,.0095     # lebar, tinggi, puncak di atas umbo, jari-jari lengkung, tebal papan
def leb(y): y=np.asarray(y,float); s=np.clip(-y/(H_-YT),0,1); return np.where(y>=0,W_/2*np.sqrt(np.clip(1-np.abs(y/YT)**2.1,0,1)),W_/2*(1-s)**.74*(1+.56*s))
def lk(x): return -(RC-np.sqrt(np.maximum(RC**2-np.asarray(x,float)**2,0)))
def buat(k,xa,ya,da,ra,gx,gy,dg):
    """xa,ya,da,ra: letak lengan bawah di perisai (x, y, jarak poros lengan di belakang muka, jari-jari lengan); gx,gy,dg: titik genggam"""
    v=np.concatenate([YT*np.cos(np.linspace(0,np.pi/2,20)),-(H_-YT)*np.concatenate([np.linspace(0,.92,32)[1:],1-.08*np.linspace(1,0,9)[1:]**1.6])]); q=np.linspace(-1,1,33); w=np.maximum(leb(v),.0012); X=w[:,None]*q; Y=np.repeat(v[:,None],33,1); arah=lambda m,s:m if m[1][:,2].sum()*s>0 else (m[0],-m[1],m[2][:,::-1]); uv=np.stack([X/W_+.5,(YT-Y)/H_],-1).reshape(-1,2)
    k.tambah('perisai__muka',arah(kisi(np.stack([X,Y,lk(X)],-1)),1)+(uv,)); k.tambah('perisai__papan',arah(kisi(np.stack([X,Y,lk(X)-TK],-1)),-1)+(uv,))
    L=np.concatenate([np.stack([X[:,-1],Y[:,-1]],1),np.stack([X[::-1,0],Y[::-1,0]],1)]); L=L[np.r_[True,np.linalg.norm(np.diff(L,axis=0),axis=1)>1e-5]]; s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.r_[L,L[:1]],axis=0),axis=1))]; n=170; t=np.linspace(0,s[-1],n,endpoint=False); L=np.stack([np.interp(t,s,np.r_[L[:,i],L[0,i]]) for i in(0,1)],1)
    tn=u_(np.roll(L,-1,0)-np.roll(L,1,0)); no=np.stack([tn[:,1],-tn[:,0]],1); no*=np.sign((no*(L-[0,-.1])).sum(1))[:,None]; pr=np.array([[-.0135,.0004],[-.0130,.0019],[-.002,.0022],[.0032,.0004],[.0040,-TK/2],[.0032,-TK-.0004],[-.002,-TK-.0022],[-.0130,-TK-.0019],[-.0135,-TK-.0004]])
    S=np.stack([np.stack([L[:,0]+no[:,0]*a,L[:,1]+no[:,1]*a,lk(L[:,0]+no[:,0]*min(a,0))+b],1) for a,b in pr],1); S=np.concatenate([S,S[:1]]); m=kisi(S); c=np.repeat(np.concatenate([np.c_[L,lk(L[:,0])-TK/2],np.c_[L[:1],lk(L[:1,0])-TK/2]]),len(pr),0); m=m if ((m[0]-c)*m[1]).sum()>0 else (m[0],-m[1],m[2][:,::-1]); k.tambah('perisai__tepi',m)
    for i in range(0,n,1):   # jahitan tepi
        a=np.r_[L[i]-no[i]*.0098,0]; b=np.r_[L[i]-no[i]*.0098+tn[i]*.0062,0]
        if L[i,1]>-.80 and i%2==0: a[2],b[2]=lk(a[0])+.0022,lk(b[0])+.0022; k.pipa('perisai__benang',np.array([a-[0,0,.0012],a+(b-a)*.3+[0,0,.0004],a+(b-a)*.7+[0,0,.0004],b-[0,0,.0012]]),.0007,False,4)
    # umbo: kubah rendah berujung runcing, bibirnya mengikuti lengkung perisai
    r=np.array([.0004,.004,.012,.024,.036,.046,.052,.056,.070,.0722]); h=np.array([.0565,.0535,.0480,.0415,.0310,.0185,.0080,.0036,.0024,.0002]); a=np.linspace(0,2*np.pi,49); RR,AA=np.meshgrid(r,a,indexing='ij'); xx=RR*np.sin(AA); hh=np.repeat(h[:,None],49,1); ik_=np.clip((RR-.040)/.014,0,1); m=kisi(np.stack([xx,RR*np.cos(AA),hh+lk(xx)*ik_],-1)); k.tambah('perisai__besi',arah(m,1))
    for t in np.arange(6)*np.pi/3+.26: x,y=.0632*np.sin(t),.0632*np.cos(t); k.bola('perisai__besi',[x,y,lk(x)+.0034],.0042,(1,1,.6),1); k.bola('perisai__besi',[x,y,lk(x)-TK-.0006],.0036,(1,1,.5),1)
    blk=lambda x:lk(x)-TK
    paku=[]
    # tali lengan bawah: melingkari lengan
    a=np.linspace(0,np.pi,30); ry=ra+.004
    def tali(x0,y0,ry,dalam,lb,bh): 
        y=y0+ry*np.cos(a)*(1+.10*np.sin(a)); z=blk(x0)-.0016-dalam*np.sin(a)**.72; p=np.stack([np.full(30,x0),y,z],1); k.tambah('perisai__tali_kulit',pita_(p,[1,0,0],.0034,lb/2))
        for s_ in(1,-1):   # ujung tali rebah di papan dan dipaku
            q=np.array([[x0,y0+s_*(ry-.002),blk(x0)-.0018],[x0,y0+s_*(ry+.034),blk(x0)-.0018]]); k.tambah('perisai__tali_kulit',pita_(np.linspace(q[0],q[1],4),[1,0,0],.0034,lb/2)); [paku.append((x0+dx,y0+s_*(ry+.020))) for dx in(-lb*.24,lb*.24)]
    tali(xa,ya,ry,da+ra+.001-TK,.034,'x'); tali(gx,gy,.058,dg-TK-.0016,.026,'x')
    # guige: tali leher, dikendurkan di balik perisai; bergesper
    s_=np.linspace(-1,1,60); xg,yg=.190,.150; x=xg*s_; y=yg-.047*(1-s_**2)**.9; z=blk(x)-.0032-.0085*(1-s_**6); p=np.stack([x,y,z],1); lb=np.stack([0*x+.0,1+0*x,0*x],1); k.tambah('perisai__tali_kulit',pita_(p,lb,.0030,.0125))
    for s in(1,-1): q=np.array([[s*xg,yg,blk(s*xg)-.0030],[s*(xg+.010),yg+.012,blk(s*(xg+.010))-.0018],[s*(xg+.022),yg+.030,blk(s*(xg+.022))-.0018]]); k.tambah('perisai__tali_kulit',pita_(Cs(range(3),q)(np.linspace(0,2,10)),[s*.4,.9,0] if 0 else [.8,-.55*s,0],.0032,.0125)); paku+= [(s*(xg+.014),yg+.019)]
    j=41; t=u_(p[j+1]-p[j-1]); gesper(k,'perisai__besi',p[j]-[0,0,.0032],[-t[2]*0,0,-1.],t,.0165,.0110,.0018)
    for x,y in paku: k.bola('perisai__besi',[x,y,lk(x)+.0006],.0048,(1,1,.42),1); k.bola('perisai__besi',[x,y,blk(x)-.0040],.0040,(1,1,.55),1)
    return k
def lukis(f,W=560,H=1100):   # motif rekaan bergaya abad ke-11: salib berlengan ombak, bulatan, dan sulur di ekor
    rng=np.random.default_rng(5); s=2; im=np.zeros((H*s,W*s,3),np.float32); im[:]=(214,196,158); BI,ME,KU=(62,84,88),(146,66,44),(196,150,70); G=(44,36,30)
    def ke(p): p=np.asarray(p,float); return np.round(np.stack([(p[:,0]/W_+.5)*W*s,(YT-p[:,1])/H_*H*s],1)*16).astype(np.int32)
    def isi(p,c): cv2.fillPoly(im,[ke(p)],c,cv2.LINE_AA,4)
    def grs(p,w,c): cv2.polylines(im,[ke(p)],False,c,int(w/W_*W*s),cv2.LINE_AA,4)
    y=np.concatenate([YT*np.cos(np.linspace(0,np.pi/2,80)),-(H_-YT)*np.linspace(0,1,200)[1:]]); w=leb(y); t=np.concatenate([np.stack([w,y],1),np.stack([-w,y],1)[::-1]]); pr=lambda a:t*[1-a/(W_/2),1]-[0,0]
    # bingkai dalam
    import shapely.geometry as sg_; dalam=lambda a:np.array(sg_.Polygon(t).buffer(-a).exterior.coords)
    isi(t,ME); isi(dalam(.034),G); isi(dalam(.037),(214,196,158))
    # salib berlengan ombak: tiap lengan melebar dan bergelombang, berujung bulat
    for i in range(4):
        a0=np.pi/4+i*np.pi/2; e,n=np.array([np.cos(a0),np.sin(a0)]),np.array([-np.sin(a0),np.cos(a0)]); u=np.linspace(.055,.205,60); mid=.015*np.sin((u-.055)/.150*2*np.pi*1.25); lw=.013+.013*(u-.055)/.15
        k_=1.
        for g_,c in((.0035,G),(0,BI)): p=np.concatenate([e*u[:,None]+n*(mid+lw+g_)[:,None],(e*u[:,None]+n*(mid-lw-g_)[:,None])[::-1]]); isi(p,c)
        c0=e*.205+n*mid[-1]; b=np.linspace(0,2*np.pi,40); [isi(c0+r*np.stack([np.cos(b),np.sin(b)],1),c) for r,c in((.0305,G),(.027,BI),(.014,KU))]
    for i in range(4): a0=i*np.pi/2; c0=np.array([np.cos(a0),np.sin(a0)])*(.155 if i!=3 else .165); b=np.linspace(0,2*np.pi,40); [isi(c0+r*np.stack([np.cos(b),np.sin(b)],1),c) for r,c in((.0235,G),(.020,ME),(.0095,(214,196,158)))]
    b=np.linspace(0,2*np.pi,90); isi(.098*np.stack([np.cos(b),np.sin(b)],1),G); isi(.094*np.stack([np.cos(b),np.sin(b)],1),KU); isi(.082*np.stack([np.cos(b),np.sin(b)],1),(214,196,158))
    # sulur di ekor
    v=np.linspace(-.245,-.665,240); am=lambda v:.052*np.clip((v+.80)/.55,0,1); xm=am(v)*np.sin((v+.245)*2*np.pi/.20); grs(np.stack([xm,v],1),.017,G); grs(np.stack([xm,v],1),.011,ME)
    for v_e in -.245-.05-.10*np.arange(4):
        x_=am(v_e)*np.sin((v_e+.245)*2*np.pi/.20); s_=np.sign(x_); sk=np.clip((v_e+.80)/.50,.42,1); c0=np.array([-s_*.012*sk,v_e+.004]); v0=v_e-.044; p0=np.array([am(v0)*np.sin((v0+.245)*2*np.pi/.20),v0]); d=p0-c0; q=np.linspace(0,1,60); th=np.arctan2(d[1],d[0])-s_*q*5.6; r0=np.linalg.norm(d); rr=r0*(1-q)**1.2*.55+r0*.45*(1-.72*q); p=c0+np.stack([rr*np.cos(th),rr*np.sin(th)],1)
        grs(p,.0125,G); grs(p,.0078,BI); b=np.linspace(0,2*np.pi,24); isi(p[-1]+.0095*np.stack([np.cos(b),np.sin(b)],1),G); isi(p[-1]+.0070*np.stack([np.cos(b),np.sin(b)],1),KU)
    grs(np.stack([xm,v],1),.011,ME)
    im2=cv2.resize(im,(W,H),interpolation=cv2.INTER_AREA); d=lambda q,a:(lambda x:x/x.std()*a)(cv2.GaussianBlur(rng.standard_normal((H,W)).astype(np.float32),(0,0),q)); im2*=(1+d(60,.05)+d(7,.022)+d(1.1,.025))[...,None]; yy,xx=np.mgrid[0:H,0:W]; im2*=(1+.014*(np.sin(xx*2.1)+np.sin(yy*2.1)))[...,None]
    ker=np.clip((d(4,1.)+.7*d(20,1.)-2.45)/.5,0,1)[...,None]*.6; im2=im2*(1-ker)+np.array([150,118,80])*ker; g=np.zeros((H,W),np.uint8)
    for _ in range(26): x0,y0=rng.uniform(0,W),rng.uniform(0,H*.8); a=rng.normal(.9,.6); l=rng.uniform(12,80); cv2.line(g,(int(x0),int(y0)),(int(x0+l*np.cos(a)),int(y0+l*np.sin(a))),int(rng.uniform(60,150)),1,cv2.LINE_AA)
    q=(g/255.)[...,None]*.7; im2=im2*(1-q)+np.array([128,100,70])*q; cv2.imwrite(f,np.clip(im2[...,::-1],0,255).astype(np.uint8),[1,82])
def tombak(k,L=2.20,g='tombak'):   # Y ke atas, titik nol di alas batang
    def uvt(ms): return [(m[0],m[1],m[2],np.stack([np.abs(np.arctan2(m[0][:,0],m[0][:,2]))/np.pi*.45+.02,m[0][:,1]/.55],1)) for m in ms]
    LB=.285; ys=L-LB; y=np.concatenate([[0,.004,.012],np.linspace(.03,ys+.055,30)]); r=np.interp(y,[0,.004,.012,.5,1.2,ys-.02,ys+.055],[.0095,.0125,.0140,.0148,.0148,.0132,.0095]); k.isi(g+'__kayu',uvt(loft(y,0,r,r,16)))
    y=np.linspace(ys-.002,ys+.085,12); r=np.interp(y,[ys-.002,ys+.06,ys+.085],[.0158,.0112,.0085]); r[0]-=.0008; k.isi(g+'__besi',loft(y,0,r,r,16)); k.isi(g+'__besi',loft(ys+np.array([0,.002,.007,.009]),0,[.0156,.0172,.0172,.0156],[.0156,.0172,.0172,.0156],16))
    y=ys+.070+np.concatenate([np.linspace(0,.17,20),.17+.045*np.linspace(0,1,8)[1:]]); s=(y-y[0])/(y[-1]-y[0]); w=.0225*np.clip(np.sin(np.pi*np.clip(s,0,1)**.62),0,1)**.85*(1-.10*s)+.0065*(1-s)**2; w[-1]=.0005; q=np.linspace(-1,1,15); z=(.0052*(1-s)**.8+.0012)[:,None]*(1-abs(q)**1.15)[None]*np.clip(w/.006,0,1)[:,None]; A=kisi(np.stack([w[:,None]*q,np.repeat(y[:,None],15,1),z],-1)); A=A if A[1][:,2].sum()>0 else (A[0],-A[1],A[2][:,::-1]); k.tambah(g+'__baja',A); k.tambah(g+'__baja',(A[0]*[1,1,-1],A[1]*[1,1,-1],A[2][:,::-1]))
    for a in(0,np.pi): k.bola(g+'__besi',[.0150*np.cos(a),ys+.022,.0150*np.sin(a)],.0030,(1,1,1),1)
    return k
if __name__=='__main__': lukis('/home/claude/zirah/page/armours/norman/shield.jpg')
