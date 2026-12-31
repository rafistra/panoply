# tekstur buatan sendiri: celana bergaris, ujung selempang, ikat kepala kotak, anyaman rotan perisai
import numpy as np,cv2,os
D='/home/claude/zirah/page/armours/bugis/'; os.makedirs(D,exist_ok=True); rng=np.random.default_rng(16)
nz=lambda h,w,s:(lambda x:x/x.std())(cv2.GaussianBlur(np.tile(rng.standard_normal((h,w)).astype(np.float32),(3,3)),(0,0),s)[h:2*h,w:2*w])
tulis=lambda f,im,q:open(D+f,'wb').write(cv2.imencode('.jpg',im,[1,q])[1].tobytes()); simpan=lambda f,im,q=80:tulis(f,np.clip(im[...,::-1],0,255).astype(np.uint8),q); kain=lambda h,w:(.86+.16*(np.indices((h,w)).sum(0)//2%2))*(1+.05*nz(h,w,2)+.05*nz(h,w,50))
def normal(f,h,k,q=80): gx=np.gradient(h,axis=1)*2*k; gy=np.gradient(h,axis=0)*2*k; n=np.stack([-gx,gy,np.ones_like(h)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); tulis(f,np.clip((n*.5+.5)*255,0,255).astype(np.uint8)[...,::-1],q)
def celana(S=512):
    x=np.arange(S)/S*4%1; w=np.array([[222,206,170],[142,40,46],[222,206,170],[46,62,104]],float); i=np.select([x<.40,x<.62,x<.80],[0,1,2],3); simpan('breeches.jpg',np.broadcast_to(w[i],(S,S,3))*kain(S,S)[...,None])
def selempang(W=384,H=1536):
    im=np.broadcast_to(np.array([196,148,48.]),(H,W,3)).copy(); y,x=np.mgrid[:H,:W]; v,u=y/H,x/W; M,B=(130,34,38),(44,52,92)
    for a,b,c in((.03,.08,M),(.92,.97,M),(.10,.115,B),(.885,.90,B)): im[(u>a)&(u<b)]=c
    for a,b,c in((.70,.715,M),(.735,.79,B),(.81,.825,M),(.955,.985,M)): im[(v>a)&(v<b)]=c
    k=np.zeros((H,W),np.uint8)
    for i in range(6): cx=int(W*(i+.5)/6); cy=int(H*.888); r=int(W/14); cv2.fillPoly(k,[np.array([[cx,cy-2*r],[cx+r,cy],[cx,cy+2*r],[cx-r,cy]])],1,cv2.LINE_AA); cv2.circle(k,(cx,cy),r//3,0,-1)
    im[k>0]=M; simpan('sash.jpg',im*kain(H,W)[...,None],80)
def ikat(S=256):      # kain putih dengan garis merah, seperti potret Arung Palakka
    y,x=np.mgrid[:S,:S]/S; im=np.broadcast_to(np.array([226,218,198.]),(S,S,3)).copy(); im[(np.abs(x-.5)<.055)|(np.abs(x-.70)<.018)]=(160,46,40); im[(np.abs(y-.2)<.02)|(np.abs(y-.8)<.02)]=(70,82,120); simpan('headcloth.jpg',im*kain(S,S)[...,None],82)
def anyaman(S=1024):      # rotan digulung melingkar, diikat bilah tipis yang berselang-seling
    y,x=np.mgrid[:S,:S]; X,Y=(x+.5)/S-.5,(y+.5)/S-.5; r=np.hypot(X,Y)/.5; a=np.arctan2(X,Y); N=40; k=np.floor(r*N); f=r*N-k; h=np.sqrt(np.clip(1-(2*f-1)**2,0,1)); m=np.maximum(8,np.round(2*np.pi*k/2.6/4)*4); g=(a/(2*np.pi)*m+.5*(k%2))%1; ik=(np.abs(g-.5)<.17); h=h*np.where(ik,1.12,.88+.0*g); h=cv2.GaussianBlur(h.astype(np.float32),(0,0),.8)
    c=np.where(ik[...,None],np.array([150,108,58.]),np.array([186,146,88.])); q=(k>=26)&(k<29); c=np.where((q&~ik)[...,None],np.array([120,40,30.]),c); im=c*(.42+.62*np.clip(h,0,1))[...,None]*(1+.06*nz(S,S,40)+.05*nz(S,S,3))[...,None]; simpan('shield.jpg',im,78); normal('shield_n.jpg',h*4,.5,78)
if __name__=='__main__': celana(); selempang(); ikat(); anyaman(); print({f:os.path.getsize(D+f)//1024 for f in sorted(os.listdir(D))})
