# menyatukan semua bagian, menaruh pedang di tangan kanan, menyusun gerak, menulis model.json
from toolkit import *
from materials import B as BH
import re,modelkit as _bk
JL={}
for f in('kain.npy','torso.npy','lengan.npy','sarung.npy','sayap.npy','kepala.npy'): JL|=muat(f)
PDG=muat('pedang.npy'); BB={}
for n in list(JL):
    sd=(re.search('#(k[ia])',n) or [0,''])[1]
    if n.startswith(('zupan','rantai')): BB[n]=bagi_badan(JL[n],seperti_kulit(JL[n])); v=JL[n][0]; k=((1-ss((np.abs(v[:,0])-.150)/.045))*ss((-.300-v[:,1])/.05))[:,None]; BB[n]=BB[n]*(1-k); BB[n][:,0]+=k[:,0]
    elif n.startswith('bahu#'): BB[n]=kaku(JL[n],**{'lengan_'+sd:.30})
    elif n.startswith('bilah#'): BB[n]=kaku(JL[n],**{'lengan_'+sd:1.})
    elif n.startswith('karwas#'): BB[n]=kaku(JL[n],**{'siku_'+sd:.65,'hasta_'+sd:.35})
NM=lambda n:re.sub(r'#k[ia]','',n).replace('bilah__','bahu__'); PJ={n:len(m) for n,m in JL.items()}; o,ob={},{}      # kiri dan kanan menjadi satu jala
for n in JL: o.setdefault(NM(n),[]).append(JL[n]); n in BB and ob.setdefault(NM(n),[]).append(BB[n])
def satu(L):
    if len(L)==1: return L[0]
    m=sambung([x[:3] for x in L]); return tuple(m[:3])+((np.concatenate([x[3] for x in L]),) if all(len(x)>3 for x in L) else ())
JL,BB={k:satu(L) for k,L in o.items()},{k:np.concatenate(L) for k,L in ob.items()}; assert all(len(BB[n])==len(JL[n][0]) for n in BB)
sk,sa=siaga(26,10); NZ,NL=2.,11.
JX,BX=badan_terpisah(lambda c,l:(c[:,1]<-.17)&np.where(l,c[:,1]>-.738,np.abs(c[:,0])<.24))
HT=dict(kabuto_tali=(1,[0,-.12,.02],0,1),kabuto_hidung=(2,[0,.05,.16],0,1),kabuto_pet=(2,[0,-.01,.14],0,1),kabuto_pipi=(3,[0,-.13,.03],0,1),kabuto_jambul=(4,[0,.17,0],0,1),kabuto_tempurung=(4,[0,.10,0],0,1),kabuto_tengkuk=(5,[0,-.05,-.17],0,1),kabuto_dalam=(5,[0,.02,0],0,1))
q=np.load(SINI+'luar_atas.npz'); lo_,h_=q['lo'],float(q['h']); Fb=np.minimum(q['bdn'],.2)-.040; _bk.at=lambda p:sampel(Fb,lo_,h_,p)
# pedang tegak condong ke luar, mata bilah ke depan, ujung melengkung ke belakang
GP=rancang(.0142,'pedang'); GT=np.array([-.455,-.545,.250]); AR=u_(np.array([-.20,.92,.30])); MT=np.array([-.45,0,.9]); MT=u_(MT-AR*(MT@AR)); RT_=np.stack([MT,AR,np.cross(MT,AR)],1); JKA,PKA=pegang_kanan(GT,AR,GP,NZ,NL,sa,mata=MT)
for n,m in PDG.items(): JL[n]=(m[0]@RT_.T+GT,m[1]@RT_.T,m[2])
pt=cKDTree(np.concatenate([titik_permukaan(JL[n][0],JL[n][2],.003) for n in PDG]))
for nm,ps in(('siaga',{**sk,**sa}),('akhir',{**sk,**PKA})):
    g={n:posekan(n,JL[n],ps,BB[n])[0] if n in BB else JL[n][0] for n in JL if n not in PDG}; T_=cKDTree(np.concatenate([titik_permukaan(g[n],JL[n][2],.004) for n in('dada__baja','punggung__baja','dada__emas','sabuk__emas','sabuk__kulit_hitam')])); S_=cKDTree(np.concatenate([titik_permukaan(g[n],JL[n][2],.004) for n in g if n.startswith('sayap')]))
    for n in('karwas__baja','bahu__baja'):
        for s in(1,-1): k=g[n][:,0]*s>0; print(' ',nm,n,'kiri' if s>0 else 'kanan','ke badan mm',round(T_.query(g[n][k])[0].min()*1000,1),'ke sayap mm',round(S_.query(g[n][k])[0].min()*1000,1))
    if nm=='akhir': [print('  pedang ke',n,'mm',round(pt.query(titik_permukaan(g[n],JL[n][2],.004))[0].min()*1000,1)) for n in('dada__baja','karwas__baja','kabuto_tempurung__baja','bahu__baja','sayap__bulu')]
print('tengkuk ke sayap mm',round(S_.query(g['kabuto_tengkuk__baja'])[0].min()*1000,1))
print({g_:sum(len(m[2]) for n,m in JL.items() if n.startswith(g_+'_')) for g_ in sorted({n.split('__')[0].split('_')[0] for n in JL})},sum(len(m[2]) for m in JL.values()))
if 'cepat' in sys.argv: sys.exit()
ekspor('husar',JL|JX,BB|BX,HT,[JKA,[{'t':NZ+.1,'pose':{n:I3 for n in sk}},{'t':NZ+.7,'pose':sk}]],{},batas=290000)
