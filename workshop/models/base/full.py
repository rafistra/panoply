import numpy as np, trimesh, json, sys, time
from scipy import ndimage as N
from scipy.spatial import cKDTree
from skimage.measure import marching_cubes
import fast_simplification as fs
from human_body import tubuh,G,tri
s=sys.argv[1]; k={'male':1.,'female':.945}[s]; v=tubuh(s); T0=time.time(); tik=lambda a:print('   ',a,round(time.time()-T0,1),flush=True)
Fb=tri(G['body']); cen=lambda g:v[np.unique(np.concatenate([np.array(q) for q in G[g]]))].mean(0)
ss=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
# ---------- pose: lengan turun ----------
W=json.load(open('mh/makehuman/data/rigs/default_weights.mhw'))['weights']; wa=np.zeros(len(v)); wf=np.zeros(len(v))
for b,q in W.items():
    if b[-2:] not in('.L','.R'): continue
    n=b[:-2]; f=1. if n.startswith(('upperarm','lowerarm','wrist','metacarpal','finger')) else .55 if n.startswith('shoulder') else .18 if n.startswith('clavicle') else 0
    if f:
        q=np.array(q); wa[q[:,0].astype(int)]+=f*q[:,1]
        if n.startswith(('lowerarm','wrist','metacarpal','finger')): wf[q[:,0].astype(int)]+=q[:,1]
wa=np.clip(wa,0,1); wf=np.clip(wf,0,1); J={n:cen('joint-l-'+n) for n in('shoulder','elbow','hand','upper-leg','knee','ankle')}
d=J['elbow']-J['shoulder']; a0=np.degrees(np.arctan2(d[0],-d[1])); th=np.radians(a0-15.); print(s,'lengan awal',round(a0,1))
def putar(p,w,sg):
    a=-th*w*sg; q=p-J['shoulder']*[sg,1,1]; c,z=np.cos(a),np.sin(a); return np.stack([q[:,0]*c-q[:,1]*z,q[:,0]*z+q[:,1]*c,q[:,2]],1)+J['shoulder']*[sg,1,1]
def tekuk(p,w,sg,E,ang):   # siku sedikit ke depan
    a=-np.radians(ang)*w; q=p-E*[sg,1,1]; c,z=np.cos(a),np.sin(a); return np.stack([q[:,0],q[:,1]*c-q[:,2]*z,q[:,1]*z+q[:,2]*c],1)+E*[sg,1,1]
kiri=v[:,0]>0; vv=v.copy(); vv[kiri]=putar(v[kiri],wa[kiri],1); vv[~kiri]=putar(v[~kiri],wa[~kiri],-1)
E1=putar(J['elbow'][None],np.ones(1),1)[0]; H1=putar(J['hand'][None],np.ones(1),1); H1=tekuk(H1,np.ones(1),1,E1,-24)[0]
vv[kiri]=tekuk(vv[kiri],wf[kiri],1,E1,-24); vv[~kiri]=tekuk(vv[~kiri],wf[~kiri],-1,E1,-24); v=vv; J['elbow'],J['hand']=E1,H1
eye=np.unique(np.concatenate([np.array(q) for q in G['helper-l-eye']])); ey=v[eye].mean(0); b=np.unique(Fb); top=v[b][:,1].max(); hd=v[b][v[b][:,1]>top-.10]; zc=(hd[:,2].min()+hd[:,2].max())/2; O=np.array([0,ey[1],zc])
v=v-O; eyL=v[eye].mean(0); top-=ey[1]; J={n:p-O for n,p in J.items()}
def bahu(p,w):   # bahu rileks
    wb=ss((-.095*k-p[:,1])/(.075*k)); wx=np.maximum(w,ss((np.abs(p[:,0])-.040*k)/(.120*k))*ss((p[:,1]+.62*k)/(.25*k))); q=p.copy(); q[:,1]-=wb*(.022*k+.010*k*wx); return q
