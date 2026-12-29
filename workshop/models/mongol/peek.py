# lihat cepat: python3 peek.py  -> paket mongol sementara dari jala yang sudah ada
import sys; sys.path[:0]=['/home/claude/zirah/bengkel','/home/claude/zirah/bengkel/mongol']; from modelkit import *; from materials import BAHAN
D_='/home/claude/zirah/bengkel/mongol/'; K=np.load(D_+'kain.npy',allow_pickle=True).item(); U=['celana','baju','gutul','deel','selempang']
Z,X_=np.load(D_+'kaku_a.npy',allow_pickle=True); K.update(Z); U+=['zirah','bahu_ki','bahu_ka','sabuk','helm']
import os
Zb,BK,dt=np.load(D_+'kaku_b.npy',allow_pickle=True); K.update({n:m for n,m in Zb.items()}); U+=['pedang','sarung','gantungan','wadah','busur','tabung','panah','lidah_wadah','lidah_tabung']
tr=lambda R,T:[{'t':0,'q':quat(R),'p':[round(float(x),5) for x in T]}]
BD={'pedang':tr(dt['RS'],dt['TS']),'sarung':tr(dt['RS'],dt['TS']),'busur':tr(dt['RB'],dt['TB']),'panah':tr(dt['RA'],dt['TA'])}
for g_,R,T in(('wadah',dt['R1'],dt['T1']),('tabung',dt['R2'],dt['T2'])): BD[g_]=tr(R,T)
K.update(np.load(D_+'topi.npy',allow_pickle=True).item()); U.insert(9,'topi')
if os.path.exists(D_+'tirai.npy'): K.update(np.load(D_+'tirai.npy',allow_pickle=True).item())
HT={n.split('__')[0]:(1,[0,.1,0],0,1) for n in K if n.startswith('kabuto')}
ekspor('mongol',K,{'baju':'lengan','deel':'lengan','bahu_ki':'lengan_ki','bahu_ka':'lengan_ka'},HT,[],BD)
L=dict(nama='x',petak=0,teks='x',kenapa='x',tombol='x',keyakinan='terbukti')
json.dump(dict(id='mongol',nama='M',tahun=1300,tempat='x',peta=dict(w='mongol',x='x'),pembuka='x',urut=U,datang={u:[0,0,.2,1] for u in U},sembunyi={'baju':[3.05,99],'selempang':[6,99]},ruang=[[0,.45,.2]],langkah=[L]*len(U),bongkar=[],bagian=[],sumber=[],inventaris=[],bahan=BAHAN),open('/home/claude/zirah/page/armours/mongol/armour.json','w'))
