"""janggut pendek dan kumis untuk manekin Templar: kulit wajah diangkat jadi rambut beralur, dengan versi tertekan di balik tudung"""
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel/templar'); from umum import *; import base64
from scipy.spatial import cKDTree
X,N,F=[np.asarray(a) for a in MANEKIN['manekin'][:3]]
u,inv=np.unique(np.round(X,5),axis=0,return_inverse=True); inv=inv.ravel(); f=inv[F]
m=((u[f][:,:,1]>-.150)&(u[f][:,:,1]<.012)&(u[f][:,:,2]>.0)&(np.abs(u[f][:,:,0])<.088)).all(1); f=f[m]
t=trimesh.Trimesh(u,f,process=False); t.remove_unreferenced_vertices()
# hanya kulit luar (bagian dalam mulut dibuang)
K=t.split(only_watertight=False); t=max(K,key=lambda q:len(q.faces)); print('potongan',[len(k.faces) for k in K][:6])
for _ in range(2): t=t.subdivide()
V=np.array(t.vertices); Fc=np.array(t.faces); 
import scipy.sparse as sp
def tet(F,n): A=sp.coo_matrix((np.ones(F.size),(F.ravel(),np.roll(F,-1,1).ravel())),shape=(n,n)).tocsr(); A=((A+A.T)>0).astype(float); return A,np.maximum(np.asarray(A.sum(1)).ravel(),1)[:,None]
A,g=tet(Fc,len(V)); Vs=V.copy()
for _ in range(6): Vs=.5*Vs+.5*(A@Vs)/g
n=np.array(trimesh.Trimesh(Vs,Fc,process=False).vertex_normals)
for _ in range(14): n=.4*n+.6*(A@n)/g
n/=np.linalg.norm(n,axis=1,keepdims=True)
x,y,z=Vs.T; ax=np.abs(x); S=lambda a,b,v:(lambda q:q*q*(3-2*q))(np.clip((v-a)/(b-a),0,1))
YB=-.0665   # garis bibir
# batas atas janggut di pipi: dari depan telinga turun ke sudut mulut
bp=np.interp(ax,[0,.020,.030,.040,.052,.064,.072,.09],[-.079,-.080,-.066,-.056,-.046,-.026,-.004,.010])
pipi=S(-.001,.011,bp-y+.0016*np.sin(ax*520)+.0012*np.sin(ax*1310+2))
depan=S(.012,.040,z+.004*np.sin(y*330)+.003*np.sin(y*910+1))              # berhenti sebelum telinga
leher=S(-.137,-.118,y)            # berhenti di leher
bibir=S(1.0,1.30,np.hypot(x/.0265,(y-YB-.0005)/np.where(y>YB,.0062,.0098)))
kumis=S(-.0480-.10*np.maximum(ax-.012,0),-.0535-.10*np.maximum(ax-.012,0),y)*S(.044,.034,ax)*S(-.084,-.075,y)*bibir*(1-.45*np.exp(-(x/.0030)**2)*S(-.066,-.056,y))
jiwa=np.exp(-(x/.0075)**4)*S(-.074,-.0775,y)*S(-.090,-.080,y)
kum_th=.0072*kumis
bad=pipi*depan*leher*bibir
dagu=np.exp(-(x/.040)**4)*S(-.076,-.098,y)*S(.015,.060,z)   # makin tebal di dagu
th=bad*(.0050+.0045*S(-.05,-.09,y)+.0050*dagu); th=np.maximum(th,np.maximum(kum_th,.0052*jiwa))
pj=.0125*bad*dagu*S(.03,.085,z)   # panjang ke bawah di dagu
# arah rambut: menyebar turun dari bawah hidung; kumis menyamping
th_r=np.arctan2(x,-(y+.010)); r=np.hypot(x,y+.010); km=np.arctan2(y+.047,ax*1.0+1e-6)
rng=np.random.default_rng(7)
def bising(p,frek,seed):  # bising nilai halus 2D
    q=np.random.default_rng(seed).random((256,256)); a=p*frek; i=np.floor(a).astype(int); w=a-i; w=w*w*(3-2*w); G=lambda dx,dy:q[(i[:,0]+dx)%256,(i[:,1]+dy)%256]; return (G(0,0)*(1-w[:,0])+G(1,0)*w[:,0])*(1-w[:,1])+(G(0,1)*(1-w[:,0])+G(1,1)*w[:,0])*w[:,1]
