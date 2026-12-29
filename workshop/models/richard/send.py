import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
from modelkit import *
M,B,E,j=buka_glb('mannequin_male'); H,EH=helm_lama(); D={}
for n,m in M.items(): D[n+'|v'],D[n+'|n'],D[n+'|f']=m[0].astype('f4'),m[1].astype('f4'),m[2].astype('i4')
hv=[];hf=[];k=0
for n,m in H.items(): hv.append(m[0]);hf.append(m[2]+k);k+=len(m[0])
D['helmlama|v'],D['helmlama|f']=np.concatenate(hv).astype('f4'),np.concatenate(hf).astype('i4')
# pose akhir tersusun, untuk memeriksa mantel terhadap lengan yang bergerak
G,b=gerak_ksatria(9,10,11)
for t in(8.6,9.4,9.52,9.76,10,11):
    ps=pose_pada([[{**k,'pose':{n:Ro.from_quat(q).as_matrix() if np.asarray(q).shape==(4,) else q for n,q in k['pose'].items()}} for k in jl] for jl in G],t); L=[];F=[];k=0
    for n in('baju_rantai','sarung_tangan'): v_=posekan(n,M[n],ps,B[n])[0]; L.append(v_);F.append(M[n][2]+k);k+=len(v_)
    D[f'pose{t}|v'],D[f'pose{t}|f']=np.concatenate(L).astype('f4'),np.concatenate(F).astype('i4')
np.savez_compressed('/mnt/user-data/outputs/richard/dasar.npz',**D)
json.dump({'sarung':j['sarung'],'perisai':j['perisai'],'genggam':j['genggam'],'putar':j['pose']['putar'],'J':{k:v.tolist() for k,v in J.items()},'y':dict(yF=yF,yA=yA,yK=yK,yH=yH,yC=yC,yW=yW)},open('/mnt/user-data/outputs/richard/base.json','w'),default=float)
for n,m in M.items(): print(n,len(m[2]),m[0].min(0).round(3),m[0].max(0).round(3))
print('helm',np.concatenate(hv).min(0).round(3),np.concatenate(hv).max(0).round(3)); print(b['pedang'][0],j['perisai'],Sj.YB,Sj.LB,Sj.GP,Sj.YT,Sj.H_,Sj.W_,Sj.RC)
