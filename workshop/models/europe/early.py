# Alat tambahan untuk awal abad pertengahan (suttonhoo, york, frank, karoling, birka, huscarl): atlas ukiran berwarna, pita anyam dan naga, sel garnet, lembaran logam bergambar.
# Dipakai dari workshop/models/<id>/build.py sesudah kit Yunani (baris pertama berkas ini menjalankannya). Gambar ukiran dalam milimeter, benda dalam meter.
exec(compile(open('/home/claude/zirah/bengkel/greek/kit.py').read(),'greek/kit.py','exec'))
import os
from relief import Panel,anyaman,putusan,kabur,catmull
import re as _re
_kp1=keping; exec(compile([b for b in open('/home/claude/zirah/bengkel/mughal/toolkit.py').read().split('\ndef ') if b.startswith('keping(')][0].join(['def ','\n']),'mughal/toolkit.py','exec')); _kp0=keping      # kit Yunani menimpa keping() milik kit timur; di sini keduanya dipilih menurut jenis masukannya
keping=lambda K,nm,F,*a,**k:(_kp1 if callable(F) else _kp0)(K,nm,F,*a,**k)
AS=lambda Z:(os.makedirs(p:=os.path.join(os.getcwd(),'assets/site/armours',Z.id)+'/',exist_ok=True),p)[1]
# ---------------- atlas: beberapa panel ukiran dalam satu gambar ----------------
EMAS_,PERUNGGU_,TIMAH_,PERAK_,KUNING_,BESI_=(214,168,76),(176,134,72),(176,176,172),(206,204,198),(190,150,80),(112,113,118)
GARNET=(122,14,22); BIRU=(46,74,140); PUTIH=(222,214,196)
class Ukir(Panel):      # panel relief + lapisan warna; k piksel per mm. s.W = warna per titik (NaN = warna logam dasar), s.L = logam 0..1, s.R = kasar tambahan
    def __init__(s,W_,H_,k,dasar=EMAS_): Panel.__init__(s,W_,H_,k); s.dasar=np.array(dasar,float); s.Wn=np.full(s.h.shape+(3,),np.nan); s.Lg=np.ones(s.h.shape); s.Ks=np.full(s.h.shape,.30)
    def topeng(s,p): im=Image.new('L',(s.h.shape[1]*2,s.h.shape[0]*2),0); ImageDraw.Draw(im).polygon([tuple(q) for q in np.asarray(p,float)*s.k*2],fill=255); return np.asarray(im.resize((s.h.shape[1],s.h.shape[0]),Image.BOX))>120
    def cat(s,m,warna,logam=1.,kasar=.30): s.Wn[m]=warna; s.Lg[m]=logam; s.Ks[m]=kasar
    def sel(s,p,warna=GARNET,dalam=.25,kasar=.16):      # satu sel batu: dasar lebih rendah dari dinding emas di sekelilingnya
        m=s.topeng(p); s.h[m]=dalam; s.cat(m,warna,.0,kasar)
    def alas(s,h): s.h=np.maximum(s.h,h)
    def manik(s,p,r,jarak,H=.9):      # deret bulatan di sepanjang garis
        p=np.asarray(p,float); L=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]; n=max(1,int(L[-1]/jarak))
        for x in np.linspace(0,L[-1],n+1): c=[np.interp(x,L,p[:,i]) for i in(0,1)]; s.gores([c,[c[0]+.01,c[1]]],r,H,sela=.12,lunak=r*.9)
    def tangga(s,x0,y0,x1,y1,w=1.1,jarak=.9,H=.8):      # garis tepi bertangga: balok kecil berjajar, khas lembaran logam Anglo-Saxon
        d=np.array([x1-x0,y1-y0],float); L=np.hypot(*d); d/=L; n=np.array([-d[1],d[0]])
        for x in np.arange(jarak/2,L,jarak): c=np.array([x0,y0])+d*x; s.gores([c-n*(w-.32),c+n*(w-.32)],.32,H,sela=.10,lunak=.25)
    def bingkai(s,w=1.1,m=1.3,jarak=.9): a,b=s.W-m,s.H-m; [s.tangga(*q,w=w,jarak=jarak) for q in((m,m,a,m),(m,b,a,b),(m,m,m,b),(a,m,a,b))]
    def garis2(s,p,w=.35,H=.9): s.gores(p,w,H,sela=.2,lunak=.3)
    def lingkar(s,c,r,w=.35,H=.9): a=np.linspace(0,2*np.pi,25); s.gores(np.stack([c[0]+r*np.cos(a),c[1]+r*np.sin(a)],1),w,H,sela=.25,lunak=.3)
    def bulat(s,c,r,H=1.): s.gores([c,[c[0]+.01,c[1]]],r,H,sela=.25,lunak=r*.95)
    def ular(s,p,w=1.5,kepala=True,manik_=True,H=1.,ekor=.35):      # naga berbadan pita: dua garis tepi, bulatan di tengah, kepala bermata, ekor meruncing
        c=catmull(np.asarray(p,float),10); s.gores(c,w,H,sela=.45,lunak=.35,alur=((-w*.48,w*.48) if manik_ else (0,)))
        if kepala: a,b=c[0],c[min(4,len(c)-1)]; d=(a-b)/max(np.hypot(*(a-b)),1e-6); n=np.array([-d[1],d[0]]); s.kelompok([[(*(a-d*w*.6),w*1.15),(*(a+d*w*.9),w*1.05),(*(a+d*w*2.4+n*w*.5),w*.55),(*(a+d*w*3.4+n*w*1.3),.25)],[(*(a+d*w*.8-n*w*.3),w*.6),(*(a+d*w*2.2-n*w*.9),w*.32),(*(a+d*w*2.9-n*w*.4),.2)]],H=H*1.06,sela=.45); s.lingkar(a+d*w*.25,w*.50,.16,H*1.25); s.bulat(a+d*w*.25,w*.24,H*1.3)
    def jalin(s,x0,y0,w,h,nx,ny,tb=.8,benih=3,putus=0,H=1.,alur=True):      # pita anyam mengisi kotak; nx, ny genap
        L=anyaman(nx,ny,w/nx,h/ny,putusan(nx,ny,putus,benih,1) if putus else {},x0,y0,1)
        if not alur: s.anyam(L,tb,H); return
        for p,u in L:
            if not u: s.gores(p,tb,H*.80,sela=.01,alur=(0,))
        for p,u in L:
            if u: c=p.mean(0); s.gores(c+(p-c)*.9,tb,H,sela=.35,ujung=False,punggung=.2,alur=(0,))
