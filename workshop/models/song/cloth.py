# kain: jubah merah kusam yang ditarik ke siku, syal, celana, sepatu bot berlaras dengan ikatan di bawah lutut -> kain.npy, luar_*.npz
from toolkit import *
jubah(kelim=-1.250,kerah='silang',mekar=.034,gelombang=.0200,pita=.026,longgar=.003,kelim_pita=.0,lengan=lambda s,a,no:.0100*bump(s,-.10,.06,.06,.06)+.0024*(1+np.sin(s*90+1.4*no+a*2))*bump(s,-.16,.12,.06,.08))
with antre():
    q=np.load(SINI+'luar_atas.npz'); lo,h=q['lo'],float(q['h']); n=q['jk'].shape; g=Grid(lo,lo+(np.array(n)-.5)*h,h); X,Y,Z=g.X,g.Y,g.Z; a=np.arctan2(X,Z+.012); f=g.S(q['jk'],.008)-.0105-.0035*np.sin(a*5+Y*190)-.0022*np.sin(a*9-Y*260); yt=-.150-.24*Z
    kain_(g,'syal__kain_syal',g.S(np.maximum.reduce([f,-(f+.0130),np.abs(Y-yt-.010)-.030-.004*np.sin(a*3+1),np.abs(X)-.13]).astype(F4),.0035),5200)
celana(gembung=.010,bawah=-1.47)
bot(atas=-1.235,ujung_naik=.004)
simpan_kain()
