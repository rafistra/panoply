# menutup jari sampai menyentuh gagang (silinder), dihitung dari kulit tangan kiri; tangan kanan cerminannya
from scipy.optimize import minimize
from scipy.spatial import cKDTree as _KD
_m=(mv[:,0]>0); _v=mv[_m]; _w=MW[_m]
_seg={(i,q):_v[_w[:,ix[f'jari{i}{q}_ki']]>.5] for i in range(1,6) for q in(1,2,3)}
_tl=_v[_w[:,ix['tangan_ki']]>.55]; _ap=np.cross(maju,telap)
for i in range(2,6):   # lipatan pangkal jari lunak: hanya bagian luar ruas pertama yang diuji
    a_,b_=P[f'finger-{i}-1'],P[f'finger-{i}-2']; e_=(b_-a_)/((b_-a_)@(b_-a_)); _seg[i,1]=_seg[i,1][(_seg[i,1]-a_)@e_>.45]
def _fk(o):
    R,T=dunia(o); return lambda i,q,p:(p-pos[ix[f'jari{i}{q}_ki']])@R[ix[f'jari{i}{q}_ki']].T+T[ix[f'jari{i}{q}_ki']]
def rancang(r,nama_='',**k):
    best=None
    for mi in(-4,2,8,14):
        for s in(.008,.016,.024,.032):
            y=rancang1(r,mi,s,cepat=True,**k)
            if best is None or y<best[0]: best=(y,mi,s)
    print('  terbaik',nama_,best); return rancang1(r,best[1],best[2],nama_=nama_,**k)
def rancang1(r,miring=14,s=.010,cepat=False,rapat=0,jempol=1.,empuk=.004,alami_=(45,62,38),batas=(96,112,78),nama_=''):
    """r: jari-jari gagang + tebal sarung tangan; miring: gagang melintang serong di telapak; s: jarak dari buku jari ke arah pergelangan"""
    PX=u(lebar*np.cos(np.radians(miring))+maju*np.sin(np.radians(miring))); PM=u(maju-PX*(maju@PX)); PT=np.cross(PX,PM); PT=PT*np.sign(PT@telap)
    kn=(P['finger-3-1']+P['finger-4-1'])/2; c0=kn-maju*s
    jr=lambda p,c:np.linalg.norm((p-c)-((p-c)@PX)[:,None]*PX,axis=1)-r
    tp=_tl[(np.abs((_tl-c0)@PX)<.036)]; rt=tp-c0; rt=rt[np.abs(rt@PM)<r]; dal=(rt@PT)+np.sqrt(np.maximum(r*r-(rt@PM)**2,0)); dal=np.sort(dal); tt=dal[int(len(dal)*.80)]; c=c0+PT*tt
    Y=0; o={}; alami=np.array(alami_,float)
    for i in range(2,6):
        def by(x,i=i):
            ob={f'jari{i}{q}_ki':sumbu(_ap,x[q-1]) for q in(1,2,3)}; g_=_fk(ob); y=0
            for q in(1,2,3): d=jr(g_(i,q,_seg[i,q]),c); m=np.sort(d)[:4].mean(); y+=(np.maximum(0,-d-.0022)**2).sum()*3e4+(max(0,m+.0008)*1000)**2*(.02,.05,.05)[q-1]
            k=g_(i,3,P[f'finger-{i}-4'][None])[0]-c; k=u(k-PX*(k@PX)); y+=max(0,.45-k@PT)**2*30+max(0,k@PM-.15)**2*20
            return y+(((np.array(x)-alami)/22)**2).sum()*.12+sum(max(0,-v)**2+max(0,v-b_)**2 for v,b_ in zip(x,batas))*.05
        z=min((minimize(by,x0,method='Nelder-Mead',options=dict(maxiter=110 if cepat else 400,xatol=.3,fatol=1e-3)) for x0 in((alami*.35,alami*.7) if cepat else (alami*.35,alami*.55,alami*.75,alami))),key=lambda z:z.fun); x=np.clip(z.x,0,batas); Y+=z.fun
        for q in(1,2,3): o[f'jari{i}{q}_ki']=sumbu(_ap,x[q-1])
    if cepat: return Y
    f=_fk(o); sud=[[round(np.degrees(np.arccos(np.clip((np.trace(o[f'jari{i}{q}_ki'])-1)/2,-1,1)))) for q in(1,2,3)] for i in range(2,6)]
    jari=np.concatenate([f(i,q,_seg[i,q]) for i in range(2,6) for q in(1,2,3)]+[_tl]); kd=_KD(jari)
    aj=u(np.cross(u(P['finger-1-3']-P['finger-1-1']),telap)); arah=u(PT*.9+PM*.35*jempol)
    def jem(x): return {'jari11_ki':sumbu(telap,x[0])@sumbu(maju,x[1])@sumbu(aj,x[2]),'jari12_ki':sumbu(aj,x[3]),'jari13_ki':sumbu(aj,x[4])}
    def biaya(x,rinci=False):
        g_=_fk({**o,**jem(x)}); p2,p3=g_(1,2,_seg[1,2]),g_(1,3,_seg[1,3]); p=np.concatenate([p2,p3]); d=jr(p,c); e,_=kd.query(p3); e2,_=kd.query(p2[::2])
        tip=g_(1,3,P['finger-1-4'][None])[0]; k=tip-c; ax=k@PX; kr=np.linalg.norm(k-ax*PX); k=u(k-ax*PX); dl=np.maximum(0,.0035-e); dl2=np.maximum(0,.0025-e2)
        # ruas ujung menempel ke gagang atau ke jari, tidak menembus, ujung melingkar ke sisi depan
        inside=0; C=0
        for i in range(2,6):
            for q in(2,3):
                a_=f(i,q,P[f'finger-{i}-{q}'][None])[0]; b_=f(i,q,P[f'finger-{i}-{min(q+1,4)}'][None])[0]; t=np.clip(((p-a_)@(b_-a_))/((b_-a_)@(b_-a_)),0,1); h=np.linalg.norm(p-a_-t[:,None]*(b_-a_),axis=1); C+=(np.maximum(0,.0088-h)**2).sum()
        y=(np.maximum(0,-d-.001)**2).sum()*4e4+C*4e4+min(abs(jr(p3,c).min()),abs(e.min()-.002))**2*4e4+(1-k@arah)*1.6+((ax-.030)/.02)**2*.25+rapat*((max(0,kr-r-.010)/.008)**2+(jr(p3,c).min()/.003)**2)-rapat*(1-k@arah)*1.4+(np.array(x)**2).sum()/60**2*.25+sum(max(0,abs(v_)-b_)**2 for v_,b_ in zip(x,(45,60,45,60,75)))*.02+sum(max(0,-v_-5)**2 for v_ in x[3:])*.02
        return (y,d.min(),e.min(),k@arah,ax) if rinci else y
    best=min((minimize(biaya,x0,method='Nelder-Mead',options=dict(maxiter=500,xatol=.2,fatol=1e-4)) for x0 in([0,0,0,20,20],[-20,30,0,30,30],[20,-30,0,30,30],[-20,-30,20,30,30],[20,30,20,30,30])),key=lambda z:z.fun); o.update(jem(best.x))
    print('genggam',nama_,'jarak telapak mm',round(tt*1000),'tekuk',sud,'jempol',best.x.round(),[round(float(z),4) for z in biaya(best.x,True)])
    kan={k.replace('_ki','_ka'):np.diag(mir)@R@np.diag(mir) for k,R in o.items()}
    return dict(CG=c,PX=PX,PM=PM,PT=PT,ki=o,ka=kan)
