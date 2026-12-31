# menyatukan semua bagian, menaruh kilij di tangan kanan, menyusun gerak, menulis model.json
from toolkit import *
import modelkit as _bk
JL={}
for f in('kain.npy','pelat.npy','kaki.npy','kepala.npy','bawaan.npy'): JL|=muat(f)
PDG=muat('pedang.npy'); BB={}
for n in JL:
    if n.startswith(('jubah','baju')): BB[n]=bagi_badan(JL[n],seperti_kulit(JL[n]))
    elif n.startswith('lenganr'): BB[n]=seperti_kulit(JL[n])
LG=muat('lengan.npy')      # pelat kaku ikut lengan bawah; lidah rantai beralih ke tangan di pergelangan
for n in sorted({n.split('#')[0] for n in LG}):
    M_=[];B_=[]
    for sd,sg in(('ki',1),('ka',-1)):
        m=LG[n+'#'+sd]; v=np.asarray(m[0]); ct=np.array([sg,1,1.]); fa=u_((P['hand']-P['elbow'])*ct); t=np.clip(((v-P['elbow']*ct)@fa-.247)/.045,0,1) if n.endswith(('__rantai','__besi')) else np.zeros(len(v)); t=t*t*(3-2*t); B=np.zeros((len(v),nb)); B[:,ix['hasta_'+sd]]=1-t; B[:,ix['tangan_'+sd]]=t; M_.append(m); B_.append(B)
    JL[n]=sambung(M_); BB[n]=np.concatenate(B_)
sk,sa=siaga(18,8); NZ,NL=3.,9.
JX,BX=badan_terpisah(); f1=u_(P['elbow']-P['shoulder']); L1=np.linalg.norm(P['elbow']-P['shoulder'])
def pisah(n,baru,pilih):      # segitiga yang tertutup baju rantai menjadi grup sendiri supaya bisa disembunyikan
    m,b=JL.pop(n),BB.pop(n); f=np.asarray(m[2]); c=np.asarray(m[0])[f].mean(1); s1=((c*np.stack([np.sign(c[:,0]),1+0*c[:,0],1+0*c[:,0]],1)-P['shoulder'])@f1)/L1; k=pilih(c,s1)
    for nm,kk in((baru,k),(n,~k)):
        if kk.any(): u,g=np.unique(f[kk],return_inverse=True); JL[nm]=(np.asarray(m[0])[u],np.asarray(m[1])[u],g.reshape(-1,3)); BB[nm]=b[u]
tutup=lambda c,s1:(c[:,1]<-.20)&~((np.abs(c[:,0])<.050)&(c[:,2]>0))&~((np.abs(c[:,0])>.19)&(s1>.62))&(c[:,1]>-.77)
pisah('jubah__wol_jubah','jubahdalam__wol_jubah',tutup)
HT=dict(kabuto_tirai=(1,[0,-.20,-.02],0,1),kabuto_hidung=(2,[0,.05,.16],0,1),kabuto_rumah=(3,[0,.02,.11],0,1),kabuto_puncak=(4,[0,.12,0],0,1),kabuto_kubah=(5,[0,.13,0],0,1),kabuto_dalam=(6,[0,0,0],0,1))
q=np.load(SINI+'luar_atas.npz'); lo_,h_=q['lo'],float(q['h']); Fb=np.minimum(q['bz'],.2); _bk.at=lambda p:sampel(Fb,lo_,h_,p)
# kilij di tangan kanan: tegak condong ke luar, mata bilah ke depan
GP=rancang(.0112,'kilij'); GT=np.array([-.375,-.520,.250]); AR=u_(np.array([-.22,.93,.28])); JKA,PKA=pegang_kanan(GT,AR,GP,NZ,NL,sa,mata=u_(np.array([-.25,0,1.])-AR*(AR@np.array([-.25,0,1.]))))
MT=np.array([-.25,0,1.]); MT=u_(MT-AR*(MT@AR)); RT_=np.stack([MT,AR,np.cross(MT,AR)],1)
for n,m in PDG.items(): JL[n]=(m[0]@RT_.T+GT,m[1]@RT_.T,m[2])
pt=cKDTree(np.concatenate([titik_permukaan(JL[n][0],JL[n][2],.003) for n in PDG]))
for n in('kolluk__pelat_kaki','kolluk__rantai','jubah__wol_jubah','baju__rantai','lenganr__rantai'): p=posekan(n,JL[n],PKA,BB[n])[0]; print('  kilij ke',n,round(pt.query(p[p[:,0]<0])[0].min()*1000,1),'mm')
JKI=[{'t':NZ+.1,'pose':{n:I3 for n in sk}},{'t':NZ+.7,'pose':sk}]
KS=cKDTree(np.concatenate([titik_permukaan(m[0],m[2],.004) for n,m in JL.items() if n.startswith(('sarung','sabuk'))]))
for n in('kolluk__pelat_kaki','kolluk__rantai'): p=posekan(n,JL[n],sk,BB[n])[0]; print('  sarung ke',n,round(KS.query(p[p[:,0]>0])[0].min()*1000,1),'mm')
p=posekan('tangan',MANEKIN['tangan'],sk,BOBOT_M['tangan'])[0]; print('  sarung ke tangan',round(KS.query(p[p[:,0]>0])[0].min()*1000,1),'mm')
# rok rantai terhadap pelat paha: titik pelat yang berada di luar rantai
R_=JL['baju__rantai']; k=np.asarray(R_[0])[:,1]<-.76; tr=cKDTree(np.asarray(R_[0])[k]); nr=np.asarray(R_[1])[k]
for n in('dizcek__pelat_polos','dizcek__rantai','celana__wol_celana'): v=np.asarray(JL[n][0]); v=v[(v[:,1]<-.80)&(v[:,1]>-.915)]; d,i=tr.query(v); r=np.linalg.norm((v-[0,0,-.03])*[1,0,1],axis=1)-np.linalg.norm((tr.data[i]-[0,0,-.03])*[1,0,1],axis=1); print('  ',n,'keluar rok mm',round(r[d<.03].max()*1000,1) if (d<.03).any() else '-')
print({g_:sum(len(m[2]) for n,m in JL.items() if n.startswith(g_)) for g_ in sorted({n.split('__')[0].split('_')[0] for n in JL})},sum(len(m[2]) for m in JL.values()))
UV=('__pelat','__pelat_kaki','__lutut','__kubah')
for n in list(JL):
    if not n.endswith(UV): JL[n]=tuple(JL[n][:3])
if 'cepat' in sys.argv: sys.exit()
ekspor('usmani',JL|JX,BB|BX,HT,[JKA,JKI],{},batas=290000)
