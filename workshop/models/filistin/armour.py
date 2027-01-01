# korslet berusuk dengan lis tepi dan ikatan samping -> zirah.npy
from toolkit import *
korslet('zirah','kulit_korslet',bawah=-.595,rusuk=.034,tinggi=.0058,miring=.38,longgar=.010)
o=simpan_kain('zirah.npy'); K=Kaku(); H=tepi_medan(K,'zirah__kulit_lis',.0046); print([ (len(c),c.mean(0).round(2)) for c in H])
q=np.load(SINI+'luar_zirah.npz'); KZ=Kulit(q['jk'],q['lo'],float(q['h']))
# punggung tulang dada: lajur tegak tempat rusuk bertemu
for z0 in(.3,-.3):
    y=np.linspace(-.268,-.586,40) if z0>0 else np.linspace(-.190,-.586,46); p=KZ.tempel(np.stack([0*y,y,0*y+z0*.45],1),.0036,8); p[:,2]=N.gaussian_filter1d((N.maximum_filter1d if z0>0 else N.minimum_filter1d)(p[:,2],7),3,mode='nearest'); p=N.gaussian_filter1d(p,2,axis=0,mode='nearest'); pita_di(K,'zirah__kulit_lis',p,u_(np.stack([0*y,-np.sign(z0)*np.gradient(p[:,2],p[:,1]),0*y+np.sign(z0)],1)),.011,.0090,-.0060)
    for i in range(3,len(p)-2,4): paku(K,'zirah__perunggu',p[i:i+1]+np.sign(z0)*np.array([0,0,.0026]),[0,0,np.sign(z0)],.0052,.0024)
for nm,m in K.hasil().items(): o[nm]=sambung([o[nm][:3],m[:3]]) if nm in o else m[:3]
simpan('zirah.npy',o); jumlah(o)
