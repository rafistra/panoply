import sys; sys.path[:0]=['/home/claude/zirah/bengkel/norman']; sys.path.insert(0,'/home/claude/zirah/bengkel/templar'); from common import *
import helpers as Bt
D_=D0+'t1283/'; J=dict(np.load(D_+'kain.npy',allow_pickle=True).item()); Ja=np.load(T0_+'kain_a.npy',allow_pickle=True).item(); J.update(Ja); jb=J['jubah__wolgelap']
c_=jb[0][jb[2]].mean(1); tb_=(np.abs(c_[:,0])<np.where(c_[:,1]>-.66,.192,.30)) ; jbb=(jb[0],jb[1],jb[2][tb_])
with antre(): D=Benda([jbb],.004,(-.36,-1.68,-.34),(.36,-.05,.34)); A_=Benda([jb],.005,(-.50,-1.68,-.42),(.50,.05,.36))
A_.d=np.abs(A_.d); J['jubah__wolgelap']=jb[:3]+(None,teduh(dict(X=jb[0],F=jb[2]),A_,.9,(.42,.38,.36)))
import scipy.sparse as sp_
jp=J['jubah__pinggir']; Xp,Np,Fp=jp[:3]; up,ip=np.unique(np.round(Xp,5),axis=0,return_inverse=True); ip=ip.ravel(); fp=ip[Fp]; Ap=sp_.coo_matrix((np.ones(fp.size),(fp.ravel(),np.roll(fp,-1,1).ravel())),shape=(len(up),)*2).tocsr(); Ap=((Ap+Ap.T)>0).astype(float); gp=np.maximum(np.asarray(Ap.sum(1)).ravel(),1)[:,None]; np_=np.zeros_like(up); np.add.at(np_,ip,Np); np_/=np.maximum(np.linalg.norm(np_,axis=1,keepdims=True),1e-9)
for _ in range(14): up=up+.6*((Ap@up)/gp-up); up=up-.55*((Ap@up)/gp-up)
up=up+np_*.0016; J['jubah__pinggir']=(up[ip],Np,Fp)+tuple(jp[3:])
k=Kaku(); sabuk_pinggang(k,D,'sabuk','kulit',y=-.578,lb=.0105,ujung=.30); Kk={n:m[:3] for n,m in k.hasil().items()}; J.update(Kk)
# pisau makan bersarung, tergantung di sabuk sisi kiri
k=Kaku(); a=np.radians(58); rr=np.arange(.34,.08,-.0008); d=np.array([np.sin(a),0,np.cos(a)]); yy=np.linspace(-.590,-.800,30); R=np.array([rr[np.argmax(D.at(np.array([0,y,-.01])+rr[:,None]*d)<.0065)] for y in yy]); R=np.maximum.accumulate(R)*1.; R=np.maximum(N.gaussian_filter1d(R,2.),R); ax=np.array([0,-1.,0]); p0=np.array([0,yy[0],-.01])+d*(R[0]+.004); p1=np.array([0,yy[-1],-.01])+d*(R[-1]+.006); dr=u_(p1-p0); t=np.array([np.cos(a),0,-np.sin(a)]); n_=u_(np.cross(t,dr)); n_*=np.sign(n_@d); 
jr=min(((p0+dr*s-(np.array([0,(p0+dr*s)[1],-.01])+d*(np.interp((p0+dr*s)[1],yy[::-1],R[::-1])+.0045)))@d) for s in np.linspace(0,.19,20)); p0=p0-d*jr
def bilah(nm,s0,s1,w0,w1,tb,ns=12):
    s=np.linspace(s0,s1,ns); w=np.interp(s,[s0,s1],[w0,w1]); q=np.linspace(0,2*np.pi,18); S=np.stack([p0+dr*x+np.cos(q)[:,None]*t*ww+np.sin(q)[:,None]*n_*tb*(.6+.4*ww/w0) for x,ww in zip(s,w)]); k.tambah(nm,kisi(S)) if 0 else None; m=kisi(S); c=np.repeat(np.array([p0+dr*x for x in s]),18,0); m=m if ((m[0]-c)*m[1]).sum()>0 else (m[0],-m[1],m[2][:,::-1]); k.tambah(nm,m)
    for e,z in((0,-1),(-1,1)): V=np.r_[S[e],[S[e].mean(0)]]; f=np.array([[i,i+1,18] for i in range(17)]); nn=np.tile(dr*z,(19,1)); fn=np.cross(V[f[:,1]]-V[f[:,0]],V[f[:,2]]-V[f[:,0]]).sum(0); k.tambah(nm,(V,nn,f if fn@(dr*z)>0 else f[:,::-1]))