class Atlas:
    """A=Atlas(Z,'lembaran'); uv=A.panel(x,y,P) menempelkan panel (P: Ukir) di piksel x,y dan memberi fungsi uv(a,b), a dan b -1..1 (b ke atas). A.simpan(bahan) menulis peta dan mendaftarkan bahannya"""
    def __init__(s,Z,nama,N_=1024,dasar=TIMAH_,M=None): s.Z,s.nama,s.N=Z,nama,N_; s.M=M or N_; s.c=np.ones((s.M,N_,3))*np.array(dasar,float); s.n=np.zeros((s.M,N_,3)); s.n[...,2]=1; s.r=np.stack([np.ones((s.M,N_)),np.full((s.M,N_),.32),np.ones((s.M,N_))],-1)
    def panel(s,x,y,P,relief=.8,gelap=1.,noda=.05,balik=False):
        h,k=P.h,P.k; b=kabur(h,max(k*.10,.6)); d=kabur(h,max(k*.7,2)); gy,gx=np.gradient(b*relief*k); n=np.stack([-gx,gy,np.ones_like(h)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); cek=np.clip((d-b)*2.1,0,1)*gelap; r=np.random.default_rng(7); q=N.gaussian_filter(r.normal(size=h.shape),k*3); q/=q.std()+1e-9; f=N.gaussian_filter(r.normal(size=h.shape),.8); f/=f.std()
        da=np.where(np.isnan(P.Wn),P.dasar,P.Wn); metal=P.Lg[...,None]; c=da*(1+noda*q+.02*f)[...,None]; c=np.where(metal>.5,c*(.86+.20*np.clip(b,0,1.1))[...,None]*(1-.66*cek)[...,None]+np.array([34,26,18.])*(.30*cek)[...,None],c*(1+.025*f)[...,None]); H_,W_=h.shape; assert y+H_<=s.M and x+W_<=s.N,('panel keluar atlas',x+W_,y+H_)
        s.c[y:y+H_,x:x+W_]=c; s.n[y:y+H_,x:x+W_]=n; s.r[y:y+H_,x:x+W_]=np.stack([1-.7*cek,np.clip(P.Ks+.34*cek+.03*q,0.05,1),np.clip(P.Lg-.35*cek,0,1)],-1); e=1.5
        u0,u1,v0,v1=(x+e)/s.N,(x+W_-e)/s.N,(y+e)/s.M,(y+H_-e)/s.M; return lambda a,b:np.stack([u0+(u1-u0)*(np.asarray(a)+1)/2*1.,v1+(v0-v1)*(np.asarray(b)+1)/2],-1)
    def simpan(s,bahan,kuat=1.,mutu=88,logam=1.):
        D=AS(s.Z); I=lambda a:Image.fromarray((np.clip(a,0,255)+.5).astype(np.uint8)); I(s.c).save(D+s.nama+'_c.webp',quality=mutu,method=6); I((s.n*.5+.5)*255).save(D+s.nama+'_n.webp',quality=92,method=6); I(s.r*255).save(D+s.nama+'_r.webp',quality=84,method=6)
        s.Z.bahan(**{bahan:dict(jenis='ubin',peta=s.nama+'_c.webp',normal=s.nama+'_n.webp',orm=s.nama+'_r.webp',logam=logam,kasar=1.,kuat=kuat,dua=True)}); return s
def kulit_uv(K,nm,F,uv,nu=13,nv=13,o=.0004,u=(-1,1),v=(-1,1),buang=None,tinggi=None,us=None,vs=None):
    """selembar muka bergambar di atas permukaan F(u,v,o): satu sisi, memakai uv(a,b) dari atlas. tinggi(u,v): tonjolan nyata (m); buang(u,v): bagian yang dilubangi"""
    U,V=np.meshgrid(np.linspace(*u,nu) if us is None else us,np.linspace(*v,nv) if vs is None else vs,indexing='ij'); S=F(U,V,o+(tinggi(U,V) if tinggi else 0)); m=kisi(S); ref=F(U,V,o+.01)-F(U,V,o); ok=(m[1].reshape(S.shape)*ref).sum()>0; f=np.asarray(m[2])
    if buang is not None: f=f[~buang(U.ravel()[f].mean(1),V.ravel()[f].mean(1))]
    K.tambah(nm,(m[0],m[1] if ok else -m[1],f if ok else f[:,::-1],uv(U,V).reshape(-1,2)))
def bidang(c,u,v,n):      # F(a,b,o) bidang datar: pusat c, setengah sisi u dan v (vektor), arah luar n
    c,u,v,n=[np.asarray(q,float) for q in(c,u,v,n)]; return lambda a,b,o=0.:c+np.asarray(a,float)[...,None]*u+np.asarray(b,float)[...,None]*v+(np.asarray(o,float)+0*np.asarray(a,float))[...,None]*n
def potongan(F,a0,a1,b0,b1): return lambda a,b,o=0.:F(a0+(a1-a0)*(np.asarray(a,float)+1)/2,b0+(b1-b0)*(np.asarray(b,float)+1)/2,o)
def keping_uv(K,nm,garis,F,uv,teb=.0015,bahan_tepi=None,rim=None,rr=.0009,h=.004,luar=None,o=0.):
    """keping dari garis tepi 2D (meter) di permukaan F(x,y,o), muka depannya memakai uv(x,y) dalam meter"""
    G=np.asarray(garis,float); lu=luar or (lambda Q:0*Q+(F(np.zeros(1),np.zeros(1),.01)-F(np.zeros(1),np.zeros(1),0.))[0]); lembar_garis(K,nm,lambda x,y,q=0.:F(x,y,np.asarray(q)+o),G,teb,lu,rim=rim,rr=rr,h=h,uv=lambda P2:uv(P2[:,0],P2[:,1]))
# ---------------- gambar lembaran helm: prajurit menari, penunggang, naga ----------------
def prajurit_menari(P,x0,y0,s,balik=1):      # s = mm per satuan; ruang gambar sekitar 205 x 330 satuan; balik -1 dicerminkan
    T=lambda L,f=1.:[(x0+balik*x*s,y0+y*s,w*s*f) for x,y,w in L]; G=lambda p,w,H=1.: P.gores([(x0+balik*a*s,y0+b*s) for a,b in p],w*s,H,sela=.25,lunak=.30)
    G([(56,4),(12,305)],4,.8); G([(66,4),(44,300)],4,.8); [P.kelompok([T([(a,262,2),(a-3,280,7),(a-9,308,1)])],sela=.25) for a in(18,48)]
    P.kelompok([T([(100,210,20),(80,262,18),(45,300,11),(8,322,8)]),T([(140,210,20),(146,262,18),(150,305,12),(168,322,8)]),T([(150,320,8),(186,323,6)])],sela=.3)
    P.kelompok([T([(124,135,34),(124,170,32),(124,200,34),(122,240,40)])],sela=.35,gurat=[(T([(95,140,1),(140,190,1)]),.6),(T([(155,140,1),(108,190,1)]),.6),(T([(92,156,1),(126,190,1)]),.5),(T([(158,156,1),(130,186,1)]),.5)]); [G([(88,y),(160,y)],3.2,1.1) for y in(186,196)]; [G([(a,204),(a-4,244)],1.8,1.05) for a in range(92,164,12)]; G([(82,247),(164,247)],3.5,1.1)
    P.kelompok([T([(94,140,13),(66,172,10),(54,140,8),(54,122,10)])],sela=.3); P.kelompok([T([(152,140,13),(186,156,10),(184,122,8),(180,104,10)])],sela=.3); G([(180,96),(179,26)],4.5,1.); G([(168,92),(194,92)],4,1.05)
    P.kelompok([T([(122,98,20),(122,118,13),(122,130,7)])],sela=.35); [P.bulat((x0+balik*a*s,y0+104*s),3.2*s,1.25) for a in(114,131)]; G([(122,104),(122,118)],2.6,1.2); G([(114,124),(131,124)],1.8,1.2); G([(100,90),(146,90)],4,1.1)
    for q in(-1,1): P.kelompok([T([(122+q*14,86,7),(122+q*38,62,7),(122+q*40,32,7),(122+q*22,14,6),(122+q*9,18,5),(122+q*7,28,2)])],sela=.25); P.bulat((x0+balik*(122+q*20)*s,y0+16*s),2.5*s,1.3)
def penunggang(P,x0,y0,s):      # penunggang kuda dan prajurit yang jatuh, menghadap kiri; ruang gambar 372 x 300 satuan
    T=lambda L:[(x0+x*s,y0+y*s,w*s) for x,y,w in L]; G=lambda p,w,H=1.,**k: P.gores([(x0+a*s,y0+b*s) for a,b in p],w*s,H,sela=.25,lunak=.30,**k); g=lambda *q:[(T([(a,b,1.3) for a,b in z]),.65) for z in q]
    P.kelompok([T([(92,214,9),(60,246,10),(30,270,8),(10,284,6)]),T([(40,170,13),(52,206,20),(96,238,22),(150,262,22),(196,266,18),(250,270,11),(300,286,8)]),T([(44,160,11),(24,140,8),(30,118,7)])],H=.8,sela=.35,gurat=g(*[[(56+14*i,205+6*i),(66+14*i,255+3*i)] for i in range(9)])); P.kelompok([T([(66,172,15),(86,168,8)])],sela=.3,H=.85); P.bulat((x0+72*s,y0+168*s),3*s,1.1)
    P.kelompok([T([(128,166,34),(190,160,36),(256,158,36),(292,170,32)]),T([(120,160,30),(96,122,26),(72,84,18)]),T([(74,82,19),(48,98,13),(20,110,10),(12,114,7)]),T([(300,180,28),(326,220,16),(318,256,9),(334,286,8)]),T([(280,190,22),(290,232,13),(276,262,8),(290,292,7)]),T([(112,190,20),(84,222,12),(52,232,8),(40,252,7)]),T([(140,190,20),(146,232,12),(172,262,8),(160,290,7)])],sela=.4,gurat=g([(70,60),(100,92),(118,130)],[(84,54),(112,84),(128,112)]))
    for i in range(7): G([(84+6*i,62+11*i),(98+7*i,52+12*i)],3.4,1.1)
    G([(300,140),(334,160),(342,210),(336,262)],9,.95,alur=(-3*s,3*s)); P.bulat((x0+62*s,y0+82*s),4.5*s,1.35); G([(26,104),(58,112),(92,104),(150,126)],3,1.15); G([(74,70),(66,112)],2.6,1.15); G([(232,126),(300,142)],4,1.1)
    P.kelompok([T([(204,62,18),(206,92,22),(206,126,24)]),T([(206,120,20),(192,156,17),(186,196,12),(196,218,8),(176,224,6)]),T([(192,76,12),(168,64,9),(160,44,8),(166,28,9)])],sela=.4,gurat=g([(194,80),(218,106)],[(222,78),(196,110)])); P.kelompok([T([(196,34,17),(190,44,13),(186,56,8)]),T([(206,26,12),(228,52,13),(236,84,8)])],sela=.35,gurat=g([(212,30),(236,80)],[(204,30),(226,78)])); P.bulat((x0+190*s,y0+36*s),3*s,1.3)
    G([(14,30),(356,32)],4.5,1.05); P.kelompok([T([(8,30,1),(30,30,8),(56,30,2)])],sela=.3,H=1.1); P.kelompok([T([(160,28,11),(168,40,8)])],sela=.25,H=1.1)
    P.kelompok([T([(204,158,34),(204,158.1,34)])],sela=.45,H=1.); [P.lingkar((x0+204*s,y0+158*s),r*s,1.6*s,1.25) for r in(29,13)]; P.bulat((x0+204*s,y0+158*s),6*s,1.4)
    P.kelompok([T([(304,58,12),(300,84,15),(306,108,14)]),T([(296,100,11),(282,124,8),(296,138,6)]),T([(310,106,11),(330,126,7),(338,138,6)]),T([(292,76,8),(278,60,6),(282,40,7)]),T([(312,80,9),(304,100,7)])],sela=.35); P.bulat((x0+300*s,y0+54*s),3*s,1.25); P.lingkar((x0+308*s,y0+102*s),10*s,1.6*s,1.3)
    P.kelompok([T([(262,130,5),(266,190,5),(266,208,2)])],sela=.3,H=1.1)
def naga_anyam(P,m=2.4):      # hewan bersilang mengisi panel, mengikuti susunan desain anyam besar: badan naga yang saling melintas
    W_,H_=P.W,P.H; q=lambda L:[(m+x*(W_-2*m),m+y*(H_-2*m)) for x,y in L]; w=min(W_,H_)*.044
    for f in(lambda L:L,lambda L:[(1-x,1-y) for x,y in L]):
        P.ular(q(f([(.05,.10),(.05,.44),(.16,.60),(.32,.44),(.20,.26),(.18,.07)])),w*.9,kepala=False); P.ular(q(f([(.04,.72),(.18,.78),(.30,.64),(.44,.36),(.58,.12),(.74,.10)])),w*.9,kepala=False)
    for f in(lambda L:L,lambda L:[(1-x,1-y) for x,y in L]):
        P.ular(q(f([(.30,.13),(.46,.16),(.60,.36),(.53,.64),(.36,.72),(.30,.90),(.10,.92)])),w); [P.ular(q(f(L)),w*.55,kepala=False,manik_=False) for L in([(.03,.96),(.11,.84),(.04,.64)],[(.38,.03),(.44,.28),(.36,.38)],[(.52,.88),(.62,.95),(.72,.80)])]
    P.ular(q([(.30,.76),(.50,.50),(.70,.22)]),w*.9,kepala=False)
def sel_kisi(P,x,y,w,h,nx,ny,warna=(GARNET,BIRU),selang=True,dd=.30,jenis='kotak'):      # kisi sel batu berdinding emas
    a,b=w/nx,h/ny
    for i in range(nx):
        for j in range(ny):
            c=np.array([x+(i+.5)*a,y+(j+.5)*b]); q=[(-1,-1),(1,-1),(1,1),(-1,1)] if jenis=='kotak' else [(-1,0),(0,-1),(1,0),(0,1)] if jenis=='ketupat' else [(-1,-.33),(-.33,-.33),(-.33,-1),(.33,-1),(.33,-.33),(1,-.33),(1,.33),(.33,.33),(.33,1),(-.33,1),(-.33,.33),(-1,.33)]
            P.sel(c+np.array(q)*[a/2-dd,b/2-dd],warna[(i+j)%2] if selang else warna[0])
# ---------------- bentuk timbul nyata ----------------
def gunduk(K,nm,p,n,w,h,pang=2.2,nj=11,uv=None,tutup=True,miring=0.,ob=0.):
    """punggungan setengah pipa di sepanjang garis p dengan arah luar n: w setengah lebar, h tinggi (boleh larik). miring menggeser puncaknya ke samping. uv(a,b): a melintang, b memanjang. Hasil fungsi titik puncak"""
    p=np.asarray(p,float); m=len(p); n=u_(np.broadcast_to(np.asarray(n,float),p.shape)); t=u_(np.gradient(p,axis=0)); n=u_(n-t*(n*t).sum(-1,keepdims=True)); s_=np.cross(t,n); w,h,ob=[np.broadcast_to(np.asarray(q,float),(m,)) for q in(w,h,ob)]; a=np.linspace(0,np.pi,nj); sq=lambda v:np.sign(v)*np.abs(v)**(2/pang); c,si=sq(np.cos(a)),sq(np.sin(a)); S=p[:,None]+s_[:,None]*((w[:,None]*(c+miring*si)))[...,None]+n[:,None]*(h[:,None]*si+ob[:,None])[...,None]
    m_=kisi(S); ref=(n[:,None]*si[None,:,None]+s_[:,None]*c[None,:,None]); ok=(m_[1].reshape(S.shape)*ref).sum()>0; U=None
    if uv: A,B=np.meshgrid(np.linspace(-1,1,m),np.linspace(1,-1,nj),indexing='ij'); U=uv(B,A).reshape(-1,2)
    K.tambah(nm,(m_[0],m_[1] if ok else -m_[1],m_[2] if ok else m_[2][:,::-1])+((U,) if uv else ()))
    if tutup:
        for i,sg in((0,-1),(-1,1)):
            V=np.vstack([S[i],S[i].mean(0)]); k=np.arange(nj); f=np.stack([k,(k+1)%nj,np.full(nj,nj)],1); d=t[i]*sg; q=np.cross(V[f[:,1]]-V[f[:,0]],V[f[:,2]]-V[f[:,0]])@d; f[q<0]=f[q<0][:,::-1]; K.tambah(nm,(V,np.tile(d,(nj+1,1)),f))
    return lambda i:p[i]+n[i]*(h[i]+ob[i])
def garis_lekat(F,a,b,o=0.):      # titik dan arah luar di permukaan F(a,b,o)
    a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); p=F(a,b,o); return p,u_(F(a,b,o+.004)-p)
