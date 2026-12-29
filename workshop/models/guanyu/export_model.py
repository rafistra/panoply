# menyatukan semua bagian, menyusun gerak, menulis model.json
from toolkit import *
import modelkit as _bk
JL={}; ada=lambda f:os.path.exists(SINI+f)
for f in('kain.npy','badan.npy','bawaan.npy','kepala.npy'):
    if ada(f): JL|=muat(f)
import scipy.sparse as sp_; from scipy.sparse.csgraph import connected_components as cc
def seperti_kulit(m,ulang=2):      # bobot diambil dari titik kulit manekin yang tepat di bawahnya, supaya semua lapisan bergerak sama
    a,_,f=MANEKIN['manekin'][:3]; f=np.asarray(f); L=np.linalg.norm(np.cross(a[f[:,1]]-a[f[:,0]],a[f[:,2]]-a[f[:,0]]),axis=1)/2; i=np.repeat(np.arange(len(f)),np.maximum(3,(L/.0015**2).astype(int))); w=np.random.default_rng(0).dirichlet([1,1,1],len(i)); d,k=cKDTree(np.einsum('kj,kjd->kd',w,a[f[i]])).query(np.asarray(m[0]),k=24); h=1/(d+.004)**2; h/=h.sum(1,keepdims=True); B=np.einsum('nk,nkj,nkjb->nb',h,w[k],BOBOT_M['manekin'][f[i[k]]])
    _,g=np.unique(np.round(m[0],5),axis=0,return_inverse=True); g=g.ravel(); F=g[np.asarray(m[2])]; k=g.max()+1; G=np.zeros((k,nb)); np.add.at(G,g,B); G/=np.bincount(g)[:,None]; e=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]); A=sp_.coo_matrix((np.ones(len(e)),e.T),(k,k)).tocsr(); A=((A+A.T)>0).astype(float); D=sp_.diags(1/np.maximum(np.asarray(A.sum(1)).ravel(),1))
    for _ in range(ulang): G=.5*G+.5*(D@A@G)
    return G[g]
_q=np.load(SINI+'medan.npz'); _md={n:_q[n] for n in('dT','dA')}; _lo=np.array([-.47,yF-.04,-.40])
def bagi_badan(m,B,semua=False):      # bagian badan di bawah ketiak tidak ikut lengan yang tergantung di sampingnya
    v=np.asarray(m[0]); k=(v[:,1]<(-.380 if semua else -.400))&(semua|(sampel(_md['dT'],_lo,.004,v)<sampel(_md['dA'],_lo,.004,v)-.002)); B=B.copy(); B[k]=0; B[k,0]=1; return B
def kaku_per_potong(m,B):      # tiap lempeng besi bergerak sebagai benda kaku
    _,g=np.unique(np.round(m[0],5),axis=0,return_inverse=True); g=g.ravel(); f=g[np.asarray(m[2])]; e=np.concatenate([f[:,[0,1]],f[:,[1,2]]]); k,l=cc(sp_.coo_matrix((np.ones(len(e)),e.T),(g.max()+1,)*2),False); l=l[g]; S=np.zeros((k,nb)); np.add.at(S,l,B); return (S/np.bincount(l)[:,None])[l]
print('tulang 0 =',nama[0]); BB={}
for n in JL:
    if n.startswith(('jubah','zirah')): BB[n]=bagi_badan(JL[n],seperti_kulit(JL[n]),n.startswith('zirah'))
    if n in('zirah__sisik','zirah__tali_kulit'): BB[n]=kaku_per_potong(JL[n],BB[n])
for n in JL:      # tabung lengan ikut tulang lengan atas
    if n=='lenganz__sisik': BB[n]=kaku_per_potong(JL[n],seperti_kulit(JL[n]))
    elif n.startswith('lenganz'): x=JL[n][0][:,0]; B=np.zeros((len(x),nb)); B[x>0,ix['lengan_ki']]=1; B[x<=0,ix['lengan_ka']]=1; BB[n]=B
siaga={}
for sd,sg in(('ki',1),('ka',-1)): siaga[f'lengan_{sd}']=sumbu([0,0,1],sg*16); siaga[f'siku_{sd}']=sumbu([0,0,1],-sg*8)
sk={n:R for n,R in siaga.items() if n.endswith('ki')}; sa={n:R for n,R in siaga.items() if n.endswith('ka')}; NZ=3.
JKI=[{'t':NZ+.1,'pose':{n:np.eye(3) for n in sk}},{'t':NZ+.7,'pose':sk}]; JKA=[{'t':NZ+.1,'pose':{n:np.eye(3) for n in sa}},{'t':NZ+.7,'pose':sa}]
HT=dict(kabuto_jambul=(1,[0,.20,0],0,1),kabuto_puncak=(2,[0,.13,0],0,1),kabuto_pipi=(3,[0,-.02,.18],0,1),kabuto_leher=(4,[0,-.17,-.03],0,1),kabuto_dahi=(5,[0,0,.14],0,1),kabuto_batok=(6,[0,.13,0],0,1),kabuto_dalam=(7,[0,0,0],0,1))
if any(n.startswith('tombak') for n in JL):      # tombak berdiri tegak di kanan pemakai, pangkalnya di lantai
    XT_,ZT_=-.350,.205; Tt=np.array([XT_,info['lantai']+.0005,ZT_]); GP=rancang(.0140,'tombak'); setg(GP); YG=-.455; q=np.load(SINI+'luar_zirah.npz'); _bk.at=lambda p:sampel(q['bz'],q['lo'],float(q['h']),p)-.008
    kt=[[-.35,-1,-.35],[-.55,-1,-.30],[-1,-.4,-.4],[-.8,-1,-.4],[-1,0,-.6],[-.5,-1,-.8],[-1,-.8,0]]; AK,El,wr=ik('ka',[XT_,YG,ZT_],[0,1,0],kt); buka=lambda f:{n:Ro.from_rotvec(Ro.from_matrix(R).as_rotvec()*f).as_matrix() for n,R in GP['ka'].items()}
    DK,_,_=ik('ka',[XT_+.045,YG-.01,ZT_-.075],[0,1,0],[(El-P['shoulder']*mir).tolist()]+kt); NL=7.; nol={n:np.eye(3) for n in GP['ka']}|{'hasta_ka':np.eye(3),'tangan_ka':np.eye(3)}
    JKA=[{'t':NZ+.1,'pose':{n:np.eye(3) for n in sa}|nol},{'t':NZ+.7,'pose':sa|nol},{'t':NL,'pose':sa|nol},{'t':NL+.45,'pose':DK|buka(.25)},{'t':NL+.72,'pose':AK|buka(.45)},{'t':NL+.9,'pose':AK|buka(1.)}]
    for n in[n for n in JL if n.startswith('tombak')]: m=JL[n]; JL[n]=(m[0]+Tt,)+tuple(m[1:])
print('segitiga per grup',{g_:sum(len(m[2]) for n,m in JL.items() if n.startswith(g_)) for g_ in sorted({n.split('__')[0].split('_')[0] for n in JL})})
for n in list(JL):
    if not n.endswith(('__sisik','__lajur')) and not n.startswith('janggut'): JL[n]=tuple(JL[n][:3])
ekspor('guanyu',JL,BB,HT,[JKA,JKI],{},batas=290000)
