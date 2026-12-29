# rangka lengan+jari, bobot kulit untuk tiap lapisan, sarung tangan, sabuk pedang, dan pose
import sys; sys.argv=['x','male']
import io,contextlib
src=open('penuh.py').read().split('# ================= kisi besar')[0]
with contextlib.redirect_stdout(io.StringIO()): exec(src)
v0=tubuh(s); Oa=O
def sendi(n):
    p=v0[np.unique(np.concatenate([np.array(q) for q in G['joint-l-'+n]]))].mean(0)[None]; w=np.ones(1); p=putar_(p); p=tekuk(p,w,1,E1a,-24)-Oa; return bahu(p,w)[0]
Sh0=v0[np.unique(np.concatenate([np.array(q) for q in G['joint-l-shoulder']]))].mean(0)
def putar_(p):
    a=-th; q=p-Sh0; c,z=np.cos(a),np.sin(a); return np.stack([q[:,0]*c-q[:,1]*z,q[:,0]*z+q[:,1]*c,q[:,2]],1)+Sh0
E1a=putar_(v0[np.unique(np.concatenate([np.array(q) for q in G['joint-l-elbow']]))].mean(0)[None])[0]
P={n:sendi(n) for n in ['shoulder','elbow','hand']+[f'finger-{i}-{k}' for i in range(1,6) for k in range(1,5)]}
P['shoulder']=J['shoulder'].copy()
print({k:P[k].round(3).tolist() for k in('shoulder','elbow','hand','finger-3-1','finger-3-4','finger-1-4')}, 'cek',np.abs(P['hand']-J['hand']).max())
# ---- tulang ----
nama=['badan']; induk=[-1]; pos=[np.zeros(3)]; mir=np.array([-1,1,1.])
for sd,sg in(('ki',1),('ka',-1)):
    o=len(nama); m=np.array([sg,1,1.])
    nama+= [f'lengan_{sd}',f'siku_{sd}',f'hasta_{sd}',f'tangan_{sd}']; induk+=[0,o,o+1,o+2]; pos+=[P['shoulder']*m,P['elbow']*m,(P['elbow']*.5+P['hand']*.5)*m,P['hand']*m]
    for i in range(1,6):
        for q in range(1,4): nama.append(f'jari{i}{q}_{sd}'); induk.append(o+3 if q==1 else len(nama)-2); pos.append(P[f'finger-{i}-{q}']*m)
pos=np.array(pos); nb=len(nama); ix={n:i for i,n in enumerate(nama)}
BW=np.zeros((len(v0),nb)); 
for bn,q in W.items():
    if bn[-2:] not in('.L','.R'): continue
    sd='ki' if bn[-1]=='L' else 'ka'; n=bn[:-2]; q=np.array(q); i=q[:,0].astype(int)
    t='siku_' if n=='lowerarm01' else 'hasta_' if n=='lowerarm02' else 'tangan_' if n.startswith(('wrist','metacarpal')) else f'jari{n[6]}{n[8]}_' if n.startswith('finger') else None
    if t: BW[i,ix[t+sd]]+=q[:,1]
BW/=np.maximum(BW.sum(1,keepdims=True),1); lw=np.clip(wa-BW.sum(1),0,1); ki=v[:,0]>0; BW[ki,ix['lengan_ki']]=lw[ki]; BW[~ki,ix['lengan_ka']]=lw[~ki]; BW[:,0]=np.clip(1-BW[:,1:].sum(1),0,1); BW/=BW.sum(1,keepdims=True)
# ---- arah tangan kiri ----
u=lambda a:a/np.linalg.norm(a)
lebar=u(P['finger-2-1']-P['finger-5-1']); maju=P['finger-3-1']-P['hand']; maju=u(maju-lebar*(maju@lebar)); telap=np.cross(lebar,maju); lk=P['finger-3-4']-P['finger-3-1']; telap*=np.sign(lk@telap); print('telapak menghadap',telap.round(2),'maju',maju.round(2),'lebar',lebar.round(2),'tangan',round(np.linalg.norm(P['finger-3-1']-P['hand']),3))
lapis_,info=np.load('lapis2_male.npy',allow_pickle=True); lapis_=dict(lapis_)
def putarke(a,c): a,c=u(a),u(c); w=np.cross(a,c); d_=a@c; K=np.array([[0,-w[2],w[1]],[w[2],0,-w[0]],[-w[1],w[0],0]]); return np.eye(3)+K+K@K/(1+d_)
def sumbu(ax,deg): ax=u(ax); t=np.radians(deg); K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]); return np.eye(3)+np.sin(t)*K+(1-np.cos(t))*K@K
def dunia(pose):
    R=[None]*nb;T=[None]*nb
    for i in range(nb):
        L=pose.get(nama[i],np.eye(3)); j=induk[i]
        if j<0: R[i],T[i]=L,pos[i]
        else: R[i]=R[j]@L; T[i]=R[j]@(pos[i]-pos[j])+T[j]
    return R,T
