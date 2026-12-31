# menyatukan semua bagian, menaruh pedang panjang di tangan kanan, menyusun gerak, menulis model.json
from toolkit import *
from materials import B as BH
import re,modelkit as _bk
JL={}
for f in('kain.npy','kaki.npy','torso.npy','lengan.npy','kepala.npy','sarung.npy'): JL|=muat(f)
PDG=muat('pedang.npy'); BB={}
for n in list(JL):
    sd=(re.search('#(k[ia])',n) or [0,''])[1]
    if n.startswith(('wambais','rantai')): BB[n]=bagi_badan(JL[n],seperti_kulit(JL[n])); v=JL[n][0]; k=((1-ss((np.abs(v[:,0])-.150)/.045))*ss((-.300-v[:,1])/.05))[:,None]; BB[n]=BB[n]*(1-k); BB[n][:,0]+=k[:,0]
    elif n.startswith('bahu#'): BB[n]=kaku(JL[n],**{'lengan_'+sd:.30})
    elif n.startswith('bahu'): BB[n]=kaku(JL[n],**{'lengan_'+sd:[.45,.62,.80,.95][int(n[4])]})
    elif n.startswith('lenganatas'):      # pelat siku mengikuti kedua sisi sendi
        m=JL[n]; x=(m[0]*[1 if sd=='ki' else -1,1,1]-P['shoulder'])@u_(P['elbow']-P['shoulder']); f=np.asarray(m[2]); from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
        _,id_=np.unique(np.round(m[0],5),axis=0,return_inverse=True); id_=id_.ravel(); g=id_[f]; _,lb=connected_components(coo_matrix((np.ones(len(g)*2),(np.r_[g[:,0],g[:,1]],np.r_[g[:,1],g[:,2]])),shape=(id_.max()+1,)*2)); lb=lb[id_]; mx_=np.full(lb.max()+1,-1.); np.maximum.at(mx_,lb,x); sk_=mx_[lb]>.213; A=kaku(m,**{'lengan_'+sd:1.}); C=kaku(m,**{'lengan_'+sd:.5,'siku_'+sd:.5}); BB[n]=np.where(sk_[:,None],C,A)
    elif n.startswith('lengan#'): BB[n]=kaku(JL[n],**{'siku_'+sd:.65,'hasta_'+sd:.35})
    elif n.startswith('sarung'): BB[n]=kaku(JL[n],**{n.split('#')[1]:1.})
JL['sarung__kulit_tangan#x'],BB['sarung__kulit_tangan#x']=sarung_kulit(.0014,lengan=.030)
NM=lambda n:re.sub(r'#[^_]*(_k[ia])?','',re.sub(r'^bahu\d','bahu',n)); o,ob={},{}      # bagian sebahan menjadi satu jala
for n in JL: o.setdefault(NM(n),[]).append(JL[n][:3]); n in BB and ob.setdefault(NM(n),[]).append(BB[n])
JL,BB={k:sambung(L) if len(L)>1 else L[0] for k,L in o.items()},{k:np.concatenate(L) for k,L in ob.items()}; assert all(len(BB[n])==len(JL[n][0]) for n in BB)
sk,sa=siaga(26,10); NZ,NL=2.,10.
JX,BX=badan_terpisah(lambda c,l:(c[:,1]<-.17)&np.where(l,c[:,1]>-.730,np.abs(c[:,0])<.24))
HT=dict(kabuto_tali=(1,[0,-.12,.02],0,1),kabuto_visor=(2,[0,0,.16],0,1),kabuto_tempurung=(3,[0,.14,0],0,1),kabuto_dalam=(4,[0,.02,0],0,1))
q=np.load(SINI+'luar_atas.npz'); lo_,h_=q['lo'],float(q['h']); Fb=np.minimum(q['bdn'],.2)-.040; _bk.at=lambda p:sampel(Fb,lo_,h_,p)
# pedang panjang tegak condong ke luar, mata bilah ke depan
GP=rancang(.0150,'pedang'); GT=np.array([-.455,-.545,.250]); AR=u_(np.array([-.17,.93,.27])); MT=np.array([-.45,0,.9]); MT=u_(MT-AR*(MT@AR)); RT_=np.stack([MT,AR,np.cross(MT,AR)],1); JKA,PKA=pegang_kanan(GT,AR,GP,NZ,NL,sa,mata=MT)
for n,m in PDG.items(): JL[n]=(m[0]@RT_.T+GT,m[1]@RT_.T,m[2])
pt=cKDTree(np.concatenate([titik_permukaan(JL[n][0],JL[n][2],.003) for n in PDG]))
KS=sa; dk=lambda A_,B_,s: None
for nm,ps in(('siaga',{**sk,**sa}),('akhir',{**sk,**PKA})):
    g={n:posekan(n,JL[n],ps,BB[n])[0] if n in BB else JL[n][0] for n in JL if n.endswith(('__baja','__emas'))}; T_=cKDTree(np.concatenate([titik_permukaan(g[n],JL[n][2],.004) for n in('dada__baja','punggung__baja','paha__baja','dada__emas')]))
    for n in('lenganatas__baja','lengan__baja','sarung__baja'): 
        d=T_.query(g[n])[0]; [print(' ',nm,n,'kiri' if s>0 else 'kanan','ke badan mm',round(d[g[n][:,0]*s>0].min()*1000,1)) for s in(1,-1)]
    if nm=='akhir':
        for n in('dada__baja','paha__baja','lengan__baja','sarung__baja','sarung__emas','kabuto_tempurung__baja','bahu__baja'): print('  pedang ke',n,'mm',round(pt.query(titik_permukaan(g[n],JL[n][2],.004))[0].min()*1000,1))
print({g_:sum(len(m[2]) for n,m in JL.items() if n.startswith(g_+'_')) for g_ in sorted({n.split('__')[0].split('_')[0] for n in JL})},sum(len(m[2]) for m in JL.values()))
for n in list(JL): JL[n]=tuple(JL[n][:3])
if 'cepat' in sys.argv: sys.exit()
ekspor('gotik',JL|JX,BB|BX,HT,[JKA,[{'t':NZ+.1,'pose':{n:I3 for n in sk}},{'t':NZ+.7,'pose':sk}]],{},batas=290000)
