"""rangka kuda: putaran tiap ruas pada bidang samping (derajat, + = ujung bawah ke depan)"""
import numpy as np; from parts import pz,py,S
from scipy.optimize import least_squares
J=lambda x,y,X:np.array([X,float(py(y)),float(pz(x))])
D=dict(bahu=J(606,452,.17),siku=J(637,476,.145),lutut=J(633,533,.128),kanon=J(636,576,.122),kuku=J(628,592,.122))
B=dict(panggul=J(792,418,.15),tekuk=J(779,458,.155),tumit=J(821,520,.131),kanon=J(826,576,.120),kuku=J(820,593,.120))
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def Rx(d): a=np.radians(d); c,s=np.cos(a),np.sin(a); return np.array([[1,0,0],[0,c,s],[0,-s,c]])   # + : (0,-1,0) -> +z
def seg(p,a,b): e=b-a; u=((p-a)@e)/(e@e); q=np.clip(u,0,1); return u,np.linalg.norm(p-a-q[:,None]*e,axis=1)
def bobot(P):                      # -> {nama:(N,)} jumlah 1 ; nama 'badan','leher1','leher2','kepala','DK0..4','DB..'
    x,y,z=P.T; W={}; sisa=np.ones(len(P))
    # leher: sepanjang garis pangkal -> tengkuk
    a=np.array([0,float(py(428)),float(pz(628))]); m=np.array([0,float(py(382)),float(pz(592))]); t=np.array([0,float(py(334)),float(pz(556))]); e=(t-a)/np.linalg.norm(t-a); s=(P-a)@e; L=np.linalg.norm(t-a); dpn=ss(.40,.52,z)*0+1
    n1=ss(-.10,.22,s); n2=ss(.18,L-.02,s); k=ss(L-.06,L+.03,s+.35*np.maximum(0,(P-t)@np.array([0,-.55,.83]))*0+np.maximum(0,((P-t)@np.array([0,-.72,.69])))*.55)
    n1=n1*ss(.86,1.02,y+.0*z)
    for sd,nm in ((1,'K'),(-1,'N')):
        g=np.array([sd,1,1.]); s2=ss(-.03,.03,sd*x)
        b,si,l,kn,kk=[D[q]*g for q in ('bahu','siku','lutut','kanon','kuku')]
        u,r=seg(P,b,si); u2,r2=seg(P,si,l); lateral=ss(.0,.05,sd*x)
        dpn=ss(-.06,.07,z+.25*np.maximum(0,.80-y))*(1-ss(.30,.46,z))       # daerah kaki depan
        h=ss(-.25,.75,u)*(1-ss(.10,.19,r))*s2*dpn; h=np.maximum(h,s2*dpn*(1-ss(si[1]-.06,si[1]+.08,y)))
        f=s2*dpn*(1-ss(si[1]-.10,si[1]+.06,y))*(1-ss(.10,.16,r2)*(y>si[1]-.06)); c=s2*dpn*(1-ss(l[1]-.030,l[1]+.030,y)); p=s2*dpn*(1-ss(kn[1]-.022,kn[1]+.022,y)); q=s2*dpn*(1-ss(kk[1]-.004,kk[1]+.012,y)); f=np.minimum(f,h)
        W['D'+nm]=(h-f,f-c,c-p,p-q,q)
        b,si,l,kn,kk=[B[q]*g for q in ('panggul','tekuk','tumit','kanon','kuku')]
        u,r=seg(P,b,si); blk=1-ss(-.74,-.58,z+.35*np.maximum(0,.95-y))
        h=ss(b[1]+.10,b[1]-.26,y)*s2*blk if False else (1-ss(b[1]-.24,b[1]+.12,y))*s2*blk
        ax=(l-si)/np.linalg.norm(l-si); ps=(P-si)@ax; f=ss(-.14,.10,ps)*s2*blk; c=s2*blk*ss(-.035,.035,(P-l)@np.array([0,-1,.0])); p=s2*blk*(1-ss(kn[1]-.022,kn[1]+.022,y)); q=s2*blk*(1-ss(kk[1]-.004,kk[1]+.012,y)); h=np.maximum(h,f)
        W['B'+nm]=(h-f,f-c,c-p,p-q,q)
    O={}; tot=np.zeros(len(P))
    for k_,v in W.items():
        for i,w in enumerate(v): O[f'{k_}{i}']=np.maximum(w,0); tot+=O[f'{k_}{i}']
    n2=np.minimum(n2,n1); k=np.minimum(k,n2); sis=np.clip(1-tot,0,1); O['leher1']=(n1-n2)*sis; O['leher2']=(n2-k)*sis; O['kepala']=k*sis; O['badan']=(1-n1)*sis; T=sum(O.values()); return {a:b/T for a,b in O.items()}
