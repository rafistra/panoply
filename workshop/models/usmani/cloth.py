# kain: celana longgar, jubah pendek berlapis dengan lengan panjang, sepatu bot; lalu baju rantai terbuka di depan -> kain.npy, luar_*.npz
from toolkit import *
K=Kain(); R=Kaku(); YB=-.800; YR=-.925
with antre():
    m=irisan(-1.02,.02); g=m.g; X,Y,Z,dT,dA,no=m.X,m.Y,m.Z,m.dT,m.dA,m.no; del m; aX=np.abs(X); ang=np.arctan2(X,Z+.01); d1=np.maximum(dT,Y+.106)
    bas=g.S(g.tutup(d1,.060,.004,2,True),.010); bdn=(bas-.0075-.0010*np.sin(ang*9+no)*bump(Y,-.60,-.32,.05,.06)-.004*ss((-.66-Y)/.10)).astype(F4)
    f2=u_(P['hand']-P['elbow']); L2=np.linalg.norm(P['hand']-P['elbow']); s2=(aX-P['elbow'][0])*f2[0]+(Y-P['elbow'][1])*f2[1]+(Z-P['elbow'][2])*f2[2]
    kr=np.exp(-((s2-.0)/.05)**2)*.0020*np.sin(s2*2*np.pi/.024+no)+np.exp(-((s2-.20)/.05)**2)*.0014*np.sin(s2*2*np.pi/.018+no); lg=np.where(aX>.10,g.S(g.tutup(dA,.030,.004,2,True),.005)-.0060-kr,.2).astype(F4)
    bd2=np.where((Y<-.38)&(aX>.10),np.maximum(bdn,.004-lg),bdn); ba=np.minimum(bd2,lg); jk=np.minimum(g.S(ba,.004),ba+.002).astype(F4); ujung=np.where(aX>.12,s2-(L2-.006),-.2); sel=np.where((lg<bdn-.001)&(aX>.12),ujung,-.2)
    yk=-.118-.040*ss((Z+.02)/.07); kr_=np.minimum(g.S(dT,.006)-.0060,jk+.10*ss((Y+.205)/.03)); jk=np.where(Y>-.235,np.minimum(jk,g.S(kr_.astype(F4),.004)),jk).astype(F4); blk=Y-yk; bg=np.maximum.reduce([blk,sel,YB-Y]).astype(F4)
    K.buat(g,'jubah__wol_jubah',mx(jk,-(jk+.0062),bg),8600); K.buat(g,'jubah__pinggir',np.maximum(np.hypot(jk+.0030,blk+.001)-.0040,-.25-Y),900); K.buat(g,'jubah__pinggir',np.maximum.reduce([np.hypot(jk+.0030,ujung+.001)-.0042,.25-aX]),1000); K.buat(g,'jubah__pinggir',np.maximum(np.hypot(jk+.0030,Y-YB-.002)-.0040,aX-.235),1100)
    y=np.linspace(-.166,YB+.01,80); c=np.stack([0*y,y,0*y],1); p=c+np.array([0,0,1.])*(radius(jk,g.lo,g.h,c,np.broadcast_to([0,0,1.],c.shape),.30)+.0006)[:,None]; R.pipa('jubah__pinggir',p,.0016,ns=5)
    y=np.arange(-.172,-.33,-.030); c=np.stack([0*y+.004,y,0*y],1); r=radius(jk,g.lo,g.h,c,np.broadcast_to([0,0,1.],c.shape),.30); [R.bola('jubah__kancing',q+[0,0,r_+.0008],.0040,sub=1) for q,r_ in zip(c,r)]
    np.savez(SINI+'luar_jubah.npz',jk=jk,bdn=bdn,lg=lg,lo=g.lo,h=g.h)
    # ================= baju rantai: lengan sampai siku berujung lancip, kerah rendah, terbuka di depan, belahan di belakang =================
    f1=u_(P['elbow']-P['shoulder']); L1=np.linalg.norm(P['elbow']-P['shoulder']); s1=((aX-P['shoulder'][0])*f1[0]+(Y-P['shoulder'][1])*f1[1]+(Z-P['shoulder'][2])*f1[2])/L1; no2=g.S(no,.05); no2/=no2.std()
    bz=g.S(g.tutup(np.minimum(bdn,jk+np.where(aX<.15,0.,.2)).astype(F4),.090,.010,2,True),.008); bz=np.minimum(bz,bdn+.004); bz=g.S(bz.astype(F4),.006)-.0060-.0010*np.sin(ang*10+1.3*no2)*bump(Y,-.93,-.62,.04,.05); w=ss((-.665-Y)/.08); bz=np.where(Y<-.64,jatuh_kain(g,bz.copy(),-.660),bz)-(.0060+.0050*np.sin(ang*8+no2))*w-.028*np.clip((-.70-Y)/.2,0,1)-.0045*ss((-.74-Y)/.05); bz=np.minimum(bz,bdn-.0052); bz=np.minimum(g.S(bz.astype(F4),.005),bz+.003); TB=np.clip(np.sqrt(sum(d*d for d in np.gradient(bz.astype(F4),g.h))),1,1.8).astype(F4)
    lz=g.S(lg,.006)-.0060-.0080*ss((s1-.12)/.45)-.0013*np.sin(s1*2*np.pi/.20+no2+ang); lz=np.where(aX>.10,lz,.2)
    kh=np.clip(.5+.5*(lz-bz)/.022,0,1); zr=lz*(1-kh)+bz*kh-.022*kh*(1-kh); zr=np.where(Y<-.42,np.minimum(bz,lz),zr); zr=np.minimum(zr,jk-.0044); zr=g.S(zr.astype(F4),.0035); zr=np.minimum(zr,jk-.0038).astype(F4); bz=bz.astype(F4); lz=np.minimum(lz,.05).astype(F4)
    leher=Y-(-.146-.12*np.clip(Z,-.08,.10)); pdr=ss((s1-.40)/.20); la=np.where(aX>.10,lz+.0048*ss((s1-.30)/.06)*(lz<bz-.003)+.060*pdr,.2); kh=np.clip(.5+.5*(la-bz)/.022,0,1); zb=la*(1-kh)+bz*kh-.022*kh*(1-kh); zb=np.minimum(zb,jk-.0044+.070*pdr+.0045*ss((s1-.30)/.06)*(aX>.12)); zb=np.minimum(g.S(zb.astype(F4),.0035),bz+.0005)
    bdr=np.where(Y<-.42,bz,zb); bl=.0030+.040*np.clip((-.66-Y)/.26,0,1); bk=.026*np.clip((-.78-Y)/.145,0,1)-.001; sela=np.where(Z>0,bl-aX,np.where(Y<-.77,bk-aX,-.05))
    K.buat(g,'baju__rantai',mx(bdr,-(bdr+.0056*TB),leher,YR-Y,sela),12500); q=lz+.0085*ss((.36-s1)/.10); lancip=(s1-1.02)*L1-.045*np.clip(1-np.abs(np.arctan2(Z-P['elbow'][2],aX-P['elbow'][0])-.0)/1.0,0,1)
    K.buat(g,'lenganr__rantai',mx(q,-(q+.0056),lancip,(.10-s1)*L1,.12-aX),5600)
    np.savez(SINI+'luar_atas.npz',jk=jk,bdn=bdn,lg=lg,zr=zr,bz=bz,lz=lz,lo=g.lo,h=g.h); jz=jk; loz=g.lo; del bas,bdn,lg,bd2,ba,kr,s2,zr,bz,lz,zb,la,bdr,q,sela; gc.collect()
    # ================= celana longgar masuk ke sepatu bot =================
    m=irisan(yF-.04,-.50,('dT','no')); g=m.g; X,Y,Z,dT,no=m.X,m.Y,m.Z,m.dT,m.no; del m; aX=np.abs(X); kk=np.minimum(g.S(g.tutup(dT,.030,.006,2,True),.006),dT+.004); sis=np.arctan2(aX-J['knee'][0],Z-J['knee'][2]); lp=bump(Y,yK-.045,yC,.07,.12)
    kc=g.S(kk,.004)-.0055-.0040*lp*(1+.5*np.sin(sis*6+no)); kc=np.minimum(kc,dT-.0032); kc=np.maximum(g.S(kc.astype(F4),.004),.0035-aX-.10*ss((Y-(yC-.130))/.03)).astype(F4)
    q=np.full(g.n,-.2,F4); a0=int(round((g.lo[1]-loz[1])/.004)); b0=max(-a0,0); nn=min(g.n[1]-b0,jz.shape[1]-(a0+b0)); q[:,b0:b0+nn]=jz[:,a0+b0:a0+b0+nn]; q[Y<YB]=-.2; kc=np.maximum(kc,q+.0085).astype(F4)
    K.buat(g,'celana__wol_celana',mx(kc,-(kc+.0055),Y+.60,(yK-.110)-Y),6400)
    dl=np.minimum(dT,np.where(Y>yA+.02,kc,.2)); ft=g.S(g.tutup(dT,.064,.006,2,True),.008); bt=g.S(np.minimum(np.where(Y<yA+.06,ft,.2),dl).astype(F4),.008); kn=np.sin(np.arctan2(aX-J['ankle'][0],Z-J['ankle'][2])+.6)*.8; kerut=.0024*np.sin((Y-yA)*2*np.pi/.034+kn+1.1*no)*bump(Y,yA+.04,yA+.12,.03,.05); longgar=.0040*ss((Y-(yA+.02))/.14)
    sp=np.minimum(bt-.0040-longgar-kerut,dl-.0052).astype(F4); sp=g.S(sp,.003); sp=np.maximum(sp,.0030-aX-.1*(Y<yA+.03)); atas=(yK-.052)+.012*np.clip((Z-J['knee'][2])/.05,-1,1); K.buat(g,'sepatu__kulit_bot',mx(sp,-(sp+.0055),Y-atas,(yF-.004)-Y),6400); K.buat(g,'sepatu__kulit_bot',np.hypot(sp+.0026,Y-atas+.001)-.0042,1300)
    j0=int((yF-g.lo[1])/g.h); al=np.minimum(ft,dT)[:,j0:j0+9].min(1); al=N.gaussian_filter(al,1.5)-.0052; al3=np.repeat(al[:,None,:],g.n[1],1); h_=np.abs(Y-(yF-.0005))-.0044; K.buat(g,'sepatu__sol',np.sqrt(np.maximum(al3+.003,0)**2+np.maximum(h_+.003,0)**2)-.003+np.minimum(np.maximum(al3+.003,h_+.003),0),1400)
    np.savez(SINI+'luar_kaki.npz',sp=np.minimum(np.where(Y<atas,sp,.2),kc).astype(F4),kc=np.minimum(kc,np.where(Y>YB-.004,q,.2)).astype(F4),lo=g.lo,h=g.h)
o=dict(K.o)
for n,m in R.hasil().items(): o[n]=sambung([o[n][:3],m[:3]]) if n in o else m[:3]
simpan('kain.npy',o); jumlah(o)
