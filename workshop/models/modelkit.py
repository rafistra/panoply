"""modelkit.py: alat bersama untuk membuat paket zirah baru. Pakai:  import sys; sys.path.insert(0,'/home/claude/zirah/bengkel'); from modelkit import *
Koordinat meter. Y ke atas, titik nol di antara mata, +Z depan, +X kiri pemakai. Badan: v (titik), Fb (segitiga), J (sendi kiri), P (sendi jari kiri).
Lihat GUIDE.md untuk kontrak lengkap."""
import os,sys,io,json,struct,base64,contextlib,fcntl,time
AKAR='/home/claude/zirah'; _cwd=os.getcwd(); os.chdir(AKAR); sys.path.insert(0,AKAR); _argv=sys.argv
_R=open('skeleton.py').read(); _MH=os.path.exists('mh/makehuman/data/3dobjs/base.obj')   # tanpa data MakeHuman, badan dibaca dari model yang sudah jadi
with contextlib.redirect_stdout(io.StringIO()): exec(_R[:_R.index("# ---- sarung tangan rantai")] if _MH else open('stored_body.py').read())
sys.argv=_argv
from scipy.spatial.transform import Rotation as Ro
from scipy.interpolate import CubicSpline as Cs
import trimesh, cv2
import weapons as Sj
from weapons import kisi,nor,gab,pita,luarkan
_i=_R.index("tg=MW[:"); _j=_R.index("# ---- bobot pakaian")
if _MH: exec(_R[_i:_j])
_i=_j; _j=_R.index("for n in('gambeson','baju_rantai')"); exec(_R[_i:_j]); exec(_R[_R.index("# ---- pose ----"):])
MANEKIN={n:lapis_[n] for n in('manekin','tangan','braies')}; BOBOT_M={n:bobot[n] for n in('manekin','tangan')}
lapis={}                       # hasil jala(): nama -> (titik, normal, segitiga)
body=trimesh.Trimesh(v,Fb,process=False); aw=wa[Fb].mean(1)>.5
@contextlib.contextmanager
def antre(nama='berat',slot=2):   # batasi pekerjaan berat serentak di mesin 2 inti ini
    fs_=[open(f'/tmp/antre_{nama}_{i}','w') for i in range(slot)]
    while True:
        for f in fs_:
            try: fcntl.flock(f,fcntl.LOCK_EX|fcntl.LOCK_NB); break
            except OSError: continue
        else: time.sleep(1); continue
        break
    try: yield
    finally: fcntl.flock(f,fcntl.LOCK_UN)
