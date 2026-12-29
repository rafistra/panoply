"""lengan kiri menjaga perisai: dikerjakan di atas klip yang sudah berulang (selection.pkl)"""
import pickle,json,sys; from sheet import *; from drawing import PP,NP0; sys.path.insert(0,'/home/claude/zirah/rakit'); from base import baca
from scipy.interpolate import griddata
BD=json.load(open('/home/claude/zirah/rakit/results/body.json')); LG={k:Ro.from_quat(v).as_matrix() for k,v in BD['lg']['perisai'].items()}; LT=BD['lt']['templar.perisai']
PRM=[(m['nama'],m['A']['position'].astype(float),np.asarray(m['I']).reshape(-1,3)) for m in baca('templar')['L'] if m['lap']=='perisai']
# letak perisai terhadap tulang lengan bawah, dari pose genggaman
D_=np.eye(3); X_=PS[IX['lengan_ki']].copy(); pr=None
for t in('lengan_ki','siku_ki'):
    if pr: X_=X_+D_@(PS[IX[t]]-PS[IX[pr]])
    D_=D_@LG[t]; pr=t
RP=D_.T@Ro.from_quat(LT['q']).as_matrix(); TP=D_.T@(np.array(LT['p'])-X_)
mk=next(p for n,p,_ in PRM if n=='perisai_muka'); bl=next(p for n,p,_ in PRM if n=='perisai_belakang')
gx=np.linspace(-.30,.30,61); gy=np.linspace(-.49,.24,74); G=np.stack(np.meshgrid(gx,gy,indexing='ij'),-1)
ZF=griddata(mk[:,:2],mk[:,2],G,'linear'); ZB=griddata(bl[:,:2],bl[:,2],G,'linear')
def bidangP(l,F):       # nilai permukaan di titik l; nan di luar garis tepi
    i=np.round((l[...,0]-gx[0])/(gx[1]-gx[0])).astype(int); j=np.round((l[...,1]-gy[0])/(gy[1]-gy[0])).astype(int); ok=(i>=0)&(i<61)&(j>=0)&(j<74); return np.where(ok,F[np.clip(i,0,60),np.clip(j,0,73)],np.nan)
LK=[i for i,n in enumerate(NM) if n.endswith('_ki') and n.startswith(('lengan','siku','hasta','tangan','jari')) and not n.startswith('jarik')]
RK=[i for i,n in enumerate(NM) if n.endswith('_ka') and n.startswith(('lengan','siku','hasta','tangan','jari')) and not n.startswith('jarik')]
from drawing import WI,WW,TT,II,LAPS
wL=(WW*np.isin(WI,LK)).sum(1); wR=(WW*np.isin(WI,RK)).sum(1); pakai=np.zeros(len(PP),bool); pakai[np.unique(TT)]=1
lapv=np.zeros(len(PP),int); lapv[TT.ravel()]=np.repeat(II,3); SR=lapv==(LAPS.index('sarung') if 'sarung' in LAPS else -1); PD=np.arange(len(PP))>=NP0
badan=np.flatnonzero(pakai&(wL<.05)&(wR<.4)&~PD)[::9]; kanan=np.flatnonzero(pakai&(wR>=.4)&~PD)[::7]; pdg=np.flatnonzero(PD)[::9]
def lengan(D,X,Dr,yaw,naik,buka=None):
    """pasang pose jaga; yaw membuka ke kiri, naik mengangkat lengan ke depan (radian per bingkai)"""
    D=D.copy(); n=len(D); A=Ro.from_euler('yx',np.stack([yaw,-naik],1)).as_matrix(); P=Dr@A
    for t in('lengan_ki','siku_ki','hasta_ki','tangan_ki'): P=P@LG[t]; D[:,IX[t]]=P
    for q in range(1,6):
        for k in(1,2,3): j=IX[f'jari{q}{k}_ki']; D[:,j]=D[:,IN[j]]@LG[f'jari{q}{k}_ki']
    return D,maju(D,X[:,0])
def tembus(D,X,V):
    n=len(D); b=IX['siku_ki']; R=D[:,b]@RP; T=X[:,b]+np.einsum('fij,j->fi',D[:,b],TP); f=lambda v,s:np.einsum('fji,fpj->fpi',R,v[:,s]-T[:,None])
    o={}
    l=f(V,badan); z=bidangP(l,ZB); o['badan']=np.nanmax(np.where(np.isnan(z),-9,l[...,2]-z),1)
    for k,s in(('kanan',kanan),('pedang',pdg)):
        l=f(V,s); zb,zf=bidangP(l,ZB),bidangP(l,ZF); dep=np.where(np.isnan(zb),-9,np.minimum(l[...,2]-(zb-.012),(zf+.012)-l[...,2])); o[k]=dep.max(1)
    return o