def datar_di(s,t,y0,y1,lebar,jarak=.002,luar=None,tegak=None):
    """bidang datar (pusat, u mendatar, v ke atas, n ke luar) yang menempel di luar pakaian pada sudut t (derajat), dari y0 sampai y1 (y1 di atas), tidak menembus apa pun"""
    U=np.minimum(s.B,.2); d=np.array([np.sin(W(t)),0,np.cos(W(t))]); u=np.array([np.cos(W(t)),0,-np.sin(W(t))]); ys=np.linspace(y0,y1,9); xs=np.linspace(-lebar/2,lebar/2,9); X,Y=np.meshgrid(xs,ys,indexing='ij'); c=np.array([0,0,s.CZ])+X[...,None]*u+Y[...,None]*np.array([0,1.,0]); r=radius(U,s.lo,s.h,c.reshape(-1,3),np.broadcast_to(d,(81,3)),.42).reshape(9,9); m=r.max(0); A=np.stack([np.ones(9),ys-(y0+y1)/2],1); k=np.linalg.lstsq(A,m,rcond=None)[0]; k[1]=np.clip(k[1],-.6,.10) if tegak is None else tegak; k0=(m-A[:,1]*k[1]).max()+jarak
    v=u_(np.array([0,1.,0])+d*k[1]); n=np.cross(u,v); n=n*np.sign(n@d); return np.array([0,(y0+y1)/2,s.CZ])+d*k0,u,v,n
