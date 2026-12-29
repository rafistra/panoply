import sys,pickle,numpy as np,cv2; from transfer import *; from drawing import *
def dunia(k):
    L=Ro.from_quat(k['q'].reshape(-1,4)).as_matrix().reshape(len(k['q']),NB,3,3); D=L.copy()
    for j in range(1,NB): D[:,j]=D[:,IN[j]]@L[:,j]
    return D,maju(D,k['r'])
if __name__=='__main__':
    K={k['n']:k for k in pickle.load(open('selection.pkl' if 'pilih' in sys.argv else 'klip.pkl','rb'))}; n=int(sys.argv[2]); yaw=[float(x) for x in sys.argv[3].split(',')]
    for nm in sys.argv[1].split(','):
        k=K[nm]; D,X=dunia(k); R=[]
        F=np.linspace(0,len(D)-1,n).astype(int) if len(sys.argv)<5 or 'pilih' in sys.argv else np.linspace(*[int(x) for x in sys.argv[4].split('-')],n).astype(int)
        V=[pose(D[f],X[f],'tangan' if nm.startswith(('pedang','menebas')) else 'sarung') for f in F]
        for y in yaw: R.append(np.hstack([cv2.putText(gambar(v,y,*((400,) if nm.startswith(('pedang','menebas')) else ())),f'{f}',(6,18),0,.5,(0,0,200),1) for v,f in zip(V,F)]))
        cv2.imwrite(f'/tmp/l_{nm}.jpg',np.vstack(R)); print(nm)
