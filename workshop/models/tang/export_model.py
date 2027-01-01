# menyatukan semua bagian, menaruh tombak di tangan kanan, menyusun gerak, menulis model.json
from toolkit import *
JL={}
for f in('kain.npy','zirah.npy','kerah.npy','rok.npy','bahu.npy','lengan.npy','kepala.npy','bawaan.npy'): JL|=muat(f)
TB=muat('tombak.npy'); BB={}; f1=u_(P['elbow']-P['shoulder'])
for n in JL:
    if n.startswith(('jubah','lenganluar','kolluk')): BB[n]=bagi_badan(JL[n],seperti_kulit(JL[n]))
    if n.startswith('bahu'):
        v=np.asarray(JL[n][0]); s=(v*np.where(v[:,:1]>0,1.,-1.)*[1,0,0]+v*[0,1,1]-P['shoulder'])@f1; w=.45+.55*ss((s+.06)/.12); B=np.zeros((len(v),nb)); B[:,0]=1-w; B[v[:,0]>0,ix['lengan_ki']]=w[v[:,0]>0]; B[v[:,0]<=0,ix['lengan_ka']]=w[v[:,0]<=0]; BB[n]=B
sk,sa=siaga(12,7); NZ,NL=4.,10.
JX,BX=badan_terpisah(lambda c,l:(c[:,1]<-.20)&(c[:,1]>-1.30)&(l&(c[:,1]>-.700)|~l&(np.abs(c[:,0])<.26)))
def pisah(n,baru,pilih):      # kain yang tertutup zirah menjadi grup sendiri supaya bisa disembunyikan
    m,b=JL.pop(n),BB.pop(n,None); f=np.asarray(m[2]); c=np.asarray(m[0])[f].mean(1); u=c*np.stack([np.sign(c[:,0]),1+0*c[:,0],1+0*c[:,0]],1)-P['shoulder']; s1=np.linalg.norm(u-np.outer(np.maximum(u@f1,0),f1),axis=1); k=pilih(c,s1)
    for nm,kk in((baru,k),(n,~k)):
        u,g=np.unique(f[kk],return_inverse=True); JL[nm]=(np.asarray(m[0])[u],np.asarray(m[1])[u],g.reshape(-1,3))
        if b is not None: BB[nm]=b[u]
pisah('jubah__kain_jubah','jubahdalam__kain_jubah',lambda c,s1:(c[:,1]>-.66)&((c[:,1]<-.24)&(np.abs(c[:,0])<.185)&(s1>.085)|(c[:,1]<-.172)&(np.abs(c[:,0])<.135)))
pisah('jubah__kain_jubah','jubahbawah__kain_jubah',lambda c,s1:c[:,1]<-.66)
HT=dict(kabuto_tirai=(1,[0,-.17,-.05],0,1),kabuto_dahi=(2,[0,-.05,.12],0,1),kabuto_kubah=(3,[0,.12,0],0,1),kabuto_pita=(4,[0,.035,0],0,1),kabuto_dalam=(5,[0,-.02,0],0,1))
XT,ZT=-.352,.205; TT=np.array([XT,info['lantai']+.0005,ZT]); GP=rancang(.0136,'tombak'); JKA,PKA=pegang_kanan([XT,-.470,ZT],[0,1,0],GP,NZ,NL,sa)
for n,m in TB.items(): JL[n]=(m[0]+TT,)+tuple(m[1:])
JKI=[{'t':NZ+.1,'pose':{n:I3 for n in sk}},{'t':NZ+.7,'pose':sk}]
def cek(nm,PS,s):      # jarak bagian yang bergerak ke zirah badan dan rok
    z=cKDTree(np.concatenate([titik_permukaan(m[0],m[2],.005) for n,m in JL.items() if n.startswith(('zirah','rok__','sabuk','hengdao'))]))
    for n in('bahu__kulit_binatang','lenganluar__kain_hijau','kolluk__kulit_lengan'): p=posekan(n,JL[n],PS,BB[n])[0]; p=p[p[:,0]*s>.17]; print('  ',nm,n,'mm',round(z.query(p)[0].min()*1000,1))
    t=cKDTree(np.concatenate([titik_permukaan(JL[n][0],JL[n][2],.004) for n in TB])); print('   tombak ke',{n:round(t.query(JL[n][0])[0].min()*1000,1) for n in JL if n.startswith(('rok','sabuk','sepatu'))and t.query(JL[n][0])[0].min()<.02})
cek('kanan',PKA,-1); cek('kiri',sk,1)
print({g_:sum(len(m[2]) for n,m in JL.items() if n.startswith(g_+'_')) for g_ in sorted({n.split('__')[0].split('_')[0] for n in JL})},sum(len(m[2]) for m in JL.values()))
ekspor('tang',JL|JX,BB|BX,HT,[JKA,JKI],{},batas=290000)
