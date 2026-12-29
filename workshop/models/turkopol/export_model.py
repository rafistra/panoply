# menyusun model.json turkopol
from movement import *
import importlib.util as iu
def _muat(n,f): q=iu.spec_from_file_location(n,f); m=iu.module_from_spec(q); q.loader.exec_module(m); return m
BAHAN=_muat('bh',D_+'materials.py').BAHAN; import shield as Ps
GN={'hose__wolhose':'celana__wolhose','coif__linen':'topi__linen'}; J_={**{GN.get(n,n):m for n,m in D.items()},**K,**Zb}
for i,b in enumerate(BK): J_.update(b)
[J_.pop(n) for n in list(J_) if n.startswith('tarik00')]
k=Kaku(); Ps.tombak(k,2.15); H=k.hasil(); J_['tombak__tangkai']=H['tombak__kayu'][:3]; J_['tombak__besi']=H['tombak__besi'][:3]; J_['tombak__baja']=H['tombak__baja'][:3]
for n,m in list(J_.items()):
    if len(m)>3 and BAHAN[n.split('__')[1]]['jenis']!='ubin': J_[n]=tuple(m[:3])
BO={}
for n,yb in dict(kemeja__linen=-.45,tunik__wol=-.45,baju__rantai=-.400).items(): BO[n]=bobot_lengan(n,D[n],yb)
satu=lambda n:np.ones(len(D[n][0]))
BO['tunik__pinggir']=bobot_dari(D['tunik__pinggir'],D['tunik__wol'],BO['tunik__wol'],satu('tunik__pinggir')); BO['baju__pita']=bobot_dari(D['baju__pita'],D['baju__rantai'],BO['baju__rantai'],satu('baju__pita'))
trf=lambda R,T,**k:{'q':quat(R),'p':[round(float(x),5) for x in T]}|k
# ---- tombak di tangan kanan sebelum memanah
GG,BD=np.load(D_+'gerak.npy',allow_pickle=True); KI,KA=GG; GS_=rancang(.0146,'tombak'); setg(GS_); bk.setg(GS_); ALAS=float(info['lantai'])-.007; XT=np.array([-.345,ALAS,.205]); yg=-.400
kS=bk.ik('ka',[XT[0],yg,XT[2]],[0,1,0],[[-.35,-1,-.45],[-1,-.6,-.4],[-.6,-1,0]])[0]; tS={**kS,**GS_['ka']}; kL=bk.ik('ka',[XT[0]-.030,yg+.01,XT[2]-.035],[0,1,0],[[-.35,-1,-.45],[-1,-.6,-.4],[-.6,-1,0]])[0]
tL={**kL,**{n:sumbu(u_(Ro.from_matrix(np.asarray(R)).as_rotvec()),np.degrees(np.linalg.norm(Ro.from_matrix(np.asarray(R)).as_rotvec()))*.45) for n,R in GS_['ka'].items()}}
AWAL=[{'t':0,'pose':{}},{'t':10,'pose':{}},{'t':10.25,'pose':tL},{'t':10.42,'pose':tS},{'t':11,'pose':tS},{'t':11.05,'pose':tL}]; KA=AWAL+[k for k in KA if k['t']>11.15]
BD['tombak']=[trf(np.eye(3),XT,t=0),trf(np.eye(3),XT,t=11.04),trf(sumbu([0,0,1],10),XT+[-1.5,.10,.25],t=11.36),trf(np.eye(3),[0,-90.,0],t=11.3601),trf(np.eye(3),[0,-90.,0],t=13)]

for n in('selempang__tali_kulit','selempang__kuningan'): BO[n]=bobot_dari(J_[n],D['baju__rantai'],BO['baju__rantai'],np.ones(len(J_[n][0])))
_m=J_['baju__pita']; _c=_m[0][_m[2]].mean(1); _k=(BO['baju__pita'][_m[2]].mean(1)[:,0]>.35)&(_c[:,1]<-.30)&(_c[:,1]>-.60)&(np.abs(_c[:,0])>.10); print('sisa pita ketiak',int(_k.sum())); _u=np.unique(_m[2][~_k]); J_['baju__pita']=potong(_m,~_k); BO['baju__pita']=BO['baju__pita'][_u]
def pecah(n,baru,pilih):
    m=J_[n] if n in J_ else MANEKIN[n]; B_=BO[n] if n in BO else BOBOT_M[n]; c=m[0][m[2]].mean(1); kk=pilih(c,m[2]); u1,u2=np.unique(m[2][~kk]),np.unique(m[2][kk]); J_[n],J_[baru]=potong(m,~kk),potong(m,kk); BO[n],BO[baru]=B_[u1],B_[u2]; print('pecah',n,(~kk).sum(),kk.sum())
bm=BOBOT_M['manekin']; pecah('manekin','tubuh',lambda c,f:(c[:,1]<-.17)&(c[:,1]>yC-.10)&((np.abs(c[:,0])<.21)|(bm[f].mean(1)[:,1:].sum(1)>.5))&~((np.abs(c[:,0])>.20)&(c[:,1]<-.72)))
br=MANEKIN['braies']; V=br[0]; at_=V[:,1]-(yC-.055+np.clip(np.abs(V[:,0])-.05,0,.12)*.75); J_['braies']=potong(br,(at_[br[2]]>-.014).any(1))
s_l=lambda c:(np.stack([np.abs(c[:,0]),c[:,1],c[:,2]],1)-SH)@F1
Bt=BO['tunik__wol']; pecah('tunik__wol','tunikatas__wol',lambda c,f:np.where(Bt[f].mean(1)[:,0]>.5,(c[:,1]>yC-.05)&((c[:,1]<-.215)|(np.abs(c[:,0])>.115)),(s_l(c)<L1_-.10)))
HT={'kabuto_dagu':(1,[0,-.03,.10],0,1),'kabuto_mangkuk':(2,[0,.20,0],0,1),'kabuto_bibir':(3,[0,.085,0],0,1),'kabuto_bantal':(4,[0,0,0],0,1)}
ekspor('turkopol',J_,BO,HT,[KI,KA],BD)
