# dua baris lempeng tegak di perut, lengan dan kaki beruas -> zirah.npy, lengan.npy, kaki.npy
from toolkit import *
K=Kaku(); rng=np.random.default_rng(6); R=Rompi(jarak=.0050,leher=lambda z:-.128-.24*z,XB=.158,pinggang=.004)
YB=-.618; YA=-.408; SB=YB-R.YL; SA=YA-R.YL; hb=(SA-SB)/2; n=42; lw=14/n
CC=np.linspace(-3.5,3.5,110)
def keliling(s):
    A,B=R.F(0,CC,0*CC+s),R.F(1,CC,0*CC+s); nA,nB=R.N(0,CC,0*CC+s),R.N(1,CC,0*CC+s); b=np.linalg.norm(A[-1]-B[-1])<np.linalg.norm(A[-1]-B[0]); return np.vstack([A,B[::-1][1:-1]] if b else [A,B[1:-1]]),np.vstack([nA,nB[::-1][1:-1]] if b else [nA,nB[1:-1]])
# alas kulit dengan kelim di kedua tepi
for k in(0,1): relief_(K,'zirah__kulit_dalam',lambda c,s,k=k:R.F(k,c,s),lambda c,s,k=k:R.N(k,c,s),np.linspace(-3.5,3.5,60),np.linspace(SB-.006,SA+.006,10),.0004,.0024,uv=False,tepi=(1,1,0,0))
for s in(SB-.006,SA+.006): p,q=keliling(s); K.pipa('zirah__kulit_lis',p+q*.0018,.0034,True,ns=6)
for i in range(2):
    for k in(0,1): C=-3.5+lw*(np.arange(n//2)+.5); lamela(K,'zirah__lempeng',lambda c,s,k=k:R.F(k,c,s),lambda c,s,k=k:R.N(k,c,s),C,lw,0*C+SB+hb*(i+1)-.003,0*C+SB+hb*i+.003,dasar=.0032,ol=.10,A=.0026,V=.0002,cembung=.0034,teb=.0014,nu=4,nv=5,bulat=(.10,.10),rusuk=(1,1,1,1),rng=rng)
# tali kulit yang mengikat lempeng: dua garis di tiap baris
for i in range(2):
    for f in(.20,.80): p,q=keliling(SB+hb*(i+f)); K.pipa('zirah__tali_lempeng',p+q*.0066,.0017,True,ns=5)
# tali bahu kulit
KZ=Kulit(np.minimum(R.zr,.2),R.lo,R.h)
for sg in(1,-1): tali_bahu(K,'zirah__kulit_lis',R,KZ,sg*1.55,SA-.006,SA-.006,setengah=.013,o=.0020,teb=.0028)
o={nm:(m_ if 'lempeng' in nm and 'tali' not in nm else m_[:3]) for nm,m_ in K.hasil().items()}; simpan('zirah.npy',o); jumlah(o)
# lengan beruas: tiga belas bilah besi dari bahu ke pergelangan
K=Kaku(); B=Lengan(R,sudut=112,panjang=.640,mulai=.004); ruas_lengan(K,B,'lengan__besi_ruas',min(.585,B.panjang-.012),15,off=.0040,mekar=.0050,lis='lengan__besi_lis',paku_='lengan__perunggu')
for c in(-.55,.55): s=np.linspace(.01,.50,60); K.pipa('lengan__kulit_lis',B.F(0*s+c,s)+B.N(0*s+c,s)*.0016,.0022,ns=5)
o={nm:sambung([m_[:3],tuple(cermin([m_[:3]])[0])]) for nm,m_ in K.hasil().items()}; simpan('lengan.npy',o); jumlah(o)
# kaki beruas: sembilan belas gelang dari tengah paha ke mata kaki
K=Kaku(); KN=muat('kain.npy'); T=np.concatenate([titik_permukaan(KN['celana__wol_celana'][0],KN['celana__wol_celana'][2],.004),titik_permukaan(MANEKIN['manekin'][0],MANEKIN['manekin'][2],.005)]); ruas_kaki(K,'kaki__besi_ruas',T,-.915,-1.540,19,off=.0030,mekar=.0050,lis='kaki__besi_lis')
o={nm:sambung([m_[:3],tuple(cermin([m_[:3]])[0])]) for nm,m_ in K.hasil().items()}; simpan('kaki.npy',o); jumlah(o)
