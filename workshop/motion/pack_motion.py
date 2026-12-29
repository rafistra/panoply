"""zirah satu tokoh dengan bobot rangka lengkap: gerak/results/<z>.json"""
import pickle,json; import sys,os; sys.path.insert(0,'/home/claude/zirah/rakit'); os.chdir('/home/claude/zirah')
from pack_body import *
from scipy.spatial import cKDTree
r=np.load('gerak/skeleton.npz'); NM=[str(x) for x in r['nama']]; IN=list(r['induk']); PS=[p for p in r['pos']]; ss=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
YR,YB=-.655,-.930; AR=np.radians([22.5,67.5,112.5,157.5]); ROK={}
for sd,sg in(('ki',1),('ka',-1)):
    for i,a in enumerate(AR): ROK[f'rok1{i+1}_{sd}']=(sg*a,YR,.150)
    for i,a in enumerate(AR): ROK[f'rok2{i+1}_{sd}']=(sg*a,YB,.205)
for n,(a,y,q) in ROK.items(): NM.append(n); IN.append(NM.index('pinggul') if n[3]=='1' else NM.index(n.replace('rok2','rok1'))); PS.append(np.array([np.sin(a)*q,y,np.cos(a)*q-.03]))
NM.append('gantung'); IN.append(0); PS.append(np.array([.1288,-.584,.1311])); PS=np.array(PS); IX={n:i for i,n in enumerate(NM)}; NB_=len(NM)
LAMA=list(np.load('gerak/skeleton.npz')['nama']); nama0=['badan']+[f'{a}_{s}' for s in('ki','ka') for a in ['lengan','siku','hasta','tangan']+[f'jari{i}{q}' for i in range(1,6) for q in(1,2,3)]]
ada=r['s']>.05; KT=cKDTree(r['v'][ada]); TT=r['T'][ada]/r['s'][ada][:,None]
def tubuhW(p,k=28,sg=.022):
    d,i=KT.query(p,k=k); d0=d[:,:1]; w=np.exp(-((d-d0)/sg)**2); w/=w.sum(1,keepdims=True); return np.einsum('ij,ijk->ik',w,TT[i])
def rokW(p):     # delapan sektor, belahan depan dan belakang tidak disambung
    n=len(p); W=np.zeros((n,NB_)); a=np.arctan2(np.abs(p[:,0]),p[:,2]+.03); t=np.clip((a-AR[0])/(AR[1]-AR[0]),0,2.9999); i=np.floor(t).astype(int); f=ss(t-i); b=ss((YB+.075-p[:,1])/.15)
    for sd,sel in(('ki',p[:,0]>=0),('ka',p[:,0]<0)):
        for j,wj in((i,1-f),(np.minimum(i+1,3),f)):
            for s_,wb in((1,1-b),(2,b)):
                kol=np.array([IX[f'rok{s_}{q+1}_{sd}'] for q in j]); np.add.at(W,(np.where(sel)[0],kol[sel]),(wj*wb)[sel])
    return W
KAKU=dict(helm='kepala',topi_baja='kepala',topi_kain='kepala',sarung='gantung',sabuk_pedang='pinggul',taji_emas='kaki',taji_kulit='kaki',topi_besi='kepala')
ROKL={'jubah','baju_rantai','gambeson','sabuk'}
def bobotL(m,p):
    n=len(p); l=m['lap']; W=np.zeros((n,NB_)); sis=np.where(p[:,0]>=0,'ki','ka')
    if l in KAKU:
        b=KAKU[l]; W[np.arange(n),[IX[b if b in IX else f'{b}_{s}'] for s in sis]]=1; return W
    if l=='lutut': W[np.arange(n),[IX['lutut_'+s] for s in sis]]=1; return W
    if l=='ikat_lutut': W[np.arange(n),[IX['betis_'+s] for s in sis]]=1; return W
    w0=np.ones(n)
    if m['kulit']:
        i=m['A']['skinIndex'].astype(int); w=m['A']['skinWeight'].astype(float); w=w/w.sum(1,keepdims=True); w0=np.zeros(n)
        for k in range(4):
            z=i[:,k]==0; w0+=np.where(z,w[:,k],0); s=~z&(w[:,k]>0); W[np.where(s)[0],[IX[nama0[q]] for q in i[s,k]]]+=w[s,k]
    B=np.zeros((n,NB_)); B[:,:len(r['nama'])]=tubuhW(p)
    # kaki kiri dan kanan tidak saling menarik
    for a in('paha','betis','kaki','jarik'):
        ki,ka=IX[a+'_ki'],IX[a+'_ka']; t=B[:,ki]+B[:,ka]; f=ss((p[:,0]+.02)/.04); B[:,ki]=t*f; B[:,ka]=t*(1-f)
    if l in ROKL:
        k=ss((YR+.055-p[:,1])/.11)[:,None]; B=B*(1-k)+rokW(p)*k
    if l in('tudung_rantai',):   # kepala tudung ikut kepala, tirainya di bahu
        pass
    return W+B*w0[:,None]
