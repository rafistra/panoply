# kain: jubah berkerah bulat sampai bawah lutut, celana, sepatu bot kulit -> kain.npy, luar_*.npz
from toolkit import *
jubah(kelim=-1.060,kerah='bulat',mekar=.020,gelombang=.0190,pita=.022,longgar=.003,kelim_pita=.034,leher=-.004,lengan=lambda s,a,no:.0045*bump(s,-.30,.02,.12,.08)+.0016*(1+np.sin(s*74+1.4*no+a*2))*bump(s,-.3,.10,.08,.08))
with antre():      # lengan pendek yang melebar di atas siku, dijahit di bawah pelindung bahu
    q=np.load(SINI+'luar_atas.npz'); lo,h=q['lo'],float(q['h']); n=q['jk'].shape; g=Grid(lo,lo+(np.array(n)-.5)*h,h); X,Y,Z=g.X,g.Y,g.Z; aX=np.abs(X); S0=P['shoulder']; f1=u_(P['elbow']-S0); s1=(aX-S0[0])*f1[0]+(Y-S0[1])*f1[1]+(Z-S0[2])*f1[2]; r_=np.stack([aX,Y,Z],-1)-(S0+s1[...,None]*f1); an=np.arctan2(r_[...,2],r_@u_(np.array([1.,0,0])-f1*f1[0])); w=np.clip((s1-.06)/.17,0,1)
    lz=g.S(q['lg'],.005)-.0060-.030*w**1.5-.0060*w*np.sin(an*9+.6*np.sin(an*3))-.006*np.sin(an)*w; lz=np.where(aX>.10,lz,.2); lz=np.maximum(lz,.0050-q['bdn']).astype(F4); uj=s1-.232-.010*np.sin(an)
    kain_(g,'lenganluar__kain_hijau',mx(lz,-(lz+.0062),uj,-.004-s1),5600); kain_(g,'lenganluar__kain_emas',mx(lz-.0022,-(lz+.0078),uj-.001,-(uj+.017),.045-s1),2200); np.savez(SINI+'luar_lengan.npz',lz=np.where(uj<0,lz,.2).astype(F4),lo=lo,h=h); del lz,r_,an,w
celana(gembung=.011,bawah=-1.45)
bot(atas=-1.345,ujung_naik=.01)
simpan_kain()