wrap=lambda x,s:gs(x,s,axis=0,mode='wrap')
def rujuk(D,k):          # arah badan yang diikuti perisai: k=1 ikut dada penuh, 0 menghadap rata-rata
    q=Ro.from_matrix(D[:,IX['dada']]); m=q.mean(); return (m*Ro.from_rotvec((m.inv()*q).as_rotvec()*k)).as_matrix()
YW=np.radians(np.arange(-10,86,8)); NK=np.radians(np.arange(-24,33,8))
def biaya(o,batas=dict(badan=-.012,kanan=-.004,pedang=-.004)): return sum(np.maximum(o[k]-batas[k],0) for k in o)
def cari(D,X,V,Dr,lam=6.,dy=0.,dn=0.,tarik=1.):      # lintasan paling tenang yang tidak menyentuh apa pun, dan berulang
    n=len(D); C=np.zeros((n,len(YW),len(NK)))
    for a,y in enumerate(YW):
        for b,k in enumerate(NK): D2,X2=lengan(D,X,Dr,np.full(n,y),np.full(n,k)); C[:,a,b]=biaya(tembus(D2,X2,V))*60+tarik*(.35*(y-dy)**2+.5*(k-dn)**2)
    S=np.stack(np.meshgrid(YW,NK,indexing='ij'),-1).reshape(-1,2); T=((S[:,None]-S[None])**2).sum(-1)*lam*8; c=C.reshape(n,-1); best=None
    # putar dua kali supaya awal dan akhir bertemu
    c2=np.vstack([c,c,c]); J=c2[0]; Bk=[]
    for f in range(1,len(c2)): M=J[:,None]+T; k=M.argmin(0); Bk.append(k); J=M[k,np.arange(len(S))]+c2[f]
    p=[int(J.argmin())]
    for k in Bk[::-1]: p.append(int(k[p[-1]]))
    p=np.array(p[::-1])[n:2*n]; return S[p]
def pasang(k,ikut=.6,dy=0.,dn=0.,sg=2.5,lam=6.,tarik=1.):
    D,X=dunia(k); n=len(D); di='tangan' if k['n']=='menebas' else 'sarung'; V=np.stack([pose(D[f],X[f],di) for f in range(n)]); Dr=wrap(rujuk(D,ikut),1.); Dr=Ro.from_matrix(Dr).as_matrix(); P=cari(D,X,V,Dr,lam,dy,dn,tarik); s=P.copy()
    for it in range(8):      # haluskan, lalu tambah di tempat yang masih menyentuh
        s2=wrap(s,sg); D2,X2=lengan(D,X,Dr,s2[:,0],s2[:,1]); b=biaya(tembus(D2,X2,V)); 
        if b.max()<1e-4: break
        w=mxf((b>0).astype(float),5,mode='wrap')[:,None]; s=s+w*(P-s2)*.7+w*np.array([.03,.02])*np.sign(P-[dy,dn])
    o=tembus(D2,X2,V); print(k['n'],'yaw',np.degrees(s2[:,0].min()).round(),np.degrees(s2[:,0].max()).round(),'naik',np.degrees(s2[:,1].min()).round(),np.degrees(s2[:,1].max()).round(),{a:int(round(v.max()*1000)) for a,v in o.items()}); q=lokal(D2); return dict(n=k['n']+'_p',q=q,r=k['r'])
def lokal(D):
    L=np.zeros_like(D); L[:,0]=D[:,0]
    for j in range(1,NB): L[:,j]=np.einsum('fji,fjk->fik',D[:,IN[j]],D[:,j])
    q=Ro.from_matrix(L.reshape(-1,3,3)).as_quat().reshape(len(D),NB,4)
    for f in range(1,len(q)): q[f]=np.where((q[f]*q[f-1]).sum(-1,keepdims=True)<0,-q[f],q[f])
    return q
if __name__=='__main__':
    K=pickle.load(open('selection.pkl','rb')); O=[pasang(K[0]),pasang(K[1]),pasang(K[2],ikut=.45,dy=-.08,lam=.8,tarik=3.,sg=2.2)]; pickle.dump(O,open('selection_p.pkl','wb')); import base64,create as buat; buat.simpan(K); J=json.load(open('results/clips.json'))
    for j,o in zip(J,O):      # hanya lengan kiri yang berbeda, jadi hanya itu yang disimpan
        q=o['q']; gr=[b for b in LK if np.abs(q[:,b]-q[:1,b]).max()>1e-4]; j['p']=dict(t={str(b):[round(float(x),4) for x in q[0,b]] for b in LK if b not in gr},g=gr,q=base64.b64encode(np.round(q[:,gr]*32767).astype('<i2').tobytes()).decode())
    json.dump(J,open('results/clips.json','w'),separators=(',',':'))