# ---- rapatkan jari: tangan santai, bukan terentang ----
def rapatkan():
    o={}; arah=u(P['finger-3-3']-P['finger-3-1'])
    for i in(2,4,5):
        d_=u(P[f'finger-{i}-3']-P[f'finger-{i}-1']); A=np.eye(3); q=u(d_-telap*(d_@telap)); r=u(arah-telap*(arah@telap)); a=np.degrees(np.arctan2(np.cross(q,r)@telap,q@r)); A=sumbu(telap,a*(.93 if i==2 else .96)); o[f'jari{i}1_ki']=A
    ap=np.cross(maju,telap)
    for i in range(2,6):
        for q,g_ in((1,10),(2,14),(3,8)): o[f'jari{i}{q}_ki']=sumbu(ap,g_+(3*(i-2) if q==1 else 0)-(8 if i==2 and q==1 else 0))@o.get(f'jari{i}{q}_ki',np.eye(3))
    o['jari11_ki']=sumbu(maju,-SG*8)@sumbu(telap,SG*-10)
    for n in list(o): o[n[:-2]+'ka']=np.diag(mir)@o[n]@np.diag(mir)
    return o
SG=1 if (np.cross(maju,lebar)@telap)>0 else -1
RP=rapatkan(); RR,TT=dunia(RP)
def pakai(a,B,n=None):
    o=np.zeros_like(a); on=np.zeros_like(a)
    for i in range(nb):
        w=B[:,i:i+1]
        if w.max()>1e-5:
            o+=w*((a-pos[i])@RR[i].T+TT[i])
            if n is not None: on+=w*(n@RR[i].T)
    return o if n is None else (o,on/np.maximum(np.linalg.norm(on,axis=1,keepdims=True),1e-9))
bu=np.unique(Fb); mv,mn_,mf=lapis_['manekin']; MW=np.zeros((len(mv),nb)); MW[:,0]=1; MW[:len(bu)]=BW[bu]; mv,mn_=pakai(np.asarray(mv),MW,np.asarray(mn_)); v=pakai(v,BW)
for i in range(1,6):
    for q in range(1,5): t_=ix[f'jari{i}{min(q,3)}_ki']; P[f'finger-{i}-{q}']=RR[t_]@(P[f'finger-{i}-{q}']-pos[t_])+TT[t_]
pos=np.array(TT)
# ---- sarung tangan rantai (kiri, lalu dicerminkan) ----
hw=BW[:,[i for i,n in enumerate(nama) if n.endswith('_ki') and n[:4] in('tang','jari','hast')]].sum(1); hv=v[b][hw[b]>.5]; lo_,hi_=hv.min(0)-.035,hv.max(0)+.035; gt=Grid(lo_,hi_,.002)
fc=v[Fb]; sel=((fc.max(1)>lo_-.02)&(fc.min(1)<hi_+.02)).all(1)&(hw[Fb].max(1)>.02); sub=trimesh.Trimesh(v,Fb[sel],process=False); dh=bertanda(gt,sub); X,Y,Z=gt.X,gt.Y,gt.Z
fd=u(P['hand']-P['elbow']); sj=(X-P['hand'][0])*fd[0]+(Y-P['hand'][1])*fd[1]+(Z-P['hand'][2])*fd[2]
c1=gt.S(gt.tutup(dh,.017,.004,2,True),.0035); c2=np.minimum(c1,dh+.0015); tb=.0262-.0180*ss((sj+.035)/.075)
rng=np.random.default_rng(5); nz=gt.S(rng.standard_normal(gt.n).astype(np.float32),.010); nz/=nz.std()
k_=c2-tb-.0009*nz; kulit=mx(k_,-(k_+.0046),-.078-sj)
pc=P['hand']*.42+P['finger-3-1']*.58; rel=lambda n:(X-pc[0])*n[0]+(Y-pc[1])*n[1]+(Z-pc[2])*n[2]
pm=np.maximum(np.sqrt((rel(maju)/.052)**2+(rel(lebar)/.040)**2)-1,0)*.04-np.where(np.sqrt((rel(maju)/.052)**2+(rel(lebar)/.040)**2)<1,(1-np.sqrt((rel(maju)/.052)**2+(rel(lebar)/.040)**2))*.04,0); pm=np.maximum(pm,.004-rel(telap))
lapis={}; jala(gt,'sarung_tangan',mx(kulit,-pm),7000); ce=np.abs(rel(lebar)+.004)-.0022; ce=np.maximum(ce,np.abs(rel(maju)+.008)-.024)
lace=mx(k_-.0034,-(k_-.0004),np.abs(sj+.002)-.0038); jala(gt,'telapak',np.minimum(mx(k_-.0004,-(k_+.0040),pm-.0015,-ce),lace),3000)
# ---- sabuk pedang di pinggul ----
M=np.load('medan2_male.npz'); sab=M['sab']; g=Grid([-.47,yF-.04,-.40],[.47,.16,.40],.004); assert tuple(g.n)==sab.shape
for n in('sarung_tangan','telapak'):
    a,nn,f=lapis[n]; lapis_[n]=(np.concatenate([a,a*mir]),np.concatenate([nn,nn*mir]),np.concatenate([f,f[:,::-1]+len(a)]))
