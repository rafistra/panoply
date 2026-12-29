"""rakit 19 slot (halaman uji): hasil19/layers_<z>.json. kepala, lengan, kaki, dan sabuk dipecah menjadi bagian sendiri"""
import pack_body as K; from pack_body import *; import shutil,glob
from scipy.spatial.transform import Rotation as Ro
H19=D+'hasil19/'; shutil.rmtree(H19,ignore_errors=True); os.makedirs(H19,exist_ok=True)
# ---- bidang tiap kaki: 48 sudut x 146 baris 8 mm, mulai y -0.50. kiri dan kanan dicerminkan ----
KA,KB=48,146; TY=np.array([-1.573,-1.139,-.725]); TX=np.array([.198,.151,.108]); TZ=np.array([-.035,-.024,-.058])
def kk(p,s):
    x=p[:,0]*s; y=p[:,1]; dx=x-np.interp(y,TY,TX); dz=p[:,2]-np.interp(y,TY,TZ); return (np.arctan2(dx,dz)/(2*np.pi)*KA)%KA,(-.50-y)/.008,np.hypot(dx,dz)
def bidangK(Ms):
    F=[(np.full((KA,KB),9.,np.float32),np.zeros((KA,KB),np.float32)) for _ in(0,1)]
    for m in Ms:
        p=np.asarray(m['W'] if not m['kulit'] else m['A']['position'],float); I=np.ascontiguousarray(m['I'],np.int32); lg=sum(bobot(m))      # lengan dan tangan bukan kaki
        for q,s in enumerate((1,-1)):
            ok=((p[:,0]*s>0)&(p[:,1]<-.52)&(lg<.3)).astype(np.uint8); a,b,r=[np.ascontiguousarray(x,np.float32) for x in kk(p,s)]; C.raster(len(I),P_(I,ctypes.c_int),P_(a,ctypes.c_float),P_(b,ctypes.c_float),P_(r,ctypes.c_float),P_(ok,ctypes.c_ubyte),KA,KB,P_(F[q][0],ctypes.c_float),P_(F[q][1],ctypes.c_float))
    return F
I9={}
def b(k,L,kaki=0,alas=None): I9[k]=dict(L=[tuple(l.split('.')) for l in L.split()],kaki=kaki,alas=alas and [tuple(l.split('.')) for l in alas.split()])
for k,v in I_.items():
    if v['lapis'] in(5,42,54,55): continue
    I9[k]=dict(L=[(z,l) for z,l,_ in v['L']],kaki=0,alas=None)
b('milan.lengan','milan.lengan milan.bahu'); b('kirasir.lengan','kirasir.lengan kirasir.bahu')
b('ksatria.tangan','ksatria.sarung_tangan ksatria.telapak'); b('milan.tangan','milan.gauntlet'); b('kirasir.tangan','kirasir.gauntlet')
b('norman.kaus','norman.hose norman.winingas',1); b('turkopol.kaus','turkopol.celana',1); b('panah.kaus','panah.hose panah.talihose',1); b('templar1283.kaus','templar1283.hose',1); b('milan.kaus','milan.hose',1); b('kirasir.kaus','kirasir.stoking kirasir.celana',1)
b('ksatria.rkaki','ksatria.celana_rantai ksatria.ikat_lutut',1)
b('norman.sepatu','norman.sepatu',1,'norman.hose'); b('templar1283.sepatu','templar1283.sepatu',1,'templar1283.hose'); b('panah.sepatu','panah.sepatu',1,'panah.hose'); b('turkopol.bot','turkopol.bot',1,'turkopol.celana'); b('milan.sepatu','milan.sepatu milan.sabaton',1,'milan.hose'); b('kirasir.bot','kirasir.bot',1,'kirasir.stoking kirasir.celana')
b('ksatria.lutut','templar1300.lutut',1,'ksatria.celana_rantai'); b('hospitaller.lutut','hospitaller.lutut',1,'ksatria.celana_rantai'); b('templar1300.pkaki','templar1300.lutut templar1300.kering',1,'ksatria.celana_rantai'); b('milan.pkaki','milan.greave milan.cuisse milan.poleyn',1,'milan.hose'); b('kirasir.pkaki','kirasir.paha',1,'kirasir.stoking kirasir.celana kirasir.bot')
b('ksatria.taji','ksatria.taji_emas ksatria.taji_kulit',1,'ksatria.celana_rantai'); b('kirasir.taji','kirasir.taji',1,'kirasir.bot kirasir.stoking')
b('ksatria.tudung','ksatria.tudung_rantai'); b('norman.tudung','norman.tudung norman.ventail'); b('panah.tudung','panah.tudung')
b('ksatria.topi','ksatria.topi_kain'); b('ksatria.topibaja','ksatria.topi_kain ksatria.topi_baja'); b('norman.topi','norman.coif'); b('panah.topi','panah.coif'); b('templar1283.topi','templar1283.topi')
# sabuk: lunak mengikuti permukaan, kaku digeser utuh. pedang diletakkan di sarungnya
SB={'norman':('sabuk',['sarung','pedang']),'ksatria':('sabuk_pedang',['sarung','pedang']),'richard':('sabuk',['sarung','pedang']),'turkopol':('sabuk lidah_wadah lidah_tabung',['wadah','tabung']),'panah':('sabuk',['tabung','sarung','pedang','buckler']),'templar1283':('sabuk pisau',[]),'kirasir':('gantungan',['sarung','pedang'])}
GR={'norman':[[0,1]],'ksatria':[[0,1]],'richard':[[0,1]],'turkopol':[[0],[1]],'panah':[[0],[1,2],[3]],'templar1283':[],'kirasir':[[0,1]]}
SENJ={'norman':'norman.pedang','ksatria':'ksatria.pedang','richard':'richard.pedang','panah':'panah.pedang','kirasir':'kirasir.pedang'}
def amb(z,l):
    q=[m for m in baca(z)['L'] if m['lap']==l]; assert q,(z,l); return q
