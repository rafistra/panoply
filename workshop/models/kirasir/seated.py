"""kirasir di pelana: pelat paha digerakkan bilah demi bilah, celana dan jaket duduk di pelana, bilah pinggul terangkat, pedang miring ke belakang.
python3 seated.py  -> page/poses/kirasir_mounted_<pose>.json ; juga letak tangan dan telapak untuk kirasir_horse.py"""
import sys,json,base64,os; sys.path[:0]=['/home/claude/zirah/bengkel/horses']; import numpy as np
from scipy.spatial import cKDTree; from scipy.spatial.transform import Rotation as Ro, Slerp; from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
D='/home/claude/zirah/bengkel/kirasir/tmp/'; LR,DZ=.775,.279; R=np.radians; u_=lambda a:a/(np.linalg.norm(a,axis=-1,keepdims=True)+1e-12)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((np.asarray(x,float)-a)/(b-a),0,1)); b64=lambda a:base64.b64encode(np.ascontiguousarray(a).tobytes()).decode()
exec(open('/home/claude/zirah/bengkel/kirasir/riding_poses.py').read()); Q={q['id']:q for q in POSEKK['pose']}
def baca(id):
    H={}
    for m in json.load(open(D+f'duduk_{id}.json')): g=lambda k,t:np.frombuffer(base64.b64decode(m[k]),t); H[m['nama']]=dict(r=g('rest',np.float32).reshape(-1,3).astype(float),p=g('pos',np.float32).reshape(-1,3).astype(float).copy(),t=g('idx',np.uint32).astype(int).reshape(-1,3))
    return H
# ---- kaki (salinan kakiA) ----
H0,K0,A0,B0=[np.array(x) for x in([.095,-.76,-.03],[.152,-1.15,-.036],[.195,-1.555,-.05],[.215,-1.63,.085])]
Ry=lambda a:Ro.from_euler('y',a,degrees=True).as_matrix(); E=lambda y,p,r=0:Ro.from_euler('YXZ',[y,p,r],degrees=True).as_matrix()
def alas_(d,p): y=u_(d); z=u_(p-y*(p@y)); return np.stack([np.cross(y,z),y,z],1)
def kaki(k,sg):
    c=lambda v:v*[sg,1,1]; H,K,A,B=map(c,(H0,K0,A0,B0)); x,z,yaw,tumit,naik,lutut=(list(k)+[0]*6)[:6]; F=E(yaw-11*sg,tumit); r0=E(yaw,0)@np.array([0,A[1]-B[1],A[2]-B[2]]); Bp=np.array([x-r0[0],B[1]+naik,z-r0[2]]); fF=Bp-F@B; Ap=F@A+fF; a=K-H; b=A-K; L1,L2=np.linalg.norm(a),np.linalg.norm(b); d=Ap-H; D_=min(np.linalg.norm(d),(L1+L2)*.9995); e=u_(d); q=(L1*L1-L2*L2+D_*D_)/(2*D_); h=np.sqrt(max(0,L1*L1-q*q)); jr=np.array([np.sin(R(lutut)),.15,np.cos(R(lutut))]); pk=u_(jr-e*(jr@e)); Kp=H+e*q+pk*h; mu=np.array([np.sin(R(11)*sg),0,np.cos(R(11))])
    Rr=lambda v0,v1:alas_(v1,jr)@alas_(v0,mu).T; sj=u_(Ap-Kp); T=Rr(a,Kp-H); S=alas_(Ap-Kp,pk)@alas_(b,mu).T if abs(sj@jr)/np.linalg.norm(jr)>.72 else Rr(b,Ap-Kp); return dict(T=T,S=S,F=F,H=H,K=K,A=A,Kp=Kp,Ap=Ap,fF=fF)
def komponen(r,t):
    _,i=np.unique(np.round(r*2e4).astype(np.int64),axis=0,return_inverse=True); i=i.ravel(); n=i.max()+1; e=np.vstack([t[:,[0,1]],t[:,[1,2]]]); _,l=connected_components(coo_matrix((np.ones(len(e)),(i[e[:,0]],i[e[:,1]])),(n,n)),False); return l[i]
def normalV(v,t):
    _,i=np.unique(np.round(v*2e4).astype(np.int64),axis=0,return_inverse=True); i=i.ravel(); n=np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]]); N=np.zeros((i.max()+1,3)); [np.add.at(N,i[t[:,k]],n) for k in range(3)]; return u_(N)[i]
