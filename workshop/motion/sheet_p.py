import sys,pickle; from shield import *; import drawing as GB
K={k['n']:k for k in pickle.load(open('selection_p.pkl','rb'))}; n=int(sys.argv[2]); yaw=[float(x) for x in sys.argv[3].split(',')]
for nm in sys.argv[1].split(','):
    k=K[nm]; D,X=dunia(k); F=np.linspace(0,len(D)-1,n).astype(int); di='tangan' if nm.startswith('menebas') else 'sarung'; R=[]
    for y in yaw: R.append(np.hstack([cv2.putText(GB.gambarP(pose(D[f],X[f],di),D[f],X[f],y,*((400,) if di=='tangan' else (300,))),str(f),(6,18),0,.5,(0,0,200),1) for f in F]))
    cv2.imwrite(f'/tmp/l_{nm}.jpg',np.vstack(R))
