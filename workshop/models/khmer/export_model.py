# menyatukan semua bagian, mencari letak perisai, menyusun gerak, menulis model.json
from toolkit import *
import modelkit as _bk
from materials import B as BH
JL=muat('kain.npy'); BB={}; sk,sa=siaga(9,4); NZ,NT,NP=3.,5.,6.      # tali leher (langkah 4), tombak (6), perisai (7)
q=np.load(SINI+'luar.npz'); lo_,h_=q['lo'],float(q['h']); Fb=np.minimum(q['dT'],q['gl']); _bk.at=lambda p:sampel(Fb,lo_,h_,p)-.012
TJ,JKA,PA=pegang_tombak(muat('tombak.npy'),-1.115,.0110,NZ,NT,sa,(-.355,-.520,.225)); JL|=TJ
H=.475; dalam=lambda x,y:(np.abs(y)<H+.004)&(np.abs(x)<.110+.030*np.abs(y/H)**2.6+.006); ZB=lambda x,y:-.055*(x/.14)**2+.060*np.abs(np.clip(y/H,-1,1))**3.4-.0070-.004
brg=np.concatenate([titik_permukaan(m[0],m[2],.010) for n,m in JL.items() if not n.startswith('tombak')]); titik=lambda KI:np.concatenate([posekan(n,MANEKIN[n],KI,BOBOT_M[n])[0] for n in('manekin','tangan')]+[brg])
Rm,Tm,JKI,KI=cari_perisai(titik,dalam,ZB,-.054,.0098,NZ,NP,sk)
for n,m in muat('perisai.npy').items(): JL[n]=(m[0]@Rm.T+Tm,m[1]@Rm.T)+tuple(m[2:])
for ps,nm in((PA,'kanan'),(KI,'kiri')): v_=np.concatenate([posekan(n,MANEKIN[n],ps,BOBOT_M[n])[0] for n in('manekin','tangan')]); t=cKDTree(brg); s=(v_[:,0]<-.2) if nm=='kanan' else (v_[:,0]>.2); print('  lengan',nm,'ke kain dan tali mm',round(t.query(v_[s])[0].min()*1000,1))
UB=tuple('__'+k for k,b in BH.items() if b['jenis']=='ubin'); JL={n:tuple(m if n.endswith(UB) else m[:3]) for n,m in JL.items()}
ekspor('khmer',JL,BB,{},[JKA,JKI],{},batas=260000)
