# rok pendek berpanel: pita mendatar dan tegak, empat ujung runcing berumbai -> kain.npy
from toolkit import *
SU=[0,pi/2,pi,3*pi/2]; puncak=lambda a:max_([np.exp(-(np.angle(np.exp(1j*(np.asarray(a)-s)))/.42)**2) for s in SU]); max_=lambda L:np.maximum.reduce(L); TB=lambda a:.058*(1-puncak(a)); BW=-.985
rok_lilit('rok','linen_rok',-.600,BW,mekar=.030,gelombang=.0015,kali=8,rapat=.0065,tebal=.0055,segitiga=10000,tepi_bawah=TB)
o=simpan_kain(); K=Kaku(); P_,N_,a=garis_kelim(-.612,150); P_=N.gaussian_filter1d(P_,2,axis=0,mode='wrap'); sabuk(K,'rok__wol_merah',P_+N_*.0010,N_,.046,.0045)
for dy in(-.019,.019): K.pipa('rok__wol_kuning',P_+N_*.0052+[0,dy,0],.0026,True,ns=6)
for y,nm,l in((-.752,'wol_biru',.020),(-.778,'wol_merah',.012),(-.880,'wol_biru',.020)): P_,N_,_=garis_kelim(y,150); P_=N.gaussian_filter1d(P_,1,axis=0,mode='wrap'); sabuk(K,'rok__'+nm,P_+N_*.0004,N_,l,.0016)
# pita tegak di tiap ujung runcing
ys=np.linspace(-.640,BW+.010,26); G=[garis_kelim(y,360) for y in ys]
for s in SU:
    i=int(round(s/(2*pi)*360))%360; P=np.array([g[0][i] for g in G]); M=np.array([g[1][i] for g in G]); P=N.gaussian_filter1d(P,1.5,axis=0,mode='nearest'); pita_di(K,'rok__wol_merah',P+M*.0020,M,.015,.0016,-.0010)
    for d in(-.0155,.0155): T=u_(np.cross(M,[0,1.,0])); K.pipa('rok__wol_kuning',P+T*d+M*.0030,.0016,ns=5)
# kelim: garis mengikuti ujung runcing
n=420; yy=np.linspace(BW-.002,BW+.066,18); G=[garis_kelim(y,n) for y in yy]; A=G[0][2]; yh=BW+TB(A); k=np.clip((yh-yy[0])/(yy[1]-yy[0]),0,len(yy)-1.001); j=k.astype(int); w=(k-j)[:,None]; gP=np.array([g[0] for g in G]); gN=np.array([g[1] for g in G]); I=np.arange(n); H=gP[j,I]*(1-w)+gP[j+1,I]*w; HN=gN[j,I]; K.pipa('rok__wol_merah',N.gaussian_filter1d(H-HN*.0024,1,axis=0,mode='wrap'),.0034,True,ns=6)
# rumbai besar di empat ujung
for s in SU:
    i=int(np.argmin(np.abs(np.angle(np.exp(1j*(A-s)))))); p=H[i]-HN[i]*.002; K.bola('rok__wol_kuning',p+[0,-.008,0],.0078,(1,1.1,1),1); g=np.random.default_rng(i)
    for q in range(14): b=q/14*2*pi; d=np.array([np.cos(b),0,np.sin(b)]); K.pipa('rok__wol_merah',np.array([p+[0,-.010,0]+d*.003,p+[0,-.030,0]+d*.0060,p+[0,-.058+g.normal(0,.002),0]+d*.0085]),.0019,ns=4)
for nm,m in K.hasil().items(): o[nm]=sambung([o[nm][:3],m[:3]]) if nm in o else m[:3]
simpan('kain.npy',o); jumlah(o)
