# permukaan luar pakaian turkopol: medan jarak tanpa lengan
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel/norman'); from helpers import *
os.chdir('/home/claude/zirah/bengkel/turkopol'); D={}; [D.update(muat_lapis(f'kain_{x}.npy')) for x in'abcd']
def tanpa_lengan(n): m=D[n]; b_=bobot_untuk(n,m,'lengan')[:,0]; return potong(m,(b_[m[2]].min(1)>.80)&(m[0][m[2]].mean(1)[:,1]<-.30))
def benda_(nm,L,h,lo,hi):
    f=f'/tmp/turk_B_{nm}.npz'; tk=max(os.path.getmtime(f'kain_{x}.npy') for x in'abcd')
    if os.path.exists(f) and os.path.getmtime(f)>tk: q=np.load(f); B=Benda.__new__(Benda); B.g=Grid(q['lo'],q['hi'],h); B.d=q['d']; return B
    with antre(): B=Benda(L(),h,lo,hi)
    np.savez(f,d=B.d,lo=np.array(lo),hi=np.array(hi)); return B
def baju_tanpa_lengan(n,yb=-.40,bahu=0): m=D[n]; b_=bobot_lengan(n,m,yb)[:,0]; return potong(m,(b_[m[2]].min(1)>.75)|((m[0][m[2]].mean(1)[:,1]>-.33) if bahu else False))
