# baju dalam wol sebetis berlengan sampai siku dan bot kulit berujung sedikit naik -> kain.npy, kaki.npy, luar_*.npz
from toolkit import *
jubah('tunik','wol_tunik',kelim=-1.270,kerah='bulat',bahan_kerah='wol_lis',mekar=.046,gelombang=.0130,pita=.016,longgar=.002,pendek=.150,segitiga=12500,lengan=lambda s,a,no:.0060+.0020*(1+np.sin(a*5+1.3*no)))
bot('bot','kulit_bot',atas=-1.395,lis='lis_bot',sol='sol',tebal_sol=.0058,longgar=.0022,celana_masuk=False,segitiga=6500,ujung_naik=.020)
o=simpan_kain(); K=Kaku()
P_,N_,a=garis_kelim(-1.258,160); tepi_pipa(K,'tunik__wol_lis',P_+N_*.0006,.0044); rumbai(K,'tunik__wol_lis',P_+[0,-.005,0],N_,.030,r=.0025)
for y in(-1.232,-1.216): P_,N_,_=garis_kelim(y,130); tepi_pipa(K,'tunik__wol_lis',P_+N_*.0006,.0024)
q=np.load(SINI+'luar_kaki.npz'); KB=Kulit(np.minimum(q['sp'],.2),q['lo'],float(q['h'])); ax=J['ankle']; w=np.linspace(0,2*pi,61)[:-1]
for y0 in(-1.500,-1.484): c=KB.tempel(np.stack([ax[0]+.060*np.cos(w),y0+.006*np.sin(w),ax[2]+.060*np.sin(w)],1),.0022,6); K.pipa('bot__tali_bot',N.gaussian_filter1d(c,1.2,axis=0,mode='wrap'),.0026,True,ns=6)
H={n:sambung([m[:3],tuple(cermin([m[:3]])[0])]) if n.startswith('bot') else m[:3] for n,m in K.hasil().items()}
for n,m in H.items(): o[n]=sambung([o[n][:3],m]) if n in o else m
simpan('kain.npy',o); jumlah(o)
