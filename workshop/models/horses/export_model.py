"""kuda + perlengkapan -> page/horses/<pose>.json (Int16 posisi, Int8 normal, Uint8 warna). python3 export_model.py [diam|serbu]"""
import sys,json,base64,os; sys.path.insert(0,'/home/claude/zirah/bengkel/horses')
from saddle import *; from pose import *; import fast_simplification as fs
from scipy.ndimage import gaussian_filter
KL='/home/claude/zirah/page/horses/'; os.makedirs(KL,exist_ok=True); b64=lambda a:base64.b64encode(a.tobytes()).decode()
def normal(v,f):
    n=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]); N=np.zeros_like(v,float); [np.add.at(N,f[:,k],n) for k in range(3)]; return u_(N)
def licin(v,f,sudut=42):       # pecah titik di lipatan tajam
    m=trimesh.Trimesh(v,f,process=False); m.merge_vertices(); s=trimesh.graph.smooth_shade(m,angle=np.radians(sudut)); return np.array(s.vertices),np.array(s.faces),np.array(s.vertex_normals)
rng=np.random.default_rng(5); R3=gaussian_filter(rng.normal(size=(24,64,56)),1.); R3/=R3.std(); 
def derau(p,s=.05):
    from scipy.ndimage import map_coordinates as mc; return mc(R3,((p*[1,1,1]+[.4,.1,1.4])/s%np.array(R3.shape)[None]).T,order=1,mode='wrap')
def bulu(v):                    # warna cokelat dengan kaki, moncong, dan ujung telinga hitam (posisi diam)
    x,y,z=v.T; dasar=np.array([88,46,27.]); atas=np.array([58,30,19.]); bawah=np.array([106,64,42.]); t=np.clip((y-.9)/.55,0,1)[:,None]; c=bawah*(1-t)+dasar*t; u=ss(0,.42,y-(1.10+np.clip(z-.05,0,.6)*1.0)); c=c*(1-u[:,None]*.55)+atas*u[:,None]*.55
    hitam=np.array([24,18,16.]); kd=1-ss(.38,.62,y+.02*derau(v)); k=kd*(z>-.6)+(1-ss(.46,.72,y+.02*derau(v)))*(z<=-.6); c=c*(1-k[:,None])+hitam*k[:,None]
    hz_=np.hypot(z-float(hz(690)),y-float(hy(545))); m=(1-ss(.07,.20,hz_))*(z>.7); c=c*(1-m[:,None]*.88)+np.array([34,26,24.])*m[:,None]*.88
    e=np.hypot(np.hypot((z-float(hz(501)))*.85,y-float(hy(309))),(np.abs(x)-.090)*.5); m=(1-ss(.020,.034,e)); c=c*(1-m[:,None]*.80)+np.array([20,14,12.])*m[:,None]*.80
    n=np.full(len(v),9.)
    for a_,b_,r_ in [(685,489,.0060),(690,493,.0078),(695,498,.0092),(698,505,.0104),(698,512,.0110),(694,520,.0106),(686,526,.0088),(677,528,.0064),(671,526,.0045)]: n=np.minimum(n,np.hypot(z-float(hz(a_)),y-float(hy(b_)))-r_)
    m=(1-ss(-.0045,.0020,n))*(np.abs(x)>.016); c=c*(1-m[:,None]*.88)+np.array([10,6,6.])*m[:,None]*.88
    M_=[(700,574),(682,578),(660,573),(636,563),(614,552),(597,545)]; l=np.full(len(v),9.)
    for a_,b_ in zip(M_[:-1],M_[1:]):
        A_=np.array([float(hz(a_[0])),float(hy(a_[1]))]);E_=np.array([float(hz(b_[0])),float(hy(b_[1]))])-A_;u_1=np.clip(((z-A_[0])*E_[0]+(y-A_[1])*E_[1])/(E_@E_),0,1);l=np.minimum(l,np.hypot(z-A_[0]-u_1*E_[0],y-A_[1]-u_1*E_[1]))
    m=1-ss(.0008,.0040,l); c=c*(1-m[:,None]*.75)+np.array([12,8,8.])*m[:,None]*.75
    d=(1-ss(.0,.10,y-.86-0*z))*(np.abs(x)<.08)*(z<-.5)*(z>-.9); c=c*(1-.35*d[:,None]); return np.clip(c*(1+.045*derau(v))[:,None],0,255)
