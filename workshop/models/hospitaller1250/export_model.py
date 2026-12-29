import sys; sys.path.insert(0,'/home/claude/zirah/bengkel/teutonik'); from my_movement import *
D_='/home/claude/zirah/bengkel/hospitaller1250/'
if 'gerak' in sys.argv or not os.path.exists(D_+'gerak.npy'):
    with antre(): D=medan_jubah(np.load(D_+'jubah.npz'))
    np.save(D_+'gerak.npy',np.array(gerakku(D,8,10,11),dtype=object),allow_pickle=True)
if 'gerak' not in sys.argv:
    J,ht=np.load(D_+'kaku.npy',allow_pickle=True); P,B=pinjam(); J={**P,**J}; a,b_=lengan_ke_tangan(); J.update(a); B.update(b_)
    G,b=np.load(D_+'gerak.npy',allow_pickle=True); ekspor('hospitaller1250',J,B,ht,G,b)
