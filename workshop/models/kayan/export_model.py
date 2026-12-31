# menyatukan semua bagian, mencari letak perisai, menyusun gerak, menulis model.json
from toolkit import *
import modelkit as _bk
from materials import B as BH
from shield_shape import dalam,belakang,HG
JL={}; [JL.update(muat(f)) for f in('kain.npy','kepala.npy')]; BB={}
for n in JL:
    if n.startswith(('rompi','mantel','bulu')): BB[n]=ke_badan(JL[n],bagi_badan(JL[n],seperti_kulit(JL[n])),-.36,.05)
sk,sa=siaga(16,8); NZ,NT,NP=4.,5.,6.      # mantel (langkah 4), topi (5), tombak (6), perisai (7)
q=np.load(SINI+'luar.npz'); lo_,h_=q['lo'],float(q['h']); Fb=np.minimum(q['bp'],.2); _bk.at=lambda p:sampel(Fb,lo_,h_,p)-.012
MB,BM=badan_terpisah(lambda c,lgn:~lgn&(c[:,1]<-.46)&(c[:,1]>-.62))
TJ,JKA,PA=pegang_tombak(muat('tombak.npy'),-1.115,.0110,NZ,NT,sa,(-.395,-.520,.215)); JL|=TJ
ikut_=list(BB); brg=np.concatenate([titik_permukaan(m[0],m[2],.010) for n,m in JL.items() if not n.startswith('tombak') and n not in BB]); MJ={**JL,**MANEKIN}; BJ={**BB,**BOBOT_M}
titik=lambda KI:np.concatenate([posekan(n,MJ[n],KI,BJ[n])[0][::2] for n in['manekin','tangan']+ikut_]+[brg])
Rm,Tm,JKI,KI=cari_perisai(titik,dalam,belakang,HG,.0104,NZ,NP,sk,letak=([.36,-.55,.20],[.38,-.52,.16],[.34,-.52,.27],[.36,-.52,.26],[.40,-.56,.18],[.38,-.56,.24]),putar_=range(-30,71,10))
for n,m in muat('perisai.npy').items(): JL[n]=(m[0]@Rm.T+Tm,m[1]@Rm.T)+tuple(m[2:])
pt=cKDTree(np.concatenate([titik_permukaan(m[0],m[2],.004) for m in TJ.values()])); print('  tombak ke kain mm',round(min(pt.query(posekan(n,JL[n],PA,BB[n])[0])[0].min() for n in ikut_)*1000,1))
lg=cKDTree(np.concatenate([titik_permukaan(m[0],m[2],.004) for n,m in JL.items() if n.startswith('pedang')])); f=lambda PO:np.concatenate([posekan(n,MANEKIN[n],PO,BOBOT_M[n])[0][BOBOT_M[n][:,1:].sum(1)>.5] for n in['manekin','tangan']]); print('  pedang ke lengan mm: diam',round(lg.query(f({}))[0].min()*1000,1),'akhir',round(lg.query(f({**PA,**KI}))[0].min()*1000,1))
UB=tuple('__'+k for k,b in BH.items() if b['jenis']=='ubin'); JL={n:tuple(m if n.endswith(UB) else m[:3]) for n,m in JL.items()}
HT=dict(kabuto_bulu=(1,[0,.18,-.06],0,1),kabuto_topi=(2,[0,.06,0],0,1))
ekspor('kayan',JL|MB,BB|BM,HT,[JKA,JKI],{},batas=300000)
