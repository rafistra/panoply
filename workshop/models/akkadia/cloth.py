# rok lilit dengan belahan di depan kanan, selempang berumbai dari bahu kiri ke pinggul kanan -> kain.npy
from toolkit import *
belah=lambda a,Y,X,Z:np.where(Z>-.02,(.006+.085*np.clip((-.78-Y)/.30,0,1)**1.3-np.abs(X+.055))*.8,-.2)
rok_lilit('rok','wol_rok',-.600,-1.075,mekar=.030,gelombang=.0035,kali=15,rapat=.0065,tebal=.0055,segitiga=11000,lipit=30,belah=belah,tepi_bawah=lambda a:.030*np.exp(-((a+.25)/.5)**2))
LB=.150; n2=selempang('selempang','wol_selempang',(.105,-.165),(-.135,-.590),lebar=LB,potong=-.616)
o=simpan_kain(); K=Kaku(); P_,N_,a=garis_kelim(-.612,150); P_=N.gaussian_filter1d(P_,2,axis=0,mode='wrap'); sabuk(K,'rok__wol_lis',P_+N_*.0010,N_,.040,.0045)
for dy in(-.017,.017): K.pipa('rok__wol_lis',P_+N_*.0052+[0,dy,0],.0030,True,ns=6)
# rumbai kelim rok: hanya di tempat kainnya ada
q=np.load(SINI+'luar_atas.npz'); P_,N_,a=garis_kelim(-1.040,340); a=np.angle(np.exp(1j*a)); y=-1.075+.030*np.exp(-((a+.25)/.5)**2)+.004; ada=~((P_[:,2]>-.02)&(np.abs(P_[:,0]+.055)<.006+.085*np.clip((-.78-y)/.30,0,1)**1.3+.004)); P_[:,1]=y; rumbai(K,'rok__wol_lis',P_[ada]-N_[ada]*.0015,N_[ada],.042,r=.0017,acak=.08)
rumbai_selempang(K,'selempang__wol_lis',LB,n2); [rumbai_selempang(K,'selempang__wol_lis',LB+.004,n2,panjang=0,r=.0036,tepi=e,bawah=-.606) for e in(1,-1)]
for nm,m in K.hasil().items(): o[nm]=sambung([o[nm][:3],m[:3]]) if nm in o else m[:3]
simpan('kain.npy',o); jumlah(o)
