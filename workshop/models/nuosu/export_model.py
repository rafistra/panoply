# menyatukan semua bagian, menaruh tombak di tangan kanan, menyusun gerak, menulis model.json
from toolkit import *
JL={}
for f in('kain.npy','zirah.npy','lengan.npy','bawaan.npy','kepala.npy'): JL|=muat(f)
TB=muat('tombak.npy'); BB={}
for n in JL:
    if n.startswith('baju'): BB[n]=bagi_badan(JL[n],seperti_kulit(JL[n]))
    if n.startswith('lengan'): BB[n]=None
sk,sa=siaga(17,9); NZ,NL=4.,8.
# pelindung lengan menempel kaku pada lengan bawah kiri
acuan=BOBOT_M['tangan']; print('bobot',acuan.shape,[x for x in ix])
for n in [x for x in BB if x.startswith('lengan')]: w=np.zeros((len(JL[n][0]),acuan.shape[1])); w[:,ix['siku_ki']]=1; BB[n]=w
JX,BX=badan_terpisah(lambda c,l:(c[:,1]<-.245)&(c[:,1]>-1.45)&(l&(c[:,1]>-.430)|~l&(np.abs(c[:,0])<.30)))
def pisah(n,baru,pilih):      # kain yang tertutup zirah menjadi grup sendiri supaya bisa disembunyikan
    m,b=JL.pop(n),BB.pop(n,None); f=np.asarray(m[2]); c=np.asarray(m[0])[f].mean(1); f1=u_(P['elbow']-P['shoulder']); u=c*np.stack([np.sign(c[:,0]),1+0*c[:,0],1+0*c[:,0]],1)-P['shoulder']; s1=np.linalg.norm(u-np.outer(np.maximum(u@f1,0),f1),axis=1); k=pilih(c,s1)
    for nm,kk in((baru,k),(n,~k)):
        u,g=np.unique(f[kk],return_inverse=True); JL[nm]=(np.asarray(m[0])[u],np.asarray(m[1])[u],g.reshape(-1,3))
        if b is not None: BB[nm]=b[u]
pisah('baju__kain_baju','bajudalam__kain_baju',lambda c,s1:(c[:,1]>-.70)&(c[:,1]<-.40)&(np.abs(c[:,0])<.160)&(s1>.095))
HT=dict(kabuto_tanduk=(1,[0,.13,.09],0,1),kabuto_lilitan=(2,[0,.06,0],0,1),kabuto_dalam=(3,[0,-.02,0],0,1),kabuto_anting=(4,[.07,-.03,0],0,1))
XT,ZT=-.340,.170; TT=np.array([XT,info['lantai']+.0005,ZT]); GP=rancang(.0146,'tombak'); JKA,PKA=pegang_kanan([XT,-.480,ZT],[0,1,0],GP,NZ,NL,sa)
for n,m in TB.items(): JL[n]=(m[0]+TT,)+tuple(m[1:])
JKI=[{'t':NZ+.1,'pose':{n:I3 for n in sk}},{'t':NZ+.7,'pose':sk}]
z=cKDTree(np.concatenate([titik_permukaan(m[0],m[2],.005) for n,m in JL.items() if n.startswith(('zirah__','selendang','pedang'))]))
for s,PS,nm in((-1,PKA,'kanan'),(1,sk,'kiri')):
    for n in[x for x in BB if x.startswith(('baju__','lengan'))]:
        p=posekan(n,JL[n],PS,BB[n])[0]; p=p[(p[:,0]*s>.19)&(p[:,1]>-.9)]
        if len(p): print('  ',nm,n,'mm',round(z.query(p)[0].min()*1000,1))
    p=posekan('tangan',MANEKIN['tangan'],PS,BOBOT_M['tangan'])[0]; p=p[p[:,0]*s>.1]; print('  ',nm,'tangan mm',round(z.query(p)[0].min()*1000,1))
t=cKDTree(np.concatenate([titik_permukaan(JL[n][0],JL[n][2],.004) for n in TB])); print('   tombak ke',{n:round(t.query(JL[n][0])[0].min()*1000,1) for n in JL if n not in TB and not n.startswith('baju__') and t.query(JL[n][0])[0].min()<.02})
p=posekan('baju__kain_baju',JL['baju__kain_baju'],PKA,BB['baju__kain_baju'])[0]; print('   tombak ke lengan baju',round(t.query(p)[0].min()*1000,1))
print({g_:sum(len(m[2]) for n,m in JL.items() if n.startswith(g_+'_')) for g_ in sorted({n.split('__')[0].split('_')[0] for n in JL})},sum(len(m[2]) for m in JL.values()))
ekspor('nuosu',JL|JX,BB|BX,HT,[JKA,JKI],{},batas=290000)
