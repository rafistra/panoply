# rok wol selutut berkelim lidah runcing, ikat pinggang, dan mantel kulit berbintik -> kain.npy
from toolkit import *
n=26; lid=lambda a:.085*np.abs(((a/(2*pi)*n)%1)-.5)*2*.9
rok_lilit('rok','wol_rok',-.600,-1.120,mekar=.040,gelombang=.0040,kali=13,rapat=.0070,tebal=.0060,segitiga=12000,lipit=n,tepi_bawah=lid)
mantel('mantel','kulit_mantel',tepi='kulit_lis')
o=simpan_kain(); K=Kaku()
P_,N_,a=garis_kelim(-.612,150); P_=N.gaussian_filter1d(P_,2,axis=0,mode='wrap'); sabuk(K,'rok__wol_pita',P_+N_*.0010,N_,.050,.0050)
for dy in(-.021,0,.021): K.pipa('rok__wol_pita',P_+N_*.0062+[0,dy,0],.0036,True,ns=6)
p,nn=titik_mantel(.074,-.165,-1.285,turun=.066); print('bintik',len(p)); paku(K,'mantel__tembaga_bintik',p,nn,.0165,.0034)
# jepit tembaga di pangkal leher
q=np.load(SINI+'mantel.npz'); z=np.linspace(.0,.22,300); v=sampel(q['f'],q['lo'],float(q['h']),np.stack([0*z,0*z-.172,z],1)); z0=float(z[np.nonzero(v<0)[0].max()]); paku(K,'mantel__tembaga',np.array([[0,-.172,z0+.0005]]),[0,-.1,1.],.0210,.0050); K.pipa('mantel__tembaga',np.array([[-.048,-.168,z0-.003],[-.02,-.171,z0+.0065],[.02,-.173,z0+.0065],[.048,-.176,z0-.003]]),.0028,ns=7)
for nm,m in K.hasil().items(): o[nm]=sambung([o[nm][:3],m[:3]]) if nm in o else m[:3]
simpan('kain.npy',o); jumlah(o)
