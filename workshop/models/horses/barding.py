"""penutup kuda + pelindung kepala -> page/horses/barding_cloth.json, barding_mail.json, barding_head.json"""
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel/horses')
from cover import *; import json,base64; KL='/home/claude/zirah/page/horses/'
b64=lambda a:base64.b64encode(a.tobytes()).decode(); q16=lambda v:b64(np.round(np.asarray(v)*8000).astype('<i2')); u16=lambda f:b64(np.asarray(f).astype('<u2'))
RS=Rangka(CF)
class Lapis:                       # permukaan penutup sebagai penghalang tali
    def __init__(s,v,f): s.v=v; s.n=norm(v,f); s.t=cKDTree(v)
    def tinggi(s,p,k=6):
        d,i=s.t.query(p,k=k); w=1/(d+1e-3)[...,None]; w/=w.sum(1,keepdims=True); n=u_((s.n[i]*w).sum(1)); q=(s.v[i]*w).sum(1); e=p-q; h=(e*n).sum(1); r=np.sqrt(np.maximum((e**2).sum(1)-h*h,0)); return h,n,r
def naikkan(L,p,j,sebar=.016):     # tali digeser utuh ke luar penutup, tebalnya tetap
    p=p.copy()
    for _ in range(4):
        h,n,r=L.tinggi(p); g=np.maximum(j-h,0)*(1-ss(.012,.040,r)); g[h<-.06]=0; T=cKDTree(p); I=T.query_ball_point(p,sebar); g=np.array([g[i].max() for i in I]); D=n*g[:,None]; D=np.array([D[i].mean(0) for i in I]); p=p+D
        if g.max()<2e-4: break
    return p
def tali_ulang(nm,Z,p):            # kekang dan kendali di atas penutup
    d=np.load(f'/home/claude/zirah/bengkel/horses/hasil_{p}.npz'); L=Lapis(Z[p].astype(float),Z['f']); o={}
    for k,j in (('kekang',.0022),('kendali',.006),('kendali_n',.006)):
        if k+'|v' in d.files: o[k]=q16(naikkan(L,d[k+'|v'].astype(float),j))
    return o
