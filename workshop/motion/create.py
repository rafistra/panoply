"""python3 create.py : membuat semua klip ke results/clips.json"""
from transfer import *; import base64,os
LG=json.load(open('/home/claude/zirah/rakit/results/body.json'))['lg']; J_=lambda ki,ka:{'ki':LG[ki],'ka':LG[ka]}
P=lambda lap,n:[(l,N_,p,W) for l,N_,p,W,_ in SIM if l in lap]
def titik(lap,sel=None,lk=6):
    A=[];B=[]
    for l,_,p,W,_ in SIM:
        if l in lap:
            s=np.ones(len(p),bool) if sel is None else sel(p,W); A.append(p[s][::lk]);B.append(W[s][::lk])
    return np.vstack(A),np.vstack(B)
def lbs(D,X,p,W):
    j=np.flatnonzero(W.max(0)>1e-3); o=np.zeros((len(D),len(p),3))
    for b in j: o+=W[None,:,b,None]*(np.einsum('fij,pj->fpi',D[:,b],p-PS[b])+X[:,None,b])
    return o
CYL=lambda q:(np.arctan2(q[...,0],q[...,2]+.03),q[...,1],np.hypot(q[...,0],q[...,2]+.03))
# ---- jari-jari luar badan dan dalam rok di pose ikat ----
NAx,NYx=72,160
def medan(lap,maks,sel=None):
    p,W=titik(lap,sel,1); a,y,r=CYL(p); ia=(np.round(a/(2*np.pi)*NAx).astype(int))%NAx; iy=np.clip(np.round(-y/.01).astype(int),0,NYx-1); F=np.full((NAx,NYx),0. if maks else 9.); (np.maximum if maks else np.minimum).at(F,(ia,iy),r); return F
badan0=lambda p,W:W[:,[i for i,n in enumerate(NM) if n.startswith(('lengan','siku','hasta','tangan','jari')) and not n.startswith('jarik')]].sum(1)<.1
FO=medan(('jubah','baju_rantai','sabuk'),True,badan0)
for _ in range(2): FO=np.maximum.reduce([FO]+[np.roll(FO,k,0) for k in(1,-1)]+[np.pad(FO,((0,0),(1,1)))[:,2:],np.pad(FO,((0,0),(1,1)))[:,:-2]])
FI=np.minimum(medan(('jubah',),False,badan0),medan(('baju_rantai',),False,badan0)); FI=np.minimum.reduce([FI,np.roll(FI,1,0),np.roll(FI,-1,0)])
ax0=lambda b:np.einsum
LGN={sd:titik(('baju_rantai','sarung_tangan','telapak'),lambda p,W,sd=sd:W[:,[IX['siku_'+sd],IX['hasta_'+sd],IX['tangan_'+sd]]+[i for i,n in enumerate(NM) if n.startswith('jari') and n[4].isdigit() and n.endswith(sd)]].sum(1)>.6,9) for sd in('ki','ka')}
def tembusL(D,X,sd):
    p,W=LGN[sd]; q=lbs(D,X,p,W); out=np.full(len(D),-9.)
    for b,lo,hi in((0,-1.4,-.52),(2,-.55,-.20)):
        l=np.einsum('fji,fpj->fpi',D[:,b],q-X[:,None,b])+PS[b]; a,y,r=CYL(l); ia=(np.round(a/(2*np.pi)*NAx).astype(int))%NAx; iy=np.clip(np.round(-y/.01).astype(int),0,NYx-1); s=(y<hi)&(y>lo); d=np.where(s,FO[ia,iy]-r,-9.); out=np.maximum(out,d.max(1))
    return out
