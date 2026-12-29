# pengganti bagian awal skeleton.py bila data MakeHuman tidak ada: badan, rangka, dan bobot dibaca lagi dari model yang sudah jadi.
# Dijalankan lewat exec() oleh modelkit.py, jadi nama-namanya sama dengan yang dihasilkan full.py dan skeleton.py.
# Bedanya dengan aslinya: pusat lutut dan mata kaki = titik berat penampang kaki; ujung jari = titik terjauh ruas ketiga dikurangi 4 mm.
import numpy as np, trimesh, json, sys, time, base64, struct
from scipy import ndimage as N
from scipy.spatial import cKDTree
from skimage.measure import marching_cubes
import fast_simplification as fs
s='male'; k=1.; ss=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
_F=open('full.py').read(); exec(_F[_F.index('# ---------- alat medan jarak'):_F.index('body=trimesh')])
_q=json.load(open('/home/claude/zirah/page/armours/masamune/model.json')); _b=base64.b64decode(_q['glb']); _n=struct.unpack('<I',_b[12:16])[0]; _g=json.loads(_b[20:20+_n]); _D=_b[28+_n:]
def _ac(i):
    a=_g['accessors'][i]; w=_g['bufferViews'][a['bufferView']]; t=np.dtype({5120:'i1',5121:'u1',5123:'<u2',5126:'<f4'}[a['componentType']]); c={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']]; st=w.get('byteStride') or t.itemsize*c; o=w.get('byteOffset',0)+a.get('byteOffset',0)
    x=np.stack([np.ndarray((a['count'],),t,_D,o+j*t.itemsize,(st,)) for j in range(c)],1).astype(float); return x/({5120:127,5121:255}.get(a['componentType'],1) if a.get('normalized') else 1)
_J=[i for i in _g['skins'][0]['joints']]; nb=len(_J); nama=[_g['nodes'][i]['name'] for i in _J]; ix={n:i for i,n in enumerate(nama)}; induk=[-1]*nb
for _i,_j in enumerate(_J):
    for _c in _g['nodes'][_j].get('children',[]): induk[_J.index(_c)]=_i
pos=np.zeros((nb,3))
for _i in range(nb): pos[_i]=np.array(_g['nodes'][_J[_i]].get('translation',[0,0,0]))+(pos[induk[_i]] if induk[_i]>=0 else 0)
assert all(induk[i]<i for i in range(nb))
lapis_={}; bobot={}
for _nd in _g['nodes']:
    if _nd.get('name') in('manekin','tangan','braies') and 'mesh' in _nd:
        _p=_g['meshes'][_nd['mesh']]['primitives'][0]; _A=_p['attributes']; _v=_ac(_A['POSITION']); lapis_[_nd['name']]=(_v,_ac(_A['NORMAL'])[:,:3],_ac(_p['indices'])[:,0].astype(int).reshape(-1,3))
        if 'JOINTS_0' in _A: _w=np.zeros((len(_v),nb)); np.add.at(_w,(np.arange(len(_v))[:,None],_ac(_A['JOINTS_0']).astype(int)),_ac(_A['WEIGHTS_0'])); bobot[_nd['name']]=_w/_w.sum(1,keepdims=True)
mv,mn_=[np.concatenate([lapis_[n][i] for n in('manekin','tangan')]) for i in(0,1)]; mf=np.concatenate([lapis_['manekin'][2],lapis_['tangan'][2]+len(lapis_['manekin'][0])]); MW=np.concatenate([bobot['manekin'],bobot['tangan']])
_,_i0,_iv=np.unique(np.round(mv,5),axis=0,return_index=True,return_inverse=True); _f=_iv.ravel()[mf]; _t=trimesh.Trimesh(mv[_i0],_f,process=False); _l=trimesh.graph.connected_component_labels(_t.face_adjacency,node_count=len(_f)); _kb=_f[_l==np.bincount(_l).argmax()]   # tanpa bola mata
_u,Fb=np.unique(_kb,return_inverse=True); Fb=Fb.reshape(-1,3); v=mv[_i0][_u]; BW=MW[_i0][_u]; v0=v; b=np.arange(len(v)); wa=1-BW[:,0]; wf=BW[:,[i for i,n in enumerate(nama) if i and not n.startswith('lengan')]].sum(1)
assert trimesh.Trimesh(v,Fb,process=False).is_watertight
mir=np.array([-1,1,1.]); u=lambda a:a/np.linalg.norm(a); P={'shoulder':pos[ix['lengan_ki']],'elbow':pos[ix['siku_ki']],'hand':pos[ix['tangan_ki']]}
for _i in range(1,6):
    for _j in range(1,4): P[f'finger-{_i}-{_j}']=pos[ix[f'jari{_i}{_j}_ki']]
    _d=u(P[f'finger-{_i}-3']-P[f'finger-{_i}-2']); _s=v[BW[:,ix[f'jari{_i}3_ki']]>.5]; P[f'finger-{_i}-4']=P[f'finger-{_i}-3']+_d*(((_s-P[f'finger-{_i}-3'])@_d).max()-.004)
def _pusat(y): _s=trimesh.Trimesh(v,Fb,process=False).section([0,1,0],[0,y,0]); _p=np.asarray(_s.vertices); _p=_p[_p[:,0]>0]; return np.array([(_p[:,0].min()+_p[:,0].max())/2,y,(_p[:,2].min()+_p[:,2].max())/2])
yH,yK,yA=-.725,-1.139,-1.573; J={'shoulder':P['shoulder'].copy(),'elbow':P['elbow'].copy(),'hand':P['hand'].copy(),'upper-leg':_pusat(yH),'knee':_pusat(yK),'ankle':_pusat(yA+.02)}; J['ankle'][1]=yA
yF=v[:,1].min(); yW=yH+(J['shoulder'][1]-yH)*.36; yC=yH-.075*k; fdir=u(J['hand']-J['elbow']); top=v[:,1].max(); info={'mata':_q['mata'],'lantai':_q['alas']+.007}
lebar=u(P['finger-2-1']-P['finger-5-1']); maju=P['finger-3-1']-P['hand']; maju=u(maju-lebar*(maju@lebar)); telap=np.cross(lebar,maju); telap*=np.sign((P['finger-3-4']-P['finger-3-1'])@telap)
_S=open('skeleton.py').read(); exec(_S[_S.index('def putarke('):_S.index('# ---- rapatkan jari')]); SG=1 if (np.cross(maju,lebar)@telap)>0 else -1
