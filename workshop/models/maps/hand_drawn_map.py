# Peta gambar tangan: garis tinta goyah, arsir pantai, sapuan cat air, gunung, sungai, bukit pasir, pohon, kompas.
import json,sys,math,numpy as np,cv2,cairocffi as C
from PIL import Image
exec(open('/home/claude/rd/paper.py').read().split('# lembar dasar')[0])
K=2;INK=(.15,.10,.07);BIRU=(.10,.27,.36)
def medan(h,w,s,sd):  # medan goyangan halus, rata-rata 0
    q=np.random.default_rng(sd);return cv2.resize(cv2.GaussianBlur(q.normal(0,1,(int(h/s)+4,int(w/s)+4)).astype(np.float32),(0,0),.8),(w,h),interpolation=cv2.INTER_CUBIC)*2.2
class Peta:
    def __init__(s,n,sd):
        d=json.load(open(f'pr_{n}.json'));s.d=d;s.w,s.h=d['W'],d['H'];s.q=np.random.default_rng(sd);s.sd=sd;P=70
        s.P=P;s.gx,s.gy=[medan(s.h+2*P,s.w+2*P,a,sd+b)*c for a,b,c in((13,1,.75),(13,2,.75))];s.g2=[medan(s.h+2*P,s.w+2*P,5,sd+b)*.32 for b in(3,4)]
        s.su=C.ImageSurface(C.FORMAT_ARGB32,s.w*K,s.h*K);s.c=C.Context(s.su);s.c.scale(K,K);s.c.set_line_cap(C.LINE_CAP_ROUND);s.c.set_line_join(C.LINE_JOIN_ROUND);s.c.set_antialias(C.ANTIALIAS_BEST)
    def goyah(s,p):
        p=np.asarray(p,float);x=np.clip((p[:,0]+s.P).astype(int),0,s.w+2*s.P-1);y=np.clip((p[:,1]+s.P).astype(int),0,s.h+2*s.P-1)
        return p+np.c_[s.gx[y,x]+s.g2[0][y,x],s.gy[y,x]+s.g2[1][y,x]]
    def rapat(s,p,l=1.6,tutup=False,hal=0):
        p=np.asarray(p,float)
        if tutup:p=np.vstack([p,p[:1]])
        t=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]
        if t[-1]<1:return p
        u=np.linspace(0,t[-1],max(int(t[-1]/l),4));p=np.c_[np.interp(u,t,p[:,0]),np.interp(u,t,p[:,1])]
        if hal:
            r=int(hal*3)+1;k=np.exp(-.5*(np.arange(-r,r+1)/hal)**2);k/=k.sum();z=np.pad(p[:-1] if tutup else p,((r,r),(0,0)),mode='wrap' if tutup and len(p)>r+1 else 'edge');p=np.c_[np.convolve(z[:,0],k,'valid'),np.convolve(z[:,1],k,'valid')]
            if tutup:p=np.vstack([p,p[:1]])
        return p
    def pena(s,p,tebal=1.2,a=.9,war=INK,ujung=True,ragam=.45,putus=0):
        n=len(p)
        if n<2:return
        t=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];f=s.q.uniform(0,9,3);v=1+ragam*(.6*np.sin(t/17+f[0])+.4*np.sin(t/6.3+f[1]))*.9;tk=a*(1-.22*(.5+.5*np.sin(t/29+f[2])))
        if ujung:e=np.minimum(t,t[-1]-t);v*=np.clip(.35+e/5,0,1)
        for i in range(n-1):
            if putus and math.sin(t[i]/31+f[2]*3)>1-putus:continue
            s.c.set_source_rgba(*war,tk[i]);s.c.set_line_width(max(tebal*v[i],.25));s.c.move_to(*p[i]);s.c.line_to(*p[i+1]);s.c.stroke()
    def garis(s,p,tebal=1.,a=.85,war=INK,j=.35,l=2.2,**k):
        p=s.rapat(p,l);n=len(p);z=np.cumsum(s.q.normal(0,1,(n,2)),0);z-=np.linspace(0,1,n)[:,None]*z[-1];m=np.abs(z).max() or 1;s.pena(p+z/m*j*min(1.6,(n/8)**.5),tebal,a,war,**k)
    def isi(s,p,w):
        s.c.move_to(*p[0]);[s.c.line_to(*x) for x in p[1:]];s.c.close_path();s.c.set_source_rgba(*w);s.c.fill()
