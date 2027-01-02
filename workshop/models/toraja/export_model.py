# menyatukan semua bagian, mencari letak perisai, menyusun gerak, menulis model.json
from toolkit import *
import modelkit as _bk
from materials import B as BH
from shield_shape import dalam,belakang,HG
JL={}; [JL.update(muat(f)) for f in('kain.npy','kepala.npy')]; BB={}
for n in JL:
    if n.startswith('baju'): BB[n]=ke_badan(JL[n],bagi_badan(JL[n],seperti_kulit(JL[n])),-.36,.05)
sk,sa=siaga(16,8); NZ,NT,NP=3.,4.,5.      # baju (langkah 3), topi (4), tombak (5), perisai (6)
q=np.load(SINI+'luar.npz'); lo_,h_=q['lo'],float(q['h']); Fb=np.minimum(q['jk'],.2); _bk.at=lambda p:sampel(Fb,lo_,h_,p)-.010
MB,BM=badan_terpisah(lambda c,lgn:~lgn&(c[:,1]<-.735)&(c[:,1]>-1.05))
TJ,JKA,PA=pegang_tombak(muat('tombak.npy'),-1.115,.0110,NZ,NT,sa,(-.390,-.520,.215)); JL|=TJ
ikut_=[n for n in JL if n.startswith('baju')]; brg=np.concatenate([titik_permukaan(m[0],m[2],.010) for n,m in JL.items() if not n.startswith(('tombak','baju'))]); MJ={**JL,**MANEKIN}; BJ={**BB,**BOBOT_M}
titik=lambda KI:np.concatenate([posekan(n,MJ[n],KI,BJ[n])[0][::2] for n in['manekin','tangan']+ikut_]+[brg])
Rm,Tm,JKI,KI=cari_perisai(titik,dalam,belakang,HG,.0110,NZ,NP,sk,letak=([.36,-.55,.20],[.38,-.52,.16],[.34,-.52,.27],[.36,-.52,.26],[.40,-.56,.18],[.38,-.56,.24]),putar_=range(-30,71,10))
for n,m in muat('perisai.npy').items(): JL[n]=(m[0]@Rm.T+Tm,m[1]@Rm.T)+tuple(m[2:])
pt=cKDTree(np.concatenate([titik_permukaan(m[0],m[2],.004) for m in TJ.values()])); print('  tombak ke baju mm',round(min(pt.query(posekan(n,JL[n],PA,BB[n])[0])[0].min() for n in ikut_)*1000,1))
UB=tuple('__'+k for k,b in BH.items() if b['jenis']=='ubin'); JL={n:tuple(m if n.endswith(UB) else m[:3]) for n,m in JL.items()}
HT=dict(kabuto_bulu=(1,[0,.08,-.16],0,1),kabuto_jambul=(2,[0,.14,-.04],0,1),kabuto_bilah=(3,[0,.06,.10],0,1),kabuto_topi=(4,[0,.05,0],0,1))
ekspor('toraja',JL|MB,BB|BM,HT,[JKA,JKI],{},batas=260000)
