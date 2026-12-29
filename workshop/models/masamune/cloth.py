# lapisan lunak: shitagi, hakama pendek, kyahan, tabi, waraji -> kain.npy, luar_atas.npz, luar_bawah.npz, luar_kaki.npz
from toolkit import *
import gc
F4=np.float32
with antre():
    # ================= atas: baju =================
    m=irisan(-.80,.16); g=m.g; X,Y,Z,dT,dA,eA,no=m.X,m.Y,m.Z,m.dT,m.dA,m.eA,m.no; del m; aX=np.abs(X); ang=np.arctan2(X,Z+.01)
    bdn=g.S(g.tutup(np.maximum(dT,Y+.106),.060,.004,2,True),.010)-.0085-.0015*np.sin(ang*13+1.5*no)*bump(Y,-.56,-.30,.05,.08); del dT,ang; bdn=np.maximum(bdn,.018*ss((-.355-Y)/.08)-eA).astype(F4); jb=g.S(bdn,.004)
    lg=g.S(dA,.004)-.0085-.0010*(1+np.sin(Y*80+1.3*no)); del dA,no; hj=np.maximum(*[(sg*X-J['hand'][0])*fdir[0]+(Y-J['hand'][1])*fdir[1]+(Z-J['hand'][2])*fdir[2]+.018 for sg in(1,-1)]); lg=np.where(aX>.12,np.maximum(lg,hj),.2).astype(F4); del hj
    ba=np.minimum(bdn,lg); del bdn,lg; jk=np.minimum(g.S(ba,.004),ba+.002).astype(F4); del ba; gc.collect()
    yv=-.300; ve=np.maximum((aX-(.004+.42*(Y-yv)))*.92,-Z-.01); ve=np.where(Y<yv,.05,ve); blk=Y-(-.096-.10*np.clip(Z,-.08,.05)); buang=np.maximum(-ve,blk)   # kerah V
    jala(g,'shitagi__kain_kuning',mx(jk,-(jk+.0080),buang,(yH-.02)-Y),7600)
    jala(g,'shitagi__kain_nila',mx(jk-.0024,-(jk+.0060),buang-.0015,-(buang+.024)),2600)
    np.savez(SINI+'luar_atas.npz',jk=jk,jb=jb,lo=g.lo,h=g.h); JB=(jb,g.lo.copy()); del X,Y,Z,eA,aX,ve,blk,buang,jk,jb,g; gc.collect()
    # ================= bawah: hakama, kyahan =================
    m=irisan(yF-.04,-.50); g=m.g; X,Y,Z,dT,eA,no=m.X,m.Y,m.Z,m.dT,m.eA,m.no; del m; aX=np.abs(X)
    i0=int(round((JB[1][1]-g.lo[1])/.004)); jb=np.full(g.n,.2,F4); jb[:,i0:]=JB[0][:,:g.n[1]-i0]; del JB
    kk=np.minimum(g.S(g.tutup(dT,.030,.006,2,True),.006),dT+.004); pj=g.tutup(np.maximum(dT,Y-(yH+.06)),.085,.010,2,True); wq=bump(Y,yC-.14,yH+.02,.08,.05); kc=np.minimum(kk,pj*wq+kk*(1-wq)); del pj,wq,kk; kc=g.S(kc,.004).astype(F4)
    sis=np.arctan2(aX-J['knee'][0],Z-J['knee'][2]); gem=.020*bump(Y,yK-.075,yH+.02,.045,.22)          # longgar di paha, diserut di bawah lutut
    kaki=kc-.0080-gem*(1+.10*no)-bump(Y,yK-.075,yH,.045,.10)*(.0042*np.sin(sis*10+.8*no)+.0018*np.sin(sis*21+no)); del sis,gem,no; kaki=np.maximum(g.S(kaki,.004),.0035-aX-.10*ss((Y-(yC-.075))/.03)).astype(F4)
    hk=np.minimum(kaki,np.where(Y>yC-.02,jb-.0040+.05*ss((yH-.03-Y)/.05),.2)); hk=np.minimum(g.S(hk,.004),hk+.0015).astype(F4); del jb; gc.collect()
    jala(g,'hakama__kain_hakama',mx(hk,-(hk+.0080),Y-(yW+.010),(yA+.085)-Y),5600)
    jala(g,'hakama__kain_gading',mx(hk-.0036,-(hk+.0040),np.abs(Y-(yW-.006))-.0125,.02-eA),1800); del eA
    ky=np.minimum(kc-.0075,g.S(kaki,.004)-.0024); at_=Y-(yK-.088); jala(g,'kyahan__kain_kyahan',mx(ky,-(ky+.0085),at_,(yA+.012)-Y),3600)
    tl=np.minimum(np.abs(at_+.012),np.abs(Y-(yA+.055)))-.0065; jala(g,'kyahan__kain_nila',mx(ky-.0024,-(ky+.0045),tl),2000)
    np.savez(SINI+'luar_bawah.npz',hk=hk,ky=np.where(at_<0,ky,.2).astype(F4),kc=kc,lo=g.lo,h=g.h); del hk,ky,kc,at_,tl,kaki,X,Y,Z,aX,dT,g; gc.collect()
    # ================= tabi dan waraji =================
    m=irisan(yF-.04,yA+.09,('dT',)); g=m.g; X,Y,Z,dT=m.X,m.Y,m.Z,m.dT; aX=np.abs(X)
    fk=np.minimum(g.S(g.tutup(dT,.030,.005,2,True),.006),dT+.001); cel=np.where((Z>.108)&(Y<yF+.05),.0034-np.abs(aX-(.189+.10*(Z-.13))),-1.)  # celah ibu jari
    tb=fk-.0060; tb=np.minimum(np.maximum(tb,cel),tb+.012).astype(F4); jala(g,'tabi__kain_tabi',mx(tb,-(tb+.0130),Y-(yA+.040),yF-.006-Y),3600)
    j0=int((yF-g.lo[1])/g.h); al=fk[:,j0:j0+9].min(1); al=N.gaussian_filter(al,1.5)-.0105; al3=np.repeat(al[:,None,:],g.n[1],1); h_=np.abs(Y-(yF+.0005))-.0075
    q=np.sqrt(np.maximum(al3+.004,0)**2+np.maximum(h_+.004,0)**2)-.004+np.minimum(np.maximum(al3+.004,h_+.004),0); q=q-.0011*np.sin(Z*2*np.pi/.0125)*(np.abs(al3)<.02)
    jala(g,'waraji__jerami',q,3600); np.savez(SINI+'luar_kaki.npz',tb=tb,lo=g.lo,h=g.h)
# lengan baju dipisah: disembunyikan sesudah kote terpasang
S0,E0=P['shoulder'],P['elbow']; f1=u_(E0-S0); L1=np.linalg.norm(E0-S0); mm=lapis['shitagi__kain_kuning']; c=mm[0][mm[2]].mean(1); q=np.stack([np.abs(c[:,0]),c[:,1],c[:,2]],1); s_=(q-S0)@f1/L1; rd=np.linalg.norm(q-S0-(s_*L1)[:,None]*f1,axis=1); kl=(s_>.24)&(((rd<.075)&(q[:,0]>.17))|(q[:,0]>.235)); kl|=(q[:,0]>.147)&(q[:,1]>-.402)&(q[:,1]<-.215)
lapis['shitagi__kain_kuning'],lapis['lengandalam__kain_kuning']=potong(mm,~kl),potong(mm,kl)
simpan('kain.npy',lapis); jumlah(lapis)
