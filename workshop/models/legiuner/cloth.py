# kain: tunik wol longgar berlengan pendek dan kain leher (focale) -> kain.npy, luar_atas.npz
from toolkit import *
K=Kain()
with antre():
    m=irisan(-1.20,.02); g=m.g; X,Y,Z,dT,dA,no=m.X,m.Y,m.Z,m.dT,m.dA,m.no; del m; aX=np.abs(X); ang=np.arctan2(X,Z+.01); YS=-.600; KB=-1.050
    f1=u_(P['elbow']-P['shoulder']); L1=np.linalg.norm(P['elbow']-P['shoulder']); s1=(aX-P['shoulder'][0])*f1[0]+(Y-P['shoulder'][1])*f1[1]+(Z-P['shoulder'][2])*f1[2]
    # badan dan rok: kain lebar yang ditahan sabuk, lipatannya melebar ke bawah
    d1=np.maximum(dT,Y+.106); bas=g.S(g.tutup(d1,.060,.004,2,True),.010); rk=g.S(g.tutup(d1,.150,.012,2,True),.012); w=ss((-.56-Y)/.14); bw=np.clip((-.62-Y)/.42,0,1); lp=np.sin(ang*11+.9*no+.7*np.sin(ang*3))*.5+.5
    rk=jatuh_kain(g,rk.copy(),-.70)-.0070-.030*bw-(.0150*lp-.003)*bw**.7; bdn=(bas-.0066-.0010*np.sin(ang*13+1.5*no)*bump(Y,-.56,-.30,.05,.08))*(1-w)+rk*w-.0050*ss((-.50-Y)/.08); bdn=(bdn+.0040*np.exp(-((Y-YS)/.018)**2)).astype(F4); del rk,w,lp,bas,d1
    # lengan longgar sampai tepat di atas siku
    sg=np.arctan2(Z-P['shoulder'][2]-s1*f1[2],aX-P['shoulder'][0]-s1*f1[0]); lebar=ss((s1-.02)/.20); lg=g.S(dA,.005)-.0075-.0125*lebar-.0050*lebar*np.sin(sg*5+.8*no); lg=np.where(aX>.10,lg,.2).astype(F4)
    bd2=np.where((Y<-.38)&(aX>.10),np.maximum(bdn,.004-lg),bdn); ba=np.minimum(bd2,lg); jk=np.minimum(g.S(ba,.004),ba+.002).astype(F4); del ba,bd2,lebar; gc.collect()
    blk=Y-(-.112-.12*np.clip(Z,-.08,.05)); ujung=np.where(aX>.12,s1-(L1-.030),-.2); sel=np.where((lg<bdn-.001)&(aX>.12),ujung,-.2); buang=np.maximum(blk,sel)
    K.buat(g,'tunik__wol_tunik',mx(jk,-(jk+.0060),buang,KB-Y),13000)
    K.buat(g,'tunik__pinggir',mx(jk-.0012,-(jk+.0070),np.abs(Y-KB-.0040)-.0046),2400)      # kelim bawah
    K.buat(g,'tunik__pinggir',mx(lg-.0012,-(lg+.0068),np.abs(ujung+.0040)-.0044,.12-aX),1500)
    np.savez(SINI+'luar_atas.npz',jk=jk,bdn=bdn,lg=lg,lo=g.lo,h=g.h)
    # kain leher: dua lilitan tebal dengan simpul kecil di depan
    lh=g.S(g.tutup(np.maximum(dT,Y+.060),.050,.004,2,True),.006); yl=Y+.128+.26*np.clip(Z,-.07,.06); lip=.0032*np.sin(yl*2*np.pi/.0175+ang*1.0)+.0014*np.sin(ang*7+no); q=lh-.0150-lip+.55*np.maximum(np.abs(yl)-.018,0)**1.0*.9
    q=np.maximum(q,np.abs(yl)-.036); q=np.maximum(q,-(jk-.0008)*0-1); fk=np.where(aX<.13,q,.2); K.buat(g,'fokal__wol_fokal',np.maximum(g.S(fk.astype(F4),.002),-(dT-.0012)),7000); np.savez(SINI+'luar_leher.npz',fk=np.minimum(fk,.05).astype(F4),lo=g.lo,h=g.h)
simpan('kain.npy',K.o); jumlah(K.o)
