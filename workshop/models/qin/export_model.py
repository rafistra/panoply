# menyatukan semua bagian, menaruh ji di tangan kanan, menyusun gerak, menulis model.json
from toolkit import *
from scipy.sparse.csgraph import connected_components as cc
JL={}
for f in('kain.npy','zirah.npy','bahu.npy','kepala.npy'): JL|=muat(f)
JI_=muat('ji.npy'); BB={}
def per_potong(m,B):      # tiap lempeng bergerak sebagai benda kaku
    _,g=np.unique(np.round(m[0],5),axis=0,return_inverse=True); g=g.ravel(); f=g[np.asarray(m[2])]; e=np.concatenate([f[:,[0,1]],f[:,[1,2]]]); k,l=cc(sp_.coo_matrix((np.ones(len(e)),e.T),(g.max()+1,)*2),False); l=l[g]; S=np.zeros((k,nb)); np.add.at(S,l,B); return (S/np.bincount(l)[:,None])[l]
f1=u_(P['elbow']-P['shoulder'])
for n in JL:
    if n.startswith('jubah'): BB[n]=bagi_badan(JL[n],seperti_kulit(JL[n]))
    if n.startswith('zirah'): BB[n]=kaku(JL[n])
    if n.startswith('bahu'):      # baris atas ikut badan sebagian, baris bawah ikut lengan atas
        v=np.asarray(JL[n][0]); s=(v*np.where(v[:,:1]>0,1.,-1.)*[1,0,0]+v*[0,1,1]-P['shoulder'])@f1; w=.45+.55*ss((s+.06)/.12); B=np.zeros((len(v),nb)); B[:,0]=1-w; B[v[:,0]>0,ix['lengan_ki']]=w[v[:,0]>0]; B[v[:,0]<=0,ix['lengan_ka']]=w[v[:,0]<=0]; BB[n]=B if 'merah' in n else per_potong(JL[n],B)
sk,sa=siaga(12,7); NZ,NL=4.,8.
JX,BX=badan_terpisah(lambda c,l:(c[:,1]<-.20)&(c[:,1]>-1.13)&(l&(c[:,1]>-.700)|~l&(np.abs(c[:,0])<.26)))
XT,ZT=-.365,.225; TT=np.array([XT,info['lantai']+.0005,ZT]); GP=rancang(.0142,'ji'); JKA,PKA=pegang_kanan([XT,-.445,ZT],[0,1,0],GP,NZ,NL,sa)
for n,m in JI_.items(): JL[n]=(m[0]+TT,)+tuple(m[1:])
JKI=[{'t':NZ+.1,'pose':{n:I3 for n in sk}},{'t':NZ+.7,'pose':sk}]
def cek(nm,PS,s):      # jarak pelindung bahu dan lengan baju ke zirah badan
    z=cKDTree(np.concatenate([titik_permukaan(m[0],m[2],.004) for n,m in JL.items() if n.startswith('zirah')]))
    for n in('bahu__pelat','jubah__kain_jubah'): p=posekan(n,JL[n],PS,BB[n])[0]; p=p[p[:,0]*s>.17]; print('  ',nm,n,'ke zirah mm',round(z.query(p)[0].min()*1000,1))
    q=np.load(SINI+'luar_zirah.npz'); p=posekan('jubah__kain_jubah',JL['jubah__kain_jubah'],PS,BB['jubah__kain_jubah'])[0]; b=posekan('bahu__pelat',JL['bahu__pelat'],PS,BB['bahu__pelat'])[0]; d=sampel(np.minimum(q['bz'],.2),q['lo'],float(q['h']),b); k=(np.abs(b[:,0])<.21)&(b[:,1]>-.43)&(b[:,0]*s>0); print('   bahu ke bidang badan mm',round(d[k].min()*1000,1) if k.any() else '-')
cek('kanan',PKA,-1); cek('kiri',sk,1)
print({g_:sum(len(m[2]) for n,m in JL.items() if n.startswith(g_)) for g_ in sorted({n.split('__')[0] for n in JL})},sum(len(m[2]) for m in JL.values()))
for n in list(JL):
    if not n.endswith('__pelat'): JL[n]=tuple(JL[n][:3])
ekspor('qin',JL|JX,BB|BX,{},[JKA,JKI],{},batas=290000)