def ke_bahan(s,K2,nm=None,bobot=None):      # pindahkan isi Kaku kecil ke paket dengan bobot kulit terdekat, supaya ikut bahu
    for b,m in K2.hasil().items():
        k=b if '__' in b else f'{nm}__{b}'; w=bobot_titik(m[0]) if bobot is None else np.repeat(bobot[None],len(m[0]),0)
        if k in s.J: s.J[k]=sambung([s.J[k][:4],m[:4]]); s.W[k]=np.concatenate([s.W[k],w])
        else: s.J[k]=tuple(m[:4]); s.W[k]=w
def alur_helm(H,q,bahan,ts,fs,n=3,jarak=.0026,r=.0011,o=.0016,paku_=None,jp=.030,m=41):      # jalur beralur: n rusuk sejajar di kubah, dari titik (ts,fs); paku_ = bahan paku di atasnya
    ts,fs=np.broadcast_arrays(np.asarray(ts,float),np.asarray(fs,float)); e=np.linspace(0,1,len(ts)); z=np.linspace(0,1,m); t,f=np.interp(z,e,ts),np.interp(z,e,fs); p=H(t,f,o); n_=H.n(t,f); s_=u_(np.cross(np.gradient(p,axis=0),n_))
    for k in range(n): H.K.pipa(f'{q}__{bahan}',p+s_*(k-(n-1)/2)*jarak,r,ns=5)
    if paku_: L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; x=np.linspace(.008,L[-1]-.008,max(2,int(L[-1]/jp))); P_=np.stack([np.interp(x,L,p[:,i]) for i in range(3)],1); N_=np.stack([np.interp(x,L,n_[:,i]) for i in range(3)],1); paku(H.K,f'{q}__{paku_}',P_+N_*r*.6,N_,.0030,.0022)
