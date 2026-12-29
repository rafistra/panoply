import numpy as np,cv2
from PIL import Image
def derau(h,w,s,sd,ok=6,p=.55):
    q=np.random.default_rng(sd);o=np.zeros((h,w),np.float32);A=1.
    for _ in range(ok):
        if s<1.5:break
        o+=A*cv2.resize(q.random((int(h/s)+3,int(w/s)+3)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC);A*=p;s/=2
    return (np.argsort(np.argsort(o.ravel()))/(o.size-1)).reshape(h,w).astype(np.float32)
hl=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def serat(h,w,n,sd):
    q=np.random.default_rng(sd);M=np.zeros((h,w),np.float32)
    for _ in range(n):
        c=q.uniform(0,[w,h]);a=q.uniform(0,np.pi);L=q.uniform(6,26);b=q.normal(0,.5);t=np.linspace(-.5,.5,7);P=np.c_[c[0]+np.cos(a+b*t)*t*L,c[1]+np.sin(a+b*t)*t*L]
        cv2.polylines(M,[np.round(P*16).astype(np.int32)],False,float(q.uniform(.3,1)),1,cv2.LINE_AA,4)
    return M
# lembar dasar untuk panel dan label
h,w=800,1280;n=derau(h,w,260,1);m=derau(h,w,26,2);g=np.random.default_rng(3).normal(0,1,(h,w));g=cv2.GaussianBlur(g.astype(np.float32),(0,0),.7);s=serat(h,w,2600,4);B=np.array([233,217,176],np.float32)
I=B*(1-.075*hl(.45,1,n)[...,None])*(1-.035*hl(.5,1,m)[...,None])*(1+.012*g[...,None]);I=I*(1-.07*s[...,None]*np.array([.8,1,1.3]));I=I*(1-.05*hl(.8,1,derau(h,w,90,5))[...,None]*np.array([.4,.9,1.6]))
Image.fromarray(np.clip(I,0,255).astype(np.uint8)).save('u/paper.webp',quality=80,method=6)
def lusuh(nm,w,h,k,lx,ly,sd,kuat=1.):
    W,H=int(w*k),int(h*k);q=np.random.default_rng(sd);X,Y=np.meshgrid(np.arange(W)/k,np.arange(H)/k);n1=derau(H,W,330*k,sd+1);n2=derau(H,W,60*k,sd+2);n3=derau(H,W,9*k,sd+3);sr=serat(H,W,int(W*H/520),sd+4)
    D=np.zeros((H,W),np.float32)
    # tepi: gelap tidak rata
    e=np.minimum(np.minimum(X,w-X),np.minimum(Y,h-Y))+(n2-.5)*26+(n1-.5)*34;D+=.27*np.exp(-np.maximum(e,0)/11)+.075*np.exp(-np.maximum(e,0)/60)
    D+=.10*hl(.55,1,n1)*(.6+.8*n3)+.05*hl(.5,1,n2)+.10*sr
    # noda air: tepi lebih gelap
    for _ in range(4 if w>600 else 3):
        c=q.uniform([0,.1*h],[w,.95*h]);r=q.uniform(46,130);d=np.hypot(X-c[0],(Y-c[1])*q.uniform(.8,1.3))+(n1-.5)*r*1.0+(n2-.5)*r*.35;D+=.045*hl(r,r-8,d)+.12*np.exp(-((d-r)/2.6)**2)*(.45+.8*n3)
    # bintik
    for _ in range(int(w*h/9000)):
        c=q.uniform(0,[w,h]);r=q.uniform(.8,3.2);x0,x1,y0,y1=[int(v*k) for v in(c[0]-9,c[0]+9,c[1]-9,c[1]+9)];x0,y0=max(x0,0),max(y0,0);d=np.hypot(X[y0:y1,x0:x1]-c[0],Y[y0:y1,x0:x1]-c[1]);D[y0:y1,x0:x1]+=q.uniform(.12,.4)*np.exp(-(d/r)**2)
    L=np.zeros((H,W),np.float32);S=np.zeros((H,W),np.float32)
    def lipat(a,p,nn):   # a: jarak bertanda ke garis lipatan
        a=a+(nn-.5)*2.2;global_=1
        return .30*np.exp(-(a/.8)**2)*(.35+.9*n3),.55*np.exp(-((a-1.4)/1.5)**2)*hl(.35,.8,n3)+.16*np.exp(-np.maximum(a,0)/18)*(a>0),.11*np.exp(-np.maximum(-a,0)/26)*(a<=0)
    for i,x in enumerate(lx):
        d,l,s_=lipat((X-x)*(1 if i%2 else -1),0,n2);D+=d+s_;L+=l
    for i,y in enumerate(ly):
        d,l,s_=lipat((Y-y)*(1 if i%2 else -1),0,n2);D+=d+s_;L+=l
    for x in lx:
        for y in ly:r=np.hypot(X-x,Y-y)+(n3-.5)*9;L+=.75*np.exp(-(r/6.5)**2)
    # kerut kecil
    for _ in range(12 if w>600 else 7):
        c=q.uniform(0,[w,h]);a=q.uniform(0,np.pi);l=q.uniform(40,150);u=(X-c[0])*np.cos(a)+(Y-c[1])*np.sin(a);v=-(X-c[0])*np.sin(a)+(Y-c[1])*np.cos(a)+(n1-.5)*50;t=np.clip(1-(u/l)**2,0,1);D+=.13*np.exp(-(v/1.1)**2)*t;L+=.20*np.exp(-((v-2)/1.6)**2)*t
    D=np.clip(D*kuat,0,.8);L=np.clip(L*kuat,0,.75);cD=np.array([84,54,26],np.float32);cL=np.array([250,240,212],np.float32)
    A=1-(1-D)*(1-L);C=(cL*L[...,None]+cD*(D*(1-L))[...,None])/np.maximum(A,1e-3)[...,None]
    Image.fromarray(np.dstack([C,A*255]).clip(0,255).astype(np.uint8),'RGBA').save(f'u/{nm}.webp',quality=72,alpha_quality=82,method=6)
lusuh('worn_map',1280,800,1.25,[342,684,1026],[400],11,.9)
lusuh('worn_book',1280,800,1.25,[],[],23,.85)
lusuh('worn_map_mobile',390,844,2,[],[281,562],31,.9)
lusuh('worn_book_mobile',390,844,2,[],[],47,.8)
