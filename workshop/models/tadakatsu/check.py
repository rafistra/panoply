"""Pemeriksaan helm Tadakatsu: ukuran terhadap catatan resmi, ruang kepala, dan bagian yang melayang. py tadakatsu/check.py"""
import base64,io,json,sys
from pathlib import Path
import numpy as np, trimesh
from scipy.spatial import cKDTree
import head as h
buruk=0
def cek(apa,ok,rinci=''):
    global buruk; print('baik ' if ok else 'SALAH',apa,rinci); buruk+=not ok
Z=h.K.Z; semua=[(n,m) for n,L in Z.items() for m in L]; cek('tidak ada angka rusak',all(np.isfinite(m[0]).all() and np.isfinite(m[1]).all() for _,m in semua))
b=np.concatenate([m[0] for n,m in semua if n.startswith('kabuto_batok')]); u=(b.max(0)-b.min(0))*100
for apa,x,mau in(('lebar mangkuk',u[0],22.0),('tinggi mangkuk',u[1],17.8),('panjang mangkuk',u[2],24.5)): cek(apa,abs(x-mau)<=.8,f'{x:.1f} cm, catatan {mau}')
g=trimesh.load(io.BytesIO(base64.b64decode(json.loads((Path(__file__).resolve().parents[3]/'assets/site/armours/kirasir/model.json').read_text(encoding='utf-8'))['glb'])),file_type='glb')
v=np.concatenate([trimesh.transform_points(g.geometry[g.graph[n][1]].vertices,g.graph[n][0]) for n in g.graph.nodes_geometry if n.startswith('manekin')])
r=-(h.luar(v[v[:,1]>.046]).max()+.0068)*1000; cek('kepala tidak menembus lapisan dalam',r>3,f'jarak terkecil {r:.1f} mm')
# potongan jala yang berjarak lebih dari 2 mm dari potongan lain dianggap melayang
S=[]
for _,m in semua: t=trimesh.Trimesh(m[0],m[2],process=False); S.append(np.vstack([t.vertices,trimesh.sample.sample_surface(t,max(60,min(150000,int(t.area*1e6))),seed=1)[0]]))
par=list(range(len(S)))
def akar(i):
    while par[i]!=i: par[i]=par[par[i]]; i=par[i]
    return i
I=np.concatenate([np.full(len(s),i) for i,s in enumerate(S)])
for a,b in np.unique(np.sort(I[cKDTree(np.concatenate(S)).query_pairs(.002,output_type='ndarray')],1),axis=0): par[akar(a)]=akar(b)
G={}
for i in range(len(S)): G.setdefault(akar(i),[]).append(i)
cek('tidak ada bagian melayang',len(G)==1,[(semua[q[0]][0],np.round(S[q[0]].mean(0),3).tolist()) for q in sorted(G.values(),key=len)[:-1]] or f'{len(S)} potongan menyatu')
sys.exit(buruk>0)