def hitung(s,n=30,**k):      # daftar jala terberat, untuk menghemat segitiga sebelum selesai
    J=dict(s.J); J.update(s.K.hasil()); [J.update(q.hasil()) for q in k.values()]; L=sorted(((len(m[2]),a) for a,m in J.items()),reverse=True); print('  jumlah',sum(a for a,_ in L),'| '+' '.join(f'{b}={a}' for a,b in L[:n]))
def alur_(K,nm,p,n,jarak=.0026,rusuk=3,r=.0011):      # satu jalur bergelombang: rusuk sejajar sebagai satu lembar, jauh lebih hemat daripada tiga pipa
    p=np.asarray(p,float); n=u_(np.broadcast_to(np.asarray(n,float),p.shape)); s_=u_(np.cross(np.gradient(p,axis=0),n)); w=rusuk*jarak/2; x=np.linspace(-w,w,rusuk*4+1); h=.0003+r*1.5*np.abs(np.sin((x+w)/jarak*np.pi))**.8; x=np.r_[-w-.0004,x,w+.0004]; h=np.r_[-.0012,h,-.0012]; S=p[:,None]+s_[:,None]*x[None,:,None]+n[:,None]*h[None,:,None]; m=kisi(S); ok=(m[1].reshape(S.shape)*n[:,None]).sum()>0; K.tambah(nm,m[:3] if ok else (m[0],-m[1],m[2][:,::-1]))
def alur_helm(H,q,bahan,ts,fs,n=3,jarak=.0026,r=.0011,o=.0014,paku_=None,jp=.030,m=17):
    ts,fs=np.broadcast_arrays(np.asarray(ts,float),np.asarray(fs,float)); e=np.linspace(0,1,len(ts)); z=np.linspace(0,1,m); t,f=np.interp(z,e,ts),np.interp(z,e,fs); p=H(t,f,o); n_=H.n(t,f); alur_(H.K,f'{q}__{bahan}',p,n_,jarak,n,r)
    if paku_: L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; x=np.linspace(.008,L[-1]-.008,max(2,int(L[-1]/jp))); P_=np.stack([np.interp(x,L,p[:,i]) for i in range(3)],1); N_=np.stack([np.interp(x,L,n_[:,i]) for i in range(3)],1); paku(H.K,f'{q}__{paku_}',P_+N_*r,N_,.0030,.0022)
def ringan(K,nm,sisa=.5):      # kurangi segitiga bagian kaku tanpa gambar; warna titik dipertahankan
    import fast_simplification as fs; m=K.hasil()[nm]; u,g=np.unique(np.round(m[0],5),axis=0,return_inverse=True); g=g.ravel(); c=np.zeros((len(u),3)); c[g]=m[4]; f=g[m[2]]; f=f[(f[:,0]!=f[:,1])&(f[:,1]!=f[:,2])&(f[:,0]!=f[:,2])]; V,F=fs.simplify(u.astype(np.float32),f.astype(np.int32),target_reduction=1-sisa); t=trimesh.Trimesh(V,F,process=False); K.Z[nm]=[(np.asarray(V,float),np.array(t.vertex_normals),np.asarray(F),np.zeros((len(V),2)),c[cKDTree(u).query(V)[1]])]
def papan_hemat(S,R,cembung,TK=.008,pang=2.,muka='muka',dalam='papan',na=49,nr=8,uvk=.5,nm='perisai'):      # ganti dua lembar papan perisai bundar dengan kisi yang lebih jarang
    zf=lambda r:-cembung*(np.asarray(r)/R)**pang; a=np.linspace(0,2*np.pi,na); r=np.r_[.0005,np.linspace(0,1,nr+1)[1:]]*R/np.cos(np.pi/(na-1))**.5; F=lambda u,v:np.stack([v*np.sin(u),v*np.cos(u),zf(v)],-1); uv=lambda u,v:np.stack([.5+uvk*v*np.sin(u)/R,.5-uvk*v*np.cos(u)/R],-1); lr=lambda Q:0*Q+[0,0,1.]; S.Z[f'{nm}__{muka}']=[]; S.Z[f'{nm}__{dalam}']=[]; S.lembar(f'{nm}__{muka}',F,a,r,-.0008,.0010,lr,uv=uv,tepi=False); S.lembar(f'{nm}__{dalam}',F,a,r,-TK,TK-.0010,lr,uv=uv,tepi=False)
FONTB='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
def tulis(P,teks,x0,x1,y,h,H=1.,rapat=1.):      # huruf timbul sepanjang x0..x1 mm, tinggi h mm, titik tengah y
    from PIL import ImageFont
    k=P.k*4; f=ImageFont.truetype(FONTB,int(h*k/.73)); n=len(teks); im=Image.new('L',(P.h.shape[1]*4,P.h.shape[0]*4),0); d=ImageDraw.Draw(im); L=[f.getlength(c) for c in teks]; s=((x1-x0)*k-sum(L)*rapat)/max(n-1,1); x=x0*k
    for c,l in zip(teks,L): b=f.getbbox('H'); d.text((x,y*k-(b[1]+b[3])/2),c,font=f,fill=255); x+=l*rapat+s
    m=np.asarray(im.resize((P.h.shape[1],P.h.shape[0]),Image.LANCZOS),float)/255; P.h=np.maximum(P.h,m*H)
def jalur_dome(H,arah,x,f0,f1,m=41):      # garis di kubah sejajar bidang tengah: arah 'z' depan ke belakang (x = geseran kiri), 'x' dari puncak ke samping kiri; hasil t,f
    if arah=='z': return H.garis_puncak(x,f0,m)
    f=np.linspace(f1,f0,m); r=np.maximum(H.r_(np.clip(f,0,1)),1e-3)*H.AX; return np.pi/2-np.arcsin(np.clip(x/r,-.97,.97)),f
