import sys; sys.path.insert(0,'/home/claude/zirah/bengkel/templar'); from common import *
D_=D0+'t1300/'; J,ht=np.load(D_+'kaku.npy',allow_pickle=True); P,B=pinjam(); _asal=P.pop('tudung__rantai'); J={**{n:m for n,m in P.items() if n not in J},**J}; a,b_=lengan_ke_tangan(); J.update(a); B.update(b_)
for n in('gambeson__lapis','topi__lapis'): J[n]=licin(J[n][:3],60,.55); B[n]='lengan' if n[0]=='g' else B.pop(n,None)
J['celana__rantai']=licin(J['celana__rantai'][:3],60,.6); B.pop('celana__rantai',None)
B={k:v for k,v in B.items() if v is not None}
from scipy.spatial import cKDTree as _T
_bt=np.asarray(B['tudung__rantai'])   # jala tudung dipotong ulang: bobotnya diambil dari titik asal terdekat
for n in [n for n in J if n.startswith('tudung')]: d_,i_=_T(_asal[0]).query(J[n][0],k=4); w_=1/(d_+1e-4)**2; w_/=w_.sum(1,keepdims=True); B[n]=(_bt[i_]*w_[...,None]).sum(1); print('bobot',n,d_[:,0].max().round(4))
G,b=gerak_ksatria(9,12,13); a=11; S=sar_lama()[2]*0.
kn=G[0]; ak=kn[-1]['pose']; tg=kn[-2]['pose']; pg=b['pedang'][-1]; bk_={n:q for n,q in ak.items()}
buka={n:(Ro.from_rotvec(Ro.from_quat(q).as_rotvec()*(.45 if n.startswith('jari') else 1)).as_quat().tolist()) for n,q in ak.items()}
G=[[{'t':a,'pose':{n:[0,0,0,1] for n in ak}},{'t':a+.42,'pose':buka},{'t':a+.72,'pose':ak},{'t':a+1,'pose':ak}],G[1]]
geser=lambda K:[{**k,'p':(np.array(k['p'])+S).round(5).tolist()} for k in K if 'tulang' not in k]
b['pedang']=geser(b['pedang'])[:1]; b['sarung']=geser(b['sarung']); b['gada']=[{'t':0,'tulang':'tangan_ka','q':pg['q'],'p':pg['p']}]
ekspor('templar1300',J,B,ht,G,b)
