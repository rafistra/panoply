# tekstur buatan sendiri: lembar timah berkerut, manset segitiga, kain cawat, ujung cawat
import numpy as np,cv2,os,sys
D='/home/claude/zirah/page/armours/nias1895/'; os.makedirs(D,exist_ok=True); rng=np.random.default_rng(18)
nz=lambda h,w,sx,sy=None:(lambda x:x/x.std())(cv2.GaussianBlur(np.pad(rng.standard_normal((h,w)).astype(np.float32),int(4*max(sx,sy or sx))+1,mode='wrap'),(0,0),sigmaX=sx,sigmaY=sy or sx)[tuple(slice(int(4*max(sx,sy or sx))+1,-int(4*max(sx,sy or sx))-1) for _ in(0,1))])
tulis=lambda f,im,q:open(D+f,'wb').write(cv2.imencode('.jpg',im,[1,q])[1].tobytes()); simpan=lambda f,im,q=80:tulis(f,np.clip(im[...,::-1],0,255).astype(np.uint8),q)
def normal(f,h,k,q=80): gx=(np.roll(h,-1,1)-np.roll(h,1,1))*k; gy=(np.roll(h,-1,0)-np.roll(h,1,0))*k; n=np.stack([-gx,gy,np.ones_like(h)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); tulis(f,np.clip((n*.5+.5)*255,0,255).astype(np.uint8)[...,::-1],q)
tn=lambda S,p=4:.86+.16*(np.indices((S,S)).sum(0)//(p//2)%2)
def timah(S=1024):      # empat panel berdampingan; kerutan lembar tipis dan lipatan melintang yang tidak rata
    h=np.abs(nz(S,S,9))*-.9+np.abs(nz(S,S,22))*-.8; y=np.arange(S); 
    for p in range(4):
        x0,x1=p*S//4,(p+1)*S//4
        for y0 in (np.arange(14)+rng.uniform(-.3,.3,14))*S/14: g=y0+3*np.sin(np.linspace(0,5,x1-x0)+p); d=(y[:,None]-g[None]+S/2)%S-S/2; h[:,x0:x1]-=1.5*np.exp(-(d/2.2)**2)
    h=cv2.GaussianBlur(h,(0,0),1.2); c=np.clip(-h-1.6,0,1.6)[...,None]; im=np.broadcast_to(np.array([196,194,186.]),(S,S,3))*(1+.05*nz(S,S,60)+.025*nz(S,S,1.5))[...,None]; im=im*(1-.34*c)+np.array([70,62,52.])*.34*c; kr=np.clip(nz(S,S,40)*.6+nz(S,S,6)*.4-1.2,0,1)[...,None]*.4; im=im*(1-kr)+np.array([128,112,90.])*kr; simpan('tin.jpg',im,80); normal('tin_n.jpg',h,.9)
def manset(S=256):      # u berulang tiap satu segitiga, v dari lengan ke pergelangan
    k=4; L=S*k; im=np.zeros((L,L,3),np.uint8); im[:]=(38,35,42); M,K_=(150,44,34),(204,164,84); q=lambda P,c:cv2.fillPoly(im,[np.int32(np.array(P)*L)],c,cv2.LINE_AA)
    q([(0,.80),(.5,.22),(1,.80)],K_); q([(.13,.76),(.5,.33),(.87,.76)],M); q([(.30,.74),(.5,.50),(.70,.74)],(38,35,42)); [cv2.rectangle(im,(0,int(a*L)),(L,int(b*L)),c,-1) for a,b,c in((.04,.09,K_),(.12,.16,M),(.84,.88,M),(.91,.96,K_))]; im=cv2.resize(im,(S,S),interpolation=cv2.INTER_AREA)*tn(S)[...,None]*(1+.04*nz(S,S,2))[...,None]; simpan('cuff.jpg',im,82)
def cawat(S=512):
    y,x=np.mgrid[:S,:S]/S; im=np.broadcast_to(np.array([92,40,30.]),(S,S,3)).copy(); 
    for c,w,k in((.12,.020,(196,158,92)),(.20,.008,(196,158,92)),(.52,.05,(36,30,34)),(.80,.012,(196,158,92))): im[np.abs(y-c)<w]=k
    im*=(tn(S)*(1+.05*nz(S,S,2)+.05*nz(S,S,50)))[...,None]; simpan('loincloth.jpg',im,80)
def ujung(W=512,H=1280):      # ujung cawat: dasar gelap dengan deret motif pucat, garis merah tegak
    im=np.zeros((H*2,W*2,3),np.uint8); im[:]=(44,32,34); P=(206,190,156); M=(128,42,32); w,h=W*2,H*2
    for x,b in((.05,.016),(.95,.016),(.30,.010),(.70,.010),(.13,.030),(.87,.030)): cv2.rectangle(im,(int((x-b)*w),0),(int((x+b)*w),h),M,-1)
    for j in range(15):
        y=(j+.5)/15*h; s_=h/15*.40
        for x,k in((.5,1.),(.215,.55),(.785,.55)): cx=x*w; q=s_*k; [cv2.fillPoly(im,[np.int32(np.array([[cx,y-q*a],[cx+q*a,y],[cx,y+q*a],[cx-q*a,y]]))],c,cv2.LINE_AA) for a,c in((1.,P),(.70,(44,32,34)),(.42,P),(.18,M))]; [cv2.fillPoly(im,[np.int32(np.array([[cx+sx*q*1.05,y],[cx+sx*q*1.5,y-q*.42],[cx+sx*q*1.5,y+q*.42]]))],P,cv2.LINE_AA) for sx in(1,-1)] if k==1. else None
    for y in(.90,.93,.96): cv2.rectangle(im,(0,int(y*h)),(w,int((y+.010)*h)),P if y!=.93 else M,-1)
    im=cv2.resize(im,(W,H),interpolation=cv2.INTER_AREA).astype(float); im=cv2.GaussianBlur(im,(0,0),sigmaX=.5,sigmaY=1.8); t=.84+.18*(np.indices((H,W)).sum(0)//2%2); simpan('panel.jpg',im*(t*(1+.05*nz(H,W,2)+.04*nz(H,W,40)))[...,None],78)
T=dict(timah=timah,manset=manset,cawat=cawat,ujung=ujung)
if __name__=='__main__':
    for n in sys.argv[1:] or T: T[n]()
    print({f:os.path.getsize(D+f)//1024 for f in sorted(os.listdir(D))})