v=bahu(v,wa); 
for n in J: J[n]=bahu(J[n][None],np.array([1. if n in('shoulder','elbow','hand') else 0.]))[0]
yF=v[b][:,1].min(); yH,yK,yA=J['upper-leg'][1],J['knee'][1],J['ankle'][1]; yW=yH+(J['shoulder'][1]-yH)*.36; yC=yH-.075*k; fdir=J['hand']-J['elbow']; fdir/=np.linalg.norm(fdir)
print({n:p.round(3).tolist() for n,p in J.items()},'kaki',round(yF,3),'pinggang',round(yW,3))
# ---------- alat medan jarak ----------
class Grid:
    def __init__(g,lo,hi,h):
        g.lo=np.array(lo,float); g.h=h; g.n=np.ceil((np.array(hi)-g.lo)/h).astype(int); ax=[(g.lo[i]+np.arange(g.n[i])*h).astype(np.float32) for i in range(3)]; g.X,g.Y,g.Z=np.meshgrid(*ax,indexing='ij',copy=False)
    def S(g,f,m): return N.gaussian_filter(f,m/g.h)
    def at(g,f,p): return N.map_coordinates(f,((np.asarray(p)-g.lo)/g.h).reshape(-1,3).T,order=1,mode='nearest')
    def ke(g,f,q):   # ambil medan f milik kisi g pada titik-titik kisi q
        o=np.empty(q.X.shape,np.float32)
        for i in range(0,o.shape[0],24): t=np.s_[i:i+24]; o[t]=N.map_coordinates(f,[(q.X[t]-g.lo[0])/g.h,(q.Y[t]-g.lo[1])/g.h,(q.Z[t]-g.lo[2])/g.h],order=1,mode='constant',cval=.2)
        return o
    def tutup(g,d,r,sm=.004,kas=2,ulang=False):   # jembatani cekungan sampai jari-jari r (dihitung di kisi kasar)
        q=N.gaussian_filter(d,.6)[::kas,::kas,::kas] if kas>1 else d; h=g.h*kas; pd=int(r/h)+3 if r>.1 else 0; q=np.pad(q,pd,constant_values=1.) if pd else q; o=N.distance_transform_edt(q>0)*h; z=(N.distance_transform_edt(o<r)*h); e=(r-z).astype(np.float32)
        e=N.gaussian_filter(e,max(sm,h*.6)/h)
        if ulang: c=e<0; e=(N.distance_transform_edt(~c)-N.distance_transform_edt(c)).astype(np.float32)*h; e=N.gaussian_filter(e,sm/h)   # jarak penuh, tidak jenuh di r
        if pd: e=e[pd:-pd,pd:-pd,pd:-pd]
        if kas>1:
            o=np.empty(d.shape,np.float32); y_,z_=np.arange(d.shape[1])/kas,np.arange(d.shape[2])/kas
            for i in range(0,d.shape[0],24): o[i:i+24]=N.map_coordinates(e,np.meshgrid(np.arange(i,min(i+24,d.shape[0]))/kas,y_,z_,indexing='ij'),order=1,mode='nearest')
            e=o
        return e.astype(np.float32)
    def jarak(g,mesh,sel=None,np_=600000):
        a=mesh.faces if sel is None else mesh.faces[sel]; m=trimesh.Trimesh(mesh.vertices,a,process=False); pt,fi=trimesh.sample.sample_surface(m,np_,seed=1); nr=m.face_normals[fi]
        ij=np.round((pt-g.lo)/g.h).astype(int); ok=((ij>=0)&(ij<g.n)).all(1); ku=np.zeros(g.n,bool); ku[tuple(ij[ok].T)]=True; e=N.distance_transform_edt(~ku).astype(np.float32)*g.h; return e,ku,pt[ok],nr[ok]
def bertanda(g,mesh):
    e,ku,pt,nr=g.jarak(mesh,np_=900000); tb=N.binary_dilation(ku); l=N.label(~tb)[0]; dl=~tb&(l!=l[0,-1,0]); d=np.where(dl,-e,e); m=e<.018; Q=np.stack([g.X[m],g.Y[m],g.Z[m]],1); dd,ii=cKDTree(pt).query(Q,workers=-1); d[m]=np.where(((Q-pt[ii])*nr[ii]).sum(1)<0,-dd,dd); return d.astype(np.float32)
def tapis(g,mesh,sel,d0):   # jarak hanya ke sebagian tubuh (lengan atau badan)
    e,ku,pt,nr=g.jarak(mesh,sel); m=e<.055; Q=np.stack([g.X[m],g.Y[m],g.Z[m]],1); dd,_=cKDTree(pt).query(Q,workers=-1); e[m]=dd; return e