def rantai_cincin(K,nm,p,r=.0024,rk=.0006,n=(0,0,1.)):      # sebaris cincin kecil yang saling mengait di sepanjang garis p
    p=np.asarray(p,float); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; m=max(2,int(L[-1]/(r*1.5))); x=np.linspace(0,L[-1],m); c=np.stack([np.interp(x,L,p[:,i]) for i in range(3)],1); t=u_(np.gradient(c,axis=0)); e=np.linspace(0,2*np.pi,9)[:-1]; nn=u_(np.broadcast_to(np.asarray(n,float),c.shape)); s_=u_(np.cross(t,nn))
    for i in range(m): b=s_[i] if i%2 else nn[i]; K.pipa(nm,c[i]+r*(np.cos(e)[:,None]*t[i]+np.sin(e)[:,None]*b),rk,True,ns=4)
def lilitan(Z,nm,bahan,atas,gel=.050,dalam_=.0036,tebal=.0060,naik=.0036,n=9000,bawah=None):
    """kain yang dililitkan di betis: seperti selubung_kaki(gel=) tetapi tepi tiap lilitan lebih tebal, supaya terbaca sebagai kain bertumpuk"""
    bawah=yA-.004 if bawah is None else bawah; o=Z.iris(bawah-.06,atas+.06); g,X,Y,Z_,aX,no,B=o.g,o.X,o.Y,o.Z,o.aX,o.no,o.B; f=np.minimum(g.S(g.tutup(B,.020,.005,2,True),.006),B+.002)-naik; sis=np.arctan2(aX-J['knee'][0],Z_-J['knee'][2]); q=((Y-yA)/gel+.9*sis/(2*np.pi)*1.1111+.004*no)%1
    f=f-dalam_*(1-q)**.8*ss(q/.05); f=np.maximum(f,.0035-aX).astype(F4); Z.kulit(f'{nm}__{bahan}',g,mx(f,-(f+tebal),Y-atas,bawah-Y),n); B[...]=np.minimum(B,mx(f,Y-atas,bawah-Y)); return Z
def angkat_tali(Z,nm,y0=-.33,celah=.0009,r=.012,ulang=3):
    """tali bahu yang tenggelam di baju tebal diangkat ke permukaan. Geserannya dihaluskan antar titik, jadi tebal talinya tetap"""
    U=np.minimum(Z.B,.2); G_=[N.gaussian_filter(g,1.5) for g in np.gradient(N.gaussian_filter(U.astype(np.float32),1.),Z.h)]
    M=Z.K.hasil()[nm]; V=np.array(M[0],float); I_=np.where(V[:,1]>y0)[0]; T=cKDTree(V[I_]); L_=T.query_ball_point(V[I_],r)
    for _ in range(ulang):
        W_=V[I_]; d=sampel(U,Z.lo,Z.h,W_); b=np.maximum(celah-d,0); mx_=np.array([b[l].max() for l in L_]); b=np.array([mx_[l].mean() for l in L_]); g=np.stack([sampel(q.astype(np.float32),Z.lo,Z.h,W_) for q in G_],1); g=u_(np.array([g[l].mean(0) for l in L_])); V[I_]=W_+g*b[:,None]
    d=sampel(U,Z.lo,Z.h,V[I_]); print('  tali',nm,'terdalam mm',round(float(d.min())*1000,1)); del Z.K.Z[nm]; Z.K.tambah(nm,(V,)+tuple(M[1:])); return V
def kain_ketiak(Z,nm,bahan,y0=-.52,y1=-.325,x0=.100,dalam_=-.0020,tebal=.0070,n=1800):
    """lembar di sisi badan, di bawah ketiak, yang hanya ikut badan. Saat lengan diangkat, celah antara lengan baju dan badan menampakkan kain yang sama, bukan baju di bawahnya. Panggil tepat sesudah baju()"""
    o=Z.iris(y0-.02,y1+.02); g,aX,Y,B=o.g,o.aX,o.Y,o.B; e=ss((np.minimum(aX-x0,Y-y0)-.004)/.034); f=B+dalam_*e+.0012*(1-e); b=bahan+'_k'; Z.BH[b]=dict(Z.BH[bahan]); k=f'{nm}__{b}'; Z.kulit(k,g,mx(f,-(f+tebal),Y-y1,y0-Y,x0-aX).astype(F4),n); m=Z.J[k]; W_=seperti_kulit(m)*0; W_[:,0]=1; Z.W[k]=W_; B[...]=np.minimum(B,mx(f,Y-y1,y0-Y,x0-aX)); return Z
def buang_sisik(Z,NM,y0=-.58,y1=-.36,jauh=.011):
    """buang sisik lengan yang salah ikut badan: bobotnya badan, tetapi letaknya jauh dari permukaan baju. Panggil sebelum tambah_medan()"""
    import scipy.sparse as sp_; from scipy.sparse.csgraph import connected_components as cc_
    U=np.minimum(Z.B,.2)
    for nm in NM:
        m=[np.asarray(a) for a in Z.J[nm]]; v,f=m[0],m[2]; _,iv=np.unique(np.round(v*2e4).astype(int),axis=0,return_inverse=True); iv=iv.ravel(); k=iv.max()+1; e=iv[f]; C=cc_(sp_.coo_matrix((np.ones(len(f)*2),(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,2]])),(k,k)),directed=False)[1][iv]; nC=C.max()+1; jm=np.bincount(C,minlength=nC); c=np.stack([np.bincount(C,v[:,i],nC)/jm for i in range(3)],1); w=np.bincount(C,np.asarray(Z.W[nm])[:,0],nC)/jm; d=sampel(U,Z.lo,Z.h,c)
        b=(w>.5)&(c[:,1]>y0)&(c[:,1]<y1)&(np.abs(c[:,0])>.12)&(d>jauh); pk=~b[C]; baru=np.cumsum(pk)-1; Z.J[nm]=tuple(baru[a[pk[a[:,0]]]] if i==2 else a[pk] for i,a in enumerate(m)); Z.W[nm]=np.asarray(Z.W[nm])[pk]; print('  sisik dibuang',nm,int(b.sum()),'dari',nC,np.round(c[b][:4],3).tolist())