def kemasG(m,W):
    q=kemasM({**m,'kulit':False}); i=np.argsort(-W,1)[:,:4]; w=np.take_along_axis(W,i,1); w/=w.sum(1,keepdims=True); w8=np.round(w*255).astype(int); w8[:,0]+=255-w8.sum(1); q['b']=b64(np.where(w8>0,i,0).astype('u1')); q['w']=b64(w8.astype('u1')); return q
if __name__=='__main__':
    z='templar'; J={}; os.makedirs('gerak/results',exist_ok=True); SIM=[]; MM=[]
    for m in baca(z)['L']:
        if not m['vis'] or m['lap'] in('pedang','perisai'): continue
        mw=np.array(m['mw']).reshape(4,4).T; A=dict(m['A']); 
        if np.abs(mw-np.eye(4)).max()>1e-5: A['position']=(A['position']@mw[:3,:3].T+mw[:3,3]).astype(np.float32); q=np.linalg.inv(mw[:3,:3]).T; A['normal']=(A['normal']@q.T).astype(np.float32)
        m={**m,'A':A}; p=A['position'].astype(float); W=bobotL(m,p); n=m['nama']
        while n in [x[1] for x in SIM]: n+='~'
        SIM.append((m['lap'],n,p,W,m['I'])); MM.append(m)
    # jubah di bahu dan dada memakai bobot baju rantai di bawahnya, supaya keduanya bergerak bersama
    rp,rW=[(p,W) for l,n,p,W,_ in SIM if n=='baju_rantai'][0]; LN=[i for i,x in enumerate(NM) if x.startswith(('lengan','siku','hasta','tangan'))]; ok=(rW[:,LN].sum(1)<.7); rp,rW=rp[ok],rW[ok]; kr=cKDTree(rp)
    for i,(l,n,p,W,I) in enumerate(SIM):
        if l=='jubah':
            d,j=kr.query(p,k=60); w=np.exp(-((d-d[:,:1])/.028)**2); w/=w.sum(1,keepdims=True); k=ss((p[:,1]+.62)/.08)[:,None]; V=np.einsum('ij,ijk->ik',w,rW[j]); V[:,LN]*=ss((p[:,1]+.36)/.16)[:,None]; V/=V.sum(1,keepdims=True); W=W*(1-k)+V*k; SIM[i]=(l,n,p,W,I); jb=(cKDTree(p),W)
    for i,(l,n,p,W,I) in enumerate(SIM):      # rantai di bawah tepi jubah mengikuti jubahnya, jadi tidak menembus
        if n in('baju_rantai','tudung_rantai'): d,j=jb[0].query(p,k=10); w=np.exp(-((d-d[:,:1])/.010)**2); w/=w.sum(1,keepdims=True); k=(ss((.026-d[:,0])/.012)*ss((p[:,1]+.62)/.06)*(1-ss((W[:,LN].sum(1)-.30)/.25))*(1-ss((p[:,1]+(.17 if n[0]=='t' else 0))/.05)))[:,None]; SIM[i]=(l,n,p,W*(1-k)+np.einsum('ij,ijk->ik',w,jb[1][j])*k,I)
    # ketiak: bobot diratakan sepanjang jalanya supaya tidak bergerigi saat lengan terangkat
    from scipy.sparse import coo_matrix,diags
    for i,(l,n,p,W,I) in enumerate(SIM):
        if n not in('baju_rantai','jubah'): continue
        _,uq=np.unique(np.round(p,5),axis=0,return_inverse=True); uq=uq.ravel(); nu=uq.max()+1; t=uq[np.asarray(I).reshape(-1,3)]; e=np.vstack([t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]]); A=coo_matrix((np.ones(len(e)*2),(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,0]])),(nu,nu)).tocsr(); A.data[:]=1; A=diags(1/np.maximum(np.asarray(A.sum(1)).ravel(),1))@A
        c=np.bincount(uq); U=np.zeros((nu,W.shape[1])); np.add.at(U,uq,W); U/=c[:,None]; P=np.zeros((nu,3)); np.add.at(P,uq,p); P/=c[:,None]
        d=np.minimum(*[np.linalg.norm((P-[sx*.185,-.30,-.03])*[1,.8,1],axis=1) for sx in(1,-1)]); k=(1-ss((d-.09)/.08))[:,None]
        for _ in range(40): U=U*(1-k*.7)+(A@U)*k*.7
        SIM[i]=(l,n,p,U[uq],I)
        if l=='jubah': jb=(jb[0],U[uq])
    for i,(l,n,p,W,I) in enumerate(SIM):
        if l in('sabuk','sabuk_pedang'): d,j=jb[0].query(p,k=16); w=np.exp(-((d-d[:,:1])/.012)**2); w/=w.sum(1,keepdims=True); SIM[i]=(l,n,p,np.einsum('ij,ijk->ik',w,jb[1][j]),I)
    # pedang: letaknya di genggaman dan di sarung, dinyatakan terhadap tulang
    from scipy.spatial.transform import Rotation as Ro
    bd=json.load(open('rakit/results/body.json')); lg=bd['lg']['pedang']; D=np.eye(3); X=PS[IX['lengan_ka']].copy(); pr=None
    for t in('lengan_ka','siku_ka','hasta_ka','tangan_ka'):
        if pr is not None: X=X+D@(PS[IX[t]]-PS[IX[pr]])
        D=D@Ro.from_quat(lg[t]).as_matrix(); pr=t
    lt=bd['lt']['ksatria.pedang']; ST={'tangan':('tangan_ka',D.T@Ro.from_quat(lt['q']).as_matrix(),D.T@(np.array(lt['p'])-X))}; PDG=[]
    for m in baca(z)['L']:
        if m['lap']=='pedang': PDG.append((m['nama'],m['A']['position'].astype(float),m['I'])); q=kemasM({**m,'kulit':False}); q['l']='pedang'; J[m['nama']]=q
        if m['lap']=='perisai': q=kemasM({**m,'kulit':False}); q['l']='perisai'; J[m['nama']]=q
        if m['lap']=='sarung': mw=np.array(m['mw']).reshape(4,4).T; ST['sarung']=('gantung',mw[:3,:3],mw[:3,3]-PS[IX['gantung']])
    # perisai menempel di lengan bawah kiri
    lk=bd['lg']['perisai']; D=np.eye(3); X=PS[IX['lengan_ki']].copy(); pr=None
    for t in('lengan_ki','siku_ki'):
        if pr is not None: X=X+D@(PS[IX[t]]-PS[IX[pr]])
        D=D@Ro.from_quat(lk[t]).as_matrix(); pr=t
    lp=bd['lt']['templar.perisai']; PRS=[IX['siku_ki'],np.round(D.T@Ro.from_quat(lp['q']).as_matrix(),5).tolist(),np.round(D.T@(np.array(lp['p'])-X),5).tolist()]
    # segitiga rantai yang tertutup rapat oleh jubah tidak ikut dibawa
    pickle.dump((NM,IN,PS,SIM),open('gerak/sim_templar.pkl','wb')); pickle.dump((ST,PDG),open('gerak/sword.pkl','wb')); sys.path.insert(0,'gerak'); from drawing import TTP
    for m,(l,n,p,W,I) in zip(MM,SIM):
        if n in TTP:
            I=np.asarray(I).reshape(-1,3)[TTP[n]]; pk=np.unique(I); ub=np.full(len(p),-1); ub[pk]=np.arange(len(pk)); m={**m,'A':{k:v[pk] for k,v in m['A'].items()},'I':ub[I].astype(np.asarray(m['I']).dtype).reshape((-1,)+np.asarray(m['I']).shape[1:])}; W=W[pk]
        J[n]={**kemasG(m,W),'l':l}
    json.dump(dict(perisai=PRS,pedang={k:[IX[b],np.round(R,5).tolist(),np.round(p,5).tolist()] for k,(b,R,p) in ST.items()},tulang=[[n,int(i),*[round(float(x),5) for x in p]] for n,i,p in zip(NM,IN,PS)],j=J),open(f'gerak/results/{z}.json','w'),separators=(',',':')); print(z,NB_,'tulang',os.path.getsize(f'gerak/results/{z}.json')//1000,'KB',sum(len(s[2]) for s in SIM),sum(len(s[4]) for s in SIM))
    import pickle; pickle.dump((NM,IN,PS,SIM),open('gerak/sim_templar.pkl','wb'))