def dunia(m,q=None,p=None):       # jala kaku di letak dunianya
    if m['kulit']: return m
    M=np.array(m['mw']).reshape(4,4).T; R,t=M[:3,:3],M[:3,3]
    if q is not None: R,t=Ro.from_quat(q).as_matrix(),np.array(p)
    A=dict(m['A']); A['position']=(m['A']['position']@R.T+t).astype(np.float32); A['normal']=(m['A']['normal']@np.linalg.inv(R)).astype(np.float32); return {**m,'A':A,'W':A['position']}
if __name__=='__main__':
    B={}; ALAS=json.load(open(D+'base_js.json'))
    def isi(L,k):
        J={}
        for z,m in L:
            n=m['nama']
            while n in J: n+='~'
            J[n]={**kemasM(m),**({'z':z} if z!=k.split('.')[0] else {})}
        return J
    kf=lambda F:kemasF(F)
    def masuk(k,L,kaki,alas=None):
        ms=[m for _,m in L]; f=kemasF(bidang(ms))
        if kaki: f+=kemasF(bidangK(ms))
        x=dict(j=isi(L,k),f=f)
        if alas is not None:
            kul=[dunia(m) for m in amb('milan','manekin')]; U=bidangK(kul+[dunia(m) for z,l in alas for m in amb(z,l)]); x['u']=kemasF(U)
        B.setdefault(k.split('.')[0],{})[k.split('.')[1]]=x
    for k,v in I9.items(): masuk(k,[(z,dunia(m)) for z,l in v['L'] for m in amb(z,l)],v['kaki'],v['alas'])
    masuk('dasar.kulit',[('milan',dunia(m)) for m in amb('milan','manekin')],1); br=[dict(m) for m in amb('ksatria','braies')]; masuk('dasar.braies',[('ksatria',m) for m in br],1)
    for z,(s,g) in SB.items():
        G=[]
        for gr in GR[z]:
            t=[]
            for i in gr:
                l=g[i]; e=(ALAS['S'].get(z) or [None,None])[1] if l=='pedang' else None
                t.append(dict(n=l,s=SENJ[z] if l=='pedang' else None,j=isi([(z,dunia(m,*((e['q'],e['p']) if e else ()))) for m in amb(z,l)],z+'.x')))
            G.append(t)
        # alas asli: permukaan di bawah sabuk saat dibuat
        P=np.frombuffer(base64.b64decode(ALAS['P'][{'ksatria':'templar'}.get(z,z)]['57']),np.float32).reshape(120,196)
        B.setdefault(z,{})['sabuk']=dict(j=isi([(z,dunia(m)) for l in s.split() for m in amb(z,l)],z+'.x'),g=G,f=kemasF([(np.where(P>0,P,9),P)]+[(np.full((36,72),9.),np.zeros((36,72)))]*2))
    KEP={}
    for z,l,q in(('ksatria','tudung_rantai','45'),('norman','tudung ventail','45'),('panah','tudung','52')):
        P=np.frombuffer(base64.b64decode(ALAS['P'][{'ksatria':'templar'}.get(z,z)][q]),np.float32).reshape(120,196).copy(); P[:,75:]=0
        KEP[z]=dict(f=kemasF(bidang([dunia(m) for x in l.split() for m in amb(z,x)])),u=kemasF([(np.where(P>0,P,9),P)])[0])
    json.dump(KEP,open(H19+'layers_head.json','w'),separators=(',',':'))
    for z,x in B.items(): json.dump(x,open(H19+f"layers_{dict(dasar='base').get(z,z)}.json",'w'),separators=(',',':')); print(z,os.path.getsize(H19+f"layers_{dict(dasar='base').get(z,z)}.json")//1000,'KB',list(x))
    for f in glob.glob(D+'results/*.json'):
        n=os.path.basename(f)
        if not n.startswith('layers_'): shutil.copy(f,H19+n)
    for f in glob.glob(D+'result19_*.webp'): shutil.copy(f,H19+os.path.basename(f)[9:])
    print(os.path.getsize(H19+'layers_head.json')//1000,sum(os.path.getsize(f) for f in glob.glob(H19+'layers_*'))//1000,'dulu',sum(os.path.getsize(f) for f in glob.glob(D+'results/layers_*'))//1000)
