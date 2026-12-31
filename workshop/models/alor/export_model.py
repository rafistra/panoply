# menyatukan semua bagian, mencari letak perisai, menyusun gerak, menulis model.json
from toolkit import *
import modelkit as _bk
from materials import B as BH
from shield_shape import dalam,belakang,HG
JL={}; [JL.update(muat(f)) for f in('kain.npy','pelat.npy','kepala.npy')]; BB={}
sk,sa=siaga(18,8); NZ,NT,NP=4.,5.,6.      # panah (langkah 4), zirah (5), busur (6), perisai (7)
q=np.load(SINI+'luar.npz'); lo_,h_=q['lo'],float(q['h']); Fb=np.minimum(q['sb'],.2); _bk.at=lambda p:sampel(Fb,lo_,h_,p)-.018
TJ,JKA,PA=pegang_tombak(muat('busur.npy'),-.680,.0125,NZ,NT,sa,(-.400,-.520,.225),(-.06,1.,.05)); JL|=TJ
brg=np.concatenate([titik_permukaan(m[0],m[2],.010) for n,m in JL.items() if not n.startswith('tombak')]); titik=lambda KI:np.concatenate([posekan(n,MANEKIN[n],KI,BOBOT_M[n])[0][::2] for n in['manekin','tangan']]+[brg])
Rm,Tm,JKI,KI=cari_perisai(titik,dalam,belakang,HG,.0098,NZ,NP,sk,letak=([.36,-.55,.20],[.38,-.52,.16],[.34,-.52,.27],[.36,-.52,.26],[.40,-.56,.18],[.38,-.56,.24]),putar_=range(-30,71,10))
for n,m in muat('perisai.npy').items(): JL[n]=(m[0]@Rm.T+Tm,m[1]@Rm.T)+tuple(m[2:])
lengan=lambda PO:np.concatenate([posekan(n,MANEKIN[n],PO,BOBOT_M[n])[0][BOBOT_M[n][:,1:].sum(1)>.5] for n in['manekin','tangan']])
for nm,awal in(('zirah',('zirah','dada','kerah')),('panah',('panah',))):
    t=cKDTree(np.concatenate([titik_permukaan(m[0],m[2],.004) for n,m in JL.items() if n.startswith(awal)])); print('  lengan ke',nm,'mm',round(t.query(lengan({**PA,**KI}))[0].min()*1000,1))
UB=tuple('__'+k for k,b in BH.items() if b['jenis']=='ubin'); JL={n:tuple(m if n.endswith(UB) else m[:3]) for n,m in JL.items()}
ekspor('alor',JL|MANEKIN,BB|BOBOT_M,{},[JKA,JKI],{},batas=260000)