KAKI=titik(('celana_rantai','lutut','ikat_lutut'),lambda p,W:p[:,1]<-.72,5)
JKI=titik(('jubah',),lambda p,W:(p[:,0]>.02)&(p[:,1]<-.55),2); SRG=np.vstack([p for l,_,p,_,_ in SIM if l=='sarung'])[::5]; root_=lambda X:X[:,0]
MJ=[.014]; KOP=dict(hospitaller1250=.85,hospitaller=.8,teutonik=.75)
def rok(D,X):
    n=len(D); q=lbs(D,X,*KAKI); l=np.einsum('fji,fpj->fpi',D[:,0],q-X[:,None,0])+PS[0]; a,y,r=CYL(l); ia=(np.round(a/(2*np.pi)*NAx).astype(int))%NAx; iy=np.clip(np.round(-y/.01).astype(int),0,NYx-1); dis=r+MJ[0]-FI[ia,iy]; dis=np.where(FI[ia,iy]>8,-9,dis); T1={};T2={}
    AR=np.radians([22.5,67.5,112.5,157.5])
    for sd,sg in(('ki',1),('ka',-1)):
        for k in range(4):
            c=sg*AR[k]; da=np.abs(np.angle(np.exp(1j*(a-c)))); w=ss((np.radians(33)-da)/np.radians(16)); s1=(y<-.74)&(y>-1.0); T1[sd,k]=np.max(np.where(s1&(w>0),dis/np.maximum(-.655-y,.05)*w,0),1).clip(0,.9)
    def env(t):
        t=mxf(t,3); o=t.copy()
        for f in range(1,n): o[f]=max(t[f],o[f-1]*.88)
        return gs(o,1.6,mode='nearest')
    A1=np.stack([T1[sd,k] for sd in('ki','ka') for k in range(4)],1); A1=np.stack([env(A1[:,i]) for i in range(8)],1)
    for s_ in(0,4):
        B=A1[:,s_:s_+4].copy(); B[:,1:]=np.maximum(B[:,1:],A1[:,s_:s_+3]*.3); B[:,:-1]=np.maximum(B[:,:-1],A1[:,s_+1:s_+4]*.3); A1[:,s_:s_+4]=B
    kp=KOP.get(__import__('os').environ.get('ZIR','templar'),0)
    if kp:       # jubah tertutup: sektor kiri dan kanan saling menarik di depan dan belakang
        for k in(0,3): t=np.maximum(A1[:,k],A1[:,k+4])*kp; A1[:,k]=np.maximum(A1[:,k],t); A1[:,k+4]=np.maximum(A1[:,k+4],t)
    A2=np.zeros_like(A1); m=0
    for sd,sg in(('ki',1),('ka',-1)):
        for k in range(4):
            c=sg*AR[k]; da=np.abs(np.angle(np.exp(1j*(a-c)))); w=ss((np.radians(40)-da)/np.radians(16)); s2=(y<-.96)&(y>-1.27); sisa=dis-A1[:,m][:,None]*(-.655-y); A2[:,m]=env(np.max(np.where(s2&(w>0),sisa/np.maximum(-.93-y,.06)*w,0),1).clip(0,.9)); m+=1
    # kain yang terdorong jatuh lurus lagi di ruas bawah
    if kp:
        for k in(0,3): t=np.maximum(A2[:,k]+A1[:,k],A2[:,k+4]+A1[:,k+4])*kp; A2[:,k]=np.maximum(A2[:,k],t-A1[:,k]); A2[:,k+4]=np.maximum(A2[:,k+4],t-A1[:,k+4])
    A2=np.where(A2>.01,A2,-A1*.7); A2=gs(A2,1.2,axis=0,mode='nearest'); m=0
    for sd,sg in(('ki',1),('ka',-1)):
        for k in range(4):
            c=sg*AR[k]; d=np.array([np.sin(c),0,np.cos(c)]); x=np.cross([0,-1,0],d); R1=Ro.from_rotvec(A1[:,m][:,None]*x).as_matrix(); R2=Ro.from_rotvec(A2[:,m][:,None]*x).as_matrix(); j=IX[f'rok1{k+1}_{sd}']; D[:,j]=D[:,0]@R1; D[:,IX[f'rok2{k+1}_{sd}']]=D[:,j]@R2; m+=1
    c=np.radians(75); d=np.array([np.sin(c),0,np.cos(c)]); x=np.cross([0,-1,0],d); D[:,IX['gantung']]=D[:,0]; X=maju(D,root_(X)); j=lbs(D,X,*JKI); j=np.einsum('fji,fpj->fpi',D[:,0],j-X[:,None,0])+PS[0]; a,y,r=CYL(j); s_=SRG-PS[IX['gantung']]; sudut=np.zeros(n)
    for f in range(n):
        F=np.zeros((NAx,NYx)); ia=(np.round(a[f]/(2*np.pi)*NAx).astype(int))%NAx; iy=np.clip(np.round(-y[f]/.01).astype(int),0,NYx-1); np.maximum.at(F,(ia,iy),r[f]); F=np.maximum.reduce([F,np.roll(F,1,0),np.roll(F,-1,0)]); F[:,1:]=np.maximum(F[:,1:],F[:,:-1]); t=0.
        for _ in range(4):
            q=s_@Ro.from_rotvec(x*t).as_matrix().T+PS[IX['gantung']]; aa,yy,rr=CYL(q); jj=(np.round(aa/(2*np.pi)*NAx).astype(int))%NAx,np.clip(np.round(-yy/.01).astype(int),0,NYx-1); de=(F[jj]+.004-rr)/np.maximum(-s_[:,1],.12)*(s_[:,1]<-.10); t+=max(de.max(),0)*.9
        sudut[f]=min(t,1.)
    sudut=gs(mxf(sudut,5),2.,mode='nearest'); D[:,IX['gantung']]=D[:,0]@Ro.from_rotvec(sudut[:,None]*x).as_matrix(); print('   sarung',np.degrees(sudut.min()).round(),np.degrees(sudut.max()).round()); return D,A1,A2