def kepala():                      # pelindung kepala kulit keras, dibuat pada kepala diam
    K=np.load('/home/claude/zirah/bengkel/horses/kepala.npz'); v,f=K['v'].astype(float),K['f']; N=norm(v,f); i=np.unique(np.floor(v/.004).astype(int),axis=0,return_index=True)[1]
    d0=np.load('/home/claude/zirah/bengkel/horses/hasil_diam.npz'); ke=d0['kekang|v'].astype(float); 
    h=.004; g=Grid((-.17,1.28,.50),(.17,2.0,1.04),h); d=g.medan(v[i],N[i]); X=g.titik(); r=.035; q=d<0; pad=11; q=np.pad(q,pad); q=(edt(edt(~q)*h<r)*h>r)[pad:-pad,pad:-pad,pad:-pad]|(d<0); F_=gaussian_filter((edt(~q)-edt(q)).astype(AF)*h,1.8)
    O=[]
    def kulitluar(j,tambah=0.):
        a,b,_,_=marching_cubes(F_-tambah,j,spacing=(h,)*3); a=a+g.o; b=b[:,::-1]; m=trimesh.Trimesh(a,b,process=True); b=np.array(m.faces) if m.volume>0 else np.array(m.faces)[:,::-1]; a=np.array(m.vertices); return gt.remesh_botsch(a.astype(float),b.astype(np.int32),6,.0075,True)
    te=np.vstack([telinga(s_)[0] for s_ in (1,-1)]); Te=cKDTree(te[te[:,1]<1.96]); FR=np.array([AX[1]*-1,AX[0]])  # (z,y) arah muka depan
    def medan_potong(a,kecil=0.):
        z,y=a[:,2]-PK[0],a[:,1]-PK[1]; u=z*AX[0]+y*AX[1]; s=z*FR[0]+y*FR[1]; sc=np.interp(u,[0,.1,.2,.3,.4],[-.075,-.075,-.060,-.045,-.035]); ph=np.degrees(np.arctan2(np.abs(a[:,0]),s-sc)); pm=np.interp(u,[-.02,.03,.09,.16,.22,.36,.42],[74,84,97,99,86,70,60])
        A_=(pm-ph)/57*.09-kecil; B_=np.minimum(u+.012,.452-u-.02*(ph/70)**2)-kecil; e=np.hypot((a[:,2]-MT[1])*.90,(a[:,1]-MT[0])*1.10)-.0355-kecil; D_=Te.query(a)[0]-.011-kecil; return [A_,B_,e,D_],u,s
    def bilah(j,kecil,tambah=0.):
        a,b=kulitluar(j,tambah)
        for k in range(4): a,b=potong(a,b,medan_potong(a,kecil)[0][k])
        a,b=terbesar(a,b); E=tepi(b); nx=np.full(len(a),-1); pv=nx.copy(); nx[E[:,0]]=E[:,1]; pv[E[:,1]]=E[:,0]; w=np.nonzero((nx>=0)&(pv>=0))[0]
        for _ in range(14): a[w]=a[w]*.5+(a[nx[w]]+a[pv[w]])*.25        # tepi dihaluskan
        m=trimesh.Trimesh(a,b,process=False); L=[list(x) for x in m.vertex_neighbors]; dl=np.setdiff1d(np.nonzero(cKDTree(a[w]).query(a)[0]<.012)[0],w)
        for _ in range(8): a[dl]=np.array([a[L[i]].mean(0) for i in dl])*.6+a[dl]*.4
        return a,b
    U=(X[...,2]-PK[0])*AX[0]+(X[...,1]-PK[1])*AX[1]; em=np.hypot(X[...,2]-MT[1],X[...,1]-MT[0]); rig=.007*np.exp(-(X[...,0]/.013)**2)*ss(-.01,.06,U)*(1-ss(.30,.39,U))+.008*np.exp(-((em-.044)/.010)**2)*(np.abs(X[...,0])>.05)
    a,b=bilah(.0205,0.,rig); n=norm(a,b); E=tepi(b); t=.0042; k=len(a); va=np.vstack([a+n*t,a]); fa=np.vstack([b,b[:,::-1]+k,np.c_[E[:,0],E[:,0]+k,E[:,1]+k],np.c_[E[:,0],E[:,1]+k,E[:,1]]])
    O.append(('kulit',va,fa)); c,e=bilah(.0195,.0035); E=tepi(e); kc=len(c); nc=norm(c,e); O.append(('lapis',np.vstack([c,c-nc*.0135]),np.vstack([e,e[:,::-1]+kc,np.c_[E[:,0],E[:,0]+kc,E[:,1]+kc],np.c_[E[:,0],E[:,1]+kc,E[:,1]]])))
    # tali pengikat di bawah rahang dan paku keling
    a,b=kulitluar(.0195); tb=Tubuh(a,b); S=[]; B=[]
    for u0,mir,bs in ((.300,.0,-.235),):
        o=np.array([0,PK[1]+AX[1]*u0,PK[0]+AX[0]*u0]); nn=u_(np.array([0,AX[1]+FR[1]*mir,AX[0]+FR[0]*mir])); P,Nq=tb.cincin(o,nn,.001,lambda L:(L[:,2]-PK[0])*FR[0]+(L[:,1]-PK[1])*FR[1]>bs,jml=220); A_,_,sd=medan_potong(P); A_=np.minimum.reduce(A_[:1]); m=A_<.020; i=np.nonzero(m&~np.roll(m,1))[0]
        i=i[np.argmin([P[(q+np.arange(m.sum()))%len(P)][:,1].min() for q in i])]; idx=(i+np.arange(m.sum()))%len(P); Q,Nq=P[idx],Nq[idx]; lap=np.clip((A_[idx]+.004)/.008,0,1)[:,None]*.0052; S.append(betul(*pita(Q+Nq*lap,Nq,.020,.003)))
        for e_ in (2,-3): p=Q[e_]+Nq[e_]*(.0052+.003); x,y=bola(np.zeros(3),.0052,n=2); x=x-np.outer(x@Nq[e_],Nq[e_])*.45; B.append((x+p,y))
        w=np.nonzero((Q[:,0]>.03)&(A_[idx]<-.02))[0]; 
        if len(w): c_=w[len(w)//2]; B+=list(gesper(Q[c_]+Nq[c_]*.002,Nq[c_],Q[min(c_+1,len(Q)-1)]-Q[c_-1],.015))
    O.append(('tali',*gab(S))); O.append(('besi',*gab(B))); return O
if __name__=='__main__':
    for nm in [x for x in sys.argv[1:] if x!='kepala'] or ([] if 'kepala' in sys.argv else ('kain','rantai')):
        Z=np.load(f'/home/claude/zirah/bengkel/horses/tutup_{nm}.npz'); Z={k:Z[k] for k in Z.files}
        for p in ('diam','serbu') if nm=='rantai' else ():      # di bawah tepi jubah penunggang dirapatkan ke badan
            q=Z[p].astype(float); n=norm(q,Z['f']); Z[p]=q-n*(.0065*(1-ss(.22,.32,q[:,2]))*ss(1.10,1.22,q[:,1])*(Z['bag']==0))[:,None]
        J=dict(skala=8000,i=u16(Z['f']),r=q16(Z['r']),p={p:q16(Z[p]) for p in ('diam','serbu')},tali={p:tali_ulang(nm,Z,p) for p in ('diam','serbu')}); json.dump(J,open(KL+f"barding_{dict(kain='cloth',rantai='mail')[nm]}.json",'w'),separators=(',',':')); print(nm,len(Z['f']),os.path.getsize(KL+f"barding_{dict(kain='cloth',rantai='mail')[nm]}.json")//1000,'KB')
    if len(sys.argv)<2 or 'kepala' in sys.argv:
        O=kepala(); J=dict(skala=8000,m=[round(float(x),6) for x in RS.M['kepala'].T.ravel()],b={k:dict(p=q16(v),i=u16(f)) for k,v,f in O}); json.dump(J,open(KL+'barding_head.json','w'),separators=(',',':')); np.savez('/home/claude/zirah/bengkel/horses/tutup_kepala.npz',**{k+'|'+x:y for k,v,f in O for x,y in (('v',v),('f',f))}); print('kepala',{k:len(f) for k,_,f in O},os.path.getsize(KL+'barding_head.json')//1000,'KB')
