# periksa tembusnya busur silang ke badan, lengan, tangan, helm, dan senjata lain di sepanjang gerakan.  python3 check_crossbow.py t...
from helpers import *
M,Bb,E,j=buka_glb('/home/claude/zirah/page/armours/panah/model.json')
f='/tmp/panah_B_silang.npz'; sm='/home/claude/zirah/bengkel/panah/silang.npy'
def buat(pr):
    with antre(): return Benda([M[n] for n in M if n.split('__')[0] in pr],.004,(-.38,-.53,-.07),(.38,.42,.07))
BS={'lepas':buat(('busur','lepas')),'tarik':buat(('busur','tarik'))}
def letak(b,t,R_,T_):
    K=[k for k in j['benda'][b] if k['t']<=t] or j['benda'][b][:1]; a=K[-1]; r=[k for k in j['benda'][b] if k['t']>t]; Q=[]
    for k in(a,r[0] if r else a): Q.append((Ro.from_quat(k['q']),np.array(k['p'])))
    b_=r[0] if r else a; w=0 if b_ is a or b_['t']==a['t'] else (t-a['t'])/(b_['t']-a['t']); q=Q[0][0]*Ro.from_rotvec((Q[0][0].inv()*Q[1][0]).as_rotvec()*w); p=Q[0][1]*(1-w)+Q[1][1]*w; i=ix[a['tulang']]; return R_[i]@q.as_matrix(),R_[i]@p+T_[i]
with antre(): BX=Benda([M[n] for n in M if n.split('__')[0] in('tabung','pedang','sarung','buckler','helm') or n.startswith('kabuto')],.005,(-.42,-1.3,-.36),(.42,.18,.36))
for t in map(float,sys.argv[1:]):
    ps=pose_pada(j['gerak'],t); R_,T_=dunia(ps); R,T=letak('busur',t,R_,T_); B=BS['tarik' if t>10.6 else 'lepas']; o=[]
    for n,m in M.items():
        b=n.split('__')[0]
        if b in('busur','lepas','tarik','baut','kemeja','tubuh','braies','aketonatas'): continue
        V=posekan(n,m,ps,Bb[n])[0] if n in Bb else m[0]; d=B.at((V-T)@R); k=d<-.001
        if k.any(): i=d.argmin(); o.append(f'{n}:{int(k.sum())} titik {-d[i]*1000:.1f}mm di lokal {((V[i]-T)@R).round(3).tolist()}')
    for n in('aketon__lapis','tangan','aketon__bis'):
        w=Bb[n][:,1:].sum(1)>.7; V=posekan(n,M[n],ps,Bb[n])[0]; d=np.where(w,BX.at(V),9); k=d<-.001
        if k.any(): i=d.argmin(); o.append(f'LENGAN {n}:{int(k.sum())} titik {-d[i]*1000:.1f}mm di {V[i].round(3).tolist()}')
    print(t,' | '.join(o) or 'bersih')
