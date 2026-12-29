"""memindahkan rekaman CMU ke rangka zirah, menahan telapak kaki, memberi ruang lengan, dan menghitung ayunan rok"""
import pickle,json,sys; from bvh import *
from scipy.ndimage import gaussian_filter1d as gs, maximum_filter1d as mxf, median_filter
NM,IN,PS,SIM=pickle.load(open('/home/claude/zirah/gerak/sim_'+__import__('os').environ.get('ZIR','templar')+'.pkl','rb')); IX={n:i for i,n in enumerate(NM)}; NB=len(NM); LANT=-1.644
u=lambda a:a/np.maximum(np.linalg.norm(a,axis=-1,keepdims=True),1e-9); ss=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
def arc(a,b):
    a,b=u(np.asarray(a,float)),u(np.asarray(b,float)); a,b=np.broadcast_arrays(a,b); c=np.cross(a,b); d=(a*b).sum(-1); K=np.zeros(a.shape[:-1]+(3,3)); K[...,0,1]=-c[...,2];K[...,0,2]=c[...,1];K[...,1,0]=c[...,2];K[...,1,2]=-c[...,0];K[...,2,0]=-c[...,1];K[...,2,1]=c[...,0]; return np.eye(3)+K+K@K/(1+d)[...,None,None]
def ry(t): c,s=np.cos(t),np.sin(t); z=np.zeros_like(c); o=np.ones_like(c); return np.stack([np.stack([c,z,s],-1),np.stack([z,o,z],-1),np.stack([-s,z,c],-1)],-2)
def lembut(R,sg):   # haluskan putaran di waktu
    q=Ro.from_matrix(R.reshape(-1,3,3)).as_quat().reshape(R.shape[:-2]+(4,)); 
    for f in range(1,len(q)): q[f]=np.where((q[f]*q[f-1]).sum(-1,keepdims=True)<0,-q[f],q[f])
    q=gs(q,sg,axis=0,mode='nearest'); return Ro.from_quat(q.reshape(-1,4)).as_matrix().reshape(R.shape)
PETA=dict(pinggul='Hips',perut='Spine',dada='Spine1',leher='Neck1',kepala='Head',selangka='Shoulder',lengan='Arm',siku='ForeArm',tangan='Hand',paha='UpLeg',betis='Leg',kaki='Foot',jarik='ToeBase')
def maju(D,root):   # posisi sendi dari putaran dunia
    n=len(D); X=np.zeros((n,NB,3)); X[:,0]=root
    for j in range(1,NB): X[:,j]=X[:,IN[j]]+np.einsum('fij,j->fi',D[:,IN[j]],PS[j]-PS[IN[j]])
    return X
