# pelindung leher helm: lamelar menggantung dari tepi helm, jatuh di bahu -> tirai.npy
from my_tools import *
A,X_=np.load(D_+'kaku_a.npy',allow_pickle=True); K=np.load(D_+'kain.npy',allow_pickle=True).item(); k=Kaku(); rng=np.random.default_rng(8)
with antre(): B=Benda([K['deel__sutra_biru'],K['deel__sutra_panel'],K['deel__brokat'],MANEKIN['manekin']]+[A[n] for n in A if n.startswith(('zirah__sabuk','zirah__bis','zirah__perunggu','zirah__lamelar')) or n.startswith('bahu_') and n.endswith(('kulit','perunggu'))],h=.004,lo=(-.32,-.48,-.27),hi=(.32,.10,.27))
AX,AZ,YR=.0945,.1095,.030; tm=W(47); TT=np.linspace(tm,2*np.pi-tm,97); NV=60; PJ=.245; ds=PJ/(NV-1); G=np.zeros((97,NV,3))
for i,t in enumerate(TT):
    d=np.array([np.sin(t),0,np.cos(t)]); p=np.array([AX*np.sin(t),YR,AZ*np.cos(t)]); G[i,0]=p; jt=0
    for j in range(1,NV):
        s=j/(NV-1); buka_=.10+.55*hl((s-.42)/.35); q=p+ds*u_(np.array([0,-1.,0])+d*buka_)
        for _ in range(12):
            f=B.at(q[None])[0]
            if f>=.0085: break
            q=q+d*.0012+np.array([0,.0006,0])
        p=p+u_(q-p)*ds; G[i,j]=p
for ax_,s_ in((0,2.5),(1,2.)): G=np.concatenate([N.gaussian_filter1d(G[...,c:c+1],s_,axis=ax_,mode='nearest') for c in range(3)],-1)
for _ in range(10):
    f=B.at(G); g=B.grad(G); G=G+g*np.clip(.0070-f,0,.004)[...,None]*(np.arange(NV)>8)[None,:,None]; G[:,9:]=N.gaussian_filter(G,(1,.7,0),mode='nearest')[:,9:]
print('jarak terkecil ke bahu mm',(B.at(G)[:,12:].min()*1000).round(1),'tepi bawah samping',G[24,-1].round(3),'belakang',G[48,-1].round(3),'depan',G[0,-1].round(3))
ui,vi=np.arange(97.),np.arange(float(NV)); sp=[Rb(ui,vi,G[...,c],kx=3,ky=3,s=0) for c in range(3)]; S=lambda a,b:np.stack([q.ev(*np.broadcast_arrays(np.clip(a,0,96),np.clip(b,0,NV-1.))) for q in sp],-1)
def nrm(a,b): da=np.stack([q.ev(*np.broadcast_arrays(np.clip(a,0,96),np.clip(b,0,NV-1.)),dx=1) for q in sp],-1); db=np.stack([q.ev(*np.broadcast_arrays(np.clip(a,0,96),np.clip(b,0,NV-1.)),dy=1) for q in sp],-1); n=np.cross(da,db); Q=S(a,b); s=np.sign((n*(Q*[1,0,1]+[0,.12,0])).sum(-1)); return u_(n*np.where(s==0,1,s)[...,None])
import my_tools as al
nr=5; LEB=.0190; jm=0; v0=5.; dv=(NV-1-v0-1)/nr
for r in range(nr):
    vt=v0+r*dv; vb=vt+dv; te=np.linspace(0,96,400); q=S(te,np.full(400,(vt+vb)/2)); s=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]); n=int(round(s[-1]/LEB)); w=s[-1]/n; c=(np.arange(n)+.5)*w
    U=np.interp(np.clip(c[:,None]+w*.55*al._A[None],0,s[-1]),s,te); up=.0125/ds; V=np.repeat((vt-up+(vb-vt+up)*al._T)[None,:,None],n,0)*np.ones(4)+al._jatuh*.8/ds*(1-al._T)[None,:,None]; o=.0080 if r==0 else .0100; sisik(k,'kabuto_tirai__lamelar',S,nrm,U,V,o,.0035,1 if r in(1,3) else 0,miring=.0007,cembung=.0008,rng=rng); jm+=n
Q=S(np.linspace(0,96,80)[:,None],np.linspace(0,NV-1,26)[None]); m=kisi(Q); nn=nrm(np.linspace(0,96,80)[:,None],np.linspace(0,NV-1,26)[None]).reshape(-1,3); m=m if (m[1]*nn).sum()>0 else (m[0],-m[1],m[2][:,::-1]); k.tambah('kabuto_tirai__lapisan',m)
q=[(0,b) for b in np.linspace(3,NV-1,26)]+[(a,NV-1) for a in np.linspace(0,96,70)[1:-1]]+[(96,b) for b in np.linspace(NV-1,3,26)]; q=np.array(q); P=S(q[:,0],q[:,1])+nrm(q[:,0],q[:,1])*.0045; k.pipa('kabuto_tirai__bis',lembut(P,.8),.0050,ns=8)
# dua cakram telinga perunggu dan tali dagu
for a in(16.,80.):
    c=S(np.array(a),np.array(15.)); n=nrm(np.array(a),np.array(15.)); c=c+n*.0112; e1=u_(np.cross([0,1.,0],n)); e2=np.cross(n,e1); th=np.arange(32)*2*np.pi/32; rr=np.array([1,.97,.86,.80,.45,.30,0])*.0215; z=np.array([-.002,.0020,.0026,.0016,.0036,.0066,.0072]); g_=c+rr[:,None,None]*(np.cos(th)[None,:,None]*e1+np.sin(th)[None,:,None]*e2)+z[:,None,None]*n; m=kisi(g_,True); m=m if (m[1]@n).sum()>0 else (m[0],-m[1],m[2][:,::-1]); k.tambah('kabuto_tirai__perunggu',m)
a_=S(np.array(1.),np.array(27.)); b_=S(np.array(95.),np.array(27.)); H=v[(np.abs(v[:,0])<.09)&(v[:,1]>-.17)&(v[:,1]<-.02)]; hd=Benda([MANEKIN['manekin']],h=.003,lo=(-.13,-.20,-.10),hi=(.13,.0,.15)); C=np.array([[a_[0],a_[1],a_[2]],[.062,-.105,.050],[.030,-.122,.072],[0,-.126,.078],[-.030,-.122,.072],[-.062,-.105,.050],[b_[0],b_[1],b_[2]]]); p=hd.rebah(C,.0035,44); pita_(k,'kabuto_tirai__sabuk_kulit',p,hd.grad(p),.0028,.0070)
np.save(D_+'tirai.npy',np.array(k.hasil(),dtype=object),allow_pickle=True); print('lempeng pelindung leher',jm,{n:len(m[2]) for n,m in k.hasil().items()})
