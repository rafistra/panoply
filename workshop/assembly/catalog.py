from base import *
# badan: lapisan kepala bawaan (dilepas/ditekan), benda di tangan (dilepas), dan lapisan yang tetap disembunyikan
KPL=dict(ksatria='topi_kain topi_baja tudung_rantai rantai',templar='topi_kain topi_baja tudung_rantai',sersan='topi_kain topi_baja tudung_rantai',samurai='eboshi',mamluk='topi',hospitaller='topi tudung',hospitaller1250='topi tudung',majapahit='rambut ikat jamang',masamune='hachimaki menpo',kirasir='',milan='',mongol='topi',norman='coif tudung ventail',panah='coif tudung',richard='topi tudung',templar1170='topi tudung',templar1283='topi',templar1300='topi tudung tudungb',teutonik='topi tudung',turkopol='topi')
KPL={k:v.split() for k,v in KPL.items()}
PGG=dict(ksatria='pedang perisai',templar='pedang perisai',sersan='',samurai='yumi panah',mamluk='pedang perisai',hospitaller='pedang perisai',hospitaller1250='pedang perisai',majapahit='tombak perisai',masamune='katana',kirasir='pistol pistolkiri',milan='kapak',mongol='panah tarik09',norman='pedang perisai',panah='busur tarik baut',richard='pedang perisai',templar1170='tombak perisai',templar1283='',templar1300='gada perisai',teutonik='pedang perisai',turkopol='panah tarik09 tombak')
PGG={k:v.split() for k,v in PGG.items()}
RANTAI=['ksatria','templar','sersan','hospitaller','hospitaller1250','norman','panah','richard','templar1170','templar1300','teutonik']  # badan bertudung rantai
T4='mesh'
NF=dict(emas='gold_cross',lengkung='horns',bola='gold_balls',sirip='fins',kipas='fans',ular='snakes',tutup='closed')   # id helm -> nama berkas
def helm_luar(d,f):       # berkas helm tambahan
    j=json.load(open(f'/home/claude/zirah/src/buku/{d}/{NF.get(f,f)}.json')); L=[]
    for n,q in j['jala'].items(): L.append((n,np.frombuffer(base64.b64decode(q['p']),'<i2').reshape(-1,3)/j['skala'],np.frombuffer(base64.b64decode(q['i']),'<u2').astype(int).reshape(-1,3)))
    return L
HZ=['ksatria','templar','sersan','hospitaller','hospitaller1250','samurai','mamluk','masamune','kirasir','milan','mongol','norman','panah','richard','templar1170','templar1300','teutonik','turkopol']
def helm(i):
    if ':' in i: z,f=i.split(':'); return helm_luar(dict(teutonik='helmets_teutonik',kirasir='helmets_kirasir')[z],f)
    l='topi_besi' if i=='sersan' else 'helm'; return [(m['nama'],m['W'],m['I']) for m in baca(i)['L'] if m['lap']==l]
HL=[h for h in HZ if h not in('kirasir','teutonik')]+['kirasir','kirasir:tutup','kirasir:lobster','teutonik']+['teutonik:'+x for x in 'emas lengkung bola sirip kipas ular'.split()]
def badan(k,kepala=False):
    L=[]
    for m in baca(k)['L']:
        if not m['vis'] and not(kepala and m['lap'] in KPL[k]): continue
        if m['lap']=='helm' or m['lap']=='topi_besi' or m['lap'] in PGG[k] or (m['lap'] in KPL[k])!=kepala: continue
        L.append((m['lap'],m['nama'],m['W'],m['I']))
    return L
def nv(v,t):
    _,i=np.unique(np.round(v*2e4).astype(np.int64),axis=0,return_inverse=True); i=i.ravel(); n=np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]]); N=np.zeros((i.max()+1,3)); [np.add.at(N,i[t[:,k]],n) for k in range(3)]; return u_(N)[i]
def sampel(v,t,jrk=.004,seed=1):
    n=np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]]); a=np.linalg.norm(n,axis=1)/2; n=n/(a[:,None]*2+1e-12); j=np.maximum(1,np.ceil(a/jrk**2).astype(int)); i=np.repeat(np.arange(len(j)),j); r=np.random.default_rng(seed).random((len(i),2)); q=r.sum(1)>1; r[q]=1-r[q]; c=v[t]; return c[i,0]+r[:,:1]*(c[i,1]-c[i,0])+r[:,1:]*(c[i,2]-c[i,0]),n[i],i
