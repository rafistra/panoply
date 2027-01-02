# menyatukan semua bagian, mencari letak perisai, menyusun gerak, menulis model.json
from toolkit import *
import modelkit as _bk
from materials import B as BH
JL={}; [JL.update(muat(f)) for f in('kain.npy','pelat.npy','kepala.npy')]; BB={}
for n in JL:
    if n.startswith(('baju','zirah')): BB[n]=bagi_badan(JL[n],seperti_kulit(JL[n]))
sk,sa=siaga(16,8); NZ,NT,NP=3.,6.,7.      # lamena (langkah 3), tombak (7), perisai (8)
q=np.load(SINI+'luar.npz'); lo_,h_=q['lo'],float(q['h']); Fb=np.minimum(q['bz'],.2); _bk.at=lambda p:sampel(Fb,lo_,h_,p)-.008
MB,BM=badan_terpisah(lambda c,lgn:(lgn&(c[:,1]<-.24)&(c[:,1]>-.682))|(~lgn&(c[:,1]<-.24)&(c[:,1]>-1.10)))
TJ,JKA,PA=pegang_tombak(muat('tombak.npy'),-1.115,.0130,NZ,NT,sa,(-.390,-.520,.215)); JL|=TJ
R_=.350; dalam=lambda x,y:np.hypot(x,y)<R_+.010; zf=lambda r:.018*np.exp(-(r/.075)**2)-.055*(r/.35)**2; ZB=lambda x,y:zf(np.hypot(x,y))-.0085-.003
ikut_=[n for n in JL if n.startswith(('baju','zirah'))]; brg=np.concatenate([titik_permukaan(m[0],m[2],.010) for n,m in JL.items() if not n.startswith(('tombak','baju','zirah'))]); MJ={**JL,**MANEKIN}; BJ={**BB,**BOBOT_M}
titik=lambda KI:np.concatenate([posekan(n,MJ[n],KI,BJ[n])[0][::2] for n in['manekin','tangan']+ikut_]+[brg])
Rm,Tm,JKI,KI=cari_perisai(titik,dalam,ZB,-.046,.0098,NZ,NP,sk,letak=([.36,-.55,.20],[.38,-.52,.16],[.34,-.52,.27],[.36,-.52,.26],[.40,-.56,.18],[.38,-.56,.24]),putar_=range(-30,71,10))
for n,m in muat('perisai.npy').items(): JL[n]=(m[0]@Rm.T+Tm,m[1]@Rm.T)+tuple(m[2:])
pt=cKDTree(np.concatenate([titik_permukaan(m[0],m[2],.004) for m in TJ.values()])); print('  tombak ke kain mm',round(min(pt.query(posekan(n,JL[n],PA,BB[n])[0])[0].min() for n in ikut_)*1000,1))
kr=cKDTree(np.concatenate([titik_permukaan(m[0],m[2],.004) for n,m in JL.items() if n.startswith('keris')])); print('  keris ke lengan mm',round(kr.query(posekan('baju__kain_baju',JL['baju__kain_baju'],PA,BB['baju__kain_baju'])[0][np.asarray(JL['baju__kain_baju'][0])[:,0]<-.20])[0].min()*1000,1))
UB=tuple('__'+k for k,b in BH.items() if b['jenis']=='ubin'); JL={n:tuple(m if n.endswith(UB) else m[:3]) for n,m in JL.items()}
ekspor('bugis',JL|MB,BB|BM,{},[JKA,JKI],{},batas=290000)
