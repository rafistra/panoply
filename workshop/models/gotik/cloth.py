# lapisan dalam: celana wol ketat sampai telapak kaki, jaket dalam (wambais), potongan rantai di ketiak, siku, dan pinggul -> kain.npy, luar_*.npz
from toolkit import *
K=Kain()
with antre():
    m=irisan(-1.12,.02); g=m.g; X,Y,Z,dT,dA,no=m.X,m.Y,m.Z,m.dT,m.dA,m.no; del m; aX=np.abs(X)
    # ================= jaket dalam: ketat, setinggi pinggul, berlengan panjang =================
    d1=np.maximum(dT,Y+.112); bas=g.S(g.tutup(d1,.060,.004,2,True),.008); bdn=np.minimum(bas-.0048,d1-.0034).astype(F4); cl0=np.minimum(g.S(g.tutup(dT,.030,.006,2,True),.006),dT+.004); bdn=np.minimum(bdn,np.where(Y<-.50,cl0-.0048-.0050*ss((-.53-Y)/.04),.2)).astype(F4); del cl0; f1=u_(P['elbow']-P['shoulder']); f2=u_(P['hand']-P['elbow']); L2=np.linalg.norm(P['hand']-P['elbow'])
    s2=(aX-P['elbow'][0])*f2[0]+(Y-P['elbow'][1])*f2[1]+(Z-P['elbow'][2])*f2[2]; lg=np.where(aX>.10,np.minimum(g.S(g.tutup(dA,.030,.004,2,True),.005)-.0040,dA-.0034),.2).astype(F4)
    bd2=np.where((Y<-.38)&(aX>.10),np.maximum(bdn,.004-lg),bdn); ba=np.minimum(bd2,lg); wb=np.minimum(g.S(ba,.004),ba+.002).astype(F4); ang=np.arctan2(X,Z+.01); al=np.abs(np.sin(ang*13)); wb=(wb+.0020*(1-al)**3*ss((lg-bdn+.004)/.01)).astype(F4)
    ujung=np.where(aX>.12,s2-(L2-.016),-.2); sel=np.where((lg<bdn-.001)&(aX>.12),ujung,-.2); blk=Y-(-.120-.12*np.clip(Z,-.08,.05)); YB=-.640
    K.buat(g,'wambais__linen_wambais',mx(wb,-(wb+.0062),blk,sel,np.where(aX>.235,-.2,YB-Y)),10500); K.buat(g,'wambais__pinggir',np.maximum(np.hypot(wb+.0030,Y-YB-.001)-.0042,aX-.23),1200); K.buat(g,'wambais__pinggir',np.maximum.reduce([np.hypot(lg+.0030,ujung+.001)-.0042,.14-aX]),900)
    np.savez(SINI+'luar_atas.npz',jk=wb,bdn=np.minimum(bdn,.2),lg=lg,lo=g.lo,h=g.h)
    # ================= rantai: hanya di celah antar pelat =================
    cl=np.minimum(g.S(g.tutup(dT,.030,.006,2,True),.006),dT+.004)-.0040; dl=np.minimum(wb,np.where(Y<-.55,cl,.2)); dl=np.minimum(dl,dT-.0040); rt=g.S(g.tutup(dl.astype(F4),.030,.004,2,True),.005)-.0040; rt=np.minimum(rt,dl-.0036).astype(F4)
    rk=lambda c,r,s=(1,1,1):np.sqrt(((aX-c[0])/s[0])**2+((Y-c[1])/s[1])**2+((Z-c[2])/s[2])**2)-r
    ktk=rk((.170,-.325,-.020),.098,(1.,1.15,1.2)); sk_=rk((.262,-.512,-.006),.062,(1.,1.15,1.)); pgl=np.maximum.reduce([Y+.590,-.812-Y,aX-.218]); lhr=np.maximum.reduce([Y+.128+.10*np.clip(Z,-.08,.05),-.262-Y-.25*np.clip(aX-.05,0,.1),aX-.135]); mata=np.minimum.reduce([ktk,sk_,pgl,lhr]).astype(F4)
    K.buat(g,'rantai__rantai',mx(rt,-(rt+.0100),mata),11000); np.savez(SINI+'luar_rantai.npz',rt=np.where(mata<.004,rt,wb).astype(F4),lo=g.lo,h=g.h); del rt,dl,mata,ktk,sk_,pgl,lhr,wb,ba,bd2,lg,bas,d1; gc.collect()
    # ================= celana wol ketat berkaki =================
    m=irisan(yF-.04,-.50,('dT','no')); g=m.g; X,Y,Z,dT,no=m.X,m.Y,m.Z,m.dT,m.no; aX=np.abs(X); kk=np.minimum(g.S(g.tutup(dT,.026,.006,2,True),.005),dT+.004); kc=g.S(kk,.004)-.0034-.0008*np.sin((Y-yA)*2*np.pi/.022+1.2*no)*(bump(Y,yA+.02,yA+.10,.03,.03)+.8*bump(Y,yK-.05,yK+.04,.02,.02)); kc=np.minimum(kc,dT-.0026).astype(F4); kc=np.maximum(kc,.0025-aX-.10*ss((Y-(yC-.030))/.03)).astype(F4)
    K.buat(g,'celana__wol_celana',mx(kc,-(kc+.0052),Y+.600),6500); np.savez(SINI+'luar_kaki.npz',kc=np.minimum(kc,.2),lo=g.lo,h=g.h)
simpan('kain.npy',K.o); jumlah(K.o)
