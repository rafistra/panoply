# tunik selutut berlengan pendek dengan lis bermotif, celana ketat tidak ada; bot pendek bertali -> kain.npy, kaki.npy, luar_*.npz
from toolkit import *
jubah('tunik','wol_tunik',kelim=-1.065,kerah='bulat',bahan_kerah='wol_lis',mekar=.026,gelombang=.0110,pita=.018,longgar=.002,pendek=.050,kelim_pita=.040,segitiga=10500,lengan=lambda s,a,no:.0060+.0018*(1+np.sin(a*5+1.3*no)))
bot('bot','kulit_bot',atas=-1.375,lis='lis_bot',sol='sol',tebal_sol=.0058,longgar=.0026,celana_masuk=False,segitiga=6000)
o=simpan_kain(); K=Kaku()
P_,N_,a=garis_kelim(-1.060,130); rumbai(K,'tunik__wol_lis',P_+[0,-.004,0],N_,.022,r=.0024)
for y in(-1.020,-1.027): P_,N_,_=garis_kelim(y,120); tepi_pipa(K,'tunik__wol_kuning',P_+N_*.0030,.0016)
# tali bot: tiga lilitan di pergelangan dan simpul di depan
q=np.load(SINI+'luar_kaki.npz'); KB=Kulit(np.minimum(q['sp'],.2),q['lo'],float(q['h'])); ax=J['ankle']; kn=J['knee']
def keliling(y,n=40): c=np.interp(y,[-1.573,-1.139],[ax[0],kn[0]]); cz=np.interp(y,[-1.573,-1.139],[ax[2],kn[2]]); a=np.linspace(0,2*pi,n+1)[:-1]; t=np.linspace(.14,0,90); p=np.array([c,y,cz])+t[:,None,None]*np.stack([np.sin(a),0*a,np.cos(a)],1); v=np.stack([KB.at(r) for r in p]); i=np.argmax(v<=0,0); return p[i,np.arange(n)]
for y in(-1.400,-1.418,-1.470,-1.488): c=KB.tempel(keliling(y),.0022,3); tepi_pipa(K,'bot__tali_bot',c,.0026,halus=.8)
c=KB.tempel(keliling(-1.409),.004,2); p=c[0]
for sg in(1,-1): K.pipa('bot__tali_bot',KB.tempel(np.array([p,p+[sg*.010,-.004,.004],p+[sg*.018,-.020,.002],p+[sg*.014,-.040,0]]),.0030,2),.0022,ns=6)
K.bola('bot__tali_bot',p+[0,0,.002],.0052,(1,1,.8),0)
H={n:sambung([m[:3],tuple(cermin([m[:3]])[0])]) if n.startswith('bot') else m[:3] for n,m in K.hasil().items()}
for n,m in H.items(): o[n]=sambung([o[n][:3],m]) if n in o else m
simpan('kain.npy',o); jumlah(o)
