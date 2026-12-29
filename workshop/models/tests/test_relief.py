"""Uji alat relief, penulis .glb, dan pemuat benda kaku. Jalankan: python3 workshop/models/tests/test_relief.py (Windows: py ...). Cukup numpy dan Pillow."""
import io,json,struct,sys,tempfile
from pathlib import Path
import numpy as np
from PIL import Image
sys.path[:0]=[str(Path(__file__).resolve().parent),str(Path(__file__).resolve().parents[1])]
import relief as R, rigid as K, relief_sample
from glb import tulis_glb
def baca(f):
    b=Path(f).read_bytes(); mg,v,n=struct.unpack('<4sII',b[:12]); assert mg==b'glTF' and v==2 and n==len(b); nj=struct.unpack('<I',b[12:16])[0]; return json.loads(b[20:20+nj]),b[28+nj:]
def larik(g,D,i): a=g['accessors'][i]; w=g['bufferViews'][a['bufferView']]; c={'SCALAR':1,'VEC2':2,'VEC3':3}[a['type']]; return np.frombuffer(D,{5123:'<u2',5125:'<u4',5126:'<f4'}[a['componentType']],a['count']*c,w['byteOffset']).reshape(-1,c)
LURUS,CABANG=[(2,10,1.5),(38,10,1.5)],[(20,10,1.5),(20,28,1.5)]
def uji_satu_kelompok_menyatu():
    P=R.Panel(40,30,10); P.kelompok([LURUS,CABANG]); assert P.h[100:250,200].min()>.95,'ada alur di sambungan'
def uji_kelompok_berikutnya_memotong():
    P=R.Panel(40,30,10); P.kelompok([CABANG]); P.kelompok([LURUS]); k=P.h[:,200]; assert k[100]>.95 and k[200]>.95 and k[110:130].min()<.05,'tidak ada celah di persilangan'
def uji_lebar_berubah():
    P=R.Panel(40,30,10); P.kelompok([[(5,15,3.),(35,15,1.)]]); assert (P.h[:,60]>0).sum()>2*(P.h[:,340]>0).sum()
def uji_goresan_di_luar_panel():
    P=R.Panel(10,10,10); P.kelompok([[(50,50,1.),(60,60,1.)]]); P.gores([(50,50),(60,60)],1.); assert P.h.max()==0
def uji_simpul_dalam_batas():
    p=np.concatenate([q for q,_ in R.anyaman(12,4,4.,4.,R.putusan(12,4,3,2))]); assert p.min()>=-1e-9 and p[:,0].max()<=48+1e-9 and p[:,1].max()<=16+1e-9
def uji_simpul_tanpa_ujung_buntu():
    e=np.round([q for p,_ in R.anyaman(12,4,4.,4.,R.putusan(12,4,3,2,1),geser=1) for q in(p[0],p[-1])],6); _,n=np.unique(e,axis=0,return_counts=True); assert (n==2).all(),'ada utas yang berhenti di tengah jalan'
def uji_peta():
    P=R.Panel(20,20,10); P.gores([(-2,10),(22,10)],3.,lunak=2.); P.lubang[:20,:20]=True
    with tempfile.TemporaryDirectory() as d:
        R.peta(P,Path(d)/'a'); c,n,r=[np.asarray(Image.open(Path(d)/f'a_{x}.png')).astype(int) for x in 'cnr']
    assert n[75,100,1]>140 and n[125,100,1]<115,'hijau peta normal harus ke atas'; assert c.shape[2]==4 and c[5,5,3]==0 and c[100,100,3]==255
    assert c[100,100,0]>c[20,150,0]+40,'ukiran harus lebih terang dari alas'; assert r[100,100,2]>220,'kanal biru = logam'
def uji_glb_contoh():
    with tempfile.TemporaryDirectory() as d: g,D=baca(relief_sample.buat(d,6))
    assert g['extensionsRequired']==['EXT_texture_webp'] and len(g['images'])==3
    for i in g['images']: w=g['bufferViews'][i['bufferView']]; assert Image.open(io.BytesIO(D[w['byteOffset']:w['byteOffset']+w['byteLength']])).format=='WEBP'
    for m in g['meshes']:
        q=m['primitives'][0]; v=larik(g,D,q['attributes']['POSITION']); nr=larik(g,D,q['attributes']['NORMAL']); assert np.isfinite(v).all() and larik(g,D,q['indices']).max()<len(v); assert abs(np.linalg.norm(nr,axis=1)-1).max()<1e-3
        assert ('TEXCOORD_0' in q['attributes'])==(m['name']=='pelat__ukir')
    q=g['meshes'][0]['primitives'][0]; v,uv,nr=[larik(g,D,q['attributes'][x]) for x in('POSITION','TEXCOORD_0','NORMAL')]; assert nr[:,2].min()>0; assert uv[v[:,1].argmax(),1]==0 and uv[v[:,0].argmax(),0]==1,'gambar terbalik'
def uji_glb_warna_titik_dan_lubang():
    v=np.eye(3); c=np.array([[1,0,0]]*3,float); H={'a__x':(v,v,np.array([[0,1,2]]),np.zeros((3,2)),c)}
    with tempfile.TemporaryDirectory() as d: f=Path(d)/'a.glb'; tulis_glb(f,H,{'x':{'pagar':True}}); g,D=baca(f)
    assert 'COLOR_0' in g['meshes'][0]['primitives'][0]['attributes'] and g['materials'][0]['alphaMode']=='MASK' and 'textures' not in g
def uji_benda_kaku():
    z=K.Kaku(); z.isi('helm__baja',K.putar_bubut([.1,.08,.02],[0,.06,.1],24,teb=.002)); z.pipa('helm__baja',[(0,0,0),(0,.1,0),(.1,.1,0)],.003); v,n,f,uv,c=z.hasil()['helm__baja']; assert np.isfinite(v).all() and f.max()<len(v)==len(n)==len(uv)==len(c)
if __name__=='__main__':
    U=[(n,f) for n,f in list(globals().items()) if n.startswith('uji_')]
    for n,f in U: f(); print('lolos',n)
    print(f'{len(U)} uji lolos')