def ketiak_rapi(Z,luar,dalam,panel,sisi=1,r=.010,w0=.45,y0=-.515,y1=-.340):
    """di bawah ketiak lengan yang terangkat (sisi=1 kiri): lapisan luar dilepas dari badan supaya tidak tertarik panjang, sedangkan kain dalam di tempat itu dipindah ke grup 'ketiak' yang disembunyikan begitu lapisan luar terpasang. Panggil tepat sebelum selesai(), karena lapisan dari cache menimpa Z.W; sesudahnya sembunyi_ketiak()"""
    T=cKDTree(np.asarray(Z.J[panel][0])); nm=luar; v=np.asarray(Z.J[nm][0]); W_=np.asarray(Z.W[nm]).copy(); d=T.query(v)[0]
    q=(v[:,0]*sisi>0)*ss((W_[:,0]-w0)/.15)*ss((r-d)/.003)*ss((v[:,1]-y0)/.01)*ss((y1-v[:,1])/.02); W_*=(1-q)[:,None]; W_[:,0]+=q
    m=[np.asarray(a) for a in Z.J[nm]]; f=m[2].copy(); w=W_[:,0][f]; c=v[f].mean(1); b=np.where((np.ptp(w,1)>.25)&(c[:,1]>y0-.01)&(c[:,1]<y1+.012)&(c[:,0]*sisi>.13))[0]
    n=len(v); t=f[b]; lg=t[np.arange(len(b)),w[b].argmin(1)]; f[b]=n+np.arange(3*len(b)).reshape(-1,3)
    Z.J[nm]=tuple(f if k==2 else np.concatenate([a,a[t.ravel()]]) for k,a in enumerate(m)); Z.W[nm]=np.concatenate([W_,np.repeat(W_[lg],3,0)]); print('  ketiak luar: ikut badan',int((q>.5).sum()),'dilepas',len(b))
    import scipy.sparse as sp_; from scipy.sparse.csgraph import connected_components as cc_
    m=[np.asarray(a) for a in Z.J[nm]]; W_=Z.W[nm]; f=m[2]; _,iv=np.unique(np.round(np.c_[m[0]*2e4,W_[:,0]*50]).astype(int),axis=0,return_inverse=True); iv=iv.ravel(); e=iv[f]; k=iv.max()+1; C=cc_(sp_.coo_matrix((np.ones(2*len(f)),(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,2]])),(k,k)),directed=False)[1][e[:,0]]; jm=np.bincount(C); pk=jm[C]>=60; Z.J[nm]=tuple(f[pk] if k==2 else a for k,a in enumerate(m)); print('  serpihan dibuang',int((~pk).sum()))
    m=[np.asarray(a) for a in Z.J[dalam]]; W_=np.asarray(Z.W[dalam]); f=m[2]; c=m[0][f].mean(1); w=W_[:,0][f]; b=(c[:,0]*sisi>.13)&(c[:,1]>y0)&(c[:,1]<y1+.050)&((np.ptp(w,1)>.08)|(T.query(c)[0]<.014)&(w.min(1)>.3))
    for k_,g in((dalam,f[~b]),('ketiak__'+dalam.split('__')[1],f[b])):
        u,i=np.unique(g,return_inverse=True); Z.J[k_]=tuple(i.reshape(g.shape).astype(f.dtype) if k==2 else a[u] for k,a in enumerate(m)); Z.W[k_]=W_[u]
    print('  ketiak dalam: dipindah',int(b.sum()))
def sembunyi_ketiak(Z,luar):
    """tulis waktu sembunyi grup 'ketiak' di parts.json"""
    import json; p=Z.D+'parts.json'; d=json.load(open(p)); d['sembunyi']['ketiak']=[d['urut'].index(luar)+.98,99]; json.dump(d,open(p,'w'),ensure_ascii=False,indent=1)
def isi_sisik(Z,nm,alas,bahan,w=.031,h=.042,y0=-.41,y1=-.138,x0=.085,jauh=.0050,naik=.0058,n=45000):
    """tutup celah antara sisik badan dan sisik lengan: titik di alas yang jauh dari sisik mana pun diberi sisik tambahan, dari bawah ke atas"""
    rg=np.random.default_rng(3)
    def sebar(m,n):
        v,f=np.asarray(m[0]),np.asarray(m[2]); a=np.linalg.norm(np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]),axis=1); i=rg.choice(len(f),n,p=a/a.sum()); q=rg.dirichlet([1,1,1],n); return np.einsum('ni,nij->nj',q,v[f[i]])
    o=Z.iris(-.50,-.085); g=o.g; KL=Kulit(np.minimum(g.S(g.tutup(o.B,.020,.003,2,True),.006),o.B+.001)-naik,g.lo,g.h)
    P_=sebar(Z.J[f'{nm}__{alas}'],n); d=sampel(Z.B,Z.lo,Z.h,P_); P_=P_[(d>-.0032)&(P_[:,1]>y0)&(P_[:,1]<y1)&(np.abs(P_[:,0])>np.where(P_[:,1]>-.170,.125,x0))]; S_=np.concatenate([sebar(Z.J[f'{nm}__{b}'],n*2) for b in bahan]); nP=KL.n(P_); D_,I_=cKDTree(S_).query(P_,k=160,distance_upper_bound=.022); r_=np.where(np.isfinite(D_)[...,None],S_[np.minimum(I_,len(S_)-1)]-P_[:,None],9.); al=np.einsum('nki,ni->nk',r_,nP); tg=np.sqrt(np.maximum((r_**2).sum(-1)-al**2,0)); k=~((tg<jauh)&(al>-.004)).any(1); print('  sampel',len(P_)); P_=P_[k]; print('  celah sisik: titik',len(P_)); C=[]
    while len(P_):
        i=P_[:,1].argmin(); p=P_[i]; near=np.linalg.norm(P_-p,axis=1)<.5*w; c=P_[near].mean(0) if near.sum()>3 else p; C.append(c); P_=P_[~near&(np.linalg.norm(P_-c,axis=1)>.55*w)]
    C=np.array(C); nn=KL.n(C); w_=bobot_titik(C)[:,0]; bb=(C[:,1]>-.30)|((sampel(Z.B,Z.lo,Z.h,C+nn*.024)>.017)&(np.abs(w_-.5)>.35)); bb&=~((C[:,1]<-.255)&(C[:,2]>-.07)&(C[:,2]<.034)&(np.abs(C[:,0])>.135)&(np.abs(C[:,0])<.205)); print('  terjepit di ketiak, dilewati',int((~bb).sum())); C,nn=C[bb],nn[bb]; ar=np.stack([np.sign(C[:,0])*1.4*ss((C[:,1]+.27)/.08)*ss((np.abs(C[:,0])-.12)/.05),0*C[:,0]-1.,0*C[:,0]],1); dn=u_(ar-nn*(nn*ar).sum(1)[:,None]); A=C-dn*h*.55; ur=np.argsort(C[:,1])
    for t,b in enumerate(bahan): q=ur[t::len(bahan)]; Z._keping(f'{nm}__{b}',KL,A[q],dn[q],np.full(len(q),w*1.05),h,(.0016,.0056),3,3,bulat=.55,teb=.0011,cembung=.0010,miring=0.,ragam=None,rng=rg)
    print('  sisik pengisi',len(C),np.round(C[:5],3).tolist())