def ras(P,rings,geser=None):
    M=np.zeros((P.h*K,P.w*K),np.uint8);cv2.fillPoly(M,[np.round((r if geser is None else r+geser)*K*16).astype(np.int32) for r in rings],255,cv2.LINE_AA,4);return M.astype(np.float32)/255
def buat(n,sd,hindar,hal,gn,pusat,kom,tambah):
    P=Peta(n,sd);q=P.q;W,H=P.w*K,P.h*K;d=P.d
    R=[]
    for r in d['rings']:
        r=np.array(r);A=abs(np.dot(r[:,0],np.roll(r[:,1],1))-np.dot(r[:,1],np.roll(r[:,0],1)))/2
        if A<{'world':9,'world_mobile':3,'europe_wide':16}.get(n,6):continue
        R.append((P.goyah(P.rapat(r,1.5,True,hal if A>150 else hal*.45)),A))
    rg=[r for r,_ in R];M=ras(P,rg);ada=lambda x,y,m=0:any(a-m<x<c+m and b-m<y<e+m for a,b,c,e in hindar)
    # sapuan cat tidak persis menempel di garis tinta
    X,Y=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32));g1,g2=medan(H,W,70,sd+20)*2.2,medan(H,W,70,sd+21)*2.2
    Mc=cv2.remap(M,X+g1+2,Y+g2-2,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    laut=1-Mc;j=cv2.distanceTransform((laut>.5).astype(np.uint8),cv2.DIST_L2,5)/K;jd=cv2.distanceTransform((Mc>.5).astype(np.uint8),cv2.DIST_L2,5)/K
    n1,n2,n3,n4=[derau(H,W,a*K,sd+30+i) for i,a in enumerate((240,70,18,4.5))]
    sa=derau(H,W//6,40,sd+40);sa=cv2.resize(sa,(W,H),interpolation=cv2.INTER_CUBIC)  # arah kuas mendatar
    # kertas
    s_=serat(H,W,int(W*H/900),sd+50);B=np.array([235,219,178],np.float32);I=np.repeat(B[None,None],H,0).repeat(W,1)
    I*=(1-.06*hl(.45,1,n1)-.03*hl(.5,1,n2)-.05*s_)[...,None]
    # laut: pekat di pantai, memudar ke tengah, dengan tepi genangan dan bekas kuas
    T=(.34+.62*np.exp(-j/15)+.30*np.exp(-j/50))*(.62+.55*n2)*(.80+.34*sa)+.22*hl(.60,.66,n1*.45+n2*.4+n3*.15)*(.5+.5*n3)
    T+=.34*np.exp(-((j-1.2)/1.1)**2)+.10*(n4-.5)*(.5+T);T=np.clip(T,0,1.5)*np.clip(laut*1.0,0,1)
    I*=np.exp(-T[...,None]*np.array([.50,.185,.20]))
    # genangan: garis tepi tempat cat mengering
    e=np.abs((n1*.45+n2*.4+n3*.15)-.63);I*=np.exp(-(.10*np.exp(-(e/.006)**2)*laut)[...,None]*np.array([1.3,.7,.6]))
    # darat: oker di pantai, hijau dan cokelat berbercak
    D=(.30*np.exp(-jd/9)+.16)*(.5+.9*n2)*np.clip(Mc,0,1)+.12*np.exp(-((jd-1)/1.)**2)*Mc;I*=np.exp(-D[...,None]*np.array([.10,.34,.85]))
    hj=.36*hl(.52,.85,derau(H,W,150*K,sd+60)*.7+n3*.3)*Mc;hj*=tambah['hijau'](X/K,Y/K);I*=np.exp(-hj[...,None]*np.array([.62,.24,.70]))
    gm=np.zeros((H//4,W//4),np.float32)
    for k,v in d['gunung'].items():
        z=np.array([a[:2] for a in v])*K/4
        if len(z)>1:cv2.polylines(gm,[np.round(z).astype(np.int32)],False,1.,int(gn*K/4*1.6),cv2.LINE_AA)
        else:cv2.circle(gm,tuple(int(a) for a in z[0]),int(gn*K/4),1.,-1)
    gm=cv2.resize(cv2.GaussianBlur(gm,(0,0),gn*K/4*.7),(W,H));I*=np.exp(-(gm*Mc*(.35+.8*n3)*.55)[...,None]*np.array([.30,.52,.72]))
    # ===== tinta
    c=P.c
    # garis arah angin, digambar tangan dan memudar di darat
    cx,cy=pusat;rh=[]
    for i in range(32 if n in('world','europe_wide') else 16):
        a=i*2*math.pi/(32 if n in('world','europe_wide') else 16);m=i%4==0;r0=kom+3 if kom else 0;p=P.rapat([(cx+math.cos(a)*r0,cy+math.sin(a)*r0),(cx+math.cos(a)*1500,cy+math.sin(a)*1500)],5);p=p[(p[:,0]>-9)&(p[:,0]<P.w+9)&(p[:,1]>-9)&(p[:,1]<P.h+9)]
        if len(p)>3:P.pena(p+np.c_[np.sin(p[:,1]/37+i),np.cos(p[:,0]/41+i)]*.7,.75,.42 if m else .2,(.52,.14,.09) if m else INK,ragam=.7,putus=.12)
    # arsir pantai: goresan mendatar pendek di sisi laut
    Mx=(M>.5);lk={'world':6,'world_mobile':3.4,'europe_wide':8}.get(n,5)
    for y in np.arange(3,P.h,3.1 if n=='world' else 3.0):
        yy=min(int((y+q.normal(0,.35))*K),H-1);b=Mx[yy].astype(np.int8);x=np.flatnonzero(np.diff(b))
        for i,x0 in enumerate(x):
            ar=1 if b[x0]==1 else -1;bt=(x[i+1]-x0 if ar==1 and i+1<len(x) else x0-x[i-1] if ar==-1 and i else 999)/K
            if bt<3:continue
            L=min(q.gamma(5,lk/3.2),bt*.42);x1=x0/K+ar*.8
            P.garis([(x1,yy/K),(x1+ar*L,yy/K+q.normal(0,.35))],.62,.55,BIRU,j=.2,ragam=.3)
    # sungai
    for k,v in d['sungai'].items():
        p=P.goyah(P.rapat([a[:2] for a in v],1.6,hal=2.2));m=len(p);z=np.linspace(0,1,m);mk=np.array([Mx[min(max(int(b*K),0),H-1),min(max(int(a*K),0),W-1)] for a,b in p]);p=p+np.c_[np.sin(np.arange(m)/3.1),np.cos(np.arange(m)/2.7)]*.7
        for i in range(m-1):
            if mk[i]:c.set_source_rgba(*BIRU,.82);c.set_line_width((.45+1.15*z[i])*{'world':1,'world_mobile':.62,'europe_wide':1.5}.get(n,1.05)*(1+.25*math.sin(i/4)));c.move_to(*p[i]);c.line_to(*p[i+1]);c.stroke()
    # garis pantai, goresan kedua di sana-sini
    for r,A in R:
        P.pena(r,(1.55 if A>150 else 1.1)*(.78 if n=='world_mobile' else 1.),.93,ujung=False,ragam=.5)
        if A>400:
            z=r+np.c_[np.sin(np.arange(len(r))/9.),np.cos(np.arange(len(r))/11.)]*.8+.5;P.pena(z,.6,.5,ujung=False,putus=1.15)
    # gunung, pohon, bukit pasir: digambar dari belakang ke depan
    G=[];dekat=lambda x,y,m:any(abs(x-a)<m and abs(y-b)<m*.7 for a,b,*_ in G);darat=lambda x,y:0<x<P.w and 0<y<P.h and Mx[int(y*K),int(x*K)]
    for k,v in d['gunung'].items():
        z=np.array([a[:2] for a in v]);z=P.rapat(z,gn*1.02) if len(z)>1 else z
        for a,b in z:
            for t in range(3 if k in('hima','tian','kunlun') else 2):
                x,y=a+q.normal(0,gn*.22)+(t*gn*.6 if t else 0),b+q.normal(0,gn*.16)+(t-.5)*gn*.55
                if darat(x,y) and darat(x-gn*.4,y) and darat(x+gn*.4,y) and not ada(x,y,4):G.append((x,y,'g',gn*q.uniform(.75,1.2)))
    for jn,x0,y0,x1,y1,m,u in tambah['isi']:
        for _ in range(m*4):
            x,y=q.uniform(x0,x1),q.uniform(y0,y1)
            if darat(x,y) and darat(x-u,y) and darat(x+u,y) and not ada(x,y,6) and not dekat(x,y,u*1.9):
                G.append((x,y,jn,u*q.uniform(.85,1.15)));m-=1
                if m<=0:break
    for x,y,jn,u in sorted(G,key=lambda g:g[1]):
        if jn=='g':
            t=u*q.uniform(.85,1.15);p0,pk,p1=(x-u*.62,y),(x+q.normal(0,u*.06),y-t),(x+u*.62,y+q.normal(0,.5))
            kr=[p0,(x-u*.34,y-t*.45+q.normal(0,.5)),(x-u*.15,y-t*.62+q.normal(0,.6)),pk];kn=[pk,(x+u*.16,y-t*.66+q.normal(0,.6)),(x+u*.33,y-t*.36+q.normal(0,.6)),p1]
            P.isi(kr+kn[1:],(.89,.82,.65,.93));P.isi([pk]+kn[1:]+[(x+u*.08,y),(x+u*.02,y-t*.5)],(.52,.38,.24,.34))
            P.garis(kr,.95,.9);P.garis(kn,1.25,.92)
            for i in range(3 if u>9 else 2):
                f=.25+.25*i;a=(x+u*.16*f*2.2+.4,y-t*(1-f)*.95);P.garis([a,(a[0]+u*.06,min(a[1]+t*.42,y-.4))],.6,.62,j=.15)
        elif jn=='p':
            P.isi([(x+math.cos(a)*u*.42*(1+.12*math.sin(5*a+x)),y-u*.78+math.sin(a)*u*.44) for a in np.linspace(0,6.28,16)],(.42,.50,.30,.55));P.garis([(x+math.cos(a)*u*.42*(1+.12*math.sin(5*a+x)),y-u*.78+math.sin(a)*u*.44) for a in np.linspace(.3,6.3,16)],.7,.8,j=.15);P.garis([(x,y-u*.36),(x,y)],.8,.85,j=.1)
        elif jn=='c':
            P.isi([(x,y-u*1.25),(x+u*.36,y-u*.2),(x-u*.36,y-u*.2)],(.36,.46,.33,.6));P.garis([(x-u*.36,y-u*.2),(x,y-u*1.25),(x+u*.36,y-u*.2),(x-u*.3,y-u*.2)],.7,.8,j=.15);P.garis([(x,y-u*.2),(x,y)],.8,.85,j=.1)
        elif jn=='d':
            P.garis([(x-u,y),(x-u*.45,y-u*.30),(x,y-u*.36),(x+u*.5,y-u*.2),(x+u,y+u*.05)],.8,.6,(.42,.27,.13));P.garis([(x,y-u*.34),(x+u*.22,y-u*.14),(x+u*.2,y+u*.02)],.6,.45,(.42,.27,.13))
    # ombak kecil di laut lepas
    jl=cv2.distanceTransform((M<.5).astype(np.uint8),cv2.DIST_L2,5)/K;ob=[]
    for _ in range(4000):
        x,y=q.uniform(8,P.w-8),q.uniform(8,P.h-8)
        if jl[int(y*K),int(x*K)]>17 and not ada(x,y,8) and math.hypot(x-cx,y-cy)>(kom+26 if kom else 0) and all(abs(x-a)>46 or abs(y-b)>22 for a,b in ob):ob.append((x,y))
        if len(ob)>=tambah['ombak']:break
    for x,y in ob:
        for i in range(2):
            u=q.uniform(3.6,5);t=np.linspace(0,1,9);P.pena(np.c_[x+i*5+(t-.5)*u*3,y+i*3.4-np.abs(np.sin(t*2*np.pi))*2.1],.75,.6,BIRU)
    # kompas
    if kom:
        r=kom;lk_=lambda R_,a=0:[(cx+math.cos(t)*R_,cy+math.sin(t)*R_) for t in np.linspace(a,a+6.42,70)]
        P.isi(lk_(r*.8),(.92,.85,.69,.72));P.garis(lk_(r*.8,.4),1.2,.9,j=.9);P.garis(lk_(r*.74,2),.6,.75,j=.7)
        for i in range(32):a=i*math.pi/16;P.garis([(cx+math.cos(a)*r*.74,cy+math.sin(a)*r*.74),(cx+math.cos(a)*r*.8,cy+math.sin(a)*r*.8)],.6,.7,j=.1)
        for off,R_,rb,w1 in((math.pi/4,.70,.2,(.13,.31,.41)),(0,1.,.2,(.56,.16,.10))):
            for i in range(4):
                a=off+i*math.pi/2;t=(cx+math.cos(a)*r*R_,cy+math.sin(a)*r*R_)
                for sg in(-1,1):
                    b=(cx+math.cos(a+sg*math.pi/4)*r*rb,cy+math.sin(a+sg*math.pi/4)*r*rb);P.isi([(cx,cy),t,b],(*(w1 if sg<0 else (.91,.84,.68)),.9))
                    if sg>0:
                        for f in(.35,.55,.75):P.garis([(cx+(t[0]-cx)*f,cy+(t[1]-cy)*f),(b[0]+(t[0]-b[0])*f*.9,b[1]+(t[1]-b[1])*f*.9)],.5,.5,j=.1)
                    P.garis([(cx,cy),t],.9,.9,j=.4);P.garis([t,b,(cx,cy)],1.,.92,j=.5)
        a=lk_(4.5);P.isi(a,(.91,.84,.68,1));P.garis(a,1.1,.95,j=.3)
    if tambah.get('kapal'):(kapal if 'world' in n else kog)(P,*tambah['kapal'])
    a=np.frombuffer(P.su.get_data(),np.uint8).reshape(H,W,4).astype(np.float32);al=a[...,3:]/255*(.80+.20*n4[...,None]);rgb=a[...,2::-1]/np.maximum(a[...,3:],1)*255
    I=I*(1-al)+rgb*al;I+=np.random.default_rng(1).normal(0,1.3,(H,W,1));Image.fromarray(np.clip(I,0,255).astype(np.uint8)).save(f'u/map_{n}.webp',quality=80,method=6)
def kapal(P,x,y,u):   # perahu layar segitiga Samudra Hindia
    f=lambda *z:[(x+a*u,y+b*u) for a,b in z];g=P.garis
    lb=f((-1.05,-.18),(-.8,.12),(-.45,.28),(.35,.28),(.8,.10),(1.15,-.32),(.6,-.10),(-.4,-.06),(-1.05,-.18));P.isi(lb,(.55,.38,.22,.92));g(lb,1.3,.95,j=.4)
    for k in(.03,.13):g(f((-.85+k,.0+k),(0,.04+k),(.85-k*2,-.06+k)),.6,.65,j=.3)
    g(f((.05,-.05),(.12,-1.35)),1.5,.95)
    ly=f((-.95,-.42),(-.35,-1.0),(.62,-1.78),(.52,-1.05),(.72,-.40),(-.1,-.30),(-.95,-.42));P.isi(ly,(.93,.87,.73,.96));g(f((-1.0,-.36),(-.3,-1.04),(.66,-1.84)),1.5,.95);g(f((.62,-1.78),(.50,-1.05),(.72,-.40),(-.1,-.29),(-.95,-.42)),1.1,.9,j=.5)
    for a in((-.45,-.92,-.32,-.36),(-.05,-1.24,.12,-.33),(.32,-1.55,.44,-.36)):g(f((a[0],a[1]),((a[0]+a[2])/2+.09,(a[1]+a[3])/2),(a[2],a[3])),.6,.5)
    for k in range(3):
        t=np.linspace(0,1,24);P.pena(np.c_[x+(-1.3+.25*k+t*(2.7-.4*k))*u,y+(.33+.13*k)*u-np.abs(np.sin(t*np.pi*(5-k)))*1.7],.85,.7,BIRU)
def kog(P,x,y,u):   # kog, kapal dagang Eropa Utara: lambung tinggi, satu layar persegi
    f=lambda *z:[(x+a*u,y+b*u) for a,b in z];g=P.garis
    lb=f((-1.0,-.42),(-.72,.22),(-.5,.32),(.5,.32),(.74,.18),(1.05,-.5),(.72,-.18),(-.62,-.16),(-1.0,-.42));P.isi(lb,(.55,.38,.22,.94));g(lb,1.3,.95,j=.4)
    for k in(.0,.12,.23):g(f((-.8+k*.6,k-.04),(0,k),(.84-k*.7,k-.1)),.6,.65,j=.25)
    bl=f((-1.12,-.44),(-.62,-.34),(-.62,-.56),(-1.12,-.66),(-1.12,-.44));P.isi(bl,(.62,.45,.28,.95));g(bl,1.,.95,j=.25)
    for a in(-1.0,-.87,-.74):g(f((a,-.63),(a,-.42)),.6,.7,j=.1)
    g(f((0,-.15),(.02,-1.95)),1.5,.95);ly=f((-.62,-1.62),(.66,-1.62),(.84,-1.05),(.68,-.42),(-.56,-.42),(-.42,-1.05),(-.62,-1.62));P.isi(ly,(.93,.87,.73,.96));P.isi(f((-.2,-1.62),(.22,-1.62),(.42,-1.05),(.24,-.42),(-.16,-.42),(0,-1.05)),(.60,.20,.13,.75));g(ly,1.1,.92,j=.5);g(f((-.7,-1.64),(.74,-1.64)),1.5,.95)
    bn=f((.02,-1.95),(.42,-2.06),(.34,-1.92),(.46,-1.8),(.02,-1.78));P.isi(bn,(.60,.20,.13,.9));g(bn,.8,.9)
    for k in range(3):
        t=np.linspace(0,1,24);P.pena(np.c_[x+(-1.3+.25*k+t*(2.7-.4*k))*u,y+(.38+.15*k)*u-np.abs(np.sin(t*np.pi*(5-k)))*1.5],.85,.7,BIRU)
satu=lambda x,y:np.ones_like(x)
if 'world' in sys.argv or len(sys.argv)<2:
    buat('world',7,[(0,0,1280,72),(36,416,384,688),(0,724,1280,800),(192,210,314,430),(394,326,504,536),(794,162,904,372),(1064,264,1210,496),(922,524,1050,706)],1.9,15,(742,600),74,
     {'hijau':lambda x,y:1-.9*np.clip((y-285)/60,0,1)*np.clip((690-x)/90,0,1)-.95*np.clip((340-x)/40,0,1)*np.clip((175-y)/30,0,1),'ombak':26,'kapal':(590,652,27),
      'isi':[('c',300,80,720,175,34,9),('c',720,85,1080,170,30,9),('p',330,190,470,260,14,8),('p',905,330,1010,420,10,8),('p',840,500,900,640,8,8),('p',1040,560,1110,640,8,8),('d',290,380,400,425,7,11),('d',385,540,470,600,4,11),('d',505,395,575,440,4,11),('d',560,300,650,345,6,10),('d',850,290,940,320,5,10),('p',400,600,500,720,12,8)]})
if 'europe' in sys.argv or len(sys.argv)<2:
    buat('europe',19,[(0,0,390,150),(40,262,140,432),(240,172,356,340),(256,420,384,588),(128,366,246,528),(0,716,390,844)],2.0,12,(196,470),0,
     {'hijau':lambda x,y:1-.95*np.clip((y-500)/55,0,1),'ombak':12,'kapal':(38,236,17),
      'isi':[('c',230,160,390,300,16,9),('p',120,300,250,372,12,8),('p',250,330,390,420,12,8),('p',20,440,110,540,6,8),('d',10,600,390,712,20,13)]})

if 'baru' in sys.argv:
    nol=lambda x,y:np.ones_like(x)
    buat('world_mobile',27,[(20,110,92,190),(96,166,152,250),(238,96,300,190),(268,250,338,340),(326,128,386,236)],1.1,7.5,(214,268),30,
     {'hijau':lambda x,y:1-.9*np.clip((y-168)/20,0,1)*np.clip((200-x)/30,0,1),'ombak':8,'isi':[('c',100,70,240,108,12,5),('c',240,70,380,110,12,5),('p',285,180,320,215,5,5)]})
    buat('europe_wide',41,[(0,0,1280,72),(36,96,384,372),(0,724,1280,800),(420,120,540,260),(395,300,505,420),(520,170,640,330),(690,120,800,260),(560,300,680,420),(520,420,640,560),(930,470,1230,690)],2.4,26,(112,656),54,
     {'hijau':lambda x,y:1-.95*np.clip((y-560)/50,0,1),'ombak':14,'kapal':(212,438,34),
      'isi':[('c',900,90,1270,200,16,15),('p',620,230,900,330,14,14),('p',900,230,1200,330,12,14),('c',620,90,720,170,6,14),('d',420,650,760,715,8,20),('d',1090,560,1270,715,5,20)]})
    buat('europe_mobile',19,[(0,0,390,122),(60,190,128,300),(140,200,250,300),(180,160,260,260),(120,300,220,420),(290,330,390,500),(0,545,390,600)],1.6,11,(180,338),0,
     {'hijau':lambda x,y:1-.95*np.clip((y-400)/40,0,1),'ombak':9,'kapal':(206,470,13),
      'isi':[('c',230,130,390,190,9,8),('p',230,230,390,300,10,8),('d',20,470,280,540,12,11)]})