def sampel(v,t,jrk=.010,seed=1):
    v=np.asarray(v,float); t=np.asarray(t,int); n=np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]]); a=np.linalg.norm(n,axis=1)/2; n=n/(a[:,None]*2+1e-12); j=np.maximum(1,np.ceil(a/jrk**2).astype(int)); i=np.repeat(np.arange(len(j)),j); r=np.random.default_rng(seed).random((len(i),2)); q=r.sum(1)>1; r[q]=1-r[q]; c=v[t]; return c[i,0]+r[:,:1]*(c[i,1]-c[i,0])+r[:,1:]*(c[i,2]-c[i,0]),n[i]
class Muka:
    def __init__(s,V,N): s.t=cKDTree(V); s.V,s.N=V,N
    def jarak(s,p,k=4): d,i=s.t.query(p,k=k); w=1/(d+1e-3); w/=w.sum(1,keepdims=True); n=u_((s.N[i]*w[...,None]).sum(1)); return ((p-(s.V[i]*w[...,None]).sum(1))*n).sum(1),n,d[:,0]
    def dorong(s,p,j,dekat=.08): h,n,d=s.jarak(p); m=(h<j)&(d<dekat); return p+n*(np.where(m,j-h,0))[:,None]
def halus(p,t,n,w=.5,beku=None):
    _,i=np.unique(np.round(REST*2e4).astype(np.int64),axis=0,return_inverse=True); i=i.ravel(); m=i.max()+1; q=np.zeros((m,3)); c=np.bincount(i,minlength=m); [np.add.at(q[:,k],i,p[:,k]) for k in range(3)]; q/=c[:,None]; e=i[np.vstack([t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]])]; e=e[e[:,0]!=e[:,1]]; M=coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),(m,m)).tocsr(); M=((M+M.T)>0).astype(float); M=M.multiply(1/np.maximum(np.asarray(M.sum(1)),1)).tocsr(); b=np.ones(m)
    if beku is not None: np.minimum.at(b,i,np.where(beku,0.,1.))
    for _ in range(n): q=q+(M@q-q)*(w*b)[:,None]
    return q[i]
def kudaP():
    import kirasir_horse as KK; v0,f0,_=KK.utuh(); tb=KK.Tubuh(v0,f0); pp=KK.penampang(tb); O,jd,_=KK.tambahan(tb,pp); off=np.array([0,-1.6511-LR,DZ]); V=[];N=[]; PD=[]
    for k in('dudukan','alas'):
        for v,f in O[k]: a,n=sampel(v*KK.SK,f); m=((a-np.array([0,1.17,-.25]))*n).sum(1)>0; V.append(a[m]+off); N.append(n[m])
    a,n=sampel(v0*KK.SK,f0,.012); m=(a[:,1]>.85)&(a[:,2]<.45)&(a[:,2]>-1.0); V.append(a[m]+off); N.append(n[m]); kd=[(np.asarray(p[0])*KK.SK+off,np.asarray(p[1],int),k) for k in O for p in O[k]]; return Muka(np.vstack(V),np.vstack(N)),kd,(v0*KK.SK+off,f0)
