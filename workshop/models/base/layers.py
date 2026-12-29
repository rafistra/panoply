import numpy as np, trimesh, json, struct, sys, base64
from scipy import ndimage as N
from skimage.measure import marching_cubes
import fast_simplification as fs
from scipy.spatial import cKDTree
from human_body import tubuh,G,tri
s=sys.argv[1]; k={'male':1.,'female':.945}[s]; v=tubuh(s)
Fb=tri(G['body']); eye=np.unique(np.concatenate([np.array(q) for q in G['helper-l-eye']])); ey=v[eye].mean(0)
b=np.unique(Fb); top=v[b][:,1].max(); hd=v[b][v[b][:,1]>top-.10]; zc=(hd[:,2].min()+hd[:,2].max())/2
v=v-np.array([0,ey[1],zc]); eyL=v[eye].mean(0); top-=ey[1]            # asal: tinggi mata, tengah kepala
if s=='female': print('skala helm perempuan')
ss=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
wb=ss((-.095*k-v[:,1])/(.075*k)); wx=ss((np.abs(v[:,0])-.045*k)/(.125*k)); v[:,1]-=wb*(.026*k+.026*k*wx); v[:,0]*=1-.03*wb*wx   # bahu rileks: pose bawaan lengannya terangkat
print(s,'puncak',top,'mata z',eyL[2])
# ---------- badan: potong di dada dan lengan ----------
body=trimesh.Trimesh(v,Fb,process=False); body.merge_vertices()
YB=-.50*k
arm_n=np.array([.83,-.558,0]); arm_p=np.array([.262*k,-.350*k,0])
def potong(m,off=0):
    m=m.slice_plane([0,YB-off,0],[0,1,0],cap=True)
    for sg in(1,-1): m=m.slice_plane(arm_p*[sg,1,1]+arm_n*[sg,1,1]*off,-arm_n*[sg,1,1],cap=True)
    return m
# ---------- medan jarak ----------
h=.003; lo=np.array([-.33,YB-.03,-.22]); hi=np.array([.33,top+.13,.24]); n=np.ceil((hi-lo)/h).astype(int)
ax=[lo[i]+np.arange(n[i])*h for i in range(3)]; X,Y,Z=np.meshgrid(*ax,indexing='ij'); P=np.stack([X,Y,Z],-1).reshape(-1,3).astype(np.float32)
bs=body.slice_plane([0,YB-.12,0],[0,1,0]); pt,fi=trimesh.sample.sample_surface(bs,500000,seed=1); pt=np.concatenate([pt,bs.vertices]); nr=np.concatenate([bs.face_normals[fi],bs.vertex_normals])
import time; T0=time.time(); tik=lambda a:print('   ',a,round(time.time()-T0,1),flush=True)
ij=np.round((pt-lo)/h).astype(int); ok=((ij>=0)&(ij<n)).all(1); kulit=np.zeros(n,bool); kulit[tuple(ij[ok].T)]=True
tebal=N.binary_dilation(kulit,iterations=1); bebas=N.label(~tebal)[0]; dalam=~tebal&(bebas!=bebas[0,-1,0])
kiri=N.distance_transform_edt(~kulit).astype(np.float32)*h; d0=np.where(dalam,-kiri,kiri)
m_=(kiri<.016); Q=P[m_.ravel()]; tik('kdtree'); dd,ii=cKDTree(pt[ok]).query(Q,workers=-1); pk=pt[ok];nk=nr[ok]; sg_=((Q-pk[ii])*nk[ii]).sum(1)
d0[m_]=np.where(sg_<0,-dd,dd); d0=d0.astype(np.float32); tik('jarak'); print('isi liter',(d0<0).sum()*h**3*1000)
for sg in(1,-1): d0=np.minimum(d0,np.sqrt((X-sg*eyL[0])**2+(Y-eyL[1])**2+(Z-eyL[2])**2).astype(np.float32)-.0150*k)
S=lambda f,m:N.gaussian_filter(f,m/h)
def tutup(d,r,sm=.004):   # menjembatani cekungan sampai jari-jari r, seperti kain yang menggantung
    o=N.distance_transform_edt(d>0)*h; o=np.where(d>0,o,0); q=N.distance_transform_edt(o<r)*h; return S((r-q).astype(np.float32),sm)
