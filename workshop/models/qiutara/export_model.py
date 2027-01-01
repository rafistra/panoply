# menyatukan semua bagian, menaruh tombak di tangan kanan, menyusun gerak, menulis model.json
from toolkit import *
JL={}
for f in('kain.npy','zirah.npy','rok.npy','bahu.npy','kepala.npy','bawaan.npy'): JL|=muat(f)
TB=muat('tombak.npy'); BB={}
for n in JL:
    if n.startswith('jubah'): BB[n]=bagi_badan(JL[n],seperti_kulit(JL[n]))
    if n.startswith('bahu'): BB[n]=bobot_bahu(JL[n][0])
    if n.startswith('bahu__pelat'): BB[n]=per_potong(JL[n],BB[n])
sk,sa=siaga(13,7); NZ,NL=3.,9.
JX,BX=badan_terpisah(lambda c,l:(c[:,1]<-.20)&(c[:,1]>-1.00)&(l&(c[:,1]>-.700)|~l&(np.abs(c[:,0])<.26)))
def pisah(n,baru,pilih):      # kain yang tertutup zirah menjadi grup sendiri supaya bisa disembunyikan
    m,b=JL.pop(n),BB.pop(n,None); f=np.asarray(m[2]); c=np.asarray(m[0])[f].mean(1); f1=u_(P['elbow']-P['shoulder']); u=c*np.stack([np.sign(c[:,0]),1+0*c[:,0],1+0*c[:,0]],1)-P['shoulder']; s1=np.linalg.norm(u-np.outer(np.maximum(u@f1,0),f1),axis=1); k=pilih(c,s1)
    for nm,kk in((baru,k),(n,~k)):
        u,g=np.unique(f[kk],return_inverse=True); JL[nm]=(np.asarray(m[0])[u],np.asarray(m[1])[u],g.reshape(-1,3))
        if b is not None: BB[nm]=b[u]
pisah('jubah__kain_jubah','jubahdalam__kain_jubah',lambda c,s1:(c[:,1]>-.58)&((c[:,1]<-.24)&(np.abs(c[:,0])<.170)&(s1>.090)|(c[:,1]<-.190)&(np.abs(c[:,0])<.120)))
turun=[0,-.16,-.05]; HT=dict(kabuto_telinga=(1,[0,-.13,.06],0,1),kabuto_tali=(1,[0,-.13,.06],0,1),kabuto_tirai=(2,turun,0,1),kabuto_dahi=(3,[0,-.02,.13],0,1),kabuto_jambul=(4,[0,.15,0],0,1),kabuto_tabung=(4,[0,.15,0],0,1),kabuto_mangkuk=(5,[0,.09,0],0,1),kabuto_dalam=(6,[0,-.02,0],0,1))
XT,ZT=-.352,.205; TT=np.array([XT,info['lantai']+.0005,ZT]); GP=rancang(.0146,'tombak'); JKA,PKA=pegang_kanan([XT,-.470,ZT],[0,1,0],GP,NZ,NL,sa)
for n,m in TB.items(): JL[n]=(m[0]+TT,)+tuple(m[1:])
JKI=[{'t':NZ+.1,'pose':{n:I3 for n in sk}},{'t':NZ+.7,'pose':sk}]
def cek(nm,PS,s):      # jarak bagian yang bergerak ke zirah badan dan rok
    z=cKDTree(np.concatenate([titik_permukaan(m[0],m[2],.005) for n,m in JL.items() if n.startswith(('zirah__pelat','rok__','sabuk','pedang','tabung'))]))
    for n in('bahu__tepi_merah','jubah__kain_jubah'): p=posekan(n,JL[n],PS,BB[n])[0]; p=p[(p[:,0]*s>.19)&(p[:,1]>-.62)]; print('  ',nm,n,'mm',round(z.query(p)[0].min()*1000,1))
    t=cKDTree(np.concatenate([titik_permukaan(JL[n][0],JL[n][2],.004) for n in TB])); print('   tombak ke',{n:round(t.query(JL[n][0])[0].min()*1000,1) for n in JL if n.startswith(('rok','sabuk','sepatu','kabuto','bahu'))and t.query(JL[n][0])[0].min()<.02})
np.save(SINI+'lengan_pegang.npy',np.concatenate([posekan(n,JL[n],PKA,BB[n])[0] for n in('bahu__tepi_merah','jubah__kain_jubah')]).astype(F4))      # dibaca carry.py supaya tabung panah tidak menyentuh siku
cek('kanan',PKA,-1); cek('kiri',sk,1)
print({g_:sum(len(m[2]) for n,m in JL.items() if n.startswith(g_+'_')) for g_ in sorted({n.split('__')[0].split('_')[0] for n in JL})},sum(len(m[2]) for m in JL.values()))
ekspor('qiutara',JL|JX,BB|BX,HT,[JKA,JKI],{},batas=290000)