u_=lambda a:np.asarray(a,float)/np.maximum(np.linalg.norm(a,axis=-1,keepdims=True),1e-12)
W=np.radians
# ---------------- kain dan lapisan lunak: medan jarak di kisi ----------------
class Medan: pass
def medan_badan(h=.004,lo=(-.47,None,-.40),hi=(.47,.16,.40)):
    """kisi seluruh badan: .g (Grid) .X .Y .Z .d0 jarak bertanda ke badan, .dA hanya lengan, .dT hanya badan+kaki, .eA jarak tak bertanda ke lengan, .no derau halus, .ang sudut keliling"""
    m=Medan(); g=m.g=Grid([lo[0],yF-.04 if lo[1] is None else lo[1],lo[2]],hi,h); m.X,m.Y,m.Z=g.X,g.Y,g.Z
    m.d0=bertanda(g,body); eA=tapis(g,body,aw,m.d0); eT=tapis(g,body,~aw,m.d0); dl=m.d0<0; m.dA=np.where(dl&(eA<eT),m.d0,eA); m.dT=np.where(dl&(eT<=eA),m.d0,eT); m.eA=eA
    r=np.random.default_rng(8); no=N.zoom(r.standard_normal(tuple(a//6+2 for a in g.n)).astype(np.float32),6,order=1)[tuple(slice(0,a) for a in g.n)]; no=g.S(no,.025); m.no=no/no.std(); m.ang=np.arctan2(m.X,m.Z+.01); return m
def jatuh_kain(g,f,y0):        # di bawah y0 kain tidak pernah menekuk masuk lagi
    i=int((y0-g.lo[1])/g.h)+1; f[:,:i]=np.minimum.accumulate(f[:,:i][:,::-1],axis=1)[:,::-1]; return f
class Benda:                   # medan jarak luar dari kumpulan jala, untuk menempelkan benda kaku di atasnya
    def __init__(s,jala_,h=.004,lo=(-.45,-1.70,-.40),hi=(.45,.40,.45)):
        A=np.concatenate([np.asarray(m[0])[np.asarray(m[2])] for m in jala_]); s.g=Grid(lo,hi,h); t=trimesh.Trimesh(A.reshape(-1,3),np.arange(len(A)*3).reshape(-1,3),process=False); s.d=bertanda(s.g,t)
    def at(s,p): return N.map_coordinates(s.d,((np.asarray(p,float)-s.g.lo)/s.g.h).reshape(-1,3).T,order=1,mode='constant',cval=.2).reshape(np.asarray(p).shape[:-1])
    def grad(s,p): e=.004; p=np.asarray(p,float); return u_(np.stack([s.at(p+np.eye(3)[i]*e)-s.at(p-np.eye(3)[i]*e) for i in range(3)],-1)+1e-9)
    def rebah(s,Pt,jarak=.003,n=60,ujung=True):   # kurva yang berbaring di permukaan
        p=Cs(np.arange(len(Pt)),np.array(Pt,float))(np.linspace(0,len(Pt)-1,n)); w=np.ones((n,1)) if not ujung else np.clip(np.minimum(np.arange(n),np.arange(n)[::-1])/6,0,1)[:,None]
        for _ in range(14): p=p+s.grad(p)*(jarak-s.at(p))[:,None]*w*.8; p[1:-1]=(p[1:-1]*2+p[:-2]+p[2:])/4
        return p
# ---------------- bagian kaku ----------------
class Kaku:
    """penampung jala kaku. k=Kaku(); k.isi('pedang__baja',...); k.hasil() -> {nama:(v,n,f,uv,warna)}"""
    def __init__(s): s.Z={}
    def tambah(s,nm,m): v_,n,f=m[:3]; uv=m[3] if len(m)>3 and m[3] is not None else np.zeros((len(v_),2)); c=m[4] if len(m)>4 and m[4] is not None else np.ones((len(v_),3)); s.Z.setdefault(nm,[]).append((np.asarray(v_,float),np.asarray(n,float),np.asarray(f),uv,c))
    def isi(s,nm,L):
        for m in L: s.tambah(nm,m)
    def hasil(s):
        o={}
        for n,L in s.Z.items():
            k=0;F=[]
            for m in L: F.append(m[2]+k); k+=len(m[0])
            o[n]=tuple(np.concatenate([m[i] for m in L]) for i in(0,1))+(np.concatenate(F),)+tuple(np.concatenate([m[i] for m in L]) for i in(3,4))
        return o
    def pipa(s,nm,p,r,tutup=False,ns=8): s.isi(nm,pipa(p,r,tutup,ns))
    def bola(s,nm,c,r,sk=(1,1,1),sub=1): t=trimesh.creation.icosphere(subdivisions=sub); a=np.array(t.vertices); s.tambah(nm,(a*np.array(sk)*r+c,u_(a/np.array(sk)),np.array(t.faces)))
    def loft(s,nm,*a,**k): s.isi(nm,loft(*a,**k))
    def lembar(s,nm,*a,**k): s.isi(nm,lembar(*a,**k))
def normal(S,U,V): e=1e-3; return u_(np.cross(S(U+e,V)-S(U-e,V),S(U,V+e)-S(U,V-e)))
def lembar(S,us,vs,off=0.,teb=.002,rujuk=None,uv=None,tepi=True):
    """lembar tebal mengikuti permukaan S(U,V)->[...,3]; off jarak dari S (angka atau fungsi V); rujuk(Q): arah luar; uv(U,V)->[...,2] opsional"""
    U,V=np.meshgrid(us,vs,indexing='ij'); Q=S(U,V); n=normal(S,U,V); ruj=rujuk or (lambda q:q*[1,0,1])
    if (n*ruj(Q)).sum()<0: n=-n
    o=np.asarray(off(V) if callable(off) else off,float); o=o[...,None] if o.ndim else o; A=Q+n*(o+teb); B=Q+n*o; q=uv(U,V).reshape(-1,2) if uv else np.stack([(U-us[0])/(us[-1]-us[0]),(V-vs[0])/(vs[-1]-vs[0])],-1).reshape(-1,2)
    def pas(G,nr): m=kisi(G); return m if (m[1].reshape(G.shape)*nr).sum()>0 else (m[0],-m[1],m[2][:,::-1])
    yield (*pas(A,n),q); yield (*pas(B,-n),q)
    if tepi:
        dv=u_(S(U,V+1e-3)-S(U,V-1e-3)); du=u_(S(U+1e-3,V)-S(U-1e-3,V))
        for G,nr in((np.stack([A[:,0],B[:,0]],1),-np.stack([dv[:,0]]*2,1)),(np.stack([A[:,-1],B[:,-1]],1),np.stack([dv[:,-1]]*2,1)),(np.stack([A[0],B[0]],1),-np.stack([du[0]]*2,1)),(np.stack([A[-1],B[-1]],1),np.stack([du[-1]]*2,1))): yield pas(G,nr)
def pipa(p,r,tutup=False,ns=8):
    p=np.asarray(p,float); t=u_(np.roll(p,-1,0)-np.roll(p,1,0) if tutup else np.gradient(p,axis=0)); a=np.cross(t[0],[.31,.87,.38]); a/=np.linalg.norm(a); fr=[]
    for i in range(len(p)): a=a-t[i]*(a@t[i]); a/=np.linalg.norm(a); fr.append((a,np.cross(t[i],a)))
    ph=np.arange(ns)*2*np.pi/ns; R=np.broadcast_to(np.asarray(r,float),(len(p),)); S=np.stack([p[i]+R[i]*(np.cos(ph)[:,None]*fr[i][0]+np.sin(ph)[:,None]*fr[i][1]) for i in range(len(p))])
    if tutup: S=np.concatenate([S,S[:1]])
    a_,n,f=kisi(S,True); c=np.repeat(np.concatenate([p,p[:1]]) if tutup else p,ns,0)
    return [(a_,n,f) if ((a_-c)*n).sum()>0 else (a_,-n,f[:,::-1])]
def loft(y,x,w,t,nj=18,pang=2.,z=0.):
    """badan berpenampang superelips menyusuri y: pusat x(y), setengah lebar w, setengah tebal t (arah z); ujung ditutup"""
    y=np.asarray(y,float); x,w,t=[np.broadcast_to(np.asarray(q,float),y.shape) for q in(x,w,t)]; T=u_(np.stack([np.gradient(x,y),np.ones_like(y),0*y],1)); Nn=np.stack([T[:,1],-T[:,0],0*y],1); a=np.arange(nj)*2*np.pi/nj; c,s=np.cos(a),np.sin(a); c=np.sign(c)*abs(c)**(2/pang); s=np.sign(s)*abs(s)**(2/pang); Pp=np.stack([x,y,0*y+z],1); S=Pp[:,None]+Nn[:,None]*(w[:,None]*c)[...,None]+np.array([0,0,1.])*(t[:,None]*s)[...,None]; a_,n,f=kisi(S,True); cc=np.repeat(Pp,nj,0)
    if ((a_-cc)*n).sum()<0: n,f=-n,f[:,::-1]
    out=[(a_,n,f)]
    for e,sg in((0,-1),(-1,1)):
        q=np.vstack([S[e],S[e].mean(0)]); k=np.arange(nj); f=np.stack([k,(k+1)%nj,np.full(nj,nj)],1); fn=np.cross(q[f[0,1]]-q[f[0,0]],q[f[0,2]]-q[f[0,0]]); d=T[e]*sg; out.append((q,np.tile(d,(nj+1,1)),f if fn@d>0 else f[:,::-1]))
    return out
def putar_bubut(r,y,nj=72,sx=1.,sz=1.,pusat=(0,0,0),teb=None):
    """benda bubut dari profil r(y); sx, sz melonjongkan; teb: beri tebal ke dalam"""
    a=np.linspace(0,2*np.pi,nj,endpoint=False); f_=lambda r,y:np.stack([r[:,None]*np.sin(a)*sx,np.repeat(y[:,None],nj,1),r[:,None]*np.cos(a)*sz],-1)+np.array(pusat); r,y=np.asarray(r,float),np.asarray(y,float); m=kisi(f_(r,y),True); c=np.array(pusat)*[1,0,1]
    lu=lambda m,sg:m if (m[1]*((m[0]-c)*[1,0,1])).sum()*sg>0 else (m[0],-m[1],m[2][:,::-1]); o=[lu(m,1)]
    if teb: t=np.stack([np.gradient(r),np.gradient(y)],1); t/=np.linalg.norm(t,axis=1)[:,None]+1e-9; nn=np.stack([t[:,1],-t[:,0]],1); nn=nn*(1 if nn[:,0].sum()>0 else -1); o.append(lu(kisi(f_(np.maximum(r-nn[:,0]*teb,0),y-nn[:,1]*teb),True),-1))
    return o
def pindah(L,R=np.eye(3),T=(0,0,0),s=1.): return [((np.asarray(m[0])*s)@np.asarray(R).T+T,np.asarray(m[1])@np.asarray(R).T)+tuple(m[2:]) for m in L]
def cermin(L): return [(np.asarray(m[0])*[-1,1,1],np.asarray(m[1])*[-1,1,1],np.asarray(m[2])[:,::-1])+tuple(m[3:]) for m in L]
# ---------------- genggaman dan pose ----------------
_p=open('pose.py').read(); at=lambda p:np.full(np.asarray(p).reshape(-1,3).shape[0],.2)   # ganti `at` dengan Benda(...).at supaya siku menghindari badan
CG=PX=PM=None; exec(_p[_p.index('def setg('):_p.index("# ---- pedang di sarungnya")]); _g=open('grip.py').read(); exec(_g)
# rancang(r) -> genggaman untuk gagang berjari-jari r; setg(G); ik('ka'|'ki',titik,poros,kutub_siku) -> (pose,siku,pergelangan)
def pegang(sd,G):              # letak benda di tulang tangan: sumbu Y benda = kelingking->telunjuk, Z = arah maju tangan
    setg(G); m=np.diag([1. if sd=='ki' else -1.,1,1]); lb,mj=m@PX,m@PM; return np.stack([np.cross(lb,mj),lb,mj],1),(CG@m)-pos[ix['tangan_'+sd]]
quat=lambda R:[round(float(x),5) for x in Ro.from_matrix(R).as_quat()]
qpose=lambda p:{n:(quat(R) if np.asarray(R).shape==(3,3) else list(R)) for n,R in p.items()}
def posekan(nm,m,pose,B):      # hasil kulit pada pose (matriks), untuk memeriksa tembus dan jarak
    lapis_[nm]=m[:3]; bobot[nm]=B; return kulitkan(nm,pose)
# ---------------- bobot tulang ----------------
def bobot_untuk(nm,m,cara):
    """cara: 'lengan' (baju berlengan), 'tangan' (sarung tangan/pelindung lengan), 'badan', nama tulang ('lengan_ki' dst.) untuk benda kaku, atau matriks sendiri"""
    if cara is None: return None
    if isinstance(cara,str) and cara in ix: B=np.zeros((len(m[0]),nb)); B[:,ix[cara]]=1; return B
    if isinstance(cara,str): lapis_[nm]=(np.asarray(m[0]),np.asarray(m[1]),np.asarray(m[2])); return bobotkan(nm,cara)
    return np.asarray(cara)
# ---------------- membaca model yang sudah ada ----------------
_CT={5120:'i1',5121:'u1',5123:'<u2',5125:'<u4',5126:'<f4'}; _NC={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}
def buka_glb(f):
    """f: berkas JSON ber-glb di page/data (mis. 'mannequin_male') atau jalur berkas. Hasil: (jala{nama:(v,n,f,uv,warna)}, bobot{nama:matriks}, extras{nama:..}, json)"""
    p=f if os.path.exists(str(f)) else f'{AKAR}/page/data/{f}.json'; j=json.load(open(p)); b=base64.b64decode(j['glb']) if 'glb' in j else __import__('parts_library').rakit(j); n=struct.unpack('<I',b[12:16])[0]; g=json.loads(b[20:20+n]); D=b[28+n:]; M={};Bb={};E={}
    def ac(i):
        a=g['accessors'][i]; w=g['bufferViews'][a['bufferView']]; t=np.dtype(_CT[a['componentType']]); c=_NC[a['type']]; o=w.get('byteOffset',0)+a.get('byteOffset',0); st=w.get('byteStride') or t.itemsize*c; x=np.stack([np.frombuffer(D,t,a['count'],o+0) if False else np.ndarray((a['count'],),t,D,o+k*t.itemsize,(st,)) for k in range(c)],1); return x.astype(float)/({5120:127,5121:255,5123:65535}.get(a['componentType'],1) if a.get('normalized') else 1)
    for nd in g['nodes']:
        if 'mesh' not in nd: continue
        q=g['meshes'][nd['mesh']]['primitives'][0]; A=q['attributes']; a_=ac(A['POSITION'])*np.array(nd.get('scale',[1,1,1]))+np.array(nd.get('translation',[0,0,0])); nm=nd['name']; M[nm]=(a_,ac(A['NORMAL'])[:,:3],ac(q['indices'])[:,0].astype(int).reshape(-1,3),ac(A['TEXCOORD_0']) if 'TEXCOORD_0' in A else None,ac(A['COLOR_0'])[:,:3] if 'COLOR_0' in A else None); E[nm]=nd.get('extras')
        if 'JOINTS_0' in A:
            jo,we=ac(A['JOINTS_0']).astype(int),ac(A['WEIGHTS_0']); B=np.zeros((len(a_),nb)); np.add.at(B,(np.arange(len(a_))[:,None],jo),we); Bb[nm]=B/B.sum(1,keepdims=True)
    return M,Bb,E,j
def helm_lama(f='/home/claude/zirah/page/data/helmet_brass_cross.json',geser=(0,-.1703,-.004)): M,_,E,_=buka_glb(f); return {n:(m[0]+np.array(geser),)+m[1:] for n,m in M.items()},E
SAAT=[0,.28,.4,.52,.76,1]
def gerak_ksatria(t_samping,t_cabut,t_perisai=None,asal='mannequin_male'):
    """gerak pedang+perisai pinjaman dari ksatria (asal 'mannequin_male') atau Mamluk ('mannequin_mamluk'). t_*: nomor langkah (mulai 1). Hasil (jalur gerak, benda{pedang,sarung,perisai}) untuk ekspor()"""
    j=json.load(open(f'{AKAR}/page/data/{asal}.json')); K=j['pose']; a=t_cabut-1; R=[{'t':a,'pose':{n:[0,0,0,1] for n in K['kanan'][0]}}]+[{'t':a+SAAT[i+1],'pose':K['kanan'][i]}|({'lin':1} if i<3 else {}) for i in range(5)]
    L=[{'t':t_samping-1,'pose':{n:[0,0,0,1] for n in K['samping']}},{'t':t_samping-.38,'pose':K['samping']}]
    if t_perisai: L+=[{'t':t_perisai-1,'pose':K['samping']},{'t':t_perisai-.38,'pose':K['perisai']}]
    s=j['sarung']; Rs=Ro.from_quat(s['q']); g=j['genggam']; pg=lambda i:(Ro.from_quat(g['q'])*Ro.from_euler('y',K['putar'][i],degrees=True)).as_quat().round(5).tolist(); st=lambda d:(np.array(s['p'])+Rs.apply([0,-d,0])).round(5).tolist()
    B={'pedang':[{'t':0,'q':s['q'],'p':s['p']},{'t':a+.28,'q':s['q'],'p':s['p'],'lin':1},{'t':a+.4,'q':s['q'],'p':st(.11),'lin':1},{'t':a+.52,'q':s['q'],'p':st(.22)}]+[{'t':a+x,'tulang':'tangan_ka','q':pg(i),'p':g['p']}|({'lin':1} if x<.6 else {}) for x,i in((.5201,2),(.76,3),(1,4))],'sarung':[{'t':0,'q':s['q'],'p':s['p']}]}
    if t_perisai: B['perisai']=[{'t':0,'q':j['perisai']['q'],'p':j['perisai']['p']}]
    return [R,L],B
# ---------------- ekspor ----------------
def ekspor(id_,jala_,bobot_={},helm_tahap={},gerak=[],benda={},manekin=True,batas=260000,tambahan={}):
    """tulis page/armours/<id>/model.json.  jala_: nama 'bagian__bahan' -> (v,n,f[,uv[,warna]]). Bagian helm: 'kabuto_<x>__<bahan>'.
    bobot_: nama jala -> cara (lihat bobot_untuk). helm_tahap: 'kabuto_<x>' -> (tahap,[gx,gy,gz],mulai,selesai) untuk Bongkar helm. gerak: daftar jalur [[{'t','pose'}...],...]. benda: bagian -> [{'t','tulang'?,'q','p'}...]"""
    M=dict(MANEKIN) if manekin else {}; Bb=dict(BOBOT_M) if manekin else {}; M.update(jala_)
    for n in jala_:
        assert '__' in n or n in('manekin','tangan','braies','tubuh','telapak_kaki'),f'nama jala harus bagian__bahan: {n}'; c=bobot_.get(n,bobot_.get(n.split('__')[0])); B=bobot_untuk(n,jala_[n],c)
        if B is not None: Bb[n]=B
    acc=[];bv=[];mesh=[];nodes=[];bb=bytearray()
    def tb(x,tg=None,st=None): bv.append({'buffer':0,'byteOffset':len(bb),'byteLength':len(x)}|({'target':tg} if tg else {})|({'byteStride':st} if st else {})); bb.extend(x+b'\0'*(-len(x)%4)); return len(bv)-1
    def ac(i,ct,n,t,**k): acc.append({'bufferView':i,'componentType':ct,'count':n,'type':t}|k); return len(acc)-1
    nt=0
    for nm,m in M.items():
        a_,nr,fa=m[:3]; fa=np.asarray(fa); a_=np.asarray(a_,'<f4'); assert len(a_)<65536,(nm,'terlalu banyak titik'); assert np.isfinite(a_).all(),(nm,'ada NaN'); nr=np.nan_to_num(np.asarray(nr,float)); L=np.linalg.norm(nr,axis=1,keepdims=True); nr=np.where(L>1e-9,nr/np.maximum(L,1e-9),[0,1,0]); nr=np.pad(np.round(nr*127).astype('i1'),((0,0),(0,1))); nt+=len(fa)
        at_={'POSITION':ac(tb(a_.tobytes(),34962),5126,len(a_),'VEC3',min=a_.min(0).tolist(),max=a_.max(0).tolist()),'NORMAL':ac(tb(nr.tobytes(),34962,4),5120,len(a_),'VEC3',normalized=True)}
        if len(m)>3 and m[3] is not None and np.ptp(m[3])>1e-6: at_['TEXCOORD_0']=ac(tb(np.asarray(m[3],'<f4').tobytes(),34962),5126,len(a_),'VEC2')
        if len(m)>4 and m[4] is not None and np.asarray(m[4]).min()<.999: c=np.concatenate([np.round(np.clip(m[4],0,1)*255),np.full((len(a_),1),255)],1).astype('u1'); at_['COLOR_0']=ac(tb(c.tobytes(),34962),5121,len(a_),'VEC4',normalized=True)
        if nm in Bb:
            B=Bb[nm]; o=np.argsort(-B,axis=1)[:,:4]; w=np.take_along_axis(B,o,1); w/=w.sum(1,keepdims=True); q=np.floor(w*255).astype(int); q[:,0]+=255-q.sum(1); o=np.where(q>0,o,0); at_['JOINTS_0']=ac(tb(o.astype('u1').tobytes(),34962),5121,len(a_),'VEC4'); at_['WEIGHTS_0']=ac(tb(q.astype('u1').tobytes(),34962),5121,len(a_),'VEC4',normalized=True)
        i_=ac(tb(fa.astype('<u2').tobytes(),34963),5123,fa.size,'SCALAR'); mesh.append({'name':nm,'primitives':[{'attributes':at_,'indices':i_}]}); e=helm_tahap.get(nm) or helm_tahap.get(nm.split('__')[0]); nodes.append({'mesh':len(mesh)-1,'name':nm}|({'skin':0} if nm in Bb else {})|({'extras':{'tahap':e[0],'geser':list(e[1]),'mulai':e[2],'selesai':e[3]}} if e else {}))
        assert not nm.startswith('kabuto') or e,(nm,'belum ada di helm_tahap')
    b0=len(nodes)
    for i in range(nb): c=[b0+j for j in range(nb) if induk[j]==i]; nodes.append({'name':nama[i],'translation':[round(float(x),6) for x in(pos[i]-(pos[induk[i]] if induk[i]>=0 else 0))]}|({'children':c} if c else {}))
    im=np.tile(np.eye(4),(nb,1,1)); im[:,3,:3]=-pos; ib=ac(tb(im.astype('<f4').tobytes()),5126,nb,'MAT4')
    js=json.dumps({'asset':{'version':'2.0','generator':'modelkit.py'},'extensionsUsed':['KHR_mesh_quantization'],'extensionsRequired':['KHR_mesh_quantization'],'scene':0,'scenes':[{'nodes':list(range(b0+1))}],'nodes':nodes,'skins':[{'joints':list(range(b0,b0+nb)),'inverseBindMatrices':ib,'skeleton':b0}],'meshes':mesh,'accessors':acc,'bufferViews':bv,'buffers':[{'byteLength':len(bb)}]},separators=(',',':')).encode(); js+=b' '*(-len(js)%4)
    glb=struct.pack('<III',0x46546C67,2,28+len(js)+len(bb))+struct.pack('<II',len(js),0x4E4F534A)+js+struct.pack('<II',len(bb),0x004E4942)+bytes(bb); d=f'{AKAR}/page/armours/{id_}'; os.makedirs(d,exist_ok=True)
    G=[[{**k,'pose':qpose(k['pose'])} for k in jl] for jl in gerak]
    json.dump({'glb':base64.b64encode(glb).decode(),'mata':[round(float(x),4) for x in info['mata']],'alas':round(float(info['lantai'])-.007,4),'helm':{'skala':1,'geser':[0,0,0]},'gerak':G,'benda':benda}|tambahan,open(d+'/model.json','w'))
    print('EKSPOR',id_,'segitiga',nt,'dari batas',batas,'| glb KB',len(glb)//1024); nt<=batas or print('terbesar',sorted([(len(m[2]),n) for n,m in M.items()],reverse=True)[:14]) if 'M' in dir() else 0; assert nt<=batas,'terlalu banyak segitiga'
# ---------------- pemeriksaan ----------------
def titik_permukaan(V,F,h=.004): Pq=np.asarray(V)[F]; A=np.linalg.norm(np.cross(Pq[:,1]-Pq[:,0],Pq[:,2]-Pq[:,0]),axis=1)/2; n=np.maximum(1,(A/h**2).astype(int)); i=np.repeat(np.arange(len(F)),n); r=np.random.default_rng(0).random((len(i),2)); k=r.sum(1)>1; r[k]=1-r[k]; return Pq[i,0]+r[:,:1]*(Pq[i,1]-Pq[i,0])+r[:,1:]*(Pq[i,2]-Pq[i,0])
def pose_pada(jalur,t):        # pose (matriks) pada langkah t, sama dengan yang dihitung situs
    o={}
    for jl in jalur:
        a=[k for k in jl if k['t']<=t]; b_=[k for k in jl if k['t']>t]; a=a[-1] if a else jl[0]; b_=b_[0] if b_ else a; w=0 if a is b_ or b_['t']==a['t'] else (t-a['t'])/(b_['t']-a['t']); w=w if a.get('lin') else w*w*(3-2*w)
        for n in set(a['pose'])|set(b_['pose']):
            f=lambda p:Ro.from_matrix(p[n]) if n in p and np.asarray(p[n]).shape==(3,3) else Ro.from_quat(p.get(n,[0,0,0,1])); qa,qb=f(a['pose']),f(b_['pose']); o[n]=(qa*Ro.from_rotvec((qa.inv()*qb).as_rotvec()*w)).as_matrix()
    return o
def cek_apung(id_,t,buang=(),batas_mm=4,berkas=None):
    """cari potongan yang mengambang: jarak tiap potongan terpisah ke potongan lain setelah pose langkah t"""
    import scipy.sparse as sp_; from scipy.sparse.csgraph import connected_components as cc
    M,Bb,E,j=buka_glb(berkas or f'{AKAR}/page/armours/{id_}/model.json'); ps=pose_pada(j['gerak'],t); R_,T_=dunia(ps); C=[]
    for n,m in M.items():
        if n.startswith(tuple(buang)): continue
        V=m[0]; b=n.split('__')[0]
        if n in Bb: V=posekan(n,m,ps,Bb[n])[0]
        elif b in j['benda']:
            K=[k for k in j['benda'][b] if k['t']<=t] or j['benda'][b][:1]; k=K[-1]; V=Ro.from_quat(k['q']).apply(V)+k['p']; V=V@R_[ix[k['tulang']]].T+T_[ix[k['tulang']]] if k.get('tulang') else V
        _,g_=np.unique(np.round(V,5),axis=0,return_inverse=True); g_=g_.ravel(); nn=g_.max()+1; f=g_[m[2]]; e=np.concatenate([f[:,[0,1]],f[:,[1,2]]]); _,l=cc(sp_.coo_matrix((np.ones(len(e)),e.T),(nn,nn)),False); l=l[f[:,0]]
        for c in np.unique(l): C.append((n,titik_permukaan(V,m[2][l==c])))
    idx=np.concatenate([np.full(len(p),i) for i,(_,p) in enumerate(C)]); Pp=np.concatenate([p for _,p in C]); K=cKDTree(Pp); H=[]
    for i,(n,p) in enumerate(C):
        q=p[::max(1,len(p)//300)]; d,jj=K.query(q,k=64); d=np.where(idx[jj]!=i,d,9).min(1).min(); H.append((d*1000,n,p.mean(0).round(3).tolist(),len(p)))
    H.sort(reverse=True); print(f'== {id_} langkah {t}: {len(C)} potongan, terjauh:'); [print('  %6.1f mm  %s %s'%(min(d,9000),n,c)) for d,n,c,_ in H[:12]]; return [h for h in H if h[0]>batas_mm]
os.chdir(_cwd)
