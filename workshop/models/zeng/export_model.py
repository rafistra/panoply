# menyatukan semua bagian, menaruh perisai di tangan kiri dan ji di tangan kanan, menyusun gerak, menulis model.json
from toolkit import *
import modelkit as _bk
JL={}
for f in('kain.npy','zirah.npy','rok.npy','lengan.npy','bawaan.npy','kepala.npy'): JL|=muat(f)
PRS,TB=muat('perisai.npy'),muat('ji.npy'); BB={}
for n in JL:
    if n.startswith('jubah'): BB[n]=bagi_badan(JL[n],seperti_kulit(JL[n]))
    if n.startswith('lengan__'): BB[n]=bobot_lengan(JL[n][0]); BB[n]=BB[n] if 'dalam' in n else per_potong(JL[n],BB[n])
m=JL['lengan__kulit_lak']; v=np.asarray(m[0]); t_=cKDTree(v); BB['lengan__pita_merah']=per_potong(JL['lengan__pita_merah'],BB['lengan__kulit_lak'][t_.query(JL['lengan__pita_merah'][0])[1]])      # pita ikut keping di bawahnya
sk,sa=siaga(15,8); NZ,NS,NL=3.,8.,9.
JX,BX=badan_terpisah(lambda c,l:(c[:,1]<-.20)&(c[:,1]>-1.13)&(l&(c[:,1]>-.700)|~l&(np.abs(c[:,0])<.26)))
def pisah(n,baru,pilih):      # kain yang tertutup zirah menjadi grup sendiri supaya bisa disembunyikan
    m,b=JL.pop(n),BB.pop(n,None); f=np.asarray(m[2]); c=np.asarray(m[0])[f].mean(1); f1=u_(P['elbow']-P['shoulder']); u=c*np.stack([np.sign(c[:,0]),1+0*c[:,0],1+0*c[:,0]],1)-P['shoulder']; s1=np.linalg.norm(u-np.outer(np.maximum(u@f1,0),f1),axis=1); k=pilih(c,s1)
    for nm,kk in((baru,k),(n,~k)):
        u,g=np.unique(f[kk],return_inverse=True); JL[nm]=(np.asarray(m[0])[u],np.asarray(m[1])[u],g.reshape(-1,3))
        if b is not None: BB[nm]=b[u]
pisah('jubah__kain_jubah','jubahdalam__kain_jubah',lambda c,s1:(c[:,1]>-.57)&((c[:,1]<-.24)&(np.abs(c[:,0])<.170)&(s1>.090)|(c[:,1]<-.200)&(np.abs(c[:,0])<.110)))
HT=dict(kabuto_gantung=(1,[0,-.15,-.03],0,1),kabuto_tali=(1,[0,-.15,-.03],0,1),kabuto_kubah=(2,[0,.10,0],0,1),kabuto_dalam=(3,[0,-.02,0],0,1))
q=np.load(SINI+'luar_atas.npz'); lo_,h_=q['lo'],float(q['h']); Fb=np.minimum(q['bdn'],.2)-.014; _bk.at=lambda p:sampel(Fb,lo_,h_,p)
XT,ZT=-.360,.205; TT=np.array([XT,info['lantai']+.0005,ZT]); GP=rancang(.0142,'tombak'); JKA,PKA=pegang_kanan([XT,-.470,ZT],[0,1,0],GP,NZ,NL,sa)
for n,m in TB.items(): JL[n]=(m[0]+TT,)+tuple(m[1:])
# ---------- perisai dipegang di tengah ----------
GS=rancang(.0112,'pegangan perisai'); W_=lambda y:np.interp(y,[-.4625,-.34,-.06,.05,.16,.285,.33,.398,.415,.4625],[.275,.275,.262,.258,.262,.255,.190,.165,.100,.060]); zb=lambda x,y:.030*(1-(x/.275)**2)-.012*(y/.4625)**2
def masuk(L):
    x,y,z=L[:,0],L[:,1],L[:,2]; k=(np.abs(y)<.475)&(np.abs(x)<W_(y)+.012); mg=np.where((np.abs(x)<.014)&(np.abs(y)>.088),.020,.0015); return np.where(k&(z<.16),z-zb(x,y)+mg,-1)
brg=np.concatenate([titik_permukaan(m[0],m[2],.012) for n,m in JL.items() if n.startswith(('zirah__kulit_k','rok__kulit','pedang','sabuk','jubah__kain_jubah','kabuto_g'))]+[titik_permukaan(JX['manekin'][0],JX['manekin'][2],.02)]); brg=brg[(brg[:,1]>-1.5)&((np.abs(brg[:,0])<.19)|(brg[:,1]<-.56)|(brg[:,1]>-.2))]
def titik(KI): return np.concatenate([posekan(n,JL[n],KI,BB[n])[0][::5] for n in('lengan__kulit_lak','jubah__kain_jubah')]+[brg])
gps=[[x,y,z] for x in(.34,.38,.42,.46) for y in(-.44,-.50,-.56,-.62) for z in(.20,.26,.32)]
KI,Rm,Tm,El,gp,po=cari_pegangan(PRS,masuk,GS,titik,gps,[[0,1,0],[.08,1,0],[0,1,.10],[-.08,1,0]],[[.6,-1,-.6],[.4,-1,-.9],[1,-1,-.5]],[0,0,-.0300],(0,1,0),hadap=40,tegak=6.)
for n,m in PRS.items(): JL[n]=(m[0]@Rm.T+Tm,m[1]@Rm.T)+tuple(m[2:])
JKI=pegang_kiri(KI,El,gp,po,Rm[:,2],GS,NZ,NS,sk)
al=np.concatenate([JL[n][0] for n in PRS]); print('perisai y',al[:,1].min().round(3),al[:,1].max().round(3),'lantai',info['lantai'])
def cek(nm,PS,s):
    z=cKDTree(np.concatenate([titik_permukaan(m[0],m[2],.005) for n,m in JL.items() if n.startswith(('zirah__kulit_k','rok__','pedang'))]))
    for n in('lengan__kulit_lak','jubah__kain_jubah'): p=posekan(n,JL[n],PS,BB[n])[0]; p=p[(p[:,0]*s>.19)&(p[:,1]>-.9)&(p[:,1]<-.33)]; print('  ',nm,n,'mm',round(z.query(p)[0].min()*1000,1))
    t=cKDTree(np.concatenate([titik_permukaan(JL[n][0],JL[n][2],.004) for n in TB])); print('   ji ke',{n:round(t.query(JL[n][0])[0].min()*1000,1) for n in JL if n not in TB and t.query(JL[n][0])[0].min()<.02})
cek('kanan',PKA,-1); cek('kiri',KI,1); cek('siaga',sk,1)
print({g_:sum(len(m[2]) for n,m in JL.items() if n.startswith(g_+'_')) for g_ in sorted({n.split('__')[0].split('_')[0] for n in JL})},sum(len(m[2]) for m in JL.values()))
if 'cepat' in sys.argv: sys.exit()
ekspor('zeng',JL|JX,BB|BX,HT,[JKA,JKI],{},batas=290000)