def klip(f,a,b,hadap=None,tahan='diam',halus=1.2,lengan=0.,jari=None,tegak=None,tunduk=3.,condong=2.):
    B=baca(f'bvh/{f}.bvh'); i=B['N'].index; W=B['W'][1:][a:b]; S=B['X'][1:][a:b]; O=B['O']; n=len(W)
    fw=W[:,0,:,2].mean(0); y=np.arctan2(fw[0],fw[2]) if hadap is None else np.radians(hadap); Q=ry(np.array(-y)); W=np.einsum('ij,fbjk->fbik',Q,W); S=S@Q.T
    sk=lambda x:PS[IX['betis_ki']]-PS[IX['paha_ki']]
    l1=np.linalg.norm(PS[IX['betis_ki']]-PS[IX['paha_ki']]); l2=np.linalg.norm(PS[IX['kaki_ki']]-PS[IX['betis_ki']]); sc=(l1+l2)/(np.linalg.norm(O[i('LeftLeg')])+np.linalg.norm(O[i('LeftFoot')]))
    D=np.tile(np.eye(3),(n,NB,1,1))
    for t in('pinggul','perut','dada','leher','kepala'): D[:,IX[t]]=W[:,i(PETA[t])]
    # nol rekaman tiap orang berbeda: rata-ratakan tegak punggung dan pandangan
    rf=slice(None) if tegak is None else slice(*tegak)
    def pit(R): f=R[rf,:,2]; return np.degrees(np.arctan2(-f[:,1],np.hypot(f[:,0],f[:,2]))).mean()
    def putar(t,dg): C_=Ro.from_euler('x',dg,degrees=True).as_matrix(); D[:,IX[t]]=D[:,IX[t]]@C_
    cd=pit(D[:,IX['dada']]); cp=pit(D[:,0]); ck=pit(D[:,IX['kepala']]); cl=pit(D[:,IX['leher']])
    if condong is not None: putar('dada',condong-cd); putar('perut',condong*.7-pit(D[:,IX['perut']])); putar('pinggul',np.clip(condong*.4-cp,-12,12))
    if tunduk is not None: putar('kepala',tunduk-ck); putar('leher',(tunduk+(condong or 0))*.5+6-cl)
    for sd,L in(('ki','Left'),('ka','Right')):
        g=lambda t:W[:,i(L+PETA[t])]
        # selangka: hanya sebagian gerak bahu
        rel=np.einsum('fji,fjk->fik',D[:,IX['dada']],g('selangka')); rm=Ro.from_matrix(rel).mean(); rv=(rm.inv()*Ro.from_matrix(rel)).as_rotvec()*.6; D[:,IX['selangka_'+sd]]=D[:,IX['dada']]@Ro.from_rotvec(rv).as_matrix()
        aL=arc(O[i(L+'ForeArm')],PS[IX['siku_'+sd]]-PS[IX['lengan_'+sd]]); aF=arc(O[i(L+'Hand')],PS[IX['tangan_'+sd]]-PS[IX['siku_'+sd]]); D[:,IX['lengan_'+sd]]=g('lengan')@aL.T; D[:,IX['siku_'+sd]]=g('siku')@aF.T; D[:,IX['tangan_'+sd]]=g('tangan')@aF.T
        aU=arc(O[i(L+'Leg')],PS[IX['betis_'+sd]]-PS[IX['paha_'+sd]]); aS=arc(O[i(L+'Foot')],PS[IX['kaki_'+sd]]-PS[IX['betis_'+sd]]); D[:,IX['paha_'+sd]]=g('paha')@aU.T; D[:,IX['betis_'+sd]]=g('betis')@aS.T; D[:,IX['kaki_'+sd]]=g('kaki'); D[:,IX['jarik_'+sd]]=g('jarik')
    D=lembut(D,halus); S=gs(S,halus,axis=0,mode='nearest')
    # lengan dijauhkan dari badan
    if np.any(lengan):
        for sd,sg in(('ki',1),('ka',-1)):
            ax=np.einsum('fij,j->fi',D[:,IX['dada']],[0,0,1.]); M=Ro.from_rotvec(ax*np.radians(np.broadcast_to(lengan[sd] if isinstance(lengan,dict) else lengan,n))[:,None]*sg).as_matrix()
            for t in('lengan','siku','tangan'): D[:,IX[f'{t}_{sd}']]=M@D[:,IX[f'{t}_{sd}']]
    for sd in('ki','ka'):      # puntiran lengan bawah dibagi rata
        a,c=D[:,IX['siku_'+sd]],D[:,IX['tangan_'+sd]]; ax=u(PS[IX['tangan_'+sd]]-PS[IX['siku_'+sd]]); q=Ro.from_matrix(np.einsum('fji,fjk->fik',a,c)).as_quat(); q=np.where(q[:,3:]<0,-q,q); tw=2*np.arctan2(q[:,:3]@ax,q[:,3]); D[:,IX['hasta_'+sd]]=a@Ro.from_rotvec(ax*(tw*.5)[:,None]).as_matrix()
        p=IX['tangan_'+sd]
        for q_ in range(1,6):
            for k in(1,2,3):
                j=IX[f'jari{q_}{k}_{sd}']; L_=Ro.from_quat(jari[sd][f'jari{q_}{k}_{sd}']).as_matrix(); D[:,j]=D[:,IN[j]]@L_
    # akar dan telapak kaki
    kk=S[:,[i('LeftFoot'),i('RightFoot')]]
    if tahan=='jalan':     # lantai rekaman bisa miring: luruskan
        mn=kk[:,:,1].min(1); k_=max(1,n//10); wt=np.array([np.arange(q,min(q+k_*2,n))[np.argmin(mn[q:q+k_*2])] for q in range(0,n-k_,k_)]); pf=np.polyfit(wt,mn[wt],1); S=S.copy(); S[:,:,1]-=np.polyval(pf,np.arange(n))[:,None]-mn.min(); kk=S[:,[i('LeftFoot'),i('RightFoot')]]
    tb=np.percentile(kk[:,:,1],4); cx=S[:,0].mean(0) if tahan!='jalan' else S[0,0]
    root=(S[:,0]-[cx[0],0,cx[2]])*sc; root[:,1]=LANT+.071+(S[:,0,1]-tb)*sc-(S[:,0,1]-tb)*0; hipd=(PS[IX['paha_ki']]-PS[0]); srcd=O[i('LeftUpLeg')]*sc; root[:,1]+=-(hipd[1]-srcd[1]); root[:,1]-=.006
    X=maju(D,root)
    if tahan=='jalan':     # pinggul turun sedikit supaya kaki yang menapak tidak sampai lurus mentok
        PJ=l1+l2; tur=np.zeros(n)
        for sd in('ki','ka'): h=np.linalg.norm(X[:,IX['kaki_'+sd]]-X[:,IX['paha_'+sd]],axis=1); tur=np.maximum(tur,h-PJ*.980)
        root[:,1]-=gs(mxf(np.maximum(tur,0),7),3,mode='nearest')+.004; X=maju(D,root)
    for m,(sd,L) in enumerate((('ki','LeftFoot'),('ka','RightFoot'))):
        ak=X[:,IX['kaki_'+sd]].copy(); h=(kk[:,m,1]-tb)*sc; v=np.linalg.norm(np.gradient(gs(kk[:,m],1,axis=0),axis=0)[:, [0,2]],axis=1)*30*sc; c=median_filter(((h<.035)&(v<(.16 if tahan!='jalan' else .30))).astype(int),7)>0
        T_=ak.copy(); T_[:,1]=LANT+.071+np.maximum(h,0)
        # kunci tiap selang sentuh
        ed=np.flatnonzero(np.diff(np.r_[0,c.astype(int),0])); W_=np.zeros(n); LK=np.zeros((n,3)); berat=np.zeros(n)
        for s,e in zip(ed[::2],ed[1::2]):
            q=np.median(T_[s:e],0); q[1]=LANT+.071; w=ss((np.arange(n)-(s-6))/6)*ss(((e+5)-np.arange(n))/6); LK+=w[:,None]*q; berat+=w
        b_=np.clip(berat,0,1)[:,None]; T2=T_*(1-b_)+LK/np.maximum(berat,1e-6)[:,None]*b_; T2=gs(T2,1.0,axis=0,mode='nearest')
        def kaki_(T2,D=D,sd=sd):
          H=X[:,IX['paha_'+sd]]; K=X[:,IX['betis_'+sd]]; d=T2-H; dl=np.linalg.norm(d,axis=1); PJ=l1+l2; da,ds=PJ*.968,PJ*.026; dl2=np.where(dl>da,da+ds*(1-np.exp(-np.maximum(dl-da,0)/ds)),dl); d=d/dl[:,None]; T2=H+d*dl2[:,None]; pl=K-H; pl-=d*(pl*d).sum(1,keepdims=True); fr=np.einsum('fij,j->fi',D[:,IX['paha_'+sd]],[0,0,1.]); pl=pl+fr*.02; pl-=d*(pl*d).sum(1,keepdims=True); pl=u(pl); ca=(l1**2+dl2**2-l2**2)/(2*l1*dl2); K2=H+d*(l1*ca)[:,None]+pl*(l1*np.sqrt(np.maximum(1-ca**2,0)))[:,None]
          a=D[:,IX['paha_'+sd]]; v1=np.einsum('fij,j->fi',a,PS[IX['betis_'+sd]]-PS[IX['paha_'+sd]]); D[:,IX['paha_'+sd]]=arc(v1,K2-H)@a; a=D[:,IX['betis_'+sd]]; v2=np.einsum('fij,j->fi',a,PS[IX['kaki_'+sd]]-PS[IX['betis_'+sd]]); D[:,IX['betis_'+sd]]=arc(v2,T2-K2)@a
        kaki_(T2.copy())
        # telapak rata saat menapak
        F=D[:,IX['kaki_'+sd]]; fz=F[:,:,2].copy(); fz[:,1]=0; yw=np.arctan2(fz[:,0],fz[:,2]); FL=ry(yw); q=Ro.from_matrix(np.einsum('fji,fjk->fik',F,FL)).as_rotvec()*gs(b_[:,0],2)[:,None]; D[:,IX['kaki_'+sd]]=F@Ro.from_rotvec(q).as_matrix()
        # ujung kaki dan tumit tidak turun di bawah lantai; jari rata selama masih menyentuh
        F=D[:,IX['kaki_'+sd]]; pj=PS[IX['jarik_'+sd]]-PS[IX['kaki_'+sd]]; tj=np.einsum('fij,j->fi',F,pj)[:,1]; tm=np.einsum('fij,j->fi',F,np.array([0,-.062,-.05]))[:,1]; naik=np.maximum(np.maximum(LANT+.016-(T2[:,1]+tj),LANT+.004-(T2[:,1]+tm)),0); T3=T2.copy(); T3[:,1]+=gs(mxf(naik,3),.8,mode='nearest'); kaki_(T3)
        yj=T3[:,1]+tj-LANT; dt=ss((.075-yj)/.05); fz=F[:,:,2].copy(); fz[:,1]=0; FL=ry(np.arctan2(fz[:,0],fz[:,2])); q=Ro.from_matrix(np.einsum('fji,fjk->fik',F,FL)).as_rotvec()*dt[:,None]; D[:,IX['jarik_'+sd]]=F@Ro.from_rotvec(q).as_matrix()
        rl=Ro.from_matrix(np.einsum('fji,fjk->fik',D[:,IX['paha_'+sd]],D[:,IX['betis_'+sd]])).as_rotvec(); D[:,IX['lutut_'+sd]]=D[:,IX['paha_'+sd]]@Ro.from_rotvec(rl*.5).as_matrix()
    for j in range(NB):
        if NM[j].startswith('rok') or NM[j]=='gantung': D[:,j]=D[:,0]
    return D,root,sc