band=np.maximum
R=np.sqrt(X**2+(Z+.01)**2)
ang=np.arctan2(X,Z+.02)
rng=np.random.default_rng(3); noise=S(rng.standard_normal(n).astype(np.float32),.022); noise/=noise.std()
lapis={}
def jala(name,f,target,zz=1,y0=0):
    vv,ff,_,_=marching_cubes(f,0,spacing=(h,)*3); ff=ff[:,::-1]
    vv,ff=vv.astype(np.float32),ff.astype(np.int32)
    vv,ff=fs.simplify(vv,ff,target_reduction=max(0,1-target/len(ff)))
    m=trimesh.Trimesh(vv,ff,process=False); m.remove_unreferenced_vertices()
    comp=trimesh.graph.connected_components(m.face_adjacency,nodes=np.arange(len(m.faces))); keep=np.concatenate([c for c in comp if len(c)>60]); m.update_faces(np.isin(np.arange(len(m.faces)),keep)); m.remove_unreferenced_vertices()
    q=m.vertices/h; g=[N.map_coordinates(N.gaussian_filter1d(np.gradient(f,axis=i),.7,axis=i),q.T,order=1) for i in range(3)]; nn=np.stack(g,1); nn/=np.maximum(np.linalg.norm(nn,axis=1,keepdims=True),1e-9)
    fn=m.face_normals; w=nn[m.faces].mean(1); 
    if (fn*w).sum()<0: m.faces=m.faces[:,::-1]
    sk=np.array([(a-1)/(zz*a-1)*zz for a in np.array(f.shape)//zz])/zz if zz>1 else np.ones(3); lapis[name]=(np.array(m.vertices)*sk+lo+[0,y0*h,0],nn,np.array(m.faces)); print(name,len(m.faces),'arah',round(float((m.face_normals*nn[m.faces].mean(1)).sum(1).mean()),3))
arm=lambda off:np.maximum(*[ (sg*X-arm_p[0])*arm_n[0]+(Y-arm_p[1])*arm_n[1]-off for sg in(1,-1)])
# dada diratakan halus seperti manekin toko
ds=S(tutup(d0,.040,.006),.013); wd=np.clip((-.245*k-Y)/.05,0,1)*np.clip((.19*k-np.abs(X))/.04,0,1)*np.clip((Z-.0)/.03,0,1); d0=(d0*(1-wd)+ds*wd).astype(np.float32); medan_badan=d0.copy()
d0=np.where(Y>-.115*k,np.maximum(d0,np.abs(X)-.0795*k),d0)   # telinga tertekan kain
# 1. gambeson
dgi=np.maximum(d0,Y+.126*k); dg=np.minimum(S(tutup(dgi,.060),.011),S(dgi,.006)+.007)
kerah=Y-(-.142*k-.16*np.clip(Z,-.06,.10))     # kerah tegak, belakang lebih tinggi
outer=dg-.0135; gm=np.maximum.reduce([outer,-(dg-.0025),kerah,YB-.012-Y,arm(.012)])
tik('gam');jala('gambeson',gm,11000)
# 2. topi kain
dhi=np.maximum(d0,-.17*k-Y); dh=np.minimum(S(tutup(dhi,.040,.004),.004),dhi+.0025); xk,yk,zk=X/k,Y/k,Z/k
muka=(np.sqrt((xk/.066)**2+((yk+.043)/.081)**2)-1)*.066*k; buka=np.where(Z>-.005,-muka,-1.)      # >0 di lubang muka
bawah=(-.085-.20*np.clip(-zk-.02,0,.05))*k-Y
tp=dh-.0075; kain=np.maximum.reduce([tp,-(dh-.0008),buka,bawah])
dk=S(tutup(np.maximum(d0,-.122*k-Y),.06,.004),.003); dk=np.minimum(dk,np.maximum(d0,-.122*k-Y)+.001); tali=np.maximum.reduce([dk-.0040,-(dk-.0004),np.abs(zk-.030+.22*(yk+.07))*k-.0085,Y+.055*k]); kain=np.minimum(kain,tali)
tik('kain');jala('topi_kain',kain,8000)
# 3. topi baja, di atas topi kain
dci=np.minimum(np.maximum(tp,-.02*k-Y),np.maximum(d0,-.02*k-Y)); dc=np.minimum(S(tutup(dci,.06),.007),dci+.0004)
tepi=(.036-.42*np.clip(.085-zk,0,.17))*k-Y
bead=.0016*np.exp(-((tepi+.003)/.0028)**2)
bx=np.s_[:,int((-.10*k-lo[1])/h):,:]; up=lambda f:N.zoom(f[bx],2,order=1); dcu,tpu=up(dc),up(tepi); bdu=.0016*np.exp(-((tpu+.003)/.0028)**2)
jala('topi_baja',np.maximum.reduce([dcu-.0036-bdu,-(dcu-.0004),tpu]),6000,2,int((-.10*k-lo[1])/h))
# 4. tudung rantai, menggantung di atas topi baja dan bahu
isi=np.minimum.reduce([np.maximum(dc-.0036,tepi),np.maximum(tp,bawah),outer*1.0,d0]); isi=np.where(kerah>.0,np.minimum.reduce([np.maximum(dc-.0036,tepi),np.maximum(tp,bawah),d0]),isi)
dm=np.minimum(tutup(isi,.055,.005),isi); w=np.clip((-.09*k-Y)/.10,0,1)
dm=np.minimum(S(dm,.004),isi)-.0006-w*np.clip(.0028+.0018*noise+.0026*np.sin(ang*13+1.4*noise),0,.009)
muka2=(np.sqrt((xk/.053)**2+((yk+.021)/.064)**2)-1)*.053*k; buka2=np.where(Z>0,-muka2,-1.)
klim=np.where(Y>-.10*k,-.05,np.sqrt(X**2+(Y+.172*k)**2+(Z+.015)**2)-.222*k+.004*noise)
rantai=np.maximum.reduce([dm-.0050,-(dm+.0010),buka2,klim]); tik('rantai');jala('tudung_rantai',rantai,12000)
luar=np.maximum(dm-.0050,klim); np.savez_compressed(f'medan_{s}.npz',luar=luar,gam=outer,lo=lo,h=h,d0=d0)
# ---------- badan untuk ditampilkan ----------
# manekin: ratakan detail dada dan haluskan sebelum dipotong
Vb=np.array(body.vertices); A=trimesh.graph.edges_to_coo(body.edges_unique,count=len(Vb)).tocsr(); A=A+A.T; deg=np.maximum(np.asarray(A.sum(1)).ravel(),1)
cand=(Vb[:,1]<-.24*k)&(Vb[:,1]>-.46*k)&(np.abs(Vb[:,0])>.05)&(np.abs(Vb[:,0])<.15)
sel=np.where((Vb[:,1]<-.19*k)&(Vb[:,1]>YB-.02))[0]
for _ in range(6):
    q=((Vb[sel]-lo)/h).T; fv=N.map_coordinates(medan_badan,q,order=1,mode='nearest'); g=np.stack([N.map_coordinates(np.gradient(medan_badan,h,axis=a),q,order=1,mode='nearest') for a in range(3)],1); g/=np.maximum((g**2).sum(1,keepdims=True),.25); Vb[sel]-=np.clip(fv,-.01,.01)[:,None]*g*.7
body.vertices=Vb; trimesh.smoothing.filter_taubin(body,lamb=.5,nu=.53,iterations=6); bm=potong(body); es=trimesh.creation.icosphere(subdivisions=3,radius=.0150*k)
def tambah(name,ms):
    V=[];N_=[];F=[];o=0
    for m in ms: V.append(np.array(m.vertices));N_.append(np.array(m.vertex_normals));F.append(np.array(m.faces)+o);o+=len(m.vertices)
    lapis[name]=(np.concatenate(V),np.concatenate(N_),np.concatenate(F)); print(name,len(np.concatenate(F)))
# haluskan sedikit supaya seperti manekin
bm=trimesh.graph.smooth_shade(bm,angle=.9); tambah('manekin',[bm]+[es.copy().apply_translation(eyL*[sg,1,1]) for sg in(1,-1)])
np.save(f'lapis_{s}.npy',np.array([lapis,dict(mata=eyL,puncak=top,k=k,YB=YB)],dtype=object),allow_pickle=True)
