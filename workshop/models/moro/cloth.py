# celana, baju dalam, dan rantai baju tanduk -> kain.npy, luar.npz
from toolkit import *
K_=Kain(); buat=K_.buat
with antre():
    m=irisan(-1.40,.16); g=m.g; X,Y,Z,dT,dA,no=m.X,m.Y,m.Z,m.dT,m.dA,m.no; del m; aX=np.abs(X); ang=np.arctan2(X,Z+.01); KB=-.735
    # ================= celana longgar sampai betis =================
    kc=g.S(np.minimum(g.S(g.tutup(dT,.045,.006,2,True),.008),dT+.010),.005); wq=ss((Y+1.36)/.10)*ss((-.80-Y)/.10); kl=kc-.0060-.0170*wq*(1+.12*no)-.0022*np.sin(np.arctan2(aX-J['knee'][0],Z-J['knee'][2])*7+no)*wq; kw=ss((-.645-Y)/.055)*ss((Y-(yC-.13))/.09)*ss((Z+.02)/.04); kl=kl*(1-kw)+np.minimum(kl,g.S(g.tutup(dT,.150,.012,2,True),.014)-.0045-.0040*ss((-.735-Y)/.02))*kw; kl=np.minimum(np.maximum(g.S(kl.astype(F4),.003),.0035-aX-.10*ss((Y-(yC-.130))/.03)),dT-.0040).astype(F4)
    YB=-1.330; buat(g,'celana__kain_celana',mx(kl,-(kl+.0058),Y+.640,YB-Y),9000); buat(g,'celana__kelim_celana',mx(kl-.0014,-(kl+.0040),Y-(YB+.012),YB-.0008-Y),1500)
    # ================= baju dalam berlengan sempit =================
    d1=np.maximum(np.minimum(dT,kl),Y+.112); bas=g.S(g.tutup(d1,.060,.004,2,True),.010); f1=u_(P['elbow']-P['shoulder']); f2=u_(P['hand']-P['elbow']); s2=(aX-P['elbow'][0])*f2[0]+(Y-P['elbow'][1])*f2[1]+(Z-P['elbow'][2])*f2[2]; L1=np.linalg.norm(P['elbow']-P['shoulder'])
    hj=mx(*[((sg*X-J['hand'][0])*fdir[0]+(Y-J['hand'][1])*fdir[1]+(Z-J['hand'][2])*fdir[2]+.022) for sg in(1,-1)])
    bdn=bas-.0064; rk=g.S(g.tutup(d1,.150,.012,2,True),.012); w=ss((-.55-Y)/.14); bw=np.clip((-.62-Y)/.38,0,1); lp=np.sin(ang*8+.8*no)*.5+.5; rk=jatuh_kain(g,rk.copy(),-.70)-.0066-.010*bw-.004*lp*bw; rk=g.S(rk.astype(F4),.0055); bdn=(bdn*(1-w)+rk*w).astype(F4); del rk,w,lp,bas,d1
    lg=g.S(dA,.005)-.0072-.0020*bump(s2,-.25,.16,.10,.10)-.0009*(1+np.sin(Y*66+1.5*no+ang*2))-.0012*np.sin(s2*2*np.pi/.026+no)*ss((s2-.04)/.06)*ss((.19-s2)/.03); lg=np.where(aX>.12,np.maximum(lg,hj),.2).astype(F4)
    b2=np.where((Y<-.36)&(aX>.10),np.maximum(bdn,.006-lg),bdn); jk=np.minimum(b2,lg); jk=np.minimum(g.S(jk.astype(F4),.004),jk+.002).astype(F4); del b2
    blk=Y-(-.112-.12*np.clip(Z,-.08,.05)); V=np.where(Z>0,.0015+.070*np.clip((-.70-Y)/.30,0,1)**1.3-aX,-.05).astype(F4); lim=np.where((aX>.15)&(lg<bdn+.010),s2-.206,-.05).astype(F4); TB=np.clip(np.sqrt(sum(d*d for d in np.gradient(jk,g.h))),1,1.8).astype(F4)
    buat(g,'baju__kain_baju',mx(jk,-(jk+.0056*TB),blk,V,KB-Y,lim),15000); pl=lambda n,*a,t=700:buat(g,n,mx(jk-.0014,-(jk+.0036*TB),*a),t)
    pl('baju__kelim_baju',np.where(Z>0,mx(np.where(Y>-.705,-.01,V+.0004),-(V+.0105)),1.),blk+.0008,KB-.001-Y,t=5000); pl('baju__kelim_baju',blk+.0008,-(blk+.010),V); pl('baju__kelim_baju',Y-(KB+.011),KB-.001-Y,V,lim,.03-lg,t=1500); pl('baju__kelim_baju',.192-s2,s2-.2065,.15-aX,lg-.03)
    # ================= rantai: badan sampai tingkat pelat rok pertama, lengan pendek longgar =================
    s1=((aX-P['shoulder'][0])*f1[0]+(Y-P['shoulder'][1])*f1[1]+(Z-P['shoulder'][2])*f1[2])/L1; no2=g.S(no,.05); no2/=no2.std()
    bz=g.S(g.tutup(bdn,.090,.010,2,True),.008); bz=np.minimum(bz,bdn+.004); bz=g.S(bz,.006)-.0062-.0022*ss((-.24-Y)/.10); w=ss((-.66-Y)/.08); bz=np.where(Y<-.64,jatuh_kain(g,bz.copy(),-.660),bz)-(.0020+.0024*np.sin(ang*7+no2))*w; bz=np.minimum(bz,bdn-.0056)
    lz=g.S(lg,.006)-.0060-.0140*ss((s1-.05)/.50); lz=np.where(aX>.10,lz,.2); kh=np.clip(.5+.5*(lz-bz)/.022,0,1); zr=lz*(1-kh)+bz*kh-.022*kh*(1-kh); zr=np.where(Y<-.42,np.minimum(bz,lz),zr); zr=np.minimum(zr,jk-.0044+.05*ss((s1-.82)/.1)); zr=np.minimum(g.S(zr.astype(F4),.0035),bz+.0005).astype(F4)
    YH_=-.728; bl2=Y-(-.112-.22*np.clip(Z,-.08,.10)-.040*np.clip(1-aX/.05,0,1)*(Z>0)); sela=np.where(Z>0,.0016+.020*np.clip((-.60-Y)/.12,0,1)-aX,-.05); pdr=.060*ss((s1-.74)/.20); badan_=np.where(Y<-.42,bz,np.minimum(zr+pdr,bz+.0005)); S2=.80
    buat(g,'zirah__rantai',mx(zr,-(zr+.0056),bl2,YH_-Y,sela,np.where((aX>.160)&(lz<bz-.003),(s1-S2)*L1,-.05)),15000)
    np.savez(SINI+'luar.npz',jk=jk,bz=np.minimum(bz,.2).astype(F4),zr=zr,lo=g.lo,h=g.h)
simpan('kain.npy',K_.o); jumlah(K_.o)