bilah('pisau__sarung',.030,.190,.0135,.0055,.0045); bilah('pisau__gagangp',-.050,.034,.0085,.0095,.0070); bilah('pisau__logamp',-.054,-.050,.0095,.0095,.0078,3); bilah('pisau__logamp',.188,.194,.0060,.0050,.0050,3)
for s in(-1,1): k.pipa('pisau__kulit',np.array([p0+dr*.045+t*s*.0125+n_*.002,p0+dr*.018+t*s*.013+n_*.004,p0-dr*(p0[1]+.572)*-1*0+np.array([0,-.578-p0[1],0])+t*s*.008+n_*.0055,np.array([p0[0],-.565,p0[2]])+t*s*.004+n_*.004]),.0014,False,6)
J.update({n:m[:3] for n,m in k.hasil().items()})
if os.path.exists(D_+'mantel.npz'):
    dm=dict(np.load(D_+'mantel.npz')); X,F=dm['X'],dm['F']; dm=rapikan_tepi(dm,lambda X:X[:,1]>-.24,None,n=8)
    with antre(): Am=Benda([(dm['X'],nor(dm['X'],F),F),jb],.006,(-.62,-1.70,-.62),(.62,.05,.40))
    # haluskan lipatan kecil di tepi leher dekat tali
    import scipy.sparse as sp
    X=dm['X']; F=dm['F']; rr=dm['r']; ww=np.clip((rr.min()+.075-rr)/.03,0,1)*np.clip((np.abs(dm['al'])-.45)/.15,0,1); mt=sp.coo_matrix((np.ones(F.size),(F.ravel(),np.roll(F,-1,1).ravel())),shape=(len(X),)*2).tocsr(); mt=((mt+mt.T)>0).astype(float); gg=np.maximum(np.asarray(mt.sum(1)).ravel(),1)[:,None]
    ed=np.sort(np.r_[F[:,:2],F[:,1:],F[:,[2,0]]],1); ue,ce=np.unique(ed,axis=0,return_counts=True); be=ue[ce==1]; tp=np.zeros(len(X),bool); tp[be]=True; mb=sp.coo_matrix((np.ones(len(be)*2),(np.r_[be[:,0],be[:,1]],np.r_[be[:,1],be[:,0]])),shape=(len(X),)*2).tocsr(); gb=np.maximum(np.asarray(mb.sum(1)).ravel(),1)[:,None]
    with antre(): Dj=padat(Benda([jb,MANEKIN['manekin']],.004,(-.30,-.60,-.30),(.30,-.05,.30)))
    for _ in range(40):
        Y=np.where(tp[:,None],(mb@X)/gb,(mt@X)/gg); X=X+(Y-X)*(ww*.6)[:,None]; q=ww>0; X[q]+=Dj.grad(X[q])*np.clip(.0055-Dj.at(X[q]),0,.003)[:,None]
    dm['X']=X
    Am.d=np.abs(Am.d); Jm=kain_jala(dm,'mantel',bahan='wolm',D=Am); 
    # tali pengikat di dada
    al,r=dm['al'],dm['r']; a=dm['X'][(al>.97)&(r<r.min()+.02)].mean(0); b=dm['X'][(al<-.97)&(r<r.min()+.02)].mean(0); q=np.linspace(0,1,40)[:,None]; p=a*(1-q)+b*q; p[:,1]-=.026*np.sin(np.pi*q[:,0]); 
    with antre(): D=padat(Benda([jb,MANEKIN['manekin']],.004,(-.24,-.60,-.30),(.24,-.05,.30)))
    for _ in range(60):
        f=D.at(p); p[1:-1]+=(D.grad(p)*np.clip(.0045-f,-.002,.004)[:,None])[1:-1]; p[1:-1]=.6*p[1:-1]+.2*(p[2:]+p[:-2])
    for _ in range(8): p[1:-1]+=(D.grad(p)*np.clip(.0040-D.at(p),0,.004)[:,None])[1:-1]
    k=Kaku(); k.pipa('mantel__tali',p,.0026,False,8); [k.bola('mantel__tali',c+[0,0,.003],.0055,(1,1,.8),2) for c in(p[0],p[-1])]; J.update(Jm); J.update({n:m[:3] for n,m in k.hasil().items()})
np.save(D_+'kaku.npy',np.array([J,{}],dtype=object),allow_pickle=True); print({n:len(m[2]) for n,m in J.items()},sum(len(m[2]) for m in J.values()))
