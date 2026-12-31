# kain: tunik linen berlengan pendek, balutan linen di betis, sepatu kulit -> kain.npy, luar_atas.npz, luar_kaki.npz
from toolkit import *
K=Kain()
with antre():
    m=irisan(-1.12,.02); g=m.g; X,Y,Z,dT,dA,no=m.X,m.Y,m.Z,m.dT,m.dA,m.no; del m; aX=np.abs(X); ang=np.arctan2(X,Z+.01); KB=-.985
    f1=u_(P['elbow']-P['shoulder']); L1=np.linalg.norm(P['elbow']-P['shoulder']); s1=(aX-P['shoulder'][0])*f1[0]+(Y-P['shoulder'][1])*f1[1]+(Z-P['shoulder'][2])*f1[2]
    d1=np.maximum(dT,Y+.106); bas=g.S(g.tutup(d1,.060,.004,2,True),.010); rk=g.S(g.tutup(d1,.150,.012,2,True),.012); w=ss((-.60-Y)/.12); bw=np.clip((-.66-Y)/.34,0,1); lp=np.sin(ang*13+.8*no+.6*np.sin(ang*3))*.5+.5
    rk=jatuh_kain(g,rk.copy(),-.74)-.0040-.0080*bw-(.0080*lp-.002)*bw**.8; bdn=((bas-.0050-.0008*np.sin(ang*11+1.5*no)*bump(Y,-.56,-.30,.05,.08))*(1-w)+rk*w).astype(F4); del rk,w,lp,bas,d1
    sg=np.arctan2(Z-P['shoulder'][2]-s1*f1[2],aX-P['shoulder'][0]-s1*f1[0]); lebar=ss((s1-.02)/.16); lg=g.S(dA,.004)-.0055-.0055*lebar-.0022*lebar*np.sin(sg*5+.8*no); lg=np.where(aX>.10,lg,.2).astype(F4)
    bd2=np.where((Y<-.38)&(aX>.10),np.maximum(bdn,.004-lg),bdn); ba=np.minimum(bd2,lg); jk=np.minimum(g.S(ba,.004),ba+.002).astype(F4); del ba,bd2,lebar; gc.collect()
    blk=Y-(-.122-.12*np.clip(Z,-.08,.05)); ujung=np.where(aX>.12,s1-(L1-.070),-.2); sel=np.where((lg<bdn-.001)&(aX>.12),ujung,-.2)
    K.buat(g,'tunik__linen',mx(jk,-(jk+.0060),np.maximum(blk,sel),KB-Y),11000)
    K.buat(g,'tunik__pinggir',mx(jk-.0024,-(jk+.0078),np.abs(Y-KB-.011)-.0108),2600); K.buat(g,'tunik__pinggir',mx(jk-.0024,-(jk+.0078),np.abs(ujung+.0085)-.0088,.14-aX,np.where(lg<bdn-.001,-.1,.01)),2400)
    np.savez(SINI+'luar_atas.npz',jk=jk,bdn=bdn,lg=lg,lo=g.lo,h=g.h); del jk,bdn,lg,sg,s1,X,Y,Z,dT,dA,no; gc.collect()
    # balutan linen: pita selebar 6 cm yang melingkar miring dari mata kaki sampai bawah lutut
    m=irisan(yF-.04,yK+.02,('dT','no')); g=m.g; X,Y,Z,dT,no=m.X,m.Y,m.Z,m.dT,m.no; aX=np.abs(X); YL=yK-.062
    kk=g.S(np.minimum(g.S(g.tutup(dT,.030,.006,2,True),.004),dT+.003),.003); sis=np.arctan2(aX-.175,Z+.033); f=np.mod((Y-yA)/.040+sis/(2*np.pi)+.04*no,1.); bal=kk-.0038-.0030*f**.7*np.clip((1-f)/.07,0,1); tepi=np.maximum(Y-YL,(yA+.030)-Y)
    K.buat(g,'balut__linen_balut',np.maximum(g.S(bal.astype(F4),.0016),np.maximum(-(kk+.0095),tepi)),9000)
    # sepatu kulit satu potong setinggi mata kaki
    dl=np.minimum(dT,np.where(Y>yA+.020,bal,.2)); fk=g.S(g.tutup(dl-.0045,.064,.006,2,True),.008); sp=np.minimum(fk-.0025,dl-.0036); mul=(yA+.040)-.016*ss((Z+.02)/.05)
    K.buat(g,'sepatu__kulit_sepatu',mx(sp,-(sp+.0060),Y-mul,(yF-.004)-Y),3800); K.buat(g,'sepatu__tali_kulit',np.hypot(sp+.0018,Y-mul+.002)-.0036,1500)
    j0=int((yF-g.lo[1])/g.h); al=fk[:,j0:j0+9].min(1); al=N.gaussian_filter(al,1.5)-.0030; al3=np.repeat(al[:,None,:],g.n[1],1); h_=np.abs(Y-(yF-.0005))-.0044; K.buat(g,'sepatu__sol',np.sqrt(np.maximum(al3+.003,0)**2+np.maximum(h_+.003,0)**2)-.003+np.minimum(np.maximum(al3+.003,h_+.003),0),2000)
    np.savez(SINI+'luar_kaki.npz',bal=np.minimum(bal,sp).astype(F4),lo=g.lo,h=g.h)
simpan('kain.npy',K.o); jumlah(K.o)