def olah(id,MK):
    global REST; H=baca(id); q=Q[id]; X={}; KA={sg:kaki(q['kaki'][nm],sg) for nm,sg in(('ki',1),('ka',-1))}
    # celana: bagian dalam paha dan pantat ditekan pelana
    m=H['celana__wol']; REST=m['r']; p=m['p'].copy()
    for _ in range(4): p=MK.dorong(p,.004); p=halus(p,m['t'],3,.4,REST[:,1]<-1.16)
    p=MK.dorong(p,.0035); X['celana__wol']=p; nC=normalV(p,m['t']); mC=Muka(*sampel(p,m['t'],.008)); 
    if (nC*(p-p.mean(0))).sum()<0: pass
    # bot dan sol
    for n in('bot__kulit','bot__sol','taji__tepi','taji__tali'): X[n]=H[n]['p'].copy()
    REST=H['bot__kulit']['r']; p=X['bot__kulit']; bt=REST[:,1]>-1.45; p=np.where(bt[:,None],MK.dorong(p,.005),p); X['bot__kulit']=halus(p,H['bot__kulit']['t'],2,.4,~bt)
    mB=Muka(*sampel(X['bot__kulit'],H['bot__kulit']['t'],.008))
    # pelat paha
    B=H['paha__besi']; l=komponen(B['r'],B['t']); inf=[]
    for c in range(l.max()+1): a=B['r'][l==c]; inf.append((c,np.sign(a[:,0].mean()),a[:,1].min(),a[:,1].max(),a.mean(0)))
    pohon=cKDTree(B['r']); GR={}; Hs=[]
    for c,sg,y0,y1,ce in inf:
        k=KA[sg]; ym=(y0+y1)/2; w=float(ss(-.600,-.830,ym)); Rw=Slerp([0,1],Ro.from_matrix(np.stack([np.eye(3),k['T']])))(w).as_matrix(); M=(Rw,k['H']-Rw@k['H'])
        if ym<-1.105:
            v=.42 if ym>-1.175 else .85; Rr=k['S']@k['T'].T; Rv=Slerp([0,1],Ro.from_matrix(np.stack([np.eye(3),Rr])))(v).as_matrix(); Kp=k['T']@(k['K']-k['H'])+k['H']; M=(Rv@M[0],Rv@M[1]+Kp-Rv@Kp)
        GR[c]=[*M,sg,ym]
    urut=sorted(GR,key=lambda c:GR[c][3]); 
    for c in GR:      # geser keluar sampai bebas dari celana dan bot
        a=B['r'][l==c]@GR[c][0].T+GR[c][1]; tot=np.zeros(3)
        for _ in range(8):
            s1,n1,d1=mC.jarak(a); s2,n2,d2=mB.jarak(a); kur=np.where(d1<.06,np.maximum(.0025-s1,0),0); kur2=np.where(d2<.06,np.maximum(.0025-s2,0),0); kk=np.concatenate([kur,kur2]); nn=np.concatenate([n1,n2]); 
            if np.percentile(kk,97)<.0012: break
            g=(nn*kk[:,None]).sum(0)/max(kk.sum(),1e-9); g=u_(g)*min(np.percentile(kk,95),.010); a=a+g; tot+=g
        GR[c].append(tot); GR[c][1]=GR[c][1]+tot
    # samakan geseran antarbilah bertetangga supaya tidak bergerigi
    for sg in(1,-1):
        L=[c for c in urut if GR[c][2]==sg]; T=np.array([GR[c][4] for c in L]); T2=np.array([np.average(T[max(0,i-2):i+3],axis=0) for i in range(len(L))]); 
        for c,a,b_ in zip(L,T,T2): GR[c][1]=GR[c][1]-a+np.where(np.linalg.norm(b_)>np.linalg.norm(a),b_,a*.6+b_*.4)
    print(id,'geser bilah mm',np.round(1000*max(np.linalg.norm(g[4]) for g in GR.values()),1),'bilah',len(GR))
    for n in('paha__besi','paha__tepi','paha__tali'):
        m=H[n]; ln=komponen(m['r'],m['t']); p=np.zeros_like(m['r'])
        for c in range(ln.max()+1):
            k_=ln==c
            if n=='paha__besi': g=GR[c]
            else: j=l[pohon.query(m['r'][k_])[1]]; g=GR[np.bincount(j).argmax()]
            p[k_]=m['r'][k_]@g[0].T+g[1]
        X[n]=p
    # jaket: ujungnya di bawah pinggang mengikuti celana dan pelana, lalu ditekan ke bawah pelat
    m=H['jaket__kulit']; REST=m['r']; p=m['p'].copy(); bw=(REST[:,1]<-.545)&(np.abs(REST[:,0])<.235); 
    for _ in range(3): p=np.where(bw[:,None],mC.dorong(MK.dorong(p,.006),.0035,.05),p); p=halus(p,m['t'],3,.4,~bw)
    X['jaket__kulit']=np.where(bw[:,None],mC.dorong(MK.dorong(p,.005),.003,.05),p)
    # bilah pinggul di bawah punggung mengembang
    B=H['punggung__besi']; l=komponen(B['r'],B['t']); ck=[c for c in range(l.max()+1) if B['r'][l==c][:,1].mean()<-.592]; ck.sort(key=lambda c:-B['r'][l==c][:,1].mean()); GP={c:i+1 for i,c in enumerate(ck)}; po=cKDTree(B['r']); 
    def buka(a,i): 
        g=R(7.5*i) if i else 0; o=np.array([0,-.588,-.115]); d=a-o; c,s=np.cos(g),np.sin(g); return np.stack([d[:,0]*(1+.018*i),d[:,1]*c-d[:,2]*s*-1*-1 if False else d[:,1]*c+d[:,2]*(-s)*-1,d[:,2]*c-d[:,1]*(-s)*1],1)+o
    def buka(a,i):
        o=np.array([0,-.588,-.115]); M=Ro.from_euler('x',7.5*i,degrees=True).as_matrix(); return (a-o)@M.T*[1+.018*i,1,1]+o
    for n in('punggung__besi','punggung__tepi'):
        m=H[n]; ln=komponen(m['r'],m['t']); p=m['p'].copy()
        for c in range(ln.max()+1):
            k_=ln==c; i=GP.get(c,0) if n=='punggung__besi' else (GP.get(np.bincount(l[po.query(m['r'][k_])[1]]).argmax(),0) if m['r'][k_][:,1].mean()<-.585 else 0)
            if i: p[k_]=buka(m['p'][k_],i)
        X[n]=p
    # pedang di sarungnya: miring ke belakang di atas pinggul kuda
    s=H['sarung__kulit']['p']; c0=s.mean(0); ax=np.linalg.svd(s-c0)[2][0]; ax=ax if ax[1]<0 else -ax; d1=u_(np.array([.17,-.47,-.87])); top=s[np.argmin((s-c0)@ax)]; top=c0+ax*((top-c0)@ax); v=np.cross(ax,d1); Rs=Ro.from_rotvec(u_(v)*np.arccos(np.clip(ax@d1,-1,1))).as_matrix(); geser=np.array([.030,.030,-.045])
    G=lambda p:(p-top)@Rs.T+top+geser; ben=[n for n in H if n.startswith('sarung__') or (n.startswith('pedang__') and not q.get('pedang'))]
    for n in ben: X[n]=G(H[n]['p'])
    ts=cKDTree(np.vstack([H[n]['p'] for n in H if n.startswith('sarung__')]))
    for n in('gantungan__tali','gantungan__tepi'): p=H[n]['p']; d=ts.query(p)[0]; w=1-ss(.012,.10,d); X[n]=p*(1-w[:,None])+G(p)*w[:,None]
    return H,X,KA
