# tunik wol berlengan pendek dengan kelim berumbai, kaus kaki tinggi, dan sepatu bot bertali -> kain.npy, kaki.npy, luar_*.npz
from toolkit import *
jubah('tunik','wol_tunik',kelim=-1.045,kerah='bulat',bahan_kerah='wol_lis',mekar=.030,gelombang=.0130,pita=.016,longgar=.002,pendek=.055,segitiga=10500,lengan=lambda s,a,no:.0060+.0020*(1+np.sin(a*5+1.3*no)))
bot('bot','kulit_bot',atas=-1.235,lis='lis_bot',sol='sol',tebal_sol=.0058,longgar=.0020,celana_masuk=False,segitiga=7000)
with antre():      # kaus kaki rajut di dalam bot, sampai tepat di bawah lutut
    m=irisan(-1.30,-1.06); g=m.g; X,Y,dT=m.X,m.Y,m.dT; kk=g.S(np.minimum(g.tutup(dT,.030,.006,2,True),dT+.002),.004)-.0042; kain_(g,'kaus__wol_kaus',mx(kk,-(kk+.0050),Y+1.178,-1.262-Y),2200); kain_(g,'kaus__wol_lis',mx(kk-.0016,-(kk+.0056),np.abs(Y+1.184)-.0062),900)
o=simpan_kain(); K=Kaku()
# lis lebar dan rumbai di kelim tunik
P_,N_,a=garis_kelim(-1.036,150); tepi_pipa(K,'tunik__wol_lis',P_+N_*.0006,.0042); rumbai(K,'tunik__wol_lis',P_+[0,-.006,0],N_,.034,r=.0026)
P_,N_,_=garis_kelim(-1.012,120); tepi_pipa(K,'tunik__wol_lis',P_+N_*.0006,.0022)
# tali bot: bersilang di depan dari punggung kaki sampai tepi atas, diikat di bawah lutut
q=np.load(SINI+'luar_kaki.npz'); KB=Kulit(np.minimum(q['sp'],.2),q['lo'],float(q['h'])); ys=np.linspace(-1.545,-1.262,12); ax=J['ankle']; kn=J['knee']
def depan(y,x): c=np.interp(y,[-1.573,-1.139],[ax[0],kn[0]]); z=np.linspace(.22,-.05,140); p=np.stack([0*z+c+x,0*z+y,z],1); i=int(np.argmax(KB.at(p)<=0)); return p[i]
for sg in(1,-1):
    pt=np.array([depan(y,sg*(.017 if i%2 else -.017)) for i,y in enumerate(ys)]); c=KB.tempel(Cs(np.arange(12),pt)(np.linspace(0,11,100)),.0026); K.pipa('bot__tali_bot',N.gaussian_filter1d(c,1.,axis=0,mode='nearest'),.0024,ns=6)
for y in ys: 
    for sg in(1,-1): p=KB.tempel(depan(y,sg*.0185),.0016); K.bola('bot__perunggu',p,.0034,(1,1,.7),0)
c=KB.tempel(np.array([depan(y,0.) for y in np.linspace(-1.55,-1.245,40)]),.0006); pita_di(K,'bot__lis_bot',N.gaussian_filter1d(c,1.5,axis=0,mode='nearest'),KB.n(c),.0150,.0010)
H={n:sambung([m[:3],tuple(cermin([m[:3]])[0])]) if n.startswith('bot') else m[:3] for n,m in K.hasil().items()}
for n,m in H.items(): o[n]=sambung([o[n][:3],m]) if n in o else m
simpan('kain.npy',o); jumlah(o)
