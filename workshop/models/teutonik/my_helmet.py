"""memuat helm hasil assemble.py (glb) menjadi jala paket, letaknya diukur dari celah mata; tekstur atlas diambil dari glb"""
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel/teutonik'); from clothsim import *
import tempfile
TAHAP={'paku_list':1,'salib':1,'strip_samping':1,'paku_tutup':2,'tutup':2,'paku_samping':3,'paku_lapisan':3,'paku_sabuk_depan':3,'muka_bawah':3,'muka_atas':3,'paku_sabuk_belakang':4,'belakang_bawah':4,'belakang_atas':4,'pita_kulit':5,'bantalan':5}
def helm(glb,yc,dz=0.,bahan=lambda n:'helm',miring=5.):
    """miring: derajat menunduk, diputar di celah mata, supaya tepi belakang tidak menekan bahu"""; R=Ro.from_euler('x',miring,degrees=True).as_matrix(); pv=np.array([0,0,.14])
    f=tempfile.mktemp('.json'); json.dump({'glb':base64.b64encode(open(glb,'rb').read()).decode()},open(f,'w')); M,_,E,_=buka_glb(f); os.unlink(f); J={}; H={}
    for n,m in M.items():
        e=E[n]; J[f'kabuto_{n}__{bahan(n)}']=((m[0]+[0,-yc,dz]-pv)@R.T+pv,m[1]@R.T)+m[2:4]; H['kabuto_'+n]=(TAHAP[n],e['geser'],e['mulai'],e['selesai'])
    return J,H
def atlas(glb,d,N_=1024):
    b=open(glb,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; g=json.loads(b[20:20+n]); D=b[28+n:]
    for im,nm in zip(g['images'],('helmet_w.jpg','helmet_r.jpg','helmet_n.jpg')):
        w=g['bufferViews'][im['bufferView']]; x=cv2.imdecode(np.frombuffer(D[w['byteOffset']:w['byteOffset']+w['byteLength']],np.uint8),1); cv2.imwrite(f'{d}/{nm}',cv2.resize(x,(N_,N_),interpolation=cv2.INTER_AREA),[1,90])
if __name__=='__main__':
    T=buka_glb('mannequin_male')[0]; B=trimesh.Trimesh(T['tudung_rantai'][0],T['tudung_rantai'][2],process=False)
    L0,_=helm_lama()
    def lapor(J,nm):
        A=np.concatenate([m[0][m[2]].mean(1) for n,m in J.items() if 'muka_' in n or 'belakang' in n or 'tutup' in n and 'paku' not in n]); K=cKDTree(A); q=T['tudung_rantai'][0]; q=q[q[:,1]>-.14]; print(nm,'jarak tudung ke pelat mm',np.percentile(K.query(q)[0]*1000,[0,1,5,50]).round(1))
        for y in(-.13,-.08,-.03,.0,.04,.08):
            a=A[np.abs(A[:,1]-y)<.012]; t=q[np.abs(q[:,1]-y)<.006]; 
            if len(a) and len(t): print('  y',y,'helm x',np.abs(a[:,0]).max().round(3),'z',a[:,2].min().round(3),a[:,2].max().round(3),'| tudung x',np.abs(t[:,0]).max().round(3),'z',t[:,2].min().round(3),t[:,2].max().round(3))
        # celah mata: titik muka_bawah tertinggi & muka_atas terendah di dekat x=.05
        for n,m in J.items():
            if n.endswith(('muka_bawah','muka_atas')) or 'muka_bawah__' in n or 'muka_atas__' in n: p=m[0][(np.abs(np.abs(m[0][:,0])-.05)<.02)&(m[0][:,2]>.05)]; print('  ',n,'y',p[:,1].min().round(4),p[:,1].max().round(4))
        print('  atas',max(m[0][:,1].max() for m in J.values()).round(3))
    lapor(L0,'lama'); lapor(helm('teutonik/helmet/out3/helmet_f7_steel_cross.glb',.1713)[0],'F7'); lapor(helm('hospitaller/helmet/out3/helmet_conical.glb',.1721)[0],'F10')