class Rangka:
    def __init__(s,cfg):
        """cfg: kaki DK,DN,BK,BN = 5 sudut mutlak ; leher (a,b,kepala) ; badan = kemiringan, naik"""
        s.M={}; I=np.eye(4)
        def put(par,p,deg,ry=0):   # rotasi mutlak deg di sekitar sendi p (posisi diam), sendi ikut induk
            M=np.eye(4); R=Rx(deg); q=(par@np.r_[p,1])[:3]; M[:3,:3]=R; M[:3,3]=q-R@p; return M
        bd=np.eye(4); R=Rx(cfg.get('miring',0)); pv=np.array([0,1.0,-.45]); bd[:3,:3]=R; bd[:3,3]=pv-R@pv+np.array([0,cfg.get('naik',0),0]); s.M['badan']=bd
        for k in ('DK','DN','BK','BN'):
            T=D if k[0]=='D' else B; g=np.array([1 if k[1]=='K' else -1,1,1.]); par=bd
            for i,(p,d) in enumerate(zip(T.values(),cfg[k])): par=put(par,p*g,d); s.M[f'{k}{i}']=par
        n=cfg.get('leher',(0,0,0)); q=[np.array([0,float(py(430)),float(pz(628))]),np.array([0,float(py(382)),float(pz(592))]),np.array([0,float(py(338)),float(pz(558))])]; par=bd; yw=cfg.get('toleh',0)
        for nm,p,d in zip(('leher1','leher2','kepala'),q,n): par=put(par,p,d+cfg.get('miring',0)); s.M[nm]=par
    def __call__(s,P,W=None):
        P=np.asarray(P,float); W=W or bobot(P); H=np.c_[P,np.ones(len(P))]; return sum(w[:,None]*(H@s.M[k].T[:,:3]) for k,w in W.items() if w.max()>0)
    def kaku(s,P,nm): return (np.c_[np.asarray(P,float),np.ones(len(P))]@s.M[nm].T)[:,:3]
DIAM=dict(DK=(0,)*5,DN=(0,)*5,BK=(0,)*5,BN=(0,)*5)
def tumpu(cfg,k,z,ang,y=0.,telapak=0.):     # kaki menapak: cari sudut ruas 0 dan 1 supaya sendi kuku tepat; ang=(kanon relatif, pastern, kuku)
    T=D if k[0]=='D' else B; tgt=np.array([y+T['kuku'][1],T['kuku'][2]+z])
    def e(v):
        c=dict(cfg); a,b=v; c[k]=(a,b,b*ang[0]+ang[1],ang[2],ang[3]); g=np.array([1 if k[1]=='K' else -1,1,1.]); return (Rangka(c).kaku((T['kuku']*g)[None],k+'4')[0][1:]-tgt)*100
    r=least_squares(e,(0,0)); a,b=r.x; c=dict(cfg); c[k]=(a,b,b*ang[0]+ang[1],ang[2],ang[3]); print(k,np.round(c[k],1),'sisa',np.round(r.fun,3)); return c