# ---- tangan telanjang dipisah supaya bisa disembunyikan di dalam sarung ----
tg=MW[:,[i for i,n in enumerate(nama) if n[:4] in('tang','jari')]].sum(1); ft=(tg[mf]>.6).all(1)
def ambil(f): z=np.unique(f); r=np.full(len(mv),-1); r[z]=np.arange(len(z)); return z,r[f]
bobot={}
for n,f in(('manekin',mf[~ft]),('tangan',mf[ft])): z,f2=ambil(f); lapis_[n]=(mv[z],mn_[z],f2); bobot[n]=MW[z]
# ---- bobot pakaian dari kulit terdekat ----
import scipy.sparse as sp
armb=np.isin(np.arange(len(v0)),b); al=(BW[:,0]<.5)&armb
def bobotkan(n,mode):
    a,_,f=lapis_[n]; A=sp.coo_matrix((np.ones(len(f)*3),(f.ravel(),np.roll(f,-1,1).ravel())),shape=(len(a),)*2).tocsr(); A=((A+A.T)>0).astype(float)
    def dari(mask,p,kn=6): id=np.where(mask)[0]; dd,ii=cKDTree(v[id]).query(p,k=kn,workers=-1); w=1/(dd+.003)**2; w/=w.sum(1,keepdims=True); return (BW[id[ii]]*w[...,None]).sum(1)
    if mode=='tangan':
        R=np.zeros((len(a),nb)); 
        for sg in(1,-1): m=a[:,0]*sg>0; R[m]=dari(al&(v[:,0]*sg>0),a[m])
        it=3
    else:
        R=dari(armb,a); yb=-.450; low=np.where(a[:,1]<yb)[0]; pt=np.zeros(len(a),bool); pt[low]=True
        nc,lb=sp.csgraph.connected_components(A[low][:,low],directed=False)
        for c in range(nc):
            m=low[lb==c]; ax=np.abs(a[m,0]); leng=mode=='lengan' and ax.mean()>.21 and ax.min()>.15; print('   ',n,len(m),round(ax.min(),3),round(ax.mean(),3),leng)
            if leng: R[m]=dari(al&(np.sign(v[:,0])==np.sign(a[m,0].mean())),a[m])
            else: R[m]=0; R[m,0]=1
        it=10
    D=sp.diags(1/np.maximum(np.asarray(A.sum(1)).ravel(),1))
    for _ in range(it): R=.5*R+.5*(D@A@R)
    return R
for n in('gambeson','baju_rantai'): bobot[n]=bobotkan(n,'lengan')
for n in('jubah','tudung_rantai'): bobot[n]=bobotkan(n,'badan')
for n in('sarung_tangan','telapak'): bobot[n]=bobotkan(n,'tangan')
# ---- pose ----
def lengan(sd,atas,bawah,ke=None):   # arah lengan atas, arah hasta, arah ibu jari (lebar) yang diinginkan
    m=1 if sd=='ki' else -1; mm=np.array([m,1,1.]); a0=(P['elbow']-P['shoulder'])*mm; b0=(P['hand']-P['elbow'])*mm; R1=putarke(a0,atas); R2=putarke(R1@b0,bawah)@R1; tw=0
    if ke is not None:
        ax=u(R2@b0); l=R2@(lebar*mm); pr=lambda x:u(x-ax*(x@ax)); l,t=pr(l),pr(np.array(ke,float)); tw=np.degrees(np.arctan2(np.cross(l,t)@ax,l@t))
    b0=u(b0); s3=sumbu(b0,tw/3); print('  puntir',sd,round(tw,1)); return {f'lengan_{sd}':R1,f'siku_{sd}':R1.T@R2@s3,f'hasta_{sd}':s3,f'tangan_{sd}':s3}
def genggam(sd,sud=(52,66,42),jempol=((6,26),(34,0),(34,0))):
    o={}; m=1 if sd=='ki' else -1; mm=np.array([m,1,1.]); ax=np.cross(maju,telap)      # memutar maju ke arah telapak
    fl=(lambda R:R) if m>0 else (lambda R:np.diag(mm)@R@np.diag(mm))
    for i in range(2,6):
        for q in(1,2,3): o[f'jari{i}{q}_{sd}']=fl(sumbu(ax,sud[q-1]+(i-3.5)*(2 if q==1 else 0)))
    ap=np.cross(u(P['finger-1-3']-P['finger-1-1']),telap)
    for q in(1,2,3): o[f'jari1{q}_{sd}']=fl((sumbu(telap,SG*-24) if q==1 else np.eye(3))@sumbu(maju,-SG*jempol[q-1][1])@sumbu(ap,jempol[q-1][0]))
    return o
def kulitkan(n,pose):
    a,nn,f=lapis_[n]
    if n not in bobot: return a,nn,f
    R,T=dunia(pose); B=bobot[n]; o=np.zeros_like(a);on=np.zeros_like(a)
    for i in range(nb):
        w=B[:,i:i+1]
        if w.max()>1e-4: o+=w*((a-pos[i])@R[i].T+T[i]); on+=w*(nn@R[i].T)
    return o,on/np.linalg.norm(on,axis=1,keepdims=True),f