lapis={}
def jala(g,name,f,target,y0=None,zz=1):
    if y0 is not None: i0=int((y0-g.lo[1])/g.h); f=f[:,i0:]
    else: i0=0
    v_,f_,_,_=marching_cubes(f,0,spacing=(1.,)*3); f_=f_[:,::-1].astype(np.int32); v_,f_=fs.simplify(v_.astype(np.float32),f_,target_reduction=max(0,1-target/len(f_)))
    m=trimesh.Trimesh(v_,f_,process=False); comp=trimesh.graph.connected_components(m.face_adjacency,nodes=np.arange(len(m.faces))); keep=np.concatenate([c for c in comp if len(c)>60]); m.update_faces(np.isin(np.arange(len(m.faces)),keep)); m.remove_unreferenced_vertices()
    q=m.vertices; nn=np.stack([N.map_coordinates(np.gradient(f,axis=i),q.T,order=1) for i in range(3)],1); nn/=np.maximum(np.linalg.norm(nn,axis=1,keepdims=True),1e-9)
    if (m.face_normals*nn[m.faces].mean(1)).sum()<0: m.faces=m.faces[:,::-1]
    st=1. if zz==1 else np.array([(a//zz-1)/(a-1) for a in f.shape]); lapis[name]=(np.array(q)*st*g.h+g.lo+[0,i0*g.h,0],nn,np.array(m.faces)); print(name,len(m.faces),round(float((m.face_normals*nn[m.faces].mean(1)).sum(1).mean()),3),flush=True)
mx=lambda *a:np.maximum.reduce(a); mn=lambda *a:np.minimum.reduce(a)
body=trimesh.Trimesh(v,Fb,process=False); aw=wa[Fb].mean(1)>.5
# ================= kisi besar: seluruh badan =================
g=Grid([-.47,yF-.04,-.40],[.47,.16,.40],.004); X,Y,Z=g.X,g.Y,g.Z; print('kisi',g.n,g.n.prod()/1e6)
d0=bertanda(g,body); eA=tapis(g,body,aw,d0); eT=tapis(g,body,~aw,d0); dl=d0<0; dA=np.where(dl&(eA<eT),d0,eA); dT=np.where(dl&(eT<=eA),d0,eT); tik('jarak')
rng=np.random.default_rng(3); no=N.zoom(rng.standard_normal(tuple(a//6+2 for a in g.n)).astype(np.float32),6,order=1)[tuple(slice(0,a) for a in g.n)]; no=g.S(no,.02); no/=no.std()
ang=np.arctan2(X,Z+.01)
# dada dan pinggul diratakan seperti manekin toko
ds=g.S(g.tutup(dT,.040,.006),.012); wd=np.maximum(ss((-.225*k-Y)/.05)*ss((Y-(yW-.06))/.05)*ss((Z-.0)/.03),ss((yW-.06-Y)/.06)*ss((Y-(yC-.05))/.06)*.8)*ss((.21*k-np.abs(X))/.04)
dT=(dT*(1-wd)+ds*wd).astype(np.float32); halus=np.where(wd>0,dT,d0); dekat=eA<eT; eA8=eA.copy(); wd8=wd[::2,::2,::2].copy(); wvv=lambda p:N.map_coordinates(wd8,((p-g.lo)/(2*g.h)).T,order=1,mode='nearest'); tik('halus')
# 1. celana rantai: dua kaki terpisah, tinggi di sisi luar
kk=np.minimum(g.S(g.tutup(dT,.014,.003,1),.003),dT+.002); kp=np.minimum(g.S(g.tutup(dT,.035,.004),.007)-.001,dT+.001); wp=ss((yA+.050*k-Y)/.05); kk=kk*(1-wp)+kp*wp; del kp,wp; batas=Y-(yC-.015+np.clip(np.abs(X)-.02,0,.12)*1.45)
jala(g,'celana_rantai',mx(kk-.0068-.0012*np.clip(no,-1,2),-(kk-.0004),batas,.004-np.abs(X)),13000)
jala(g,'braies',mx(kk-.0044-.0006*np.clip(no,-1,1.5)-.0008*np.sin(ang*21+no),-(kk+.0120),Y-(yC+.168*k),yC-.150*k-Y),5000)
jala(g,'ikat_lutut',mx(kk-.0105,-(kk-.0055),np.abs(Y-(yK-.055*k))-.0065),2400)
# 2. gambeson
def jatuh(f,y0):   # kain tergantung: di bawah y0 tidak pernah menekuk masuk lagi
    i=int((y0-g.lo[1])/g.h)+1; f[:,:i]=np.minimum.accumulate(f[:,:i][:,::-1],axis=1)[:,::-1]; return f
rok=lambda y1:ss((yW-Y)/(yW-y1))
def slit(y0,lb): return np.where(Y<y0,(.004+lb*(y0-Y))-np.abs(X),-1.)       # belahan depan dan belakang untuk berkuda
tT=np.minimum(g.S(g.tutup(np.maximum(dT,Y+.106*k),.060,.004,2,True),.010),g.S(dT,.006)+.008); rk=g.tutup(np.maximum(dT,Y-(yH+.03)),.14,.012,3,True); rkJ=g.tutup(np.maximum(dT,Y-(yH+.03)),.20,.016,4,True); tik('rok')
hemG=yK+.050*k; bd=np.minimum(tT,rk+.002)-.0135-.026*rok(hemG)*(1+.10*no); bd=jatuh(bd,yH+.02); bd=np.where(Y<yH+.05,g.S(bd,.006),bd); bd=np.maximum(bd,.047*ss((-.340*k-Y)/.08)-eA).astype(np.float32)
def kelepak(off): return np.maximum(*[ (sg*X-J['hand'][0])*fdir[0]+(Y-J['hand'][1])*fdir[1]+(Z-J['hand'][2])*fdir[2]-off for sg in(1,-1)])
ln=g.S(dA,.004)-.0115; gb=g.S(np.minimum(bd,ln),.005); gb=np.minimum(gb,np.minimum(bd,ln)+.002)
kerah=Y-(-.136*k-.16*np.clip(Z,-.06,.10)); mg=lambda o:np.where(dekat,kelepak(o),-1.).astype(np.float32)
jala(g,'gambeson',mx(gb,-(gb+.0085),kerah,hemG-Y,mg(0.),np.where(np.abs(X)<.12,slit(yC-.08,.045),-1.)),15000); tik('gambeson')
# 3. baju rantai
hemR=yK+.115*k; lip=np.clip(.0016+.0014*no+.0020*np.sin(ang*16+1.5*no)*ss((yW-Y)/.25),0,.006); hb=gb-.0070-lip
jala(g,'baju_rantai',mx(hb,-(gb-.0008),Y-(-.150*k-.16*np.clip(Z,-.06,.10)),hemR-Y,mg(-.014),np.where(np.abs(X)<.12,slit(yC-.07,.060),-1.)),17000); tik('baju rantai')
hbB=mx(hb,Y-(-.150*k-.16*np.clip(Z,-.06,.10)))
import gc
del eA,eT,dl,kk,batas,ds,ln,tT; gb_s=gb; gc.collect()
# ================= kisi kepala =================
h=.003; g2=Grid([-.33,-.53*k,-.22],[.33,top+.13,.24],h); X2,Y2,Z2=g2.X,g2.Y,g2.Z; e0=bertanda(g2,body)
for sg in(1,-1): e0=np.minimum(e0,np.sqrt((X2-sg*eyL[0])**2+(Y2-eyL[1])**2+(Z2-eyL[2])**2).astype(np.float32)-.0150*k)
S=g2.S; d=np.where(Y2>-.115*k,np.maximum(e0,np.abs(X2)-.0795*k),e0); xk,yk,zk=X2/k,Y2/k,Z2/k; ang2=np.arctan2(X2,Z2+.02); n2=S(rng.standard_normal(g2.n).astype(np.float32),.022); n2/=n2.std(); T=lambda f,r,sm=.004:g2.tutup(f,r,sm,1)
dhi=np.maximum(d,-.150*k-Y2); dh=np.minimum(S(T(dhi,.040),.004),dhi+.0025); muka=(np.sqrt((xk/.066)**2+((yk+.043)/.081)**2)-1)*.066*k; bawah=(-.085-.20*np.clip(-zk-.02,0,.05))*k-Y2; tp=dh-.0075
kain=mx(tp,-(dh-.0008),np.where(Z2>-.005,-muka,-1.),bawah); dk=S(T(np.maximum(d,-.122*k-Y2),.06),.003); dk=np.minimum(dk,np.maximum(d,-.122*k-Y2)+.001)
kain=np.minimum(kain,mx(dk-.0040,-(dk-.0004),np.abs(zk-.030+.22*(yk+.07))*k-.0085,Y2+.055*k)); jala(g2,'topi_kain',kain,8000)
dci=np.minimum(np.maximum(tp,-.02*k-Y2),np.maximum(d,-.02*k-Y2)); dc=np.minimum(S(T(dci,.06),.007),dci+.0004); tepi=(.036-.42*np.clip(.085-zk,0,.17))*k-Y2
i0=int((-.10*k-g2.lo[1])/h); up=lambda f:N.zoom(f[:,i0:],2,order=1); dcu,tpu=up(dc),up(tepi); gk=Grid([0,0,0],[.01]*3,h); gk.lo=g2.lo+[0,i0*h,0]
jala(gk,'topi_baja',mx(dcu-.0036-.0016*np.exp(-((tpu+.003)/.0028)**2),-(dcu-.0004),tpu),6000,None,2); tik('topi baja')
hb2=g.ke(hbB,g2); gb2=g.ke(mx(gb,kerah),g2); isi=mn(np.maximum(dc-.0036,tepi),np.maximum(tp,bawah),d,hb2,gb2)
dm=np.minimum(T(isi,.055,.005),isi); w=np.clip((-.09*k-Y2)/.10,0,1); dm=np.minimum(S(dm,.004),isi)-.0006-w*np.clip(.0022+.0014*n2+.0022*np.sin(ang2*13+1.4*n2),0,.007)
muka2=(np.sqrt((xk/.053)**2+((yk+.021)/.064)**2)-1)*.053*k; klim=np.where(Y2>-.10*k,-.05,np.sqrt(X2**2+(Y2+.150*k)**2+(Z2+.015)**2)-.205*k+.004*n2)
jala(g2,'tudung_rantai',mx(dm-.0050,-(dm+.0010),np.where(Z2>0,-muka2,-1.),klim),12000); luar=np.maximum(dm-.0050,klim); tik('tudung')
# ================= jubah luar dan sabuk =================
del e0,d,kain,isi,dm,dhi,dh,dci,dc,tp,muka,muka2,bawah,tepi,dcu,tpu,hb2,gb2,n2,ang2,xk,yk,zk,w,dk,klim,X2,Y2,Z2,dA,d0,gb,gb_s; gc.collect()
lu=g2.ke(luar,g); hT=mx(bd-.0070-lip,Y+.10*k); shY=J['shoulder'][1]; dasar=mn(hT,lu,np.maximum(hbB,shY-.07*k-Y)); hL=dasar.copy(); del bd,wd; gc.collect(); hemJ=yK-.120*k
jb=np.minimum(g.S(g.tutup(np.maximum(dasar,Y+.10*k),.060,.014,2,True),.006),dasar+.001); jb-=.0045*ss((Y-yW-.08)/.06)
rk2=rkJ-.010;  pj=rok(hemJ)          # rok jubah lebih lebar, dengan lipatan
jb=np.minimum(jb,np.maximum(rk2,Y-(yW-.02)))-.0030-.030*pj; no2=g.S(no,.07); no2/=no2.std(); lp=pj**.8*(.12+.88*ss((np.abs(X)-.035)/.05))*(.0125*np.sin(ang*11+.9*no2)+.0050*np.sin(ang*23+1.1*no2)); del no2
pin=.016*np.exp(-((Y-yW)/.026)**2)-.013*np.exp(-((Y-yW-.060)/.034)**2)-.010*np.exp(-((Y-yW+.055)/.035)**2)+.0035*np.sin(ang*26+no)*np.exp(-((Y-yW)/.075)**2)
hl=ss((yW-.03-Y)/.05); jb=jb*(1-hl)+g.S(jb,.016)*hl; del hl; jb=g.S(jatuh((jb-lp+pin).astype(np.float32),yW-.075),.0045); jb=np.minimum(jb,hL-.0042); jb=np.where(Y<yW+.08,np.maximum(jb,.031-eA8),jb).astype(np.float32)
sab0=(jb-.0042).astype(np.float32)
import os
if os.path.exists('scabbard.json'):   # kain tertekan di bawah sarung pedang, tetapi tidak sampai menembus rantai
    Q=json.load(open('scabbard.json')); Mu,dr_,lu_=[np.array(Q[q]) for q in('mulut','arah','luar')]; ed=np.cross(dr_,lu_); P_=[X-Mu[0],Y-Mu[1],Z-Mu[2]]; pr=lambda n:P_[0]*n[0]+P_[1]*n[1]+P_[2]*n[2]
    a_,b_,c_=np.abs(pr(ed))-.026,np.abs(pr(lu_))-.004,np.maximum(-.01-pr(dr_),pr(dr_)-.76); ds_=np.sqrt(np.maximum(a_,0)**2+np.maximum(b_,0)**2+np.maximum(c_,0)**2); tk=.0105-ds_; kk_=.016; hh=np.clip(.5+.5*(tk-jb)/kk_,0,1); cv=jb*(1-hh)+tk*hh+kk_*hh*(1-hh); cv=np.where(ds_<.07,cv,jb)
    qs=Mu+np.linspace(0,.74,12)[:,None]*dr_; print('ruang sampai rantai mm',(g.at(hL,qs)*1000).round()); jb=np.minimum(cv,np.maximum(hL-.0030,jb)).astype(np.float32); del a_,b_,c_,ds_,tk,hh,cv,P_
xs=J['shoulder'][0]+.010*k; lengan=np.abs(X)-np.where(Y>J['shoulder'][1]-.17*k,xs+.10*np.clip((J['shoulder'][1]-.10*k-Y),0,.07),.5)
leher=(1-np.sqrt((X/(.120*k))**2+((Y+.140*k)/(.105*k))**2+((Z-.022)/(.125*k))**2))*.11
jala(g,'jubah',mx(jb,-(jb+.0095),lengan,leher,Y+.140*k,hemJ-Y,np.where(np.abs(X)<.16,slit(yC-.16,.060),-1.)),17000); tik('jubah')
sb=mx(jb-.0042,-(jb+.0012),np.abs(Y-yW)-.0150); lj=mx(jb-.0078,-(jb-.0014),np.abs(X-.022-.02*(yW-Y))-.0125,Y-yW,yW-.30*k-Y,-Z); jala(g,'sabuk',np.minimum(sb,lj),5200)
np.savez_compressed(f'medan2_{s}.npz',luar=luar,lo2=g2.lo,h2=h,kulit=np.minimum(np.where((lengan<0)&(leher<0),jb,.2),np.minimum(lu,hbB)).astype(np.float32),hL=hL.astype(np.float32),sab0=sab0,sab=(jb-.0042).astype(np.float32),lo=g.lo,h=g.h)
# ================= manekin =================
V=v.copy(); dl_=halus;  sel=np.where((V[:,1]<-.18*k)&(np.abs(V[:,0])<.21*k)&(wa<.4)&(V[:,1]>yC-.05))[0]; sel=sel[np.isin(sel,b)]
wv=wvv(V[sel])
for _ in range(6):
    p=V[sel]; fv=g.at(dl_,p); n_=np.stack([(g.at(dl_,p+np.eye(3)[a]*.006)-g.at(dl_,p-np.eye(3)[a]*.006))/.012 for a in range(3)],1); n_/=np.maximum((n_**2).sum(1,keepdims=True),.25); V[sel]-=np.clip(fv,-.01,.01)[:,None]*n_*.7*wv[:,None]
m=trimesh.Trimesh(V,Fb,process=False); m.remove_unreferenced_vertices(); trimesh.smoothing.filter_taubin(m,lamb=.5,nu=.53,iterations=5); es=trimesh.creation.icosphere(subdivisions=3,radius=.0150*k); M=[m]+[es.copy().apply_translation(eyL*[sg,1,1]) for sg in(1,-1)]; A=[];B=[];C=[];o=0
for q in M: A.append(np.array(q.vertices));B.append(np.array(q.vertex_normals));C.append(np.array(q.faces)+o);o+=len(q.vertices)
lapis['manekin']=(np.concatenate(A),np.concatenate(B),np.concatenate(C)); print('manekin',len(np.concatenate(C)))
np.save(f'lapis2_{s}.npy',np.array([lapis,dict(mata=eyL,puncak=top,k=k,lantai=yF,pinggang=yW)],dtype=object),allow_pickle=True); tik('selesai')