def bobot_halus(v,f,n=160,simpan='/home/claude/zirah/bengkel/horses/bobot.npz'):
    import os,scipy.sparse as sp
    if os.path.exists(simpan):
        q=np.load(simpan)
        if len(q['A'])==len(v): return {str(k):q['A'][:,i] for i,k in enumerate(q['k'])}
    W=bobot(v); k=list(W); A=np.stack([W[a] for a in k],1).astype(np.float32); e=np.vstack([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]); m=sp.coo_matrix((np.ones(len(e),np.float32),(e[:,0],e[:,1])),(len(v),)*2).tocsr(); m=m+m.T; g=sp.diags((1/np.asarray(m.sum(1)).ravel()).astype(np.float32))@m
    y=v[:,1]; b=(ss(.62,.76,y)*(1-ss(1.05,1.22,y)))[:,None].astype(np.float32)*.7
    for _ in range(n): A=A*(1-b)+(g@A)*b
    A/=A.sum(1,keepdims=True); np.savez(simpan,A=A,k=np.array(k)); return {a:A[:,i] for i,a in enumerate(k)}
def serbu():
    c=dict(miring=0,naik=0,leher=(4,0,-7),DN=(0,)*5,BK=(0,)*5,DK=(30,66,2,-44,-46),BN=(-15,-22,-44,-74,-70))
    c=tumpu(c,'DN',-.10,(1.,0,14,0)); c=tumpu(c,'BK',.13,(.6,3,14,0)); return c
def rapikan(p,f,W,n=90):       # haluskan bekas tarikan di pangkal kaki
    import scipy.sparse as sp; e=np.vstack([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]); m=sp.coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),(len(p),)*2).tocsr(); m=m+m.T; g=sp.diags(1/np.asarray(m.sum(1)).ravel())@m
    b=np.clip(4*sum(W[k]*(1-W[k]) for k in ('DK0','DN0','DK1','DN1','BK0','BN0','BK1','BN1')),0,1)[:,None]
    for i in range(n): p=p+(g@p-p)*b*(.6 if i%2==0 or i>n-14 else -.50)
    return p
if __name__=='__main__':
    from parts import *; from view import *
    A=np.load('/home/claude/zirah/bengkel/horses/badan.npz'); v,f=A['v'].astype(float),A['f']; W=bobot_halus(v,f); c=serbu(); R=Rangka(c); p=rapikan(R(v,W),f,W); L=[(p,f,(70,95,140))]
    for k,(z,x,d) in dict(DK=(float(pz(624.5)),.122,1),DN=(float(pz(624.5)),.122,1),BK=(float(pz(817)),.12,0),BN=(float(pz(817)),.12,0)).items():
        a,b=kuku(z,x,1 if k[1]=='K' else -1,d); L+=[(R.kaku(a[0],k+'4'),a[1],(60,65,70)),(R.kaku(b[0],k+'4'),b[1],(170,170,175))]
    for s in (1,-1): t=telinga(s); L+=[(R.kaku(t[0],'kepala'),t[1],(75,95,135)),((lambda e:(R.kaku(e[0],'kepala'),e[1],(20,20,25)))(bola((s*.0655,float(hy(309)),float(hz(503))),.0212)))]
    h=rambut(Kulit(p,f),lambda q:R(q),angin=.55); L.append((h[0],h[1],np.outer(h[2],(45,45,50))))
    K=np.zeros((len(v),3)); cw=[(40,40,200),(40,200,40),(200,60,40),(40,200,200),(200,40,200),(200,200,40),(120,120,120),(80,140,220)]
    for i,(n,w) in enumerate(sorted(W.items())): K+=w[:,None]*np.array(cw[i%8])
    jejer([lukis2(L,np.pi/2),lukis2(L,.7),lukis2(L,-np.pi/2),lukis2(L,-.7),lukis2(L,2.5),lukis2([(v,f,K)],np.pi/2)],3,'/tmp/k.png')
