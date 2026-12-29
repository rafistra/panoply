# enam helm Teutonik lama (helm/out3) dipaskan ke kepala manekin teutonik, dipisah per bahan, diringkas satu berkas per helm
import json,struct,base64,numpy as np,cv2,sys
from scipy.spatial import cKDTree
H='/home/claude/helmet/out3/helm_';O='/home/claude/zirah/src/buku/helmets_teutonik/'
F={'ular':'f1_ular_emas','bola':'f2_tanduk_bola_emas','sirip':'f3_tanduk_bersirip','kipas':'f4_tanduk_kipas_putih','lengkung':'f5_tanduk_lengkung','emas':'f6_salib_emas'}
CT={5126:'<f4',5123:'<u2',5125:'<u4',5120:'<i1',5122:'<i2',5121:'<u1'};NC={'VEC3':3,'VEC2':2,'SCALAR':1}
def glb(b):
    n=struct.unpack('<I',b[12:16])[0];g=json.loads(b[20:20+n]);B=b[28+n:]
    def acc(i):
        a=g['accessors'][i];v=g['bufferViews'][a['bufferView']];o=v.get('byteOffset',0)+a.get('byteOffset',0);c=NC[a['type']];d=np.dtype(CT[a['componentType']]);st=v.get('byteStride',d.itemsize*c)
        x=np.ndarray((a['count'],c),d,B,o,(st,d.itemsize)).astype(np.float64)
        return x/ {5120:127,5122:32767,5121:255,5123:65535}[a['componentType']] if a.get('normalized') else x
    M={}
    for q in g['nodes']:
        if 'mesh' not in q:continue
        p=g['meshes'][q['mesh']]['primitives'][0];A=p['attributes'];M[q['name']]=dict(p=acc(A['POSITION']),n=acc(A['NORMAL']),u=acc(A['TEXCOORD_0']),i=acc(p['indices']).astype(int).reshape(-1,3),x=q['extras'])
    T=[]
    for im in g['images']:
        w=g['bufferViews'][im['bufferView']];T.append(cv2.imdecode(np.frombuffer(B[w.get('byteOffset',0):w.get('byteOffset',0)+w['byteLength']],np.uint8),1))
    return M,T
D=json.load(open('/home/claude/bagian_asli/helmet-flat-top.json'));Db=base64.b64decode(D['b'])
def acD(n,k):a,v=D['jala'][n]['a'][k];return np.frombuffer(Db,CT[a['componentType']],a['count']*3,v['byteOffset']).reshape(-1,3).astype(float)
M7,_=glb(open(H+'f7_salib_baja.glb','rb').read())
a=np.vstack([M7[k]['p'] for k in('pita_kulit','bantalan')]);b=np.vstack([acD(f'kabuto_{k}__helm','POSITION') for k in('pita_kulit','bantalan')])
from scipy.spatial.transform import Rotation as Ro
R=Ro.from_euler('x',6.5,degrees=True).as_matrix();pv=np.array([0,0,.14]);t=pv-R@(pv+[0,.1673,0]);print('sisa mm',np.abs((a@R.T+t)-b).max(0)*1000)
hL=lambda M:(M['pita_kulit']['p'][:,1].min()+M['pita_kulit']['p'][:,1].max())/2
T7=json.load(open('/home/claude/bagian_asli/mail-coif.json'));q=T7['jala']['tudung__rantai']['a']['POSITION'];tud=np.frombuffer(base64.b64decode(T7['b']),CT[q[0]['componentType']],q[0]['count']*3,q[1]['byteOffset']).reshape(-1,3).astype(float);tud=tud[tud[:,1]>-.12]
b64=lambda x:base64.b64encode(x.tobytes()).decode()
def kelas(M,T,id):
    # bahan tiap segitiga menurut letaknya di tekstur
    L=T[1]/255.;C=cv2.cvtColor(T[0],cv2.COLOR_BGR2HSV);N=T[0].shape[0]
    def f(nm,u):
        c=u.mean(1);x=np.clip((c*N).astype(int),0,N-1);h=C[x[:,1],x[:,0]];lg=L[x[:,1],x[:,0],0] # metal = kanal B
        k=np.full(len(c),'helm',object);bw=c[:,1]>.715
        tan=(id!='emas')&bw&(c[:,0]>.113)&(c[:,0]<.394)&(c[:,1]>.75);k[tan]='tanduk'
        kn=bw&(c[:,0]>.66)&(lg<.3);k[kn]='kain'
        em=(h[:,1]>70)&(h[:,0]>8)&(h[:,0]<35)&(lg>.5);k[em]='emas'
        if nm.startswith('tali'):k[:]='kulit'
        if nm=='bantalan':k[:]='linen'
        if nm=='pita_kulit':k[:]='kulit'
        
        if id=='sirip' and nm=='pelat_penguat':k[:]='cat'
        return k
    return f
for id,f in F.items():
    if len(sys.argv)>1 and id not in sys.argv[1:]:continue
    M,T=glb(open(H+f+'.glb','rb').read());dy=.1673-((.1724 if id=='emas' else .1842)-.004);J={};K=kelas(M,T,id);hit={};W=[]
    for nm,m in M.items():
        P=(m['p']+[0,dy,0])@R.T+t
        if id!='emas':P=np.c_[P[:,0],np.where(P[:,1]<-.09,-.09+(P[:,1]+.09)*.88,P[:,1]),P[:,2]] # tepi bawah dinaikkan 1 cm supaya tidak menekan bahu
        N=m['n']@R.T
        if nm.startswith(('muka','belakang')):W.append(P)
        kk=K(nm,m['u'][m['i']])
        for c in sorted(set(kk)):
            tri=m['i'][kk==c];u,inv=np.unique(tri,return_inverse=True);hit[c]=hit.get(c,0)+len(tri)
            nn=N[u];nn/=np.linalg.norm(nn,axis=1,keepdims=True)+1e-9
            J[f'kabuto_{nm}__{c}']=dict(p=b64(np.round(P[u]*32000).astype('<i2')),n=b64(np.c_[np.round(nn*127),np.zeros(len(u))].astype('i1')),u=b64(np.round(np.clip(m['u'][u],0,1)*65535).astype('<u2')),i=b64(inv.reshape(-1).astype('<u2')),x=[m['x']['tahap'],m['x']['geser'],m['x']['mulai'],m['x']['selesai']])
    d,_i=cKDTree(np.vstack(W)).query(tud);
    TX=[];
    for im,qq in zip(T,(86,84,88)):
        e=cv2.imencode('.webp',cv2.resize(im,(1024,1024),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_WEBP_QUALITY,qq])[1];TX.append(base64.b64encode(e.tobytes()).decode())
    js=json.dumps(dict(skala=32000,jala=J,tex=TX),separators=(',',':'));open(O+id+'.json','w').write(js);print(id,len(js)//1024,'KB dy',round(dy,4),'jarak tudung mm',np.percentile(d*1000,[0,1,50]).round(1),hit,'atas',round(max(((m['p']+[0,dy,0])@R.T+t)[:,1].max() for m in M.values()),3))
