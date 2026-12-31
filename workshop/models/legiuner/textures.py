# tekstur buatan sendiri: muka scutum, papan belakang, kayu. Gambar sayap dan kilat meniru ragam pada relief Trajan, warnanya perkiraan
import numpy as np,cv2,os
D='/home/claude/zirah/page/armours/legiuner/'; os.makedirs(D,exist_ok=True); rng=np.random.default_rng(125)
nz=lambda h,w,sx,sy=None:(lambda x:x/x.std())(cv2.GaussianBlur(rng.standard_normal((h,w)).astype(np.float32),(0,0),sigmaX=sx,sigmaY=sy or sx))
def simpan(f,im,q=78): open(D+f,'wb').write(cv2.imencode('.jpg',np.clip(im[...,::-1],0,255).astype(np.uint8),[1,q])[1].tobytes())
def muka(W=768,H=1088,k=2):
    w,h=W*k,H*k; cx,cy=w/2,h/2; M=np.zeros((h,w),np.float32); G=np.zeros((h,w),np.float32); pt=lambda P:[np.round(np.asarray(P,float)*16).astype(np.int32)]; isi=lambda A,P,v:cv2.fillPoly(A,pt(P),float(v),cv2.LINE_AA,4); gr=lambda A,P,t,v,c=False:cv2.polylines(A,pt(P),c,float(v),int(t*k),cv2.LINE_AA,4)
    for sx in(1,-1):
        for sy in(1,-1):
            T=lambda P,sx=sx,sy=sy:np.stack([cx+sx*np.asarray(P)[:,0]*k,cy-sy*np.asarray(P)[:,1]*k],1)
            # sayap: tulang sayap melengkung dengan lima bulu
            for i in range(5):
                t=np.linspace(0,1,22); x0,y0=66+i*30,178-i*11; L=245-i*36; a=np.radians(78-i*2+ (t**1.6)*44); m=np.cumsum(np.stack([np.cos(a),np.sin(a)],1),0)*L/22+[x0,y0]; n=np.stack([-np.sin(a),np.cos(a)],1); b=13*np.sin(np.pi*np.clip(t*.86+.12,0,1))**.7; P=np.concatenate([m+n*b[:,None],(m-n*b[:,None])[::-1]]); isi(M,T(P),1.); gr(M,T(m[2:-2]),1.6,.45)
            t=np.linspace(0,1,24); P=np.concatenate([np.stack([48+175*t,168-52*t+26*np.sin(np.pi*t)],1),np.stack([48+175*t,140-46*t+22*np.sin(np.pi*t)],1)[::-1]]); isi(M,T(P),1.); gr(M,T(np.stack([54+160*t,154-48*t+24*np.sin(np.pi*t)],1)),1.6,.45)
        # kilat mendatar dari umbo ke tepi
        T=lambda P,sx=sx:np.stack([cx+sx*np.asarray(P)[:,0]*k,cy-np.asarray(P)[:,1]*k],1); isi(M,T([(128,9),(214,30),(204,8),(292,26),(282,48),(352,0),(282,-48),(292,-26),(204,-8),(214,-30),(128,-9)]),1.); gr(M,T([(140,0),(330,0)]),1.6,.45)
    for sy in(1,-1): T=lambda P,sy=sy:np.stack([cx+np.asarray(P)[:,0]*k,cy-sy*np.asarray(P)[:,1]*k],1); isi(M,T([(-9,150),(-30,240),(-8,230),(-26,330),(-46,322),(0,430),(46,322),(26,330),(8,230),(30,240),(9,150)]),1.); gr(M,T([(0,165),(0,408)]),1.6,.45)
    for e,t in((34,5),(46,2)): cv2.rectangle(M,(e*k,e*k),(w-e*k,h-e*k),1.,t*k,cv2.LINE_AA)
    cv2.rectangle(M,(int(cx-128*k),int(cy-140*k)),(int(cx+128*k),int(cy+140*k)),1.,3*k,cv2.LINE_AA)
    M=cv2.resize(M,(W,H),interpolation=cv2.INTER_AREA)[...,None]; dasar=np.array([128,40,30.]); emas=np.array([206,166,88.]); aus=np.clip(nz(H,W,22)*.5+nz(H,W,4)*.5-1.35,0,1)[...,None]*.6; im=dasar*(1+.05*nz(H,W,60)+.03*nz(H,W,2.2))[...,None]; im=im*(1-M)+emas*(1+.04*nz(H,W,3))[...,None]*M; y,x=np.mgrid[0:H,0:W]; im=im*(1-aus)+np.array([150,118,82.])*aus; kotor=np.clip((y/H-.80)/.2,0,1)[...,None]*.22; im=im*(1-kotor)+np.array([92,74,56.])*kotor; simpan('face.jpg',im,80)
def papan(W=512,H=768):      # lapisan bilah kayu tipis mendatar dan tegak, dari sisi belakang
    im=np.zeros((H,W,3),np.float32); b=W//9
    for i in range(10): c=np.array([164,128,86.])*(1+.07*rng.standard_normal()); sl=np.s_[:,i*b:(i+1)*b]; s=im[sl].shape; im[sl]=c*(1+.05*nz(s[0],s[1],2.,60)+.03*nz(s[0],s[1],1.,14))[...,None]; im[:,i*b:i*b+2]*=.62
    simpan('back.jpg',im)
def kayu(S=512): simpan('wood.jpg',np.array([158,120,78.])*(1+.07*nz(S,S,3,90)+.05*nz(S,S,1.2,40)+.03*nz(S,S,40))[...,None])
muka(); papan(); kayu(); print({f:os.path.getsize(D+f)//1024 for f in os.listdir(D)})