def lokal(D):
    L=np.zeros_like(D); L[:,0]=D[:,0]
    for j in range(1,NB): L[:,j]=np.einsum('fji,fjk->fik',D[:,IN[j]],D[:,j])
    q=Ro.from_matrix(L.reshape(-1,3,3)).as_quat().reshape(len(D),NB,4)
    for f in range(1,len(q)): q[f]=np.where((q[f]*q[f-1]).sum(-1,keepdims=True)<0,-q[f],q[f])
    return q
def ulangi(q,root,m):   # sambung akhir ke awal dalam m bingkai
    n=len(q)-m; w=ss(np.arange(m)/m)[:,None]; a,b=q[:m].copy(),q[n:n+m]; s=np.sign((a*b).sum(-1,keepdims=True)); c=b*s*(1-w[...,None])+a*w[...,None]; c/=np.linalg.norm(c,axis=-1,keepdims=True); r=root[n:n+m]*(1-w)+root[:m]*w; return np.concatenate([c,q[m:n]]),np.concatenate([r,root[m:n]])
def buat(nm,f,a,b,jari,ulang=20,tahan='diam',mulai=0.,maks=26,arah=None,halus=1.2,**kw):
    n=b-a; ab={'ki':np.full(n,mulai),'ka':np.full(n,mulai)}
    for it in range(10):
        D,root,sc=klip(f,a,b,arah,tahan,halus,ab,jari,**kw); X=maju(D,root); ada=False
        for sd in('ki','ka'):
            t=tembusL(D,X,sd); s=t>-.010
            if s.any() and it<9: ada=True; t2=gs(mxf(np.where(s,(t+.012)/.45*57.3,0),9),4,mode='nearest'); ab[sd]=np.minimum(ab[sd]+np.maximum(t2,np.where(gs(s.astype(float),3)>.05,.6,0)),maks)
        if not ada: break
    for sd in('ki','ka'): ab[sd]=gs(mxf(ab[sd],11),6,mode='nearest')
    D,root,sc=klip(f,a,b,arah,tahan,halus,ab,jari,**kw); X=maju(D,root); t=[tembusL(D,X,s).max()*1000 for s in('ki','ka')]
    if tahan=='jalan':
        v=np.polyfit(np.arange(n),root[:,2],1)[0]; vx=np.polyfit(np.arange(n),root[:,0],1); root=root.copy(); root[:,2]-=np.polyval(np.polyfit(np.arange(n),root[:,2],1),np.arange(n)); root[:,0]-=np.polyval(vx,np.arange(n)); X=maju(D,root)
    D,A1,A2=rok(D,X); q=lokal(D); 
    if ulang: q,root=ulangi(q,root,ulang)
    print(nm,'bingkai',len(q),'buka lengan',{s:(ab[s].min().round(1),ab[s].max().round(1)) for s in ab},'sisa tembus lengan mm',np.round(t,1),'rok',np.degrees(A1.max()).round(),np.degrees(A2.max()).round()); return dict(n=nm,q=q,r=root)