def tali_ikut_badan(Z,nm,y=-.32,z=-.095):
    """tali serong: di bawah ketiak dan di punggung ikut badan saja, supaya tidak terpuntir saat lengan diangkat"""
    m=Z.K.hasil()[nm]; del Z.K.Z[nm]; v=np.asarray(m[0]); W_=bobot_titik(v); q=np.maximum(ss((y-v[:,1])/.05),ss((z-v[:,2])/.03)); W_=W_*(1-q)[:,None]; W_[:,0]+=q; Z.J[nm]=m; Z.W[nm]=W_
def gantung_tetap(Z,KP,titik,sapu,rebah,putar_,T,mulut,tali='tali_kulit',logam=None,w=.0075,teb=.0024,turun=.35):
    """sarung di pinggul kiri pada letak tetap: sapu = ujung ke belakang, rebah = ujung menjauh dari badan mengikuti kembang rok, putar_ = arah muka pipih (derajat); T = letak titik `mulut` benda. Tiap titik (x,y di ruang benda) diberi tali pendek yang dililitkan ke sabuk"""
    dr=u_(np.array([np.sin(W(rebah)),-np.cos(W(sapu)),-np.sin(W(sapu))])); nl=np.array([np.cos(W(putar_)),0,np.sin(W(putar_))]); nl=u_(nl-dr*(nl@dr)); R=np.stack([np.cross(dr,nl),dr,nl],1); T_=np.asarray(T,float)-R@np.asarray(mulut,float); FB=np.minimum(Z.B,.2)
    G=KP.hasil(); A=np.concatenate([titik_permukaan(m[0],m[2],.008) for m in G.values()])@R.T+T_; d=sampel(FB,Z.lo,Z.h,A); print('  sarung ke baju mm: terdekat',round(float(d.min())*1000,1))
    for n,m in G.items(): Z.K.tambah(n,putar(m,R,T_))
    dpn=1. if R[2,0]>0 else -1.; nm=next(iter(G)).split('__')[0]; o=Z.sabuk_teb
    for x,y,geser in titik:      # x positif = tepi depan sarung
        p1=R@np.array([x*dpn,y,0.])+T_; pl=p1+nl*.0115; a=np.arctan2(p1[0],p1[2]-Z.CZ)+W(geser); q=[Z.Sb(a,-1.25,o*.4+.001),Z.Sb(a,-1.3,o+.0030),Z.Sb(a,0,o+.0030),Z.Sb(a,1.3,o+.0026),Z.Sb(a,1.35,o*.3+.001)]; lp=Cs(range(5),np.array(q))(np.linspace(0,4,20)); sm=np.array([np.cos(a),0,-np.sin(a)]); Z.K.isi(f'{nm}__{tali}',[Sj.pita(lp,np.repeat(sm[None],20,0),teb,w)])      # lilitan di sabuk
        c=Cs(range(4),np.array([Z.Sb(a,-.5,o+.0052),Z.Sb(a,-1.5,o+.0052),(Z.Sb(a,-1.6,o+.005)+pl)/2+nl*.002,pl]))(np.linspace(0,3,24)); c=np.r_[c,[pl+dr*.012]]; sd=u_(np.linspace(0,1,25)[:,None]*(-R[:,0]*np.sign((-R[:,0])@sm))+(1-np.linspace(0,1,25)[:,None])*sm); f=sampel(FB,Z.lo,Z.h,c); c=c+nl*np.maximum(.0035-f,0)[:,None]; Z.K.isi(f'{nm}__{tali}',[Sj.pita(c,sd,teb,w*.8)])
        if logam: paku(Z.K,f'{nm}__{logam}',np.array([Z.Sb(a,-.1,o+.0070),pl+dr*.006+nl*.0012]),np.array([u_(Z.luar(p1)),nl]),.0042,.0024)
    return R,T_,A
def ujung_ke_papan(Z,nm,logam,c,N_,i,j,P_,nd,arah,w=.0120,teb=.0028,lebih=.045,geser=(0,0,-.03)):
    """ujung tali badan disambung ke muka dalam papan: tali mendarat, rebah di papan sepanjang `lebih`, lalu dipaku. P_ = titik permukaan papan, nd = arah ke muka dalam"""
    T=cKDTree(P_); nd=u_(np.asarray(nd,float))
    def rata(p): q=P_[T.query_ball_point(p,.016)]; q=q if len(q) else P_[[T.query(p)[1]]]; return p+nd*(((q-p)@nd).max()+teb/2+.0004)
    p=rata(P_[T.query(c[i]+np.asarray(geser,float))[1]]); t=np.asarray(arah,float); t=u_(t-nd*(t@nd)); e1,e2=rata(p+t*lebih*.5),rata(p+t*lebih); s0=u_(np.cross(c[i]-c[j],N_[i])); s1=u_(np.cross(t,nd)); s1=s1*np.sign(s1@s0); m=(c[i]+p)/2; L=np.array([c[j],c[i],m,p,e1,e2]); u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(L,axis=0),axis=1))]; g=np.linspace(0,u[-1],30); q=np.stack([np.interp(g,u,L[:,k]) for k in range(3)],1); q=N.gaussian_filter1d(q,1.2,axis=0,mode='nearest'); b=ss((g-u[1])/(u[3]-u[1]))[:,None]
    Z.K.isi(nm,[Sj.pita(q,u_(s0*(1-b)+s1*b),teb,w)]); paku(Z.K,logam,np.array([rata(p+t*lebih*.35),rata(p+t*lebih*.80)])+nd*.0014,np.array([nd,nd]),.0055,.0028); print('  ujung tali di papan',p.round(3).tolist(),'->',e2.round(3).tolist(),'jarak',round(float(np.linalg.norm(c[i]-p))*1000,1))
