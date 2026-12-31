# kain: zupan wol merah selutut dengan kerah tegak dan deretan kancing, celana wol, sepatu bot kulit kuning, baju rantai -> kain.npy, luar_*.npz
from toolkit import *
K=Kain(); R=Kaku(); YB=-1.085; YR=-.775
with antre():
    m=irisan(-1.16,.02); g=m.g; X,Y,Z,dT,dA,no=m.X,m.Y,m.Z,m.dT,m.dA,m.no; del m; aX=np.abs(X); ang=np.arctan2(X,Z+.01); d1=np.maximum(dT,Y+.106)
    bas=g.S(g.tutup(d1,.060,.004,2,True),.010); rk=g.S(g.tutup(d1,.150,.012,2,True),.012); w=ss((-.60-Y)/.12); bw=np.clip((-.66-Y)/.40,0,1); lp=np.sin(ang*9+.8*no+.6*np.sin(ang*3))*.5+.5; rk=jatuh_kain(g,rk.copy(),-.72)-.0045-.014*bw-(.016*lp)*bw**.8; bdn=((bas-.0045)*(1-w)+rk*w).astype(F4)
    f2=u_(P['hand']-P['elbow']); L2=np.linalg.norm(P['hand']-P['elbow']); s2=(aX-P['elbow'][0])*f2[0]+(Y-P['elbow'][1])*f2[1]+(Z-P['elbow'][2])*f2[2]; kr=np.exp(-((s2-.0)/.05)**2)*.0020*np.sin(s2*2*np.pi/.022+no)+np.exp(-((s2-.21)/.05)**2)*.0014*np.sin(s2*2*np.pi/.016+no)
    lg=np.where(aX>.10,g.S(g.tutup(dA,.030,.004,2,True),.005)-.0045-kr,.2).astype(F4); bd2=np.where((Y<-.38)&(aX>.10),np.maximum(bdn,.004-lg),bdn); ba=np.minimum(bd2,lg); jk=np.minimum(g.S(ba,.004),ba+.002).astype(F4); ujung=np.where(aX>.12,s2-(L2-.004),-.2); sel=np.where((lg<bdn-.001)&(aX>.12),ujung,-.2)
    # kerah tegak sampai di bawah rahang, terbelah sedikit di depan
    yk=-.128-.020*ss(Z/.05); kr_=np.minimum(g.S(dT,.006)-.0052,jk+.10*ss((Y+.205)/.03)); jk=np.where(Y>-.235,np.minimum(jk,g.S(kr_.astype(F4),.004)),jk).astype(F4); blk=Y-yk; bg=np.maximum.reduce([blk,sel,YB-Y]).astype(F4)
    tg_=np.where(aX>.12,.0026*ss((L2-.062-s2)/.02)-.0030*ss((s2-(L2-.045))/.018),0); K.buat(g,'zupan__wol_zupan',mx(jk+tg_,-(jk+tg_+.0060),bg),10200); K.buat(g,'zupan__pinggir',np.maximum(np.hypot(jk+.0030,Y-YB-.002)-.0042,-.1),1300); K.buat(g,'zupan__pinggir',np.maximum(np.hypot(jk+.0030,blk+.001)-.0040,-.25-Y),900); K.buat(g,'zupan__pinggir',np.maximum.reduce([np.hypot(jk+tg_+.0030,ujung+.001)-.0040,.25-aX]),1000)
    np.savez(SINI+'luar_atas.npz',jk=jk,bdn=bdn,lg=lg,lo=g.lo,h=g.h)
    # kancing bola rapat di tengah depan sampai pinggang
    y=np.arange(-.158,-.60,-.021); c=np.stack([0*y+.004,y,0*y],1); r=radius(jk,g.lo,g.h,c,np.broadcast_to([0,0,1.],c.shape),.30); p=c+np.array([0,0,1.])*r[:,None]; n=u_(np.stack([0*y,np.gradient(p[:,2],y)*-1,0*y+1],1)); [R.bola('zupan__emas',q+k*.0010,.0044,sub=1) for q,k in zip(p,n)]
    y=np.linspace(-.150,-.66,60); c=np.stack([0*y-.006,y,0*y],1); p=c+np.array([0,0,1.])*(radius(jk,g.lo,g.h,c,np.broadcast_to([0,0,1.],c.shape),.30)+.0004)[:,None]; R.pipa('zupan__pinggir',p,.0013,ns=5)
    # ================= baju rantai: sampai pinggul, lengan sampai pergelangan =================
    rt=g.S(g.tutup(np.minimum(jk,.2).astype(F4),.020,.004,2,True),.005)-.0062-.0010*np.sin(Y*70+no); rt=(np.minimum(rt,jk-.0045)-.0028*np.exp(-(X/.018)**2)*(Z>0)*ss((Y+.66)/.04)).astype(F4); sl=np.where((lg<bdn-.001)&(aX>.12),s2-(L2-.050),-.2); lh=np.where(aX<.11,Y+.182-.030*ss((-Z)/.05)*0-.012*np.clip(aX/.07,0,1),-.2); br=np.maximum.reduce([lh,sl,YR-Y]).astype(F4)
    K.buat(g,'rantai__rantai',mx(rt,-(rt+.0064),br),11000); rl=np.where(br<0,rt,.2).astype(F4); np.savez(SINI+'luar_rantai.npz',rt=np.minimum(rl,jk),rb=np.minimum(np.where((Y>YR)&(Y<-.19),np.where((lg<bdn-.001)&(aX>.12),.2,rt),.2),np.where(aX<.215,np.where((lg<bdn-.001)&(aX>.12),.2,jk),.2)).astype(F4),lo=g.lo,h=g.h); jz=jk; loz=g.lo; del bas,rk,lp,bdn,lg,bd2,ba,kr,s2,rt,rl; gc.collect()
    # ================= celana wol dan sepatu bot =================
    m=irisan(yF-.04,-.62,('dT','no')); g=m.g; X,Y,Z,dT,no=m.X,m.Y,m.Z,m.dT,m.no; aX=np.abs(X); kk=np.minimum(g.S(g.tutup(dT,.030,.006,2,True),.006),dT+.004); kc=g.S(kk,.004)-.0060-.0012*np.sin((Y-yK)*2*np.pi/.030+1.2*no)*bump(Y,yK-.07,yK+.06,.03,.03); kc=np.minimum(kc,dT-.0032); kc=np.maximum(kc,.0035-aX-.10*ss((Y-(yC-.130))/.03)).astype(F4)
    q=np.full(g.n,-.2,F4); a0=int(round((g.lo[1]-loz[1])/.004)); b0=max(-a0,0); nn=min(g.n[1]-b0,jz.shape[1]-(a0+b0)); q[:,b0:b0+nn]=jz[:,a0+b0:a0+b0+nn]; q[Y<YB]=-.2; kc=np.maximum(kc,q+.0080).astype(F4)
    K.buat(g,'celana__wol_celana',mx(kc,-(kc+.0055),Y+.72,(yK-.090)-Y),4400)
    dl=np.minimum(dT,np.where(Y>yA+.02,kc,.2)); ft=g.S(g.tutup(dT,.064,.006,2,True),.008); bt=g.S(np.minimum(np.where(Y<yA+.06,ft,.2),dl).astype(F4),.008); kn=np.sin(np.arctan2(aX-J['ankle'][0],Z-J['ankle'][2])+.6)*.8; kerut=(.0036*np.sin((Y-yA)*2*np.pi/.038+kn+1.1*no)*bump(Y,yA+.05,yA+.20,.03,.06)); longgar=.0085*ss((Y-(yA+.02))/.14)+.0040*ss((Y-(yK-.13))/.06)
    ujg=Z-.02; sp=np.minimum(bt-.0040-longgar-kerut,dl-.0052).astype(F4); sp=g.S(sp,.003); sp=np.maximum(sp,.0030-aX-.1*(Y<yA+.03)); atas=(yK-.030)+.020*np.clip((Z-J['knee'][2])/.05,-1,1); K.buat(g,'sepatu__kulit_kuning',mx(sp,-(sp+.0055),Y-atas,(yF-.004)-Y),7400); K.buat(g,'sepatu__kulit_kuning',np.hypot(sp+.0026,Y-atas+.001)-.0046,1500)
    j0=int((yF-g.lo[1])/g.h); al=np.minimum(ft,dT)[:,j0:j0+9].min(1); al=N.gaussian_filter(al,1.5)-.0052; al3=np.repeat(al[:,None,:],g.n[1],1); h_=np.abs(Y-(yF-.0005))-.0044; K.buat(g,'sepatu__sol',np.sqrt(np.maximum(al3+.003,0)**2+np.maximum(h_+.003,0)**2)-.003+np.minimum(np.maximum(al3+.003,h_+.003),0),1400); np.savez(SINI+'luar_kaki.npz',sp=np.minimum(np.where(Y<atas,sp,.2),kc).astype(F4),lo=g.lo,h=g.h)
o=dict(K.o)
for n,m in R.hasil().items(): o[n]=sambung([o[n][:3],m[:3]]) if n in o else m[:3]
simpan('kain.npy',o); jumlah(o)
