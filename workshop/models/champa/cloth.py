# kain bawah pendek, pita pinggang bergaris, dan jaket longgar berlengan pendek yang melebar seperti lonceng -> kain.npy, luar.npz
from toolkit import *
K_=Kain(); buat=K_.buat
with antre():
    m=irisan(-1.24,.16); g=m.g; X,Y,Z,dT,dA,no=m.X,m.Y,m.Z,m.dT,m.dA,m.no; del m; aX=np.abs(X); ang=np.arctan2(X,Z+.01)
    # ================= kain bawah ketat sampai di atas lutut, berlipat halus mendatar =================
    kc=g.S(np.minimum(g.S(g.tutup(dT,.040,.006,2,True),.006),dT+.006),.004); kw=ss((-.645-Y)/.055)*ss((Y-(yC-.13))/.09)*ss((Z+.02)/.04); kl=kc-.0058; kl=kl*(1-kw)+np.minimum(kl,g.S(g.tutup(dT,.150,.012,2,True),.014)-.0060)*kw
    kl=kl-.0021*np.sin(Y*2*np.pi/.026+1.2*np.sin(ang*3)+.6*no)*ss((-.77-Y)/.03); kl=np.minimum(np.maximum(kl.astype(F4),.0030-aX-.10*ss((Y-(yC-.090))/.03)),dT-.0056).astype(F4)
    YB=-1.000; buat(g,'kain__kain_bawah',mx(kl,-(kl+.0056),Y+.640,YB+.012*np.cos(ang*2)-Y),16000)
    # ================= pita bergaris tegak di pinggul, terlihat di bawah tepi jaket =================
    hp=np.minimum(g.S(g.tutup(np.minimum(dT,kl),.150,.012,2,True),.010),kl+.002); v=(Y+.745)/.036; pt=hp-.0025-.0050*np.sqrt(np.clip(1-v**2,0,1))-.0036*np.abs(np.sin(ang*17))**.6; buat(g,'pita__kain_pita',mx(pt,-(hp-.0005),np.abs(v)-1),9000)
    # ================= jaket =================
    d1=np.maximum(np.minimum(np.minimum(dT,kl),np.where(np.abs(v)<1,pt,.2)),Y+.112); bas=g.S(g.tutup(d1,.060,.004,2,True),.010); f1=u_(P['elbow']-P['shoulder']); L1=np.linalg.norm(P['elbow']-P['shoulder']); s1=(aX-P['shoulder'][0])*f1[0]+(Y-P['shoulder'][1])*f1[1]+(Z-P['shoulder'][2])*f1[2]
    rk=g.S(g.tutup(d1,.150,.012,2,True),.012); w=ss((-.36-Y)/.22); bw=np.clip((-.40-Y)/.36,0,1); lp=np.sin(ang*7+.9*no)*.5+.5; bdn=(bas-.0110)*(1-w)+(rk-.0120)*w-.040*bw**1.2-.007*lp*bw; bdn=jatuh_kain(g,g.S(bdn.astype(F4),.005),-.52); bdn=np.minimum(bdn,d1-.0070).astype(F4); del rk,w,lp,bas
    lg=g.S(dA,.006)-.0125-.0230*ss((s1+.02)/.16)-.0016*np.sin(ang*3+Y*40+no); lg=np.where(aX>.10,lg,.2).astype(F4)
    b2=np.where((Y<-.40)&(aX>.10),np.maximum(bdn,.006-lg),bdn); kh=np.clip(.5+.5*(lg-b2)/.020,0,1); jk=lg*(1-kh)+b2*kh-.020*kh*(1-kh); jk=np.where(Y<-.47,b2,jk); jk=np.minimum(g.S(jk.astype(F4),.004),jk+.002).astype(F4); del kh
    HB=-.735; blk=Y-(-.124-.42*np.clip(Z+.02,0,.07)+.10*np.clip(-Z,0,.08)); SL=.140;  TB=np.clip(np.sqrt(sum(d*d for d in np.gradient(jk,g.h))),1,1.8).astype(F4); V=np.where(Z>0,.0010-aX,-.05).astype(F4)
    TC=np.clip(np.sqrt(sum(d*d for d in np.gradient(b2,g.h))),1,1.8); fs=mn(mx(jk,-(jk+.0085*TB),np.where(aX>.15,s1-SL,-.05)),mx(b2,-(b2+.0085*TC),SL-.010-s1,.15-aX)).astype(F4); del TC      # lengan dipotong rata, dinding badan di bawah ketiak tetap ada
    buat(g,'baju__kain_jaket',mx(fs,blk,HB-Y,V),20000); pl=lambda t,*a:buat(g,'baju__kelim_jaket',mx(jk-.0016,-(jk+.0050*TB),*a),t)
    pl(4200,blk+.0008,HB-.001-Y,np.where(Z>0,aX-.0105,1.)); pl(4200,Y-(HB+.013),HB-.0012-Y); pl(1800,blk+.0008,-(blk+.011)); pl(2600,s1-SL-.0012,SL-.013-s1,.15-aX,lg-bdn-.004)
    np.savez(SINI+'luar.npz',jk=np.minimum(jk,.2).astype(F4),kl=np.minimum(kl,.2).astype(F4),lo=g.lo,h=g.h)
simpan('kain.npy',K_.o); jumlah(K_.o)
