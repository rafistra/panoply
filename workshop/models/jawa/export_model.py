# menyatukan semua bagian, menyusun gerak, menulis model.json
from toolkit import *
import modelkit as _bk
from materials import B as BH
JL={}; [JL.update(muat(f)) for f in('kain.npy','pelat.npy','kepala.npy')]; BB={}
for n in JL:
    if n.startswith(('baju','kotan')): BB[n]=bagi_badan(JL[n],seperti_kulit(JL[n]))
sk,sa=siaga(14,10); NZ,NT=5.,6.      # sabuk dan keris (langkah 5), topi (6), tombak (7)
q=np.load(SINI+'luar.npz'); lo_,h_=q['lo'],float(q['h']); Fb=np.minimum(q['jk'],.2); _bk.at=lambda p:sampel(Fb,lo_,h_,p)-.008
MB,BM=badan_terpisah(lambda c,lgn:(lgn&(c[:,1]<-.38)&(c[:,1]>-.682))|(~lgn&(c[:,1]<-.40)&(c[:,1]>-1.45)))
TJ,JKA,PA=pegang_tombak(muat('tombak.npy'),-1.115,.0112,NZ,NT,sa,(-.400,-.500,.225)); JL|=TJ
JKI=[{'t':NZ+.1,'pose':{n:I3 for n in sk}},{'t':NZ+.7,'pose':sk}]
f=lambda PO:np.concatenate([posekan(n,JL[n],PO,BB[n])[0][np.abs(np.asarray(JL[n][0])[:,0])>.20] for n in JL if n.startswith('baju')]+[posekan(n,MANEKIN[n],PO,BOBOT_M[n])[0][BOBOT_M[n][:,1:].sum(1)>.5] for n in['tangan']])
for nm in('keris','pedang','tombak'):
    t=cKDTree(np.concatenate([titik_permukaan(m[0],m[2],.004) for n,m in JL.items() if n.startswith(nm)])); L=[('diam',{}),('akhir',{**PA,**sk})]; print('  ',nm,'ke lengan mm',[(a,round(t.query(f(b) if nm!='tombak' or a=='akhir' else f(b))[0].min()*1000,1)) for a,b in L])
UB=tuple('__'+k for k,b in BH.items() if b['jenis']=='ubin'); JL={n:tuple(m if n.endswith(UB) else m[:3]) for n,m in JL.items()}
HT=dict(kabuto_daun=(1,[.12,.05,0],0,1),kabuto_topi=(2,[0,.12,0],0,1))
ekspor('jawa',JL|MB,BB|BM,HT,[JKA,JKI],{},batas=300000)
