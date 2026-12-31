# tekstur buatan sendiri: baja bersulur perak untuk pelat baju, pelat betis, cangkang lutut, dan helm beralur. Bukan salinan tulisan pada benda asli
import re
exec(compile(re.sub(r"\nif __name__.*",'',open('/home/claude/zirah/bengkel/mughal/textures.py').read(),flags=re.S).replace('armours/mughal/','armours/usmani/'),'mughal/textures.py','exec'))
def baja(H,W,w=(150,152,157)): return np.broadcast_to(np.array(w,float),(H,W,3))*(1+.05*nz(H,W,40)+.035*nz(H,W,1.2,14)+.02*nz(H,W,5))[...,None]
def cat(im,h,c): h=np.clip(h,0,1)[...,None]; return im*(1-h)+np.array(c,float)*h
PERAK,EMAS=(222,222,214),(206,158,78)
def dasar(W,H): u=Ukir(W,H,0.); return u
def selesai(f,u,im,c,ku=1.2): h=cv2.GaussianBlur(u.hasil(),(0,0),.6); simpan(f+'.jpg',cat(im,h*.92,c),84); normal(f+'_n.jpg',cv2.GaussianBlur(h,(0,0),.8),ku)
def pelat_baju(S=768):      # sulur besar yang menerus melewati banyak pelat, berulang ke dua arah
    u=dasar(S,S)
    for dx in(-S,0,S):
        for dy in(-S,0,S):
            for x,y,s in((.25,.25,1),(.75,.25,-1),(.25,.75,-1),(.75,.75,1)): sulur(u,(S*x+dx,S*y+dy),S*.205,np.pi/2*s,s,S*.012,1.45,1.,8,.42)
            for x,y in((.5,.25),(0,.75),(.5,.75),(0,.25)): bunga(u,(S*x+dx,S*y+dy),S*.034,6)
    selesai('plate',u,baja(S,S),PERAK)
def bingkai(u,W,H,e,w): u.garis([(e,e),(W-e,e),(W-e,H-e),(e,H-e)],w,1.,True)
def betis(W=384,H=1024):
    u=dasar(W,H); bingkai(u,W,H,W*.045,3.); bingkai(u,W,H,W*.075,1.6)
    for y in(.17,.83):      # dua panel dengan pita sulur
        u.garis([(W*.14,H*(y-.045)),(W*.86,H*(y-.045)),(W*.86,H*(y+.045)),(W*.14,H*(y+.045))],3.,1.,True); pita(u,(W*.16,H*y),(W*.84,H*y),H*.062,3)
    for i,y in enumerate(np.linspace(.31,.69,4)): [sulur(u,(W*(.5+s*.19),H*y),W*.17,np.pi/2,s*(1 if i%2 else -1),W*.016) for s in(1,-1)]
    for y in(.245,.375,.5,.625,.755): bunga(u,(W*.5,H*y),W*.045,8)
    selesai('greave',u,baja(H,W),PERAK)
def lutut(S=384):
    u=dasar(S,S); c=S/2; t=np.linspace(0,2*np.pi,120)
    for r,w in((.455,3.2),(.425,1.6),(.15,2.6)): u.garis(np.stack([c+S*r*np.cos(t),c+S*r*np.sin(t)],1),w,1.,True)
    for i in range(6): a=i*np.pi/3; sulur(u,(c+S*.29*np.cos(a),c+S*.29*np.sin(a)),S*.115,a,1 if i%2 else -1,S*.012)
    bunga(u,(c,c),S*.10,8); selesai('knee',u,baja(S,S),EMAS)
def kubah(W=1024,H=1024):      # u berulang empat kali keliling; v 0 di tepi bawah .. 1 di puncak kerucut (pita bawah, alur, pita atas, kerucut polos)
    im=baja(H,W,(112,113,118)); u=dasar(W,H); Y=lambda v:H*(1-v); g=np.zeros((H,W),np.float32); a,b,c=.185,.555,.73
    for v0,v1 in((.0,a),(b,c)): g[int(Y(v1)):int(Y(v0))]=1.
    im=cat(im,g*.90,(176,126,58))
    for v0,v1 in((.0,a),(b,c)):
        m=(v0+v1)/2; [u.garis([(0,Y(q)),(W,Y(q))],3.4,1.) for q in(v0+.012,v0+.022,v1-.012,v1-.022)]; [pita(u,(W*i/3,Y(m)),(W*(i+1)/3,Y(m)),H*(v1-v0)*.66,2) for i in range(3)]
    for i in range(10):      # keping wajik kecil di tengah tiap alur
        x=W*(i+.5)/10; [u.isi([(x-12,Y(v)),(x,Y(v)-22),(x+12,Y(v)),(x,Y(v)+22)],.95) for v in(.31,.43)]
    h=cv2.GaussianBlur(u.hasil(),(0,0),.6); pr=(np.arange(H)[:,None]<Y(b))|(np.arange(H)[:,None]>Y(a)); im=cat(im,h*.92*pr,PERAK); im=cat(im,h*.9*(~pr),EMAS); simpan('bowl.jpg',im,86); normal('bowl_n.jpg',cv2.GaussianBlur(h,(0,0),.8),1.2)
if __name__=='__main__':
    pelat_baju(); betis(); lutut(); kubah(); print({f:os.path.getsize(D+f)//1024 for f in os.listdir(D)})