P1=np.c_[th_r+.10*np.sin(r*70+th_r*4),r]; al=.34*bising(P1,np.array([13,14.]),1)+.36*bising(P1,np.array([32,20.]),2)+.30*bising(P1,np.array([64,26.]),3); al=1-np.abs(2*al-1)*1.6
P2=np.c_[km*np.sign(x)+3,ax*1.0]; al2=.5*bising(P2,np.array([10,22.]),4)+.5*bising(P2,np.array([24,30.]),5); al2=1-np.abs(2*al2-1)*1.6; wk=np.clip(kum_th/np.maximum(th,1e-6),0,1)*S(-.078,-.066,y); alr=al*(1-wk)+al2*wk
tb=th*(1+.42*(alr-.35)); arah=n*.80+np.c_[x*1.2,np.full(len(x),-.35),np.zeros(len(x))]; arah/=np.linalg.norm(arah,axis=1,keepdims=True)
ujung=pj*(1+.30*(bising(P1,np.array([11,6.]),9)-.5)*2)
penuh=V+arah*tb[:,None]+np.c_[-x*.22*np.clip(pj/.0125,0,1),-ujung,ujung*.30]
# tepi janggut masuk 0,8 mm ke kulit supaya tidak ada celah
tepi=np.clip(th/.0012,0,1); penuh=penuh-n*(.0012*(1-tepi))[:,None]
ada=th>.00012; k=ada[Fc].any(1); Fk=Fc[k]
# tertekan tudung dan tali topi: tebal dibatasi permukaan dalamnya
P_,_B=pinjam({'topi_kain':'topi__lapis','tudung_rantai':'tudung__rantai'}); print({a:len(b[0]) for a,b in P_.items()})
def batasi(Q,nama,sisa):   # titik berhenti sebelum menembus sisi dalam benda
    M=P_[nama]; tm=trimesh.Trimesh(M[0],M[2],process=False); np.random.seed(1); pp,fi=trimesh.sample.sample_surface(tm,260000); b=trimesh.triangles.points_to_barycentric(tm.triangles[fi],pp); NM=(np.asarray(M[1])[tm.faces[fi]]*b[...,None]).sum(1); NM/=np.linalg.norm(NM,axis=1,keepdims=True)
    T=cKDTree(pp); L=np.linspace(0,1,31); hasil=np.ones(len(Q)); D_=Q-V; henti=np.zeros(len(Q),bool)
    for i,l in enumerate(L):
        q=V+D_*l; d,k=T.query(q); e=q-pp[k]; sg=(e*NM[k]).sum(-1); lat=np.sqrt(np.maximum((e**2).sum(-1)-sg**2,0)); kena=(sg>-sisa)&(lat<.0022)&(sg<.03)
        hasil=np.where(kena&~henti,L[max(0,i-1)],hasil); henti|=kena
    H=hasil.copy()
    for _ in range(4): H=np.minimum(hasil,.5*H+.5*((A@H[:,None])/g).ravel())
    R=V+D_*H[:,None]; dasar=np.minimum(th*.8,.0009); kur=np.maximum(0,dasar-((R-V)*n).sum(1)); return R+n*kur[:,None],hasil
topi=[q for q in P_ if 'topi' in q][0]; tud=[q for q in P_ if 'tudung' in q][0]
p0=penuh; p1,h1=batasi(p0,topi,.0010); p2,h2=batasi(p1,tud,.0012); print('tertekan topi',(h1[ada]<1).mean().round(3),'tudung',(h2[ada]<1).mean().round(3))
U=np.unique(Fk); mp=np.full(len(V),-1); mp[U]=np.arange(len(U)); I=mp[Fk]
# sederhanakan
print('titik',len(U),'segitiga',len(I))
gelap=np.clip(.50+.50*np.clip((alr-.05)/.80,0,1),0,1)*(.86+.14*bising(P1,np.array([90,18.]),12))
q=lambda a:base64.b64encode(np.round(a*1e5).astype('<i2').tobytes()).decode()
json.dump(dict(p=q(p0[U]-[0,-.05,.05]),d=q(p1[U]-p0[U]),e=q(p2[U]-p0[U]),c=base64.b64encode((gelap[U]*255).astype('u1').tobytes()).decode(),i=base64.b64encode(I.astype('<u4' if len(U)>65535 else '<u2').tobytes()).decode(),n=int(len(U)),o=[0,-.05,.05]),open('/home/claude/zirah/page/data/janggut.json','w'),separators=(',',':'))
import os; print(os.path.getsize('/home/claude/zirah/page/data/janggut.json')//1024,'KB')