def simpan(K):
    o=[]
    for k in K:
        q=k['q']; tetap=[j for j in range(NB) if np.abs(q[:,j]-q[:1,j]).max()<1e-4]; gr=[j for j in range(NB) if j not in tetap]; o.append(dict(n=k['n'],f=len(q),t={str(j):[round(float(x),4) for x in q[0,j]] for j in tetap if abs(q[0,j,3])<.99999},g=gr,q=base64.b64encode(np.round(q[:,gr]*32767).astype('<i2').tobytes()).decode(),r=base64.b64encode(np.round(k['r']*10000).astype('<i2').tobytes()).decode()))
    json.dump(o,open('results/clips.json','w'),separators=(',',':')); print(os.path.getsize('results/clips.json')//1000,'KB')
if __name__=='__main__':
    kos=J_('kosongki','kosongka'); ped=J_('kosongki','pedang')
    import sys
    A=dict(diam=lambda:buat('diam','137_41',60,330,kos),diam2=lambda:buat('diam2','111_28',0,470,kos),diam3=lambda:buat('diam3','140_06',0,400,kos),diam4=lambda:buat('diam4','77_02',0,230,kos),diam5=lambda:buat('diam5','113_21',0,340,kos),diam6=lambda:buat('diam6','137_28',0,420,kos),lihat=lambda:buat('lihat','82_08',0,200,kos),
     jalan=lambda:buat('jalan','08_04',5,115,kos,0,'jalan'),jalan2=lambda:buat('jalan2','07_04',3,110,kos,0,'jalan'),jalan3=lambda:buat('jalan3','37_01',3,125,kos,0,'jalan'),jalan4=lambda:buat('jalan4','138_03',3,165,kos,0,'jalan'),
     pedang1=lambda:buat('pedang1','02_07',0,560,ped,0,tegak=(0,30)),pedang2=lambda:buat('pedang2','02_08',0,370,ped,0,tegak=(0,20)),pedang3=lambda:buat('pedang3','02_09',0,255,ped,0,tegak=(0,20)))
    lama={k['n']:k for k in pickle.load(open('klip.pkl','rb'))} if os.path.exists('klip.pkl') else {}
    for q in [x for x in sys.argv[1].split(',') if x!='-']: lama[q]=A[q]()
    def lup(nm,asal,lo,hi,m,a0=0,a1=9999):
        k=lama[asal]; q,r=k['q'],k['r']; n=len(q); bd=[i for i,x in enumerate(NM) if not x.startswith(('jari1','jari2','jari3','jari4','jari5','rok','gantung'))]; Q=q[:,bd]; best=(9,0,0)
        for a in range(max(2,a0),n-lo-m):
            for b in range(a+lo,min(a+hi,n-m,a1)):
                e=sum((1-np.abs((Q[a+c]*Q[b+c]).sum(-1))).sum() for c in(0,m//2,m-1))+np.abs(r[a]-r[b]).sum()*1.5
                if e<best[0]: best=(e,a,b)
        e,a,b=best; q2,r2=ulangi(q[a:b+m],r[a:b+m],m); print(nm,'dari',asal,a,b,'beda',round(float(e),3),'bingkai',len(q2)); return dict(n=nm,q=q2,r=r2)
    if 'lup' in sys.argv: J=[lup('berdiri','lihat',150,178,2) if 0 else {**lama['lihat'],'n':'berdiri'},lup('berjalan','jalan',28,45,9),lup('menebas','pedang3',50,75,9,22,110)]; pickle.dump(J,open('selection.pkl','wb')); simpan(J)
    K=list(lama.values()); pickle.dump(K,open('klip.pkl','wb'))
