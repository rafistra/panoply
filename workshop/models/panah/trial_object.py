from helpers import *
id_,f=sys.argv[1:3]; D=muat_lapis(f); D={n:(np.stack([m[0][:,0]*-1,m[0][:,2],m[0][:,1]],1),np.stack([m[1][:,0]*-1,m[1][:,2],m[1][:,1]],1),m[2])+tuple(m[3:]) for n,m in D.items()}
np.save('/tmp/cb.npy',np.array(D,dtype=object),allow_pickle=True); os.system(f'python3 trial.py {id_} /tmp/cb.npy')