def tulis(id,H,X):
    r,t=H['manekin']['r'],H['manekin']['t']; top=(r[t][:,:,1]>-.17).all(1); out=dict(skala=16000,jala={n:b64(np.clip(np.round(X[n]*16000),-32767,32767).astype('<i2')) for n in X},topeng={'manekin':b64(np.packbits(top,bitorder='little'))},sembunyi=['kemeja','stoking','braies']); f=f'/home/claude/zirah/src/buku/pose_kirasir_mounted_{id}.json'; json.dump(out,open(f,'w'),separators=(',',':')); print(id,os.path.getsize(f)//1000,'KB')
def target(H,X):
    off=np.array([0,-1.6511-LR,DZ]); SK=1.016; T={}
    for nm,sg in(('ki',1),('ka',-1)): r=H['bot__sol']['r']; q=X['bot__sol'][np.sign(r[:,0])==sg]-off; rr=r[np.sign(r[:,0])==sg]; b=(rr[:,2]>.05)&(rr[:,2]<.13); m=q[b].mean(0); T[nm]=(np.array([m[0],q[b][:,1].min()-.007,m[2]])/SK,q[rr[:,2].argmax()]-q[rr[:,2].argmin()])
    m=H['gauntlet__kulit']; k=(m['r'][:,0]>0)&(m['r'][:,1]<-.83); h=(m['p'][k]-off).mean(0)/SK; return h,T
if __name__=='__main__':
    from view import lukis2,jejer; import kirasir_horse as KK
    MK,kd,bd=kudaP(); G=[]; TG=None
    for id in('aim','sword'):
        H,X,KA=olah(id,MK); tulis(id,H,X); TG=target(H,X); L=[(bd[0],bd[1],(150,152,156))]+[(v,f,np.array(KK.WR.get(k,(120,90,60)))[::-1]) for v,f,k in kd if not(id=='aim' and k=='pistol_ka')]
        W={'celana':(40,40,120),'bot':(45,75,120),'jaket':(70,120,160),'paha__besi':(80,78,76),'taji':(160,160,160),'manekin':(200,200,200),'gauntlet':(70,70,70)}
        for n in H:
            if n=='manekin': continue
            w=next((W[k] for k in W if n.startswith(k)),(95,92,90)); w=(170,170,170) if n.endswith('tepi') else (45,70,110) if n.endswith('tali') else w; L.append((X.get(n,H[n]['p']),H[n]['t'],w))
        G+=[lukis2(L,np.pi/2,c=(0,-.95,0),t=1.9),lukis2(L,-.8,c=(0,-.95,0),t=1.7),lukis2(L,.7,.1,c=(0,-.95,0),t=1.5),lukis2(L,2.5,.15,c=(0,-.85,0),t=1.5)]
    print('tangan',TG[0].round(3),'kaki',TG[1]['ki'][0].round(3)); np.save(D+'target_kuda.npy',np.array([TG],dtype=object),allow_pickle=True); jejer(G,4,'/tmp/d.png')
    import cv2; a=cv2.imread('/tmp/d.png'); cv2.imwrite('/tmp/d.png',cv2.resize(a,None,fx=.55,fy=.55,interpolation=cv2.INTER_AREA))
    if 'kuda' in sys.argv: KK.buat(*TG)
