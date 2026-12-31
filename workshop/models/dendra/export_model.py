# menyatukan semua bagian, menaruh pedang di tangan kanan, menyusun gerak, menulis model.json
from toolkit import *
from materials import B as BH
import modelkit as _bk
JL={}
for f in('kain.npy','pelat.npy','kepala.npy'): JL|=muat(f)
PDG=muat('pedang.npy'); BB={}
for n in JL:
    if n.startswith('tunik'): BB[n]=bagi_badan(JL[n],seperti_kulit(JL[n]))
    elif n.startswith('lenganatas'): BB[n]=kaku(JL[n],**{'lengan_'+n.split('#')[1][:2]:1.})
    elif n.startswith('lengan__'): BB[n]=kaku(JL[n],hasta_ka=1.)
for t in{n.split('__')[1] for n in JL if n.startswith('lenganatas')}: a,b=[f'lenganatas#{s}__{t}' for s in('ki','ka')]; JL['lenganatas__'+t]=sambung([JL.pop(a),JL.pop(b)]); BB['lenganatas__'+t]=np.concatenate([BB.pop(a),BB.pop(b)])
sk,sa=siaga(20,8); NZ,NL=2.,8.
JX,BX=badan_terpisah(lambda c,l:(c[:,1]<-.17)&(c[:,1]>yC-.02)&np.where(l,c[:,1]>-.425,np.abs(c[:,0])<.21))
HT=dict(kabuto_pipi=(1,[0,-.14,.02],0,1),kabuto_kenop=(2,[0,.16,0],0,1),kabuto_taring=(3,[0,.06,.0],0,1),kabuto_tali=(4,[0,.03,0],0,1),kabuto_topi=(5,[0,0,0],0,1),kabuto_dalam=(6,[0,-.05,0],0,1))
q=np.load(SINI+'luar_atas.npz'); lo_,h_=q['lo'],float(q['h']); Fb=np.minimum(q['bdn'],.2)-.030; _bk.at=lambda p:sampel(Fb,lo_,h_,p)
# pedang tegak condong ke luar dan ke depan, mata bilah menghadap ke depan
GP=rancang(.0125,'pedang'); GT=np.array([-.385,-.560,.235]); AR=u_(np.array([-.14,.90,.38])); MT=np.array([-.75,0,.75]); MT=u_(MT-AR*(MT@AR)); RT_=np.stack([MT,AR,np.cross(MT,AR)],1); JKA,PKA=pegang_kanan(GT,AR,GP,NZ,NL,sa,mata=MT)
for n,m in PDG.items(): JL[n]=(m[0]@RT_.T+GT,m[1]@RT_.T,m[2])
pt=cKDTree(np.concatenate([titik_permukaan(JL[n][0],JL[n][2],.003) for n in PDG]))
for n in('tunik__linen','lenganatas__perunggu','lengan__perunggu'): p=posekan(n,JL[n],PKA,BB[n])[0]; print('  pedang ke',n,'mm',round(pt.query(p[p[:,0]<0])[0].min()*1000,1))
jari=sum(((posekan(n,m,PKA,b)[0][:,None][::9] if 0 else [posekan(n,m,PKA,b)[0]]) for n,m,b in(('tangan',MANEKIN['tangan'],BOBOT_M['tangan']),)),[]); d_=pt.query(jari[0][jari[0][:,0]<0])[0]; print('  tangan ke pedang mm',round(d_.min()*1000,1))
print({g_:sum(len(m[2]) for n,m in JL.items() if n.startswith(g_)) for g_ in sorted({n.split('__')[0].split('_')[0] for n in JL})})
for n in list(JL):
    if not BH[n.split('__')[1]].get('warnaTitik'): JL[n]=tuple(JL[n][:3])
if 'cepat' in sys.argv: sys.exit()
ekspor('dendra',JL|JX,BB|BX,HT,[JKA,[{'t':NZ+.1,'pose':{n:I3 for n in sk}},{'t':NZ+.7,'pose':sk}]],{},batas=290000)