BK_=dict(diam='stand',serbu='charge')   # pose -> nama berkas
def tulis(nm,cfg,tg=None,tapak=None):
    v,f,nb=utuh(); W=bobot_halus(v,f); R=Rangka(cfg); p=rapikan(R(v,W),f,W) if nm!='diam' else v; N=normal(p,f); C=bulu(v); B={}
    def isi(k,v,f,n,c): B.setdefault(k,[]).append((np.asarray(v,float),np.asarray(f),np.asarray(n,float),np.broadcast_to(np.asarray(c,float),(len(v),3))))
    kp=(p[:,1]>1.35)&(p[:,2]>.62)&(v[:,2]>.60); fk=kp[f].all(1); t=cKDTree(p)     # kepala lebih rapat
    def seder(ff,rasio):
        i,g=np.unique(ff,return_inverse=True); return fs.simplify(p[i].astype(np.float32),g.reshape(-1,3).astype(np.int32),rasio,agg=3)
    for bag,(fk_,o_,tg_) in dict(b=(f[(f<nb).all(1)],0,42000),k=(f[(f>=nb).all(1)],nb,46000)).items():
        vs,gs=(p[:nb],fk_) if bag=='b' else (p[nb:],fk_-nb); pp_,ff_=fs.simplify(vs.astype(np.float32),gs.astype(np.int32),1-tg_/len(gs),agg=1 if bag=='k' else 2); d,i=cKDTree(vs).query(pp_); isi('kuda',pp_,ff_,N[i+o_],C[i+o_])
    for k,(z,x,dp) in dict(DK=(float(pz(624.5)),.122,1),DN=(float(pz(624.5)),.122,1),BK=(float(pz(817)),.12,0),BN=(float(pz(817)),.12,0)).items():
        a,b=kuku(z,x,1 if k[1]=='K' else -1,dp); w=np.array([46,40,36.])
        for nmb,m,c in (('kuku',a,w),('tapal',b,(120,118,116))): q,g,_=licin(*betul(m[0],m[1])); 
        q,g,n=licin(*betul(*a)); isi('kuku',R.kaku(q,k+'4'),g,normal(R.kaku(q,k+'4'),g),w*(1+.18*np.sin(q[:,1:2]*420)*.5)); q,g,_=licin(*betul(*b)); q=R.kaku(q,k+'4'); isi('tapal',q,g,normal(q,g),(120,118,116))
    for s in (1,-1):
        a,g,dl=telinga(s); q=R.kaku(a,'kepala'); c=np.where(dl[:,None]>0,np.array([58,38,30.]),np.array([78,42,26.])); tp=ss(1.99,2.05,a[:,1])[:,None]; c=c*(1-tp*.8)+np.array([22,17,15.])*tp*.8; isi('kuda',q,g,normal(q,g),c)
        a,g,w_=mata(s); q=R.kaku(a,'kepala'); isi('mata',q,g,normal(q,g),w_)
    h=rambut(Kulit(p,f),lambda q:R(q),angin=.55 if nm!='diam' else 0.); isi('rambut',h[0],h[1],normal(h[0],h[1]),np.outer(h[2],(27,21,19)))
    O,_=semua(p,f,lambda P:R.kaku(P,'kepala'))
    if tg is not None: O2,_=semua(p,f,lambda P:R.kaku(P,'kepala'),ujung_kendali=tg,tapak=tapak); O.update(tali_n=O2['tali_kaki'],sanggurdi_n=O2['sanggurdi'],kendali_n=O2['kendali'])
    if nm!='diam': [O.pop(k) for k in ('tali_kaki','sanggurdi','kendali')]
    wr=dict(alas=(206,196,176),dudukan=(84,56,38),busur=(62,40,28),perut=(70,47,33),dada=(60,40,28),besi=(150,148,145),tali_kaki=(64,42,30),sanggurdi=(128,126,124),kekang=(50,33,24),besi_kekang=(150,149,147),kendali=(54,36,26))
    for k,L in O.items():
        for a,g in L:
            q,g,n=licin(a,g); isi(k,q,g,n,np.array(wr[{'tali_n':'tali_kaki','sanggurdi_n':'sanggurdi','kendali_n':'kendali'}.get(k,k)],float)*(1+.06*derau(q,.03))[:,None])
    J={};tot=0
    for k,L in B.items():
        o=np.cumsum([0]+[len(a[0]) for a in L]); V=np.vstack([a[0] for a in L]); F_=np.vstack([a[1]+o[i] for i,a in enumerate(L)]); Nn=np.vstack([a[2] for a in L]); Cc=np.vstack([a[3] for a in L]); tot+=len(F_)
        J[k]=dict(p=b64(np.round(V*8000).astype('<i2')),n=b64(np.round(np.clip(Nn,-1,1)*127).astype(np.int8)),c=b64(np.round(np.clip(Cc,0,255)).astype(np.uint8)),i=b64(F_.astype('<u4' if len(V)>65535 else '<u2')),b=4 if len(V)>65535 else 2)
    json.dump(dict(skala=8000,bagian=J),open(KL+BK_.get(nm,nm)+'.json','w'),separators=(',',':')); print(nm,tot,os.path.getsize(KL+BK_.get(nm,nm)+'.json')//1000,'KB',{k:len(L) for k,L in B.items()}); np.savez(f'/home/claude/zirah/bengkel/horses/hasil_{nm}.npz',**{k+'|'+x:np.vstack([a[j]+(o_ if j==1 else 0) for a,o_ in zip(L,np.cumsum([0]+[len(a[0]) for a in L]))]) for k,L in B.items() for j,x in ((0,'v'),(1,'f'))})
def penunggang(pose,L=.752,dz=.275):  # letak tangan kiri dan telapak kaki penunggang pada koordinat kuda
    sys.path.insert(0,'/home/claude/zirah/rapi'); from base import baca; H=baca('templar1170_kuda',pose); off=np.array([0,-1.6511-L,dz]); c=H['celana__rantai']; r=c['r']; T={}
    for nm,sd in (('ki',1),('ka',-1)): k=(np.sign(r[:,0])==sd)&(r[:,1]<r[:,1].min()+.03); q=c['p'][k]-off; b=(r[k][:,2]>.04)&(r[k][:,2]<.12); m=q[b].mean(0); T[nm]=(np.array([m[0],q[b][:,1].min()-.006,m[2]]),q[q[:,2].argmax()]-q[q[:,2].argmin()])
    m=H['mitten__rantai']; h=(m['p'][m['r'][:,0]>0]-off).mean(0); return h,T
if __name__=='__main__':
    for nm in sys.argv[1:] or ('diam','serbu'): h,T=penunggang('naik' if nm=='diam' else 'serbu'); print(h.round(3),T['ki']); tulis(nm,DIAM if nm=='diam' else serbu(),h,T)
