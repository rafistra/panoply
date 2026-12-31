# kain: cawat berujung panjang dan baju hitam lengan panjang yang terbuka di depan -> kain.npy, luar_atas.npz, luar_bawah.npz
from toolkit import *
K_=Kain(); buat=K_.buat
SELA=lambda y:np.interp(y,[-.72,-.55,-.30,-.20,-.10],[.092,.076,.058,.052,.060]).astype(F4)      # setengah lebar bukaan depan
with antre():
    m=irisan(-1.02,.16); g=m.g; X,Y,Z,dT,dA,no=m.X,m.Y,m.Z,m.dT,m.dA,m.no; del m; aX=np.abs(X); ang=np.arctan2(X,Z+.01)
    # ================= cawat: lilitan pinggang dan kain yang lewat selangkangan =================
    hp=np.minimum(g.S(g.tutup(dT,.035,.004,2,True),.005),dT+.004); lb=np.interp(Y,[-.845,-.80,-.74,-.655],[.024,.036,.064,.094]).astype(F4); cw=hp-.0052-.0009*np.sin(Y*230+2.2*np.sin(ang*2)+no)*ss((Y+.70)/.03)-.0010*np.sin(X*150)*ss((-.68-Y)/.05)
    cw=np.minimum(cw,dT-.0030).astype(F4); pt=np.abs(Y+.628+.007*np.sin(ang*2+.6))-.036; strip=mx(aX-lb,Y+.61); buat(g,'cawat__kain_cawat',mx(cw,-(cw+.0060),mn(pt,strip),-.850-Y),12000,lambda v:np.stack([np.arctan2(v[:,0],v[:,2]+.01)/(2*np.pi)*8,-v[:,1]/.12],1),8)
    # ================= baju: badan longgar sampai pinggul, lengan panjang bermanset =================
    d1=np.maximum(dT,Y+.112); bas=np.minimum(g.S(g.tutup(d1,.060,.004,2,True),.010),cw+.0008*0+.004); f1=u_(P['elbow']-P['shoulder']); f2=u_(P['hand']-P['elbow']); s2=(aX-P['elbow'][0])*f2[0]+(Y-P['elbow'][1])*f2[1]+(Z-P['elbow'][2])*f2[2]
    hj=mx(*[((sg*X-J['hand'][0])*fdir[0]+(Y-J['hand'][1])*fdir[1]+(Z-J['hand'][2])*fdir[2]+.022) for sg in(1,-1)])
    bd=bas-.0064-.0012*np.sin(ang*9+1.4*no)*bump(Y,-.70,-.32,.06,.08); bd=np.minimum(bd,cw-.0050*ss((-.56-Y)/.03)); bd=jatuh_kain(g,g.S(bd.astype(F4),.004),-.64)
    lg=g.S(dA,.005)-.0085-.0030*bump(s2,-.25,.16,.10,.10)-.0011*(1+np.sin(Y*62+1.5*no+ang*2))-.0012*np.sin(s2*2*np.pi/.030+no)*ss((s2-.02)/.06)*ss((.17-s2)/.03); lg=np.where(aX>.12,np.maximum(lg,hj),.2).astype(F4)
    b2=np.where((Y<-.36)&(aX>.10),np.maximum(bd,.006-lg),bd); jk=np.minimum(b2,lg); jk=np.minimum(g.S(jk.astype(F4),.004),jk+.002).astype(F4)
    blk=Y-(-.118-.10*np.clip(Z,-.08,.05)); V=np.where(Z>.0,SELA(Y)-aX,-.05).astype(F4); HB=-.712; pot=mx(blk,V,HB-Y)
    buat(g,'baju__kain_baju',mx(jk,-(jk+.0056),pot,s2*(aX>.15)-.206),15000)
    buat(g,'baju__kelim',mx(jk-.0014,-(jk+.0036),np.where(Z>0,mx(V+.0006,-(V+.010)),1.),blk+.0008,HB+.001-Y),900); buat(g,'baju__kelim',mx(jk-.0014,-(jk+.0036),blk+.0008,-(blk+.010),V),700)
    # manset: pita segitiga di ujung lengan
    a1=u_(np.cross(f2,[0,0,1.])); a2=np.cross(f2,a1)
    def uvm(v): q=v*np.stack([np.sign(v[:,0]),1+0*v[:,0],1+0*v[:,0]],1)-P['elbow']; return np.stack([np.arctan2(q@a1,q@a2)/(2*np.pi)*8,np.clip((q@f2-.158)/.052,0,1)],1)
    for sg in(1,-1): buat(g,'baju__manset',mx(lg-.0016,-(lg+.0052),.158-s2,s2-.210,.15-sg*X),1500,uvm,8)
    np.savez(SINI+'luar_atas.npz',jk=jk,bd=bd.astype(F4),lg=lg,cw=np.minimum(cw,.2).astype(F4),lo=g.lo,h=g.h)
simpan('kain.npy',K_.o); jumlah(K_.o)
