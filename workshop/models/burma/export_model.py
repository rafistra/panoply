# menyatukan semua bagian, menyusun gerak, menulis model.json
from toolkit import *
import modelkit as _bk
from materials import B as BH
JL={}; [JL.update(muat(f)) for f in('kain.npy','pelat.npy','kepala.npy')]; BB={}
for n in JL:
    if n.startswith('jubah'): BB[n]=ke_badan(JL[n],bagi_badan(JL[n],seperti_kulit(JL[n])),-.86,.05)
sk,sa=siaga(12,12); q=np.load(SINI+'luar.npz'); lo_,h_=q['lo'],float(q['h']); Fb=np.minimum(q['jb'],.2); _bk.at=lambda p:sampel(Fb,lo_,h_,p)-.008
MB,BM=badan_terpisah(lambda c,lgn:(lgn&(c[:,1]<-.38)&(c[:,1]>-.682))|(~lgn&(c[:,1]<-.24)&(c[:,1]>-1.25)))
JKI=[{'t':1.1,'pose':{n:I3 for n in sk|sa}},{'t':1.8,'pose':sk|sa}]
UB=tuple('__'+k for k,b in BH.items() if b['jenis']=='ubin'); JL={n:tuple(m if n.endswith(UB) else m[:3]) for n,m in JL.items()}
f=lambda PO:np.concatenate([posekan(n,JL[n],PO,BB[n])[0][np.abs(np.asarray(JL[n][0])[:,0])>.22] for n in JL if n=='jubah__beludru_merah']+[posekan(n,MANEKIN[n],PO,BOBOT_M[n])[0][BOBOT_M[n][:,1:].sum(1)>.5] for n in['tangan']])
for nm in('pedang','jaket','kerah','salwe'): t=cKDTree(np.concatenate([titik_permukaan(np.asarray(m[0]),np.asarray(m[2]),.004) for n,m in JL.items() if n.startswith(nm)])); print('  ',nm,'ke lengan mm',[(a,round(t.query(f(b))[0].min()*1000,1)) for a,b in(('diam',{}),('akhir',sk|sa))])
HT=dict(kabuto_dalam=(1,[0,.12,0],0,1),kabuto_helm=(2,[0,.20,0],0,1))
ekspor('burma',JL|MB,BB|BM,HT,[JKI],{},batas=300000)
