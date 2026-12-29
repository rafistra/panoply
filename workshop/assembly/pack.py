"""berkas benda per zirah asal (results/<z>.json) dan data badan (results/body.json)"""
import re,os; from catalog import *; import drape as jatuh; from scipy.spatial import cKDTree; from scipy.spatial.transform import Rotation as Ro
O_=D+'results/'; os.makedirs(O_,exist_ok=True); b64=lambda a:base64.b64encode(np.ascontiguousarray(a).tobytes()).decode()
SENJATA={'ksatria':[('pedang','pedang')],'mamluk':[('pedang','pedang'),('perisai','perisai')],'norman':[('pedang','pedang'),('perisai','perisai')],'richard':[('pedang','pedang'),('perisai','perisai')],'mongol':[('pedang','pedang'),('busur','busur')],'panah':[('pedang','pedang'),('busur','busur+lepas'),('buckler','buckler')],'kirasir':[('pedang','pedang'),('pistol','pistol'),('pistolkiri','pistolkiri')],'masamune':[('katana','katana')],'majapahit':[('keris','keris'),('tombak','tombak'),('perisai','perisai')],'templar1170':[('tombak','tombak'),('perisai','perisai')],'templar1300':[('gada','gada'),('perisai','perisai')],'turkopol':[('tombak','tombak'),('busur','busur'),('perisai','perisai')],'milan':[('kapak','kapak')],'samurai':[('yumi','yumi')],'hospitaller':[('perisai','perisai')],'hospitaller1250':[('perisai','perisai')],'teutonik':[('perisai','perisai')]}
SENJATA['ksatria'].append(('perisai','perisai')); SENJATA['templar']=[('perisai_muka','perisai')]
def kemasJ(L,ruang):
    J={}
    mx=max(np.abs(P).max() for _,P,_ in L); sk=int(32000/max(mx,.33))
    for m,P,N in L:
        n=m['nama']; 
        while n in J: n+='~'
        q=dict(p=b64(np.round(P*sk).astype('<i2')),n=b64(np.round(u_(N)*127).astype('i1')),i=b64(m['I'].reshape(-1).astype('<u2' if len(P)<65536 else '<u4')))
        A=m['A']
        if 'uv' in A and m['m']['peta']: a=A['uv'].min(0);b=A['uv'].max(0); q['u']=b64(np.round((A['uv']-a)/np.maximum(b-a,1e-6)*65535).astype('<u2')); q['ur']=[float(x) for x in (*a,*b)]
        if 'color' in A and m['m']['vc']: q['c']=b64(np.round(np.clip(A['color'][:,:3],0,1)*255).astype('u1'))
        J[n]=q
    return dict(s=sk,j=J)
mat=lambda k:(Ro.from_quat(k['q']).as_matrix(),np.array(k['p']))
def putar(L):  # benda yang tersimpan dalam letak dunia: pusat + sumbu utama
    V=np.vstack([m['A']['position'] for m in L]).astype(float); return V
def rapikan(z,id,L):
    out=[(m,m['A']['position'].astype(float),m['A']['normal'].astype(float)) for m in L]; V=np.vstack([p for _,p,_ in out])
    if (z,id)==('panah','pedang'):      # hulu di atas, bilah ke +Y, pangkal di tengah gagang
        g=np.vstack([p for m,p,_ in out if 'kulit' in m['nama']]); b=np.vstack([p for m,p,_ in out if 'baja' in m['nama']]); c=g.mean(0); y=u_(b.mean(0)-c); C=np.cov((V-V.mean(0)).T); w,E=np.linalg.eigh(C); 
        s=np.vstack([p for m,p,_ in out if 'besi' in m['nama']]); s0=s-c-np.outer((s-c)@y,y); w,E=np.linalg.eigh(np.cov(s0.T)); x=E[:,-1]; x=u_(x-y*(x@y)); R=np.stack([x,y,np.cross(x,y)]); return [(m,(p-c)@R.T,n@R.T) for m,p,n in out]
    if id=='buckler':
        c=V.mean(0); w,E=np.linalg.eigh(np.cov((V-c).T)); zz=E[:,0]; b=np.vstack([p for m,p,_ in out if 'tali' in m['nama'] or 'kayu' in m['nama']]); 
        if (b.mean(0)-c)@zz>0: zz=-zz
        # sisi luar = +z
        y=u_(np.array([0,1.,0])-zz*zz[1]); R=np.stack([np.cross(y,zz),y,zz]); return [(m,(p-c)@R.T,n@R.T) for m,p,n in out]
    return out
G={}
for z in HZ+['majapahit']:
    j=baca(z); it={}
    if z in HZ and z not in('ksatria','templar','sersan'):
        it['helm']=kemasJ([(m,m['W'],m['A']['normal'].astype(float)@np.array(m['mw']).reshape(4,4)[:3,:3]) for m in j['L'] if m['lap']=='helm'],'helm')
    for id,l in SENJATA.get(z,[]):
        L=[m for m in j['L'] if m['lap'] in l.split('+')]; R=rapikan(z,id,L)
        if z=='templar': R=[]; continue
        it[id]=kemasJ(R,'x'); V=np.vstack([p for _,p,_ in R]); G[z,id]=(V,R)
    if it: json.dump(it,open(O_+z+'.json','w'),separators=(',',':')); print(z,{k:sum(len(x['p']) for x in v['j'].values())//1000 for k,v in it.items()},os.path.getsize(O_+z+'.json')//1000,'KB')
# ---- letak benda ----
LT={}; kel=lambda z,n:baca(z)['kel'][n]; r4=lambda a:[round(float(x),5) for x in a]
pd=kel('ksatria','pedang'); pr=kel('ksatria','perisai')
def set_(k,z,n,lg): x=kel(z,n); LT[k]=dict(q=r4(x['q']),p=r4(x['p']),l=lg)
for z in('ksatria','mamluk','norman','richard','mongol','panah','kirasir'): LT[z+'.pedang']=dict(q=r4(pd['q']),p=r4(pd['p']),l='pedang')
LT['majapahit.keris']=dict(q=r4(pd['q']),p=r4(pd['p']),l='pedang'); LT['panah.busur']=dict(q=r4(pd['q']),p=r4(pd['p']),l='pedang')
set_('masamune.katana','masamune','katana','katana'); set_('majapahit.tombak','majapahit','tombak','tombakm'); set_('templar1170.tombak','templar1170','tombak','tombak'); LT['turkopol.tombak']=dict(LT['templar1170.tombak']); set_('templar1300.gada','templar1300','gada','pedang'); set_('milan.kapak','milan','kapak','kapak'); set_('kirasir.pistol','kirasir','pistol','pistol')
set_('samurai.yumi','samurai','yumi','yumi')
hm=lambda z,s:np.array(baca(z)['tulang']['tangan_'+s]['w']).reshape(4,4).T
def M4(k): A=np.eye(4); A[:3,:3],A[:3,3]=mat(k); return A
for z in('mongol','turkopol'): 
    A=hm('samurai','ki')@np.linalg.inv(hm(z,'ki'))@M4(kel(z,'tarik09')); LT[z+'.busur']=dict(q=r4(Ro.from_matrix(A[:3,:3]).as_quat()),p=r4(A[:3,3]),l='yumi')
for z in('ksatria','templar','hospitaller','hospitaller1250','norman','richard','templar1170','templar1300','teutonik'): set_(z+'.perisai',z,'perisai','perisai')
set_('mamluk.perisai','mamluk','perisai','turs'); set_('majapahit.perisai','majapahit','perisai','bundar'); set_('kirasir.pistolkiri','kirasir','pistolkiri','pistolki')
def geser(z,id,asal,dz):      # perisai lain di letak perisai asal, digeser sepanjang sumbu z-nya
    R,p=mat(kel(asal,'perisai')); return dict(q=r4(kel(asal,'perisai')['q']),p=r4(p+R@np.array([0,0,dz])),l='turs')
bk=lambda z,id,rx:np.vstack([p for m,p,_ in G[z,id][1] if re.search(rx,m['nama'])])
print('z mamluk',bk('mamluk','perisai','turs')[:,2].min().round(3),bk('mamluk','perisai','tali')[:,2].min().round(3),'turkopol papan',bk('turkopol','perisai','papan')[:,2].min().round(3),bk('turkopol','perisai','papan')[:,2].max().round(3),'tali',bk('turkopol','perisai','tali')[:,2].min().round(3),bk('turkopol','perisai','tali')[:,2].max().round(3),'muka',bk('turkopol','perisai','muka')[:,2].min().round(3),bk('turkopol','perisai','muka')[:,2].max().round(3)); V=G['panah','buckler'][0]; print('buckler',V.min(0).round(3),V.max(0).round(3)); V=G['panah','pedang'][0]; print('pedang panah',V.min(0).round(3),V.max(0).round(3))
LT['turkopol.perisai']=geser('turkopol','perisai','mamluk',-.02); LT['panah.buckler']=geser('panah','buckler','mamluk',0); _R,_p=mat(kel('mamluk','perisai')); LT['panah.buckler']['p']=r4(_p+_R@np.array([-.165,.013,-.080]))
LT['kirasir.pedang']['q']=r4((Ro.from_quat(pd['q'])*Ro.from_euler('y',90,degrees=True)).as_quat())
LG={}
def lengan(k,z,s): LG[k]={n:r4(x['q']) for n,x in baca(z)['tulang'].items() if n.endswith('_'+s)}
for k,z,s in(('pedang','ksatria','ka'),('katana','masamune','ka'),('tombakm','majapahit','ka'),('tombak','templar1170','ka'),('kapak','milan','ka'),('pistol','kirasir','ka'),('kosongka','sersan','ka'),('perisai','ksatria','ki'),('turs','mamluk','ki'),('bundar','majapahit','ki'),('yumi','samurai','ki'),('pistolki','kirasir','ki'),('kosongki','sersan','ki')): lengan(k,z,s)
# ---- medan kepala: jari-jari menurut arah dari (0,.02,0) ----
NA,NB,CC=72,40,np.array([0,.02,0.])
def arah(p): d=p-CC; r=np.linalg.norm(d,axis=1); return (np.arctan2(d[:,0],d[:,2])/(2*np.pi)*NA)%NA,np.arccos(np.clip(d[:,1]/np.maximum(r,1e-9),-1,1))/np.pi*(NB-1),r
def medan(P,maks):
    a,b,r=arah(P); F=np.full((NA,NB),0. if maks else 9.); i=np.round(a).astype(int)%NA; j=np.round(b).astype(int); (np.maximum if maks else np.minimum).at(F,(i,j),r); return F
from scipy.ndimage import minimum_filter,maximum_filter
def isi(F,maks):
    k=(F>0)&(F<8)
    for _ in range(6):
        S=np.where(k,F,0); w=k.astype(float); s=sum(np.roll(S,q,0) for q in(1,-1))+np.pad(S,((0,0),(1,1)))[:,2:]+np.pad(S,((0,0),(1,1)))[:,:-2]; c=sum(np.roll(w,q,0) for q in(1,-1))+np.pad(w,((0,0),(1,1)))[:,2:]+np.pad(w,((0,0),(1,1)))[:,:-2]; b=~k&(c>1); F=np.where(b,s/np.maximum(c,1),F); k=k|b
    return F
def tutup1(F,maks): return (maximum_filter if maks else minimum_filter)(F,size=3,mode=('wrap','nearest'))
mk=[m for m in baca('milan')['L'] if m['lap']=='manekin'][0]; vk=mk['W']; tk=mk['I'][vk[mk['I']][:,:,1].min(1)>-.24]; Pk=sampel(vk,tk,.003)[0]; Pk=Pk[np.hypot(Pk[:,0],Pk[:,2]+.02)<.13]; kulit=isi(medan(Pk,True),True)
u16=lambda F:b64(np.round(np.clip(F,0,.65)*1e5).astype('<u2')); hm_={}
for h in HL:
    P=[]
    for n,v,t in helm(h):
        if re.search('sabuk_depan|dagu__(kulit|tali|linen|gesper)|telinga__tali|hiasan|jambul|bulu|maedate|tanduk|singa|kipas',n) or (h in('norman','panah','turkopol') and 'dagu' in n): continue
        s=t[v[t][:,:,1].min(1)>-.24]
        if len(s): P.append(sampel(v,s,.003)[0])
    F=medan(np.vstack(P),False); hm_[h]=tutup1(isi(F,False),False)
luar={}
for k in ZL:
    P=[Pk]
    for l,n,v,t in badan(k,True):
        if l in('rantai','menpo','rambut','ikat','jamang','topi_baja'): continue
        P.append(sampel(v,t[v[t][:,:,1].min(1)>-.24],.003)[0])
    P=np.vstack(P); luar[k]=isi(medan(P,True),True)
if __name__=='__main__':
    print('ruang di dalam helm, mm (min dan persentil 5), daerah atas dagu')
    b=np.arange(NB)/(NB-1)*180; d=b<115
    for h in HL: q=(hm_[h]-kulit)[:,d]; q=q[(hm_[h][:,d]<8)&(kulit[:,d]>0)]; print('%-18s'%h,(1000*np.percentile(q,[0,5,50])).round(1))
    JT=json.load(open('drape.json'))
    json.dump(dict(lt=LT,lg=LG,kulit=u16(kulit),luar={k:u16(luar[k]) for k in ZL},helm={h:u16(hm_[h]) for h in HL},jt=JT),open(O_+'body.json','w'),separators=(',',':')); print(os.path.getsize(O_+'body.json')//1000,'KB',sum(os.path.getsize(O_+f) for f in os.listdir(O_))//1000)
